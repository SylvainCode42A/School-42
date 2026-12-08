"""Small shared utilities used across the pipeline stages."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

# Matches runs of letters/digits, treating underscores and hyphens as
# separators (unlike a plain ``\w+``, which would keep ``openai_server``
# glued together as one token).
_WORD_PATTERN = re.compile(r"[A-Za-z0-9]+")
# Boundary inside an identifier where a lowercase letter or digit is
# immediately followed by an uppercase letter, e.g. the "AS" in
# "openAIServer" -> splits camelCase / PascalCase identifiers.
_CAMEL_BOUNDARY = re.compile(r"(?<=[a-z0-9])(?=[A-Z])")


def tokenize(text: str) -> list[str]:
    """Lowercase word tokenizer shared by indexing and retrieval.

    Both sides of the lexical search (documents at index time,
    queries at search time) must tokenize identically or BM25
    scores become meaningless.

    Beyond plain word-splitting, this also breaks apart common code
    identifier styles so that ``openai_server``, ``openai-server``
    and ``OpenAIServer`` all contribute comparable tokens instead of
    being treated as three unrelated words.

    Args:
        text: Raw text to tokenize.

    Returns:
        Lowercased word tokens, in order. Empty list for text with
        no word characters.
    """
    tokens: list[str] = []
    for raw_word in _WORD_PATTERN.findall(text):
        for part in _CAMEL_BOUNDARY.sub(" ", raw_word).split():
            tokens.append(part.lower())
    return tokens


def read_json(path: Path) -> Any:
    """Read and parse a JSON file, raising a clear error on failure.

    Args:
        path: Path to the JSON file.

    Returns:
        The parsed JSON value.

    Raises:
        FileNotFoundError: If ``path`` does not exist.
        ValueError: If ``path`` exists but is not valid JSON.
    """
    if not path.exists():
        raise FileNotFoundError(f"no such file: {path}")
    try:
        with path.open("r", encoding="utf-8") as handle:
            return json.load(handle)
    except json.JSONDecodeError as exc:
        raise ValueError(f"malformed JSON in {path}: {exc}") from exc


def write_json(path: Path, payload: dict[str, Any]) -> None:
    """Write a JSON-serialisable payload to disk, creating parent dirs.

    Args:
        path: Destination file path.
        payload: JSON-serialisable content to write.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2, ensure_ascii=False)
