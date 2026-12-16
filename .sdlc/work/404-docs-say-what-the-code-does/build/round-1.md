All six doc fixes are in and left uncommitted. The guard tests, the tests that pin these docs, ruff and the six acceptance checks all pass. I didn't run the full suite; the gate will.

**Plan:** I wrote `plan.md` even though this is Tier 1, because the Approach touches five files.

**What changed:**
1. **Guard refusal (`scripts/guard.py`):** the deny message keeps its current words and now adds: "If the call only mentions the step (a message, a search pattern) rather than running it, reword it so the step's name isn't in command position." The module docstring says the same. The guard still denies, asks and stays silent on exactly the same calls.
   - The test came first: `test_a_step_outside_its_skill_is_denied` now also checks for "only mentions" and "command position". It failed in all 4 cases until I changed the message, then passed.
2. **`docs/REFERENCE.md`:** the audit is now called `vet` instead of `check` at lines 722, 744, 760, 770, 774, 816, 826, 880 and 1372. The intent's line numbers came from an older copy, but these are the same mentions. `[commands] check` and `factory.py check` (2210, 2308) are left alone. The guard's "Outside it" bullet now gives the same advice about mentions.
3. **`plugins/factory/README.md`:**
   - The risk-signal list now includes a person's step and a change at least `[land] behind` commits behind the base branch.
   - In the config block, `mode` and the commented `gate_jobs` now sit above `[light]`, and `gate_jobs`'s comment says "kept above [light]".
4. **`templates/checks.md`:** the note now says `/sdlc:ship` reruns every check before it commits. A factory landing runs the checks `precheck` already passed only as stacked in its train, and runs the rest through `factory.py accept` before the commit and again as stacked.
5. **`plugins/factory/agents/builder.md`:** this file wasn't in the intent's list. It holds a word-for-word copy of the template, and a test fails if the two differ, so I updated it to match. `plan.md` records this.
6. **`plugins/factory/agents/spec-writer.md`:** the bullet now reads "naming the test or check that would fail without it".

**Checks file:** all six doc fixes would only break if someone reverted them, so each has a section in `checks.md` rather than a suite test. All six exit 0.

**Tests run:**
- `tests/test_guard.py` alone: 114 passed.
- Guard, defaults, factory docs, nothing-local and feature-map tests together: 298 passed.
- ruff check and format on the two Python files: clean.
- `sdlc.py drift`: nothing to refresh.

Nothing is left in `notes.md`.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest tests/test_guard.py -q
$ uv run --group dev pytest -q -n 4 tests/test_guard.py tests/test_defaults.py tests/test_factory_docs.py tests/test_nothing_local.py tests/test_feature_map.py
$ uv run --group dev ruff check scripts/guard.py tests/test_guard.py && uv run --group dev ruff format --check scripts/guard.py tests/test_guard.py
$ uv run --quiet --script scripts/sdlc.py checks 404
$ ! grep -nE '`check` reports|never a `check` problem|^`check`\), that print' docs/REFERENCE.md && grep -qF 'never a `vet` problem' docs/REFERENCE.md && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'passed on the build as it stands, a person'"'"'s step, a change at least `[land] behind` commits behind the base branch' && awk '/^```toml/{n++} n==1 && /^\[light\]/{l=NR} n==1 && /^mode = "auto"/{m=NR} END{exit !(m && l && m < l)}' plugins/factory/README.md && tr -s '[:space:]>' ' ' < templates/checks.md | grep -qF 'already passed only as stacked in its train' && grep -qF 'naming the test or check that would fail without it' plugins/factory/agents/spec-writer.md && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'reword it so the step'"'"'s name isn'"'"'t in command position'
$ uv run --quiet --script scripts/sdlc.py drift
