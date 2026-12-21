I built all twelve requirements. All five acceptance checks pass through `accept`, and so does the full gate (7,573 tests passed, 69 skipped). The work is left uncommitted for the landing.

**Slices built**
1. **The map is cut (R1–R5).** The factory paragraph in `AGENTS.md` was 194 lines. It is now two paragraphs: **The factory: `plugins/factory/`** (28 lines) and **Autopilot: `scripts/autopilot.py`** (18 lines). The Architecture section is down from 500 lines to 354.
   - The long list of what `sdlc` reads of the factory's files moved whole into a new README section, `### What sdlc reads and writes of the factory's`, under `## Mechanism`.
   - The README's *Mechanism* now names `run_state.py`, and has a new paragraph for the rules the README didn't yet say in words: the records ledger, the mend and reask stops, the builder's `Agent(Explore, Plan)`, the train's run-lock refusals, the form of `by=auto`, and `git_env()`.
   - `docs/CONTRIBUTING.md`'s Layout table named only three factory modules. It now has rows for the other six.
2. **REFERENCE.md (R7, R8).** "the five fields every split has had" and "the five every idle split has had" are now the fields themselves. The `Sdlc-Use` steps, the `gate=` kinds and the `Sdlc-Lead` parts already matched their constants, so they stay as written and are now pinned.
3. **The run records' tree (R9).** The README's folder tree gains eleven lines, one for each record it left out (`runs/mended`, `build/gate.md`, `runs/machine-use.jsonl` and eight more).
4. **Constants spelled as the code does (R10).** One exception: `READS_CONFIG`, which is a constant in `tests/test_skills.py`, not in any script.
5. **The nit (R11).** Fourteen lines across eight test files were reworded. Each now says `run_records.py` where the name is now read there, or names the script that still holds a real copy (`sdlc.py`'s `key_line()`, `nits_taken_in()`, `_vouch()`, `_note_cause()`, `_take_hold()`). `tests/test_board.py`'s module docstring now names `run_records.py`.
6. **`checks.md`.** It holds the R3, R5, R6, R11 and R12 sections.

**Tests added and moved**
- New: `test_agents_md_architecture_stays_a_map` (R1), `test_the_docs_name_every_factory_module` (R2), `test_the_readme_names_cores_reads_of_the_factory` (R4), `test_reference_names_every_wait_and_idle_cause` (R7), `test_reference_lists_the_use_steps_gate_kinds_and_lead_parts` (R8), `test_the_readme_names_every_run_record` (R9) and `test_docs_spell_each_constant_as_the_code_does` (R10).
- Split: the old state-write test is now `test_agents_md_names_every_state_write`, unchanged, plus the R4 test above.
- Moved (R5): `test_no_doc_says_any_default_escalates` now finds its phrase in the README's *Mechanism*.
- Unchanged: the train, landing-probe, seed and module-pointer tests still read `AGENTS.md`, because the new paragraph keeps those names as boundaries.

**What I broke to prove each test can fail**
- R1: on the old `AGENTS.md` it failed its assertion, "'**The factory: …' runs to 194 lines, past 30".
- R2: on the old docs it failed with "AGENTS.md doesn't name run_state.py".
- R4: before the README section existed it failed with "the section isn't under ## Mechanism".
- R7: before the doc edit its split half failed, `[] == ['checks', …]`.
- R8: I swapped `gate` and `build` in the use steps, renamed `train` to `trains` in the gate kinds, and swapped `agents` and `idle` in the lead parts. Each assertion failed on its own list, and each edit was put back.
- R9: before the tree lines it failed, naming all eleven missing records.
- R10: I renamed `SLOT_WAIT` to `SLOT_WAITS` in REFERENCE.md and it failed with "no script spells … `SLOT_WAITS`"; then put back.
- R5's moved pin: I cut "it may not carry to the landing" from the README and it failed its assertion; then put back.
- R3, R5, R6, R11, R12: each is proved by a `checks.md` section. To see R3's check work, I took `` `Agent(Explore, Plan)` `` out of the README and it exited 1 naming that span; then put back.

**What changed in `plan.md`:** No docstring needed editing: the nine names only the old paragraph held went into the README and `CONTRIBUTING.md` instead. The plan now says so and lists the `CONTRIBUTING.md` rows. Nothing was left in `notes.md`.

- UNTESTABLE: none
- PERSON: read the new map once in a fresh session (`claude --plugin-dir .claude/worktrees/507-docs-point-at-the-code`) and say whether it still reads as a map of the boundaries, then read the README's new *What sdlc reads and writes of the factory's* as a host would, the maintainer

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_feature_map.py tests/test_modules.py tests/test_factory_docs.py tests/test_skills.py tests/test_factory_seed.py tests/test_host_cases.py tests/test_nothing_local.py tests/test_records_ledger.py tests/test_machine.py
$ uv run --group dev pytest -q -p no:xdist tests/test_metrics.py::test_reference_names_every_wait_and_idle_cause tests/test_metrics.py::test_reference_lists_the_use_steps_gate_kinds_and_lead_parts
$ uv run --group dev pytest -q -p no:xdist tests/test_feature_map.py::test_docs_spell_each_constant_as_the_code_does tests/test_feature_map.py::test_agents_md_architecture_stays_a_map
$ uv run --group dev pytest -q -p no:xdist tests/test_feature_map.py::test_docs_spell_each_constant_as_the_code_does
$ uv run --group dev pytest -q -p no:xdist tests/test_skills.py::test_no_doc_says_any_default_escalates
$ uv run --group dev pytest -q -p no:xdist tests/test_factory_docs.py::test_the_readme_names_every_run_record
$ uv run --group dev ruff format --check .
$ uv run --group dev ruff check .
$ uv run --quiet --script scripts/sdlc.py accept 507
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 507
$ git grep -n -l "patch_round.py" -- docs README.md plugins/factory/README.md AGENTS.md
$ ! git grep -n -E "five fields every split|the five every idle split" -- docs plugins/factory/README.md AGENTS.md
```
