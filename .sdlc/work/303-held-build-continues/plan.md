---
id: 303
slug: held-build-continues
kind: plan
created: 2026-12-07
updated: 2026-12-07
---

# 303 — A held build starts on its own once what it waits on lands · plan

> The builder's plan, written after reading the code, and followed in order.

## Files to change

- `plugins/factory/scripts/factory.py`:
  - `load_config()` gains an optional `text`, parsed in place of the checkout's file.
  - New `_run_fields(root, tier)` (the run's fields from the base branch's `factory.toml`) and
    `run_digest(start, check, sensitive)` (R2).
  - `held_question()` gains `approves` and `run`, rewords the answer and adds the plain hold to
    `typed` (R1).
  - `cmd_start()` is split into `_start_out()`, which reads, and `cmd_start()`, which records
    `closes:` and emits. Release, wait and the landing read with `_start_out()` and write nothing.
  - New `held_record()` (ids, approves, run, released), `APPROVES_RE`, `RUN_RE`, `RELEASED_RE`,
    `held_approves()` (read by `_start_out()` too) and `release_state()` (R5).
  - `cmd_hold()` gains `--approves/--run` (R3), `--release` (R6) and `--wait` (R7), with
    `HOLD_POLL`, `HOLD_WAIT` and `_pause()`.
  - `cmd_seed_start()` adds `hold.approves`/`hold.run`.
- `plugins/factory/scripts/landing.py`: new `released_by()` (R8). It lives here, not in
  `factory.py`, because only the landing calls it (`test_the_line_between_script_and_module_holds`).
  `cmd_land_close()` adds `released` after a close that's done. `_run_loop()`/`_run_end()` gather
  it into the exit JSON as `released`. `RUN_STEPS` is untouched.
- `scripts/factory_records.py`: copies of `APPROVES_RE`, `RELEASED_RE` and `held_approves()` (R9).
- `scripts/sdlc.py`: `status` sets `rec["held_approves"]`, and `held_step()` names the approved
  run (R9).
- `scripts/board.py`: each card's `held_approves`, the same reader.
- `plugins/factory/skills/build/SKILL.md`: the approving hold, `hold --wait`, and the released
  start (R10).
- `plugins/factory/skills/land/SKILL.md`: Step 4 reports `released` (R11).
- Docs (R13): the README's hold paragraph and `runs/held.md` row, REFERENCE.md's board paragraph,
  and the docstrings of `cmd_hold()` and `held_question()`.
- Tests:
  - `tests/test_factory.py`: R1–R7, R10, R11, R12 and R13.
  - `tests/test_land.py`: R8, the close.
  - `tests/test_train.py`: R8, the loop.
  - `tests/test_modules.py`: R9, the pins and `held_step()`.

Where the build departs from the spec's Design:

- **The digest reads `factory.toml` from the base branch** (`_run_fields()`). `load_config()`
  reads `reviewers` and `rounds` from the checkout, so a base-branch change of `rounds` (R5's
  case) would not show in a held change's worktree until `fresh`.
- **`hold --wait` has a bound, `HOLD_WAIT`** (6600 s, under the two hours a background command
  may run). Past it, it prints the reading still waiting, and the skill runs it again.
- **A new wait blocks whenever `start` offers a hold** on a change the record doesn't name. That
  includes a typed-only overlap, as R5 words it ("start itself offers no new hold"). The approving
  record names the overlaps the yes was told the train absorbs on a vouched `SEEN:` line, which
  `hold` reads from `waits_on()`, only the waits whose `hold` is false (round 3), so a mixed wait releases once its holding change closes, while an
  overlap that appeared after the yes still blocks (round 1).
- **`hold --wait` returns `released: null` once the change's folder is gone**, without reading
  `start` (round 1).
