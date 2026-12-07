## Build report: 295-docs-and-style-paydown, round 1

All 14 nits are fixed. The factory agents' prose is rewrapped to 100 columns, and the factory skills now say to run the gate, `cases` and `accept` in the background. Nothing a skill or the script does has changed. Everything is uncommitted. Since this is Tier 1 and touches about 20 files, it has a `plan.md`.

**Slices built**

1. **Factory agents rewrapped** (2026-11-19-27, 2026-11-19-28). Prose lines past 100 columns in eight agent files were rewrapped. A script confirmed the words are unchanged. Frontmatter, fenced blocks and example lines were left alone.
2. **Docs rewrapped** (2026-11-20-12, -20-57, -21-3, -22-22 in `docs/REFERENCE.md`; -22-27 in the factory README; -21-16 in `AGENTS.md`; -21-4 in `skills/intent/batch.md`). Each nit's paragraph was found by its text, since most had moved lines, and rewrapped with the same words. None of the nits turned out to be stale.
   - **CONTRIBUTING.md** (2026-12-05-1): added a sentence saying that running `ship` and `preflight` from the factory's own version is a guard, not just a convenience. If the change's own copies ran, a change could edit them to make its own landing look safer.
3. **Code comments** (2026-11-21-9, -22-30, -20-52):
   - `update_line`: a comment saying its first form also fires when only a restart is missing, and that `restart_first` handles that case.
   - The nit claim check: a comment saying it is kept apart from `_claimed_by` on purpose.
   - `_names()`: the docstring is split into a summary line and two sentences.
4. **`# fmt: skip` pass** (2026-11-21-44, -21-52). Of 117 pragmas in the two test files, 111 were dropped and the code reformatted by `ruff format`. Six were kept because the formatted form is clearly worse: three `git diff` argument lists in `test_train.py`, and the `ITEMS` and `GOAL_ITEMS` tables plus the `bad` dict in `test_autopilot.py`. `notes.md` says why for each.
5. **Run it in the background** (2026-12-07-22). The build skill's `gate` step now says to run it with `run_in_background` and read its JSON when it exits. The same sentence was added to the land skill's `cases` and `accept` steps, because that is where those two run.

**Tests added:** none. Nothing behaves differently, so the outcomes are covered by five acceptance checks in `checks.md`:
- The agents' prose stays within 100 columns. I ran this against the old agent files and it failed, listing the 24 long lines.
- The lines each nit named are no longer long.
- The comments and the CONTRIBUTING sentence are present.
- At most three pragmas remain in each test file.
- The background sentences are in both skills.

All five pass through `sdlc.py accept`.

**Tests run, by name**
- The skills, docs, feature-map, defaults, playbook, evals, nothing-local, factory agent/decisions, evidence and findings tests: 1152 passed.
- `tests/test_train.py` and `tests/test_autopilot.py`: 319 passed, 1 skipped.
- `ruff check` and `ruff format --check` on the four Python files: clean.

**`plan.md`:** still describes what was built. Moving the `cases`/`accept` sentence to the land skill was already in it.

**Left in `notes.md`:** one unticked item. Prose lines past 100 columns that no nit named remain in `docs/REFERENCE.md`, the factory README and the build skill, and I left them out of this change.

- DECISION: [default] Put the `run_in_background` sentence for `cases` and `accept` in the land skill, because they run there, not in the build skill. Going ahead with that unless told otherwise.
  - OPTION: land skill — the sentence sits on the steps that actually run them; the build skill says nothing about them
  - OPTION: build skill only — matches the Approach's wording, but it would describe steps the build skill never runs
  - WHY: the bug report names `cases` and `accept` as multi-minute steps, and only the land skill runs them

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_skills.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_defaults.py tests/test_playbook.py tests/test_evals.py tests/test_nothing_local.py tests/test_factory_agent.py tests/test_factory_decisions.py tests/test_evidence_record.py tests/test_findings.py
$ uv run --group dev pytest -q -n auto tests/test_train.py tests/test_autopilot.py
$ uv run --group dev ruff check scripts/sdlc.py scripts/indicators.py tests/test_train.py tests/test_autopilot.py && uv run --group dev ruff format --check scripts/sdlc.py scripts/indicators.py tests/test_train.py tests/test_autopilot.py
$ uv run --quiet --script scripts/sdlc.py accept 295
