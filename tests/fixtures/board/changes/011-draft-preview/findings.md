# Findings

> The review of the change: each finding, and what was done about it.

## F1 `uv run --group dev pytest -q tests/test_preview.py && git diff --stat -- src/preview.py src/render.py src/drafts.py` shows a stale draft

The preview renders the draft as it was before the last save.
