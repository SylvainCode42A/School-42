"""Shared building blocks for the two chunking strategies."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class RawChunk:
    """An unindexed chunk of text extracted from a source file.

    Attributes:
        file_path: Path to the source file, relative to the project
            root, exactly as it must appear in ``MinimalSource``.
        text: The chunk's raw text content.
        first_character_index: Starting character offset in the
            original file.
        last_character_index: Ending character offset in the
            original file.
    """

    file_path: str
    text: str
    first_character_index: int
    last_character_index: int


def sliding_window_chunks(
    file_path: str,
    content: str,
    start_offset: int,
    max_chunk_size: int,
) -> list[RawChunk]:
    """Split a span of text into fixed-size, non-overlapping chunks.

    Used as a fallback whenever a syntactic/structural unit (a
    Python statement, a Markdown section) is still larger than
    ``max_chunk_size`` on its own, or when a file has no exploitable
    structure at all (unparsable Python, headless Markdown/text).

    Args:
        file_path: Path of the source file, relative to the project
            root.
        content: The text span to split (not necessarily the whole
            file — the caller passes the sub-span that needs
            splitting).
        start_offset: Character offset of ``content[0]`` within the
            original file, so emitted chunks carry correct absolute
            offsets.
        max_chunk_size: Hard upper bound on chunk length in
            characters.

    Returns:
        A list of ``RawChunk`` covering ``content`` end to end,
        each at most ``max_chunk_size`` characters long. Empty
        input yields an empty list (no zero-length chunks).
    """
    if max_chunk_size <= 0:
        raise ValueError("max_chunk_size must be a positive integer")

    chunks: list[RawChunk] = []
    length = len(content)
    position = 0
    while position < length:
        end = min(position + max_chunk_size, length)
        piece = content[position:end]
        if piece.strip():
            chunks.append(
                RawChunk(
                    file_path=file_path,
                    text=piece,
                    first_character_index=start_offset + position,
                    last_character_index=start_offset + end,
                )
            )
        position = end
    return chunks
