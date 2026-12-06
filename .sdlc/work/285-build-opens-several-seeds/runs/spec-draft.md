---
id: 285
slug: build-opens-several-seeds
kind: spec
created: 2026-12-05
updated: 2026-12-05
---

# 285 — Build opens several seeds as one change, and runs worktree_setup after its yes · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none.

Each test named below is in `tests/test_factory_seed.py` (the intent's `tests/test_seed*.py`; that is the file's real name) unless another file is named.

R1. `factory.py seed <id> [<id> …]` takes one or more register ids as one group. A repeated id counts once, and the order given is kept. The first id is the group's **lead** and names the folder, `.sdlc/reports/seeds/<lead>/`. `entry.md` holds every entry's text in the order given. Besides the keys it gives today, `seed` gives:
- `ids`: the group
- `entries`: each entry's `id`, `kind`, `title`, `closes` and `origin`
- `idea`: the idea and bug ids, in order
- `fixes`: the bug ids
- `nits`: the nit ids
- `closes`: every entry's `Issue:` numbers together, in order, with no repeats
- `origin`: `host` when any entry says `Origin: host`, else `self`
- `worktree_setup`: the command, or null

For one id, every key it gives today keeps its value. Check: `test_seed_takes_a_group_into_one_folder` (two ideas, then a bug and an idea, then two nits). It fails if `entry.md` lacks an entry, if a field is computed from the lead alone, or if any file outside the folder is written.

R2. `seed` refuses the whole group and writes nothing (no folder and no `.sdlc/reports/.gitignore`) in each of these cases:
- an argument holds `;`. The refusal still points to `/sdlc:intent` and its `yes, for the factory`.
- an id isn't a register id.
- an idea or bug isn't among `sdlc.py status --json`'s open seeds.
- a nit isn't among `sdlc.py nits`'s nits, or one is there with a non-null `building` or `taken_by`.
- an entry's `Issue:` line isn't `#N`.
- another seed folder's `entry.md` already names one of the ids.
- the lead's own folder holds a different group. The refusal names `seed <lead> --discard`.

Check: `test_seed_refuses_each_case_writing_nothing` gains the cases `group-unknown`, `group-taken`, `nit-taken`, `nit-claimed-by-line`, `in-another-folder`, `lead-holds-another-group` and `batch-in-group`. Each one asserts exit 1, an unchanged `_tree()` and an unchanged `_git_state()`.

R3. `sdlc.py nits` gives each nit a `taken_by` key. It names the first open change that takes the nit on a `Nits taken in:` line or a `Retire <id>:` line in its `entries.md` (`_nit_claims()`), else null. `building` is unchanged. Check: `test_nits_names_the_change_that_takes_each_on_its_line` in `tests/test_nits.py`. It fails if a nit named on another change's Approach line reads `taken_by: null`. The existing `test_nits_names_the_change_that_takes_each` still passes as written.

R4. `seed` no longer refuses a repo that sets `commands.worktree_setup`. It gives the command as `worktree_setup` and runs nothing. Check: the `setup` case leaves the refusal parametrize. `test_seed_with_worktree_setup_runs_nothing` uses a setup command that would write a marker file. It asserts exit 0, the command in the output, and no marker file.

R5. `start <lead> --for build` gives `ids`, read from `entry.md`'s headings. Its question changes in two ways:
- It opens every id: `Open <a>, <b> and <c> as Tier <t> change NNN-<slug> …`.
- With `worktree_setup`, it reads `…, in a new worktree and branch off <base>, set up by running `<command>` from the main checkout, …`, with the command as configured and its placeholders unfilled.

Its preview adds a line `Worktree setup: <command>` after the intent's sections. The question for one seed with no setup is unchanged byte for byte. Check: `test_seed_question_names_every_id_and_the_setup`, and `test_seed_question_offers_two_to_four_answers` run on a group with setup. The existing `test_seed_question_names_tier_serving_origin_issue_and_spend` still passes unchanged.

R6. `shown` records `ids` and `setup` (the command shown, or null) beside its hashes. Before `opened` exists, `open-seed` refuses without running `new` in either case:
- the config's current `worktree_setup` differs from `shown`'s
- `entry.md`'s ids differ from `shown`'s

