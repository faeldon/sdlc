VERDICT: PASS

## Notes

The change kept last round was made. `test_a_spec_writers_drift_ignores_a_hand_mark` has `runs/spec-draft.md` (R2 changed), a spec-writer `runs/costs.jsonl` row, and a text marked by `mark-spec` with R1 changed. Without the writer guard, `with_hand_spec()` would merge in the marked blob and `writer: False`. The line would then read `model=hand … drift_ids=R1`, so the assertion on `model=model-s … drift_ids=R2` would fail. The rework changed no product code, and I found nothing it broke.

Both round 3 nits are still true:

- NIT: [correctness] scripts/factory_records.py:996: `_autopilot_calls()` compares answers as exact text. A person's `→ decided:` that keeps autopilot's answer but adds ` @ <version>`, or reads `CONFIRMED` where autopilot wrote `KEPT_ANSWER`, counts as `overturned`. Drop a trailing version and treat the two confirmation phrases as one answer. {robustness S low}
- NIT: scripts/sdlc.py:2547: `cmd_mark_spec()` repeats `cmd_upgrade()`'s checks (base branch, this checkout's change, `intent.md` present) almost line for line, and `_stamp()`'s frontmatter-bounds code. A shared helper for the "this checkout's change" checks would keep the two from drifting apart. {refactor S low}

**Done well:** the new test changes a different requirement in each of the two texts, so a failure shows which one drift was measured against.

**Ran:** `git status`, `git diff` on `tests/test_archive.py`, and `tests/test_archive.py::test_a_spec_writers_drift_ignores_a_hand_mark`, which passed. I didn't repeat the builder's check that the test fails without the guard, since that needs a code edit. I confirmed it by reading the code. The round 4 gate record shows PASS (`./check.sh`, exit 0), and its last 80 lines don't include a test count.
