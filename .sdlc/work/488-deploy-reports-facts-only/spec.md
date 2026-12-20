---
id: 488
slug: deploy-reports-facts-only
kind: spec
created: 2026-12-20
updated: 2026-12-20
---

# 488 — The landing's deploy reports facts only: deploying, or stopped with its exit and last lines · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Every test named below is in `tests/test_deploy.py` unless another file is named. Every `checks.md` section is in this change's own `checks.md`.

1. R1. The deploy record (`sdlc-deploy.json`) only ever holds an entry whose `state` is `deploying` or `stopped`. Close writes `{state: deploying, command, at}` with its `Close` commit. Exit 0 removes the entry, and close's report says `deploy: {state: done}`, as now. Any other exit is `stopped`. `test_the_record_holds_only_deploying_or_stopped` runs real deploy scripts and checks two things: what each one finds in the record while it runs (the `seen-<id>` copy) and what is left after. It covers exit 0, exit 3, exit 77 with a JSON line, exit 0 ending in `SDLC-OWED:` lines, and exit 3 ending in them. It fails if any other state is written, or if a done deploy leaves an entry.
2. R2. A stopped deploy keeps what it printed, without reading anything into it. It keeps `exit`, `command` (the deploy command that ran) and `line`: the last non-empty line on stderr, or on stdout when stderr is empty, cut to `DEPLOY_LINE` (300). It keeps `tail`: the last `DEPLOY_TAIL` (20) non-empty lines of each stream, kept apart, each right-stripped and cut to 300 characters. No entry and no report ever holds `steps`. An `SDLC-OWED: ./x` line is kept in `tail` exactly as printed. `test_the_marker_is_only_a_line` fails if a marker line is parsed, dropped, or turns exit 0 into anything but done, or a non-zero exit into anything but stopped. `test_the_tail_is_kept_and_bounded` stays, rewritten without the marker's run.
3. R3. A deploy that runs past `DEPLOY_TIMEOUT` is ended along with its whole process group. It starts with `sdlc._own_group()`, and on timeout `sdlc._communicate_whole()` calls `sdlc._kill_group()`. It is then `stopped`, with `exit: null`, `line: "timed out after <N>s"` and the tail it printed before the kill. `test_a_hung_deploy_and_what_it_started_are_ended` is POSIX-only (skipped without `os.killpg`). Its deploy starts a background `sleep` and writes the pid to a file. With `DEPLOY_TIMEOUT` patched to 1, the test asserts that pid is gone once close returns, so it fails if only the `sh` is killed. `test_the_deploy_starts_in_a_group_of_its_own` is marked `portable`. It monkeypatches `Popen` and asserts the deploy gets `_own_group()`'s arguments, and that a timeout runs `taskkill /T /F` on Windows.
4. R4. A deploy that never ran is `stopped`, with `exit: null`, `command`, `why` and no `tail`. It never runs when the push was refused (`why: "the push was refused"`), when the base branch's config from before the merge can't be read (its `because`), or when the command can't start (`why: "didn't run: <error>"`). When the record itself couldn't be written, there's no entry to keep, so close's report holds the stopped outcome beside `deploy_record_failed`. `test_a_refused_push_never_runs_the_deploy` and `test_a_deploy_that_cannot_start_is_stopped_with_why` fail if any of these runs the deploy, or is written in any state but stopped.
5. R5. Close holds a lock for each deploy, `sdlc-deploy.<NNN-slug>.lock` in the git common dir (`sdlc.DEPLOY_LOCK`). It takes the lock before it writes `deploying` with the `Close` commit, and holds it until the deploy's outcome is written. It lets go on every way out of `cmd_close`, removing the lock file once it's free. That includes a close stopped at `remove worktree` (exit 3) and one that raised. A close that can't take the lock doesn't run the deploy: the entry becomes stopped with `why: "its lock couldn't be taken"`. In `test_the_lock_is_held_for_the_deploys_life`, close runs on a thread with a deploy that waits for a file the test writes. The test asserts `sdlc.deploy_running()` is true while the deploy waits and false once close returns. It also asserts that a close stopped with exit 3 leaves the lock free and its file gone.
6. R6. A rerun of close never runs a deploy twice. It runs the deploy only when all three hold: it has taken the lock itself, then reads the entry as `deploying`, and finds no `started`. Close writes `started` under `_main_lock()` just before it starts the command. If the entry is `deploying` with `started` and the lock is free, the rerun writes it as `stopped`, with `exit: null`, no tail, and `why: "its close ended before recording how the deploy ended"`, and runs nothing. If another process holds the lock, the rerun reports `{command, ran: false, why: "its deploy is running in another close"}` and writes nothing. `test_a_rerun_never_runs_a_started_deploy` and `test_a_rerun_beside_a_running_deploy_runs_nothing` fail on a second line in the deploy's log. `test_a_rerun_after_a_stop_before_the_deploy_runs_it_once` checks the exit-3 path still deploys exactly once on the rerun.
7. R7. `sdlc.deploys_of()` gives each entry as `status --json` and the board's `/state.json` show it. The fields are `change`, `state`, `command`, `since` (its `at`), `running`, `train` and `said`, plus a stopped entry's `exit`, `line`, `tail` and `why` when present. `running` is `deploy_running()`, which `status` and the board both ask. It opens the lock read-only, never creating it, the way `train_run_held()` does, and only for a `deploying` entry. `test_deploys_of_tries_the_lock_and_never_makes_one` asserts `running` for a held and a free lock. It also asserts that no lock file exists after `deploys_of()` reads an entry whose lock was never made, and that no field is named `steps` or `deploy_command`.
8. R8. `deploy_line()` gives one open deploy as a single line, with no advice of its own. `test_each_deploy_line_says_only_what_happened` pins each line exactly, and asserts none holds `fix`, `by hand` or `SDLC-OWED`:
   - running: `<change>'s deploy is running since <HH:MM> UTC: <command>`
   - `deploying` with its lock free: `<change>'s close stopped before its deploy finished: rerun /sdlc:close <NNN>`
   - stopped: `<change>'s deploy stopped (exit <n>): <line>; once you've done what it says, sdlc.py deployed <NNN>`. Where there's no exit, `(exit <n>)` reads `(timed out)` or `(never ran: <why>)`, from the entry's own `line` and `why`. While a train holds the change, `, then /sdlc-factory:land` follows.
