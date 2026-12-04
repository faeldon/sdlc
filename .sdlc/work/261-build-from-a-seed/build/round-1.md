`/sdlc-factory:build` now takes a register id as well as a change number, and opens and builds the seed behind one question. The work is built and left uncommitted.

I reran the wide test run on its own, unpiped: all 1471 tests pass, and the 32 new tests pass with the suite-shape check. In my one full gate run, the only failure was an unused `capsys` argument in one of my new tests; I removed it. I haven't rerun the whole suite since; the factory's gate runs it next.

## What a person now gets

1. `seed <id>` makes a private draft folder at `.sdlc/reports/seeds/<id>/`, which git ignores.
2. The supervisor drafts the intent into that folder.
3. For a Tier 2, the spec-writer drafts the spec there, running in the main checkout.
4. `start <id> --for build` asks the one question, showing the intent, the spec and the run.
5. After the yes, `open-seed` creates the change through `sdlc.py new`, writes the intent and spec exactly as shown with the number filled in, and removes the draft folder.

Before the yes there is no branch, worktree, GitHub issue, commit or change number, and the register is not edited. Building an existing change by number works as before.

## Slices built
1. **`seed` and `seed --discard`** (R1, R2, R12): writes the entry into the folder and returns the fields the intent is drafted from. It refuses, writing nothing:
   - an id that isn't an open seed, or a batch;
   - an `Issue:` line that isn't `#N`;
   - anywhere but the main checkout on the base branch;
   - a repo whose `.sdlc/work/` is ignored, or that sets `commands.worktree_setup`.

   `--discard` refuses once the change has been opened.
2. **The seed's spec-writer** (R3): `agent <id> --task spec`, with a new `## seed` part in the spec prompt (plus its recorded copy for the prompt test). It writes the spec template with `NNN` kept, and `--revise` and `--recheck` resume the same session.
3. **`start` for a seed** (R4, R5): I moved the run clauses out of `build_question()` into `run_clauses()` without changing them, so the seed question can share them. `seed_question()` and `seed_preview()` word the question and its preview. The only file `start` writes is `shown`, the hashes of the drafts it displayed.
4. **`open-seed`** (R7–R11):
   - It refuses if a draft no longer matches `shown`, or if the seed is no longer open.
   - It runs `new`, then writes `opened` straight away, so a rerun never runs `new` twice.
   - It writes the intent: the draft's body byte for byte, `id:` left as `new` wrote it, no `opened_by:` line.
   - For a Tier 2 it moves the spec draft into the change with the scaffold's frontmatter and the number.
   - It moves the spec-writer's records and `decisions.md` into the change, records `closes:`, runs `sync`, and removes the seed folder last.
5. **Skill and docs** (R14, R16): the build skill gets a seed section before the question and `open-seed` after it. The factory README, `docs/PROCESS.md` and the module docstring describe the new commands. AGENTS.md's *Writes before a WAIT* goes from six to seven exceptions; approving the spec approved that edit.

## Tests added (`tests/test_factory_seed.py`, 32)
Every test the spec names, R1–R16, plus three of my own:
- `test_seeded_intent_sets_lines_in_place_and_keeps_the_body`
- `test_agent_takes_a_seed_only_for_the_spec` and `test_start_routes_a_seed_to_its_form`
- `test_seed_copies_are_autopilots`, which pins the copied regexes and `entry_text` to autopilot's versions

R6 runs against a host numbered by GitHub issues, using the fake `gh`: there are no `gh` calls before the yes, and `open-seed` opens the issue. The new test file's first run of each slice failed as expected, before the code existed.

## Where the build differs from `plan.md`
These are now written in its *Where the build departed* section:
- The skill's seed section sits after Step 1 rather than before Step 0. An existing test requires `fresh` to come before the skill's first `--task spec`.
- `opened` keeps the issue URL on a second line, so a rerun can still report the issue.

Nothing was added to `notes.md`.

- DECISION: [default] Have the seed question say the yes starts a build, by adding `, and run the factory on it: the builder plans and builds it` before the run clauses. Going ahead with it unless told otherwise.
  - OPTION: add the clause — the question says a build starts; it is one clause more than R4 lists
  - OPTION: R4's clauses only — matches the spec word for word; nothing in the question says a build starts
  - WHY: the yes starts the builder, and `build_question()` says so in its own opening
- DECISION: [default] Let `seed` write `.sdlc/reports/.gitignore` on a host's first use. It's the one file outside the seed folder, and the R1 test allows it by name. Going ahead with it unless told otherwise.
  - OPTION: keep `_reports()`'s `.gitignore` — the spec's own assumption names it; it's the same file autopilot and shots write
  - OPTION: a `.gitignore` inside each seed folder — R1 holds literally; a second way of ignoring the reports folder
  - WHY: the spec's assumptions say `_reports()` writes it

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_suite_shape.py tests/test_factory_seed.py
$ uv run --group dev pytest -q -n 8 tests/test_factory_seed.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_factory_gate.py tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_factory_docs.py tests/test_factory_ui.py tests/test_factory_park.py tests/test_autopilot.py tests/test_skills.py tests/test_prompts.py tests/test_windows.py tests/test_modules.py tests/test_registry.py tests/test_feature_map.py tests/test_nothing_local.py
$ uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_seed.py tests/test_prompts.py
$ uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory_seed.py tests/test_prompts.py
