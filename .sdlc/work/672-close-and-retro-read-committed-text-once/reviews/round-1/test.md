VERDICT: PASS

The tests cover every requirement, R1 to R19. I read the new tests and the gate's record. I ran no tests myself and ran no check.

- **Gate:** `build/round-1.gate.md` says `GATE: PASS`, `Scope: round`, exit 0, `./check.sh --round --remote`, 524.1s. The builder's report says its second full gate was green, after the three fixes it lists. It also names the remote runs.
- **R1–R4:** The tests count `register_file.read` calls and `register_plan()` calls, in the working copy and at a commit. The R2 backend stand-in still gets `read` then `plan`. The R4 test builds a sibling branch with refs of its own. It asserts one `for-each-ref`, no `rev-parse` and an unchanged `report`, and that the sibling's refs survive.
- **R5:** `test_the_batch_reader_reads_as_show_does` compares `_blobs` with `_git show` spec by spec. It uses CRLF, lone-CR, empty, whitespace-only, a 70,000-byte blob, a blob with a batch-header-shaped line, a directory, a missing path, a missing revision and a latin-1 blob that must raise. It is marked `portable`.
- **R6:** The memo test counts processes inside and outside a memo, checks that a write empties the kept answers, and pins `_git_class` as `keep`.
- **R7–R12:** These have count tests, an `ast` check on the `show(...)` constants, a one-batch test for `_rules`, and a four-window equality twin. The recorder now sees stdin and has a control run with the memo off. `GIT_PER_CHANGE` goes from 42 to 16.
- **R13–R16:** These compare the walk with a copy of the per-change reading over every shape the spec lists. The process counts match over histories of 2 and 5 closes, `read=False` keeps its argv, and a read record's `change_paths()` runs no `show -s`. `_release_of` is checked against the old reading over three shapes: on the line, off the line, and units. No `tag --contains` runs when every tag is on the line.
- **R17–R19:** The tests count reads of `intent.md` and `entries.md` across one `cmd_close`, count close's own three moments, and compare the `Close` message and tree against a stand-in that reads by branch name.
- **Mutation proofs:** The builder broke each requirement's code and showed its test go red.

## Notes

- There is no `checks.md` in this change, so there are no acceptance checks to judge.
- The builder raised three defaults (the stand-in arity, `NEVER_RAN` kept out of `RECORD_NAMES`, NUL framing for cut parents). They are spec-level calls for the arbiter. None leaves a requirement untested.
- The builder's own admissions are the weak points. Dropping `.strip()` in `_blobs` changes no figure in the equality twin, though R5's direct test covers it. A path missing from the batch falls back to a single read, which only the count tests would catch.
- The spec's Verification re-measure is still undone, and the builder says so. `TRAIN_GIT_BOUND` (547) in `tests/test_train.py` has not been re-measured. That is the person's step.
- `tests/test_retro.py` and `tests/test_release.py`: the R5, R10 and R13 tests (the batch reader, the equality twin and the walk) are well covered.
- NIT: tests/test_retro.py:8529: no test asserts a spec naming a tree or holding a newline goes through `_git show`, beyond the single `dir` case {tests S low}
- Tests run: none by me. The gate's result is above.
