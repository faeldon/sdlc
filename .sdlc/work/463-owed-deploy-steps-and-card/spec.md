---
id: 463
slug: owed-deploy-steps-and-card
kind: spec
created: 2026-12-19
updated: 2026-12-19
---

# 463 — An owed deploy lists the person's steps, and its card opens on them · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Facts checked in the code, taken as given below. `closing.py`'s `deploy_outcome()` is pure and reads only stdout's last non-empty line as a marker. `_step_deploy()` overwrites the `pending` entry with `{**outcome, "at"}`, so an `owed` or `failed` record loses the deploy command that ran. `sdlc.py`'s `deploy_line()` is the one wording that close's refusal (`_open_deploys()`), `status` and the board use. `deploys_of()` is what `status --json` and the board's `/state.json` carry. `landing.py`'s `_deploy_stop()` and `autopilot.py`'s `deploy_stop()` read close's `deploy` report, never the record. The board writes nothing. Core today reads only the factory's train run lock, never `TRAIN_STATE`.

1. **Several steps.** `deploy_outcome()` reads as the owed steps the trailing run of stdout's non-empty lines that each match `SDLC-OWED:` (trailing whitespace and `\r` dropped), in order. It returns `state: owed` with `steps` (that list) and `command` (`steps[0]`), whatever the exit. A marker followed by any other non-empty line is not in the run, as today. Test: `test_the_owed_line_is_read_in_every_shape` (tests/test_deploy.py) gains these rows, and fails if any is read otherwise:
   - two markers give `steps: ["./a", "./b"]`;
   - markers with blank lines between them give all of them;
   - `SDLC-OWED: ./a`, then `ran`, then `SDLC-OWED: ./b` gives `steps: ["./b"]`.

   Its existing row with two markers changes from `command: "./b"` to both steps. That is a deliberate change of meaning (see Contracts touched).
