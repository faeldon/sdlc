---
id: 507
slug: docs-point-at-the-code
kind: spec
created: 2026-12-21
updated: 2026-12-21
---

# 507 — The docs point at the code's lists and rules instead of restating them · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-20-40

1. R1. `AGENTS.md`'s map stays a map. Under `## Architecture`, up to `## Invariants the tests enforce`, no block between blank lines runs past 30 lines, and the section as a whole runs to at most 400 lines. A new test, `test_agents_md_architecture_stays_a_map` in `tests/test_feature_map.py`, beside `test_agents_md_fits_100_columns`, fails on today's file: the factory paragraph is 195 lines and the section about 500. The test's failure names the longest block's lead and its line count.
2. R2. The factory's part of the map is at most two paragraphs: **The factory: `plugins/factory/`** and **Autopilot**. Together they keep the boundaries the Design lists, and each names where its detail lives. `AGENTS.md` names every module in `plugins/factory/scripts/*.py`, and the factory README's `## Mechanism` names each one too, with its docstring as its rules. A new test, `test_the_docs_name_every_factory_module` in `tests/test_modules.py`, globs the folder, so a new module fails it until both docs name it. It fails today on `run_state.py`, which neither doc names.
3. R3. No rule is lost. The section `## Every name the factory paragraph held is still said` in the change's `checks.md` reads the factory paragraph as it stands on the base branch (`git show "$(git merge-base HEAD main):AGENTS.md"`) and takes every span in backticks. With whitespace squeezed, each span must be found in one of these places:
   - the new `AGENTS.md`;
   - `plugins/factory/README.md`, or a `docs/*.md` file;
   - any module or function docstring in `scripts/*.py`, `scripts/trackers/*.py` or `plugins/factory/scripts/*.py`;
   - for a `name()` span, a function of that name that has a docstring of its own.

   The check exits 1 and names each span it can't find.
4. R4. What `sdlc` reads and writes of the factory's files gets a section of its own: `### What sdlc reads and writes of the factory's`, under the factory README's `## Mechanism`. The list that now sits in the factory paragraph moves there whole, and the paragraph keeps one sentence that names that heading. `test_agents_md_names_every_state_write_and_factory_read` splits in two:
   - `test_agents_md_names_every_state_write` keeps its half about the *Updates* paragraph, unchanged.
   - `test_the_readme_names_cores_reads_of_the_factory` requires the new section to name `AUTOPILOT_STATE`, `AUTOPILOT_RUN_LOCK`, `.sdlc/reports/autopilot/`, `TRAIN_STATE`, `TRAIN_LOG`, `SUPERVISOR_LEDGER`, `CLAUDE_SEEN`, `HOLD_NAME`, `MACHINE_READING`, `BUSY_GLOB`, `runs/owed.md`, `.sdlc/reports/seeds/`, `.sdlc/reports/shots/`, `_vouch()`, `_note_cause()` and `_take_hold()`. It also requires the factory paragraph in `AGENTS.md` to name the heading.
5. R5. Each existing test that pinned a phrase in `AGENTS.md`'s factory paragraph pins it where that text now lives. Where the text stays a boundary of the map, the pin stays on `AGENTS.md`. No such test is deleted, and none is weakened into a check that something is absent. The section `## The pins on the map still exist` in `checks.md` greps `tests/` for `def <name>(` for each of these, and exits 1 naming any that is missing:
   - `test_seed_commands_are_documented`
   - `test_no_doc_says_any_default_escalates`
   - `test_land_runs_the_train_unattended`
   - `test_the_docs_name_the_landing_probe`
   - `test_the_docs_point_to_the_evidence_module`
   - `test_the_docs_point_to_the_parking_module`
   - `test_the_docs_point_to_the_holding_module`
   - `test_the_docs_point_to_the_machine_pool_module`
   - `test_agents_md_names_every_state_write`
   - `test_the_readme_names_cores_reads_of_the_factory`