Check: `test_open_seed_refuses_a_setup_or_group_changed_since_shown`. It fails if `new` runs or `opened` appears.

R7. `start` refuses, writing no `shown`, while a nit in the group is missing from the drafts' `Nits taken in:` line: the draft intent's `## Approach` for a Tier 1, the spec draft's `## Requirements` for a Tier 2. It reads the line with `taken_lines()` and `_section()`, each id matched whole, and the refusal names the missing ids. Check: `test_seed_start_refuses_a_nit_not_taken_in`, for each tier. It fails if an id in prose alone, or a near id (`…-1` against `…-11`), passes.

R8. `open-seed` writes the change's `intent.md` with these lines:
- `idea:`: the group's ideas and bugs, bare for one (`idea: <id>`, as today) and a list for several (`idea: [<a>, <b>]`). With none, it stays as `new` wrote it.
- `fixes:`: every bug, as a list.
- `closes:`: R1's numbers together.
- `origin:`: `host` when any entry is `host`.

A nit goes on neither `idea:` nor `fixes:`. Check: `test_open_seed_writes_a_group_on_idea_fixes_and_closes` covers two ideas, a bug with an idea, and a group of nits alone. It reads the lines with `frontmatter_list()`-style text, never YAML.

R9. Before `new`, `open-seed` checks that every id is still open: each idea and bug against `status --json`'s items, and each nit against `sdlc.py nits` (`building` and `taken_by` null). It runs `nits` only when the group has a nit. If one id isn't open, it refuses the whole group, runs no `new`, and keeps the folder. Check: `test_open_seed_refuses_a_group_member_taken_since_shown`. The existing `test_open_seed_refuses_a_seed_taken_since_shown` still asserts `ran == ["status"]`.

