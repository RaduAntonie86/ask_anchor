
from unittest.mock import Mock

import pytest

from app.services.qa_service import QAService
from app.domain.models import Answer

def test_qa_service_generates_answer():
    retriever = Mock()
    generator = Mock()

    retrieved_results = [Mock()]
    retriever.search.return_value = retrieved_results

    expected_answer = Answer(
        question="What is the programme about?",
        answer="The programme focuses on applied AI.",
        citations=[],
        abstained=False,
        language="en"
    )

    generator.generate.return_value = expected_answer

    service = QAService(retriever, generator)

    result = service.answer_question(
        "What is the programme about?"
    )

    assert result == expected_answer

    retriever.search.assert_called_once()
    generator.generate.assert_called_once_with(
        question="What is the programme about?",
        retrieved_passages=retrieved_results,
        language="en"
    )


def test_qa_service_abstains_when_no_passages_found():
    retriever = Mock()
    generator = Mock()

    retriever.search.return_value = []

    service = QAService(retriever, generator)

    result = service.answer_question(
        "What are the admission requirements?"
    )

    assert result.abstained is True
    assert result.citations == []
    generator.generate.assert_not_called()


def test_qa_service_rejects_empty_question():
    service = QAService(Mock(), Mock())

    with pytest.raises(ValueError):
        service.answer_question("")


def test_qa_service_rejects_invalid_language():
    service = QAService(Mock(), Mock())

    with pytest.raises(ValueError):
        service.answer_question(
            "What is the programme?",
            language="fr"
        )
