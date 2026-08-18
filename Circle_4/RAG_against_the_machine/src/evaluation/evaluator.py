"""Local recall@k evaluation, for the student's own iteration.

This is NOT the official grading path: the moulinette computes the
recall@k used during the defense independently. This module must
never be imported by, or call into, the moulinette.
"""

from __future__ import annotations

from src.models import AnsweredQuestion, MinimalSource, RagDataset, StudentSearchResults

_MIN_IOU = 0.05


def _iou(a: MinimalSource, b: MinimalSource) -> float:
    """Intersection-over-union of two character spans in the same file.

    Args:
        a: First source location.
        b: Second source location.

    Returns:
        0.0 if the spans are in different files or do not overlap;
        otherwise the IoU of the two character ranges.
    """
    if a.file_path != b.file_path:
        return 0.0
    start = max(a.first_character_index, b.first_character_index)
    end = min(a.last_character_index, b.last_character_index)
    overlap = max(0, end - start)
    if overlap == 0:
        return 0.0
    union = max(a.last_character_index, b.last_character_index) - min(
        a.first_character_index, b.first_character_index
    )
    if union <= 0:
        return 0.0
    return overlap / union


def _is_found(reference: MinimalSource, retrieved: list[MinimalSource]) -> bool:
    """Whether a ground-truth source counts as retrieved among the top-k results."""
    return any(_iou(reference, candidate) >= _MIN_IOU for candidate in retrieved)


def evaluate_recall_at_k(
    student_results: StudentSearchResults,
    ground_truth: RagDataset,
    k: int,
) -> dict[str, float]:
    """Compute recall@k of the student's retrieval against ground truth.

    Args:
        student_results: The student's own search output.
        ground_truth: The reference dataset with known correct
            sources per question. Questions without a ground-truth
            ``sources`` list (``UnansweredQuestion``) are skipped —
            there is nothing to score them against.
        k: Cutoff: only the first ``k`` retrieved sources per
            question are considered.

    Returns:
        ``{"recall@k": average_recall}``, where ``average_recall``
        is the mean per-question recall across every scoreable
        question. ``0.0`` if there is nothing to score.
    """
    ground_truth_by_id = {
        question.question_id: question
        for question in ground_truth.rag_questions
        if isinstance(question, AnsweredQuestion)
    }

    per_question_recall: list[float] = []
    for result in student_results.search_results:
        reference = ground_truth_by_id.get(result.question_id)
        if reference is None or not reference.sources:
            continue
        top_k_retrieved = result.retrieved_sources[:k]
        found = sum(1 for source in reference.sources if _is_found(source, top_k_retrieved))
        per_question_recall.append(found / len(reference.sources))

    if not per_question_recall:
        return {"recall@k": 0.0}
    return {"recall@k": sum(per_question_recall) / len(per_question_recall)}