R10. With `worktree_setup` shown, `open-seed` runs it once, right after `opened` is written and the worktree is found:
- It runs from the main checkout, through `_sh()`, with `{worktree}` and `{main}` filled by `_fill()`.
- It writes `setup` in the seed folder before the run starts, so a rerun never runs it again.
- It reports `setup` (`command`, `exit`, the output's last 300 characters) and `setup_ok`.

A non-zero exit, a timeout (`SETUP_TIMEOUT`) or an `OSError` is reported and never stops the opening. `seed`, `agent <lead> --task spec`, `start` and `seed --discard` never run it. Check: `test_worktree_setup_runs_once_after_new_and_never_before_the_yes` uses a command that appends a line to a marker file. The marker is absent after `seed`, the spec and `start`, and holds one line after `open-seed` and after a rerun stopped past `new`. `test_a_failed_worktree_setup_is_reported_not_a_stop` checks that a failing command still leaves the change opened, its intent written and the folder removed.

R11. `open-seed` refuses and runs nothing while `autopilot_running()` is true. Check: `test_open_seed_refuses_under_autopilot`, with autopilot's run lock held and its marker set.

R12. `seed --discard` takes the lead id alone and removes that group's folder and nothing else. With more than one id it refuses and writes nothing. Check: `test_discard_removes_only_the_seed_folder` gains a group case and a two-id refusal.

R13. The build skill takes several ids:
- `argument-hint` names "one or more register ids".
- The description says a seed group opens as one change.
- S1 runs `seed <id> [<id> …]`. Its line saying `worktree_setup` is refused goes.
- S2 drafts one Problem covering every entry, with `idea:`, `fixes:` and `closes:` from `seed`'s fields. A Tier 1 gets a `Nits taken in:` line in its Approach holding `nits`. A Tier 2's Problem names each nit id.
- S4's `start` and `open-seed` take the lead id.
- Step 3 shows `open-seed`'s `setup` result, as `/sdlc:intent`'s Step 5 does.

Check: `test_build_skill_opens_a_group_and_reports_its_setup`. It asserts the argument-hint's wording, `Nits taken in:` in the seed section, and `worktree_setup` named only after the WAIT heading. The existing `test_build_skill_opens_a_seed_behind_its_one_wait` still passes, with one WAIT heading.

R14. The docs say what the code now does:
- `AGENTS.md`'s factory paragraph names `open-seed`'s run of `commands.worktree_setup` as a host command the factory runs, after build's yes alone.
- Its *Writes before a WAIT* names `/sdlc-factory:build <register id> …`.
- `plugins/factory/README.md` drops "or a repo that names a `commands.worktree_setup`" and says a group of ids opens as one change.
- `docs/REFERENCE.md`'s `worktree_setup` comment says it also runs after `/sdlc-factory:build` opens a seed.

Check: `test_seed_commands_are_documented` gains these assertions: `worktree_setup` and `open-seed` in AGENTS.md's factory paragraph, and the README no longer pairing `worktree_setup` with "goes through".

R15. `./check.sh` passes: ruff, format, pytest and `claude plugin validate --strict`.

## Design

**One group, one folder, named by its lead.** `seed`, `agent --task spec`, `start`, `open-seed` and `seed --discard` already take one id (`arg("id")`). The group therefore lives in the lead's folder, and every command after `seed` takes the lead alone, so their CLI shapes and the skill's `Bash(...)` rules stay as they are (`seed *` already covers more arguments). The group is recorded once, in `entry.md`. `seed` writes each entry's `entry_text()` in order, joined by a blank line. A new `seed_entries(text)` splits the file by `ENTRY_RE` headings into `(id, text)` pairs, and `entry_fields()` runs per entry. `start` and `open-seed` read the ids from there, so there is no second list to drift.

**`cmd_seed()`** takes `ids: list[str]`:
1. Dedupe, keeping order.
2. Refuse any argument holding `;` (the existing wording, with `/sdlc:intent` named), then any id that fails `ENTRY_ID_RE`.
3. Run `_location_refusals()` and read `config` as today. The `worktree_setup` refusal goes, and the command is returned as `worktree_setup`.
4. Sort the ids by kind using the register (`ENTRY_TAG_RE`). Ideas and bugs are checked against `_seed_items()` as today. Nits are checked against a new `_seed_nits(main)`, which runs `sdlc.py nits` through `_sdlc()` (R3) and accepts a nit only when it is listed with `building` and `taken_by` both null. An `Issue:` line that isn't `#N` refuses, per entry.
5. Scan every other folder under `SEEDS` for an `entry.md` naming any of the ids. A hit refuses and names that folder's lead and its `--discard`. The lead's own folder is fine only when its ids equal the group (a rerun of the same `seed`).
6. With no refusals, write `entry.md` and return the R1 fields.

**Why `taken_by` in core.** A nit is claimed in two ways. `idea:` and `fixes:` claims are already `building` (`_open_claims()`). A `Nits taken in:` line or a held `Retire` line is `_nit_claims()`, which `nits` doesn't report today. The factory never imports `sdlc.py` and can't walk change folders (`change_dirs()` is core's), so `_nits_report()` adds `taken_by` from `_nit_claims(home, [ids])`. The field is additive: `building`, preflight's use and intent's offer are unchanged.

**`cmd_seed_start()`** reads `ids` from `seed_entries()` and refuses when `entry.md` is missing. R7's check reads the nits among those ids, the same way `named_nits()` does: `taken_lines(_section(text, heading))` over the draft `intent.md`'s `## Approach` (Tier 1) or `runs/spec-draft.md`'s `## Requirements` (Tier 2), with whole-id matching. `seed_question()` gains `ids` and `setup` arguments:
- `Open <ids, via _listed()> as Tier …`
- `, set up by running `<setup>` from the main checkout` after `branch off <base>` when `setup` is set

Everything else is unchanged, so the single-seed form is byte for byte today's. `seed_preview()` adds `Worktree setup: <command>` before `build_preview()`'s run. `shown` becomes `{"intent", "spec", "ids", "setup"}`.

**`cmd_open_seed()`** runs these steps in order, each safe to repeat:
1. Refuse when `autopilot_running(main)` is true (R11).
2. Before `opened` exists: `_shown_refusals()` adds the R6 checks (ids from `entry.md` against `shown["ids"]`, and the current `sdlc.py config` `commands.worktree_setup` against `shown["setup"]`). Then the R9 open-check: `status --json` always, `nits` only with nits in the group.
3. Run `new` and write `opened`, as today.
4. Find the worktree, as today.
5. Setup: when `shown["setup"]` is set and `<folder>/setup` doesn't exist, write `setup` (the command), then `_run_setup(main, command, tree)`. On a rerun with `setup` present, report `{"command", "skipped": "ran before this rerun"}`.
6. Write the intent with R8's values. `values["idea"]` is the ideas and bugs, bare for one and `[a, b]` for several, left out with none. `fixes` lists the bugs, `closes` merges R1's numbers, and `origin` is `host` when any entry is. `seeded_intent()` already sets or adds each line in place and never round-trips YAML.
7. Spec, moves, `record_closes()`, `sync` and `rmtree`, unchanged.

**`_run_setup(main, command, tree)`** is new, beside `_run_check()` and apart from it. It runs `subprocess.run(_sh(_fill(command, worktree=tree.as_posix(), main=main.as_posix())), cwd=main, capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL, timeout=SETUP_TIMEOUT)` and returns `{"command", "exit", "output"}`. `OSError` and `TimeoutExpired` become `exit: null` with the reason. The placeholders are filled as written, unquoted. That matches `/sdlc:intent`'s Step 5 and `_fill()`'s use for `[ui]`, so one config means the same thing to both paths. Its environment is the process's own. `take_markers()` has already removed the loops' markers, so a host command never inherits `AUTOPILOT_RUN_ENV` or `TRAIN_RUN_ENV`.

**`seed --discard`** with `len(ids) > 1` refuses. With the lead, it removes that folder (the whole group's), and an `opened` folder still refuses, as today.

**The skill.** The edits are listed in R13. The supervisor drafts the group's intent as `/sdlc:intent <id> <id>` does: one Problem covering every entry. A Tier 2's Problem names its nit ids, so the spec-writer's own rule ("take in only the nits the intent names") puts them on its Requirements line, and R7 refuses a draft that dropped one. Step 3 shows `setup` the way intent's Step 5 reports its setup: a failure is shown with its exit and output, and the run carries on.

**Edge cases.**
- `seed A B` after `seed A` left a one-id folder: refused, naming `seed A --discard`.
- `seed B A` while folder `A` holds `[A]`: refused, since A is named elsewhere.
- Another change takes B between `start` and the yes: `open-seed` refuses at step 2, and the folder stays for a `--discard`.
- A stop between `new` and setup: the rerun runs setup, because `setup` was never written.
- A stop during setup: the rerun skips it and says so.
- A group of nits alone: `idea:` stays empty, the Approach or spec carries the ids, and ship retires them by that line, as for any change.

**Boundaries.**
- *Always:* nothing exists before the yes but the lead's seed folder, and `worktree_setup` runs only in `open-seed`, once.
- *Ask first:* any widening of what a seed's yes runs beyond the command its question names.
- *Never:* run setup from `seed`, `start`, the spec-writer, an agent or autopilot; edit the register; accept a `;` batch; or open part of a group.

## Contracts touched

- **The factory runs a host's command only in `_run_check()`** (AGENTS.md, the factory paragraph: "`factory.py gate` and `check`, through one function (`_run_check()`), the only places it runs a host's command"). **This change moves that contract, and it is a policy edit for the person to approve, not a side effect.** `open-seed` becomes a third place, through `_run_setup()`, which runs the base branch's `commands.worktree_setup` after build's yes and only then, named in that yes's question. The paragraph is rewritten in the same change (R14). It is kept out of `_run_check()` so the gate's slots, `SDLC_CPUS` share and `GATE_TIMEOUT` stay the gate's alone.
- **Writes before a WAIT** (AGENTS.md): the seed path writes only `.sdlc/reports/seeds/<id>/` before the yes. That still holds: `seed` writes `entry.md` (now several entries), and `start` writes `shown` (now with ids and setup). Neither runs a host command. The paragraph's `/sdlc-factory:build <register id>` becomes "one or more register ids".
- **Build's WAIT** (`tests/test_skills.py`): one `WAIT` heading, the question worded by the script and asked literally, 2–4 answers, and the preview from `start`. Unchanged, since the group and setup clauses are inside `seed_question()` and `seed_preview()`. Checked by R5 and R13.
- **Narrow `allowed-tools`:** the skill runs no new command. `seed *` and `open-seed *` already cover more arguments, and setup runs inside the script, so there is no `Bash(...)` rule for an arbitrary host command.
- **`factory.py` never imports `sdlc.py`:** nits are read through `sdlc.py nits` (`_sdlc()`), and the claim logic stays in core (R3).
- **Frontmatter read and written as text:** `seeded_intent()` edits lines in place, and lists are written `[a, b]`, as intent writes them.
- **Ids are matched whole:** register ids by `ENTRY_ID_RE` and `ENTRY_RE`, nit ids by the `(?<![\w-])…(?![\w-])` match `named_nits()` uses, never by prefix.
- **The scripts run on Windows:** `_run_setup()` uses `_sh()`, `encoding="utf-8"`, `errors="replace"`, no `shell=True`, and paths `as_posix()`. Every `write_text` passes `newline="\n"`. The pure tests (`seed_question`, `seed_entries`, R7's reading) are marked `portable`.
- **Autopilot's markers:** `open-seed` refuses under `autopilot_running()`. No skill but autopilot's names `--by autopilot`, and nothing here adds one.
- **The register is never edited by the seed path**, and an entry never rides on a change's branch: unchanged.
- **Nothing about a project:** test data stays the file's neutral `keep-drafts` register.

## Alternatives rejected

- **Folder named by the joined ids, or a hash of the set.** Joined ids make a long path and a fragile argument for every later command. A hash is unreadable in `/sdlc:status` and to the person. The lead id keeps every command's one-id shape, and the group is recorded in `entry.md`.
- **Every later command taking the whole group again.** That gives two lists to keep equal, and each command must refuse a mismatch. One record (`entry.md`), hashed into `shown` through `ids`, does it once.
- **Running setup from the skill's bash, as `/sdlc:intent` does.** A `Bash(...)` rule can't cover an arbitrary host command precisely. The once-only marker is also branching, which belongs in the script.
- **Running setup through `_run_check()`.** It would take a gate slot and the gate's CPU share and timeout, which are the gate's contract.
- **Shell-quoting `{worktree}` and `{main}`.** `/sdlc:intent` and `[ui]` substitute the paths as written, and one config must mean the same thing on both paths.
- **Extending `building` to cover a `Nits taken in:` claim.** Preflight reads `building` for the change's own nits, and 100 R4 defines it by `idea:`. An additive `taken_by` changes no reader.
- **Copying `_nit_claims()` into `factory.py`.** It would have to walk change folders, which only core's `change_dirs()` may do.
- **Refusing a mixed group (ideas, bugs and nits together).** `/sdlc:intent <id> <id>` takes any kinds, each on its own line, and build should open what intent opens.
- **Refusing a draft that takes a nit outside the group.** For a single seed that is the spec-writer's own rule today, and refusing it would change that behaviour. R7 refuses only a nit the person asked for and the draft dropped.
- **Stopping the opening on a failed setup.** `new` has already made the change, and `/sdlc:intent` reports a failed setup and goes on. A stop would leave an opened change with no run and no clear next step.

## Verification

```bash
./check.sh
uv run --group dev pytest -q tests/test_factory_seed.py tests/test_nits.py tests/test_skills.py
uv run --group dev pytest -q -m portable tests/test_factory_seed.py
uv run --scripts scripts/sdlc.py drift   # nothing: no defaults/ or guide/ edit
```

Healthy output: `check.sh` ends green with ruff clean, format clean, every test passing and `claude plugin validate --strict` passing. The seed tests include each new R-named test. `drift` reports nothing.

The person's checks, which nothing here runs unattended:
- In a scratch host with a `[commands] worktree_setup` that writes a marker, run `/sdlc-factory:build <idea> <idea>` for a Tier 2. This is a paid spec-writer run. Healthy: one question naming both ids and the setup command, nothing in git before the yes, and after the yes one change with `idea: [<a>, <b>]`, the marker written once, and the run started.
- Run `/sdlc-factory:build <nit> <nit>` for a Tier 1 there. Healthy: the Approach carries `Nits taken in: <a>, <b>`, and ship later retires both.
- If the build skill has a case under `evals/`, run `sdlc.py run-cases` for it. That is a paid run, the person's alone.

