---
id: 671
slug: sdlc-commands-read-git-once
kind: spec
created: 2026-12-29
updated: 2026-12-29
---

# 671 — One sdlc.py command asks git each question once · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Each count below is of git processes, read with `git_calls()` (`tests/factory_helpers.py`) in the style of `tests/test_git_reads.py`. Each test runs on a scratch repo with a main checkout and change worktrees. The new tests go in `tests/test_git_reads.py` unless another file is named.

The requirements fall into two groups. R1 and R2 remove reads and change no signature. R3 to R10 hand a value down inside one command. If the person wants the change split, the cut is between R2 and R3.

- R1. `_config_at()` runs `git show <ref>:.sdlc/config.toml` first. It asks `rev-parse --verify -q <ref>` only when the show fails, and that answer alone decides between None (no such ref) and the defaults (no config at the ref). The answers stay as they are today in all four cases: a ref with a config, a ref with none, a missing ref, and a config that won't parse. The test pins those four answers and the counts: one process for a ref whose config is there, two for each failing case. It also pins that `_host_cases()` starts two processes, not three, on a base whose commit holds a `config.toml`. A second call made after a commit that changes the config on the base returns the new value, so the read stays fresh. No line of `scripts/closing.py` changes (R11's check).
- R2. `main()` asks `git rev-parse --show-toplevel` (the form with no `-C`) once per command, for a command in `OWN_SCRIPT_CMDS` (`preflight`) and for one outside it (`status`) alike. `_own_script()` still runs before the arguments are parsed. The test runs `sdlc.main()` in process for each command and counts that call. `test_land.py::test_a_pinned_sdlc_call_stops_the_own_script_handoff`, `::test_in_process_sdlc_answers_as_the_script_does`, `tests/test_checkout.py`'s renamed-base case and `tests/test_adoption.py` pass unchanged.
- R3. `preflight` reads a change's diff once. Exactly one `merge-base`, one `diff --name-status` and one `ls-files --others` run for the change's checkout. That one result feeds `nits`, `risk`, `context`, `passes` and the plugin's own `cases` branch. Two tests pin it: one in a host layout, and one in a layout `_own_repo()` reads as the plugin's (a manifest named `sdlc`, `scripts/sdlc.py`, `evals/`). The standalone commands (`nits --change`, `context`, `cases`) keep their own read: `tests/test_preflight.py::test_preflight_parts_equal_the_single_commands`, `tests/test_risk.py::test_preflight_carries_the_risk_part` and `::test_the_command_reads_the_diff_itself` pass unchanged.
- R4. With no merge base, each `preflight` part that is None today stays None, never an empty list, and the `problems` line names it as today. A new test in `tests/test_preflight.py` checks this on a change whose checkout has no merge base with the base branch. It asserts `nits`, `risk` and `context` are null and each is named in `problems`, and that `passes` says "no merge base" for `security` and `docs`.
- R5. `ship` reads the diff once and `git status` twice. `_risk_report()`, `_passes_report()` and the plugin's own `cases` branch share one diff read. `_dirty_paths()` and `_own_untracked()` share one status read before the stamp. `_stage_change()` makes the one read after the stamp, its own, and splits its untracked paths from the entries it already holds. The test counts, on a ship that stages: the diff trio once each, and two `status --porcelain` calls with the second after `intent.md` reads `stage: shipped`. Every existing refusal test in `tests/test_findings.py`, `tests/test_folder_ignores.py` and `tests/test_ship_marker.py` passes, so each refusal still comes before the first write.
- R6. One `git check-ignore` process answers both whether `.sdlc/work/` itself is ignored and which parts of a change's folder are. This holds in `config`, `vet` and `status` (`analyze()`), `new`, `readiness`, and `seed_context()`. The wording and the order stay: a whole ignored folder is named alone, with today's message. The test is written before the reader changes. It ignores `.sdlc/work/` while no such folder exists on disk, and asserts the single `--stdin` call reports the folder ignored. It also asserts:
  - `!.sdlc/work/` after that rule ignores nothing;
  - outside git, the answer is None, as `work_ignored()`'s is today;
  - each listed command starts one check-ignore.

  `tests/test_folder_ignores.py` and `tests/test_readiness.py::test_outside_git_it_still_answers` pass. The folder's path is still built from `work_rel()`.
