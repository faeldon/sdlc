---
id: 681
slug: early-stages-start-from-the-remote-base
kind: spec
created: 2026-12-30
updated: 2026-12-30
---

# 681 — Opening a change and ship's base start from the remote's base · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Unless a requirement names another file, its tests are in a new `tests/test_base_pull.py`. They run against a scratch repo whose `origin` is a local bare repo, so they need no network. "Pull" below means the step this change adds: `closing.pull_base()`, a fetch followed by a guarded fast-forward. That name is used because `sync` is already a command (`cmd_sync`).

1. **R1.** `sdlc.py new <slug> --worktree` fast-forwards the local base branch to the remote's tip before it claims a number or adds the worktree. This happens when the remote (`[release] remote`) holds the base branch, the local base is strictly behind it, the main checkout has the base branch out, and it has no uncommitted tracked change. The new worktree then branches from the pulled tip. `test_new_branches_from_the_base_the_remote_moved` fails if the worktree's `HEAD^{}` is the old local tip.
2. **R2.** `sdlc.py base` pulls the same way before it counts `behind`. A change current with the stale base is then brought up to the remote's tip, and `behind` counts the commits pulled in. `test_base_pulls_before_it_brings_the_branch_up` fails if the branch ends on the old tip.
3. **R3.** `sdlc.py resolve` pulls at its start only. `--continue` and `--abort` never fetch. `tests/test_resolve.py::test_resolve_pulls_at_its_start_alone` fails if a `--continue` or `--abort` run calls `closing._ask_remote`.
4. **R4.** `base` and `resolve` report the pull in their JSON as `pull`, with these keys:
   - `remote`, `branch` and `state`. The state is one of `current`, `pulled`, `ahead` or `left`.
   - `from` and `to`: the local base before and after.
   - `commits`: how many commits came in, or for `ahead` how many the remote lacks, or for `left` how many the remote has beyond the local base.
   - `why`: null for `current` and `pulled`.
   - `command`: the hand command, or null.

   `test_base_reports_the_pull` fails if any key is missing for each state.
5. **R5.** A pull that can't move the base leaves it unmoved and reports `state: left` with a `why`. The command's exit code and everything else it does stay as they would be with no remote. The cases are:
   - the main checkout has another branch out;
   - the main checkout has an uncommitted tracked change;
   - the local base and the remote have diverged;
   - the fetch fails;
   - the remote has no base branch;
   - git refuses the fast-forward (an untracked file in its way).

   `test_a_pull_that_cant_move_the_base_leaves_it_and_says_why` is parametrized over all six. Each case fails if the local base's sha changed, the exit code changed, or `why` is empty.
6. **R6.** A local base the remote's tip is an ancestor of reports `state: ahead` with the count, and the base stays where it is. A local base equal to the remote's tip reports `state: current`. `test_an_ahead_base_is_left_and_counted` and `test_a_current_base_says_nothing_from_new` fail otherwise. The second also fails if `new` prints a pull line for `current`.
7. **R7.** With no remote, the pull does nothing visible. "No remote" means `git remote get-url <release.remote>` fails. Then there is no fetch, no `pull` key in `base`'s or `resolve`'s JSON, and no line from `new`.
   - `test_no_remote_leaves_base_and_new_as_they_were` fails if `base`'s JSON keys differ from today's set, or if `new`'s stdout has a pull line.
   - `tests/test_adoption.py::test_a_bare_repo_runs_a_change_from_new_to_close` passes unchanged for both `main` and `master`.
8. **R8.** `new` without `--worktree` never fetches and prints no pull line. `new --worktree --base <other branch>` never fetches and prints one `left` line saying `--base` names another branch. `test_new_pulls_only_the_base_it_branches_from` fails otherwise.
9. **R9.** The fetch is bounded and never asks for anything:
   - It runs through `closing._ask_remote()`, so there is no terminal prompt and stdin is closed.
   - `_ask_remote()` gains a `timeout` that the pull sets to `PULL_BASE_TIMEOUT` (30 seconds).
   - A fetch past the timeout is stopped and reported as `left`, with a `why` that names the timeout.

   `test_a_fetch_past_its_time_is_left_with_a_note` patches the constant small and gives the remote an `uploadpack` that sleeps longer. It fails if the command waits past the bound or raises. It is not marked `portable`.
