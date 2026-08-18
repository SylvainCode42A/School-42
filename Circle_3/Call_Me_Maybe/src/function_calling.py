"""Core function calling implementation."""

import json
import logging
from typing import Any, Dict, List, Optional, Tuple

from src.decoder import ConstrainedDecoder
from src.types import FunctionDef, FunctionCallResult
from src.vocabulary import Vocabulary

logger = logging.getLogger(__name__)

# Parameter names (case-insensitive substring match) that indicate a
# regular-expression value is expected. This is a generic, schema-
# driven hint (based on the parameter name declared in
# functions_definition.json) - never tied to any specific function
# name or to the wording of any particular test prompt.
_PATTERN_PARAM_HINTS = ("regex", "pattern")


class FunctionCallingEngine:
    """Engine for calling functions based on natural language prompts."""

    def __init__(self, functions: List[FunctionDef]) -> None:
        """Initialize the function calling engine.

        Args:
            functions: List of available functions.
        """
        self.functions = {func.name: func for func in functions}
        self.function_list = functions
        self._vocab_cache: Dict[str, Vocabulary] = {}

    def _get_vocab(self, llm_model: Any) -> Vocabulary:
        """Load (and cache) the vocabulary for the given model.

        Args:
            llm_model: LLM model instance.

        Returns:
            The Vocabulary instance for this model's vocab file.
        """
        vocab_path = llm_model.get_path_to_vocab_file()
        if vocab_path not in self._vocab_cache:
            self._vocab_cache[vocab_path] = Vocabulary(vocab_path)
        return self._vocab_cache[vocab_path]

    def select_function(
        self, prompt: str, llm_model: Any
    ) -> Tuple[Optional[str], Optional[Dict[str, Any]]]:
        """Select a function and generate its arguments using constrained
        decoding: the LLM decides the function name and every argument
        value, one token at a time.

        Args:
            prompt: Natural language prompt.
            llm_model: LLM model instance.

        Returns:
            Tuple of (function_name, parameters) or (None, None).
        """
        try:
            vocab = self._get_vocab(llm_model)
            decoder = ConstrainedDecoder(vocab, self.function_list)

            function_descriptions = self._build_function_descriptions()
            instruction = self._build_instruction(
                prompt, function_descriptions
            )
            tokens = llm_model.encode(instruction)
            input_ids = tokens[0].tolist()

            func_name, arguments = decoder.generate_function_call(
                llm_model, input_ids, prompt
            )

            if func_name is None or func_name not in self.functions:
                return None, None

            validated = self._validate_types(func_name, arguments)
            return func_name, validated

        except Exception as e:
            logger.error(f"Error selecting function: {e}")
            return None, None

    def _build_function_descriptions(self) -> str:
        """Build a string describing available functions.

        Returns:
            Function descriptions.
        """
        descriptions: List[str] = []
        for func in self.function_list:
            desc = f"- {func.name}: {func.description}"
            params_str = self._format_parameters(func.parameters)
            desc += f"\n  Parameters: {params_str}"
            descriptions.append(desc)

        return "\n".join(descriptions)

    def _format_parameters(self, params: Dict[str, Any]) -> str:
        """Format parameters for display.

        Args:
            params: Parameters dictionary.

        Returns:
            Formatted string.
        """
        param_strs = []
        for name, param in params.items():
            if hasattr(param, "type"):
                param_type = param.type
            else:
                param_type = param.get("type", "unknown")
            param_strs.append(f"{name}({param_type})")
        return ", ".join(param_strs)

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

    def _placeholder_for_param(
        self, param_name: str, param_type: str
    ) -> Any:
        """Pick a generic placeholder value for few-shot examples,
        based only on the parameter's declared type and name - never
        on any specific function name or prompt wording.

        Args:
            param_name: Name of the parameter.
            param_type: Declared type of the parameter.

        Returns:
            A representative placeholder value for this parameter.
        """
        if param_type == "number":
            return 1
        if param_type == "boolean":
            return True
        if param_type == "string" and self._is_pattern_param(param_name):
            # A short, generic example of valid regex syntax, so the
            # model sees what a pattern looks like structurally
            # (escaped metacharacters, no natural-language words)
            # without tying the example to any specific prompt.
            return r"\d+"
        return "example"

    def _build_few_shot_examples(self) -> str:
        """Build few-shot examples from the actually loaded functions,
        one per function, so the model sees a grounded example for
        every available function regardless of which functions were
        provided (never hardcoded to specific function names or
        prompts).

        Returns:
            Formatted few-shot example block.
        """
        blocks: List[str] = []

        for func in self.function_list:
            args: Dict[str, Any] = {
                param_name: self._placeholder_for_param(
                    param_name, param_def.type
                )
                for param_name, param_def in func.parameters.items()
            }

            example_call = json.dumps(
                {"function": func.name, "arguments": args}
            )

            blocks.append(
                f'Request: "{func.description}"\n{example_call}'
            )

        return "\n\n".join(blocks)

    def _build_instruction(
        self, prompt: str, function_descriptions: str
    ) -> str:
        """Build the instruction to send to the LLM. This only grounds
        the model in context (available functions, user request); the
        actual output is produced by constrained decoding, not by
        hoping the model replies in the requested format.

        Args:
            prompt: The user's natural language prompt.
            function_descriptions: Description of available functions.

        Returns:
            Instruction string.
        """
        examples = self._build_few_shot_examples()
        user_content = (
            "You are a function selector. Given a user request, "
            "select the most appropriate function to call, then "
            "generate every argument value.\n\n"
            "Rules:\n"
            "- For ordinary parameters, copy the value exactly from "
            "the request text (never abbreviate or truncate it).\n"
            "- For parameters that represent a regular expression "
            "(named like 'regex' or 'pattern'), write a real regular "
            "expression pattern that matches what the request "
            "describes (e.g. using character classes, quantifiers, "
            "or escapes as needed) - not a plain English word.\n\n"
            f"Available functions:\n{function_descriptions}\n\n"
            f"Examples:\n{examples}\n\n"
            f"User request: {prompt}\n\n"
            "Select the best function and generate every argument "
            "value accordingly."
        )
        # Qwen3 is instruct-tuned and only reliably follows
        # instructions when the input is wrapped in its ChatML
        # format. llm_sdk.encode() does no such wrapping on its own
        # (add_special_tokens=False, no template applied), so it is
        # built here from plain text before being passed to the
        # public encode() method.
        instruction = (
            "<|im_start|>system\n"
            "You are a precise function-calling assistant."
            "<|im_end|>\n"
            "<|im_start|>user\n"
            f"{user_content}"
            "<|im_end|>\n"
            "<|im_start|>assistant\n"
        )
        return instruction

    def _validate_types(
        self, function_name: str, arguments: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Coerce generated argument values to the exact types declared
        in the function schema.

        Args:
            function_name: Name of the selected function.
            arguments: Raw arguments produced by the decoder.

        Returns:
            Arguments dict with schema-correct types.
        """
        func_def = self.functions[function_name]
        validated: Dict[str, Any] = {}
        for param_name, param_def in func_def.parameters.items():
            value = arguments.get(param_name)
            if param_def.type == "number":
                if value is None:
                    validated[param_name] = 0.0
                else:
                    try:
                        validated[param_name] = float(value)
                    except (TypeError, ValueError):
                        validated[param_name] = 0.0
            elif param_def.type == "boolean":
                validated[param_name] = bool(value)
            else:
                validated[param_name] = (
                    str(value) if value is not None else ""
                )
        return validated

    def process_prompt(
        self, prompt: str, llm_model: Any
    ) -> FunctionCallResult:
        """Process a natural language prompt.

        Args:
            prompt: The prompt to process.
            llm_model: The LLM model instance.

        Returns:
            FunctionCallResult with the selected function and parameters.
        """
        func_name, params = self.select_function(prompt, llm_model)

        if func_name and params is not None:
            return FunctionCallResult(
                prompt=prompt,
                name=func_name,
                parameters=params
            )

        return FunctionCallResult(
            prompt=prompt,
            name="",
            parameters={}
        )
