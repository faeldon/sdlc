---
id: 448
slug: run-a-hosts-deploys-after-each-landing
kind: spec
created: 2026-12-18
updated: 2026-12-18
---

# 448 — Run a host's deploys after each landing, and stop a build for a person's deploy its slow gate needs · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Assumptions checked in the code before designing:

- `sdlc.py close` is the one place a change lands. Both a hand close and the factory's `land --close` go through it: `_land_close_step()` calls `factory._sdlc(["close", ident], main)`.
- Close already runs one host command after its `Close` commit, `close_cleanup`, in `_step_cleanup()`. It reads the command from the base branch's config as it was before the merge (`_cleanup_plan()`, `_config_at()`), through `sdlc._sh()` with `host_env()`, and its failure is `cleanup_failed`, never a failed close.
- The train loop already stops after a close on a field in close's JSON (`push_failed`, `_run_steps()`).
- A builder's `- PERSON:` line is read by `PERSON_RE` and `person_steps()` and stops nothing. `verdicts` names `decide` ahead of every step but a stop whenever a blocking ledger line is open (`run_state.loop_state()`).
- Autopilot answers an open blocking line with its first option unless `autopilot_answer()` reserves the line for the person.
- The build loop never runs `[commands] build`. Only ship and the train's `build` step do (`gate --land --build`).

R1. `[commands] land_deploy` is a key in `CONFIG_KEYS`. It is unset (null) by default and `sdlc.py config` shows it without the unknown-key warning. A test in `tests/test_config_resolution.py` fails without it. `READS_CONFIG["sdlc:close"]` names `commands.land_deploy`, and `tests/test_skills.py`'s config-reads test fails while the close skill doesn't name it. With the key unset, close's report carries no `deploy` key and close runs no new command; a test in `tests/test_deploy.py` checks this.

R2. When a shipped change lands and the base branch's config from before the merge names `land_deploy`, close runs the command exactly once:
- `{id}` is replaced with the change's number, and a leading `!` is dropped, as `_cleanup_plan()` does.
- It runs from the main checkout through `sdlc._sh()`, with `host_env()`, `encoding="utf-8"`, `errors="replace"` and no stdin.
- It runs after the push (or the nudge) and before the cleanup.
- Exit 0 is `deploy: {state: done}`, with `deploy` in `done`.

A test in `tests/test_deploy.py` checks all of this. Its stand-in command records its cwd, its argument and the order against a stand-in cleanup.

R3. Close reads `land_deploy` from the base branch's config as it was before the merge, never from the change's own. A change that adds `land_deploy` to its own `.sdlc/config.toml` runs nothing at its own close. A test in `tests/test_deploy.py` checks this.

R4. A deploy whose last non-empty stdout line is `SDLC-OWED: <command>` is owed, whatever its exit. The report says `deploy: {state: owed, command: <command>}`, close exits 0 because the change has landed, and `deploy` is not in `done`. A test reads several shapes: exit 0 and exit non-zero, trailing blank lines, trailing spaces, CRLF line ends, and the marker on an earlier line (not owed). A marker line with nothing after the colon is a failure, not an owed deploy.

R5. Any other non-zero exit is `deploy: {state: failed, exit, line}`, `line` being the last non-empty line of stderr, else stdout, cut to 300 characters. So is a timeout after `DEPLOY_TIMEOUT` seconds (1800), and so is a command that can't start. Close still exits 0, and the command never runs a second time, rerun of close included. A test in `tests/test_deploy.py` counts the runs.

R6. A close whose push was refused never runs the deploy. It reports `deploy: {state: owed, command: <the deploy command, filled>, why: "the push was refused"}` beside `push_failed`. A test checks this.

R7. A dropped change runs no deploy and is never refused for one (R9). A test in `tests/test_deploy.py` checks this.

R8. While `land_deploy` is set, close records the change as `pending` in `sdlc-deploy.json` in the git common dir (`DEPLOY_RECORD`). The write happens under `_main_lock()` in the same span as its `Close` commit. After the deploy:
- done removes the entry;
- owed or failed rewrites it with the state, the command or the line, the exit, and the time.

A rerun of close runs the deploy only while the change's entry is `pending`. Writes use `newline="\n"`. Tests check three things: a stand-in deploy that reads the file while it runs finds `pending`; a done deploy leaves no entry; an owed one leaves its command.

