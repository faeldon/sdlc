STOPPED: mend
NEXT: rerun /sdlc-factory:build 006, or /sdlc:ship 006

A reply lacked its ## Evidence, held answers that disagree, or no answer line the script reads. Rerunning /sdlc-factory:build 006 asks an agent again, once, for the reply in its shape; if that reply still lacks it, a rerun can ask it once more in a fresh session, or ship it by hand with /sdlc:ship 006.

- PROBLEM: build/round-1.md cites `uv run --group dev pytest -q tests/test_purge.py; uv run --group dev ruff check src/purge.py; uv run --group dev ruff format --check src/purge.py; git diff --stat`, whose last run in the session failed (exit 1): a chain's exit is its last command's, so run each command on its own and cite each
- PROBLEM: build/round-1.md cites `uv run --group dev pytest -q tests/test_purge.py; uv run --group dev ruff check src/purge.py; uv run --group dev ruff format --check src/purge.py; git diff --stat` again under its slice 2, with the same exit
- PROBLEM: build/round-1.md has no ## Evidence line for `uv run --group dev pytest -q tests/test_drafts.py::test_a_long_name_is_kept`, which its report says passed
