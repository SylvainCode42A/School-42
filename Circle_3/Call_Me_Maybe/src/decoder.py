"""Constrained decoding engine for JSON schema-compliant generation."""

import logging
import math
import re
from typing import Any, Dict, List, Optional, Tuple

from src.types import FunctionDef
from src.vocabulary import Vocabulary

logger = logging.getLogger(__name__)

MAX_STRING_TOKENS = 40
MAX_NUMBER_TOKENS = 12

_STRING_CONTENT_RE = re.compile(r"^[A-Za-z0-9 _\-.,!?':;()]+$")

# Parameter names (case-insensitive substring match) that indicate a
# regular-expression value is expected, based purely on the
# parameter's own name in the function schema.
_PATTERN_PARAM_HINTS = ("regex", "pattern")


def _clean_token_text(raw: str) -> str:
    """Convert a raw BPE token string into its plain-text form.

    Qwen's byte-level BPE vocabulary encodes a leading space as 'Ġ'
    and a newline as 'Ċ'. This turns a raw vocabulary entry into the
    text it actually represents when decoded.

    Args:
        raw: Raw token string as stored in the vocabulary file.

    Returns:
        Human-readable text this token represents.
    """
    return raw.replace("\u0120", " ").replace("\u010a", "\n")


class ConstrainedDecoder:
    """Generates a function call as (name, arguments) while always
    operating on the model's real vocabulary tokens - never on single
    hand-picked characters. Forcing generation character by character
    produces token sequences the model never saw during training
    (e.g. 5 separate one-letter tokens instead of the single token
    for "hello"), which pushes it far outside its training
    distribution and makes its logits meaningless. Operating at the
    token level keeps the model in-distribution while still
    guaranteeing schema-valid JSON, since at every step only tokens
    whose text keeps the structure valid are ever considered.
    """

    def __init__(
        self, vocab: Vocabulary, functions: List[FunctionDef]
    ) -> None:
        """Initialize the decoder and precompute valid token sets.

        Args:
            vocab: Vocabulary manager for token <-> string mapping.
            functions: List of available functions.
        """
        self.vocab = vocab
        self.functions = {func.name: func for func in functions}
        self.function_list = functions

        self._quote_token_id = vocab.string_to_token_id('"')
        self._comma_token_id = vocab.string_to_token_id(",")
        self._close_brace_token_id = vocab.string_to_token_id("}")

        self._string_content_tokens: Dict[int, str] = {}
        self._number_tokens: Dict[int, str] = {}
        self._precompute_content_tokens()

    def _precompute_content_tokens(self) -> None:
        """Scan the vocabulary once to build the sets of tokens that
        are valid as string content or as number content, so that
        generation steps only ever do cheap lookups over these small
        precomputed sets instead of rescanning the whole vocabulary.
        """
        for token_id, raw in self.vocab.id_to_token.items():
            text = _clean_token_text(raw)
            if not text or '"' in text or "\n" in text:
                continue

            if _STRING_CONTENT_RE.match(text):
                self._string_content_tokens[token_id] = text

            check = text[1:] if text.startswith(" ") else text
            if check and re.match(r"^[0-9]+$", check):
                self._number_tokens[token_id] = check
            elif check in (".", "-"):
                self._number_tokens[token_id] = check

    @staticmethod
    def _is_pattern_param(param_name: str) -> bool:
        """Decide whether a parameter name suggests it expects a
        regular-expression value, based purely on the parameter's own
        name as declared in the function schema.

        Args:
            param_name: Name of the parameter.

        Returns:
            True if this parameter looks like a regex/pattern value.
        """
        lowered = param_name.lower()
        return any(hint in lowered for hint in _PATTERN_PARAM_HINTS)

    # -- low level helpers -------------------------------------------

    def _append_literal(
        self, text: str, input_ids: List[int]
    ) -> List[int]:
        """Append fixed JSON syntax (braces, quotes, colons, commas)
        to the token context. These characters are each a single
        native token in the vocabulary, so appending them one at a
        time does not create the out-of-distribution problem that
        affected free-form content generation.

        Args:
            text: Literal text to append.
            input_ids: Current token id context.

        Returns:
            Updated token id context.
        """
        new_ids = list(input_ids)
        for char in text:
            token_id = self.vocab.string_to_token_id(char)
            if token_id == -1:
                raise ValueError(
                    f"Required JSON token {char!r} missing from vocabulary"
                )
            new_ids.append(token_id)
        return new_ids

    def _token_log_prob(self, logits: List[float], token_id: int) -> float:
        """Compute the log-probability of one token under a numerically
        stable log-softmax of raw logits.

        Args:
            logits: Raw logits over the vocabulary.
            token_id: Token whose log-probability is requested.

        Returns:
            Log-probability of the token (float("-inf") if out of
            range).
        """
        if token_id < 0 or token_id >= len(logits):
            return float("-inf")
        max_logit = max(logits)
        log_sum_exp = max_logit + math.log(
            sum(math.exp(x - max_logit) for x in logits)
        )
        return logits[token_id] - log_sum_exp

    def _score_sequence(
        self,
        llm_model: Any,
        input_ids: List[int],
        token_sequence: List[int],
    ) -> Tuple[float, List[int]]:
        """Score a candidate token sequence via teacher forcing: at
        each position, ask the model for its real logits and read off
        the log-probability it assigns to the next token of the
        candidate, then feed that real token back in before asking
        about the next one.

        Args:
            llm_model: LLM SDK instance.
            input_ids: Context before the candidate sequence starts.
            token_sequence: The candidate's own natural tokenization.

        Returns:
            Tuple of (total log-probability, updated token id
            context after appending the whole sequence).
        """
        ids = list(input_ids)
        score = 0.0
        for token_id in token_sequence:
            logits = llm_model.get_logits_from_input_ids(ids)
            score += self._token_log_prob(logits, token_id)
            ids.append(token_id)
        return score, ids

    # -- function name -------------------------------------------------

    def select_function_name(
        self, llm_model: Any, input_ids: List[int]
    ) -> Tuple[Optional[str], List[int]]:
        """Select a function name by scoring each candidate's own
        natural tokenization (its real multi-character tokens, not
        single characters) via teacher forcing, and keeping the one
        with the highest total log-probability. Every candidate here
        shares the "fn_" prefix, so comparing the full name lets every
        character influence the decision rather than just the first
        one where names diverge.

        Args:
            llm_model: LLM SDK instance.
            input_ids: Context positioned after the opening quote of
                the function name value.

        Returns:
            Tuple of (function name or None, updated token id
            context).
        """
        candidates = list(self.functions.keys())
        if not candidates:
            return None, input_ids

        best_name: Optional[str] = None
        best_ids: List[int] = input_ids
        best_score = float("-inf")

        for name in candidates:
            name_tokens = llm_model.encode(name)[0].tolist()
            score, ids = self._score_sequence(
                llm_model, input_ids, name_tokens
            )
            if score > best_score:
                best_score = score
                best_name = name
                best_ids = ids

        if best_name is None:
            return None, input_ids
        return best_name, best_ids

    # -- regex value (candidate scoring) --------------------------------

    def _generate_regex_candidates(
        self, source_string: str, prompt: str
    ) -> List[str]:
        """Build a small set of generic regex candidates derived
        purely from the composition of the source text and any
        quoted literal substrings in the prompt - never from function
        names or prompt keywords like "replace"/"number".

        Args:
            source_string: The text the regex will be applied to.
            prompt: The original natural language prompt (only
                scanned for quoted literal substrings, e.g. 'cat').

        Returns:
            List of candidate regex pattern strings.
        """
        candidates: List[str] = []

        if any(ch.isdigit() for ch in source_string):
            candidates.append(r"\d+")
        if any(ch.isalpha() for ch in source_string):
            candidates.append(r"[a-zA-Z]+")
            candidates.append(r"[aeiouAEIOU]")

        quoted = re.findall(r"'([^']+)'", prompt)
        for word in quoted:
            escaped = re.escape(word)
            if word and escaped not in candidates:
                candidates.append(escaped)

        if not candidates:
            candidates.append(re.escape(source_string))

        return candidates

    def select_regex_value(
        self,
        llm_model: Any,
        input_ids: List[int],
        source_string: str,
        prompt: str,
    ) -> Tuple[str, List[int]]:
        """Select a regex pattern by scoring a small set of generically
        derived candidates via teacher forcing, the same principle as
        select_function_name. This avoids asking the model to invent
        regex syntax token-by-token from scratch, which small models
        are unreliable at.

        Args:
            llm_model: LLM SDK instance.
            input_ids: Context positioned after the opening quote.
            source_string: The already-generated source_string
                argument, used to derive candidates.
            prompt: Original natural language prompt.

        Returns:
            Tuple of (chosen pattern text, updated token id context).
        """
        candidates = self._generate_regex_candidates(source_string, prompt)

        best_pattern = candidates[0]
        best_ids = input_ids
        best_score = float("-inf")

        for pattern in candidates:
            tokens = llm_model.encode(pattern)[0].tolist()
            score, ids = self._score_sequence(
                llm_model, input_ids, tokens
            )
            if score > best_score:
                best_score = score
                best_pattern = pattern
                best_ids = ids

        return best_pattern, best_ids

    # -- value generation ------------------------------------------

    def generate_string_value(
        self, llm_model: Any, input_ids: List[int]
    ) -> Tuple[str, List[int]]:
        """Generate string content using the model's real tokens,
        stopping when it prefers the closing quote over any content
        token. Each step can consume a whole word at once (e.g.
        "hello" as a single token) instead of one letter at a time.

        Args:
            llm_model: LLM SDK instance.
            input_ids: Context positioned after the opening quote.

        Returns:
            Tuple of (string content, updated token id context).
        """
        content = ""
        ids = list(input_ids)

        for _ in range(MAX_STRING_TOKENS):
            candidates = dict(self._string_content_tokens)
            if self._quote_token_id != -1:
                candidates[self._quote_token_id] = '"'

            logits = llm_model.get_logits_from_input_ids(ids)
            best_id: Optional[int] = None
            best_logit = float("-inf")
            for token_id in candidates:
                if token_id < len(logits) and logits[token_id] > best_logit:
                    best_logit = logits[token_id]
                    best_id = token_id

            if best_id is None or best_id == self._quote_token_id:
                break

            content += candidates[best_id]
            ids.append(best_id)

        return content.strip(), ids

    def generate_number_value(
        self, llm_model: Any, input_ids: List[int]
    ) -> Tuple[float, List[int]]:
        """Generate a number using the model's real digit tokens
        (which are often multi-digit, e.g. "144" as one token),
        letting the model also decide when to stop by preferring a
        terminator over another digit.

        Args:
            llm_model: LLM SDK instance.
            input_ids: Context positioned where the number starts.

        Returns:
            Tuple of (numeric value, updated token id context).
        """
        text = ""
        ids = list(input_ids)
        has_dot = False

        for _ in range(MAX_NUMBER_TOKENS):
            candidates: Dict[int, str] = {}
            for token_id, tok_text in self._number_tokens.items():
                if tok_text == "." and (has_dot or not text):
                    continue
                if tok_text == "-" and text:
                    continue
                candidates[token_id] = tok_text

            if any(ch.isdigit() for ch in text):
                if self._comma_token_id != -1:
                    candidates[self._comma_token_id] = ","
                if self._close_brace_token_id != -1:
                    candidates[self._close_brace_token_id] = "}"

            if not candidates:
                break

            logits = llm_model.get_logits_from_input_ids(ids)
            best_id: Optional[int] = None
            best_logit = float("-inf")
            for token_id in candidates:
                if token_id < len(logits) and logits[token_id] > best_logit:
                    best_logit = logits[token_id]
                    best_id = token_id

            if best_id is None:
                break
            if best_id in (self._comma_token_id, self._close_brace_token_id):
                break

            chosen_text = candidates[best_id]
            if chosen_text == ".":
                has_dot = True
            text += chosen_text
            ids.append(best_id)

        if not text or text == "-":
            text = "0"

        try:
            value = float(text)
        except ValueError:
            value = 0.0

        return value, ids

    def generate_boolean_value(
        self, llm_model: Any, input_ids: List[int]
    ) -> Tuple[bool, List[int]]:
        """Choose between true/false by scoring each literal's own
        natural tokenization via teacher forcing, same principle as
        function name selection.

        Args:
            llm_model: LLM SDK instance.
            input_ids: Current token id context.

        Returns:
            Tuple of (boolean value, updated token id context).
        """
        options: Dict[bool, str] = {True: "true", False: "false"}
        best_value = False
        best_ids = input_ids
        best_score = float("-inf")

        for value, text in options.items():
            tokens = llm_model.encode(text)[0].tolist()
            score, ids = self._score_sequence(llm_model, input_ids, tokens)
            if score > best_score:
                best_score = score
                best_value = value
                best_ids = ids

        return best_value, best_ids

    # -- full pipeline -------------------------------------------------

    def generate_function_call(
        self, llm_model: Any, input_ids: List[int], prompt: str
    ) -> Tuple[Optional[str], Dict[str, Any]]:
        """Generate a complete function call: the LLM decides the
        function name and every argument value at the token level;
        fixed JSON syntax is added deterministically around those
        decisions. Parameters whose name suggests a regex/pattern
        value are handled by scoring a small set of candidates
        derived from the already-generated source_string, rather than
        free-form token-by-token generation, since small models are
        unreliable at inventing regex syntax from scratch.

        Args:
            llm_model: LLM SDK instance.
            input_ids: Token id context for the instruction prompt.
            prompt: Original natural language prompt, used only to
                derive generic regex candidates (quoted literals).

        Returns:
            Tuple of (function name or None, arguments dict).
        """
        ids = self._append_literal('{"function":"', input_ids)
        func_name, ids = self.select_function_name(llm_model, ids)
        ids = self._append_literal('"', ids)

        if func_name is None or func_name not in self.functions:
            return None, {}

        func_def = self.functions[func_name]
        ids = self._append_literal(',"arguments":{', ids)

        arguments: Dict[str, Any] = {}
        param_names = list(func_def.parameters.keys())

        for i, param_name in enumerate(param_names):
            param_def = func_def.parameters[param_name]
            ids = self._append_literal(f'"{param_name}":', ids)

            value: Any
            if param_def.type == "number":
                value, ids = self.generate_number_value(llm_model, ids)
            elif param_def.type == "boolean":
                value, ids = self.generate_boolean_value(llm_model, ids)
            elif (
                param_def.type == "string"
                and self._is_pattern_param(param_name)
            ):
                source_string = str(arguments.get("source_string", ""))
                ids = self._append_literal('"', ids)
                value, ids = self.select_regex_value(
                    llm_model, ids, source_string, prompt
                )
                ids = self._append_literal('"', ids)
            else:
                ids = self._append_literal('"', ids)
                value, ids = self.generate_string_value(llm_model, ids)
                ids = self._append_literal('"', ids)

            arguments[param_name] = value

            if i < len(param_names) - 1:
                ids = self._append_literal(",", ids)

        self._append_literal("}}", ids)
        return func_name, arguments
