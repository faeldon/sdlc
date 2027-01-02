I built all of 846 in this round, test first, and left it uncommitted. The full gate (`factory.py check 846`) passed on the finished code; the first run had failed on four old tests, which I fixed before the second run. I recommend keeping the behaviour review: the diff changes how the board and `status` place changes and seeds.

## Slices built

1. **A stop counts its patch rounds (R1, R2).** `_record_land()` now writes `PATCH-ROUNDS: <k>` on every `stop` and `eject`: the highest round any ask record names, vouched or not, and 0 with none. `read_land_step()` and `read_land_stop()` return it as `patched`, and a record from before this change reads `patched: None`.
2. **`land_fix()` with needs and columns (R3–R5).** The new function in `sdlc.py` decides which patch round answers a stop, and answers nothing while a landing is in flight. `needs_of()` leaves out the stop's need while that round runs or is done, and gives a stopped round's need once. `column()` puts a running round under Building and a done one under Ready, ahead of the Landing rule.
3. **The board and `status` read the same fields (R6, R7).** The board passes `patched` through from its landing track and reads whether a put-back change's done round is already amended in. That uses a new pure reader, `run_records.round_amended()`. `status`'s ready list now reads `in_flight`, `put_back`, `patch` and `patch_amended` before it asks `needs_of()` and `column()`.
4. **The card's row and next step (R8).** A Ready card fixed this way reads `Fixed in patch round <k> · land it`, with its own hover sentence. Its next step is `/sdlc-factory:land NNN`, at `test` and `shipped` alike, and never while a landing is in flight.
5. **Seed drafts follow the register (R10–R13).**
   - `seed_drafts()` takes the register's standing from its caller. Each card gains `gone` and `holds`, and a card whose seeds have all gone is left out.
   - `next_up()` and `groom --group` build that standing from what they already read.
   - `status --json` gains `next_up.drafts`, and `seed` compares on it, falling back to today's rule when an older `sdlc` gives none.
   - The board builds its seed cards from its own register reading, and keeps every card when that reading fails.
   - The page shows each gone seed as `<id> left the register` or `<id> taken by <change>`, set with `textContent`.
6. **The nit (R14).** `_accept_attempt()` takes a `cfg` argument and redacts by `cfg["evidence"]`. `cmd_accept()` and `cmd_precheck()` pass the config they already read.
7. **Docs and checks (R9).** `docs/REFERENCE.md`, `skills/status/SKILL.md` and the factory README say the new rules, and `checks.md` has both sections the spec names.

## Each requirement's broken run

- **R1:** I set the count to always 0. `test_a_stop_records_how_many_patch_rounds_came_before_it` went red on its `PATCH-ROUNDS: 2` assertion.
- **R2:** I made `read_land_stop()` return `patched: None` always. The same test went red on `None == 2`.
- **R3:** Each `land_fix()` rule was broken in turn:
  - Without the in-flight guard, the lifecycle test `test_no_round_answers_a_stop_while_a_landing_is_in_flight` (running, done and stopped cells) and both board cell tests went red.
  - Comparing with `>=` instead of `>` turned the `below` and `restop` cells Ready.
  - Dropping the amended check turned `put_back-amended` Ready.
- **R4:** I made the stop's need always added. `test_a_fix_after_a_stop_moves_the_card_as_its_round_does` went red.
- **R5:** I sent a done round to Landing. The same test went red on the three done cells.
- **R6, R7:** In `status`'s reading, removing `patch` made the two status tests go red (the put-back cells sat under Landing), and forcing `in_flight` false made `test_status_keeps_a_landing_in_flight_under_landing` go red.
- **R8:** With the `fixed` branch off, `test_each_state_has_its_row[fixed-…]` and `test_a_fixed_card_never_says_to_fix_it` went red. With the next-step branch off, the `PRECEDENCE` pairs for `fixed` went red.
- **R9:** `checks.md`'s two sections prove it. Their lines run against the base's files exit 1, and pass here.
- **R10, R11:** I made every draft hold all its ids. All four `test_factory_seed.py` tests for 846 went red.
- **R12:**
  - With `_other_folders()`' new rule off, the three `seed` pin tests went red on its refusals.
  - With the board ignoring the standing, `test_a_seed_card_follows_the_registers_standing` went red.
  - With a failed read treated as an empty standing, that test's "a failed read hides no card" assertion went red.
