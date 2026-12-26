
from abc import ABC, abstractmethod
from pathlib import Path

from app.domain.models import Passage

class DocumentIngestor(ABC):
    """
    Interface for extracting passages
    from approved programme documents.
    """

    @abstractmethod
    def ingest(self, source_directory: Path) -> list[Passage]:
        """
        Load approved documents and extract passages.

        Args:
            source_directory: Directory containing source documents.

        Returns:
            A list of passages preserving document metadata.
        """
        pass