- R7. Run from the main checkout, `status` and the board's register reading ask check-ignore once in all. `next_up()` takes `analyze()`'s answer when the two read the same checkout (`root` and `home` resolve alike), and asks git itself when they don't, since a worktree's `.gitignore` may differ from the main checkout's. `groom --group` keeps its own read. The test counts one check-ignore in an in-process `status` from the main checkout, and two from a change's worktree.
- R8. One `git worktree list --porcelain` per command. Each of these starts exactly one listing in a layout with two change worktrees and a third stopped mid-rebase:
  - `preflight`;
  - `status`, in text and with `--json`;
  - one board `state()`;
  - `next_id()`, whose one listing runs inside `claim()`'s `_main_lock()`.

  `_checkouts()` is the one parser. `worktrees()` is its checkouts that have a branch out, and `rebasing_branches()` reads the list it is given. `test_change_dirs_lists_worktrees_once` and `tests/test_sdlc.py::test_held_by_rebase_walks_the_change_trees_once` pass, the latter with its stand-ins given the new argument only. `next_id()` still returns what it does today: the numbering tests in `tests/test_sdlc.py` and `tests/test_windows.py` pass.
- R9. The base branch's `.sdlc/factory.toml` is shown once in a `status` run, its text read by both `_park_deadline_at()` and `_machine_at()`. One board `state()` shows it at most once, with the park deadline read only if a card at `build` needs it, never once per card. The test counts the `show` of `refs/heads/<base>:.sdlc/factory.toml` in one `status` run and in one `state()` with two cards at `build`.
- R10. `last_touched()` reads each checkout's `git status` once per `status` run and per board `state()`. Two open changes whose folders are in the main checkout cost one status read of it. Each change keeps the same `touched_ago` and `quiet` as today. The test counts one `status --porcelain` for the main checkout in each of the two readings. `tests/test_board.py`'s stand-in for `last_touched` takes the new argument and asserts what it did before.
- R11. No module cache is added, and nothing outside the change's reach is edited. The `checks.md` section *No new cache, no closing edit, no test lost* passes when all of these hold:
  - `git diff --quiet <base> -- tests/in_process.py scripts/closing.py plugins/factory/` exits 0;
  - no line the change adds to `scripts/sdlc.py` or `scripts/board.py` binds a module-level name to `{}`, `[]`, `set()` or `dict()`;
  - every `def test_` name the base holds under `tests/` is still there.

  `tests/test_land.py::test_every_module_cache_is_reset_or_named` passes.
- R12. No count rises. `TRAIN_GIT_BOUND` in `tests/test_train.py` is measured again after the change and set to that count, its comment naming the change. The `checks.md` section *The train's bound fell* passes when the constant is below 547. `READING_GIT_BOUND` and `STEP_GIT_BOUND` are unchanged, and their tests pass.

## Design

**The rule.** Each piece takes a value its caller already holds instead of asking git again. Every hand-down is a keyword argument that defaults to "not given", and a function that is not given the value reads it itself, exactly as today. So the standalone commands, direct calls from tests, `retro.py`, `pull_review.py` and the factory's in-process calls all keep their own read. "Not given" must be told apart from a real None, which means "no merge base" or "git can't say". The plan picks one marker for that, a module-level constant and not a cache. Nothing is kept past the call that read it, so a write, the lock, a child process or the next command always asks git afresh.

**Before the code changes.** The count tests in R1 to R10 are first written at today's numbers and confirmed green on the base branch. Each is then lowered in the same commit as its piece. R6's git experiment comes first of all: if git does not report the slashed folder through `--stdin`, the build stops and asks (Boundaries).

**R1, `_config_at()`.** Show, then probe only on failure. A show that succeeds proves the ref, and `_host_cases()` gains its saving through this alone, with no change of its own. A ref with no config costs two processes, as today. A missing ref now costs two where it cost one, which is rare and paid only on failure. Close's pre-merge read stays a fresh call at its own moment. Its three calls in `scripts/closing.py` (`:1591`, `:2170`, `:2364`), and those in `retro.py` and `pull_review.py`, all run through it unchanged.

**R2, `main()`.** It calls `repo_root()` once, before the `OWN_SCRIPT_CMDS` test when that test needs it, and reuses the value after parsing. The order stays: `_own_script()` before parsing, `repo_root()`'s fallback to the working directory, then `main_root()`. A test that calls `cmd_*` directly skips `main()` and is unaffected.

**R3 and R4, preflight's diff.** `cmd_preflight()` already holds `checkout` and `trunk`. It calls `changed_paths(checkout, trunk)` once and hands the result, `(merge_base, rows)` or None, to `_nits_report()`, `_risk_report()` (through `_diff_rows()`), `_context_report()`, `_passes_report()` and `_cases_report()`. Each of these today reads `changed_paths(checkout_of(path), trunk)` with the same trunk, from `load_config(main_root(root))`, so the values are equal. A None handed down leads each part to its None or its "no merge base" wording, exactly as its own read would.

