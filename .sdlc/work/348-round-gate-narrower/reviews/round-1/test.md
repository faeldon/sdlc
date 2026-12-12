VERDICT: CHANGES

- CHANGE: tests/test_round_tests.py:935: R14's `"bound"` assertion can't fail, because the old module docstring already holds "bounded reach". Assert a string only the new text has, such as `"bound_modules"`.
- CHANGE: tests/test_round_tests.py:700: R3 is only proven for `glob` and `os.walk` on a `/`-joined `ROOT`, so dropping the `iterdir`, `os.listdir` or `os.scandir` branch of `lists()`, or `rglob`'s `**/` prefix, fails no test (the R4 test uses `lists()` as its own oracle). Add `LISTERS` cases for `rglob` from `ROOT` with no folder parts, `(ROOT / "docs").iterdir()`, `os.listdir`, `os.scandir`, a folder built with `Path(...)` and with `joinpath()`, and a `ROOT` imported from a `tests/` helper.
- CHANGE: tests/test_round_tests.py:302: R8 says nested functions' and classes' docstrings are removed too, but every case edits a flat function, so a `_stripped()` that strips only the top node passes. Add a case editing a method's docstring in a class (or a nested function's) and assert that a caller's test is not picked.
- CHANGE: tests/test_round_tests.py:325: R9 is only proven for `__doc__`, `getdoc`, `read_text` and `open`, so removing `getsource`, `getsourcelines`, `getcomments` or `get_docstring` from `DOC_CALLS`, or `read_bytes` from `READ_CALLS`, fails no test. Add a `DOC_READERS` case for each, and a `NOT_DOC_READERS` case that names `__doc__` and `getsource` only in its docstring and a comment.
- CHANGE: tests/test_round_tests.py:360: R11 names `__doc__` or `inspect.getdoc`, but only `__doc__` is tried, so removing the `getdoc` branch of `reads_live_doc()` fails no test. Add a second script case reading `inspect.getdoc(app.helper)`.
- CHANGE: tests/test_round_tests.py:369: R10 says a module docstring edit still widens, but the only case adds a line not starting with `#`, so dropping the `owner or` guard in `_touched()` fails no test. Add an edit to a `#`-led line inside a module docstring and assert `tests/test_by_file.py` is picked.

## Notes

- NIT: tests/test_round_tests.py:509: R5's "no top-level `if __name__` block" clause has no scratch case; add a loader-bound script with that block and no `main()`, and assert it is not in `bound_modules()` {tests S med}

**Coverage by requirement**
- R1, R2, R4, R6, R7, R12 and R13 are covered. R2 and R7 are regression guards that also pass on the old behaviour, which is what those requirements ask.
- R5 is covered apart from the nit above.
- R3, R8, R9, R10, R11 and R14 have the gaps listed above.
- The scratch-repo tests pair positive and negative cases well, especially the listing, bound-module and prose-only ones.
- D1 (`PROSE_CAP = 22`) is already recorded in `decisions.md`, so I haven't raised it again.

**Checks:** the change has no `checks.md`.

**The run**
- The gate record `build/round-1.gate.md` says `Verdict: PASS`, `Command: ./round-check.sh`, `Scope: round`, `Exit: 0`, `Seconds: 766.1`. Its 80-line tail holds only the validate output, so it shows no test count.
- I ran `uv run --group dev pytest -q -p no:cacheprovider` on seven named tests in `tests/test_round_tests.py` (docstring-states-rules, folder-listing, docstring-reader, docstring-skips-callers, live-docstring-read, loose-comment, docstring-edit-bounded): `7 passed in 36.40s`.
- I checked the R14 finding against `git show HEAD:.sdlc/round-tests.py`: line 31 of the old module docstring contains "bounded reach". The other gaps come from reading the tests against the code; I didn't run any mutations.
