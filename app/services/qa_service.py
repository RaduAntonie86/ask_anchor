
from app.domain.models import Answer
from app.retrieval.interfaces import Retriever
from app.generation.interfaces import AnswerGenerator

class QAService:
    """
    Application service responsible for coordinating
    question answering using retrieval and generation.
    """

    def __init__(
        self,
        retriever: Retriever,
        generator: AnswerGenerator
    ):
        self.retriever = retriever
        self.generator = generator

    def answer_question(
        self,
        question: str,
        language: str = "en",
        top_k: int = 3
    ) -> Answer:
        """
        Retrieves relevant passages and generates an answer.
        """

        if not question.strip():
            raise ValueError("Question cannot be empty.")

        if language not in ("en", "ro"):
            raise ValueError("Language must be 'en' or 'ro'.")

        if top_k < 1:
            raise ValueError("top_k must be at least 1.")

        retrieved_results = self.retriever.search(
            query=question,
            top_k=top_k,
            language=language
        )

        if not retrieved_results:
            return Answer(
                question=question,
                answer=(
                    "I cannot provide a reliable answer based "
                    "on the available programme documents."
                    if language == "en"
                    else
                    "Nu pot oferi un răspuns sigur pe baza "
                    "documentelor disponibile ale programului."
                ),
                citations=[],
                abstained=True,
                language=language,
                abstention_reason="No relevant evidence was retrieved."
            )

        return self.generator.generate(
            question=question,
            retrieved_passages=retrieved_results,
            language=language
        )
