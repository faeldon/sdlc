VERDICT: CHANGES

- CHANGE: tests/test_archive.py: no test fails if `with_hand_spec()` loses its `if counts and counts.get("writer"): return counts` guard (R8's "no spec-writer draft", and D1's "whenever `spec_counts()` has no writer"). The only spec-writer case, `test_close_writes_the_spec_line`, has no `spec_hash:`, so `hand_spec_counts()` returns None there with or without the guard. Without the guard, a spec-writer's change that was later re-marked by `/sdlc:spec` would drift against the hand blob instead of `runs/spec-draft.md`. Add a case with `runs/spec-draft.md`, a spec-writer `runs/costs.jsonl` row and an `approved=` text marked by `mark-spec` that differs from the draft, and assert that the `Sdlc-Spec` drift fields are still the ones measured against the spec-writer's draft. Make the two texts give different `drift` or `drift_ids`, for example by changing R1 in one and R2 in the other.

## Notes

**D1's rework:** the positive side is covered. `test_a_hand_spec_the_factory_built_gets_drift` (close) and the `004-built` row of `test_spec_view_reads_a_hand_specs_drift_from_history` (history) both assert drift fields that the earlier "only when `spec_counts()` returns None" code would not write. The REFERENCE and `metrics.py` wording changes are prose and need no test.

The two round 2 nits are both still true:

- NIT: tests/test_sdlc.py: `mark-spec`'s "intent.md has no --- frontmatter block" refusal has no case in `test_mark_spec_refuses_and_writes_nothing` {tests S low}
- NIT: tests/test_archive.py: no case gives `hand_spec_counts()` a `spec_hash:` that isn't an object id, so removing the `OBJECT_ID_RE` guard before the value reaches `git cat-file` fails nothing named for it {tests S low}

The change folder has no `checks.md`.

**Gate** (`build/round-3.gate.md`): `GATE: PASS`, `./check.sh`, exit 0, tree unchanged. The lines it keeps don't include the pytest summary, so it gives me no test count. The builder's report says 4950 passed and 30 skipped, from its own `factory.py check` run.

**What I ran:** `uv run --group dev pytest -q` on these five named tests gave 7 passed:
- `tests/test_archive.py::test_a_hand_spec_the_factory_built_gets_drift`
- `tests/test_archive.py::test_a_hand_spec_with_a_recorded_hash_gets_drift`
- `tests/test_archive.py::test_a_hand_spec_without_its_approved_text_has_no_drift`
- `tests/test_archive.py::test_close_writes_the_spec_line`
- `tests/test_retro.py::test_spec_view_reads_a_hand_specs_drift_from_history`

I found the missing guard test by reading the tests and searching them for `spec_hash`; I did not remove the guard and rerun.
