# Findings

> The review of the change: each finding, and what was done about it.

## Evidence

$ uv run --group dev pytest -q tests/test_preview.py && git diff --stat -- src/preview.py src/render.py src/drafts.py
