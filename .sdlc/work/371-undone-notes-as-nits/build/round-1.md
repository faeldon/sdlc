I built all fourteen requirements. Everything is uncommitted in the worktree. None of my runs covered the whole suite: with one CPU it won't fit in a single command, so the script's gate run is the first full one.

**Slices built**
1. **Reading `→ nit:` (R1, R7).** `UNDONE_RE` now accepts `nit`. A new `NIT_PROPOSAL_WEIGHT_RE` reads the `{theme cost value}` weights and accepts any cost and value, so the landing can say why a bad one isn't filed. `landing.read_nit_proposal()` reads the tail as `("nit", paths, title, theme, cost, value)`. The existing wrapped/backticked seed, dropped and bug tests pass unedited.
2. **Showing it at the landing (R2, R3).**
   - `land_parts()` gives a fileable nit a `nit` dict and the line `filed as a nit, [nit] …`.
   - A nit that can't be filed becomes a seed with `seed: <title> (proposed as a nit, but <why>)`; `landing.nit_unfiled()` gives the reason.
   - `land_shown()` now shows any part's `shown` line.
   - `land_question()` says "filed as nits", "filed as bugs", or "filed as bugs or nits, or dropped", depending on what the batch holds.
3. **Filing on the yes (R4–R6).** `_dispose()` writes the `[nit]` entry with a bare `Raised by: <change>`, takes its id from the same single `next-entry` call, ticks the note `→ nit: <id>` and adds the id to `filed_nits`. It doesn't count against `NIT_CAP`.
4. **Approver prompt (R8).** One sentence added to `approve.md`'s `undone` part. I re-recorded the 13 `approve*.txt` goldens; a word diff shows that sentence is the only change.
5. **The offer (R9–R12).**
   - `offered_nits()` sits beside `_seed_nits()` and calls `sdlc.py nits` only when the texts name a path.
   - `offer_part()` renders the new `spec.md` `nits` part, and leaves it out under autopilot.
   - Both spec prompts use it: `_task_prompt()` on a first draft, leaving out ids the intent's taken line or Problem already names, and `seed_spec_prompt()`, leaving out the group's own ids.
   - `seed`'s output now has `offered_nits`.
6. **Seed question, preview and refusal (R13, R14).**
   - `missing_nits()`'s reading of the taken line is now shared through `drafts_taken()`, and a new `nits_beyond()` uses it.
   - `start` adds `nits_beyond` to its JSON and the clause `, taking in nit(s) … from the register` to its question.
   - A Tier 1's preview now shows the `Nits taken in:` line.
   - `start` refuses a taken-in nit that an open change already claims, and writes nothing.
7. **Docs.** One sentence each in the approver and spec-writer briefs, build S2 (replacing "Take in no nit but the group's"), the land skill, the factory README and REFERENCE.md. Each is checked by a section of `checks.md`, not by the suite.

**Tests added**
- In `tests/test_land.py`:
  - `test_read_proposals_reads_a_nit_in_every_shape` (R1, 5 shapes)
  - `test_a_nit_that_cant_be_filed_is_carried_as_a_seed` (R2, 5 causes)
  - `test_land_check_shows_an_undone_nit_and_the_question_names_it` (R3)
  - `test_land_files_an_undone_nit_that_sdlc_nits_reads` (R4)
  - `test_a_landing_rerun_files_an_undone_nit_once` (R5)
  - `test_an_undone_nit_is_not_counted_against_the_cap` (R6)
- In `tests/test_factory_seed.py`:
  - `test_offered_nits_are_the_open_unclaimed_ones_on_the_named_paths` (R9)
  - `test_seed_spec_prompt_offers_the_nits_on_the_drafts_paths` (R11)
  - `test_seed_offers_the_open_nits_on_the_entries_paths` (R12)
  - `test_seed_question_names_the_nits_taken_in_beyond_the_group` (R13, per tier)
  - `test_seed_start_refuses_taking_in_a_claimed_nit` (R14)
