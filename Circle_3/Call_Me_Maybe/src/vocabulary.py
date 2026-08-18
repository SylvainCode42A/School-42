"""Vocabulary and tokenizer management for constrained decoding."""

import json
import logging
from typing import Dict, List, Set

logger = logging.getLogger(__name__)


class Vocabulary:
    """Manages vocabulary and token-to-string mappings."""

    def __init__(self, vocab_path: str) -> None:
        """Initialize vocabulary from a vocab.json file.

        Args:
            vocab_path: Path to the vocabulary file.
        """
        self.vocab_path = vocab_path
        self.token_to_id: Dict[str, int] = {}
        self.id_to_token: Dict[int, str] = {}
        self._load_vocab()

    def _load_vocab(self) -> None:
        """Load vocabulary from JSON file."""
        try:
            with open(self.vocab_path, "r", encoding="utf-8") as f:
                self.token_to_id = json.load(f)
            self.id_to_token = {
                v: k for k, v in self.token_to_id.items()
            }
            logger.info(
                "Loaded vocabulary with %d tokens", len(self.token_to_id)
            )
        except FileNotFoundError:
            raise FileNotFoundError(
                f"Vocabulary file not found: {self.vocab_path}"
            )
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON in vocabulary file: {e}")

    def token_id_to_string(self, token_id: int) -> str:
        """Convert token ID to its string representation.

        Args:
            token_id: The token ID.

        Returns:
            The string representation of the token.
        """
        return self.id_to_token.get(token_id, "<unk>")

    def string_to_token_id(self, token_str: str) -> int:
        """Convert token string to its ID.

        Args:
            token_str: The string representation of the token.

        Returns:
            The token ID, or -1 if not found.
        """
        return self.token_to_id.get(token_str, -1)

    def get_tokens_for_string(self, text: str) -> List[int]:
        """Get token IDs for a string using greedy matching.

        Args:
            text: The text to tokenize.

        Returns:
            List of token IDs.
        """
        token_ids: List[int] = []
        pos = 0

        while pos < len(text):
            # Try longest match first
            found = False
            for end in range(len(text), pos, -1):
                substr = text[pos:end]
                token_id = self.string_to_token_id(substr)
                if token_id != -1:
                    token_ids.append(token_id)
                    pos = end
                    found = True
                    break

            if not found:
                # Character not in vocabulary, try to add space prefix
                if pos + 1 <= len(text):
                    next_char = text[pos]
                    prefixed = f" {next_char}"
                    token_id = self.string_to_token_id(prefixed)
                    if token_id != -1:
                        token_ids.append(token_id)
                        pos += 1
                    else:
                        # Skip unknown character
                        pos += 1
                else:
                    pos += 1

        return token_ids

    def get_valid_json_continuation_tokens(
        self, partial_json: str, schema_context: str
    ) -> Set[int]:
        """Get tokens that would produce valid JSON continuations.

        Args:
            partial_json: The JSON string built so far.
            schema_context: Additional context about expected schema.

        Returns:
            Set of valid token IDs that can continue the JSON.
        """
        valid_tokens: Set[int] = set()

        # Check what characters are valid based on JSON syntax
        valid_chars: Set[str] = set()

        # Determine expected characters based on partial JSON state
        if not partial_json or partial_json[-1] in ["{", "[", ","]:
            # Expecting key or value start
            valid_chars.update([
                '"', "{", "[", "-", "0", "1", "2", "3",
                "4", "5", "6", "7", "8", "9", "t", "f", "n",
            ])
        elif partial_json[-1] == ":":
            # Expecting value
            valid_chars.update([
                '"', "{", "[", "-", "0", "1", "2", "3",
                "4", "5", "6", "7", "8", "9", "t", "f", "n",
            ])
        elif partial_json[-1] in ["}", "]"]:
            # Expecting comma, closing bracket, or end
            valid_chars.update([",", "}", "]"])

        # Map characters to token IDs
        for char in valid_chars:
            token_id = self.string_to_token_id(char)
            if token_id != -1:
                valid_tokens.add(token_id)

            # Also check space-prefixed version
            spaced_char = f" {char}"
            token_id = self.string_to_token_id(spaced_char)
            if token_id != -1:
                valid_tokens.add(token_id)

        return valid_tokens

    def get_string_tokens(self, value: str) -> List[int]:
        """Get token IDs for a string value (without quotes).

        Args:
            value: The string value to tokenize.

        Returns:
            List of token IDs.
        """
        # First try direct tokenization
        for substr_len in range(len(value), 0, -1):
            substr = value[:substr_len]
            token_id = self.string_to_token_id(substr)
            if token_id != -1:
                remainder = self.get_tokens_for_string(
                    value[substr_len:]
                )
                return [token_id] + remainder

        # Fallback: character by character
        return self.get_tokens_for_string(value)

    def get_number_tokens(self, value: float) -> List[int]:
        """Get token IDs for a numeric value.

        Args:
            value: The numeric value.

        Returns:
            List of token IDs for the number representation.
        """
        num_str = str(value)
        if "e" not in num_str.lower() and "." not in num_str:
            # Integer representation
            num_str = str(int(float(value)))
        return self.get_tokens_for_string(num_str)

    def get_boolean_tokens(self, value: bool) -> List[int]:
        """Get token IDs for a boolean value.

        Args:
            value: The boolean value.

        Returns:
            List of token IDs for 'true' or 'false'.
        """
        bool_str = "true" if value else "false"
        return self.get_tokens_for_string(bool_str)
