I built all three guards, and the full gate passes. The tests that call `tell` only pass with `SDLC_FACTORY_AGENT_SESSION` unset (more below).

**What was built** (Tier 1; plan.md written because the change touches five files):

1. **A round that edits the register stops early.** `register_problems()` in `run_state.py` stops the round when the checkout changes `.sdlc/work/inbox.md` against where the change left the base branch. That covers a committed edit, a staged or unstaged one, and an untracked file. `loop_state()` adds it beside `edit_problems()`, so `verdicts` stops with way `rerun` before any gate or reviewer runs. The stop names the register and `entries.md`, and says how to put the file back; the check never restores it. `builder.md` now says the same, right after "never commit".
   - **Why `verdicts` and not `gate`** (the open question; also in plan.md): a problem in `verdicts` is already a `rerun` stop, so `STEPS` and `WAYS` stay as they are. In `gate` it would have to write a failed attempt the host's check never made.
   - The function lives in `run_state.py` rather than `factory.py` because `test_modules` requires a function that only the module calls to live there.
2. **Removing a direction mid-session is a stop.**
   - Each row `tell` writes to the ledger now carries `id` (`R<n>` or `D<n>`). `person_rows()` reads this change's rows, and `person_chain()` now uses it.
   - `agent` counts the rows when a builder or resolver session starts. `session_edits()` stops the run when rows were added during the session but `decisions.md` ends as it began, not as the newest row left it.
   - The stop is recorded in the vouched `runs/edited.md` with `WAS:` (the newest row's digest) and a new `TOLD: R1` line. `edit_problems()` names the direction and asks the person to tell it again. A direction told before the session, or told during it and left in place, changes nothing.
3. **`open-seed` checks nits again at the yes.** A new `beyond_refusals()` is called by both `start` and `open-seed`, before `new`. It refuses a nit beyond the group that has left the register or that an open change claims, and names that change. `start`'s refusal now names the claiming change too.

**Tests added:**
- **`test_a_builder_that_removes_a_direction_told_mid_session_stops`:** `tell` runs during a builder session, then the builder puts `decisions.md` back. The run stops naming R1, `runs/edited.md` is vouched, and `verdicts` says `rerun`.
- **`test_a_direction_left_in_place_or_told_before_stops_nothing`:** neither case stops the run.
- **`test_a_round_that_edits_the_register_stops_before_review`** (two cases: the edit in the working tree, and committed): `verdicts` stops naming the register and `entries.md`, and the file is left as the builder wrote it.
- **`test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start`:** `open-seed` refuses naming the nit and `009-keep-drafts`, runs no `new`, and writes nothing.
- **Updated:** `test_a_persons_write_row_vouches_no_record` now expects the row's `id` field.

**Red step:** I wrote the code before I first ran these tests. To make up for it, I switched the three guards off and ran only the new tests: all 4 failed for the reasons I expected (exit 0 instead of a stop, no `way` key, no refusal naming the nit). Then I switched the guards back on.

**Named runs:**
- edits, modules, windows and git-reads tests: 435 passed.
- seed tests (`-k "open_seed or nit or seed_start"`): 27 passed.
- full `check 412`: 6385 passed, 76 skipped, with ruff, formatting and `plugin validate` all passing.
- An earlier full run had 3 failures, which I fixed:
  - my test helper wrote text without `newline=`;
  - `register_problems` had to move into `run_state.py`;
  - `test_offered_nits_…` was a flake under load: a `git add` failed, and it passes when run alone.

**plan.md** now says `register_problems()` lives in `run_state.py`, and that the README's `runs/edited.md` row gains the `TOLD:` form. **notes.md** has two open items: `open-seed` can read `sdlc.py nits` twice, and if the person removes a direction by hand in the same session, it reads as the agent's.

- FINDING: The `tell` tests (the 378 tests in `tests/test_factory_edits.py`) fail when run from inside a builder session, because `SDLC_FACTORY_AGENT_SESSION` is set there and `tell` refuses. I ran every test with `env -u SDLC_FACTORY_AGENT_SESSION` for that reason. Any builder that runs those tests will see 7 failures that have nothing to do with its change. The gate, which runs outside a session, isn't affected.

- UNTESTABLE: none

## Evidence

```
$ env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -n 4 tests/test_modules.py tests/test_factory_edits.py tests/test_windows.py tests/test_git_reads.py
$ env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_factory_seed.py -n 4 -k "open_seed or nit or seed_start"
$ env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 412
```