9. R9. `status` prints a running deploy under **Landing** and never counts it in **Needs you**. A `deploying` entry with its lock free is counted under Needs you. So is a stopped one, its line followed by its kept tail lines, indented and exactly as kept: stdout's, then stderr's, each under its stream's name. In `tests/test_status.py`, `test_a_running_deploy_is_landing_not_needs_you` and `test_a_stopped_deploy_shows_its_last_lines` fail if a running deploy is counted, or if a tail line is reworded or dropped.
10. R10. On the board, a running deploy's card sits in the Landing column, its badge `deploy · deploying`, with its command and since when. The other deploys stay in the attention band. A stopped deploy's drawer shows the command, `exited <n>` (or `never ran: <why>`, or `timed out`), each stream's tail, then `sdlc.py deployed <NNN>` to copy, and `/sdlc-factory:land` while a train holds it. The drawer of a crashed deploy (`deploying` with its lock free) says `Rerun /sdlc:close <NNN>` and copies it. `OWED_HINT`, "Your steps" and "Fix the deploy" are gone. Every node is built by `h()`. In `tests/test_board.py`, `test_a_running_deploy_card_is_in_landing`, `test_a_stopped_deploy_drawer_shows_its_lines_and_the_way_on` and `test_the_deploy_drawer_is_built_by_h` (kept) fail otherwise.
11. R11. Close refuses another change while any entry is open, in either state, and that includes a running one. The refusal is `deploy_line()`'s line followed by `; no other change closes until then`, both in `--check` and under `_main_lock()` at the merge. `test_close_refuses_while_another_deploy_is_open`, parametrized over running, crashed and stopped, and `test_the_merge_checks_again_under_the_lock` fail if the merge goes ahead.
12. R12. `sdlc.py deployed <NNN>` refuses while the change's deploy lock is held, saying its deploy is running, and writes nothing. With the lock free, it removes an entry in either state, as now. `test_deployed_refuses_a_running_deploy` fails if the entry goes while the lock is held. `test_deployed_removes_the_entry_and_refuses_none` stays.
13. R13. After `land --close`, the factory's landing loop stops whenever the close's report has a `deploy.state` other than `done` (`_deploy_stop()` in `landing.py`). The reason is `<change> landed, but its deploy stopped (exit <n>): <line>`, or `(never ran: <why>)`. The way on is `do what its output says (sdlc.py status shows its last lines); then sdlc.py deployed <NNN>; then /sdlc-factory:land`, after the refused push's way when there is one. In `tests/test_train.py`, `test_train_run_stops_after_a_close_whose_deploy_stopped` and `test_a_refused_push_and_a_stopped_deploy_are_both_named` fail otherwise, as does `test_a_done_deploy_never_stops_the_train` (kept).
14. R14. Autopilot's `deploy_stop()` ends its run on the first landed change whose deploy state isn't `done`, naming it as `<change>'s deploy stopped (exit <n>): <line>`. Its preview question's clause reads `the run ending at the first deploy that stops`, and `skills/autopilot/SKILL.md` quotes it as printed. In `tests/test_autopilot.py`, `test_the_preview_question_names_the_deploy`, `test_land_batch_reads_a_deploy_stop` and `test_the_skill_quotes_the_preview_question` fail otherwise.
15. R15. One function, `sdlc.older_deploy()`, reads an entry an earlier plugin wrote, and `deploy_record()` applies it:
    - `pending` reads as `deploying` with `started` set to its `at`. Its start can't be known, so a rerun takes it as started (R6) and never runs it.
    - `owed` and `failed` read as `stopped`. Each keeps `exit`, `line`, `tail` and `why`, and gets `command` from `deploy_command`, falling back to `command`. An `owed` entry with `steps` and no `tail` shows its steps as its stdout lines.

    `test_a_deploy_record_from_before_reads_as_deploying_or_stopped` fails if any older entry shows any other state, or if a rerun runs an older `pending`.
