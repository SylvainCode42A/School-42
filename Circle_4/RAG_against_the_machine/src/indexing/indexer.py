"""Corpus indexing: walk data/raw/, chunk every file, persist the index."""

from __future__ import annotations

import pickle
from dataclasses import dataclass
from pathlib import Path

from rank_bm25 import BM25Okapi
from tqdm import tqdm

from src.chunking.markdown_chunker import chunk_markdown_file
from src.chunking.python_chunker import chunk_python_file
from src.utils import tokenize

_PYTHON_SUFFIXES = {".py"}
_MARKDOWN_SUFFIXES = {".md", ".markdown", ".rst", ".txt"}
INDEX_FILENAME = "index.pkl"


@dataclass
class ChunkMetadata:
    """Persisted, text-free description of one indexed chunk.

    The chunk's text itself is not stored: it is re-read from the
    original corpus file (``file_path`` + offsets) whenever it is
    actually needed, e.g. by the answer generator. Keeping only the
    metadata here is what lets the persisted index stay small and
    fast to load.
    """

    file_path: str
    first_character_index: int
    last_character_index: int


class Indexer:
    """Builds and persists the searchable index for the corpus.

    Not a pydantic model per the subject's Additional Requirements
    (service/orchestration classes do not have to be pydantic).
    """

    def __init__(self, raw_dir: Path, processed_dir: Path, max_chunk_size: int = 2000) -> None:
        """Initialise the indexer.

        Args:
            raw_dir: Directory containing the corpus to ingest
                (``data/raw/``).
            processed_dir: Directory where the built index is
                persisted (``data/processed/``).
            max_chunk_size: Hard upper bound on chunk length in
                characters, forwarded to both chunking strategies.

        Raises:
            FileNotFoundError: If ``raw_dir`` does not exist.
            ValueError: If ``max_chunk_size`` is not a positive
                integer.
        """
        if not raw_dir.exists():
            raise FileNotFoundError(f"corpus directory not found: {raw_dir}")
        if max_chunk_size <= 0:
            raise ValueError("max_chunk_size must be a positive integer")
        self.raw_dir = raw_dir
        self.processed_dir = processed_dir
        self.max_chunk_size = max_chunk_size

    def build(self) -> None:
        """Ingest ``raw_dir``, chunk every relevant file, persist the index.

        Unreadable or unsupported files are skipped rather than
        raising: a single bad file must not abort the whole
        indexing run.

        Raises:
            RuntimeError: If no chunk could be produced at all (an
                empty or entirely unsupported corpus).
        """
        files = [
            path
            for path in sorted(self.raw_dir.rglob("*"))
            if path.is_file() and path.suffix in (_PYTHON_SUFFIXES | _MARKDOWN_SUFFIXES)
        ]

        metadata: list[ChunkMetadata] = []
        tokenized_corpus: list[list[str]] = []

        for path in tqdm(files, desc="Indexing corpus", unit="file"):
            try:
                content = path.read_text(encoding="utf-8")
            except (OSError, UnicodeDecodeError):
                continue

            relative_path = path.as_posix()
            if path.suffix in _PYTHON_SUFFIXES:
                raw_chunks = chunk_python_file(relative_path, content, self.max_chunk_size)
            else:
                raw_chunks = chunk_markdown_file(relative_path, content, self.max_chunk_size)

            for chunk in raw_chunks:
                metadata.append(
                    ChunkMetadata(
                        file_path=chunk.file_path,
                        first_character_index=chunk.first_character_index,
                        last_character_index=chunk.last_character_index,
                    )
                )
                tokenized_corpus.append(tokenize(chunk.text))

        if not metadata:
            raise RuntimeError(f"no indexable Python or Markdown files found under {self.raw_dir}")

        bm25 = BM25Okapi(tokenized_corpus)

        self.processed_dir.mkdir(parents=True, exist_ok=True)
        index_path = self.processed_dir / INDEX_FILENAME
        with index_path.open("wb") as handle:
            pickle.dump({"bm25": bm25, "chunks": metadata}, handle)
