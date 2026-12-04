All four files are resolved and no conflict markers remain. The two test runs below pass. I did not run the full suite or the gate.

## Resolution

**`tests/test_prompts.py`**
- I kept both sides' additions to the prompt-phrase tuple. That is HEAD's four phrases (docs-only round, approved versions, and so on) plus 264's "so you are asked once more, in a fresh session".

**`plugins/factory/scripts/run_state.py`**
- I took 264's `owed`, `mends`, `reasks`, `left`, `spent` and `replies` block, which feeds the new `way` and `reask` outputs.
- HEAD's `done`-based deletion from `mendable` and its `every` set are dropped. 264 replaces that mechanism, and nothing else used `every`.
- I kept HEAD's `problems += factory.edit_problems(root, folder)` and its comment, because 276's edit check must still stop the run. It sits just before 264's `owed` line.

**`plugins/factory/scripts/factory.py`**
- **`agent` docstring:** this merges 264's reask wording ("a fresh one never recorded as the role's") with HEAD's sentence on `EDITS_ROLES`, `WATCHED` and `runs/edited.md`.
- **MENDED write:** I kept 264's `f"{role} {rnd}{kind}\n"` so the reask line is recorded. HEAD's `if edited: return emit(...)` stop follows it, so an edit still stops the run after the record is written.

**`plugins/factory/README.md`**
- I kept HEAD's `handback` row. For `done` I kept HEAD's wording, `test` and "handed the change back".
- For `stop` I took 264's row, which lists each way (`ship`, `mend`, `reask`, `hand`, `parked`, `rerun`).

## Noticed, left alone
- 264's `stop` row no longer says that a `stop` caused by an agent editing `decisions.md` or `spec.md` is the person's to fix. In `run_state.py` that case falls under `way: "rerun"`. I did not change this.

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_prompts.py tests/test_modules.py -k "prompt or run_state or modules"

$ uv run --group dev pytest -q -n auto -k "mend or reask or verdicts or edited"
