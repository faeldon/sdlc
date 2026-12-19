---
id: 463
slug: owed-deploy-steps-and-card
kind: plan
created: 2026-12-19
updated: 2026-12-19
---

# 463 — An owed deploy lists the person's steps, and its card opens on them · plan

> Written after reading `closing.py`'s deploy steps, `sdlc.py`'s deploy record readers,
> `factory_records.py`, `landing.py`'s `_deploy_stop()`, `autopilot.py`'s `deploy_stop()`,
> `board.html`'s cards and drawer, and the tests that pin each.

## Files to change

- `scripts/closing.py`: `deploy_outcome()` reads the trailing run of `SDLC-OWED:` lines as
  `steps`, and gives `exit` and `tail` on owed and failed; new `DEPLOY_TAIL = 20` and `_tail()`;
  `_run_deploy()` keeps a timeout's captured output (decoded UTF-8, `errors="replace"`) and an
  unstartable command's empty tail; `_step_deploy()` adds `deploy_command` to every outcome that
  isn't `done`, and an owed-without-running outcome gets `steps: [command]`.
- `scripts/sdlc.py`: new `deploy_steps(entry)`; `deploy_line(change, entry, train=False)` names
  every step when there are two or more, and `/sdlc-factory:land` when `train`; new
  `_train_order(home)`; `deploys_of()` adds `steps`, `deploy_command`, `train`; the record comment
  names the new keys.
- `scripts/factory_records.py`: `TRAIN_STATE` and the pure `train_order(text)`, mirroring
  `factory.read_train()`'s check.
