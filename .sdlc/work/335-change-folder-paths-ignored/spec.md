---
id: 335
slug: change-folder-paths-ignored
kind: spec
created: 2026-12-11
updated: 2026-12-11
---

# 335 — A host ignore rule can't silently drop part of a change's folder · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

This change fixes bug 2026-12-11-4 through the intent's `fixes:` line, which close retires. It takes in no nits.

1. **R1.** `folder_ignores(home, folder=None)` in `scripts/sdlc.py` returns one hit for each path git would ignore. A hit holds `path`, `source`, `line` and `pattern`, as `git check-ignore -v -z --stdin` reports them. It returns `[]` when no path is ignored and `None` when git can't answer (outside git, or an exit other than 0 or 1).
   - With no `folder`, it probes the fixed list (R3) under a change folder that doesn't exist yet, `f"{work_rel(home)}/000-probe/"`.
   - `test_folder_ignores_names_the_rule` builds a repo whose `.gitignore` holds `runs/`. It asserts a hit for `…/runs/builder.sessions` with source `.gitignore`, line `1` and pattern `runs/`, and asserts `[]` for the same repo without the rule.
2. **R2.** Two kinds of path are never a hit:
   - A path whose matching pattern starts with `!` (a negation, which `-v` prints but which doesn't ignore).
   - A path git tracks: `check-ignore` without `--no-index` reads the index, and `git add` stages a tracked file whatever the rules say.
   - `test_folder_ignores_skips_negated_and_tracked` fails if either one is reported.
3. **R3.** The probe list is fixed: `PROBE_PATHS` in `sdlc.py`. It is built from core's own names and from `factory_records.RECORD_PROBES`, never from new literals in `sdlc.py`.
   - Core's names: `TIER_ARTIFACTS[2]`, `notes.md`, `FINDINGS`, `ENTRIES` and `CHECKS`.
   - `factory_records.RECORD_PROBES` is a new tuple built from that module's existing constants: `DECISION_FILE`, `LEDGER_FILE`, `VERIFIED`, `BUILDER_SESSIONS`, `COSTS`, `STEP` and `HAND_GATE`. It adds one round file under `build/` and one under `reviews/`.
   - `test_probe_paths_cover_every_part_of_a_folder` asserts the list has at least one path under each of `runs/`, `build/` and `reviews/`, plus every file in `TIER_ARTIFACTS[2]`.
4. **R4.** `new` refuses on any hit, with exit 1, before any number, issue, branch or worktree is made. It runs right after its `work_ignored()` check and only when that check is false, so a repo that ignores `.sdlc/work/` itself still gets today's message alone.
   - stderr names each rule once (source, line and pattern) and the first probe path it catches.
   - `test_new_refuses_while_part_of_the_folder_is_ignored` asserts the refusal names `.gitignore:1` and `runs/`. It also asserts that no `001-thing` branch exists and that `.sdlc/last-id` is unchanged.
5. **R5.** `config` adds `work.ignores`: the list of hits, `[]` when none, `null` when git can't answer. Each hit also goes into `warnings` in the same words as R4.
   - `work.ignored` keeps its meaning: the folder itself is ignored.
   - `test_config_lists_ignored_parts_of_the_folder` asserts both keys for the `runs/` repo and for a clean repo.
6. **R6.** `analyze()` adds a problem of kind `ignored` whose detail names the rule. `vet` reports it and `vet --strict` refuses on it. `status` prints it, since it reads `analyze()`.
   - `test_check_flags_an_ignored_part_of_the_folder` asserts `["ignored"]` with `runs/`, and `[]` without it.
7. **R7.** `readiness`'s `work` item is `missing` and `required` on any hit, with the R4 words as its detail. A wrong "ok" would let setup skip the repo, so the item leans towards `missing`.
   - `test_an_ignored_part_of_the_folder_is_not_ready` asserts `ready` is false and `work` is `missing`.
8. **R8.** `next_up()` names `SETUP_COMMAND` instead of an intent or build command when there is a hit, as it does today for an ignored `.sdlc/work/`, because `new` would refuse.
   - `test_next_up_sends_an_ignored_part_to_setup` asserts it.
9. **R9.** `ship` refuses before it stamps or stages anything when either of these is true:
   - A plugin file in the change's folder is ignored. A plugin file is a top-level file named in R3's list, or any file under `runs/`, `build/` or `reviews/`, where no part of the path starts with `.`.
   - Any of R3's probe paths, placed under this change's folder, is ignored. This catches a rule on a record written after the commit, which the landing amends in.

   Its message names each ignored path and the rule (`source:line pattern`), and ends `Not stamping.`
   - `test_ship_refuses_a_folder_with_an_ignored_file` writes `runs/builder.sessions` in a repo whose `.gitignore` has `runs/`. It asserts exit 1, `stage:` unchanged in `intent.md`, and nothing in `git diff --cached`.
10. **R10.** `ship` ignores files in the folder that aren't the plugin's, so a host's `.DS_Store`, an editor swap file or another dotfile there changes nothing.
    - `test_ship_ignores_a_hidden_ignored_file` puts an ignored `.DS_Store` at the folder's root and in `runs/`. It asserts that `ship` stamps and stages as it does today.
11. **R11.** `ship` refuses when `folder_ignores()` returns `None`, giving git's words, because it can't tell whether files would be lost. `new`, `config`, `vet`, `status` and `readiness` report nothing on `None`, as `work_ignored()` does today.
    - `test_ship_refuses_when_git_cant_read_ignores` replaces the call with one that answers `None`.
12. **R12.** The factory's `land` refuses through `sdlc.py ship`'s own refusal. Its output is `state: refused`, and the refusal carries ship's words naming the rule. `HEAD` doesn't move and `intent.md` stays at `stage: test`.
    - `test_land_refuses_a_folder_with_an_ignored_record` (in `plugins/factory/tests/`) checks this with a `runs/` rule and a `runs/builder.sessions` file.
13. **R13.** A repo whose rules match nothing in a change folder sees nothing new: no new line on `new`'s or `ship`'s output, `work.ignores == []`, no new problem and no new warning.
    - `test_a_clean_repo_sees_nothing_new` asserts each of these.
    - The existing suites for `new`, `ship`, `land`, `config`, `vet` and `readiness` pass unchanged.
14. **R14.** `folder_ignores()`'s `subprocess.run` passes `encoding="utf-8"` and `env=git_env()`, and every path it sends and reports is `as_posix()`.
    - `test_folder_ignores_names_the_rule` is marked `portable`, so CI's Windows job runs it.
    - `tests/test_windows.py`'s scans cover the rest.
15. **R15.** The intent skill stops on a non-empty `work.ignores`, as it stops on `work.ignored: true`, naming the rule.
    - `READS_CONFIG["sdlc:intent"]` gains `work.ignores`, so `test_skills_read_host_specifics_from_config` fails if the skill never reads it.

## Design

**One reader, `folder_ignores()`.** It sits beside `work_ignored()` in `scripts/sdlc.py` and follows the same pattern as `closing.py`'s deletion check: a single `subprocess.run` of `git -C <home> check-ignore -v -z --stdin`. The paths go in NUL-joined. The output is read as groups of four fields (source, line, pattern, path). Rows whose pattern starts with `!` are dropped (R2). Exit 1 means none were ignored and anything other than 0 or 1 means `None`.

It reads the index (no `--no-index`), so a tracked path is never a hit. That matches `git add`, which stages a tracked file whatever the rules say. It writes nothing and runs one git call, so `config`, `vet` and `status` stay read-only and cheap.

**What it probes.**
- **The repo's setup, before any change exists:** `PROBE_PATHS` (R3), rooted at `work_rel(home)` plus a placeholder folder name, so every path is built from `work_rel()`.
- **At ship:** the plugin's files that are actually in the change's folder (R9's rule: R3's top-level names, or anything under `runs/`, `build/` or `reviews/`, no dotted part), plus `PROBE_PATHS` rooted at the folder.

Probing a fixed list catches a rule on a file the factory writes after ship stages, which the landing's `_amend_record()` adds with `git add -- <folder>/` and which git would also skip. Checking the files on disk catches anything the list doesn't name, such as a later round's file. Filtering to the plugin's own files keeps a host's `.DS_Store` from refusing a ship (R10).

The factory's record names stay in `scripts/factory_records.py` (`RECORD_PROBES`), built from constants that module already keeps under `factory.py`'s names. That keeps true the rule that no other core file names a record.

**One message.** `ignores_message(hits)` groups hits by `(source, line, pattern)` and gives one line per rule: the rule, its file and line, the first path it catches and a count of any others. Then it gives the fix: remove or narrow that line, because a change's records are committed on its branch and `git add` skips an ignored file. `new`, `config`'s warning, `vet`'s problem detail and `readiness`'s detail all use it. Ship's refusal uses it with every path listed, since those are real files.

**Where each caller checks.**
- `cmd_new()`: right after `work_ignored()`, only when that is false (R4), so there are no double reports.
- `cmd_config` (the block at `work_ignored(root)`): the `work.ignores` key and its warnings (R5).
- `analyze()`: beside the existing `ignored` problem, only when `work_ignored()` is false (R6).
- `cmd_readiness()`: within the `work` item (R7).
- `next_up()`: `ignored` becomes `work_ignored(home) or bool(folder_ignores(home))` (R8).
- `cmd_ship()`: after the unclaimed-untracked refusal and before `stamp_shipped`, so it comes before the first write (R9–R11).

**The landing.** `landing.py` doesn't change. `_land_step()` already calls `sdlc.py ship` before it commits, and already turns a ship refusal into `_land_refused()` with ship's words as `why`. So the one rule lives in `sdlc.py` and covers a hand ship and a landing alike (R12).

The writes the landing makes before ship (`_set_impact`, `_dispose`, `_record_land`) are the ones it already makes before any other ship refusal (an open default, say), and a rerun after the fix redoes them as it does today. In a train, `_land_refused()` tells the train, which stops at a non-gate ejection rather than going on. That is the right outcome for a rule that affects every change.

**The host's fix.** It is one edit to the file named in the message: the repo's `.gitignore`, `.git/info/exclude` or a global excludes file. The plugin never edits it (constraint). An edit made in a change's worktree is a tracked edit, which ship stages with the change, as it would any other.

**Docs.**
- `docs/REFERENCE.md`, *`.sdlc/work/` and worktrees*: the sentence on an ignored `.sdlc/work/` grows to cover a rule that matches part of a change's folder.
- `skills/intent/SKILL.md`: stops on `work.ignores` (R15).
- `skills/status/SKILL.md`: line 105 recommends `/sdlc:setup` on either message.
- `skills/setup/drafts.md`: its `.gitignore` bullet says to narrow a rule that `readiness` names.

## Contracts touched

- **"`.sdlc/work/` is committed, one folder per branch."** This change enforces the contract more completely: the folder can no longer be committed with parts missing. Nothing about where the folder lives changes.
- **"Every path to the folder… is built from `work_rel()`."** Probe paths are `work_rel(home)` plus a placeholder at setup, and the change folder's own path at ship. There is no literal `.sdlc/work`, so `test_no_literal_work_path_in_the_script` still holds.
- **`git_env()` on every git call (333).** The one new git call passes `env=git_env()`.
- **The scripts run on Windows.** The call uses `encoding="utf-8"` and no `shell=True`, and every path is `as_posix()` (R14). The test is marked `portable`.
- **`readiness`'s `complete` leans towards false.** A hit makes the required `work` item `missing`, and `None` leaves it as `work_ignored()` sets it (R7, R11).
- **`landing.py` is `[review] sensitive`.** It isn't edited. The landing's new refusal comes through `sdlc.py ship`, which it already calls.
- **"Core's copies of a run's records live in `scripts/factory_records.py` alone."** `RECORD_PROBES` lives there and is built from its existing pinned constants.
- **`factory.py` never imports `sdlc.py`.** Unchanged: the landing reaches ship as a subprocess, as it does today.
- **Writes before a WAIT, and `READ_ONLY`.** No new write. `config`, `vet`, `status` and `readiness` stay read-only, and `check-ignore` writes nothing.
- **The constraints:** no host file is edited, there is no `git add -f`, and nothing the host's rules exclude is staged. Every new behaviour is a refusal or a report.

No invariant needs to change.

## Alternatives rejected

- **`git add -f` for the change's folder.** It would override a rule the host wrote, and the intent's constraints rule it out.
- **The plugin writing a `.gitignore` with `!runs/` into each change folder.** That file sits deeper than the host's rule, so it would beat it and re-include the folder's parts. But it hides the host's rule instead of naming it, puts a file in every change folder, and does nothing for `new`'s setup check.
- **Only a warning at ship.** Once the worktree is gone, the loss can't be repaired, so a warning the person misses costs the run's records for good. `new` refuses on an ignored `.sdlc/work/` for the same reason.
- **Reporting it in `config`/`vet`/`status` as a setup nudge rather than a problem.** A nudge never refuses, but `new` would. The status line would then suggest a next step that fails. Treating it as a problem matches `work.ignored`.
- **Checking every file in the folder at ship, with no filter.** A global `.DS_Store` rule would refuse a ship on most Macs. That breaks "a clean repo sees nothing new" for files the plugin never writes.
- **Checking only the fixed list, or only the files on disk.** The list misses a file the list doesn't name, and the disk misses a rule on a record written after ship stages (the landing's amend). Doing both costs one git call.
- **A separate check in `landing.py` before its first write.** It would be a second copy of the rule in a sensitive file, and ship's refusal already comes before anything is committed.
- **Also checking in `_amend_record()`.** The probes at ship already cover every name the landing writes later.

