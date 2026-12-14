VERDICT: PASS

## Notes

- NIT: .sdlc/round-corpus.py:22: the docstring says the builder saves the output as `.sdlc/round-corpus.json` but doesn't give the command, which is only in the comment in `tests/test_round_tests.py` above `CORPUS_FILE`; add `uv run --quiet --script .sdlc/round-corpus.py > .sdlc/round-corpus.json` here too {docs S low}

**The rework made no doc false:**
- **Named docs:** `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` don't describe how the selector picks tests. My grep found only the host's `round_check` key, which the rework doesn't touch.
- **Selector docstring:** it now says the shared-file-name rule also applies through a tests' helper's function, and names `helper_path_readers()`, which exists and is what `select()` calls.
- **Kept changes:** none of last round's kept changes was a docs change, so I have none to raise again. The round-1 docs nit is still true, so it's repeated above.

**Done well:**
- The builder updated the selector's docstring along with the code for the helper path-reader rule.
- The comment above `CORPUS_FILE` still gives the exact command to regenerate the corpus.

**What I read and ran:**
- The intent, spec, plan, decisions, my round 1 review and the round 2 build report.
- The selector's docstring, `helper_path_readers()` and `_renamed()`.
- The header of `.sdlc/round-corpus.py` and the corpus comment in `tests/test_round_tests.py`.
- `git status`, `git diff --stat` and greps over the named docs, `.sdlc/SDLC.md`, `.sdlc/config.toml` and `round-check.sh`.

I didn't run the selector or any tests.
