The evidence check now lives in its own module, `plugins/factory/scripts/evidence.py`, and the full gate passed on it. Everything is uncommitted, waiting for `/sdlc:ship`.

## Plan
I wrote `plan.md` after reading the two evidence blocks in `factory.py` and every place that uses a moved name. Its new **As built** section records where the build departs from the plan.

## Slices built
1. **The move (R1–R5, R7, R8).** All 52 names from R1 moved verbatim into `evidence.py`. The only edits are a `factory.` prefix on the four names it reaches back for (`vouched`, `_vouch`, `_placeholders`, `_own_folder`) and one rewrap in `_note_unrecorded()`: its nested call ran past 100 columns once prefixed, so its inner value is now a local first.
   - `factory.py` moves `_Names` up and loads the module once, right after its imports, before `MEND_MARKERS` reads the refusal wordings while the file loads. `landing.py`, `autopilot.py` and `run_state.py` still load at the end as before.
   - Callers in `factory.py` now use `evidence.<name>`. In `landing.py`, `run_state.py` and the tests they use `factory.evidence.<name>`. No test assertion or expected string changed.
   - The two local variables named `evidence` (in `finding_section()` and `on_paths()`) are renamed `cited` and `said`, so `evidence` only ever means the module.
   - `tests/test_modules.py` knows the new module everywhere it knows `landing.py`, and the 244 R11 pattern check now reads `EXIT_RE` from `evidence.py`. `evidence.py` is also in `tests/test_windows.py`'s list.
2. **The mend reads the module (R6).** `MEND_MARKERS` uses the module's wording objects.
3. **The docstring is the contract (R9).** It now holds the rules from the README bullet and the old comments, in their words.
4. **The docs point to it (R10).** The factory README's *Shown, not said* bullet keeps only what a person acts on and points to `scripts/evidence.py`. A paragraph on the module joins the README's section on modules. AGENTS.md names the module and `evidence_problems()` and no other evidence function; `runs/unrecorded` and `session_calls()` are now described only in the docstring.

## Tests added
- **R1:** `test_the_evidence_lives_in_evidence`, plus an `[evidence]` case of `test_the_named_code_lives_in_its_module`.
- **R2:** `[evidence]` cases of the loaded-by-path, read-nothing-while-loading and never-loads-`sdlc.py` tests, and a new assertion in `test_the_modules_are_bound_live`.
- **R3:** an `[evidence]` case of `test_the_line_between_script_and_module_holds`.
- **R4:** `test_evidence_reaches_only_its_named_factory_names`.
- **R6:** `test_the_mend_markers_are_the_evidence_wordings`.
- **R9:** `test_the_evidence_docstring_holds_the_rules`.
- **R10:** `test_the_docs_point_to_the_evidence_module`.

All of the `test_modules.py` cases above, and the R6 test, failed before the module existed. Note that the R9 test failed then only because the file was missing, not because a rule was absent from the docstring. The R10 test was red after the move for the right reason (the README didn't name `evidence.py`) and went green with the doc edits.

## Named runs and counts
- The five touched test files: 527 passed.
- The full gate through `factory.py check 292`: ruff clean, 4826 passed and 30 skipped (4856 in all, the base's 4843 plus the 13 new cases), and plugin validation passed.
- The spec's grep, run negated, finds no evidence function still defined in `factory.py`.

## notes.md
Nothing left in it.

- DECISION: [default] Leave `plugins/factory/scripts/evidence.py` out of `[review] sensitive`? Going ahead without it unless told otherwise.
  - OPTION: leave it out — the same review depth the code had inside `factory.py`; the most frequent stop's code gets no deeper review
  - OPTION: add it — every change to the evidence code gets the full review depth; more review rounds and cost for each one
  - WHY: the spec lists it under "Ask first", and the move itself changes no behaviour
- DECISION: [default] Add no row for `evidence.py` to `docs/CONTRIBUTING.md`'s file table? Going ahead without one unless told otherwise.
  - OPTION: no row — the table stays as it is (it lists `landing.py` alone of the factory's modules); the new module is found through the README and AGENTS.md
  - OPTION: add a row — a contributor finds the module from CONTRIBUTING.md too; one more list that has to be kept in step
  - WHY: the spec lists it under "Ask first", and the README and AGENTS.md already point to the module

- UNTESTABLE: none

## Evidence

$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 292
$ uv run --group dev pytest -q -n auto tests/test_modules.py tests/test_evidence_record.py tests/test_windows.py tests/test_factory_agent.py tests/test_land.py
$ ! git grep -nE '^(def |class )?(session_calls|evidence_problems|cited_commands|command_parts|write_evidence_record)\b' -- plugins/factory/scripts/factory.py