16. R16. The code that read the marker is gone, and the reader of older records is a listed shim. `checks.md` section **The marker's reader is gone** checks two things. First, `grep -rnE 'SDLC-OWED|DEPLOY_OWED_RE|deploy_outcome|deploy_steps|OWED_HINT|DEPLOY_WORDS' scripts plugins/factory/scripts skills plugins/factory/skills` prints nothing. Second, `.sdlc/deprecations.toml` holds one `[[shim]]` naming `scripts/sdlc.py older_deploy`, with this change's test as its `test`.
17. R17. The docs describe two states and no marker. `checks.md` section **The docs say two states** checks the following:
    - `SDLC-OWED` is absent from `AGENTS.md`, `README.md`, `docs/FEATURES.md`, `plugins/factory/README.md`, `skills/close/SKILL.md`, `plugins/factory/skills/land/SKILL.md`, `plugins/factory/skills/autopilot/SKILL.md`, and from `sdlc.py`'s `land_deploy` comment.
    - `docs/REFERENCE.md` has exactly one line naming it, the one saying it's no longer read.
    - Each of `docs/REFERENCE.md`, `skills/close/SKILL.md` and `plugins/factory/skills/land/SKILL.md` names `deploying`, `stopped` and `sdlc.py deployed`.
    - None of the three has the words `owed` or `pending` next to `deploy` (`grep -nE "deploy[^.]*\b(owed|pending)\b|\b(owed|pending)\b[^.]*deploy"` prints nothing).

## Design

**Two states, one rule.** A record entry holds facts, never a reading of them:

- **deploying:** the `Close` commit is made and close hasn't yet recorded how its deploy ended. The entry holds `command` and `at`, plus `started` once close is about to start the command.
- **stopped:** the deploy ended any way but exit 0, or never ran. The entry holds `command`, `exit` (null when there's none), `why` (only when it didn't exit by itself) and, when it printed anything, `line` and `tail`.

Exit 0 removes the entry. Whether a `deploying` entry is still running isn't stored. It's read from the lock each time it's shown, so no clock is needed.

**The lock.** It's per change: `sdlc.DEPLOY_LOCK = "sdlc-deploy.{}.lock"` in the git common dir. Named by change, it says which entry it vouches for, and a rerun of one change can't mistake another's for its own.

