VERDICT: PASS

I reviewed the diff against R1–R16. The gate record is green. I ran only named tests: `tests/test_register_move.py`, `tests/test_register_github.py` and `tests/test_record_lifecycle.py`. All 142 passed.

## Notes
- Correctness: each requirement has code, and R1 to R14 each have a named test that would fail without it.
  - The config edit is checked by parsing (`_backend_edit`).
  - The move's commit holds only the config and the removed register file.
  - Every refusal comes before the first write.
  - `keep_ids` stops a rename (R8).
  - The `move:<id>` records make a rerun file nothing twice, including from another clone.
  - In pr mode, `remade` rebuilds the commit from the newer base instead of merging, so a register edit can't conflict with it.
- Contract: `register` is not in `READ_ONLY`.
  - It has its own `allowed-tools` rule in setup.
  - It adds no pre-WAIT write beyond `REGISTER_CACHE`.
  - It posts no design notes.
  - R15 and R16 are covered by the `checks.md` sections, which I read and did not run.
- NIT: `.sdlc/work/589-register-moves-to-issues/decisions.md`:3: D1 and D2 are the same builder finding worded twice; fold them into one line before the landing question shows both. {docs S low}
- NIT: `scripts/sdlc.py` (`cmd_register_move`): the local-mode and pr-mode branches each build the config diff and the `report.update` block. Moving that into one helper next to `_move_plan` would cut the repeat. {refactor S low}
- Done well: refusals name the way on in one step. The key leaves out which entries are already filed, so a rerun after a stop keeps its yes. The per-entry action vocabulary (`file`, `filed`, `update`, `retire`) is the same in the check output, the preview and the pr path.
