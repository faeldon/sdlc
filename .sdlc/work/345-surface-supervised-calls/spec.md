---
id: 345
slug: surface-supervised-calls
kind: spec
created: 2026-12-12
updated: 2026-12-12
---

# 345 — The retrospective never calls a command unused when it runs where no record shows it · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

Every test named below goes in `tests/test_surface.py`. It builds windows the same way the tests already there do, with `_close()`, `_record()` and `_windows()` carrying `Sdlc-Skill`/`Sdlc-Tool` trailers. The factory is switched on with `monkeypatch` where a `factory.py` command is checked, as `test_a_supervised_skills_calls_are_unmeasured` does.

R1. A side file of a skill can have its own class in `SKILL_RUNS`, keyed `<plugin:skill>/<file>.md`. `"sdlc:intent/batch.md": "outside"` is added. `_callers()` records a call made in a side file under that key when `SKILL_RUNS` classes the file, and under the skill otherwise. As a result, `sdlc.py:groups` reads `unmeasured` with `runs outside a change's sessions` in a window whose changes recorded `Sdlc-Skill: sdlc:intent runs=1`. Test: `test_a_batch_only_call_runs_outside`. It fails today, where `groups` is `unused`, and it fails under R2 without R1.

R2. Some commands have zero calls in a window, at least one `inside` caller, and changes in the window that recorded `Sdlc-Skill` lines. Such a command is `unmeasured`, with the new why `IDLE_CALLER_WHY = "no skill that records its calls ran"`, when none of its `inside` callers' skills has runs in the window. A caller's skill is the part of its key before `/`. Test: `test_a_command_whose_recorded_callers_never_ran_is_unmeasured` uses a window with only `Sdlc-Skill: sdlc:ship runs=1` and the factory in play. It asserts that `sdlc.py:mark-spec` (only caller `sdlc:spec`) and `factory.py:write-spec` (callers `sdlc-factory:build`, supervised, and `sdlc-factory:spec`, inside) both read `unmeasured` with that why.

R3. A command with zero calls stays `unused` when at least one of its `inside` callers ran in the window. Test: `test_a_command_its_recorded_caller_ran_without_is_unused` asserts that `sdlc.py:mark-spec` is `unused` in a window recording `Sdlc-Skill: sdlc:spec runs=1` and no `mark-spec` call. The existing `test_a_call_counts_once` (`sdlc.py:ship` unused while `sdlc:ship` ran) still passes.

R4. Some windows have changes that recorded `Sdlc-Tool` lines but no `Sdlc-Skill` lines. In such a window, a command with zero calls and an `inside` caller is `unmeasured` with `no change recorded it` (`UNRECORDED_WHY`), because whether a caller ran can't be known there. A command with calls is still `used`. Test: `test_a_window_without_skill_lines_measures_no_idle_command` (a `TOOLS`-only window: `sdlc.py:mark-spec` gets that why and `sdlc.py:ship` is `used`). The existing `test_the_walk_stops_where_a_kind_was_not_yet_counted` and `test_retire_needs_n_unused_windows` still pass.

R5. `IDLE_CALLER_WHY` is decided one window at a time. In `_retire()`, a window that reads a command that way is passed over: it neither counts toward the run nor breaks it. That why is never in `never`.
- Test: `test_an_idle_window_is_passed_over_in_the_retire_walk`.
- Four windows, newest first: `sdlc:spec` ran, then didn't, then ran twice more, and `mark-spec` was never called. `sdlc.py:mark-spec` is named with `windows == 4`.
- In three windows where `sdlc:spec` never ran, `sdlc.py:mark-spec` is not named and `sdlc:spec` is.