- `closing._hold_deploy(c)` opens the lock with `O_RDWR | O_CREAT` and takes it without blocking (`sdlc._try_lock()`). It keeps the descriptor on `_Close`, and calling it again is a no-op.
- `closing._let_deploy_go(c)` unlocks the descriptor, closes it, then unlinks the file with `OSError` suppressed. Windows can't remove an open file, so the descriptor is closed first.
- `cmd_close` calls `_let_deploy_go(c)` in a `finally` around `_run_close_steps()`. So every way out lets the lock go, the exit-3 stop and an exception included, and an in-process test never leaks a held lock into the next.
- `_step_remove_folder()` calls `_hold_deploy(c)` under `_main_lock()` before it writes `deploying`. `_step_deploy()` calls it again on a rerun, where there's no new `Close` commit.

**Lock order.** `_main_lock()` can be held while the deploy lock is tried (remove folder, `deployed`). The deploy lock can be held while `_main_lock()` is taken (the `started` and outcome writes). Every attempt on the deploy lock is non-blocking, so the two can't deadlock.

**Readers.** `sdlc.deploy_running(home, change)` is `_ticket_alive()` on that file: opened read-only, never created, a free one let go at once. `status` and the board ask it as `train_run_held()` is asked, only for a `deploying` entry.

**Correctness rests on two orderings:**

- The outcome is written before the lock is let go.
- A rerun reads the entry only after it has taken the lock.

So a reader that took a lock on a file about to be unlinked always finds the outcome already written.

**The deploy step (`_step_deploy()`):**

1. If the entry couldn't be written, or the push was refused, or the base config couldn't be read, the outcome is stopped with `why`, and nothing runs. This is as today, but under the new name.
2. Otherwise, take the lock. If another process holds it, report `ran: false` with `why: "its deploy is running in another close"` and write nothing.
3. Read the entry. If it isn't `deploying`, report `ran: false` with `why: "its record holds no deploy to run"` (today's wording, `pending` swapped for the new state).
4. If it has `started`, write it as stopped with `why: "its close ended before recording how the deploy ended"`, and run nothing.
5. Otherwise, write `started` under `_main_lock()`, then run the deploy (`_run_deploy()`) and write its outcome under `_main_lock()`.

**`_run_deploy()`** becomes `subprocess.Popen(sdlc._sh(command), cwd=main, stdin=DEVNULL, stdout=PIPE, stderr=PIPE, encoding="utf-8", errors="replace", env=sdlc.host_env(), **sdlc._own_group())`, followed by `sdlc._communicate_whole(proc, DEPLOY_TIMEOUT)`. This is the pair `_host_scope()` already uses, with its POSIX `killpg` and Windows `taskkill /T` fallback, so no platform module is imported at the top of a script. Its outcome comes from `_stopped(code, stdout, stderr)`, a pure function that replaces `deploy_outcome()`. It returns `{state: done}` on 0, and otherwise `{state: stopped, exit, line, tail}` with `_tail()` unchanged. `DEPLOY_OWED_RE` goes. `DEPLOY_TIMEOUT`'s comment changes to "a hung one is stopped, never run again".

**Reading (`sdlc.py`):**

- `deploy_record()` runs each entry through `older_deploy()`, the shim. It's identity on a `deploying` or `stopped` entry and maps older states as R15 says.
- `deploy_steps()` goes.
- `deploy_line()` is rewritten as R8.
- `deploys_of()` drops `steps` and `deploy_command`, keeps `at` as `since`, and adds `running`.
- `cmd_deployed()` tries the change's lock before it removes anything.
- `print_status()` splits `a["deploys"]` by `running`: running ones print after the Landing section's changes, the others under Needs you with their tail (R9).
- The `land_deploy` comment in `DEFAULTS` loses its marker sentence.

**Board (`board.html`, `board.py`):** `inColumn("landing")` adds the running deploys, and the attention band takes the rest. `deployCard()` and `deployView()` are rewritten on the new fields, and `DEPLOY_WORDS` and `OWED_HINT` go. `board.py`'s docstring for `deploys` is updated, and `board.py` itself changes nothing else. It already passes `sdlc.deploys_of(home)` through.

**Factory:**

- `landing._deploy_stop()` and `autopilot.deploy_stop()` both stop on "a `deploy.state` that isn't `done`". That's the same rule whatever states a close's report holds, so a report from an older close still stops a train.
- `autopilot.preview_question()`'s deploy clause and `DEPLOY_STOPPED`'s comment are reworded.
- The factory never reads `sdlc-deploy.json`. It reads only close's JSON report. So nothing in `factory_records.py` changes, and no pinned copy moves.

**Docs:**