- **R13:** I made `seed_drafts()` delete a folder whose seeds had all gone. `test_a_lone_lead_names_only_its_drafts_open_seeds` went red on its `discarded` assertion. I then added a check that the folder still exists right after that reading.
- **R14:** I put `evidence_redact(root)` back. `test_an_accept_attempt_redacts_by_the_config_its_caller_holds` went red: the stubbed base-branch read raised.
- **R15:** the full gate, recorded green.

Every break was put back with Edit, and each test passed again after.

## Tests added

- R6's table is one fixture shared by both files, `tests/land_fix_cells.py`: 23 cells, each a real change in its own worktree, with its landing record written by the factory's own writer. `tests/test_board.py` checks the cards against it and `tests/test_status.py` checks `status`'s sections, so the two readings must agree.
- The in-flight test is in both files, and there is a lifecycle row for `land_fix()` with an in-flight cell.
- Also new: the seed tests for R10–R13, the page test for the gone line, and the R14 test.

## Existing tests changed to the new rule

- The put-back line test from 519 now expects Building while a round runs, then Ready or Needs you.
- The board fixture's seed draft is now in the fixture's register, and the seed-folder test helpers add their ids to the register.
- The browser drawer test now checks that In progress lists the draft's own seed. The "nothing in progress" wording stays tested by the node test.
- The record-shape tests take the new `patched` field, and `next_up`'s key pins take `drafts` and `standing`.
- `sdlc.land_fix` has a cell in the stage-lifecycle table, and `board._patch_amended` is listed among the functions that read a round and decide nothing.

`plan.md` is still the unfilled template, and `notes.md` has nothing new.

- FINDING: R2 speaks of two copies of `read_land_step()`, but `factory.py` has none of its own any more: it, `landing.py` and `train.py` all call `run_records.read_land_step()`. The existing pin (`test_the_board_fixture_lands_as_the_factory_writes`) round-trips `land_step_text()` through that one reader, so it covers the new field.
- DECISION: [default] For a put-back change with a landing in flight, `status` keeps today's `→ /sdlc-factory:land NNN` line under Landing. The `status` test checks its section, and the board test checks that its next step isn't the bare landing command. Going ahead unless told otherwise.
  - OPTION: keep today's line — no wording change beyond the spec; the line still reads like a step to run while the train has it
  - OPTION: give `status` the board's "the factory is landing it, at <step>: wait for it" wording — matches the card; `status` would have to read the landing track, and it changes words the spec doesn't name
  - WHY: R6 says this cell is Landing "as today", and R7 names no other line
- DECISION: [default] The `fixed` row has no icon. Going ahead unless told otherwise.
  - OPTION: no icon — nothing mislabelled, like the "Ready · ship it" row; one fewer cue at a glance
  - OPTION: reuse `check`, whose spoken label is "approved" — a visual cue; screen readers hear the wrong word
  - WHY: the page gives each icon one fixed label, and none says "fixed"
- DECISION: [default] A seed folder `open-seed` has opened (its `opened` marker written) keeps today's rule in `_other_folders()`, even with `drafts` given. Going ahead unless told otherwise.
  - OPTION: keep today's rule for an opened folder — a group caught between its marker and its change still refuses; one more branch
  - OPTION: apply the `drafts` rule to every folder — simpler; `drafts` leaves opened folders out, so one would stand in nobody's way
  - WHY: an opened folder is no draft, so `drafts` says nothing about it

The person's revision R1 (person, revise: a landing in flight stays under Landing) is built in `land_fix()`'s first rule, and the in-flight tests check it.

## Evidence