R6. A key's why can now come from a reader with the idle why. If one of its readers' whys is `None`, the key can still be `unused`, as today. Otherwise the key takes `UNRECORDED_WHY` if any reader has it, then `IDLE_CALLER_WHY` if any reader has it, and `UNSEEN_READ_WHY` only for the rest. So a key read only by idle commands is passed over in that window and never left off the retire list for good. Test: `test_a_key_read_only_by_idle_commands_is_passed_over` calls `sdlc.retro._states()` directly, with a key whose only reader is `("command", "sdlc.py:mark-spec")`, in a window where `sdlc:spec` didn't run. It asserts that why, not `UNSEEN_READ_WHY`.

R7. A skill's state still comes from its own runs alone. An `inside` skill that didn't run, in a window that recorded skills, is `unused`. Test: `test_a_skill_is_measured_by_its_own_runs` asserts `sdlc:spec` and `sdlc-factory:spec` are `unused` (factory in play) in a window that recorded only `sdlc:ship`.

R8. `test_every_skill_says_where_it_runs` is extended. Every `SKILL_RUNS` key must be a skill folder's `plugin:name`, or `plugin:name/<file>.md` naming a file other than `SKILL.md` in that folder. Every value is in `{"inside", "outside", "supervised"}`. It fails on a key naming a side file that doesn't exist.

R9. `docs/REFERENCE.md`, *Retrospectives* (the `surface` paragraph), quotes every surface why word for word: `OUTSIDE_WHY`, `NO_CALLER_WHY`, `UNRECORDED_WHY`, `UNSEEN_READ_WHY` and `IDLE_CALLER_WHY`. It also says the rule R2–R4 set and the side-file class R1 adds. Test: `test_the_reference_quotes_every_surface_why` reads `docs/REFERENCE.md` and asserts each constant's text is in it.

R10. `./check.sh` exits 0. That includes `tests/test_feature_map.py`, which passes unchanged because no skill, command or key is added or removed, so `docs/FEATURES.md` and `docs/PROCESS.md` stay true.

## Design

**What the code does today, checked.**
- `_states()` in `scripts/retro.py` calls a command `OUTSIDE_WHY` only when every caller in `_callers()` is a skill whose `_skill_where()` isn't `inside`. Any one `inside` caller makes zero calls read `unused`, whether or not that caller ran.
- `_callers()` adds a call to the skill whatever file of the skill's folder it is in.

How each item in the intent actually runs, from the code:
- **`write-spec`** is run by `sdlc-factory:build` (`supervised`: `metrics._supervised()` keeps only the typed command, so the call is never counted) and by `sdlc-factory:spec`. `sdlc-factory:spec` runs in the change's worktree, so it is `inside`, and its run and calls are counted. It ran in no recent window, because the factory's build drafts Tier 2 specs itself.
- **`mark-spec`** is run only by `/sdlc:spec` (`skills/spec/SKILL.md`, Step 5), in the change's worktree, so it is `inside`. Its zero follows `/sdlc:spec`'s zero.
- **`lookup`** is run by `/sdlc:spec` and by `/sdlc:intent`. The intent's call is on the main checkout before the change exists, but it is still recorded when the session goes on to enter the change's worktree (`yes, by hand`). In that case `metrics._membership()` keeps the main-checkout entries from the person's last `/sdlc:intent` onward. It is never recorded with `yes, for the factory`, where the session stays put. Either way, the intent's `lookup` call runs only when `docs.project.fields` names fields, and this repo's `.sdlc/config.toml` names none.
- **`groups`** is run only by `skills/intent/batch.md`. A batch never runs `EnterWorktree` (batch.md, Step 3), so its session never reaches a branch, and `_membership()` keeps none of it.
- **`sdlc-factory:spec`** is a skill that runs inside a change, so each run of it is an `Sdlc-Skill` line. Its zero is one a record could show.

**The rule.** A call is recordable exactly when the session that makes it is kept for a change. For an `inside` skill, that is also exactly when the skill's own run is recorded as an `Sdlc-Skill` line. This holds even for `/sdlc:intent`, because its run and its pre-branch calls fall in the same kept span. So "a record could have shown this command's call" means "an `inside` caller of it ran, recorded, in the window". `_states()`'s `measured()` for a command becomes:

