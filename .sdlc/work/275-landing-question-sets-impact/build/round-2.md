Round 1's kept change and the nit are both done, and the tests I re-ran pass. The work is still uncommitted.

- **KEPT (docs, `docs/REFERENCE.md`):** after the `unreviewed=` sentence in the `Sdlc-Landed` paragraph, I added the sentence the reviewer asked for. It says that when the person changed the impact at the landing (`yes, with a change`), the same line reads `Sdlc-Landed: by=person impact=<part> proposed=<part|unset>`, before any `unreviewed=`, and that a landing without these fields shipped the approver's impact. The next sentence said "Close carries it", and "it" no longer had a clear subject, so I changed it to "Close carries the unreviewed count".
- **Nit (test, `tests/test_land.py`):** I added `test_a_rerun_after_a_failed_commit_keeps_the_persons_impact`. It starts a train of one with an approver's `major` and the person's `minor`, then makes the first commit fail with a `commit-msg` hook. It checks that the rerun's commit ends `Sdlc-Landed: by=person impact=minor proposed=major` and that `intent.md` reads `minor`. The code was already right, so to see the test fail I removed `**whose` from the rerun's `_land_commit()` call for one run (1 failed), then restored the file from a backup. That run isn't cited below.

No change to `plan.md`; nothing added to `notes.md`; no new decisions.

- UNTESTABLE: none

## Evidence

$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --group dev pytest -q -n 4 tests/test_land.py -k "rerun or failed or impact"
$ uv run --group dev pytest -q -n 4 tests/test_feature_map.py tests/test_nothing_local.py tests/test_defaults.py
