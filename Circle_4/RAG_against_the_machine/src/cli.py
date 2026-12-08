"""Command-Line Interface, built with Python Fire.

Invoked as: uv run python -m src <command> [options]

Required commands (section VI.6):
    index, search, search_dataset, answer, answer_dataset, evaluate

Every command catches its own failure modes (missing files,
malformed JSON, invalid pydantic payloads, model-loading errors)
and exits cleanly with a message on stderr instead of raising an
unhandled traceback, per the subject's CLI requirements.
"""

from __future__ import annotations

import sys
import uuid
from pathlib import Path

from pydantic import ValidationError
from tqdm import tqdm

from src.evaluation.evaluator import evaluate_recall_at_k
from src.generation.generator import Generator
from src.indexing.indexer import Indexer
from src.models import (
    MinimalAnswer,
    MinimalSearchResults,
    RagDataset,
    StudentSearchResults,
    StudentSearchResultsAndAnswer,
)
from src.retrieval.retriever import Retriever
from src.utils import read_json, write_json

_RAW_DIR = Path("data/raw")
_PROCESSED_DIR = Path("data/processed")


def _fail(message: str) -> None:
    """Print an error to stderr and exit with a non-zero status.

    Args:
        message: Human-readable description of what went wrong.
    """
    print(f"Error: {message}", file=sys.stderr)
    raise SystemExit(1)


class Cli:
    """Root Fire command group exposing the RAG pipeline stages."""

    def index(self, max_chunk_size: int = 2000) -> None:
        """Ingest data/raw/ and build the index under data/processed/.

        Args:
            max_chunk_size: Hard upper bound on chunk length in
                characters (never exceeded).
        """
        try:
            indexer = Indexer(
                raw_dir=_RAW_DIR, processed_dir=_PROCESSED_DIR, max_chunk_size=max_chunk_size
            )
            indexer.build()
        except (FileNotFoundError, ValueError, RuntimeError) as exc:
            _fail(f"indexing failed: {exc}")
            return
        print(f"Ingestion complete! Indices saved under {_PROCESSED_DIR}/")

    def search(self, query: str, k: int = 10) -> None:
        """Return the top-k sources for a single query.

        Args:
            query: The natural-language question.
            k: Number of results to return.
        """
        try:
            retriever = Retriever(_PROCESSED_DIR)
            sources = retriever.search(query, k)
        except FileNotFoundError as exc:
            _fail(str(exc))
            return
        result = MinimalSearchResults(
            question_id=str(uuid.uuid4()), question=query, retrieved_sources=sources
        )
        print(result.model_dump_json(indent=2))

    def search_dataset(self, dataset_path: str, k: int = 10, save_directory: str = "") -> None:
        """Run search over a whole dataset, writing a StudentSearchResults JSON file.

        Args:
            dataset_path: Path to the input dataset JSON
                (UnansweredQuestion or AnsweredQuestion list).
            k: Number of results per question.
            save_directory: Directory to write the output JSON into.
                Must be scoped by dataset (UnansweredQuestions vs
                AnsweredQuestions) by the caller.
        """
        if not save_directory:
            _fail("--save_directory is required")
            return
        try:
            raw = read_json(Path(dataset_path))
            dataset = RagDataset.model_validate(raw)
            retriever = Retriever(_PROCESSED_DIR)
        except (FileNotFoundError, ValueError, ValidationError) as exc:
            _fail(f"could not start search_dataset: {exc}")
            return

        results = []
        for question in tqdm(dataset.rag_questions, desc="Searching dataset", unit="question"):
            sources = retriever.search(question.question, k)
            results.append(
                MinimalSearchResults(
                    question_id=question.question_id,
                    question=question.question,
                    retrieved_sources=sources,
                )
            )

        output = StudentSearchResults(search_results=results, k=k)
        output_path = Path(save_directory) / Path(dataset_path).name
        write_json(output_path, output.model_dump())
        print(f"Saved student_search_results to {output_path}")

    def answer(self, query: str, k: int = 10) -> None:
        """Answer a single query using the retrieved context.

        Args:
            query: The natural-language question.
            k: Number of sources to retrieve and ground the answer
                in.
        """
        try:
            retriever = Retriever(_PROCESSED_DIR)
            sources = retriever.search(query, k)
            generator = Generator()
            answer_text = generator.generate(query, sources)
        except (FileNotFoundError, RuntimeError) as exc:
            _fail(str(exc))
            return
        result = MinimalAnswer(
            question_id=str(uuid.uuid4()),
            question=query,
            retrieved_sources=sources,
            answer=answer_text,
        )
        print(result.model_dump_json(indent=2))

    def answer_dataset(self, student_search_results_path: str, save_directory: str = "") -> None:
        """Generate answers for a dataset, producing a StudentSearchResultsAndAnswer JSON file.

        Args:
            student_search_results_path: Path to a previously
                produced ``StudentSearchResults`` JSON file.
            save_directory: Directory to write the output JSON into.
        """
        if not save_directory:
            _fail("--save_directory is required")
            return
        try:
            raw = read_json(Path(student_search_results_path))
            search_results = StudentSearchResults.model_validate(raw)
            generator = Generator()
        except (FileNotFoundError, ValueError, ValidationError, RuntimeError) as exc:
            _fail(f"could not start answer_dataset: {exc}")
            return

        print(f"Loaded {len(search_results.search_results)} questions")
        answered = []
        entries = search_results.search_results
        for entry in tqdm(entries, desc="Generating answers", unit="question"):
            answer_text = generator.generate(entry.question, entry.retrieved_sources)
            answered.append(
                MinimalAnswer(
                    question_id=entry.question_id,
                    question=entry.question,
                    retrieved_sources=entry.retrieved_sources,
                    answer=answer_text,
                )
            )
        print(f"Processed {len(answered)} of {len(search_results.search_results)} questions")

        output = StudentSearchResultsAndAnswer(search_results=answered, k=search_results.k)
        output_path = Path(save_directory) / Path(student_search_results_path).name
        write_json(output_path, output.model_dump())
        print(f"Saved student_search_results_and_answer to {output_path}")

    def evaluate(
        self,
        student_search_results_path: str,
        dataset_path: str,
        k: int = 10,
    ) -> None:
        """Report the student's own recall@k against a ground-truth dataset.

        This is for local iteration only; it must never import or
        call the moulinette.

        Args:
            student_search_results_path: Path to the student's
                ``StudentSearchResults`` JSON output.
            dataset_path: Path to the ground-truth ``AnsweredQuestions``
                dataset.
            k: Cutoff to evaluate recall at.
        """
        try:
            student_raw = read_json(Path(student_search_results_path))
            student_results = StudentSearchResults.model_validate(student_raw)
            ground_truth_raw = read_json(Path(dataset_path))
            ground_truth = RagDataset.model_validate(ground_truth_raw)
        except (FileNotFoundError, ValueError, ValidationError) as exc:
            _fail(f"could not evaluate: {exc}")
            return

        metrics = evaluate_recall_at_k(student_results, ground_truth, k)
        for name, value in metrics.items():
            print(f"{name}: {value:.3f}")


def main() -> None:
    """Entry point: `uv run python -m src <command> [options]`."""
    import sys
    import fire

    if len(sys.argv) == 1:
        print("""
            RAG against the machine

            Usage:
                uv run python -m src <command> [options]

            Commands:
                index
                search
                search_dataset
                answer
                answer_dataset
                evaluate
            """)
        return

    fire.Fire(Cli)
