
import pytest

from app.ingestion.interfaces import DocumentIngestor
from app.retrieval.interfaces import Retriever
from app.generation.interfaces import AnswerGenerator
from app.evaluation.interfaces import Evaluator

def test_interfaces_are_abstract():

    with pytest.raises(TypeError):
        DocumentIngestor()

    with pytest.raises(TypeError):
        Retriever()

    with pytest.raises(TypeError):
        AnswerGenerator()

    with pytest.raises(TypeError):
        Evaluator()
