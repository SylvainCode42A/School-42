"""Chunking strategy for Python source files.

Splits Python code along syntactic boundaries (top-level functions,
classes, and statements) using the ``ast`` module, so a chunk stays
semantically coherent — a function is never cut in the middle just
because a character count was reached. Falls back to a plain
sliding window for files that fail to parse, or for statements that
are individually larger than ``max_chunk_size``.
"""

from __future__ import annotations

import ast

from src.chunking.common import RawChunk, sliding_window_chunks


def _line_start_offsets(content: str) -> list[int]:
    """Compute the character offset at which each line starts.

    Args:
        content: Full file content.

    Returns:
        ``offsets`` such that ``offsets[i]`` is the character index
        of the first character of line ``i + 1`` (1-indexed lines,
        matching ``ast`` node ``lineno``).
    """
    offsets = [0]
    for line in content.splitlines(keepends=True):
        offsets.append(offsets[-1] + len(line))
    return offsets


def _node_span(node: ast.stmt, line_offsets: list[int]) -> tuple[int, int]:
    """Compute the absolute character span covered by an AST statement.

    Args:
        node: A top-level statement node with position information.
        line_offsets: Result of ``_line_start_offsets`` for the file.

    Returns:
        ``(start, end)`` absolute character offsets.
    """
    end_lineno = node.end_lineno if node.end_lineno is not None else node.lineno
    end_col_offset = node.end_col_offset if node.end_col_offset is not None else 0
    start = line_offsets[node.lineno - 1] + node.col_offset
    end = line_offsets[end_lineno - 1] + end_col_offset
    return start, end


def chunk_python_file(
    file_path: str,
    content: str,
    max_chunk_size: int = 2000,
) -> list[RawChunk]:
    """Split a Python file's content into chunks.

    Top-level statements (imports, functions, classes, assignments,
    ...) are packed greedily into chunks up to ``max_chunk_size``,
    preserving their original source text (comments and blank lines
    included) so a chunk reads exactly like the file it came from.
    A single statement wider than ``max_chunk_size`` (e.g. a very
    long function) is split further with a sliding window.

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

    try:
        tree = ast.parse(content)
    except SyntaxError:
        return sliding_window_chunks(file_path, content, 0, max_chunk_size)

    line_offsets = _line_start_offsets(content)
    spans = [_node_span(node, line_offsets) for node in tree.body]
    if not spans:
        return sliding_window_chunks(file_path, content, 0, max_chunk_size)

    chunks: list[RawChunk] = []
    group_start, group_end = spans[0]
    for start, end in spans[1:]:
        if end - group_start <= max_chunk_size:
            group_end = end
            continue
        chunks.extend(_flush_group(file_path, content, group_start, group_end, max_chunk_size))
        group_start, group_end = start, end
    chunks.extend(_flush_group(file_path, content, group_start, group_end, max_chunk_size))
    return chunks


def _flush_group(
    file_path: str,
    content: str,
    group_start: int,
    group_end: int,
    max_chunk_size: int,
) -> list[RawChunk]:
    """Turn one accumulated group of statements into one or more chunks."""
    span_text = content[group_start:group_end]
    if len(span_text) <= max_chunk_size:
        if not span_text.strip():
            return []
        return [
            RawChunk(
                file_path=file_path,
                text=span_text,
                first_character_index=group_start,
                last_character_index=group_end,
            )
        ]
    return sliding_window_chunks(file_path, span_text, group_start, max_chunk_size)
