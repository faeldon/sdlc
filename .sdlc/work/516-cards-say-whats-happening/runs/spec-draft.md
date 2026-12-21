---
id: 516
slug: cards-say-whats-happening
kind: spec
created: 2026-12-21
updated: 2026-12-21
---

# 516 — The board's cards say what is really happening: a patch round in progress, and a deploy handed to the person · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

**The deploy handed to the person**

R1. `[commands] land_deploy_handover` is a known core key whose default is `[]`. `sdlc.py config` shows `[]` when it's unset and keeps a list like `[77]`. A value that isn't a list of whole numbers from 2 to 125 (`0`, `1`, `126`, `255`, `"77"`, `true`, a bare `77`) is a `config` warning that names the key, and is read as `[]`. Tests in `tests/test_config_resolution.py` fail if the default changes, if a bad value is kept, or if a bad value gives no warning. `test_a_host_with_nothing_gets_null_commands_and_the_plugins_files` pops the new key and asserts `[]`.

R2. `closing._stopped()` takes the handover codes. On exit 0 it returns `done`, as today. On an exit the codes list it returns `state: waiting` with the same `exit`, `line` and `tail` a stopped deploy keeps. On any other exit it returns `stopped`, as today. A timeout, or a deploy that never ran, is `stopped`, whatever the list holds. A parametrized test in `tests/test_deploy.py` fails if exit 77 with `[77]` isn't `waiting`, if exit 3 with `[77]` isn't `stopped`, or if a timeout with `[77]` isn't `stopped`.

R3. Only a `waiting` outcome reads anything from the output. It reads the newest line of stdout's kept tail, then of stderr's, that parses as a JSON object whose `command` is a non-empty string. That string, stripped, is kept as `person_command`. No other key of that line is read, and no line outside the kept tails (20 lines per stream, each cut to 300 characters) is read. One test fails if `person_command` is read from:
   - a JSON array;
   - a `command` that is a number, empty, or whitespace;
   - a line longer than 300 characters (cut, so it no longer parses);
   - any line of a `stopped` or `done` deploy.

   The same test fails if the newer of two JSON lines doesn't win, or if a JSON line on stdout followed by the task runner's own error on stderr gives no command.

R4. The person's command is never run. A test sets `person_command` to a command that would create a file. After `close` (and a rerun of it), `status`, `board`'s `/state.json` and `deployed`, the test fails if that file exists. A rerun of close on a `waiting` entry runs nothing and writes nothing, as it does for `stopped`. That is asserted in the same test by the deploy script's run log holding one line.

R5. Close reads the codes from the base branch's config as it was before the merge, the same `cfg` that `_deploy_plan()` reads `land_deploy` from. A test fails if a change whose own commit adds `land_deploy_handover = [77]` has its own exit-77 deploy recorded as anything but `stopped`. The test also fails if the next change's exit-77 deploy, after that config has landed, isn't recorded as `waiting`.

R6. A `waiting` deploy:
   - leaves the change landed, with close exiting 0;
   - stays out of the report's `done`;
   - has a `DEPLOY_RECORD` entry `{state: waiting, command, at, exit, line, tail, person_command?}`;
   - refuses every other change's close with its line, as a `stopped` one does;
   - is removed by `sdlc.py deployed <NNN>`.

   `deployed`'s help names a waiting deploy beside a stopped one. Tests in `tests/test_deploy.py` fail on each.

R7. `sdlc.deploy_line()` words a `waiting` entry as `<change>'s deploy is waiting on you (exit <n>): <person_command, else its line>; once you've done it, sdlc.py deployed <NNN>`, adding `, then /sdlc-factory:land` while a train names it. `deploys_of()` carries `person_command`, and `status` lists the deploy under Needs you, with its kept lines under it. `test_each_deploy_line_says_only_what_happened` gains the `waiting` rows (with a command and without). A `tests/test_status.py` case fails if a waiting deploy is missing from Needs you or reads `stopped`.

