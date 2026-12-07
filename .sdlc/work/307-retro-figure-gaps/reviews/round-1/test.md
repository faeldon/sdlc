Reviewing the tests for 307: one gap in the key scan is confirmed by a probe, and I'm writing up the verdict now.

VERDICT: CHANGES

- CHANGE: tests/test_surface.py: R16's "nested definitions aside" rule has no test, and the code breaks it. `_exits()` (scripts/retro.py) skips nested scopes only among children, so when the statement itself is a `def` holding `return`, it reports an exit and every read after it is labelled `branch`. A probe with `def helper(): return 1` followed by `s["after_def"]` gave `{'s.after_def': 'branch'}`, where the spec requires `every run`. The fixture's only nested `def` sits where every later read is already `branch`. Add a read after a nested `def` containing `return`, ahead of any real exit, expect `every run`, and make `_exits()` return False for a statement that is itself a nested definition.

## Notes

- NIT: tests/test_sdlc.py: `mark-spec`'s "intent.md has no --- frontmatter block" refusal has no case in `test_mark_spec_refuses_and_writes_nothing` {tests S low}
- NIT: tests/test_archive.py: no case gives `hand_spec_counts()` a `spec_hash:` that isn't an object id, so removing the `OBJECT_ID_RE` guard before the value reaches `git cat-file` fails nothing named for it {tests S low}

**Spec wording:** R16 says no ancestor of an unconditional site may be an `if`, `for`, `while` or `match`. The code and test count an `if` or `while` test, a `for` iterable and a `match` subject as `every run`. That matches what actually runs, and the design's "inside the branch constructs" allows that reading, so I haven't raised it as a change.

**Coverage:**
- R1–R3, R5–R12, R14, R15 and R18 each have a test that can fail on the behaviour it names. R4, R13 and R17 rest on existing tests, which the diff leaves unchanged.
- R2 is a negative guard: it would fail only if a fix were matched by title.
- R18's expected labels come from `_code_read_kinds()` itself, so it proves the wiring. The labelling rules rest on R16's test.

**Checks:** the change folder has no `checks.md`.

**Run:**
- The gate record reads `GATE: PASS`, `Exit: 0`, for `./check.sh`. The output it keeps (the last 80 lines) shows no pytest count.
- I ran `uv run --group dev pytest -q -p no:cacheprovider tests/test_surface.py::test_the_scan_tells_every_run_reads_from_branch_reads`: 1 passed. It passes despite the defect above.
- I also ran the read-only probe of `_code_read_kinds()` quoted in the change.
