`factory.py autopilot --resume` is built and the full check passed through the `check` command. All work is left uncommitted.

## Slices built

1. **The command and the guard (R1–R7).** In `autopilot.py`:
   - `--resume` answers in one `said` line and exits 0 with one of five states: `none`, `ended`, `running`, `working` or `resumed`.
   - `still_working()` reads the run's busy locks without changing them. It skips changes that are landed or held. `--run` also runs it under the run lock, and refuses with exit 1 naming the busy changes.
   - `start_loop()` writes one stamped line to `loop.log`, then starts `factory.py autopilot --run` detached. The new process has neither loop marker and nothing waits on it. If the start fails, `--resume` exits 1 and names the error.
   - The flag is added to `factory.py`'s exclusive group.
2. **The cancel file (R8).** `_run_loop()` no longer deletes a cancel file it finds at start, so the first pass ends the run as cancelled. `--begin` now removes any cancel file left from before.
3. **What `--begin` prints (R9).** Its output now includes `resume`, built by `resume_hint()`: the command, the folder, `every: hour`, and the prompt to paste (`RESUME_PROMPT`).
4. **Docs (R11, R12).** The skill's Step 3 now has the scheduled-task lines. I also updated the factory README's *Autopilot* section and its *Why autopilot runs here* paragraph, the `docs/FEATURES.md` entry and the module docstring. Two `checks.md` sections cover R11 and R12.

**Where I departed from the Design:** with no run state, `--resume` answers `none` before it probes the run lock. The probe creates the lock file, and R1 says that answer writes nothing. The only effect is when a `--begin` is checking its refusals at the same moment: the answer is `none` where it might have been `running`. Both exit 0.

**Two repo test changes the build needed:** `start_loop` was added to `OWN_ENV` in `tests/test_modules.py`, because it starts autopilot's own `factory.py` child. `start_loop` also calls `_git_forget()` before and after it starts the loop, as `test_every_child_process_empties_the_memo` (385) requires.

## Tests added, and the broken run for each requirement

All are in `tests/test_autopilot.py`. Each break was made with Edit, run by name, seen fail on an assertion, then put back and seen green.

- **R1:** I made the `none` answer exit 1. `test_resume_with_no_run_says_so_and_exits_0` failed (`1 == 0`).
- **R2:** I made the `ended` check read a key that doesn't exist. `test_resume_never_reopens_an_ended_run` failed (`'resumed' == 'ended'`).
- **R3:** I disabled the `not held` branch. `test_resume_beside_a_running_loop_starts_nothing` failed (`resumed` ≠ `running`).
- **R4:** I made the guard always return nothing: `test_no_loop_starts_while_a_step_of_the_stopped_one_still_works` failed (`0 == 1`). I then dropped `held` from the places the guard skips, and the same test failed ("a held change never blocks the run").
- **R5:** I left the train marker in the env: `test_resume_starts_the_loop_detached_and_returns` failed on the env assertion. I dropped `DETACHED_PROCESS` from the Windows flags: `test_the_detach_flags_by_platform` failed (`512 == 520`).
- **R6:** I opened the log with `"w"` instead of `"a"`. `test_each_resume_appends_to_the_runs_loop_log` failed (`1 == 2` lines).
- **R7:** I made `resume()` write the state. `test_resume_keeps_the_approved_bounds` failed (the bytes differed).
- **R8:** I put back the loop's delete of the cancel file: `test_a_cancel_waiting_when_a_loop_starts_ends_the_run` failed (the reason was not `cancelled`). I removed `--begin`'s delete: `test_begin_clears_a_cancel_left_from_before` failed (the cancel file still existed).
- **R9:** I set `every` to `"day"`. `test_begin_gives_the_command_a_timer_runs` failed (`'day' == 'hour'`).
- **R10:** I added a bash block running `--resume` to the skill. `test_no_skill_or_allow_rule_grants_resume` failed, naming the skill's file.
- **R11, R12:** proved by `checks.md`: *The skill tells the person how to resume* and *The docs name the resume*. Both pass through `sdlc.py accept 755`.

**Real-process run in scratch repos:**
- With no run, `--resume` printed `none` and exited 0.
- With a crafted unfinished run and a cancel file waiting, `--resume` printed `resumed` and returned at once. The detached loop wrote its stamped line and then ended the run as cancelled in `loop.log`. The next `--resume` printed `ended` and exited 0. The scratch repo's tree stayed clean.

## Docs that restate the lists

I ran `git grep` for mode lists (`--preview|--begin`, `autopilot --(preview|begin|run|cancel|summary)`), and for `read between steps`, `autopilot.cancel` and `loop.log`, across `README.md`, `docs/`, the factory README, `AGENTS.md`, the skills and `.sdlc/*.md`. The only list of modes outside what I changed is `cmd_autopilot`'s docstring, which now names `--resume`.

## plan.md and notes.md

`plan.md` was an empty scaffold. I filled it in briefly: the files to change, the work order, the tests and how to roll back. `notes.md` has one unticked line: the skill's Step 0 could also mention `--resume` for a run whose loop stopped. I left it out because it is outside R11.

No `- DECISION:`, `- BUILT:`, `- UNTESTABLE:` or `- SKIP REVIEW:` lines. The diff touches `autopilot.py`, which is listed in `[review] sensitive`, so the whole panel runs.

- PERSON: Begin a small real run (low `--usd` and `--hours`) and set up the Desktop scheduled task from the skill's lines. Then end the loop's process by hand and check the next tick adds a line to `loop.log` and that `--summary` shows `running: true`. Close the session that started the loop and check the loop keeps running. Run `--cancel` and check the next tick answers `ended`. Repeat the detached start on a Windows machine. The maintainer.

## Evidence

- `uv run --group dev pytest -q tests/test_autopilot.py -k "resume or detach or cancel_waiting or begin_clears or still_works or timer_runs"`, before the code: 11 failed and 6 passed. The R10 guard test was among those that passed. The others failed because the `resume` mode didn't exist, or because the loop deleted the cancel file and `--begin` didn't.
- `uv run --group dev pytest -q tests/test_autopilot.py -n 4`: 225 passed.
- `uv run --group dev pytest -q tests/test_modules.py -n 4`: 244 passed, after `start_loop` was added to `OWN_ENV`.
- `uv run --group dev pytest -q tests/test_git_reads.py tests/test_autopilot.py -n 4`: 269 passed, after the forget calls were added.
- `uv run --group dev pytest -q tests/test_feature_map.py tests/test_skills.py -n 4`: 783 passed.
- `uv run --group dev ruff check .`: all checks passed. `ruff format --check .`: 556 files already formatted.
- `uv run --quiet --script scripts/sdlc.py accept 755`: both checks passed, with no problems or warnings, after I rewrote the phrase greps as whole-file greps.
- `factory.py check 755`: the first run was red on `test_every_child_process_empties_the_memo` (`autopilot.py:start_loop`), and the second on ruff E501 in `tests/test_modules.py`. After the fixes it was green, ending "✔ Validation passed". A rerun said the code had already passed a check and ran nothing. The remote gate also warned that the gate mirror's Actions budget runs out on 2026-12-31, before the month resets.
- Scratch repos: `factory.py autopilot --resume` with no run printed `"state": "none"`, exit 0. On a crafted run with a cancel waiting it printed `"state": "resumed"`, exit 0. `loop.log` then held the stamped line followed by `"state": "ended"` and `"reason": "cancelled by autopilot --cancel"`. A second `--resume` printed `"state": "ended"`, exit 0. `git status --porcelain` printed nothing.