## Verification

- `./check.sh`: ruff check and format are clean, pytest passes with every R-named test, and `claude plugin validate --strict` passes.
- `uv run --group dev pytest -q -m portable`: passes, including `test_folder_ignores_names_the_rule` (what CI's Windows job runs).
- `uv run --group dev pytest -q tests/test_sdlc.py tests/test_readiness.py tests/test_skills.py plugins/factory/tests -n auto`: green.
- Healthy output by hand, in a scratch repo whose `.gitignore` holds `runs/`:
  - `uv run --script <path-to-clone>/scripts/sdlc.py new thing --tier 1` exits 1. Its stderr names `.gitignore:1 runs/` and `…/runs/builder.sessions`, and `git branch` shows no `001-thing`.
  - `sdlc.py config` shows `work.ignores` with that hit.
  - `sdlc.py vet` lists one `ignored` problem.
  - Without the line, all three behave as today and print nothing new.
- **The person's check:** on the Windows host where the bug was found, after updating, run `/sdlc:status` and `sdlc.py config`. Confirm the `runs/` rule is named with its file and line. Then narrow the rule, land a factory change, and confirm the landed commit holds `runs/*.sessions` and its `Close` commit carries `Sdlc-Role:` trailers. This takes a real host and a paid factory run, so only a person runs it.

