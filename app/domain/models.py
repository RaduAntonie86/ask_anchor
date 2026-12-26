
from datetime import date
from pydantic import BaseModel, Field

class Passage(BaseModel):
    """A text passage extracted from an approved document."""

    passage_id: str
    document_id: str
    document_title: str
    content: str

    published_date: date | None = None
    version: str
    section: str
    language: str
    permission: str

class RetrievalResult(BaseModel):
    """A passage returned by a retrieval component."""

    passage: Passage
    score: float

class Citation(BaseModel):
    """Evidence supporting a factual statement."""

    passage_id: str
    document_title: str
    version: str
    supporting_text: str


class Answer(BaseModel):
    """Final response returned to the user."""

    question: str
    answer: str

    citations: list[Citation] = Field(default_factory=list)

    abstained: bool = False
    language: str
    abstention_reason: str | None = None