- `plugins/factory/scripts/landing.py`: `_deploy_stop()` names each step, in order.
- `plugins/factory/scripts/autopilot.py`: `deploy_stop()` joins the steps with `; `.
- `scripts/board.html` (cards section): `deployCard()` becomes a `button` with a badge in words
  (`DEPLOY_WORDS`), and a failed card's `SDLC-OWED:` line (`OWED_HINT`); new `deployView(d)`,
  `deployMeta(d)` (the drawer's head, so its state words are testable) and `tailBlock()`. Drawer code:
  `openDeploy()`, `paintDeploy()`, the click handler's `data-deploy` branch, the poll's repaint,
  `closeDrawer()`'s and the repaint's focus by `[data-deploy=…]`; a little CSS for the view.
- `skills/close/SKILL.md`: show each of `deploy.steps`, in order; `deploy.exit` and `deploy.tail`
  on a failure.
- `plugins/factory/skills/land/SKILL.md`: report the stop's steps (`deploy.steps`) as it gives them.
- `docs/REFERENCE.md`: the several-steps form, one marker's meaning, what the record keeps.
- `plugins/factory/README.md`: "its last lines `SDLC-OWED:`".
- `AGENTS.md`: the factory files core reads gain the train state, for the deploy's way on.
- `docs/FEATURES.md`: the `land deploy` line says the last lines, so the map stays true.
- Tests: `tests/test_deploy.py`, `tests/test_status.py`, `tests/test_board.py`,
  `tests/test_train.py`, `tests/test_autopilot.py`.
- `.sdlc/work/463-owed-deploy-steps-and-card/checks.md` (new): R14's and R15's greps.

Reused, never re-derived: `DEPLOY_OWED_RE`, `DEPLOY_LINE`, `git_common_dir()`,
`deploy_record()`, `h()`, `copyable()`, `openSeeds()`'s shape for a drawer with no file list, the
`d-doc` click handler's `[data-copy]` branch, `_run_cards()` and `_FAKE_DOM` for the node tests.

## Work order

1. **Reading the output (R1–R5).** Test rows in `test_the_owed_line_is_read_in_every_shape`
   (several markers, blanks between, an interrupted run, an empty marker in the run, and every
   existing row with `exit`, `steps` and `tail` compared), `test_the_tail_is_kept_and_bounded`,
   and the hung deploy's echoed line; red; then `deploy_outcome()`, `_tail()` and `_run_deploy()`.
2. **The record keeps the command (R6).** `test_an_owed_deploy_lands_and_keeps_its_command` and
   `test_a_refused_push_never_runs_the_deploy` assert `steps`, `deploy_command`, `exit`, `tail`;
   red; then `_step_deploy()`. The other close tests that compare `out["deploy"]` whole are
   updated to the new keys.
3. **Core's copy of the train state (R10).** The pin beside `TRAIN_RUN_LOCK`'s and a parametrized
   `train_order` test against `factory.read_train()`; red; then `factory_records.py`.
4. **Reading the record (R2, R7, R8).** `test_one_owed_line_says_what_it_said`,
   `test_a_deploy_record_from_before_still_reads`, and the status test's three-step entry and
   train case; red; then `deploy_steps()`, `deploy_line()`, `_train_order()`, `deploys_of()`.
5. **The landing's stop (R9).** `test_the_train_stop_names_every_owed_step_in_order` and the
   autopilot row; red; then `_deploy_stop()` and `deploy_stop()`.
6. **The card and drawer (R11–R13).** Node tests for the card's tag, attribute and badges, the
   failed card's line, and `deployView()`'s steps, tail and way on with and without `train`; the
   static `h()`/no-`innerHTML` test and `board.state()`'s new fields; red; then `board.html`.
7. **Skills and docs (R14, R15).** `checks.md` first (red), then the prose.

## Tests

- R1, R3: rows in `test_the_owed_line_is_read_in_every_shape` (tests/test_deploy.py).
- R2: `test_one_owed_line_says_what_it_said` (tests/test_deploy.py), the literal sentence.
- R4: `test_the_tail_is_kept_and_bounded` (a failed and an owed deploy);
  `test_runs_once_from_main_after_the_push_and_before_the_cleanup` still asserts `{"state": "done"}`.
- R5: `test_a_hung_deploy_times_out_and_the_close_stands` asserts the echoed line in `tail.stdout`;
  `test_a_deploy_that_cannot_start_keeps_an_empty_tail` through `_run_deploy()`.
- R6: `test_an_owed_deploy_lands_and_keeps_its_command`, `test_a_refused_push_never_runs_the_deploy`,
  and `test_a_failed_deploy_never_runs_twice`'s report.
- R7: `test_a_deploy_record_from_before_still_reads`.
- R8: `test_status_shows_each_open_deploy_under_needs_you` (three steps, the git common dir
  unchanged), `test_status_names_the_landing_when_a_train_holds_the_deploy`, and
  `test_several_owed_steps_are_said_in_order` for the sentence itself.
- R9: `test_the_train_stop_names_every_owed_step_in_order` (tests/test_train.py), a row in
  `test_land_batch_reads_a_deploy_stop` (tests/test_autopilot.py).
- R10: `test_the_train_state_name_is_a_pinned_copy` and `test_train_order_reads_as_read_train`
  (tests/test_board.py).
- R11: `test_an_owed_deploy_stripes_as_needs_you` (node, parametrized over the three states).
- R12: `test_a_failed_deploy_card_names_the_owed_marker` (node).
- R13: `test_a_deploy_card_opens_a_drawer_on_its_steps` (node),
  `test_the_deploy_drawer_is_built_by_h` (static), `test_the_state_and_page_carry_each_open_deploy`.
  The poll's repaint and focus return are wiring with no DOM test harness here; the static test
  pins that `paintDeploy` is called from the repaint and `closeDrawer()` looks for `data-deploy`.
- R14, R15: `checks.md` sections, run through `accept` at the landing.

## Rollback

`git revert` covers it all. The deploy record in the git common dir may hold entries written with
the new keys (`steps`, `deploy_command`, `exit`, `tail`); the old readers read `state`, `command`
and `line` and ignore the rest, so nothing needs undoing. An open entry can always be cleared with
`sdlc.py deployed <NNN>`.
