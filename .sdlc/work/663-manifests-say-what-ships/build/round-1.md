I rewrote both plugins' manifest descriptions and added the old wording to the retired-phrasings test. The tests I ran pass; I didn't run the full suite or `./check.sh`, so the round's gate will be the first full run. Nothing is committed.

**What changed**
- **sdlc manifest** (`.claude-plugin/plugin.json`): the description now says a change's intent, spec and plan live in `.sdlc/work/NNN-slug/` on its own branch, instead of "under work/". It keeps the other points from the README's opening: a change pipeline, overhead sized by risk, a person's approval at every stage that writes, and policy from `.sdlc/config.toml`.
- **Factory manifest** (`plugins/factory/.claude-plugin/plugin.json`): the description now names the agents it ships:
  - a spec-writer and a builder;
  - reviewers (code, security, test, behaviour, docs, ui and ux), an arbiter and an approver;
  - a marshal and a resolver for landing a batch;
  - autopilot's planner and intent-writer.

  The Approach didn't list the last two, but `plugins/factory/agents/` has both, so a description without them would still leave agents out.
- **Test** (`tests/test_feature_map.py`): `test_no_doc_uses_a_retired_phrasing` now refuses "artifacts under work/", and its fixture has the matching line. Manifest descriptions were already read by this test.
- Only the `description` fields changed: no version bump, and the name and license are untouched. `marketplace.json` needed nothing.

**Tests added and what they prove**
- Red: with the new pattern in, the test failed on `.claude-plugin/plugin.json:1: 'artifacts under work/'`, the old wording. After the rewrite it passes.
- Proof it can fail: I removed the new pattern from `RETIRED_PHRASINGS` and the test went red on its count assertion (`assert 17 == 18`: the fixture line wasn't caught). I put the line back and it passed again.

**Docs that restate the change:** `git grep -n "code, security and test reviewers\|artifacts under work"` outside the change folders finds the old wording only in the test's own pattern and fixture, plus a test docstring about those three reviewers' nit format, which is accurate. No doc needs updating.

- UNTESTABLE: none
- SKIP REVIEW: behaviour: the diff changes no code path, only two description strings in the plugin manifests and one regex added to a test's list.

Nothing left in `notes.md`; no `plan.md`, no `checks.md`, no decisions raised.

## Evidence

- `uv run --group dev pytest -q tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing`: red before the manifest fix (the sdlc manifest's line); 1 passed after; red again on `17 == 18` with the pattern removed; 1 passed once it was restored.
- `uv run --group dev pytest -q tests/test_feature_map.py`: 15 passed.
- `uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py`: 23 passed.
- `claude plugin validate --strict .` and `claude plugin validate --strict plugins/factory`: both passed.
- `ruff check` and `ruff format --check` on `tests/test_feature_map.py`: clean.
- `grep` in `tests/` for manifest `description` reads: only `_descriptions()` in `test_feature_map.py` reads the manifests' text; nothing pins the old wording.