10. **R10.** The lock is never held across the network. The fetch runs outside `_main_lock()`. Under the lock, the pull re-reads the checked-out branch, the tracked changes and the local tip, then fast-forwards. `test_the_pull_fetches_outside_the_main_lock` spies on `_ask_remote` and fails if `_lock_depth()` is non-zero during the fetch.
11. **R11.** The pull only ever moves the base forward. Its one write to the base branch is `merge --ff-only` in the main checkout, through the same helper close's `_move_base()` uses. `tests/test_modules.py::test_pull_base_never_forces` reads `pull_base()` and the helpers it calls from source. It fails on any `reset`, `--force`, `update-ref`, `rebase`, `stash`, or `merge` without `--ff-only` there.
12. **R12.** In the plugin's own repo, the pull holds back when it would change the code the process is running. That is when `_own_repo(main)` holds, `PLUGIN_DIR` resolves to the main checkout, and the range being pulled touches any `RUNNING_CODE` path (`scripts/`, `guide/`, `templates/`, `hooks/`, `.claude-plugin/`, `plugins/factory/`). The base is then left unmoved, with `state: left`, a `why` saying so, and `command` set to `git -C <main> merge --ff-only <remote>/<base>`. A range that touches none of those paths is pulled.
    - `test_the_own_repo_leaves_new_code_for_the_person` and `test_the_own_repo_pulls_what_runs_nothing` fail otherwise.
    - `tests/test_autopilot.py::test_running_code_covers_what_autopilot_watches` fails unless every `autopilot.SDLC_OWN` entry is in `RUNNING_CODE` and `plugins/factory/` prefixes every `FACTORY_OWN` entry. The guard is in `sdlc.py`, so it also holds for autopilot's unattended `new`.
13. **R13.** A pull is not a landing. It writes no entry to the deploy record (`DEPLOY_RECORD`) and runs none of the host's configured commands. `test_a_pull_runs_no_deploy` uses a host with `land_deploy` set to a command that writes a marker file, and a remote ahead by a `Close` commit. It fails if the marker or a deploy entry exists after `new`.
14. **R14.** `new` prints one line for a pull that moved the base, or one that couldn't:
    - `  pulled   <base> to <remote>'s: N commit(s), <from7>..<to7>`
    - `  ahead    <base> has N commit(s) <remote> lacks: left as it is`
    - `  left     <base> as it is: <why>`, with the command appended when there is one.

    `test_new_prints_the_pull_in_one_line` fails if the line is missing or matches factory's `CREATED_RE` or `ISSUE_OPENED_RE`.
