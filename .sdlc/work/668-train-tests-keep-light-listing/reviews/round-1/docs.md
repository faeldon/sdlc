VERDICT: PASS

The diff changes only `tests/test_train.py`. It adds a `_config()` helper and a test that checks a config written whole keeps the light listing. None of the four docs I read says anything this contradicts. The `CONTRIBUTING.md` lines that mention `test_train.py` (124 and 142) only describe how the file runs the landing in-process, and the diff doesn't change that.

## Notes
- The helper is a private test detail, so it needs no doc entry. It meets the bar for none.
- Done well: the change stays inside the one test file, as its intent requires, and it needs no doc edit.
- I read `intent.md`, the diff and stat, and `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`. I grepped those docs for `test_train` and `LIGHT_LISTED`, not read them in full. I didn't read `CLAUDE.md` or `AGENTS.md` in directories above the changed path beyond the root `AGENTS.md`, since `tests/` has none.
