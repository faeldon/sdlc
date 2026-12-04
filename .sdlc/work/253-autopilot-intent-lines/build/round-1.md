I built change 253 and left it uncommitted. An intent that autopilot opens now gets `serves:`, `origin:` and its real number in the heading, so `vet --strict` passes on it as soon as it is filed. That means a fresh autopilot change shows under Building, not Needs you. The touched and nearby test files pass (1009 tests), and ruff check and format check are clean. I didn't run the full gate myself; `build/round-1.gate.md` will have it.

The ruff command I cited last time exited 1 (a docstring line over 100 characters). I fixed the line, but the passing run had another command in front of it, so the exact cited command was never rerun on its own. Run alone now, it passes.

**Slices**
1. **`status --json` gives the product doc's open outcomes** (`scripts/sdlc.py`). It now has an `outcomes` key: the product doc's open outcome ids in order, or `null` when there is no product doc. `factory.py` never imports `sdlc.py`, so autopilot learns which ids `vet` accepts here, without copying the doc parsing. `status_read()` in `autopilot.py` passes it on, as `None` when there is no doc or it can't be read.
2. **`opened_intent()` writes all three** (`plugins/factory/scripts/autopilot.py`). It takes `number`, `serves` and `origin` and edits the frontmatter line by line, so `id:` stays as written. It replaces the `NNN` in the body's first `# NNN` heading with the change's number.
   - `seed_origin()` reads `origin:` from the seed's register entry (`Origin: host` → `host`, otherwise `self`). The intent-writer never picks it.
   - `intent_serves()` picks `serves:` from the run's goal's outcomes first, expanding a goal id like `G1` to its outcomes in place. Next it takes the intent-writer's own `serves:` line, then `none`. Every id must be one the product doc holds open. With no product doc it writes no `serves:` line, because `vet` refuses one there.
   - `open_wave()` reads `status --json` once per wave and passes the result to `open_seed()`.
3. **The intent-writer is asked for `serves:`** (`agents/intent-writer.md`, `prompts/autopilot.md`), and is told `origin:` and the number come from the script. I re-recorded the prompt's saved copy in `tests/prompts/autopilot-intent.txt` and updated the autopilot paragraph in the factory README.

**Tests added** (`tests/test_autopilot.py`)
- `test_status_json_gives_the_open_outcomes`: the real `sdlc.py` lists only open outcomes, and `null` with no product doc.
- `test_opened_intent_stamps_serves_origin_and_number`: fails if `opened_intent()` drops any of the three lines. It also checks that `id:` stays as written, that the intent-writer's own `serves:` line is replaced, and that only the first `# NNN` heading changes.
- `test_intent_serves_prefers_the_goal_then_the_writer`: the order of preference, goal ids expanded, closed or unknown outcomes dropped, and nothing written with no product doc.
- `test_seed_origin_reads_the_register`: `host` and `self`.
- `test_an_opened_intent_passes_vet_with_a_product_doc`: a full loop run with a product doc and an `Origin: host` seed. The filed intent has `serves: [O3]`, `origin: host` and `# 001 — Keep drafts`, and `load_change()` reports no errors.

Each new test failed first for the reason I expected: a missing key, a missing function or keyword, or no `serves:` line on the filed intent. One test then caught an ordering bug, where a goal's outcomes came out as `[O3, O1]` instead of `[O1, O3]`; I fixed it.

**`plan.md`**: written before the code. I added the files the plan hadn't listed: the prompt template, its recorded copy, the README and the test stand-in's new `outcomes` field. **`notes.md`**: nothing left in it.

The intent's two open questions are still the person's call. I built without changing either:
- DECISION: [default] Count a `serves:` the intent-writer chose in the retrospective's outcome scoring like any other. Going ahead with that unless told otherwise.
  - OPTION: count it — `opened_by: autopilot` already marks it as autopilot's, and no reader merges autopilot's calls with the person's; the cost is that an outcome may be credited on the writer's judgment
  - OPTION: count only a `serves:` taken from the goal — scoring rests on the person's chosen goal; needs a new marker on the intent and new retrospective code
  - WHY: the intent's constraint is already met by `opened_by: autopilot`, and this change adds no new reader
- DECISION: [default] `status` still treats a missing `serves:` as a problem on every intent, autopilot's included. Going ahead with that unless told otherwise.
  - OPTION: keep it — autopilot's intents now always carry the line, so it only fires on a real gap
  - OPTION: flag it only at landing for autopilot's intents — fewer early alarms; a second rule for one opener
  - WHY: with this change in, the false alarm the intent describes can't happen

- UNTESTABLE: none

## Evidence

$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --group dev pytest -q -n 4 tests/test_autopilot.py tests/test_prompts.py tests/test_skills.py tests/test_feature_map.py tests/test_modules.py tests/test_archive.py tests/test_evals.py tests/test_base_ci.py
