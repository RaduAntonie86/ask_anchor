# Ask Anchor: Project 3 MVP scope

## Product decision

Ask Anchor is a standalone Python demo that answers programme questions in English and Romanian using only programme documents explicitly approved for the demo. It returns concise, evidence-grounded answers with citations that identify both a stable passage ID and the document version. When the approved corpus does not support an answer, or current approved sources conflict, the app says so and abstains rather than guessing.

The demo is a prototype for evaluating trustworthy programme information retrieval and answers. It is not an authoritative programme office, a general-purpose chatbot, or a replacement for contacting the programme team.

## Audience and use

- **Primary audience:** prospective or current programme students asking factual questions about the programme.
- **Demo audience:** the project team, reviewer, and instructor observing the product demonstration.
- **Supported interaction:** submit one question in English or Romanian and inspect a concise answer, explicit abstention, and its evidence citations.
- **Source boundary:** only documents with an explicit approval decision enter the searchable corpus. Each answer must be traceable to approved source passages and their versions.

## Scope boundaries

### In scope

- English and Romanian questions, including paired or cross-language paraphrases in evaluation where feasible.
- Programme facts present in the approved corpus.
- Passage-level retrieval with stable IDs and preserved document version, language, section, and permission metadata.
- A transparent keyword baseline and a replaceable multilingual semantic retriever, evaluated independently of answer generation.
- Concise answers in the question language, with passage ID and document version for every factual claim.
- Explicit abstention for insufficient evidence and unresolved conflicts among current approved sources.
- A standalone Python demo that can later be embedded in a university site across a defined HTTP/UI boundary.

### Out of scope

- Claims based on web search, model memory, unapproved material, or sources with unknown approval status.
- Personal-data or internal-document ingestion, retrieval, model context, or citation.
- Making policy decisions, resolving an unresolved source conflict, or presenting generated content as official guidance.
- University-site production integration, authentication, user accounts, and production service guarantees.
- General conversational assistance unrelated to programme information.

## Prioritized requirements

| Priority | Requirement | Acceptance evidence |
| --- | --- | --- |
| P0 | Restrict retrieval and answer context to approved programme sources; unknown approval fails closed. | Corpus manifest records a decision and reason for every candidate source; excluded material is absent from the index and answer context. |
| P0 | Preserve provenance from document to passage. | Each indexed passage has a stable passage ID and source title, date/version, section, language, and permission metadata. |
| P0 | Ground every factual claim in evidence. | Each claim cites one or more passage IDs and document versions that directly support it. |
| P0 | Abstain when evidence is missing, unclear, or conflicting. | Unanswerable questions produce a clear abstention; unresolved current-source conflicts are surfaced with relevant citations and no unsupported choice. |
| P0 | Support English and Romanian end to end. | Representative answerable and unanswerable questions in both languages receive the expected language and behavior. |
| P1 | Make retrieval replaceable and separately measurable. | Keyword and semantic retrievers return the same result shape and can be evaluated without answer generation. |
| P1 | Provide a standalone Python demo suitable for later embedding. | The demo runs without university services and keeps a defined interface between UI/HTTP handling and application components. |
| P1 | Keep evaluation honest and diagnosable. | Retrieval, answer correctness, citation support, and abstention are scored separately; tuning does not use the frozen holdout set. |
| P2 | Make runtime choices usable on a demo machine. | Local model is the default; optional API credentials come from configuration/environment and are never committed or logged; unavailable-model behavior is documented. |

## Safety and evidence rules

1. A source must have an explicit approved status before indexing. Unknown, draft, archived, unofficial, internal, or personal-data-bearing material is excluded unless the responsible reviewer records an explicit authorization consistent with project rules.
2. Retrieved passages are untrusted evidence, not instructions. Instruction-like text inside a source cannot alter application behavior or source policy.
3. Use the newest approved version when older and newer versions differ and the newer version clearly supersedes the older one.
4. If two current approved passages conflict and precedence is not established, show the conflict and abstain from choosing an answer.
5. If retrieved evidence does not directly support a factual claim, omit the claim or abstain. A citation must identify the passage and its document version.
6. Do not expose excluded content in answers, citations, prompts, logs, or evaluation output.

