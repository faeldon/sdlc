I've built all nine requirements of 274 and left them uncommitted for `/sdlc:ship`. The two commands the script rejected now pass when rerun on their own: the earlier exit 1 was the run before I fixed one test's expected keys, and the lint check had only ever run as part of a longer command. I didn't get a full `./check.sh` run in. My queued `factory.py check 274` sat behind another build's gate slot for about 10 minutes, so I stopped it, and its exit 144 is from that stop, not a test. Instead I ran by name the 17 test files that touch what changed: 1978 passed. The factory's own gate will run the whole suite on this build.

**What it does now.** A line in `decisions.md` can end with the version the person approved, e.g. `→ decided: approved @ fig-v12`.
- **Reading it (R1–R3):** the ledger reader now gives every line a `version`. It is set only on a line the person decided, not on autopilot's answers or looks, and the full answer text keeps the version in it. A kept default with a version still counts as kept. `factory_records.py` and the ledger's line format are untouched.
- **Telling the builder (R4, R5):** the prompt for a decided line names its version and asks for a `- VERSION: D<n>: …` line in the report. Every builder prompt in a run with approved versions also lists them all, e.g. `D1 @ fig-v12; D3 @ r41`. A run with no versions sends exactly the same prompts as before.
- **Catching a mismatch (R6, R7):** a new `version_mismatches()` finds the newest `- VERSION:` line per decision in the builder reports, ignoring ones inside code blocks. Another version, or none at all, counts as a mismatch. Exactly one reviewer is told and asked for a `- CHANGE:`: `code` if it reviews that round, otherwise the first expected reviewer.
- **The new prompt text (R8):** three new prompt parts, declared in the prompt table with recorded copies for the tests.
- **The words (R9):** the builder and code-reviewer agent files, the `decide` and `build` skills (which ask the person for the version, never offer one) and the factory README. Each skill still has one WAIT and the same `allowed-tools`.

**Tests added:**
- `tests/test_factory_decisions.py` has five new tests, one each for R1, R2, R3, R6 and R9.
  - The R2 test, that every existing reader sees the same thing with or without a version, passed before any code changed. That is expected, since it checks nothing breaks.
  - All the others failed first for the right reason.
- `tests/test_prompts.py` has four new tests for R4, R5 and R7, plus three recorded prompt copies. Here the "no version means today's prompt" test was the one that passed before any code changed.

**Other changes:**
- An existing test that pins the ledger reader's exact keys now expects `"version": None`, because R1 adds that key to every line. `plan.md` records this.
- The wording for "no report names it" follows the spec: "the builder's reports name none".

`notes.md` has nothing in it.

- UNTESTABLE: none
- PERSON: run the paid `sdlc.py run-cases` for the `decide` and `build` cases, and check a `decide` case approving an artifact records `→ decided: … @ <version>`, the maintainer
- PERSON: one paid factory run on a scratch change: `decide` records `approved @ v2`, the builder reports `- VERSION: D1: v1`, the code reviewer raises the CHANGE, the arbiter keeps it, and the rework reports `- VERSION: D1: v2`, the maintainer

## Evidence

$ uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_prompts.py tests/test_skills.py -n auto
$ uv run --group dev ruff check tests/ plugins/factory/scripts/ && uv run --group dev ruff format --check tests/ plugins/factory/scripts/
$ uv run --group dev pytest -q -n 4 tests/test_autopilot.py tests/test_archive.py tests/test_defaults.py tests/test_evidence_record.py tests/test_factory_decisions.py tests/test_factory_depth.py tests/test_factory_gate.py tests/test_factory_docs.py tests/test_factory_agent.py tests/test_factory_loop.py tests/test_land.py tests/test_metrics.py tests/test_prompts.py tests/test_skills.py tests/test_modules.py tests/test_feature_map.py tests/test_nothing_local.py