R8. On the board, a `waiting` deploy's card is in the attention band with the badge `deploy · waiting on you`. Its drawer shows:
   - how it ended: `handed to you (exited <n>)`;
   - the person's command as code text with a copy button, when there is one;
   - then `sdlc.py deployed <NNN>` to copy, and `/sdlc-factory:land` while a train holds it.

   Every node is built with `h()`. Node-run tests in `tests/test_board.py` fail if a waiting card reads `stopped` or `close stopped`, or if the drawer says `its close stopped`. They also fail if the drawer's copies are anything but `[person_command, "sdlc.py deployed <NNN>"]` (with a command) or `["sdlc.py deployed <NNN>"]` (without). `test_the_deploy_drawer_is_built_by_h` keeps passing.

R9. The factory's train still stops at a `waiting` deploy (`_deploy_stop()`), and autopilot still ends its run there (`deploy_stop()`), each with that change landed. Their words come from `train.deploy_said()`, which says `is waiting on you (exit <n>): <person_command, else line>` for a waiting deploy and is unchanged for every other state. Tests in `tests/test_train.py` and `tests/test_autopilot.py` fail if a waiting report doesn't stop the loop or end the run, or if `deploy_said()` and `sdlc.deploy_line()` disagree on how a waiting or a stopped deploy ended.

R10. With `land_deploy_handover` unset, every deploy reads as it does today. `test_the_marker_is_only_a_line` and `test_the_record_holds_only_deploying_or_stopped` pass with their parametrization unchanged, exit-77 rows included. The suite's existing deploy tests (`tests/test_deploy.py`, the deploy cases of `tests/test_land.py`, `tests/test_train.py` and `tests/test_autopilot.py`) pass unedited.

**The patch round on the card**

R11. `run_records.card_reading()` adds `patch_rounds`: one row per patch round whose ask record the records ledger vouches for, in round order, through a new `run_records.patch_round_rows()`. Each row holds:
   - `round`;
   - `state` and `why`, by `patch_reading()`'s rule;
   - `built`, `gate` (`round_gate()`, vouched only) and `reviews`, read as `_round()` reads a B or L round, from `build/patch-<k>.md`, `build/patch-<k>.gate.md` and `reviews/patch-<k>/`;
   - `builds`: `{answers, directions, kept}`, where `answers` and `directions` are ids (`D6`, `R1`) and `kept` is each kept line as `<round> <role>` (`land-1 code`). `builds` is None when the ask record won't read.

   An unvouched ask record gives no row. A fixture test in `tests/test_board.py` covers rounds that are running (no report; report with no gate; red gate; green gate), done (reviewed and not), stopped, and unvouched, plus two rounds at once. It fails on any row it doesn't expect.

R12. The ask record's line patterns are defined once. `PATCH_ANSWER_RE`, `PATCH_KEPT_RE` and `PATCH_DIRECTION_RE` move from `factory.py` to `run_records.py`, and `factory.py` reads them as `run_records.<name>`, as it already reads `PATCH_ASK_RE` and `PATCH_WHY_RE`. A test runs `factory.read_patch_ask()` and `run_records.patch_round_rows()` over the same ask fixtures and fails if their answers, directions or kept lines differ. `tests/test_modules.py`'s rule that no factory script defines a name `run_records.py` defines keeps passing.

R13. The card shows a `P<k>` row for each patch round, after the `B` rows and before the `L` rows. Its cells are build, gate, review and the round's end, each saying its state in words:
   - review reads `reviews <n>`, or `no review` for a done round with no replies;
   - the end reads `done`, `stopped` (with its `why` as the title), or nothing yet while the round runs.

   `test_rounds_are_labelled_b_and_landings_l` gains `` `P${r.round}` ``, and a node-run test of the new row fails on a missing cell or a wrong label.

R14. While the newest patch round is running, at `stage: test` or on a put-back change at `stage: shipped`, the board gives the card a `patching` reading (`board._patching()`). Its live step comes from the round's records alone:
   - no report: `build`;
   - a report and no vouched gate verdict: `gate`;
   - a red last gate: `gate`, labelled `fixing`;
   - a green gate: `review`, labelled `reviews <n>`.

   That step is marked in the `P<k>` row. The `→ now:` line reads `→ now: patching · <label>` in place of the build or landing line, and the B and L rows stay. Tests fail if any record state gives another step, if a done or stopped round still gives a `patching` reading, or if the page's `→ now:` line for a patching card isn't `patching · <label>`.