One ordering difference: `passes` read the diff after a host's `[cases] scope` ran, and now reads it from before. The two differ only if a scope writes into the checkout, which its contract forbids.

`_cases_report()`'s host branch still asks its own `merge-base`. It runs only in a host with `[cases]`, and is left as it is (Alternatives).

**R5, ship.** The diff is handed down as in preflight: `_risk_report()` first, then `_passes_report()`, then `_cases_report()` when its note is unset. Nothing writes between them. One `_status_entries(tree)` read serves `_dirty_paths()` and `_own_untracked()`, which gain an optional `entries` argument and become readings of it. Only checks run between those two calls today. After the stamp, `_tick_confirmed()` and the marker's removal write, so `_stage_change()` reads status afresh and passes the entries to `_own_untracked()`. `cmd_ship()` still uses its `--show-toplevel` answer as the inside-git signal, and `folder_ignores(tree, path, unread)` is still its one ignore read.

**R6 and R7, the ignore rules.** One private runner sends `check-ignore -v -z --stdin` a list of paths:
- with no change folder, `<work_rel>/`, with its slash, then the probe paths under `000-probe`;
- with a folder, what `folder_ignores()` sends today.

The reader built on it returns two things, each None when git is missing or exits other than 0 or 1:
- whether the whole folder is ignored: a row for exactly `<work_rel>/` whose pattern doesn't start with `!`;
- the other rows, with `!` rows dropped, as `folder_ignores()` drops them.

Both sides of the path comparison are POSIX: `work_rel()`'s text, and git's `-z` echo of what it was sent. `folder_ignores()` keeps its signature, its answer and its docstring's one call, for ship and its tests. Each back-to-back pair becomes one call to the reader:
- `cmd_config()` (`:1049`/`:1052`), still reporting both;
- `analyze()` (`:3112`/`:3114`);
- `cmd_new()` (`:3359`/`:3363`);
- `seed_context()` (`:12849`);
- `cmd_readiness()` (`:15737`/`:15742`), its `n/a` outside git kept.

`work_ignored()` is removed once nothing calls it. Its docstring's reason for the slash moves to the reader. The stand-ins in `tests/test_next_up.py` (`:871`, `:940`) stand in for the reader instead and keep their assertions.

For R7, `analyze()` returns its reading beside `holding`. `next_up()` and `seed_context()` take it as an optional argument, used only when `analyze()`'s root and `next_up()`'s home resolve to one checkout.

**R8, the listing.** `worktrees(root)` becomes `_checkouts(root)`'s entries that have a branch, one parser for both. A `listed` argument, `_checkouts()`'s output, is accepted by `worktrees()`, `_change_trees()`, `change_dirs()`, `_used()`, `rebasing_branches()`, `ready_to_close()`, `held_by_rebase()`, `analyze()`, `remote_changes()` and the helpers below. With it, `rebasing_branches()` subtracts the branches the list has out from those `_change_trees()` found, and reads no listing of its own. `git worktree list` gives the same absolute paths from any checkout, so one listing serves `root` and `home` alike. It is read once:
- in `cmd_preflight()`, for `_one_change()`, `_open_claims()` and `_nit_claims()`;
- in `cli_status()`, for `analyze()`, `ready_to_close()`, `held_by_rebase()` and `remote_changes()`;
- in the board's `state()`, for `rebasing_branches()` (`board.py:203`), `_on_board()` (`:543`-`:545`) and `register()`'s `analyze()` (`:333`);
- in `next_id()`, for `_highest()` and `_worktree_highest()`.

`next_id()` keeps its signature, so the stand-ins in `tests/test_sdlc.py` and `tests/test_windows.py` still fit. It reads its one listing after the lock is held, as today. `cmd_new()`'s slug check before the lock keeps its own listing. If the build finds another helper in these commands that lists, it takes `listed` too.

**R9 and R10, status and the board.** `cli_status()` shows the base branch's `factory.toml` once, and hands the text to `_park_deadline_at()` and, through `machine_use()`, to `_machine_at()`. Each gains an optional `text` argument and otherwise reads as today. The board's `state()` does the same, and hands `_entry()` a deadline read lazily, once, the first time a card at `build` asks. `last_touched()` takes an optional mapping from resolved checkout to status entries, created empty by each `cli_status()` call and each `state()` and filled as cards read it. It is a value of the reading, never a module global, since the board answers on server threads. `_copy_only()` still empties `_BASE_CONFIGS` at each reading.