- In `tests/test_factory_decisions.py`:
  - `test_the_spec_prompt_offers_the_nits_on_the_intents_paths` (R10)
  - `test_an_autopilot_spec_prompt_offers_no_nits` (R10)
- In `tests/test_prompts.py`: a new `spec-nits` golden case, because every prompt part must be rendered by some case. Its fixture also stubs `offered_nits()`, `autopilot_running()` and git's worktree list, so the existing `spec*.txt` goldens are unchanged.

I saw every new test fail for the expected reason before its code, with two exceptions:
- **R9:** I wrote `offered_nits()` before its test, so I never saw that test fail.
- **Autopilot (R10):** the test passed before the wiring existed, because nothing was offered yet. It only means something next to the R10 test that does offer.

**Runs**
- The four touched test files: 554 passed.
- The skill, doc and module invariant tests: 1135 passed.
- Spec, seed and nit tests in `test_factory_agent.py`, `test_holding.py` and `test_nits.py`: 30 passed.
- Autopilot spec, seed and intent tests: 10 passed.
- The offer and spec tests again after `ruff format`: 24 passed.
- `ruff check` and `ruff format --check`: clean.
- All 6 `checks.md` blocks pass.

**plan.md** now has an "As built" paragraph for the departures listed above.

**notes.md** has one unticked item: `open-seed` doesn't check again at the yes that a nit taken in beyond the group is still free. `start` checks when it asks the question, but a change opened in between could claim the same nit, and both would retire it.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_land.py tests/test_factory_seed.py tests/test_factory_decisions.py tests/test_prompts.py -n "${SDLC_CPUS:-4}"
$ uv run --group dev pytest -q tests/test_skills.py tests/test_modules.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_defaults.py tests/test_surface.py tests/test_nothing_local.py tests/test_windows.py -n "${SDLC_CPUS:-1}"
$ uv run --group dev pytest -q tests/test_factory_agent.py tests/test_holding.py tests/test_nits.py -k "spec or seed or nit or offer" -n "${SDLC_CPUS:-1}"
$ uv run --group dev pytest -q tests/test_autopilot.py -k "spec or seed or intent" -n "${SDLC_CPUS:-1}"
$ uv run --group dev pytest -q tests/test_factory_seed.py tests/test_factory_decisions.py tests/test_prompts.py -k "offered_nits or offers_the or nits_taken_in_beyond or claimed_nit or offers_no_nits or spec" -n "${SDLC_CPUS:-1}"
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ awk '/^```sh$/{f=1;next} /^```$/{f=0;next} f' .sdlc/work/371-undone-notes-as-nits/checks.md > /tmp/371-checks.sh && n=0 && while IFS= read -r line; do n=$((n+1)); sh -c "$line" || { echo "check $n failed"; exit 1; }; done < /tmp/371-checks.sh && echo "all $n checks pass"

I fixed the one failure from the round-1 gate, and it's a test fix, not a code fix. The gate had 1 failure out of 6,058 tests: `tests/test_factory_depth.py::test_the_docs_round_rework_prompt_names_only_doc_paths`.

The test checks that the docs round's rework prompt contains the word "nits" nowhere. The prompt includes the factory script's path, and this worktree is named `371-undone-notes-as-nits`, so "nits" showed up inside that path. The prompt itself hands the builder no nits.

The test now replaces the script's path with `<factory-script>` before it checks, the same way `tests/test_prompts.py` marks that path. Everything the prompt actually says is still checked, so the test still catches a docs round that gets handed nits.

The failing test now passes, and ruff check and format are clean on the edited file. I haven't rerun the full suite; the gate's next run covers it. Nothing changed in `plan.md` or `notes.md`.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_factory_depth.py::test_the_docs_round_rework_prompt_names_only_doc_paths
$ uv run --group dev ruff check tests/test_factory_depth.py && uv run --group dev ruff format --check tests/test_factory_depth.py
