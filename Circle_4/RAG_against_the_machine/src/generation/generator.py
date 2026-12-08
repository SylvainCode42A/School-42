"""Answer generation from retrieved sources, using Qwen/Qwen3-0.6B."""

from __future__ import annotations

from pathlib import Path

import torch
from transformers import (
    AutoModelForCausalLM,
    AutoTokenizer,
    PreTrainedModel,
    PreTrainedTokenizerBase,
)

from src.models import MinimalSource

_MAX_NEW_TOKENS = 150
_MAX_CONTEXT_TOKENS = 1800

_SYSTEM_PROMPT = (
    "Answer the question using only the provided context.\n"
    "Give a direct factual answer.\n"
    "Do not include reasoning.\n"
)


class Generator:
    """Wraps the local model and produces grounded natural-language answers."""

    def __init__(self, model_name: str = "Qwen/Qwen3-0.6B") -> None:
        """Load the generation model.

        Args:
            model_name: HuggingFace model identifier. Defaults to
                the mandatory ``Qwen/Qwen3-0.6B``; must keep working
                with this default even if another model is explored.

        Raises:
            RuntimeError: If the model or tokenizer fails to load
                (e.g. no network access, invalid model name).
        """
        self.model_name = model_name
        try:
            tokenizer = AutoTokenizer.from_pretrained(model_name)
            model = AutoModelForCausalLM.from_pretrained(model_name)
        except Exception as exc:  # broad: any loading failure must not crash the CLI
            raise RuntimeError(f"failed to load model '{model_name}': {exc}") from exc
        self._tokenizer: PreTrainedTokenizerBase = tokenizer
        self._model: PreTrainedModel = model
        # Inference-only: disables dropout and other train-time-only
        # behaviours some model architectures still carry.
        self._model.eval()
        self._eos_token_ids: list[int] = self._resolve_eos_token_ids()

    def _resolve_eos_token_ids(self) -> list[int]:
        """Build the full set of token ids that should stop generation.

        Qwen3's chat template ends a turn with ``<|im_end|>``, which
        is not always the same id as ``tokenizer.eos_token_id``.
        Without both, ``generate()`` can run past the end of the
        assistant's turn and start hallucinating further turns.

        Returns:
            De-duplicated list of stop token ids, always containing
            at least ``eos_token_id``.
        """
        eos_ids = [self._tokenizer.eos_token_id]
        im_end_id = self._tokenizer.convert_tokens_to_ids("<|im_end|>")
        if (
            im_end_id is not None
            and im_end_id != self._tokenizer.unk_token_id
        ):
            eos_ids.append(im_end_id)
        return list(dict.fromkeys(eos_ids))  # de-dup, keep order

    def _read_source_text(self, source: MinimalSource) -> str | None:
        """Read one source's chunk text back from the corpus on disk.

        Args:
            source: The retrieved source location to read.

        Returns:
            The chunk's text, or ``None`` if the file is missing or
            unreadable — callers skip such sources instead of
            failing the whole generation.
        """
        try:
            content = Path(source.file_path).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            return None
        start, end = source.first_character_index, source.last_character_index
        return content[start:end]

    def _build_prompt(self, question: str, sources: list[MinimalSource]) -> str:
        """Assemble a grounded prompt from readable sources."""
        context_blocks: list[str] = []
        used_tokens = 0

        for source in sources:
            text = self._read_source_text(source)

            if not text:
                continue

            block = f"Source: {source.file_path}\n{text}"
            block_tokens = len(self._tokenizer.encode(block))

            if used_tokens + block_tokens > _MAX_CONTEXT_TOKENS:
                break

            context_blocks.append(block)
            used_tokens += block_tokens

        fallback = "(no readable source found)"

        context = (
            "\n\n---\n\n".join(context_blocks)
            if context_blocks
            else fallback
        )

        return (
            "Context:\n"
            f"{context}\n\n"
            "Question:\n"
            f"{question}"
        )

    def _build_input_ids(self, prompt: str) -> torch.Tensor:
        """Build tokenized input IDs from a system prompt and user prompt.

        Args:

            prompt: The user's prompt to include in the chat input.

        Returns:

            A PyTorch tensor containing the token IDs generated from the

            formatted chat prompt.

        """
        messages = [
            {
                "role": "system",
                "content": _SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": prompt,
            },
        ]

        text = self._tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True,
            enable_thinking=False,
        )

        return self._tokenizer(
            text,
            return_tensors="pt",
        ).input_ids

    def generate(self, question: str, sources: list[MinimalSource]) -> str:
        """Generate a grounded answer for a question from its retrieved sources.

        Args:
            question: The natural-language question.
            sources: Retrieved source locations to ground the
                answer in. Sources that can no longer be read from
                disk are silently skipped rather than failing
                generation outright.

        Returns:
            A natural-language answer: coherent, grounded in the
            readable subset of ``sources``, on point. If no source
            is readable, the model is explicitly told so and will
            say it cannot answer from context.
        """
        prompt = self._build_prompt(question, sources)
        input_ids = self._build_input_ids(prompt)

        with torch.no_grad():
            output = self._model.generate(
                input_ids,
                max_new_tokens=_MAX_NEW_TOKENS,
                do_sample=False,
                eos_token_id=self._eos_token_ids,
                pad_token_id=self._tokenizer.eos_token_id,
                temperature=None,
            )

        prompt_length = input_ids.shape[-1]

        generated_tokens = output[0][prompt_length:]

        answer = self._tokenizer.decode(
            generated_tokens,
            skip_special_tokens=True,
        )

        answer = _clean_answer(answer)

        return answer


def _clean_answer(answer: str) -> str:
    """Remove Qwen reasoning and formatting artifacts."""
    answer = answer.strip()

    if "<think>" in answer:
        answer = answer.split("<think>", 1)[0].strip()

    if "</think>" in answer:
        answer = answer.split("</think>", 1)[-1].strip()

    for prefix in [
        "Answer:",
        "The answer is:",
        "So, the answer is:",
    ]:
        if answer.startswith(prefix):
            answer = answer[len(prefix):].strip()

    return answer