**The tests the hand-downs meet.** These stand in for a function whose call changes, and take the new keyword in the same change. Each keeps its assertion, and none is renamed:
- `_passes_report`: `tests/test_findings.py:680`;
- `_cases_report`: `tests/test_findings.py:398`, `tests/test_evals.py:294`, `:547`;
- `work_ignored`, moved to the reader: `tests/test_next_up.py:871`, `:940`;
- `last_touched`: `tests/test_board.py:6998`;
- `_used`: `tests/test_config_resolution.py:485`, `:493`;
- `_change_trees` and `worktrees`: `tests/test_sdlc.py:3518`, `:3519`.

`tests/test_deploy.py:520` and `tests/test_proposal_lifecycle.py:215` stand in for `_config_at`, whose signature doesn't change.

**Boundaries.**
- *Always:* every function not handed the value reads it itself; every refusal in `ship` comes before its first write; a failed read is never kept.
- *Asks first:* if R6's test shows `--stdin` doesn't report the slashed folder, or if a count can only be met by keeping a value past one command, the build stops and asks.
- *Never:* edits `scripts/closing.py` or `plugins/factory/`, adds a module cache, renames or removes a test, or changes what any command prints.

## Contracts touched

- **`_config_at()` stays a fresh read** (AGENTS.md, *Closing*: close reads `close_cleanup` and `land_deploy` from the base branch's config as it was before the merge). Each call still reads git at its own moment, with only the probe's order changed. `scripts/closing.py` is in `[review] sensitive` and is not edited (R11), so the change doesn't draw the deep review, though its calls run through R1.
- **Numbering** (AGENTS.md, *Numbering*; the process doc's *Always Tier 2*). `next_id()` counts the same three sources under `claim()`'s `_main_lock()`, from one listing read after the lock is held. No listing is carried across the lock.
- **The common dir is read in one place** (`test_the_common_dir_is_read_in_one_place`). Untouched: the combined root and common-dir read is not taken (Alternatives).
- **`change_dirs()` is the one finder of folders.** It still is; it only accepts a listing its caller holds. The kinds a listing can hold all stay covered by `test_change_dirs_lists_worktrees_once`: the main checkout, a change worktree, one detached mid-rebase, and a listed checkout whose folder is gone.
- **The board writes nothing and keeps nothing between readings** (AGENTS.md, *The board*). Its values live in one `state()` call, and it calls `sdlc.<name>` as before.
- **Every module cache is reset or named** (`tests/in_process.py`, `test_every_module_cache_is_reset_or_named`). None is added, and `RESET` and `EXEMPT` don't change (R11).
- **No git call names `main`** (`test_no_git_call_names_main_itself`). The base still comes from `trunk`.
- **The scripts run on Windows** (`tests/test_windows.py`). No new `subprocess.run` is planned. Any the plan adds names `encoding="utf-8"`, and every path compared with git's output is POSIX.
- **Ship reads git state before the step that moves it** (`.sdlc/REVIEW.md`, *Git state read after the step that changed it*). The one status read after the stamp is the one `_stage_change()` stages from.
- **Design rule** (`.sdlc/PRODUCT.md`'s Principles). This adds no prescription, no skill text and no command.

None of these needs to change.

## Alternatives rejected

- **A cached base value holding the branch tip.** `sdlc.py` has no scope for a command except the process, so this would be a module cache. It would give every reader `base_config()`'s frozen lifetime, and tests that commit to the base between direct calls would read a stale tip.
- **A commit-keyed store, or a snapshot pinned at a command's start and handed down every call site.** This is safe only while each call still resolves its ref at its own moment, which keeps the `rev-parse` it was meant to save. And close reading config from after its own merge is exactly the failure `_config_at()` exists to prevent.
- **A blanket git memo in `sdlc.py`'s `main()`.** About ten writers bypass `_git`. A host's `[cases] scope` inside `preflight` would need it switched off. Its saving is the repeats this change removes directly.
- **One listing carried into `new`'s claim.** `next_id()` must count after `_main_lock()` is held, or two sessions take one id.
- **A diff carried from the factory's `parking.ready()` into `change_entry`.** It crosses a `preflight` child and the land probe, and the factory is another seed's.
- **Filling `_COMMON_DIRS` from a listing, or from `main()` for the main checkout.** A listed checkout whose folder is gone would answer from the seed. On a bare or separate-git-dir layout the named path is no checkout. Both break "a failed read is never kept". Seeding `_TRUNKS` from `main()` doesn't work either: the base name needs the config, which needs the root.
- **Serving `_host_cases()` from `base_config()`.** A broken config is the defaults there and None in `_config_at()`, so a host's cases would run from a broken config's defaults.
- **A frozen repo-identity value threaded through hundreds of signatures.** No count stands behind it.
- **The base files from `base_config()`.** This would turn fresh readers into frozen ones for tests that call them directly. The readers also answer a broken or missing file differently (`_config_at()` None, `base_config()` the defaults, `_docs_list_at()` the raw table), and each caller's fallback depends on which. So the text is handed down instead (R9). In `preflight`, `config.toml`'s readers are left alone: `_docs_list_at()` reads the ref, `_host_cases()` reads a resolved commit so its config and tree agree, and `base_config()` is already once a process. Merging them would buy at most one `show` at the price of one of those rules.
- **One `cat-file --batch` answering both of `_config_at()`'s questions.** Show-first gives the same answers with no new reader, and the batch reader belongs to the retrospective's seed, which can replace this later.
- **One `rev-parse` for both the root and the common dir.** `--show-toplevel` fails on a bare layout and would take the common dir down with it. Keeping the root beside the common dir needs a new store of roots, which the intent rules out. One skeptic puts it at about 4,200 processes; the other doesn't establish it. Not taken here.
- **Re-keying `_TRUNKS` by common dir.** `_TRUNKS` is in `RESET`, so in-process calls start it empty. The key itself costs a common-dir read for an unseen checkout, and a failing process each time outside git. The two skeptics disagree on whether anything is left. The intent takes it only on a measurement, which belongs after this change (Verification). Not taken here.
- **The commands' own `--show-toplevel`.** In `cmd_preflight()` and `cmd_ship()` it asks about the change's checkout, which can differ from the `root` `main()` holds, and ship uses its answer as the inside-git signal. In `cmd_new()` it equals `main()`'s root only through `main()`: direct callers pass any path in the repo. So this is a different fact, not a repeat.
- **Reordering `_own_script()` to read its files before `branch --show-current`.** 156 processes in the measured run, and not in the intent.
- **`_cases_report()`'s host branch taking the merge base from the handed diff.** It is one process, only in a host with `[cases]`. It is also a different reading when the diff fails while the merge base doesn't.
- **The subtraction: making each helper require its value rather than read it.** This would remove the duplicate reads by construction, but break the standalone commands, `retro.py`'s and `pull_review.py`'s direct calls, and every test that calls the helpers on their own. An optional keyword keeps each caller's contract and still removes every repeat inside a command.
- **Moving decision tests to pure functions, and pruning tests.** This follows the code, in the review's other seeds.

## Verification

- `./check.sh`: ruff, the format check, `pytest --static`, then the full suite and `claude plugin validate --strict`, all green. The new counts in `tests/test_git_reads.py` and `tests/test_preflight.py` pass at their lowered numbers. The `test_train.py` test that drives a train of two passes under the new `TRAIN_GIT_BOUND`.
- `uv run --group dev pytest tests/test_git_reads.py tests/test_preflight.py tests/test_folder_ignores.py tests/test_next_up.py tests/test_board.py tests/test_findings.py -q`: all pass. This is the quick loop while building.
- `factory.py accept` on the change, or ship's rerun of `checks.md`: the sections *No new cache, no closing edit, no test lost* and *The train's bound fell* exit 0.
- **The person's, or the builder's when asked: re-measure.** Run the suite once with the review's measuring plugin, which is gitignored in the main checkout under `.sdlc/reports/test-speed-2026-12-29/data/`: `-p spawnprof`, with `PYTHONPATH` naming that folder, `SPAWNPROF_DIR` an output folder, and `SPAWNPROF_SITES=1` for call sites. Compare its rows with the run of 2026-12-29. Healthy looks like this; all are the skeptics' estimates, and they overlap:
  - `changed_paths` down about 13,000;
  - `_status_entries` down about 2,400;
  - `_config_at`'s `rev-parse` half down by up to 11,783;
  - `repo_root` down about 3,000;
  - check-ignore down about 7,000: the two rows under `seed_context` to zero, and `work_ignored`'s row gone;
  - the `sdlc.py` worktree listings down;
  - `_park_deadline_at` and `last_touched` down.

  No named row rises. The same run shows whether a second checkout's `load_config()` still detects the base often enough to revisit the `_TRUNKS` key.
- **The person's: the remote gates** (`./check.sh --remote` against the mirror). They are not needed to prove this change.