- `docs/REFERENCE.md`'s deploy section is rewritten as the two states, the lock, and the rerun rule, with one sentence saying a host's `SDLC-OWED:` lines are no longer read and show like any other line.
- `skills/close/SKILL.md`'s report paragraph becomes: done; stopped, with exit or why, then both tails as printed, then `sdlc.py deployed <NNN>`; `ran: false` with why.
- `plugins/factory/skills/land/SKILL.md`'s stop sentence, the factory README, `skills/autopilot/SKILL.md`, `docs/FEATURES.md` and the Closing paragraph of `AGENTS.md` follow. The Closing paragraph changes because the map stops being true: it names the lock, the two states and `deploying` in place of `pending`.

**Edge cases:**

- A close dies between writing `started` and starting the command. The rerun reads stopped with "its close ended before recording how the deploy ended", although it never ran. That's the safe side of the line: the person checks and runs `deployed`, and nothing deploys twice.
- A dropped change writes no entry and takes no lock, as now.
- In this repo, `_handoff()` runs the steps after the merge in a child process. The child makes the `Close` commit, so the child takes the lock, and the parent holds none.

**Boundaries.**

- Always: run a deploy at most once per close, reruns included. Keep the host's lines exactly as printed, within the 20-line and 300-character bound. Leave a crashed close visible.
- Ask first: nothing new. The deploy still runs only behind `/sdlc:close`'s question, and the train's yes.
- Never:
  - read meaning into an exit code or an output line;
  - add a config key for the host's exits;
  - hold `_main_lock()` through a deploy;
  - have `status` or the board create or take the lock;
  - decide a deploy's state by a clock.

## Contracts touched