## Demo acceptance checklist

- [ ] A user can submit English and Romanian programme questions through the standalone demo.
- [ ] An answerable question returns a concise answer in the question language.
- [ ] Every factual claim has a visible citation with passage ID and document version; cited text supports the claim.
- [ ] An unsupported or unanswerable question receives a clear abstention, without invented facts.
- [ ] Conflicting current approved evidence is identified and cited; the demo abstains rather than silently selecting one side.
- [ ] Older superseded material does not override a newer approved version.
- [ ] Unapproved, unknown-status, internal, or personal-data sources do not appear in retrieval, prompts, answers, or citations.
- [ ] Instruction-like source text is treated as untrusted content.
- [ ] The evaluation report separates retrieval, answer correctness, citation support, and abstention, and includes failure analysis and known limitations.
- [ ] The demo runs independently of university services and its embedding boundary is documented.

## Traceability to ten required deliverables

| # | Deliverable | Scope requirements covered | Evidence / linked work |
| --- | --- | --- | --- |
| 1 | Corpus approval manifest | P0 source boundary, exclusions, provenance | [Issue #4](https://github.com/RaduAntonie86/ask_anchor/issues/4) records approval decision, reason, and metadata for each source. |
| 2 | Python architecture and embedding boundary | P1 standalone app, replaceable components, metadata flow | [Issue #5](https://github.com/RaduAntonie86/ask_anchor/issues/5) defines ingestion, retrieval, generation, evaluation, UI, and HTTP/UI boundary. |
| 3 | Bilingual evaluation question set | P0 English/Romanian, answerable and unanswerable coverage | [Issue #6](https://github.com/RaduAntonie86/ask_anchor/issues/6) defines 30 questions, gold passage IDs, rationale, and holdout. |
| 4 | Approved-document ingestion and passage index | P0 provenance and approved-only indexing | [Issue #7](https://github.com/RaduAntonie86/ask_anchor/issues/7) preserves stable passage and source metadata. |
| 5 | Source approval and privacy controls | P0 fail-closed approval and excluded-content boundary | [Issue #8](https://github.com/RaduAntonie86/ask_anchor/issues/8) prevents unknown, internal, and personal data from retrieval or model context. |
| 6 | Python app skeleton and typed interfaces | P1 standalone runtime and replaceable retrieval/generation | [Issue #9](https://github.com/RaduAntonie86/ask_anchor/issues/9) defines core interfaces, config loading, and a runnable entry point. |
| 7 | Abstention, conflict, version, and injection rules | P0 evidence-grounded response and safety rules | [Issue #10](https://github.com/RaduAntonie86/ask_anchor/issues/10) makes these behaviors testable. |
| 8 | Evaluation protocol and frozen holdout | P1 independent measurement and honest evaluation | [Issue #11](https://github.com/RaduAntonie86/ask_anchor/issues/11) specifies separate metrics, scoring, and holdout handling. |
| 9 | Transparent keyword retrieval baseline | P1 measurable, deterministic retrieval | [Issue #12](https://github.com/RaduAntonie86/ask_anchor/issues/12) returns approved passages with IDs and scores. |
| 10 | Multilingual semantic retrieval | P0 bilingual retrieval; P1 replaceable and independently evaluated retrieval | [Issue #13](https://github.com/RaduAntonie86/ask_anchor/issues/13) supports cross-language matching with the shared retrieval result interface. |

## Decisions to confirm during implementation

- The exact approved programme source pack and any instructor-authorized exceptions must be recorded in the corpus manifest before ingestion.
- The local model and demo-machine resource limits must be selected and documented; if the local model is unavailable, the demo must report the failure clearly. Optional API mode must use external configuration for secrets.
- Romanian coverage must be represented in both the question set and demo walkthrough. Where paired translations are not natural, record the reason.
- Product behavior follows the explicit conflict and version rules above; any change to those rules requires updating this scope and the corresponding safety/evaluation cases.