- `uv run --group dev pytest -q tests/test_land.py -k "patch_rounds_came_before or before_the_count"`: 3 failed before the code, then 3 passed.
- `uv run --group dev pytest -q tests/test_patch_lifecycle.py -k "cell or in_flight or left_out"`: 11 failed before `land_fix()`, then 12 passed.
- `uv run --group dev pytest -q tests/test_board.py -k "fix_after_a_stop or landing_in_flight_stays"`: 1 failed, 1 passed before the board code, then 2 passed.
- The three new `status` tests: 3 passed; each went red under the two breaks above.
- `uv run --group dev pytest -q tests/test_board.py tests/test_status.py tests/test_patch_lifecycle.py -n 4`: 768 passed, 96 skipped.
- The `test_factory_seed.py` tests for 846: red before the code, then 5 passed with the seed pins; `tests/test_factory_seed.py tests/test_groom.py -n 4`: 159 passed.
- `tests/test_board.py tests/test_board_browser.py tests/test_factory_seed.py tests/test_groom.py tests/test_git_reads.py -n 4`: 953 passed, 1 failed. The failure was `test_the_seeds_drawer_filters_from_the_left`; after the change above it passed.
- `uv run --group dev pytest -q tests/test_land_checks.py tests/test_record_redaction.py -n 4`: 161 passed.
- `uv run --group dev pytest -q tests/test_next_up.py tests/test_stage_lifecycle.py tests/test_suite_shape.py tests/test_patch_lifecycle.py tests/test_land_checks.py -n 4`: 280 passed.
- `uv run --quiet --script scripts/sdlc.py checks 846`: both checks listed, `warnings: []`. Both blocks run by hand with `sh -e` passed, and their lines against `git show HEAD:` versions exit 1.
- The docs search: `git grep -n "in_progress\|not_started"`, `"landing-stopped\|Approved · land it\|ready-by-hand"` and `"LEFT-OUT\|AFTER: <\|TRAIN: k of n"` over `docs/`, `README.md`, the factory README and the skills. It found `next_up`'s field list in `docs/REFERENCE.md`, which now names `next_up.drafts`; the other hits are about other things.
- `uv run --group dev ruff check .`: all checks passed. `ruff format --check .`: 565 files already formatted. `uv run --quiet --script scripts/sdlc.py vet --strict`: `Problems: 0`.
- `factory.py check 846`, first run: red on the four old tests. Second run: it ended on `✔ Validation passed`. A third call said "this code already passed an earlier check (2027-01-02T01:00:00Z) … nothing ran", exit 0.

I rewrote the docs check without any `<` redirection, and the read-only list now passes both acceptance checks. Only `checks.md` changed, so the round-1 code and its green gate stand.

## Fix: the checks the read-only list refused

**What changed.** In "The docs name the fixed landing and gone seeds", each `tr -s '[:space:]' ' ' < <file> | grep -qF '<phrase>'` line is now `grep -qzE` on the file, with `[[:space:]]+` between the words. A phrase still matches if a rewrap splits it across lines:
- **Phrases:** the six R9 phrases in `docs/REFERENCE.md` and the put-back phrase in `skills/status/SKILL.md`.
- **The absence:** the old "nothing committed" wording is now checked with `grep -czE 'nothing[[:space:]]+committed' docs/REFERENCE.md | grep -qx 0`, the guidance's shape for an absence.
- **The README token:** `PATCH-ROUNDS: <k>` is now matched by `grep -qzE 'PATCH-ROUNDS:[[:space:]]+<k>'`. A plain `grep -qF` with a space in it got the line-by-line warning.
- **The section's note** now says each phrase is matched across any whitespace, a line break included.

"The seed card names its gone seeds" had no redirection and is unchanged.

**What didn't change.** No code, test or doc changed in this fix, only `checks.md` in the change folder. The gate recorded for round 1 still counts, and I didn't rerun the full check.

No decisions or findings were raised this time. The round-1 report's `- DECISION:`, `- FINDING:` and requirement lines stand as written.

## Evidence

- **`uv run --quiet --script scripts/sdlc.py checks 846`:** `warnings []`, `problems []`. The run before the README line changed had warned once: a phrase grepped line by line.
- **Both sections run by hand with `sh -ec`:** each exited 0 ("ok: The docs name", "ok: The seed card").
- **Against the base, `git show HEAD:<file>` piped into the new greps:**
  - The "lasts only until a patch round" phrase in `docs/REFERENCE.md` exited 1.
  - `PATCH-ROUNDS:[[:space:]]+<k>` in `plugins/factory/README.md` exited 1.

  So the checks can fail, and pass only on this change's text.
- **`git status --short`:** the same round-1 files as before, with `.sdlc/work/` and `tests/land_fix_cells.py` untracked. Nothing is committed.
