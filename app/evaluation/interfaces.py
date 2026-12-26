
from abc import ABC, abstractmethod

from app.domain.models import Answer, RetrievalResult

class Evaluator(ABC):
    """
    Interface for evaluating retrieval and answer quality.
    """

    @abstractmethod
    def evaluate(
        self,
        question: str,
        expected_passage_ids: list[str],
        retrieved_results: list[RetrievalResult],
        answer: Answer
    ) -> dict[str, float]:
        """
        Evaluate retrieval and answer quality.

        Args:
            question: Evaluation question.
            expected_passage_ids: Gold passage IDs.
            retrieved_results: Retrieved passages.
            answer: Generated answer.

        Returns:
            Evaluation metrics.
        """
        pass