- **Closing (AGENTS.md, *Closing: `cmd_close()`*):** "the one host command close runs …, once, after the push and before the cleanup, never retried: owed (`SDLC-OWED:`) or failed is a report key, never a failed close. Its record … holds it `pending` from the `Close` commit, under the same lock …, and close refuses another change while it holds one." The design keeps every rule there: once, after the push, before the cleanup, never retried, never a failed close (a stop still exits 0), written with the `Close` commit under `_main_lock()`, refusing the next change. It also closes the one gap: a close killed mid-deploy used to leave `pending`, which a rerun ran again (R6). Only the paragraph's names change (`owed`/`failed` become `stopped`, `pending` becomes `deploying`, plus the lock). That's an edit to the map because it would stop being true, not a change to the rule.
- **Writes before a WAIT, and state in the git common dir:** the deploy lock is state like `sdlc.lock`, written only by close, after its yes. It dirties no checkout and is no artifact, so it isn't a ninth write before a WAIT. `status` and the board stay read-only. They open the lock `O_RDONLY` and never create it, as `train_run_held()` does (R7).
- **The board writes nothing and serves `127.0.0.1` alone:** unchanged. Its nodes are built by `h()`, kept by `test_the_deploy_drawer_is_built_by_h`.
- **`[review] sensitive`:** `scripts/closing.py`, `plugins/factory/scripts/landing.py` and `plugins/factory/scripts/autopilot.py` are all touched, so this change gets the deep review.
- **Always Tier 2 (process doc):** this changes what a file the plugin already writes into a host means (`sdlc-deploy.json`'s states), and it retires the host-facing `SDLC-OWED:` contract. The change should ship as `impact: major`, since a host that printed the marker has to stop relying on it. That's what puts it in the release note. Autopilot's WAIT question changes its wording only, not what its yes approves or when.
- **The scripts run on Windows:** no `fcntl`, `msvcrt` or `signal` at the top of a script. The deploy lock uses `sdlc._try_lock()`, `closing._unlock()` and `_ticket_alive()`, which already import inside their functions. The group kill reuses `_own_group()` and `_kill_group()`. Every new `write_text` passes `newline="\n"`. The new Windows-facing test is marked `portable`.
- **Modules loaded by path:** `closing.py` calls `sdlc._own_group`, `sdlc._communicate_whole`, `sdlc._try_lock`, `sdlc.deploy_running` and `sdlc.DEPLOY_LOCK` through its live binding, never by import. `landing.py` and `autopilot.py` read only close's report and gain no new binding.
- **Shims (`.sdlc/deprecations.toml`, *Releasing*):** `older_deploy()` is a shim, so it gets an entry with a `remove_in`. The marker itself leaves no code behind. Its retirement is recorded by the impact and the release note, and by REFERENCE.md's one sentence.
- **`breaking` / `RETIRED_KEYS` / `TEMPLATE_READS`:** not touched. The marker is a line in a host's output, not a config key or template heading, so `drift` has nothing to report. `defaults/` and `guide/` aren't touched, so no `record` is owed.
- **Two versions of the plugin's code in one run (REVIEW.md):** a train's `landing.py` reads the JSON report of `sdlc.py close` of its own version (`sdlc_path()`). Because the stop rule is "any state but done", a report from either version stops it. This repo sets no `land_deploy`, so this change's own landing runs no deploy.
- **A state an off-path end leaves (REVIEW.md):** each new off-path state has a clearing step:
  - `deploying` with the lock free is cleared by a rerun of close (R6), or by `deployed`.
  - `stopped` is cleared by `deployed`.
  - A close that ends while holding the lock clears the hold through the `finally` (R5).
- **Nothing local:** test data uses neutral commands (`./admin.sh`, `make deploy`), and nothing names the repo where the exit-77 handoff was seen.

## Alternatives rejected

- **Remove the record (the subtraction):** the record is what keeps a crashed close visible, stops a rerun deploying twice, and holds the next close behind an unfinished deploy. Without it, all three go.
- **Keep the marker beside the two states:** no host is known to print it, and the one host whose deploy hands over says so in its own words. Keeping it would leave two ways to say one thing, plus a hint on every card teaching a format no one uses. A host still printing it loses nothing, because its lines show as printed.
- **A config key for the exits that mean "the rest is yours" (`land_deploy_handoff_exit = 77`):** it's still the plugin reading meaning into an exit, now with a setting to keep in step. The host's output already says what the exit means.
- **A clock (call `deploying` older than `DEPLOY_TIMEOUT` crashed):** a suspended laptop or a slow host misreads, and the intent rules it out.
- **Hold `_main_lock()` through the deploy, and read it as deploying:** that lock also guards number claims, `inbox-commit`, `setup-commit` and every close. Holding it for up to thirty minutes would block them all, and a held main lock doesn't say a deploy is running.
- **A pid in the record, checked for liveness:** pids get reused, checking one differs on Windows, and a live pid doesn't prove it's the close.
- **One lock for every deploy:** a held lock couldn't say which entry it vouches for. Close allows only one open deploy, but a rerun of the same change and an entry left from before the refusal rule still make the name matter.
- **Rerun a deploy whose start was recorded:** this was today's behaviour for a `pending` left by a close killed mid-deploy, and it can deploy twice. The design writes `started` and never reruns one.
- **Read an older `pending` as not yet started:** it could run a deploy an older close is still running during an upgrade. Reading it as started costs at most one `deployed` by hand.

## Verification

- `./check.sh`. Healthy output: ruff and the formatter check are clean; pytest passes with no failures and a non-zero count, `tests/test_deploy.py`, `tests/test_status.py`, `tests/test_board.py`, `tests/test_train.py` and `tests/test_autopilot.py` included; `claude plugin validate --strict` passes.
- `uv run --group dev pytest -q -m portable`. It passes, including `test_the_deploy_starts_in_a_group_of_its_own`. CI's Windows job runs the same set.
- `uv run --group dev pytest tests/test_deploy.py -q`. Every R1 to R8, R11, R12 and R15 test passes. Revert R6's `started` check and `test_a_rerun_never_runs_a_started_deploy` goes red.
- This change's `checks.md`, its sections **The marker's reader is gone** and **The docs say two states**, run through `/sdlc:ship`'s `accept`, or the factory's `accept`. Each `sh` block exits 0.
- `uv run --quiet --script scripts/sdlc.py status`. In this repo, which sets no `land_deploy`, it prints no deploy line, and `status --json` has `"deploys": []`.
- The person's, not a requirement's check: on a host repo that sets `land_deploy`, close a change and keep the board open while the deploy runs. The card should sit in Landing as `deploy · deploying` with its command and start time. On a deploy that exits non-zero (an exit-77 handoff, say), the drawer should show its exit and its own last lines, then `sdlc.py deployed <NNN>`, with no advice to fix anything. Kill that close mid-deploy, and the card should say to rerun `/sdlc:close <NNN>`. The rerun should record it as stopped and not deploy again.