R9. Close refuses a shipped change while `DEPLOY_RECORD` holds an entry for another change, in any state. The refusal names that change, the command to type (owed), the failure's line (failed) or "its close stopped before its deploy ran" (pending), and `sdlc.py deployed <NNN>`. It is found before anything is written, `--check` included, and checked again under `_main_lock()` before the merge. A test in `tests/test_deploy.py` checks the refusal, that `--check` shows it, and that the base branch is unmoved.

R10. `sdlc.py deployed <NNN>` removes that change's entry from `DEPLOY_RECORD`. The change is matched by `names_change()`. With no entry, it refuses with exit 1 and writes nothing. It is in neither `READ_ONLY` nor `ALLOW_RULES`. A test in `tests/test_deploy.py` checks the removal, the refusal, and both lists.

R11. `status` shows each entry in `DEPLOY_RECORD` under Needs you: its change, its state, the command or line, and the way on (`<command>`, then `sdlc.py deployed <NNN>`). `status --json` carries the entries as `deploys`, which is `[]` when there are none. The board's `/state.json` carries the same `deploys`, and the page builds a card for each under Needs you with `textContent`. Such a card enters neither `column()` nor `needs_of()`. Tests in `tests/test_status.py` and `tests/test_board.py` check this.

R12. When the base branch names `land_deploy`, `land-check` changes in three ways:
- every change in the batch carries a `deploy` signal (kind `deploy`), so `clear` is false and the batch never passes itself;
- `land_question()` adds the clause `each change's deploy (<command with {id}>) run from the main checkout after its close, in order, stopping at the first owed or failed`;
- `land_shown()` names the command.

With the key unset, the question and `shown` are unchanged. A test in `tests/test_land.py` checks both cases.

R13. `train --run` stops after a `land --close` whose report's `deploy.state` is `owed` or `failed`, with the change landed and the train still under way. The stop's `reason` names the change and the command to type, or the failure's line. Its `way_on` says to run it, then `sdlc.py deployed <NNN>`, then rerun `/sdlc-factory:land`. The exit JSON's `deploys` lists each landed change's deploy state. When the push was also refused, the stop names both. A test in `tests/test_train.py` checks this.

R14. Autopilot changes in three ways:
- when the base branch names `land_deploy`, its `preview_question()` names the deploy command its yes approves;
- a landing whose train stopped on a deploy ends the run after the steps in flight, its end reason naming the change and the command or line;
- no train begins after it in that run.

A test in `tests/test_autopilot.py` checks this.

R15. A builder's `- PERSON: [before build] <step>` line is a before-build step. The marker is read right after `- PERSON:`, in any case, with any run of spaces inside it and with or without one pair of backticks around it. A marker anywhere else in the line is no marker, and a plain `- PERSON:` line reads as today. `person_steps()` keeps listing it, its marker dropped. A test in `tests/test_factory_loop.py` reads at least five shapes, `R4:` after the marker among them.

R16. `factory.py decisions` files each before-build step of the current run's builder reports once, as an open blocking ledger line:
- its text is `Before the slow gate: <step>`;
- its source is the builder's round;
- its options are `done` and `not needed`, in that order.

So `verdicts` names `decide` at its next reading, ahead of gate, review and approve. A rerun files nothing again. A test checks the filing, the `decide` step, and that a rerun adds nothing.

R17. Autopilot never answers such a line. `autopilot_answer()` gives the person's reason (`AUTOPILOT_PERSON`), `answer --by autopilot` refuses it and writes nothing, and the change is held for the person. A test in `tests/test_autopilot.py` checks this.

R18. A before-build step whose ledger line the person decided with an answer starting `done` or `not needed` leaves `person_steps()`. The landing's `person`, its question clause and autopilot's person hold then don't name it again. An open one, or one answered otherwise, stays. A test checks all three answers.

R19. These docs say what this change does, each named by a `checks.md` section that greps for the key phrases:
- `docs/REFERENCE.md`: `commands.land_deploy`, `{id}`, the `SDLC-OWED:` line, the pending, owed and failed states, `sdlc.py deployed`, and that close never retries;
- `AGENTS.md`'s *Closing* paragraph: the deploy step, the record, and never a failed close;
- its *The factory* paragraph: `land --close` runs the host's deploy through `sdlc`'s close;
- `plugins/factory/README.md`: the `[before build]` marker and the train's deploy stop;
- `plugins/factory/agents/builder.md`: when to write the marker;
- `plugins/factory/skills/build/SKILL.md`;
- the land skill: the deploy stop's report;
- the close skill: its question naming `deploy.command`, its report of each state;
- `landing.py`'s docstring.

