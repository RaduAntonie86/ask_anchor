"""Testable answer rules (#10). See docs/safety/answer_rules.md."""
import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Evidence:
    passage_id: str
    version: str             # e.g. "2026-27 v1.0"
    supports: bool           # directly supports an answer to the question
    topic: str = ""          # same topic = same rule
    value: str = ""          # what the passage says about that rule


def version_key(version):
    m = re.fullmatch(r"(\d{4})-\d{2} v(\d+)\.(\d+)", version)
    if not m:
        raise ValueError("unrecognised version")
    return tuple(map(int, m.groups()))


def decide(evidence):
    """Return (action, passage_ids): 'answer', 'abstain' or 'conflict'."""
    used = [e for e in evidence if e.supports]
    try:
        newest = {}
        for e in used:
            newest[e.topic] = max(newest.get(e.topic, (0, 0, 0)), version_key(e.version))
        used = [e for e in used if version_key(e.version) == newest[e.topic]]
    except ValueError:
        return "abstain", []
    if not used:
        return "abstain", []
    for topic in newest:
        group = [e for e in used if topic and e.topic == topic]
        if len({e.value for e in group}) > 1:
            return "conflict", [e.passage_id for e in group]
    return "answer", [e.passage_id for e in used]


def citations_valid(cited_ids, retrieved_ids):
    """A factual answer needs citations, all from the retrieved approved set."""
    return bool(cited_ids) and set(cited_ids) <= set(retrieved_ids)
