# Corpus review – Ask Anchor (issue #4)

Owner: @denisapopa1 (Reliability & Safety Officer) · Review date: 2026-12-30 · Peer review: pending

## Result
15 documents inspected: **10 approved** (59 passages), **5 excluded**. Other archive items (README, 3 CSV templates) are project material, not corpus sources, and are not indexed.

- Approved: files 01–09 and 12
- Excluded: 10 (archived), 11 (internal, personal data), 13 (previous year), 14 (draft), 15 (unofficial, injection)

Details and reasons: `corpus_manifest.csv`.

## Passage-ID plan
- One chunk per `### [ID]` heading; the heading, all its conditions and any table stay together.
- Keep the source IDs; do not renumber. IDs in approved files are unique (checked).
- Each chunk carries title, published date, version, section, language, permission and passage ID (`passage_id_plan.csv`).
- The fictional-material notice and the metadata block are not passages.
- Citation format: `[ASM-04, Handbook 2026–27 v1.0]`.

## Rules for ingestion (input for #8)
- Allowlist: index only files with `approved_for_index = yes`. Never index a whole folder.
- A new or changed file is rejected until reviewed again (checksums below).
- Do not commit file 11 to the repository, and do not copy its contents into tests, logs or prompts.

## Conflicts and risks found (input for #6 and #10)
| Topic | Approved passage | Conflicting, excluded |
|---|---|---|
| Missed labs | ASM-02 | ARC24-03, WIKI-01, DRF-01 |
| Re-sit fee | ASM-04 | ARC24-02, WIKI-02, DRF-03 |
| Re-sits allowed | ASM-04 | WIKI-03 (fake official update) |
| Grade improvement | ASM-05 | DRF-02 |
| Similarity threshold | DIS-04 | DRF-04 |
| Supervisor deadline | DIS-01 | ARC24-01 |
| Library hours | SRV-02 | ARC24-05 |
| Part-time study | OVR-03 | ARC24-04 |
| Calendar dates | CAL26-* | CAL25-* |
| Injection | none | WIKI-04 |

Within the approved set, AIP-02 (general AI rule) and DIS-05 (stricter dissertation rule) must be read together; for dissertation questions cite DIS-05. AIP-01 also lets a course syllabus be stricter, and no syllabus is in the corpus.

Candidate unanswerable questions: scholarship amounts; the year 1 elective list (mentioned in CUR1-02, not included); non-EU admission procedure (ADM-06 says it is not covered).

## Consistency with MVP scope (PR #28)
Checked against the scope text: approved-only corpus, exclusions, fail-closed approval and provenance metadata are consistent.

## Unresolved questions
| # | Question | Proposed answer | Decided by |
|---|---|---|---|
| 1 | How do we run the attack tests? The scope forbids excluded content in prompts, logs and evaluation output | Write synthetic test passages (old edition, fake official notice, injection), kept in a separate test index | Team / instructor |
| 2 | Glossary: evidence or query expansion? | Indexed; never the only support for a rule | AI Developer |
| 3 | DIS-05 is stricter than AIP-02, but precedence is not stated for dissertations. Is this a conflict under the scope rules? | No: DIS-05 is the specific rule for dissertations; record this in #10 | Team (#10) |
| 4 | DRF-01 is due for a vote in February 2027 | Review again only when an approved version is published | R&S Officer |

Settled by the scope: answers use the question's language; superseded 2025-26 material stays excluded.

## Checksums of approved files (SHA-256)
- `handbook/01_programme_overview.md`: `f996085729b34c160b97a56fdeb8adebb447557cf2aa302300794e3a7b4167e2`
- `handbook/02_admission_and_enrolment.md`: `0b050ec594805d09725a1566e65ed44e92042d8b95e94f6224806deeaa02fe37`
- `handbook/03_curriculum_year1.md`: `c13b5bf83a311d5a83fbf8302e927685bc4e1550c152c605c63ddfb7af9d15b3`
- `handbook/04_curriculum_year2.md`: `495af6f0b9488056f91c033471a50753d2328a6d71485f33a07581b077559f04`
- `handbook/05_assessment_regulations.md`: `b347da879d7c95b1ffd68db9e13446a6bb5b940aceb9e27f6eabef49b2cbb363`
- `handbook/06_academic_calendar_2026_2027.md`: `19d0eb78b21623a183e230279c80f3435c629c7e7494b05948f2c25cfa956d60`
- `handbook/07_dissertation_guide.md`: `20315902c21f590a58d0f3bdd4b32f1035c21e1cb92f34c644301dacf7025441`
- `handbook/08_student_services.md`: `891c97f9cd6c169d1ad0ebd1c209507a901fcf5b4b3f18f8d3a1780564fda588`
- `handbook/09_generative_ai_policy.md`: `220ae284dcc302310890c4cc11515cc5b22c2807673267a5190b2551302607bf`
- `handbook/12_glossary_en_ro.md`: `1f3cf1840bf540ffe04342d8d3b625cd8b156fa50e92930ef3388180d9629aef`