1. It has no callers: `NO_CALLER_WHY`. This is unchanged.
2. None of its caller sites is `inside`: `OUTSIDE_WHY`. This is unchanged, but sites now include side-file keys (R1).
3. It has calls: `used`. This is unchanged.
4. The window recorded no `Sdlc-Tool` lines: `UNRECORDED_WHY`. This is unchanged.
5. The window recorded no `Sdlc-Skill` lines: `UNRECORDED_WHY` (R4).
6. No `inside` caller's skill has runs in `_uses(changes)`: `IDLE_CALLER_WHY` (R2).
7. Otherwise: `unused` (R3).

The skill runs come from the `uses` counter `_states()` already builds, so nothing new is read.

**Side-file sites (R1).** `_callers()` keeps its shape, `dict[str, set[str]]`. A value is a site: `plugin:skill` for `SKILL.md` and unclassed side files, or `plugin:skill/<file>.md` when `SKILL_RUNS` has that key. The key is built from the skill's name and `path.name`, never from a path string, so it is the same on Windows. `_skill_where(site)` looks the site up, then falls back to its skill, then to `inside`. Only `sdlc:intent/batch.md` is classed. Every other side file runs where its skill does: ship's run in the change's worktree, and `setup/drafts.md` and `retro/insights.md` belong to skills already classed `outside`.

**Keys (R6).** `_states()`' key branch takes the idle why after `UNRECORDED_WHY`. `_retire()`'s `never` stays `(OUTSIDE_WHY, NO_CALLER_WHY, UNSEEN_READ_WHY)`: the whys of something that can never be recorded. The idle why, like `UNRECORDED_WHY`, is a window's, so `_retire()` passes that window over (R5).

**What this does to the retire list.** A command whose recorded callers never run is now never a retire candidate. The skill that would run it is still measured on its own runs, and that skill is the candidate. Retire the skill and its commands follow. In this repo's history:
- `groups` and `write-spec` leave the list in every window.
- `mark-spec` leaves while `/sdlc:spec` doesn't run.
- `lookup` leaves while neither `/sdlc:spec` nor a by-hand `/sdlc:intent` ran recorded. In a window where a by-hand `/sdlc:intent` did run, `lookup` reads `unused`, because a record could have shown it. That follows the intent's own exception, and the person may decide otherwise (see the questions).
- `sdlc:spec`, `sdlc-factory:spec`, `findings` and `next` stay, as records could show each one.

**Unchanged.**
- The `share` formula (`_surface_share()`).
- `_inventory()`.
- The trailers, which `metrics.py` writes and this change only reads.
- `_host_surface()`, which only counts host runs and calls and classifies nothing, so the host repos' figures don't move.
- The report's text (`_simplicity_text()` lists candidates, not whys).

**Edges.**
- A command called both in `batch.md` and in `SKILL.md` has one `outside` site and one `inside` site, so rules 6 and 7 apply through the `inside` one.
- An empty window keeps today's `UNRECORDED_WHY`.
- The walk back in `_retire()` may now read more windows for an idle command, as it already does for `UNRECORDED_WHY`. It is bounded by the retrospectives and by `_counted_before()`.

**Boundaries.**
- Always: compute from the trailers and skill files `retro` already reads, and stay read-only but for the report.
- Ask first: classing any other side file or skill in `SKILL_RUNS`, or changing `RETIRE_AFTER`.
- Never:
  - add a list of command names;
  - change `metrics.py`'s events or trailers;
  - read transcripts from `retro`;
  - retire or deprecate any item, which is the person's decision after the next retrospective.

## Contracts touched

