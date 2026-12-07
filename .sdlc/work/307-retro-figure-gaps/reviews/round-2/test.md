VERDICT: PASS

## Notes

Both changes kept from round 1 were made.

- **R16, nested definitions:** `_exits()` now returns False for a statement that is itself a definition. `KINDS_SCANNED` has a nested `def early(): return 1` ahead of any real exit, with `after_def` in `EVERY_RUN`. Without the guard, that read and the unconditional reads after it would come out `branch`, so the test can fail.
- **Hand spec wording:** `docs/REFERENCE.md` now has the sentence as the finding gave it, with the `mark-spec` sentences after it. The `scripts/metrics.py` docstring says the same. This is a prose change and needs no new test.

The round 1 nits are both still true:

- NIT: tests/test_sdlc.py: `mark-spec`'s "intent.md has no --- frontmatter block" refusal has no case in `test_mark_spec_refuses_and_writes_nothing` {tests S low}
- NIT: tests/test_archive.py: no case gives `hand_spec_counts()` a `spec_hash:` that isn't an object id, so removing the `OBJECT_ID_RE` guard before the value reaches `git cat-file` fails nothing named for it {tests S low}

The change folder has no `checks.md`.

**Gate** (`build/round-2.gate.md`): `GATE: PASS`, `./check.sh`, exit 0, tree unchanged. The last 80 lines it keeps don't include the pytest summary, so I have no whole-suite test count.

**What I ran:** `uv run --group dev pytest -q tests/test_surface.py::test_the_scan_tells_every_run_reads_from_branch_reads tests/test_surface.py::test_surface_keys_say_when_they_are_read` gave 2 passed.
