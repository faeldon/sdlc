VERDICT: PASS

The diff changes no behaviour that the four docs describe. It has three parts.

- **Common dir:** `board.py` and `closing.py` now read the git common dir through `sdlc.git_common_dir()`. The path they return is the same as before.
- **`context` base:** `cmd_context` now reads `git.base` from the main checkout's config, so a change can't steer it. This matches the docs' existing rule that the base branch's config is the host's. No doc says `context` reads the change's own config, so none goes false.
- **Test fixture:** the test-only `git_identity` fixture in `tests/conftest.py` now also empties git's global ignore and attributes files. No doc mentions it.

## Notes
- No doc names the `git-common-dir` rev-parse call, `excludesFile`, or `GIT_CONFIG_GLOBAL`. I grepped `docs/*.md`, `README.md` and `AGENTS.md` for each.
- No stale lines were named in the prompt.
- Done well: the docstrings in `closing.py`, `board.py` and `cmd_context` state the new rule and cite 413 where the code changed, so the reasoning sits next to the code.
- Read: `AGENTS.md` (the one doc I read in full, as the session context), the diff of `scripts/` and `tests/conftest.py`, and the doc greps above. I did not read `README.md`, `CONTRIBUTING.md` or `REFERENCE.md` beyond the greps, and I did not open `intent.md`, `spec.md` or `plan.md`. My first shell call, which also read the change's `intent.md`, failed on the machine's slot wait.
