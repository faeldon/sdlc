I've made all four prompt edits from the Approach, plus a fifth: `/sdlc:spec`'s own skill words the same rule, so it now says it too. The five acceptance checks pass, and each one fails against the base commit. The tests I ran pass (776), and `sdlc.py drift` reports nothing left to refresh after `sdlc.py record`.

**Slices** (one, since this is prose only), with `plan.md` written first. Each edit points at the process doc's *Acceptance* instead of restating the rule:
- `plugins/factory/agents/spec-writer.md`: the *Requirements are the point* bullet now says a requirement only a deliberate revert could break names a `checks.md` section as its check, never a new test in the suite.
- `templates/spec.md`: the Requirements prompt has a clause saying the same.
- `skills/spec/SKILL.md`: Step 3's **Requirements** bullet has the same clause. This answers the intent's open question with "yes", as its Approach said to do if the skill words requirements' checks, which it does. I left the question itself in `intent.md` unstruck.
- `plugins/factory/agents/reviewer-test.md`: *How each test could fail* now says such a test is a CHANGE even when the spec's requirement names it.
- `plugins/factory/agents/builder.md`: the `checks.md` paragraph now says that when an approved spec names a suite test for such a requirement, the builder writes the `checks.md` section instead and says so in its report.
- `.sdlc/setup.json`: rerecorded with `sdlc.py record`, because it hashes `templates/spec.md`.

**Tests added:** none in the suite. Every outcome here is a sentence that only a deliberate revert could remove, so each one is a section of `checks.md`, the rule this change writes down. There are five sections, one per file. Each joins the file's lines before grepping a short phrase, so rewrapping the text can't break it. Before citing them I ran each against `HEAD`, and all five failed there as they should. All five pass on the build.

**Tests run:** `tests/test_defaults.py`, `tests/test_skills.py`, `tests/test_factory_docs.py` and `tests/test_prompts.py`: 776 passed. `sdlc.py drift` came back with nothing to refresh, report or flag as breaking.

**`plan.md`:** the build matches it as written. **`notes.md`:** nothing left there.

- UNTESTABLE: none

## Evidence

$ uv run --quiet --script scripts/sdlc.py record
$ tr -s '[:space:]' ' ' < plugins/factory/agents/spec-writer.md | grep -qF 'names a `checks.md` section as its check, never a new test in the suite' && tr -s '[:space:]' ' ' < templates/spec.md | grep -qF 'names a `checks.md` section, never a suite test' && tr -s '[:space:]' ' ' < skills/spec/SKILL.md | grep -qF 'names a `checks.md` section, never a suite test' && tr -s '[:space:]' ' ' < plugins/factory/agents/reviewer-test.md | grep -qF "a CHANGE even when the spec's requirement names that test" && tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF 'write the `checks.md` section instead, and say so in your report'
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_defaults.py tests/test_skills.py tests/test_factory_docs.py tests/test_prompts.py
$ uv run --quiet --script scripts/sdlc.py drift
