
# Ask Anchor – Software Architecture

## 1. Project Overview

Ask Anchor is an evidence-grounded programme assistant
designed to answer questions from incoming Applied AI
students.

The system retrieves information exclusively from
approved programme documents and provides citations
for factual answers.

It supports English and Romanian questions and
explicitly abstains when sufficient evidence is
unavailable.

## 2. Technology Stack

- Python 3.13
- FastAPI – Backend REST API
- Pydantic – Data validation and domain models
- HTML, CSS and JavaScript – Frontend
- Pytest – Automated testing

## 3. Main Components

### 3.1 Ingestion
Responsible for loading approved documents,
extracting text and creating metadata-preserving passages.

### 3.2 Retrieval
Responsible for finding relevant passages.
Supports replaceable keyword and semantic retrieval
implementations.

### 3.3 Generation
Responsible for producing concise answers using
retrieved evidence and providing citations.

### 3.4 Evaluation
Responsible for measuring retrieval and answer quality.

### 3.5 API
Exposes application functionality through HTTP endpoints.

### 3.6 Application Service
Coordinates the question-answering workflow.

### 3.7 Frontend
Provides a standalone bilingual user interface.

## 4. Architectural Principles

- Separation of concerns
- Replaceable retrieval and generation components
- Explicit evidence and provenance
- Independent frontend and backend
- Local-first model configuration
- Testable component interfaces
