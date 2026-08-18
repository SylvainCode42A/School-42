"""Pydantic data models exchanged between the RAG pipeline stages.

These models are defined exactly as required by the subject
(section VI.4 - Data Models). They can be extended with extra
fields if the implementation requires it, but the base contract
(field names and types) must not be broken: the moulinette
validates against it.
"""

from __future__ import annotations

import uuid
from typing import List

from pydantic import BaseModel, Field


class MinimalSource(BaseModel):
    """A single source location inside the indexed corpus.

    Attributes:
        file_path: Path to the source file, relative to the project
            root and written exactly as in the ingested corpus
            (e.g. ``data/raw/vllm-0.10.1/docs/features/lora.md``).
            Compared verbatim by the grader.
        first_character_index: Starting character position of the
            chunk within the file.
        last_character_index: Ending character position of the
            chunk within the file. The span must never exceed
            ``max_context_length`` (2000 characters by default).
    """

    file_path: str
    first_character_index: int
    last_character_index: int


class UnansweredQuestion(BaseModel):
    """A question without its ground-truth answer yet.

    Attributes:
        question_id: Unique identifier, auto-generated if omitted.
        question: The natural-language question text.
    """

    question_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    question: str


class AnsweredQuestion(UnansweredQuestion):
    """A question paired with its ground-truth sources and answer.

    Attributes:
        sources: The reference sources that ground the answer.
        answer: The reference natural-language answer.
    """

    sources: List[MinimalSource]
    answer: str


class RagDataset(BaseModel):
    """A dataset of RAG questions, answered or not.

    Attributes:
        rag_questions: List of questions, each either answered or
            unanswered.
    """

    rag_questions: List["AnsweredQuestion | UnansweredQuestion"]


class MinimalSearchResults(BaseModel):
    """Retrieval output for a single question.

    Attributes:
        question_id: Identifier matching the originating question.
        question: The natural-language question text.
        retrieved_sources: Ranked list of retrieved source locations.
    """

    question_id: str
    question: str
    retrieved_sources: List[MinimalSource]


class MinimalAnswer(MinimalSearchResults):
    """Retrieval output enriched with a generated answer.

    Attributes:
        answer: The natural-language answer generated from the
            retrieved sources.
    """

    answer: str


class StudentSearchResults(BaseModel):
    """Output payload for search operations (index -> search_dataset).

    Attributes:
        search_results: One entry per question in the dataset.
        k: Number of results requested per question.
    """

    search_results: List[MinimalSearchResults]
    k: int


class StudentSearchResultsAndAnswer(BaseModel):
    """Output payload for answer generation (answer_dataset).

    Attributes:
        search_results: One entry per question, with its answer.
        k: Number of results requested per question.
    """

    search_results: List[MinimalAnswer]
    k: int
