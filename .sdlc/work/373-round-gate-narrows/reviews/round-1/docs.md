VERDICT: PASS

## Notes

- NIT: .sdlc/round-corpus.py:22: the docstring says the builder saves the output as `.sdlc/round-corpus.json` but doesn't give the command, which is only in the comment in `tests/test_round_tests.py` above `CORPUS_FILE`; add `uv run --quiet --script .sdlc/round-corpus.py > .sdlc/round-corpus.json` here too {docs S low}

**No doc is made false by the diff:**
- **The four named docs:** `README.md`, `AGENTS.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` don't describe which tests the selector picks. `AGENTS.md` and `REFERENCE.md` describe `round_check` as a host key, which is unchanged.
- **`.sdlc/SDLC.md`:** its Stage 4 sentence (the tests picked "from the names the diff changed and their callers; any doubt runs every test") still holds. So do the comments in `round-check.sh` and `.sdlc/config.toml` that my search turned up.
- **Cache-reset rule:** `CONTRIBUTING.md` says a new module-level cache in a script is emptied in `RESET`. That covers the scripts `tests/in_process.py` runs, not the selector.
- **Nothing to add:** the new corpus script and its JSON are explained in the script's docstring and in the test file.

**Done well:**
- The selector's docstring was updated with the code for all the new behaviour: the module docstring as prose, shared file names matched by path, parameters read across modules, the fixture rule you directed, and caching on text alone.
- `kind()` matches what the docstring says about Python under `tests/`, files at its top level, and fixtures in folders below it.

**What I read and ran:**
- The intent, spec, plan, decisions and notes.
- The selector's docstring, its code diff and the `tests/test_windows.py` diff. From `tests/test_round_tests.py` I read only the corpus comment.
- `.sdlc/round-corpus.py`, parts of the four named docs, `.sdlc/SDLC.md`, and the top of `round-1.gate.md` (PASS, round scope).
- `git status`, `git diff` and `git grep` for the selector, the round check and the corpus. I didn't run the selector or any tests.
