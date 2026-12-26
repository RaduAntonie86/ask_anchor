
from abc import ABC, abstractmethod

from app.domain.models import RetrievalResult

class Retriever(ABC):
    """
    Interface for retrieving relevant passages.
    """

    @abstractmethod
    def search(
        self,
        query: str,
        top_k: int = 3,
        language: str | None = None
    ) -> list[RetrievalResult]:
        """
        Search for relevant passages.

        Args:
            query: User question.
            top_k: Maximum number of results.
            language: Optional question language.

        Returns:
            Ranked retrieval results.
        """
        pass