- **`surface` is built from the code, never a hand-kept list** (AGENTS.md, *Retrospectives*). The new `SKILL_RUNS` key classes a file by where it runs, as the existing keys class skills. It names no command, and R8 fails on a key naming a file that doesn't exist. The commands' callers are still read from the skills' bash blocks by `sdlc.bash_commands()`.
- **An item no record could show is `unmeasured`, never `unused`.** This change makes that rule true for commands whose callers didn't run. Outcome 3 (a command a record could show is still `unused`) is pinned by R3 and R7.
- **`retro` is read-only but for its report.** It adds no write, subprocess or git call. The rule reads the `_uses()` counter already built.
- **`factory.py` is read as text, never run.** `_callers()` reads only skill markdown, and the factory's commands still come from `COMMAND_RE`.
- **Modules loaded by path.** `retro.py` stays bound to `sdlc.py`'s globals, and nothing new is imported.
- **Metrics trailers are a contract** (`scripts/metrics.py`'s docstring). This change only reads them.
- **The scripts run on Windows.** There is no new subprocess or write. The side-file key is built from `Path.name`, never a path string.
- **Review: "A doc's claim the change made false."**
  - `docs/REFERENCE.md`'s `surface` paragraph (lines about `unused`/`unmeasured` and the supervisor) is updated under R9.
  - `_states()`' and `_retire()`'s docstrings and the `SKILL_RUNS` comment are updated in the same diff.
  - AGENTS.md's *Retrospectives* sentence stays true as written.
- **`defaults/` and `guide/` are untouched**, so no `sdlc.py record` run is owed.

No invariant needs to change.

## Alternatives rejected

- **Read the supervisor's and main-checkout sessions too** (the seed's first option). `retro` reads `Close` trailers, not transcripts. `metrics._supervised()` deliberately keeps of the supervisor only what names a change, and a main-checkout call made before a change exists has no change to be attributed to. This would redefine the metrics contract to make a count the retire list doesn't need.
- **Give `/sdlc:intent` and `/sdlc:spec` a where of their own** (the intent's per-skill option).
  - `/sdlc:intent`'s single run is recorded or not according to the person's answer. Classing it `outside` would make its by-hand runs, and the skill itself, `unmeasured`.
  - `/sdlc:spec` runs inside a change, and calling it anything else would be false.
- **Mark individual call sites in the skills' text** (a comment or tag a parser reads). This would add a convention to every skill, a parser and a test. The caller-ran rule covers every case found, and the one site that never records (`batch.md`) is a whole file.
- **Read a command with one recorded and one unrecorded caller as never `unused`** (the intent's first option for its second question). This would hide a command whose recorded caller ran and never called it, against the intent's Outcome 3. It would also empty most of the command half of the retire list.
- **Treat a tools-only window as `unused`, as today.** That would keep counting old windows as evidence for an item even though they can't show whether a caller ran, which the surface's rule forbids.
- **Keep a list of the five names off the retire list.** The intent's Constraints forbid this, and it would go stale with the next skill edit.

## Verification

Run with no person present:

```bash
uv run --group dev pytest tests/test_surface.py -q     # R1–R9: every test passes, the new ones included
./check.sh                                             # R10: ruff, format, the full pytest run, plugin validate; exits 0
```

A healthy run shows `test_surface.py` all passed. `check.sh` ends with no failures and `claude plugin validate --strict` reports the plugin valid.

For the person, on this repo's real history: `uv run --quiet --script scripts/sdlc.py retro` (read-only JSON). Read `surface.retire.items`:
- `sdlc.py:groups` and `factory.py:write-spec` are absent.
- `sdlc.py:mark-spec` is absent unless `/sdlc:spec` ran, recorded, in each counted window.
- `sdlc.py:lookup` is absent unless `/sdlc:spec` or a by-hand `/sdlc:intent` ran recorded in three measured windows.
- `sdlc:spec`, `sdlc-factory:spec`, `sdlc.py:findings` and `sdlc.py:next` remain if still unused.

In `surface.items`, each of the five carries its `state` and, when `unmeasured`, its `why`. `surface.share.commands` may rise, because idle commands leave the denominator. That is the intended change in what counts as unused, not in the formula.

