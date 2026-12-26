
from abc import ABC, abstractmethod

from app.domain.models import Answer, RetrievalResult

class AnswerGenerator(ABC):
    """
    Interface for generating evidence-grounded answers.
    """

    @abstractmethod
    def generate(
        self,
        question: str,
        retrieved_passages: list[RetrievalResult],
        language: str
    ) -> Answer:
        """
        Generate an answer using retrieved evidence.

        Args:
            question: Original user question.
            retrieved_passages: Relevant retrieved passages.
            language: Response language (en or ro).

        Returns:
            An answer containing citations or abstention.
        """
        pass
