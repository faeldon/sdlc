VERDICT: PASS

## Notes

The rebased change does what the spec describes. The two named tests the spec's Verification section gives passed here: 3 cases for the seed's preview and 5 for the docs reviewer's session prompt, with none skipped. `scripts/board.html` has no diff against the rebase commit.

- **End to end:** reading the diff, `cmd_seed_start()` binds `_sensitive(main, base)` once. It hands that list to the question, the hold's digest and `seed_preview()`, which passes it on to `build_preview()`. That covers R1 and R2. The docs test drives `cmd_agent` and compares the end of the `-p` argument with a literal string (R3, R4).
- **Check "Every board page-text test has a verdict":** I expect exit 0. `notes.md` has its table of 58 rows and the ticked line naming the tests outside the harness. The last change to `tests/test_board.py` on the base is 844cd994, dated before 514 was opened, so the rebase brought no new page-reading test. `build/land-accept.md`, attempt 3, records a pass ("58 rows, every one decided") on build `db3e5108d36f0a9f`.
- **Check "The board's page is unchanged":** I expect exit 0, since the diff against the base for that file is empty. The same attempt records a pass.
- **Not run by me:** the `checks.md` sections, by rule; the whole suite; the spec's hand mutations; and the `--durations` comparison, which is for a person.
- **Gate record:** the only one I found in the change folder is `build/round-1.gate.md`. It is green, but it is the build round's (`Scope: round`), with a build id that predates the rebase. I found no landing-round gate record, so the suite results I rely on beyond the two named runs are that earlier record.

## Evidence

```
$ uv run --group dev pytest tests/test_factory_seed.py -q -k docs_round -rs
$ uv run --group dev pytest tests/test_factory_docs.py -q -k session_prompt -rs
$ git diff --stat 25042137e5655ac36cc669235120259268862d88 -- scripts/board.html
```
