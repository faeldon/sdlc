I've built change 290 and left it uncommitted for ship. Every factory mend and reask now records its cause. The retrospective counts spurious stops by cause and by role, and the behaviour brief no longer asks for a `cat` of the gate record. The seven touched test files pass by name (1261 tests), and the full repo check ran through to `claude plugin validate`, which passed. I piped that full run to `tail`, so it isn't cited below; the script's own gate will run the suite again.

**Plan.** I wrote `plan.md` after reading the mend, verdict and retro code. One thing differs from the spec: R1's landing half is its own test in `tests/test_land.py`, because the landing fixture lives there and needs `uv`. The spec put all four cases in one test.

**Slices built:**
1. **Classifier (R3, R4).** The evidence problems' wording now lives in named constants in `factory.py`. `evidence_problems()` and `_flipped()` build their messages from them, word for word as before. `mend_causes(role, problems)` matches against them and returns each cause once, in `MEND_CAUSE_NAMES` order; an arbiter's problems are all `arbiter-answers`.
2. **Writer (R1, R2, R10).** `mend_problems()` takes the problems the verdict state names for the reply being mended, using the same path rule as `evidence_mend()`. `cmd_agent()` works out the causes before the session starts. It then writes the `runs/mend-causes` line just before the `runs/mended` line, which keeps its old shape. A failed session writes neither.
3. **Reader (R5, R8).** `factory_records.py` has copies of `MEND_CAUSES` and `MEND_CAUSE_NAMES`, and `autonomy_counts()` gains `causes` and `roles`:
   - a mend with no cause line counts as `unknown`;
   - a cause name it doesn't know counts as `other`;
   - reasks and cause lines with no matching mend aren't counted;
   - `verifier` counts as `arbiter`.
4. **Retrospective (R6, R7).** `spurious_stops` gains `by_cause` and `by_role`, commonest first, with `unknown` always last. The `## Autonomy` line adds a "by cause, a mend with two counted under each: …; by role: …" clause, and drops it when there are no mends.
5. **Brief (R9).** The behaviour brief now says to name the gate record in prose only. "Read tool is no command" is still said twice.
6. **Docs (R11).** `docs/REFERENCE.md` and `docs/RETRO-SCORECARD.md` now name `runs/mend-causes`, `by_cause`, `unknown` and `by_role`.

**Tests added:**
- **`tests/test_factory_agent.py`:**
  - `test_each_mend_cause_comes_from_its_own_stop` runs once per cause except `other`. Each case builds the problem with the real function that makes it, and the `read-cited` case is the `cat` of the gate record.
  - `test_a_mend_cause_of_no_known_shape_is_other` covers unknown problems, the empty case, and ordering with duplicates removed.
  - `test_a_mend_records_its_cause_beside_its_line` covers a build mend, a reask and a failed session.
  - `test_mend_causes_decide_nothing` shows a garbled cause file changes no reading. It also checks that only the definition and `cmd_agent` name `MEND_CAUSES`, and no other factory script does.
- **`tests/test_land.py`:** `test_a_landing_mend_records_its_cause_beside_its_line` covers a landing mend and a landing reask.
- **`tests/test_retro.py`:** `test_autonomy_counts_read_each_mend_cause`, `test_retro_autonomy_names_stops_by_cause`, `test_autonomy_text_names_stops_by_cause` and `test_the_reference_names_stops_by_cause`. The existing whole-dict assertion on `spurious_stops` now includes `by_cause: {"unknown": 2}` and `by_role`.
- **`tests/test_modules.py`:** both names added to `RECORD_NAMES` and to the set `test_every_shared_name_is_the_factorys` requires.
- **`tests/test_factory_depth.py`:** the brief assertion is reversed.

**Red seen before green:** the classifier tests (`MEND_CAUSE_NAMES` was missing), the build writer tests, the reader test (`KeyError`), the three retro tests, the brief assertion and the docs test. I wrote the landing writer test after the writer, so I disabled the landing write for a moment, saw it fail, then put it back.

**Named runs:** the seven touched test files, 1261 passed. `ruff check .` and `ruff format --check .` are clean, and no agent brief contains `cat .sdlc/work`.

**Notes:** nothing left in `notes.md`.

No decisions raised.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_factory_agent.py tests/test_retro.py tests/test_modules.py tests/test_factory_depth.py tests/test_evidence_record.py tests/test_land.py tests/test_skills.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check . && ! git grep -n "cat \.sdlc/work" -- plugins/factory/agents