R15. Under the rows, one line names what the newest patch round builds, ids only: `P<k> builds: D6, R1, land-1 code`. A test whose ledger gives D6 and R1 long words fails if any of those words appears on the card.

R16. `board.next_action()` gives a change whose newest patch round is running (at `test`, or put back at `shipped`) `the factory is patching it, in patch round <k>: wait for it, or /sdlc-factory:build <NNN> if its session ended`. This comes ahead of the landing's and `shipped`'s own texts. `PRECEDENCE` and `BOTH` in `tests/test_board.py` gain the pairs, and fail if a put-back change in a patch round reads `/sdlc-factory:land <NNN>` or a landing's text.

**What the docs say**

R17. `checks.md` section *The docs name the handover*: a `sh` block that exits 0 only when each of these names `land_deploy_handover` and `waiting`:
   - `docs/REFERENCE.md` (the configuration sample, the `land_deploy` paragraph, the deploy record's states and the board's words);
   - `AGENTS.md`'s *Closing* block;
   - `plugins/factory/README.md`'s deploy paragraph;
   - `skills/close/SKILL.md`'s report step.

R18. `checks.md` section *The supervisor reads a handover as the person's*: exits 0 only when `plugins/factory/prompts/orienting.md` names a deploy waiting on the person under pick 2 (a change waiting on the person) and keeps a deploy that stopped under pick 1.

R19. `.sdlc/setup.json` is recorded from the change's own checkout (`sdlc.py record`), so `test_this_repos_setup_record_is_current` passes with the new key. `test_agents_md_architecture_stays_a_map` passes, so the *Closing* block stays within 30 lines.

## Design

### Assumptions, checked in the code

- Close runs a host's deploy in `closing._step_deploy()` through `_run_deploy()`, and `_stopped()` is the one place that turns an exit into an outcome. `_deploy_plan()` takes its command from `cfg`, the base branch's config before the merge (`_config_at()`).
- `DEPLOY_RECORD` already holds states other than `deploying` and `stopped` safely. `deploy_record()` returns entries as written. `_open_deploys()` refuses for any entry. `deploys_of()` and `status` show any non-running entry under Needs you. `cmd_deployed()` removes an entry in any state. The comment above `DEPLOY_RECORD` says an entry in another state is "read as written (503)".
- The train's `_deploy_stop()` and autopilot's `deploy_stop()` stop at any state but `done`. So a new state already stops both. Only their words, `train.deploy_said()`, need it.
- A patch round writes no step file. `patch-verdicts` works out its next step from the records, and writes only `.done.md` or `.stop.md`, on `--record`. Its records are `run_records.PATCH_RECORDS`: `build/patch-<k>.{ask,md,gate.md,done.md,stop.md}` and `reviews/patch-<k>/`. Their shape matches a B or L round's, so `run_records._round(folder, "patch", k, …)` reads them as is.
- Today the board sees only the newest patch round, through `run_records.patch_reading()` (`entry["patch"]`). It uses it in `next_action()` at `stage: test` alone, and `column()` uses it for Building.

### The handover

1. **Config.** `CONFIG_KEYS["commands"]["land_deploy_handover"] = []`. `_apply_config()` gets one more branch for a list of exit codes, whole numbers from 2 to 125, not bools. Anything else warns `commands.land_deploy_handover must be a list of exit codes from 2 to 125` and keeps `[]`. `drift` then reports the key as new until `sdlc.py record` runs (R19).
2. **Plan.** `_deploy_plan()` adds `handover`, the list from `cfg`. With `cfg` None the deploy never runs, so it needs no list (R5).
3. **Outcome.** `_run_deploy(main, command, handover)` passes the list to `_stopped(code, stdout, stderr, handover=())`. A code in `handover` returns `waiting` with the same fields a stopped deploy keeps, plus `person_command` when `_person_command(tail)` finds one (R3). The timeout path and the can't-start path stay `stopped` (R2).
4. **Record and report.** `_step_deploy()` needs no new branch: anything not `done` is kept with `at`, and isn't added to `done`. The outcome's `command` is still the deploy's own.
5. **Readers.**
   - `deploy_line()` gets the `waiting` form (R7), using `deploy_ended()` for the parentheses.
   - `deploys_of()` adds `person_command` to the keys it copies.
   - On the page, `deployWords()`, `deployView()` and `deployEnded()` gain the waiting case (R8). The default branches for an older plugin's unknown state stay as they are.
   - `train.deploy_said()` gains the waiting case (R9).
   - Close's `--check`, `_open_deploys()` and `cmd_deployed()` need no change but `deployed`'s help.