6. R6. The policy and its import are untouched. The section `## The invariants and the import are unchanged` in `checks.md` compares two things with the base branch's copies, byte for byte: the text of `AGENTS.md` from `## Invariants the tests enforce` to the end of the file, and `.claude/CLAUDE.md`. It exits 1 on any difference.
7. R7. `docs/REFERENCE.md`'s paragraph on splitting `ready_wait` names `wait_<cause>` for each cause in `metrics.READY_CAUSES`, and no other `wait_` field. Its paragraph on splitting `idle` names `idle_<cause>` for each cause in `metrics.IDLE_CAUSES`, and no other `idle_` field. The phrases "the five fields every split has had" and "the five every idle split has had" become the fields themselves, listed and pinned to `retro.READY_SPLIT` and `retro.IDLE_SPLIT`. The new test is `test_reference_names_every_wait_and_idle_cause` in `tests/test_metrics.py`. Its split half fails today, because those paragraphs give a count, not a list.
8. R8. `docs/REFERENCE.md` names three of `metrics.py`'s lists in their order, each pinned to its constant:
   - the steps of the `Sdlc-Use` line, `metrics.USE_STEPS`;
   - the kinds of `gate=` on `Sdlc-Landed`, `metrics.LANDED_GATES`;
   - the parts of the `Sdlc-Lead` line between `lead=` and `source=`, `metrics.LEAD_PARTS`.

   The new test is `test_reference_lists_the_use_steps_gate_kinds_and_lead_parts` in `tests/test_metrics.py`. Each of its three asserts reads one paragraph, which the test finds by a phrase that heads it, and fails when the doc's list and the constant differ.