R20. `docs/FEATURES.md` has an entry for the deploy after landing, with its `Specified:` and `Depends on:`, and `sdlc.py deployed` is in the surface `retro` builds from `COMMANDS`. Checked by a `checks.md` section, and by `tests/test_feature_map.py`'s existing checks of every entry.

## Design

**Where the deploy runs: in `sdlc.py close`.** It is a new step in `closing.py`, `_step_deploy()`, run by `_run_close_steps()` after the push (or the nudge) and before `_step_cleanup()`. Its plan, `_deploy_plan()`, is built in `_close_preview()` beside the cleanup's, from the same config `at` (`_config_at(main, start)` once a start ref exists). So a change never turns on its own deploy, and `close --check` shows `deploy: {command}` for the close skill's question. A drop builds no plan.

Running the deploy in close means a hand close runs it behind close's question, and the factory gets it through `land --close` with no new host command of its own. The factory's list of the places it runs a host's command stays as it is. As with the cleanup, the plan is `None` when the key is unset, and nothing in the report changes then.

**The exit contract.** The step reads the command's stdout. If its last non-empty line, with trailing whitespace and `\r` stripped, starts `SDLC-OWED: `, the deploy is owed and the rest of that line is the command the person types, shown and never run by the plugin. Otherwise exit 0 is done, and anything else (a non-zero exit, `TimeoutExpired`, an `OSError`) is failed, with the last non-empty output line.

A line, not an exit code in config: the person's command has to come from the host anyway, and the line carries both the mark and the command in one place. This follows `[land] probe`'s `SDLC-PROBE:` line. `DEPLOY_TIMEOUT` is a constant, 1800 s, beside `CLEANUP_TIMEOUT`.

**The record.** `DEPLOY_RECORD = "sdlc-deploy.json"` lives in the git common dir, beside `CI_CACHE` and `UPDATE_CACHE`, and is keyed by change folder name: `{state, command?, line?, exit?, why?, at}`. The reader and writer, `deploy_record()` and `_write_deploy_record()`, live in `sdlc.py`, because `status`, the board, `closing.py` and `cmd_deployed()` all reach them.

The record is written in four places:
- `_step_remove_folder()`'s span, right after `_close_commit()` and before the lock is let go, writes `pending`, so a close that dies before its deploy still leaves the deploy owed and visible;
- `_step_deploy()` removes the entry when done, or rewrites it when owed or failed;
- a refused push rewrites it as owed with `why`;
- a failed write of the record is said in the report (`deploy_record_failed`). It is never a failed close, and with no `pending` entry written, the deploy is not run and is reported owed.

A rerun of close runs `_step_deploy()` only while the change's entry is `pending`, so a deploy never runs twice.

**The refusal.** `_close_refusals()` adds one refusal for a shipped change while the record holds any other change's entry. That gives `--check` and the close skill's question the reason before anything is written. `_step_merge()` checks the same thing again under `_main_lock()`, since two closes can race between the check and the lock. Because each close writes its `pending` entry under that same lock, the next close's merge always sees it. That gives landing order: no change merges while an earlier one's deploy is pending, owed or failed.

**`sdlc.py deployed <NNN>`** is the person's word that an owed or failed deploy is now done. It removes the entry, under `_main_lock()` so it never races a close's write, and it never runs the deploy.

**Status and the board.** `status` reads the record (it is in `READ_ONLY`, and the read writes nothing) into `deploys` and a Needs you line for each entry. `board.py` adds `deploys` to `/state.json`, and `board.html` renders each as a card under Needs you with `textContent`, apart from the change cards, as `seed_drafts()` cards are.

**The factory's landing.** `land-check` reads the base branch's `land_deploy` through `factory._base_command(tree, base, "land_deploy")`. When set, each change gets the `deploy` signal kind and its text (`its deploy runs after its close: <command>`), `land_question()` gets its clause, and `land_shown()` gets a line.

In `_run_steps()`, the check after a `--close` result that reads `push_failed` also reads `out["deploy"]`. If the state is `owed` or `failed`, it ends the loop with a stop whose `next` is `close`, the change landed. `_run_end()` adds `deploys`, collected from each `--close` result. Since close's folder removal has run, the stop is recorded in no folder; the board and `status` show it from the record (R11).

A rerun before `deployed` reaches the next `land --close`, whose `sdlc.py close` refuses with R9's words, and the loop stops there with that refusal. So the rule lives in one place, core.

