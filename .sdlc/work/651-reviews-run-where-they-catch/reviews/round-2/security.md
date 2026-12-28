VERDICT: PASS

## Notes

I'm passing round 2: the rework made all four changes kept from round 1. I found no new Critical or High finding.

**The four kept changes**
- **Forged lines in `round-<N>.left-out.md`** (`factory.py:16133`, `:16153`): fixed.
  - `record_ui_left_out()` now runs `_unvouched_refusal()` before it reads the existing record. A forged file is refused, not merged. `agent` drops the refusal (`:12243`), so the ui or ux session still runs.
  - `left_out_of()` keeps only `UI_REVIEWERS` lines. Every reader that decides which reviewers are expected goes through it: `_judge_rounds()` at `:3379`, `run_state.loop_state()` at `:473`/`:480`/`:499`, and the step record written at `:5150`.
  - So a builder can't remove `code`, `security` or `behaviour` with a forged line, either before a real left-out or inside a vouched record. `test_a_forged_line_for_another_role_is_never_vouched` covers both cases.
- **Reused round shots and an untrusted base** (`:15955`, `:16055`–`:16124`): fixed.
  - `shots()` sets `taken: True` only when it shot the set in that call. A set reused from disk gives `taken: False`.
  - The base hashes now live in `build/base-shots.md`, which is vouched before it is written and read only while vouched (`base_hashes()`).
  - `shots_left_out()` needs `taken`, no problem, the same set of names, and every hash equal to the recorded base hash. Overwriting the base PNGs doesn't help, because the hashes come from the vouched record, not from disk.
  - The base set is shot only before the first report, with nothing changed from the merge base, and only once (`base_shots_due()`).
  - `test_forged_shots_never_leave_a_review_out` covers all three forgeries.
- **README records list:** `round-<N>.left-out.md` is listed after `.panel.md`, and `build/base-shots.md` is listed too (README ~1413–1419). The UI paragraph at ~1345–1354 explains the hashes and when a review still runs.
- **README Tier 1 bullet:** the old bullet is gone and its point is now in the 651 bullet at ~1999. `grep` finds no copy left.

**Low (not blocking)**
- `factory.py:16004`: `shots()` doesn't delete old PNGs in the round folder before shooting, and it accepts a shot when the command exits 0 and the file exists. A builder could copy the base PNGs into `round-<N>/<role>/` with no `shots.json`. If the host's `[ui] shoot` command then exits 0 without writing its `out` file, the planted copies would count as this call's shots and the review would be left out.
  - This needs a faulty shoot command. Real screenshot tools overwrite their output or exit non-zero.
  - Fix: delete each wanted path before its shoot command runs, or check that the file's mtime is newer than the moment the call started.
- NIT: plugins/factory/scripts/factory.py:16004: unlink each wanted PNG before shooting, so a planted file can't stand in for a shot whose command wrote nothing {robustness S med}

**Info, kept as it is**
- A builder could still write code that serves the old page only to the screenshot tool. That needs deliberately deceptive code in the diff, which the code and security reviewers still read.
- The ledger itself can be written by any process run as the same user, a limit that was there before this change and applies to every vouched record. Neither is this change's to fix.

**What I checked and ran**
- Read the round-2 builder report, `decisions.md` (D1 is still open, D2 is a finding), the gate record (`build/round-2.gate.md`: PASS, run locally with `./check.sh`), and the reworked code around `:12190`–`:12253`, `:15955`–`:16163` and `:6398`.
- Ran `grep` for every reader of `left_out`/`LEFT_OUT` across `scripts/` and `plugins/factory/scripts/`.
- Ran `pytest tests/test_factory_ui.py` in the foreground: 27 passed.