9. R9. The factory README's tree under `## What it leaves in the change's folder` names every record path `run_records.py` defines inside a change's folder: each top-level constant whose value is a `Path` whose first part is `runs` or `build`. The new test is `test_the_readme_names_every_run_record` in `tests/test_factory_docs.py`. It fails today for each such constant the tree leaves out, and the builder adds a line to the tree for each one.
10. R10. A doc that names a constant spells it as the code does. In `AGENTS.md`, `docs/REFERENCE.md` and `plugins/factory/README.md`, take every span in backticks that is an upper-case name with an underscore, with an optional `module.` prefix, such as `READY_CAUSES` or `metrics.READY_CAUSES`. Each one appears, as a whole word, in the text of a file under `scripts/` or `plugins/factory/scripts/`. The new test is `test_docs_spell_each_constant_as_the_code_does` in `tests/test_feature_map.py`. Its exceptions sit in one dict, each with why, and the dict holds no name that the scripts do spell.
11. R11. Nit 2026-12-20-40: no test's prose calls a moved name a copy.
    - No `tests/*.py` file (`tests/fixtures/` left as recorded) holds `core's copy`, `core's copies`, `the board's copy` or `board's pinned copy`.
    - Each line that said one now names what holds the name: `run_records.py`, the one reader, or, for a copy that is still a copy, the script that holds it (for example `sdlc.py`'s `key_line()`).
    - `tests/test_board.py`'s module docstring says the board reads a run's files through `run_records.py`.

    The section `## No test calls a moved name a copy` in `checks.md` runs `grep -rnE` over `tests/*.py` for those four phrases and expects nothing. It also checks that `run_records.py` appears in the first five lines of `tests/test_board.py`.
12. R12. Nothing in the code changes. The section `## Only docstrings change in the scripts` in `checks.md` covers every `.py` file the diff changes outside `tests/`. It parses each one on the base branch and on the branch, removes the docstrings, and compares the two ASTs (`ast.dump`). It exits 1 naming any file whose code differs.

## Design

**First, take stock.** Before cutting anything, the builder lists every test that reads `AGENTS.md`. The ones that read its text are: `tests/test_modules.py` (lines 584, 883, 940, 1010, 1074 and 2694), `tests/test_factory_seed.py::test_seed_commands_are_documented`, `tests/test_factory_docs.py` (`test_agents_md_names_every_core_agent`, `test_the_docs_name_the_landing_probe`), `tests/test_skills.py` (`test_land_runs_the_train_unattended`, `test_no_doc_says_any_default_escalates`), `tests/test_host_cases.py::test_the_docs_name_a_hosts_cases`, and `tests/test_feature_map.py` (`PROSE`, the 100-column test). Of these, only the ones that read the factory paragraph or rely on what it says move. The tests on *Modules loaded by path*, *The skills' cases*, *Ship* and *Updates* keep reading paragraphs this change doesn't cut.

**What stays in the map.** The rules no one function shows, each with a pointer to where its detail lives.

**The factory: `plugins/factory/`** keeps these rules:
- The factory is optional, and `sdlc` never loads it (`test_sdlc_loads_nothing_from_plugins`, `factory_enabled()`).
- `factory.py` never imports `sdlc.py`. What core reads and writes of its files is listed in the README's new section (R4), and each side's copies of the other's parsing are pinned.
- A run's records are read in `run_records.py` alone, loaded by both scripts. The factory finds it through `sdlc_path()`, so every command needs the `sdlc` of its own version beside it.
- Agents that judge have no Write. Only the builder and the resolver edit, and no agent commits. No agent but the builder runs `checks.md` (`test_no_agent_but_the_builder_runs_checks`).
- `factory.py agent` is the one place the factory runs `claude`. `_run_check()` is the one place it runs a host's command, but for three: `open-seed`'s `worktree_setup`, `shots`' `[ui]` commands, and `land-check`'s `[land] probe`. Every child gets `child_env()`, built on `host_env()`, and every git call gets `git_env()`.
- `landing.py` is the one place the factory commits, through `sdlc`'s own `ship` and `close`, so a deploy only runs through `close`. `train.py` commits nothing.
- No agent edits an approved spec: `move` and `amend` are the only edits, each a fixed one. `tell` and `instruct` are the person's writes, and both are refused inside an agent's session.
- A gate, build or accept record counts as a verdict only while the records ledger vouches for it.
- The landing's WAIT approves itself only when no change carries a risk signal, and records it as `by=auto`.
- Every heavy step holds slots from `[machine] slots`, on locks in the git common dir, never `sdlc.lock`.
- The factory has one hook.
- Each module is named with "its docstring is its rules": `landing.py`, `train.py`, `patch_round.py`, `autopilot.py`, `evidence.py`, `parking.py`, `holding.py`, `machine_pool.py` and `run_state.py`.
- `STEPS` and the README's table bound every step.

**Autopilot** keeps these rules:
- Its one WAIT approves a bounded run in which changes are built unseen.
- `--by autopilot` is refused to every process but the loop's own children (`test_only_autopilot_names_by_autopilot`). That is a guard against inheriting the marker by accident, not a boundary.
- Its calls are always its own: `by=autopilot`, `DECIDED_AUTOPILOT` and `opened_by: autopilot`, never folded into the person's or `auto`.
- What it never does, and what it holds: the paths `[autopilot] guards` names, and the running plugin's own code.
- Its budgets are fixed at `--begin`.
- Its detail is in `autopilot.py`'s docstring and the README's *Autopilot*.

**Where each cut part goes.** Each part goes where its subject's detail already lives, so most of the cut removes duplicates:

| Cut from the factory paragraph | Lands in |
|---|---|
| core's reads and writes of the factory's files (the long list after "`sdlc` only reads") | README *Mechanism*, new `### What sdlc reads and writes of the factory's` (R4) |
| what `verdicts` reads | `run_state.py`'s docstring, which already says it |
| the train's steps, stacking, bisecting, ejecting, `--run`'s stops, its run lock, `register_only()`, `reusable_gate()` | `train.py`'s docstring and the README *Mechanism*, which mostly say it already |
| the machine's weights, `command_slots()`, `CLAUDE_CODE_SHELL_PREFIX`, the queue's order | `machine_pool.py`'s docstring and the README *One machine budget* |
| evidence, mend, reask and `hand` | `evidence.py`'s docstring and the README *Rounds that converge* / *The loop's states* |
| `precheck` and `accept` | the README *Mechanism*, which already says it |
| keeping `decision-<n>.md` on a restart | the README *The loop's states*, beside `restart_state()` |
| `fresh`, `upgrade`, the details of `tell` and `instruct`, the compact hook | the README *Mechanism* |
| the park and the hold | `parking.py` and `holding.py`, already there |

A rule the README doesn't yet say in its own words gets a sentence there. The detail never moves into `sdlc.py`'s docstrings, where `tests/test_modules.py` refuses names of records. `factory.py`'s docstring gets nothing new: it already covers what the script writes, and it is long. R3's check is the floor, not the judgment: a name that survives is not proof that its rule did, and the docs review reads the moved prose against the base's.

**The pins.** The tests R1 and R10 add go in `tests/test_feature_map.py`, which already holds the map's 100-column test and `PROSE`. R7 and R8 go in `tests/test_metrics.py`, beside `test_docs_name_the_use_record`, and read the constants off the loaded `metrics` and `retro` modules. R9 goes in `tests/test_factory_docs.py`, beside `test_the_readme_names_every_way`, which uses the same pattern for `WAYS`. Each new test finds its paragraph by a fixed phrase in it, as the existing pins do, so rewrapping the text never fails one.

**Lists in REFERENCE.md and the README stay as lists.** A host reads `docs/REFERENCE.md`, and the factory README, from its installed copy and can't easily read the code. So a list stays written out, and a test pins it to its constant. A count that stands in for a list ("the five fields") becomes the list. The two docs don't start naming constants they don't name today. Where a doc does name one, R10 makes sure it's spelled as the code spells it.

**The nit.** Each line that R11's grep finds is read against the code: is the name it tests still a copy (a definition in `sdlc.py` or `board.py` pinned to one in the factory), or is it now `run_records.py`'s? The line is reworded to say which. Line 3140 of `tests/test_board.py` is an example: it calls `sdlc.run_records.read_land_stop`, so "a pinned copy of the factory's" is stale. `tests/test_gate_queue.py`'s module docstring already names `run_records.py`, so it needs nothing. `tests/fixtures/` holds recorded replies, and stays as recorded.

**Boundaries.**
- *Always:* move rules, never drop them; keep every pointer the map names; keep lines at 100 columns.
- *Ask first:* any edit to *Invariants the tests enforce*, to `.claude/CLAUDE.md`, or to an executable line of any script.
- *Never:* edit `defaults/`, `guide/` or `templates/`; delete a pinning test; cite a path outside the repo, or another project.

## Contracts touched

- **`AGENTS.md` is `docs.policy`.** Its *Invariants the tests enforce* section is the policy every spec and review reads. This change edits only the Architecture map above it, and R6 holds the invariants byte for byte. The map is also what an agent reads as context, so fewer words there means more reading through pointers. The pointers are pinned (R2, and the `test_the_docs_point_to_*` tests), so each one leads somewhere.
- **The map's own rule, "each rule's detail is said once, where the pointer leads".** The change applies it: R1 stops the map regrowing, and R3 checks that nothing went missing.
- **`.claude/CLAUDE.md` stays the one-line `@../AGENTS.md` import**, and `AGENTS.md` stays the file people edit (R6).
- **Nothing about a project or a workspace** (`tests/test_nothing_local.py`). The moved prose cites only this repo's own change numbers, as the map does today, and no path or host name. The suite checks it.
- **Nothing public names the agent.** No text the change moves or adds says an agent wrote anything, and its commits carry only the plugin's `Sdlc-*` trailers.
- **Retired names in prose** (`tests/test_feature_map.py`'s `PROSE`). Moved prose lands only in files `PROSE` already covers.
- **`[review] sensitive`.** If detail moves into the docstrings of `landing.py`, `train.py` or `autopilot.py`, the diff touches sensitive paths and gets the deep review. That's expected, and R12 shows the code itself is unchanged. The pinned copies compare functions with their docstrings dropped (`tests/test_hand_gate.py`, `tests/test_windows.py`), so editing a docstring breaks none of them.
- **The shipped docs' shape and the process docs' answers** (`tests/test_defaults.py`). Not touched: no file in `defaults/`, `templates/`, `guide/` or `.sdlc/` changes, so `sdlc.py record` isn't needed.
- No invariant needs to change.

## Alternatives rejected

- **Splitting `AGENTS.md` into a second map, such as `plugins/factory/AGENTS.md`.** `.claude/CLAUDE.md` imports only the root file, and `sdlc.py context` would list the new file as one more context doc on every factory diff. That adds a document to keep up to date, which is the problem itself.
- **Cutting only the factory paragraph, with no cap.** It would be back in six months: 27 of 117 changes edited the map. A cap per paragraph without a cap on the section would let the factory regrow as six 30-line paragraphs, so R1 has both.
- **Pointing REFERENCE.md at constants instead of listing their members.** A host reading the reference can't readily read `metrics.py`. Keeping the list and pinning it costs one test and keeps the doc readable.
- **Generating the lists into the docs from the code.** That needs a build step for prose people read on GitHub and in an installed copy. A pin fails the gate just as surely, and needs nothing new.
- **The subtraction: deleting the tests that pin `AGENTS.md`'s phrases**, which make text hard to move. Without them, nothing stops a rule being dropped without a word. Moving them to where the detail lives keeps the guarantee and frees the map.
- **Moving the cut detail into `factory.py`'s docstring.** It is already long and covers what the script writes. The README's *Mechanism* already says most of the same, and each module's docstring is already its own rules.
- **A general check that every count word in the docs matches a constant.** Prose counts ("three files", "five steps") mostly count things the code holds no list for, so the check would be noise. Its pins go only where a list exists (R7 to R9).

## Verification

- `./check.sh`: ruff, the format check, the whole suite and `claude plugin validate --strict` all pass. Expect the new tests in `tests/test_feature_map.py`, `tests/test_modules.py`, `tests/test_metrics.py` and `tests/test_factory_docs.py` to be collected and to pass, and none skipped.
- `uv run --group dev pytest -q tests/test_feature_map.py tests/test_modules.py tests/test_metrics.py tests/test_factory_docs.py tests/test_skills.py tests/test_factory_seed.py tests/test_host_cases.py`: every test that pins a doc passes.
- `uv run --quiet --script scripts/sdlc.py accept NNN`: each `checks.md` section (R3, R5, R6, R11, R12) exits 0. To see R3 do its job, take one backticked name out of the moved text and rerun; the section should exit 1 naming it.
- `awk` over `AGENTS.md`, or R1's failure message, shows the section's line count, down from about 500 to 400 or fewer.
- For the person: read the new map once in a fresh session (`claude --plugin-dir .claude/worktrees/NNN-slug`) and say whether it still reads as a map of the boundaries. Read the README's new section once as a host would. No unattended check can judge this.

