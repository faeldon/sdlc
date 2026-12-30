VERDICT: PASS

## Notes

- There is no `checks.md` for this change, so there are no acceptance checks to read.
- The intent describes no end-to-end command. This is a docs-and-docstrings change, so I ran the closest path: the tests that pin the changed text.
- The outcomes hold:
  - `AGENTS.md` is 421 lines, down from 478.
  - `notes.md` lists the 22 changes. Six are marked as still editing the new file (686, 682, 646, 616, 589, 597), which is within the limit of 7.
  - The searchable phrases are in the docstrings: `a write before its WAIT, by a named exception` in 8 files, and `a write with no WAIT, state like the main lock` in 6 files. Each is also pinned in `tests/test_modules.py`.
- I did not run the whole suite. `factory.py` ran the gate for this round, `./check.sh --round --remote`, and `build/round-1.gate.md` records it as PASS.

## Evidence

- I read `intent.md`, `notes.md` and `build/round-1.gate.md`. The gate record shows PASS, exit 0.
- I counted the lines in `AGENTS.md` (421), checked `git status`, and ran `git grep -c` for the two phrases. The files they turned up match the writes the intent names.
- I ran `pytest tests/test_modules.py tests/test_skills.py tests/test_factory_docs.py -n 2`. These are three of the test files the change edited. All 1044 tests passed.
