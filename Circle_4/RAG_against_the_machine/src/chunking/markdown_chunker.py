"""Chunking strategy for Markdown / text documentation files.

Splits Markdown along heading boundaries (#, ##, ###...), so a
chunk keeps its documentation context — the section it belongs to —
instead of being cut at an arbitrary character count. Falls back to
a sliding window for headless text and for sections still larger
than ``max_chunk_size`` on their own.
"""

from __future__ import annotations

import re

from src.chunking.common import RawChunk, sliding_window_chunks

_HEADING_PATTERN = re.compile(r"^#{1,6}\s+.+$", re.MULTILINE)


def chunk_markdown_file(
    file_path: str,
    content: str,
    max_chunk_size: int = 2000,
) -> list[RawChunk]:
    """Split a Markdown/text file's content into chunks.

    Args:
        file_path: Path of the file, relative to the project root,
            exactly as it must appear in the output.
        content: Full text content of the file.
        max_chunk_size: Hard upper bound on chunk length in
            characters. Never exceeded.

    Returns:
        A list of ``RawChunk``, ordered by their position in the
        file. Empty for an empty or whitespace-only file.
    """
    if not content.strip():
        return []

    heading_starts = [match.start() for match in _HEADING_PATTERN.finditer(content)]
    if not heading_starts:
        return sliding_window_chunks(file_path, content, 0, max_chunk_size)

    section_bounds: list[tuple[int, int]] = []
    if heading_starts[0] > 0:
        section_bounds.append((0, heading_starts[0]))
    for i, start in enumerate(heading_starts):
        end = heading_starts[i + 1] if i + 1 < len(heading_starts) else len(content)
        section_bounds.append((start, end))

    chunks: list[RawChunk] = []
    for start, end in section_bounds:
        section_text = content[start:end]
        if not section_text.strip():
            continue
        if len(section_text) <= max_chunk_size:
            chunks.append(
                RawChunk(
                    file_path=file_path,
                    text=section_text,
                    first_character_index=start,
                    last_character_index=end,
                )
            )
        else:
            chunks.extend(sliding_window_chunks(file_path, section_text, start, max_chunk_size))
    return chunks
