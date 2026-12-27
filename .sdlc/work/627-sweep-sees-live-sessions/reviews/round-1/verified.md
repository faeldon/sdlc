- KEPT: docs: C1: docs/CONTRIBUTING.md:106: the paragraph on `conftest.py`'s stand-ins doesn't mention the new `live_sessions()` stand-in or the `real_sessions` marker. The change added both, so the gap comes from this change and isn't old.

## Notes
- I ran no tests. I read `tests/conftest.py:295-300`, `pyproject.toml:42` and `docs/CONTRIBUTING.md:100-112`, and ran `git status` and `git diff --stat`.
- The `conftest.py` fixture stands in `live_sessions` unless a test is marked `real_sessions`. The marker is registered in `pyproject.toml`. CONTRIBUTING.md names `_claude_version()` and `slots_on` but not either of these.
- The `Untouched` flag is only because the diff doesn't edit `docs/CONTRIBUTING.md`. The paragraph was accurate before this change and went stale because of it. So it is not a case of a problem that was already in that code.