15. **R15.** The factory reports the pull it got through those commands:
    - `fresh`'s JSON carries `pull`: the report from `base`, or from `resolve` when that ran too, or null.
    - `open-seed`'s JSON carries `pull`, the text of `new`'s pull line, read through `PULL_LINE_RE`. That regex is a copy of `sdlc.py`'s format, pinned by a test.

    `tests/test_factory_gate.py::test_fresh_reports_the_base_it_pulled` and `tests/test_factory_seed.py::test_open_seed_reports_the_pull_new_made` (or the file that holds open-seed's tests) fail otherwise.
16. **R16.** `factory.py` and its modules still make no network git call. `tests/test_modules.py::test_the_factory_makes_no_network_git_call` fails if any git argv literal in `plugins/factory/scripts/` names `fetch`, `pull`, `ls-remote` or `push`.
17. **R17.** `train --begin` reads the base's tip once its bring-up is done, and records that as `base_tip` and `expected`. A bring-up whose `base` pulled therefore begins the train on the pulled tip with `moves` 0, not on a stale tip that its first close would count as a move. The begin's JSON lists, as `pull`, each bring-up's pull report that moved the base or carried a `why`. `tests/test_train.py::test_a_bring_up_that_pulled_begins_on_the_pulled_tip` fails otherwise.
18. **R18.** The suite never reaches the network. The session git config in `tests/conftest.py` (`git_identity`) sets `protocol.http.allow`, `protocol.https.allow`, `protocol.ssh.allow` and `protocol.git.allow` to `never`. A test whose `origin` is a GitHub URL then gets a `left` pull at once. `test_a_github_remote_in_a_test_is_refused_at_once` fails if `git ls-remote https://github.com/o/r.git` doesn't fail with git's "not allowed".
19. **R19.** The rule that a function lives in `closing.py` holds:
    - `pull_base` is a named entry in `CLOSING_NAMES`, with a comment naming this change.
    - `_fetch_base()` and `_ff_base()`, lifted out of `_read_base()` and `_move_base()`, are called only from `closing.py`.
    - `_read_base()` keeps its fetch exactly as it is today.

    The existing boundary tests in `tests/test_modules.py` fail otherwise.
20. **R20.** The docs say what now moves before a yes. This only breaks on a deliberate revert, so the check is the `checks.md` section `## The docs say the base is pulled`. Its `sh` block greps for:
    - AGENTS.md *Writes before a WAIT* opening with "Eleven" and naming `pull_base()`, and *Updates* saying "outside the eleven above";
    - `cmd_base()`'s and `pull_base()`'s docstrings saying the local base moves only forward, only to what the remote holds;
    - `docs/REFERENCE.md` *The base branch* naming the pull at `new`, `base` and `resolve`, and that later steps read the pulled base's config;
    - `skills/ship/SKILL.md`, `skills/intent/SKILL.md` and `plugins/factory/skills/build/SKILL.md` each naming `pull`.

## Design

**One step, in `closing.py`.** `pull_base(main, cfg) -> dict | None` is a named entry beside `_read_base()`, which close's pull-request path already uses for the same remote read. It goes in `closing.py` because that file is `[review] sensitive`: a write to the base branch gets the deep review. It runs in this order:

1. **Remote.** Read `remote = cfg["release"]["remote"]` and `trunk = cfg["git"]["base"]`. If `git remote get-url` fails, return None. Callers print nothing and add no key for None (R7).
2. **Fetch, with no lock held.** Call `_fetch_base(main, remote, trunk, timeout=PULL_BASE_TIMEOUT)`. This is `_read_base()`'s own fetch, lifted out: `fetch -q <remote> +refs/heads/<trunk>:refs/remotes/<remote>/<trunk>` through `_ask_remote()`. It gives `(tip, why)`. `_read_base()` now calls it with no timeout, so close is unchanged.
   - A failure, a timeout or a missing branch gives `left` with git's words, or the timeout's (R5, R9).
   - The fetch also refreshes the remote-tracking ref that `_unpushed()` and close's `_local_ahead()` read. Those readings get fresher as a side effect.
3. **Compare.** Compare the local tip with the remote's tip, using git reads alone:
   - equal: `current`;
   - local is an ancestor of the remote's tip: behind;
   - the remote's tip is an ancestor of local: `ahead`, with `rev-list --count`;
   - otherwise: diverged, which is `left`. Its `why` points to close's own way out (`/sdlc:publish`, or set the commits aside), without repeating `_local_ahead()`'s whole text.
4. **Behind: move it, under the lock.** In `with _main_lock(main)`, re-read:
   - the branch the main checkout has out (`symbolic-ref -q --short HEAD` equals `trunk`);
   - its tracked changes (`_status_entries()` entries other than `??`);
   - the local tip.

   Then apply the own-repo guard (R12) by diffing the names `local..tip` under `RUNNING_CODE`, with `PLUGIN_DIR == main` and `_own_repo(main)` as `_merged_scripts()` checks them. Then call `_ff_base(main, trunk, tip)`, which is `_move_base()`'s body lifted out: `merge --ff-only -q <tip>`, and nothing when the tips are equal. `_move_base()` now calls it too. Any refusal gives `left` with the refusal's words. Git's own `post-merge` hook runs, as it would on the person's `git pull` and on close's merge.
5. **Report.** Return the dict R4 describes. It has no `undo`. The commits are the remote's, so the next `new` or `base` would pull them again.

**Callers.** No skill gets a new command, rule or `Bash(...)` grant. The callers change like this:

- **`cmd_new`** calls `pull_base` only with `--worktree` and no `--base` other than `git.base` (R8). It is called after `trunk_refusal()` and the ignore checks, and before the number is claimed, so an unreachable remote opens no GitHub issue while it waits.
  - It prints R14's line for any state but `current`.
  - Under local numbering, a pulled base also carries the counter and the `Close` commits from teammates' landings. `next_id()` reads both, so a number is less likely to be handed out twice. This is a side effect, not a requirement.
- **`cmd_base`** calls it after its "not in a change's worktree" check and `trunk_refusal()`, before `behind_trunk()`. It puts the result under `pull` when it isn't None.
- **`cmd_resolve`** calls it the same way in `start`, after the "under way" refusals and before `behind_trunk()`.
- In the plugin's own repo, `base` and `resolve` still hand off to a change's own script first (`_own_script()`). When they do, `PLUGIN_DIR` is the change's worktree, not the main checkout, so R12's guard correctly doesn't apply.

**The factory.** The factory gets the pull through those commands and makes no network call of its own (R16):

- `fresh_branch()` returns a fourth value, the `pull` from whichever of `base` or `resolve` reported last. `cmd_fresh` puts it in its JSON.
- `_bring_up_behind()` collects the pulls into begin's JSON. `train --begin` reads `tip` again after the bring-up, before its final `write_train()` (R17). Its provisional writes during the bring-up still carry the old tip, which nothing stacks on.
- `cmd_open_seed` reads `new`'s pull line with `PULL_LINE_RE`, a pinned copy.
- Held changes and train members are still not brought up to date: `cmd_fresh` returns before `base` for them, as the intent requires.

**What the skills say.**

- **Ship, Step 0:** a `pull` of `pulled` gets one line with `commits`. `ahead` or `left` gets its `why` (and `command`) in one line, and ship carries on. `current`, or no `pull` at all, needs no mention. The paragraph's "touches nothing unless it is clean" gains the base: it moves only forward, only to the remote's, and only from a clean main checkout that has the base out.
- **Intent, Step 5:** relay `new`'s pull line when there is one.
- **Build:** `fresh`'s paragraph names the base pull, and Step 1 shows `fresh`'s `pull` beside its state.

**Edge cases.**

- An unreachable remote costs at most `PULL_BASE_TIMEOUT` per command. Ship's conflict path runs `base` then `resolve`, so it can cost two.
- A main checkout mid-rebase has no `symbolic-ref`, so it reads as "not on the base" and gives `left`.
- A host whose remote never received the base branch gets `left: <remote> has no <base>` on each `new`. That is true, and the host fixes it by pushing.

## Contracts touched

- **Writes before a WAIT (AGENTS.md: ten, each a named exception).** This change adds an eleventh. `pull_base()` moves the local base branch only forward, only to a commit the remote already holds, only from a clean main checkout that has it out, and under the main lock. It is reached from `new`, `base` and `resolve`, so from the factory's `fresh`, `open-seed` and a train's bring-up too. The docstring says why it decides nothing a yes hasn't seen: every landing brings the same commits in (close's pull-request path fast-forwards to the same tip), and nothing of the person's is touched, because uncommitted tracked work leaves the base as it is. **This is a policy edit.** The intent's Outcome asks for it, and R20 checks the wording. *Updates*' "outside the ten above" becomes "eleven". `cmd_base()`'s docstring stops saying it moves "only the change's own local branch".
- **The base branch.** Every git call takes `trunk`, never `main` (`test_no_git_call_names_main_itself` covers the new code). `trunk_refusal()` runs before the pull in all three commands.
- **Never a stash, never a merge of the base into a branch.** The pull fast-forwards the base itself, with `--ff-only`, so no merge commit can reach the first-parent line `closed_changes()` walks (R11). It never rebases a diverged base, which would replay a `Drop` merge as code, as `_local_ahead()`'s docstring warns.
- **Closing's module boundary (`tests/test_modules.py`).** `pull_base` is a new named entry. The two lifted helpers are called only inside `closing.py` (R19). `_ask_remote` stays an entry, as it was for `checkout`.
- **Only the named steps push.** The pull only fetches. It never calls `_push()` or `_push_change()`.
- **The factory makes no network call and never imports `sdlc.py`.** It reads `new`'s line through a pinned regex copy, as it already reads `CREATED_RE`. R16 pins that no git call in it reaches the network.
- **Core reads the train state, never acts on it (463 R8).** This design doesn't read it at all. The train sees a base moved by any session's pull the way it already sees one moved by a hand close (`_train_moved()`).
- **Autopilot ends a run whose own code changes under it.** R12's guard covers everything `code_digests()` hashes when the plugin is read in place, so a pull at autopilot's `new` never ends its run.
- **Close's deploy is the one host command it runs for a landed change.** The pull writes no deploy record and runs no configured command (R13). A teammate's change pulled in is not deployed from here.
- **`_config_at()` reads the base branch's config.** After a pull, later steps (close's deploy and cleanup, `[review] sensitive`) read the config the remote holds. This is intended, and REFERENCE.md says so (R20).
- **The scripts run on Windows.** All network git goes through `_ask_remote()`, which already passes `encoding="utf-8"`, `errors="replace"` and closed stdin. The new `timeout` catches `TimeoutExpired`. The hand command shows the main checkout with `as_posix()`.
- **The gate stays offline (`.sdlc/config.toml`, the process doc's *The gate*).** R18 makes git itself refuse network transports in every test process.

## Alternatives rejected

- **A command of its own (`sdlc.py pull`) that skills run before `new` and `base`.** The intent rules out a new command. It would also need its own grant in each skill, and the factory, autopilot and a train would each have to call it. Built into the three commands, it reaches every caller at once.
- **The base branch's upstream as the remote.** Close's pull-request path, `checkout`, `_unpushed()` and the status nudge all read `[release] remote`. A pull from another remote would update a tracking ref none of them compare against.
- **Moving `refs/heads/<base>` directly (`fetch <remote> <base>:<base>` or `update-ref`) when the main checkout has another branch out.** That is safe for a ref nobody has checked out, but the intent makes "on another branch" a note. The main checkout is also expected to stay on the base (REFERENCE.md). It could be a later seed.
- **The subtraction: rebase the change onto `<remote>/<base>` and leave the local base alone.** No local write would happen. But the change's branch would then carry teammates' `Close` commits, which close refuses (`_carries_others()`), and the local base would stay stale for every other reader.
- **Fetching inside the main lock.** An unreachable remote would stall every close and `claim()` for up to the timeout. `_propose()` already holds the lock only for writes, never across the network.
- **Guarding only `scripts/` in the plugin's own repo, as the intent words it.** Autopilot hashes `guide/`, `templates/`, `hooks/`, the manifests and the factory's agents and prompts too. A pull of any of those would end its run, which the intent's constraint rules out. The wider guard costs only a hand command in this repo.
- **Skipping the pull while a train is under way.** This would avoid spending one of a train's `[land] moves` when another session pulls. But it would mean core acting on the train's state (463 R8), and it would drop the bring-up's pull, which the intent asks for. It is left as a question.
- **Making `new`'s output JSON so the note can ride in it.** `new`'s text is read by two regexes in the factory and by the intent skill. One added line is smaller than a format change.
- **An `undo` for a pull.** The next `new` or `base` would pull the same commits again, so an undo would mislead.

## Verification

- `./check.sh`: ruff, format, `pytest --static`, the suite and `claude plugin validate --strict`, all green, with `tests/test_base_pull.py` among the tests run.
- `uv run --group dev pytest tests/test_base_pull.py tests/test_resolve.py tests/test_adoption.py tests/test_modules.py -q`: all pass. The adoption run passes for both `main` and `master` with no added output.
- `uv run --group dev pytest -q -m portable`: passes. Only R9's timeout test is left unmarked.
- `factory.py accept` or ship's checks run the `checks.md` section `## The docs say the base is pulled`, which exits 0.
- **For the person, against a real remote:**
  1. In a clone whose base is a few commits behind its remote, run `/sdlc:intent` through to `new`. `new` prints `pulled <base> to origin's: N commits`, and `git rev-parse <base> origin/<base>` print the same sha.
  2. Point `release.remote` at an unreachable URL and run `/sdlc:ship` on a change. `base` reports `left` with git's words within `PULL_BASE_TIMEOUT`, and ship carries on.
  3. In this repo, with the plugin read in place, push a `scripts/` edit from another clone, then open a change here. `new` prints `left` with the `git -C … merge --ff-only` hand command, and the base stays where it was.