- **A stop that asks spends the yes (D5, the person's answer, round 3).** `cmd_start()`, when an
  approving hold's `released.starts` is false and nothing is refused, adds `RELEASED:` through
  `spend_hold()`, the write `hold --release` also uses, and names its stamp `released.voided`, so
  the answer to the question that follows always wins, and a cause that clears later starts
  nothing. Never under autopilot. Reusing `RELEASED:` keeps every reader, `factory_records.py`'s
  pinned copy included, as it is. Test: `test_a_stop_that_asks_spends_the_yes`.
- **D4 stays as built (D1):** the digest reads the base branch's `factory.toml`, and the approving
  answer is offered whatever the checkout's run fields say.
- **`hold.plain` is a key of its own**, beside its place last on `typed`, so the skill needn't
  match its words. `--run` without `--approves` is refused too.

Reuse: `dep_states()`, `waits_on()`, `vouched()`/`_vouch()`, `_base_check()`, `_sensitive()`,
`_base_factory()`, `set_depends()`, `_stamp_of(_clock())`, `_change_trees()`, `names_change()`.

## Work order

1. **The digest and the question (R1, R2).** Add `run_digest()` and `_run_fields()`; teach
   `held_question()` the approving answer. `cmd_start()` and `cmd_seed_start()` pass `approves`
   and `run`. Tests: `test_the_run_digest_names_every_field_the_question_names` and
   `test_a_held_question_approves_the_run`.
2. **The approving record (R3, R4).** `cmd_hold()` with `--approves/--run`, vouched, with its
   refusals. Tests: `test_an_approving_hold_records_its_run_and_is_vouched`, the new
   `test_hold_refuses` cases and `test_a_hold_from_before_asks_again`.
3. **The release rule (R5, R6).** `release_state()`, used in `_start_out()`, and `hold --release`.
   Tests: `test_a_released_hold_starts_only_when_nothing_changed` and
   `test_a_release_is_spent_once`.
4. **The wait (R7).** `hold --wait`. Test: `test_hold_wait_returns_when_the_last_wait_closes`.
5. **Under autopilot (R12).** Every form refused. The `autopilot` case of `test_hold_refuses`,
   parametrized over the forms.
6. **The landing (R8).** `released_by()` in `landing.py`, then `land --close` and the loop's exit.
   Tests in `test_land.py` and `test_train.py`.
7. **Status and board (R9).** Tests in `test_modules.py`.
8. **Skills and docs (R10, R11, R13).** The skills and docs, then their tests.

## Tests

| Req | Test |
|---|---|
| R1 | `test_a_held_question_approves_the_run` (rewrites `test_a_held_question_puts_the_hold_first_in_four_answers_at_most`) |
| R2 | `test_the_run_digest_names_every_field_the_question_names` |
| R3 | `test_an_approving_hold_records_its_run_and_is_vouched`; `test_hold_refuses[run changed / approves without run / approves off its stage]` |
| R4 | `test_a_hold_from_before_asks_again` |
| R5 | `test_a_released_hold_starts_only_when_nothing_changed[…]` |
| R6 | `test_a_release_is_spent_once`; D5: `test_a_stop_that_asks_spends_the_yes` |
| R7 | `test_hold_wait_returns_when_the_last_wait_closes` |
| R8 | `test_a_close_reports_the_holds_it_released` (test_land.py), `test_the_loop_reports_released_holds` (test_train.py) |
| R9 | `test_the_held_record_is_one_name` (new texts), `test_held_step_names_an_approved_run` |
| R10 | `test_the_build_skill_starts_a_released_hold_without_asking`, plus test_skills.py as it stands |
| R11 | `test_the_land_skill_reports_released_holds` |
| R12 | `test_hold_refuses[autopilot-*]` |
| R13 | `test_the_docs_name_the_approving_hold` |

## Rollback

`git revert` undoes the code. What it leaves behind:

- `runs/held.md` records with `APPROVES:`, `RUN:` or `RELEASED:` lines, in open changes' folders.
  After a revert, `held()` still reads their `HELD:` line, so they read as plain holds. Nothing to
  undo.
- Ledger lines appended to the records ledger in the git common dir. They are inert once no code
  reads them.
- A build a released hold already started is an ordinary factory run. `/sdlc:drop` or the run's
  own stop handles it.