### The patch round

1. **Records.** `run_records.patch_round_rows(folder, ledger, unrun)` walks the vouched ask records in order. Each row is `_round(folder, "patch", k, unrun, [], ledger)`, plus `state` and `why` from one helper that `patch_reading()` now shares (its result unchanged), plus `builds` from the ask record's lines (R11, R12). `card_reading()` returns the rows as `patch_rounds`.
2. **The live step.** `board._patching(entry)` takes the last row while `state` is `running` and the stage is `test` or `shipped`, and picks the step by R14's order. It returns `{round, steps, step, label, builds}`, which the card carries as `entry["patching"]`. It doesn't touch `entry["progress"]`, so `land_stop`, `column()` and `status` read exactly what they read today.
3. **The page.**
   - `patchRow(r, live)` draws the four cells.
   - `roundRows()` puts P rows between B and L rows, and marks the live step on the running round's row.
   - When `c.patching` is set, the `→ now:` line is `patching · <label>`, and the build or landing notes under it are left out.
   - `patchBuilds()` writes the one ids line for the newest round (R15).
   - Every node is built with `h()` and text.
4. **The next step.** The patch-running branch of `next_action()` moves up to just after ship-by-hand. It covers `test` and `shipped` alike, using `entry["patch"]` (the newest round) (R16).

### Edge cases

- Several patch rounds give one P row each. Only the newest can run, since `cmd_patch()` refuses a second while one runs.
- A round stopped by its review shows `stopped` in its end cell, with the `why` saying the next round is offered.
- A round with no review due goes from a green gate to `done`. Until `--record` writes `done`, the live step reads `reviews 0`. That lasts only the moment between the gate and the record, and the label never claims a reviewer is running.
- A handover deploy whose script printed no JSON reads `waiting on you (exit 77): <its last line>`.
- A deploy run before the key was set keeps its `stopped` entry. Nothing rewrites a record.

### Boundaries

- **Always:** run a deploy once; record a handover as `waiting`, never `done`; stop the train and autopilot at it; keep the board read-only.
- **Ask first:** nothing new. Close's question already names the deploy.
- **Never:**
  - run, parse further, or log the person's command;
  - retry a deploy;
  - read output for any outcome but `waiting`;
  - reuse `[park] exit`;
  - touch `column()`, `needs_of()` or the patch round's own records.

## Contracts touched