2. **One marker reads as today.** One marker line gives `state: owed`, `command` and `steps` equal to `[command]`. With no train naming the change, `deploy_line()` returns word for word the sentence it returns today: `<change>'s deploy is owed: run <command>, then sdlc.py deployed <NNN>`. Test: `test_one_owed_line_says_what_it_said` asserts the literal string.
3. **An empty marker is a fault.** A marker with nothing after it anywhere in the trailing run reads as `failed`, with the exit and that marker's own line, as a lone empty marker does today. Test: a row in `test_the_owed_line_is_read_in_every_shape` (`SDLC-OWED: ./a` then `SDLC-OWED:` gives `failed`, `line: "SDLC-OWED:"`).
4. **Exit and tail kept, bounded.**
   - An `owed` or `failed` outcome carries `exit` (the deploy's exit code) and `tail`, which is `{"stdout": [...], "stderr": [...]}`. Each list holds that stream's last `DEPLOY_TAIL` (20) non-empty lines, trailing whitespace dropped, each cut to `DEPLOY_LINE` (300) characters.
   - A `done` outcome stays exactly `{"state": "done"}`.
   - Test: `test_the_tail_is_kept_and_bounded` feeds 1,000 lines of 400 characters on each stream and asserts 20 lines of 300 on each, the last ones, in order. `test_runs_once_from_main_after_the_push_and_before_the_cleanup` still asserts `{"state": "done"}`.
5. **A hung or unstartable deploy keeps what it said.**
   - On a timeout the outcome's `exit` is `None` and its `tail` is whatever was captured before the kill. The captured output is decoded as UTF-8 with `errors="replace"`, since `TimeoutExpired` holds bytes whatever the text mode.
   - A command that can't start has empty tail lists.
   - Test: `test_a_hung_deploy_times_out_and_the_close_stands` echoes a line before it sleeps and asserts the line is in `tail.stdout`.
6. **The record keeps the deploy command.**
   - For an `owed` or `failed` deploy, close's `deploy` report and its record entry carry `deploy_command`: the `land_deploy` command close ran. When the push was refused, it is the command close would have run.
   - Owed by a refused push, the entry is `steps: [<deploy command>]` with its `why` and no `exit` or `tail`.
   - Test: `test_an_owed_deploy_lands_and_keeps_its_command` asserts the entry's `steps`, `deploy_command`, `exit` (3) and `tail`. `test_a_refused_push_never_runs_the_deploy` asserts `steps` and `deploy_command`.
7. **A record from before reads.** `sdlc.deploy_steps(entry)` returns an entry's `steps` when they are a non-empty list of strings. For an `owed` entry without them it returns `[command]`. Every other state gives `[]`. `deploy_line()`, `deploys_of()`, close's refusal and the board read an entry with no `steps`, `exit`, `tail` or `deploy_command` and raise nothing. Test: `test_a_deploy_record_from_before_still_reads` (tests/test_deploy.py) writes `{"state": "owed", "command": "./admin.sh 9", "at": "t"}` and asserts the steps, the sentence and close's refusal.
8. **`status` and the board get the same steps.**
   - `deploys_of()` adds `steps` (from `deploy_steps()`), `deploy_command` and `train` to each deploy. `deploy_command` is the entry's own, else a `pending` entry's `command`.
   - `train` is true only when the factory's train state in the git common dir (`TRAIN_STATE`) reads as `read_train()` would accept it and names the change in its `order`. It is false when there is no train state or it won't read.
   - For two or more steps, `said` names every step in order, then `sdlc.py deployed <NNN>`.
   - When `train` is true, `said` ends `, then /sdlc-factory:land`.
   - It writes nothing.
   - Test: `test_status_shows_each_open_deploy_under_needs_you` (tests/test_status.py) gains an entry with three steps. It asserts `--json`'s `steps` and the text line naming the three in order, and that the git common dir is unchanged. A second case writes a train state naming the change and asserts `train` and `/sdlc-factory:land`.
9. **The landing's stop names the same steps.**
   - `_deploy_stop()` names each of `deploy.steps` (else `[deploy.command]`), in order, in its `reason` and its `way_on`, before `then sdlc.py deployed <NNN>` and `then rerun /sdlc-factory:land`.
   - Autopilot's `deploy_stop()` names them in the same order.
   - Test: `test_a_refused_push_and_an_owed_deploy_are_both_named`'s sibling `test_the_train_stop_names_every_owed_step_in_order` (tests/test_train.py), and a row in `test_land_batch_reads_a_deploy_stop` (tests/test_autopilot.py).
10. **Core's copy of the train state's name and shape is pinned.** `factory_records.TRAIN_STATE` equals `landing.TRAIN_STATE`. `factory_records.train_order(text)` returns the `order` list exactly when `factory.read_train()` would accept the same text (a dict with a list `order` and a dict `changes`), and `None` otherwise. Test: beside `sdlc.factory_records.TRAIN_RUN_LOCK == factory.landing.TRAIN_RUN_LOCK` in tests/test_board.py, plus a parametrized test over good, truncated and wrong-typed state texts.
11. **The card says its state in words, and opens.**
    - `deployCard()` builds a `button` (`type="button"`) with class `card deploy needs-you` and `data-deploy` set to the change.
    - Its badge reads `deploy · your steps` for owed, `deploy · failed` for failed, and `deploy · pending` for pending.
    - `said` is its summary.
    - Test (node): `test_an_owed_deploy_stripes_as_needs_you` keeps its class assertion and gains the tag, the attribute and the three badges.
12. **A failed card says how to mark a step as the person's.** A failed deploy's card carries one line saying that a step that is the person's, not a fault, is marked by ending the deploy's output with an `SDLC-OWED: <command>` line per step. An owed or pending card has no such line. Test (node): `test_a_failed_deploy_card_names_the_owed_marker`.
13. **The deploy drawer.** A click on a deploy card opens the drawer through `openDeploy(change)`, which fills it from `deployView(d)` in the page's cards section. The drawer shows:
    - the state in the same words as the badge;
    - each step in an ordered list, each through `copyable()`;
    - the deploy command that ran and its exit;
    - the tail's stdout and stderr lines, each under its own label.

    The way on is `copyable("sdlc.py deployed <NNN>")`, then `copyable("/sdlc-factory:land")` only when `train` is true. The drawer has no file list and no Raw toggle. A poll that changes `deploys` repaints it, and when the entry is gone it says the deploy has been cleared. Closing it returns focus to the card. Tests:
    - `test_a_deploy_card_opens_a_drawer_on_its_steps` (node) asserts the order of the steps, the copy commands, the tail and the way on, with and without `train`;
    - a static test asserts `deployView`, `openDeploy` and `deployCard` use `h()` and no `innerHTML`;
    - `test_the_state_and_page_carry_each_open_deploy` asserts that `board.state()` carries the new fields and leaves the record's bytes unchanged.
14. **The skills say the steps.** `/sdlc:close`'s `SKILL.md` tells the model to show each of `deploy.steps`, in order, with `deploy.exit` and `deploy.tail` on a failure. `/sdlc-factory:land`'s `SKILL.md` tells it to report the stop's steps as the stop gives them. The check is the `checks.md` section *The skills show every owed step*: a `grep` for `deploy.steps` in both files.
15. **The docs state the form and the record.**
    - `docs/REFERENCE.md`'s deploy section states the several-steps form (the trailing `SDLC-OWED:` lines, in order), what one marker means, and what the record keeps (`steps`, `deploy_command`, `exit`, a tail of 20 lines a stream).
    - `plugins/factory/README.md` says "its last lines `SDLC-OWED:`".
    - `AGENTS.md`'s list of the factory files core reads gains the train state, for the deploy's way on.
    - The check is the `checks.md` section *The docs state the several-steps form*: `grep`s for each phrase.

## Design

**Reading the output (`closing.py`).** `deploy_outcome(code, stdout, stderr)` stays pure. It walks stdout's non-empty lines from the end while each matches `DEPLOY_OWED_RE`, and reverses that run to get the steps. If the run is non-empty and every marker has a command, the outcome is `owed` with `steps`, `command` (the first step), `exit` and `tail`. If any marker in the run is empty, the outcome is `failed` with that line. With no run, the rules are as today: `done` on exit 0, else `failed` with `exit`, `line` and `tail`. A new `_tail(text)` gives the last `DEPLOY_TAIL = 20` non-empty lines, each rstripped and cut to `DEPLOY_LINE`. `tail` is `{"stdout": _tail(stdout), "stderr": _tail(stderr)}`. The streams stay separate, never merged, because the marker is read from stdout alone, and a stderr line after the markers must not hide them.

`_run_deploy()` handles the `TimeoutExpired` branch by decoding `e.stdout` and `e.stderr` (bytes, str or None) and returning `failed` with `exit: None`, today's line and their tail. The `OSError` branch returns empty tail lists.

**Recording what ran.** `_step_deploy()` adds `deploy_command: plan["command"]` to every outcome that isn't `done`, before it reports and writes. The refused-push and unreadable-config branches build `{"state": "owed", "command": c, "steps": [c], "why": ..., "deploy_command": c}`. The record write is unchanged (`{**outcome, "at"}` under `_main_lock()`), so the bound on the entry is the bound on the tail: about 12 KB at most for one deploy.

**Reading the record (`sdlc.py`).**
- `deploy_steps(entry)` is the one reader of steps, with the fallback to `command` that R7 names.
- `deploy_line(change, entry, train=False)` keeps the one-step and failed sentences as they are. With two or more steps it says `<change>'s deploy is owed<why>: your steps, in order: 1. <a>; 2. <b>; …; then sdlc.py deployed <NNN>`, with `, then /sdlc-factory:land` when `train`.
- Close's refusal calls it without `train`: close is core, and its way on is `deployed`.
- `deploys_of(home)` reads the train state once a call through the new `_train_order(home)`. That function reads `git_common_dir(home) / factory_records.TRAIN_STATE` and gives `factory_records.train_order(text)`, or `None` on any `OSError`. `deploys_of` then builds each deploy's `steps`, `deploy_command`, `train` and `said`.
- `status`'s text prints `said` as today, so its line names every step in order. The JSON carries the list.

**Core's copy of the factory's file.** `factory_records.py` gains `TRAIN_STATE = "sdlc-factory-train.json"` and the pure `train_order(text)`. It mirrors `read_train()`'s check: valid JSON, a dict, a list `order` and a dict `changes`. It never opens a file. Pinned by R10. Core never writes the train state or acts on it. It only reads whether the train names the change.

**The landing's stop.** `_deploy_stop()` reads `steps = deploy.get("steps") or [deploy.get("command")]`. The fallback stays because the train loop reads close's JSON from `sdlc_path()`, the same version in practice, but the reading costs nothing.
- `reason`: `its deploy is owed: <a>; <b>`.
- `ways`: `run <a>`, `then run <b>`, …, `then sdlc.py deployed <NNN>`, `then rerun /sdlc-factory:land`.
- Autopilot's `deploy_stop()` joins the steps with `; ` the same way.

**The board (`board.html`, cards section).**
- `deployCard(d)` becomes a `button` (keyboard-reachable, like a change card) with `data-deploy` and a badge from `DEPLOY_WORDS = {owed: "your steps", failed: "failed", pending: "pending"}`. A failed card adds the `SDLC-OWED:` line (R12).
- The board's click handler opens `openDeploy(b.dataset.deploy)` for a card with `data-deploy`, beside today's `data-change` branch.
- `openDeploy` follows `openSeeds()`: `open = {deploy: name, change: null, files: []}`, `d-files` and `d-raw` hidden, `d-meta` (the change, the badge words, the exit), `d-title` (`Deploy of <change>`), `d-needs` (`said`), and `d-doc` from `deployView(d)`. `deployView(d)` holds the steps (`ol` of `copyable`), *What ran* (`code` of `deploy_command` and the exit), *Its output's last lines* (two `pre` blocks, by `h()` and `textContent`), and *The way on* (the copyables).
- The poll's repaint (`if (open && open.seeds) paintSeeds()`) gains `if (open && open.deploy) paintDeploy()`. The view is found by name in the new `deploys`, and when the entry is gone it reads: `No open deploy for <change> now: sdlc.py deployed cleared it.`
- `closeDrawer()` and the repaint's held-focus logic also look for `[data-deploy=…]`.
- The existing `d-doc` click handler already copies any `[data-copy]`, so copying needs nothing new.

**Edge cases.** Markers then a trailing blank line still count (blank lines are dropped). A host printing a thousand markers gets a thousand steps: the steps are the host's deliberate words and are never cut, unlike the tail. A pending entry's drawer shows no steps, its command under *What ran* with "not run yet", and the way on from today's pending sentence.

## Contracts touched

- **Closing: a deploy runs once and is never retried; owed or failed is a report key, never a failed close** (AGENTS.md, *Closing*). Unchanged: only what `deploy_outcome()` reads from output that has already run changes, and `_step_deploy()`'s guard on `pending` is untouched.
- **A change to what something a host already has means** (SDLC.md, *Always Tier 2*). Two meanings move, said loudly:
  - Several trailing `SDLC-OWED:` lines today mean the last one alone. They will mean every one, in order. A host printing several markers and relying on the last alone would now see all of them as steps. No such reliance is documented: REFERENCE.md names one line.
  - An owed entry's `command` stays its first step, and pending's `command` stays the deploy command. The new `deploy_command` carries the deploy command for every state.

  The record is plugin-owned state in the git common dir, never committed, so no history reads the old shape. R7 covers live records written before this change.
- **The board writes nothing, serves `127.0.0.1` alone, builds every node with `textContent`** (AGENTS.md, *The board*). The drawer copies and shows; it has no tick-a-step control, since ticking would be a write (see Alternatives). R13's static test pins `h()` and no `innerHTML`, which matters here: a tail line is the host's raw output.
- **`factory.py` never imports `sdlc.py`; each reads the other's files with copies of the parsing, pinned; core's copies live in `factory_records.py` alone, which stays pure** (AGENTS.md, *The factory*). Core gains one file it reads, the train state. Its name and shape check go in `factory_records.py`, pinned by R10, and the file read is in `sdlc.py`. AGENTS.md's list gains it (R15).
- **Writes before a WAIT.** No new write: close writes the record at the same two points, and `status` and the board read only.
- **Scripts run on Windows.** `deploy_outcome()` stays pure and portable. The timeout decode is explicit UTF-8 with `errors="replace"`. The record's write keeps `newline="\n"`. The new parser tests are marked `portable`.
- **Skills and their rules.** R14 edits prose only, with no new command, so no `allowed-tools` rule changes.
- **Mechanism vs policy.** No host's exit code becomes plugin knowledge. The marker lines stay the contract, and a host's deploy script decides when to print them.

## Alternatives rejected

- **A config key naming an exit that means "owed"** (for example 77). An exit code carries no steps, so the card would still have nothing to list. A host whose exit means "your turn" can print its steps as markers before exiting, which R12's line tells it. Left as a question for the person: it would be an additive key whose default keeps today's behaviour.
- **Merging stderr into stdout** to keep one interleaved tail. A stderr line written after the markers would then hide them, and `failed`'s "stderr's last line, else stdout's" would change meaning. Two labelled tails cost nothing.
- **Keeping the whole output, or a log file a change.** An unbounded entry in the git common dir, or a second file that `deployed` would also have to clear. Twenty lines a stream are enough to see what happened; the host keeps its own logs.
- **Ticking steps done in the drawer.** The board writes nothing, and that is its contract. A `deployed --step` command would be a feature the intent didn't ask for. `deployed` clears the whole deploy, as today.
- **Close recording "in a train" on the entry** (a flag or an environment variable from `land --close`). The flag would go stale when the person stops the train, and it would offer `/sdlc-factory:land` with nothing to land. Reading the train state when the card is shown is always current.
- **The subtraction: replacing `command` with `steps` outright.** That would break the records already written and every reader at once (close's skill, autopilot, the land skill). Keeping `command` as the first step costs one key and keeps a one-marker deploy word for word as it is.
- **A drawer through `/file`, like a change's.** The change's folder is gone once it closes, and `/file` serves only an open change's files. The view is built from `/state.json`'s `deploys`, as the register's is.

## Verification

- `uv run --group dev pytest -q -n auto --dist worksteal tests/test_deploy.py tests/test_status.py tests/test_board.py tests/test_train.py tests/test_autopilot.py`: all pass. The node-backed board tests run where `node` is on `PATH`, and are skipped, never failed, where it isn't.
- `uv run --group dev pytest -q -m portable`: passes, the new outcome rows and `train_order` cases included.
- `./check.sh`: ruff, the format check, the full suite and `claude plugin validate --strict`, all green.
- `sdlc.py accept` on this change runs `checks.md`'s two sections (R14, R15): each `grep` finds its phrase.
- The person's, by hand: open `sdlc.py board` in a repo whose `sdlc-deploy.json` holds an owed entry with three steps, a failed one and a pending one. Each card should say its state in words, the failed card should carry the marker line, and a click should open a drawer listing the steps in order with working copy buttons, the command and exit, and the tail. Run `sdlc.py deployed <NNN>` and watch the open drawer say it was cleared on the next poll. Where a landing train is stopped on the change, the way on should end with `/sdlc-factory:land`.
- The person's, in a host with a real `land_deploy`: have the deploy print several `SDLC-OWED:` lines and confirm close's report, `status` and the train's stop list them in the same order.

