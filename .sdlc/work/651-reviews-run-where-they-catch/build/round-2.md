I've addressed all four KEPT lines. The full gate passed afterwards (`factory.py check 651`: 11,056 passed, 94 skipped), with no code edited since.

# Round 2 report: 651, reviews run where they can catch something

## KEPT lines

- **security, `record_ui_left_out()` merging a forged record.** It now calls `_unvouched_refusal()` on any left-out record already there and refuses it rather than merging and vouching it. The ui review then runs as usual. `left_out_of()` also reads only `UI_REVIEWERS` lines from a vouched record, so a line naming any other reviewer never stops that reviewer being expected. New test: `test_a_forged_line_for_another_role_is_never_vouched`. A forged `code`/`security` record written before a real left-out stays unvouched, the ui session runs, and code, security and ux stay expected. A vouched record that also names `code` leaves out ui alone.
- **security, `shots_left_out()` trusting files the builder can write.**
  - The first build session now records each base PNG's sha256 in a vouched `build/base-shots.md` in the change folder (`record_base_hashes()`). This happens only when it actually took the shots without a problem.
  - `shots()` returns `taken: True` only when it took the set in that call, and `taken: False` when it reuses a set already on disk.
  - `shots_left_out()` leaves a review out only when `taken` is true and every round PNG hashes to the vouched base hash of the same name, with the same set of names (`base_hashes()` is empty unless the record is vouched).
  - New test: `test_forged_shots_never_leave_a_review_out` covers each forgery: base PNGs copied in as the round's set with a `problem: null` record, base PNGs overwritten with the round's, and a rewritten unvouched hash record. The landing-round test now passes the record.
- **docs, the README records list.** Added `build/round-<N>.left-out.md` after `.panel.md`: it holds the `LEFT-OUT: <reviewer>: <why>` lines for a ui or ux review a build round left out, `agent` writes it when that session's screenshots match the base set's, and it is read for ui and ux alone, only while the records ledger vouches for it. I also added `build/base-shots.md`, the new record above. The UI paragraph now says each PNG's hash is vouched there, and that a set reused from disk or an unvouched base record runs the review.
- **docs, the Tier 1 test-reviewer bullet.** I folded it into the 651 bullet, which now says the light depth runs no test reviewer at either tier, and that 129's miss (the old reason for leaving it out of a Tier 1 only) came with the landing's rebase. The old bullet is gone; `git grep` finds no other copy.

## Prove it can fail (the new guards)

Each break was made with Edit and put back with Edit, and the file was green again afterwards (27 passed).

- **The `_unvouched_refusal` guard** in `record_ui_left_out` disabled: `test_a_forged_line_for_another_role_is_never_vouched` went red. The forged record was merged and the output held `left_out`.
- **The `UI_REVIEWERS` filter** in `left_out_of` removed: the same test went red. `left_out_of` returned `{'role': 'code', 'why': 'x'}` before ui.
- **The `taken` check** removed: `test_forged_shots_never_leave_a_review_out` went red at line 757, where the copied set was left out.
- **The vouched check in `base_hashes`** replaced with `is_file()`: the same test went red at line 773, where the rewritten hash record was trusted.
- **The hash comparison** changed to hash the base PNGs on disk instead of the recorded hashes: the same test went red at line 767, where the overwritten base PNGs were trusted.

## Lists the docs restate

I ran `git grep` for `panel.md`, `byte for byte`, `match the base`, `test reviewer stays out` and `Tier 1's light rounds`. Only `plugins/factory/README.md` restates the records list and the comparison. The build skill's quoted clause ("each left out of a round whose screenshots match the base's") still holds.

## Notes

`notes.md` is unchanged this round: three open `- [ ]` items are carried from round 1. `plan.md` is still the unfilled scaffold.

- FINDING: The round gate couldn't run off this machine, because the gate mirror's `.github/workflows/gate.yml` differs from this tree's, so `check` ran it locally. The mirror also warned that its Actions budget runs out in about 0.9 days (2026-12-29), before the month resets, and that raising it by $122 would carry it to 2027-01-01.

- UNTESTABLE: none

## Evidence

- `uv run --group dev pytest -q tests/test_factory_ui.py`: 27 passed. Each break above made one test fail on its assertion, as listed.
- `uv run --group dev pytest -q tests/test_factory_ui.py tests/test_factory_depth.py tests/test_feature_map.py`: 136 passed.
- `uv run --group dev ruff check .`: all checks passed, after I wrapped one line in `take_base_shots` that was too long. `ruff format --check .`: 558 files already formatted.
- `uv run --quiet --script scripts/sdlc.py accept 651`: `"problems": []`.
- `factory.py check 651`: exit 0. The remote gate couldn't run (exit 75, workflow mismatch), so it ran here: ruff clean, 11,056 passed and 94 skipped in 658s, `claude plugin validate --strict` passed.