- **Closing: "nothing read into what it prints" (AGENTS.md *Closing*; 488 R2; REFERENCE.md "A host's `SDLC-OWED:` lines are no longer read"). This design changes that policy, and it is the person's decision.** 488 made a deploy's output text that close never reads. This change reads one JSON line's `command`, and only after an exit the host itself listed as a handover. With the key unset, close reads nothing, as today (R10). The outcome is decided by the exit code alone, never by the text: the JSON only adds words to a `waiting` that the exit already decided. The *Closing* sentence becomes "nothing read into what it prints but a handover exit's one `command` line", within the block's line budget (R19).
- **Run once, never retried; `stopped` a report key, never a failed close.** Unchanged. `waiting` is a third report state of the same kind: close exits 0, and a rerun runs nothing (R4, R6).
- **A change can't turn on its own close behaviour.** The codes come from the same pre-merge `cfg` as `land_deploy` (R5).
- **The board writes nothing and builds every node with `textContent`.** New nodes go through `h()`. `_patching()` and `patch_round_rows()` only read, and open the ledger the way `_vouched_record()` already does (R8, R13).
- **`run_records.py` is the one reader of a run's records, and no factory script defines a name it defines.** The ask patterns move there rather than being copied (R12). `patch_round_rows()` avoids `factory.patch_rounds`' name.
- **Additive config (SDLC.md *Tiers*).** A new key whose default keeps today's behaviour, recorded in `setup.json` (R19). It isn't `breaking`: nothing old is misread.
- **`[review] sensitive`.** The diff touches `scripts/closing.py` and `plugins/factory/scripts/train.py`, so it gets the deep review. `autopilot.py` needs no edit, because `deploy_stop()` already stops on any state but `done`.
- **Two versions in one run (REVIEW.md).** An older `train.py` that gets a newer close's `waiting` report still stops, because it stops on any state but `done`, and words it `stopped (exit 77)`. An older `sdlc.py` reading a `waiting` entry treats it as an unknown state: it refuses, shows it and removes it (503). Neither path is unsafe.
- **A new rule blind to a kind already there.** Each deploy reader is named above for each state it can meet: `deploying` (running or crashed), `stopped`, `waiting`, and an older plugin's unknown one. The patch rows cover running, done, stopped and unvouched.

## Alternatives rejected

- **`stopped` with a `handover: true` flag.** Every pinned reader would go on calling it `stopped`, so only the readers that remembered the flag would change their words. A state of its own makes every reader that words a deploy handle it, and the readers that only stop on "not done" are already right.
- **Reusing `[park] exit`.** A park is a busy resource the factory retries before a deadline. A handover is the person's step that nothing retries, so one shared code would make each look like the other. The intent rules this out.
- **Bringing back `SDLC-OWED:` lines or a list of steps.** 488 removed both. One opt-in exit code plus one optional `command` reads far less, and the outcome never depends on the text.
- **Reading the person's command from any line, or from the whole output.** It would be unbounded and would read lines close never keeps. The kept tails are already bounded and already shown to the person.
- **Exit codes 2–255, as `[park] exit` allows.** 126 and 127 are the shell's "can't run", and 128 and above are its signals. Either one listed would turn a real failure into "waiting on you".
- **Running `patch-verdicts` for the live step.** That is `factory.py`, which core never runs. It also runs the evidence checks and git, on every poll.
- **A step file the patch round writes.** It would be a new record, which the factory would have to vouch for and keep in step. The round's own records already say how far it has got.
- **Folding the patch round into `entry["progress"]`.** It would change `land_stop` and the landing track that `status` reads alike, so the card and `status` could disagree.
- **Dropping the next-step text in favour of the P row (the subtraction).** The row says how far the round has got. The text is what the person does next, and today it says `/sdlc-factory:land` for a put-back change mid-patch, which is wrong. Both stay, fixed.

## Verification

- `./check.sh`: ruff, the format check, pytest, then `claude plugin validate --strict`, all passing, with no test collected as zero.
- `uv run --group dev pytest -q tests/test_deploy.py tests/test_config_resolution.py tests/test_status.py tests/test_board.py tests/test_train.py tests/test_autopilot.py tests/test_modules.py -n auto`: all pass. The new handover, patch-row and pinned-pattern tests are among them.
- `uv run --quiet --script scripts/sdlc.py drift`: reports nothing. `sdlc.py config` shows `"land_deploy_handover": []`.
- `uv run --quiet --script scripts/sdlc.py accept <NNN>`: the two `checks.md` sections pass.
- The person's checks, not requirements:
  - On a scratch host, set `land_deploy = "sh deploy.sh {id}"` with a script that prints `{"command": "! make deploy -- {id}"}` and exits 77, and `land_deploy_handover = [77]`. Close a change, then look at the board: the card should read `deploy · waiting on you`, and the drawer should show the command and the copy buttons. `status` should list it under Needs you, and `sdlc.py deployed <NNN>` should clear it.
  - Look at a card during a real patch round: `P1`, `→ now: patching · gate`, `P1 builds: D6`. This is the board's UI pass, at the person's prompt.