**Autopilot.** `preview_question()` gains the clause when the base branch's `[commands] land_deploy` is set. `land_batch()` reads the train's stop: a stop whose landed change's `deploys` entry is owed or failed sets `state["deploy_stop"]`. The loop treats `deploy_stop` like `cancel` (no new starts; a running train cancelled), and `end_reason()` names it. Autopilot runs the deploy only because its yes named it, and it stops the run, never lands the rest, at the first owed or failed one.

**The build's before-build step.** `PERSON_RE` is unchanged, so every reader of person's steps keeps working. A new `BEFORE_BUILD_RE` reads the marker at the start of the captured step: `^`?\[\s*before\s+build\s*\]`?\s*`, case-insensitive. `person_steps()` gains a way to return the steps with their marker flag and the marker dropped from their text, and `raised_decisions()` (or `cmd_decisions()` beside it) turns each marked step into a raise:
- kind `blocking`;
- text `BEFORE_BUILD_TEXT + step`;
- options `done` and `not needed`;
- source the report's round.

From there the existing machinery does the rest:
- filing once: `by_text`;
- `pending` → `decide`;
- the person's answer: `/sdlc-factory:decide`;
- the builder resumed with it: `decided`.

`autopilot_answer()` returns `None, AUTOPILOT_PERSON` for a blocking line whose text starts `BEFORE_BUILD_TEXT`, as it does for `upgrade` and `move`, so `answer --by autopilot` refuses and the change is held. `person_steps()` leaves out a marked step whose ledger line is decided by the person with an answer starting `done` or `not needed` (read with `read_ledger()`). A step autopilot could only have reached by refusing is never decided by it.

**Edge cases the requirements name:**
- a host with `land_deploy` and no `git.push`: the deploy runs after the nudge;
- a deploy that prints `SDLC-OWED:` and exits 0: owed;
- a train of one: stops after its only close, nothing left to refuse;
- a close in the plugin's own repo that hands off (`_handoff()`): the plan is read before the merge, as the cleanup's is, and the child runs the step;
- a before-build marker in a round after a restart: read only from the current run's reports, as `person_steps()` already bounds them.

## Contracts touched

- **Closing (`cmd_close()`).** "A refused push is `push_failed` and a failed cleanup `cleanup_failed`, never a failed close: the change has landed." The deploy follows the same rule: owed and failed are report keys, close exits 0, and a rerun never repeats a deploy that ran. The `close_cleanup` rule ("read from the base branch's config as it was before the merge, so a change can't turn on its own") applies to `land_deploy` word for word. Close's lock span grows by one small file write, the `pending` entry, before the lock is let go; the deploy itself runs outside the lock, so `new`, `inbox-commit` and `setup-commit` never wait on a deploy. AGENTS.md's *Closing* paragraph gains the step and the record (R19).
- **Writes before a WAIT.** None added. The record is written only by a close the person's yes (or the landing's, or autopilot's) approved, and by `deployed`, which the person runs. It is state in the git common dir, like the caches, and dirties no checkout.
- **The factory's host commands.** "`factory.py gate` and `check` … the only places it runs a host's command", plus `open-seed`, `shots` and `land-check`'s probe. Unchanged: the factory runs no deploy itself. `sdlc.py close`, called by `land --close` through `sdlc_path()`, runs it, as it already runs `close_cleanup` there. `landing.py`'s docstring and AGENTS.md's factory paragraph say so (R19).
- **A WAIT's approval (always Tier 2).** Three questions change what their yes approves: close's (the skill words it from `deploy.command`), the landing's (`land_question()`), and autopilot's preview (`preview_question()`). Each names the command when it is set, and none changes when it is unset. The landing's self-approval rule ("only when no change carries a risk signal") is kept by making `deploy` a signal, so a batch that runs a deploy never passes itself.
- **Autopilot.** It never answers a before-build step (`autopilot_answer()`, the `upgrade` and `move` pattern), and it ends its run at an owed or failed deploy. `--by autopilot` and the run's markers are untouched. `child_env()` doesn't apply, because close's host commands get `host_env()`, as the cleanup does.
- **`[review] sensitive`.** `scripts/closing.py`, `plugins/factory/scripts/landing.py` and `plugins/factory/scripts/autopilot.py` are all touched, so the change gets the deep review.
- **Modules loaded by path (`tests/test_modules.py`).** `_step_deploy()` and `_deploy_plan()` are close's alone and live in `closing.py`. The record's reader and writer are shared by `status`, the board, close and `deployed`, so they live in `sdlc.py` and are called as `sdlc.<name>`. The train's deploy stop lives in `landing.py`, the autopilot end in `autopilot.py`.
- **The scripts run on Windows.** The deploy runs through `_sh()`, text mode with `encoding="utf-8"` and `errors="replace"`, and the record is written with `newline="\n"`. The `SDLC-OWED:` parse is a pure function, and its tests are marked `portable`.
- **Narrow `allowed-tools`.** The close skill runs no new command: the deploy is the script's, behind the yes. `deployed` is in no skill's `allowed-tools`, `READ_ONLY` or `ALLOW_RULES`, because the person types it.
- **No contract needs to change.**

