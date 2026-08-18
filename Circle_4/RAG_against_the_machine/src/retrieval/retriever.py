"""Retrieval: search the persisted index for the top-k relevant sources."""

from __future__ import annotations

import pickle
from pathlib import Path
from collections.abc import Sequence

from rank_bm25 import BM25Okapi

from src.indexing.indexer import INDEX_FILENAME, ChunkMetadata
from src.models import MinimalSource
from src.utils import tokenize

# Small additive bonus per query token that also appears in the chunk's
# source filename. Pure BM25 only scores chunk-text overlap, so a highly
# relevant file whose most descriptive words live in its *name* (e.g.
# ``openai_compatible_server.md``) can otherwise rank behind less relevant
# chunks that happen to repeat query words in their body.
_FILENAME_BOOST_PER_MATCH = 2


class Retriever:
    """Loads the persisted index and answers top-k queries against it.

    Implements BM25 (rank_bm25's ``BM25Okapi``), one of the two
    lexical methods required by the subject.
    """

    def __init__(self, processed_dir: Path) -> None:
        """Load the index built by ``Indexer``.

        Args:
            processed_dir: Directory holding the persisted index
                (``data/processed/``).

        Raises:
            FileNotFoundError: If no index has been built yet under
                ``processed_dir`` (run ``index`` first).
        """
        index_path = processed_dir / INDEX_FILENAME
        if not index_path.exists():
            raise FileNotFoundError(
                f"no index found at {index_path} — run the `index` command first"
            )
        with index_path.open("rb") as handle:
            payload = pickle.load(handle)
        self._bm25: BM25Okapi = payload["bm25"]
        self._chunks: list[ChunkMetadata] = payload["chunks"]
        # Precomputed once at load time: the tokenized filename (stem only,
        # separators normalised) for each chunk, used for the boost below.
        self._filename_tokens: list[set[str]] = [
            set(tokenize(Path(chunk.file_path).stem.replace("_", " ").replace("-", " ")))
            for chunk in self._chunks
        ]

    def _boosted_scores(self, query_tokens: list[str], raw_scores: Sequence[float]) -> list[float]:
        """Nudge raw BM25 scores upward on filename term overlap.

        Args:
            query_tokens: Tokenized query.
            raw_scores: BM25 scores, one per indexed chunk, same
                order as ``self._chunks``.

        Returns:
            Boosted scores, same length and order as ``raw_scores``.
            The underlying BM25 ranking is preserved; this only
            breaks ties and near-ties in favour of filename matches.
        """
        query_set = set(query_tokens)
        boosted: list[float] = []
        for score, fname_tokens in zip(raw_scores, self._filename_tokens):
            overlap = len(query_set & fname_tokens)
            boosted.append(float(score) + _FILENAME_BOOST_PER_MATCH * overlap)
        return boosted

    def search(self, query: str, k: int) -> list[MinimalSource]:
        """Return the top-k most relevant source locations for a query.

        Args:
            query: The natural-language (or code-like) question.
            k: Number of results to return.

        Returns:
            Ranked list of ``MinimalSource``, at most ``k`` long
            (fewer if the corpus has fewer chunks, or if ``k`` <= 0
            or ``query`` carries no usable tokens — both handled as
            an empty result rather than an error). Chunks with zero
            lexical relevance are only included if there are not
            enough relevant chunks to fill ``k``.
        """
        if k <= 0:
            return []
        query_tokens = tokenize(query)
        if not query_tokens:
            return []

        raw_scores = self._bm25.get_scores(query_tokens)
        scores = self._boosted_scores(query_tokens, raw_scores)

        ranked_indices = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
        nonzero_indices = [i for i in ranked_indices if scores[i] > 0]
        zero_indices = [i for i in ranked_indices if scores[i] <= 0]
        top_indices = (nonzero_indices + zero_indices)[:k]

        return [
            MinimalSource(
                file_path=self._chunks[i].file_path,
                first_character_index=self._chunks[i].first_character_index,
                last_character_index=self._chunks[i].last_character_index,
            )
            for i in top_indices
        ]
