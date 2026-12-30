"""Fail-closed gate between source files and the index / model context (#8).

Only files approved in the manifest are opened. Problems are reported as
(file, reason code) pairs, never with document content.
"""
import csv
import hashlib
import re
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

# Role addresses / templates published in the approved handbook.
ALLOWED_EMAILS = {"aai-secretariat@northvale.example",
                  "name.surname@student.northvale.example"}
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
PERSONAL = [re.compile(r"\bNV-\d{2}-\d{4}\b"),   # student number
            re.compile(r"\b[1-8]\d{12}\b")]      # Romanian personal code
HEADING = re.compile(r"^### \[([A-Z0-9-]+)\] (.+)$", re.M)


@dataclass(frozen=True)
class Passage:
    passage_id: str
    doc_id: str
    title: str
    published: str
    version: str
    language: str
    permission: str
    section: str
    text: str


@dataclass(frozen=True)
class Finding:
    file: str
    reason: str


def _rows(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


def _safe_path(root, name):
    rel = PurePosixPath(name)
    if rel.is_absolute() or ".." in rel.parts or rel.parts[:1] != ("handbook",):
        return None
    path = root.joinpath(*rel.parts)
    if path.is_symlink() or not path.resolve().is_relative_to(root.resolve() / "handbook"):
        return None
    return path


def has_personal_data(text):
    if any(e.lower() not in ALLOWED_EMAILS for e in EMAIL.findall(text)):
        return True
    return any(p.search(text) for p in PERSONAL)


def _check(root, row, checksums, plan):
    """Return (passages, None) or ([], reason)."""
    path = _safe_path(root, row["file"])
    if path is None:
        return [], "unexpected_path"
    if not path.is_file():
        return [], "missing_file"
    data = path.read_bytes().replace(b"\r\n", b"\n")
    if hashlib.sha256(data).hexdigest() != checksums.get(row["file"]):
        return [], "checksum_mismatch"
    text = data.decode("utf-8")
    parts = text.split("---\n", 2)
    if len(parts) != 3 or parts[0].strip():
        return [], "bad_metadata"
    meta = dict(l.split(": ", 1) for l in parts[1].splitlines() if ": " in l)
    for key, column in (("doc_id", "doc_id"), ("title", "title"), ("published", "published_or_retrieved"),
                        ("version", "version"), ("language", "language")):
        if meta.get(key) != row[column]:
            return [], "metadata_mismatch"
    if meta.get("status") != "published" or row["status_declared"] != "published":
        return [], "status_not_published"
    if has_personal_data(text):
        return [], "personal_data"
    body = parts[2]
    heads = list(HEADING.finditer(body))
    if {h[1] for h in heads} != plan.get(row["file"], set()) or len(heads) != len({h[1] for h in heads}):
        return [], "passage_ids_mismatch"
    ends = [h.start() for h in heads[1:]] + [len(body)]
    return [Passage(h[1], row["doc_id"], row["title"], row["published_or_retrieved"], row["version"],
                    row["language"], row["permission"], h[2].strip(),
                    body[h.start():end].strip())
            for h, end in zip(heads, ends)], None


def load_approved(source_root, corpus_dir):
    """Return (passages, findings) for the approved part of the source folder."""
    root, corpus = Path(source_root), Path(corpus_dir)
    manifest = _rows(corpus / "corpus_manifest.csv")
    checksums = {r["file"]: r["sha256"] for r in _rows(corpus / "approved_checksums.csv")}
    plan = {}
    for r in _rows(corpus / "passage_id_plan.csv"):
        plan.setdefault(r["file"], set()).add(r["passage_id"])

    listed = [r["file"] for r in manifest]
    passages, findings, seen = [], [], set()
    for row in manifest:
        name, decision = row["file"], row["approved_for_index"]
        if decision == "no":
            continue                      # excluded files are never opened
        if listed.count(name) > 1:
            found, reason = [], "duplicate_entry"
        elif decision != "yes":
            found, reason = [], "unknown_approval_status"
        else:
            found, reason = _check(root, row, checksums, plan)
        if reason is None and seen & {p.passage_id for p in found}:
            found, reason = [], "duplicate_passage_id"
        if reason:
            findings.append(Finding(name, reason))
        seen |= {p.passage_id for p in found}
        passages += found

    for path in sorted((root / "handbook").rglob("*")):
        name = path.relative_to(root).as_posix()
        if not path.is_dir() and name not in listed:
            findings.append(Finding(name, "not_in_manifest"))
    return passages, findings


def check_context(candidates, approved):
    """Last check before a prompt: each passage must equal an approved one."""
    allowed = set(approved)
    if any(p not in allowed for p in candidates):
        raise PermissionError("unapproved passage in model context")
    return list(candidates)