## Alternatives rejected

- **The deploy in the factory's train alone.** A hand close would land without its deploy, the very gap #446 reports. The factory would also gain a host command of its own and a record core can't read, and no close could refuse while a deploy is owed. Running it in `sdlc.py close` covers both paths with one step and one refusal.
- **Reusing `close_cleanup` with `close_cleanup_runs = true` (the subtraction).** The cleanup is a removal whose failure is shrugged off as `cleanup_failed`: it has no owed state, no record and no stop, and it runs last. Turning it into a deploy changes what an existing key means for hosts that already set it, and a host may want both. Removing nothing in its place would leave the gap.
- **An exit code the host names in config, as `[park] exit`.** That needs a second key, and the command the person types would still need a line of output. One `SDLC-OWED: <command>` line carries both, and follows `SDLC-PROBE:`.
- **Retrying a failed deploy, or letting the train go on past it.** A deploy has effects outside the repo, and the intent's constraint rules out both.
- **Holding `_main_lock()` through the deploy.** That would order closes without a record, but it would block `new`, `inbox-commit` and `setup-commit` for as long as a deploy runs, up to 30 minutes. The `pending` entry, written inside the lock, orders the closes instead.
- **A separate line shape for a before-build step (`- PERSON-FIRST:`).** Every reader of person's steps (the landing, `status`, `run_state`, autopilot's hold) would have to learn it, and one that didn't would drop it without a word. A marker inside `- PERSON:` reads as a plain person's step anywhere it isn't understood.
- **Telling the builder to raise an ordinary blocking decision instead.** No parsing would change, but autopilot answers a blocking line with its first option, so it would tick "done" on a deploy nobody ran. The landing would also go on listing the step. The filed line with a fixed text gives autopilot a line it can recognise and refuse.
- **Stopping at the train's `build` step instead of in the build.** That is where the failure shows today. Stopping there still stops the whole train at its tip, which the intent's Outcome rules out.
- **Autopilot landing the rest and reporting the owed deploy.** The intent's default is to stop. With close refusing while a deploy is owed (R9), every later train in the run would stop at its first close anyway, after paying for its gates.

## Verification

- `./check.sh`: ruff, the formatter check, pytest across the cores, and `claude plugin validate --strict`. A healthy run is all green, with the new tests in `tests/test_deploy.py`, `tests/test_train.py`, `tests/test_land.py`, `tests/test_autopilot.py`, `tests/test_factory_loop.py`, `tests/test_status.py`, `tests/test_board.py`, `tests/test_config_resolution.py` and `tests/test_skills.py` collected and passing.
- `uv run --group dev pytest -q -m portable` passes, including the `SDLC-OWED:` parse tests.
- `uv run --group dev pytest tests/test_adoption.py -q` passes: a bare repo with no `land_deploy` closes as before.
- `uv run --quiet --script scripts/sdlc.py config` in this repo prints `commands.land_deploy: null` and no unknown-key warning.
- The change's `checks.md` sections (R19, R20) pass through `/sdlc:ship`'s acceptance run or the factory's `accept`.
- The person's own checks, which no run can do:
  - in a scratch host with `land_deploy = "./deploy.sh {id}"`, where `deploy.sh` prints `SDLC-OWED: <a command>` and exits 3, land two changes with `/sdlc-factory:land`. The question names the deploy, the train stops after the first close with the command shown, `status` and the board show it under Needs you, and the next close is refused until `sdlc.py deployed <NNN>`. Then rerun and see the second land;
  - on the host that filed #446, land one real change whose deploy succeeds, and see the train go on;
  - read the close skill's and the landing's questions as worded, to judge that the deploy clause reads plainly.

