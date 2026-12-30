# Approved-source and privacy boundary (#8)

`source files -> load_approved() -> index -> retrieval -> check_context() -> prompt`

- Only manifest rows with `approved_for_index = yes` are opened; `no` is skipped unread.
- Anything else fails closed: unknown status, duplicate entry, unexpected path or symlink, missing file, changed checksum, metadata or passage-ID mismatch, personal data.
- Files in `handbook/` that are not in the manifest are flagged and not opened.
- Findings contain only file name and reason code. **If there is any finding, do not publish the index.**

## Required from ingestion (#7) and generation (#16)
1. Build the index only from the output of `load_approved()`.
2. Call `check_context()` on retrieved passages before building a prompt.
3. Do not log raw source files.

## Verify
`python -m unittest discover -s tests`

## Limits
The personal-data scan finds e-mail addresses, student numbers and 13-digit personal codes. It does not find names or grades: human review of the manifest remains the main control. A changed source needs a new review and new checksum. The gate does not protect against someone who can change both the manifest and the checksums; review those changes in PRs.
