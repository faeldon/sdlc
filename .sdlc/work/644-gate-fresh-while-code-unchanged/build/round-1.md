Build done: a passed round gate now stays current while the code it ran on is unchanged. Rewriting the builder's report, or any file in the change's own folder, no longer sends the change back to the gate. The full gate went green, and the work is left uncommitted.

**What changed**
- **`build_hash(root, report=None)`** (`factory.py`) hashes every path the change can land, as it stands now, using the same rule as the snapshot (`_landing_hashes()`). The change's folder is not part of it, so an edit made after the last snapshot still counts.
- **The three callers:** `cmd_gate`, `take_check()` and `_gate_state()` (`run_state.py`) all key on that code hash. A green `check` is still taken as the round's gate on the same terms as before.
- **A red attempt** also folds the round's report into its `Build:` digest, hashed after the run. A new helper, `round_report(folder, n)`, gives the report's path.

**What deviates from the intent**
The intent says the change "adds nothing", but code-only freshness loops on a red gate. If a fix edits no code (a flaky check, say), the red attempt stays current, `verdicts` keeps saying `fix`, and the fail count never rises, so it never stops. A gate that writes a file into the tree had the same problem the other way: the next `verdicts` would gate again instead of sending a fix. Keying a red attempt on the tree as the gate left it plus the report fixes both.

My first attempt added a `Report:` line to the gate record instead. The full gate went red on `test_the_record_is_the_factorys_shape_line_for_line`, because the hand gate (`sdlc.py gate`) must write the same record line for line. So I folded the report into `Build:` for red attempts only, and the record keeps its shape.

**Tests added** (in `tests/test_factory_gate.py`)
- `test_a_passed_gate_stays_current_while_only_the_change_folder_moves`: after a pass, rewriting the report and adding `notes.md` still leads to `review`.
- `test_a_code_edit_after_a_passed_gate_gates_again_unsnapshotted` (edited, added, removed): with no snapshot after the edit, the next step is `gate`.
- `test_a_red_gate_is_gated_again_after_a_fix_that_edits_no_code`: a fix that only adds to the report leads to `gate`.
- `test_a_gate_that_edits_the_tree_is_a_fix_not_a_rerun`: a red gate that changed `README.md` leads to `fix`.

**Existing tests updated**
- `test_a_check_is_taken_once` encoded the old rule. It now asserts `review` after a report edit and `gate` after a code edit.
- The callers in `test_land.py`, `test_records_ledger.py` and `test_factory_gate.py` (`test_a_green_check_is_taken_as_the_rounds_gate`) now use `build_hash(root)`.
- The `_fixed` helper's docstring says why a fix is gated again.

**Proving each test can fail** (each fault put in with Edit, then put back and run green again)
- Passed gate ignores the report: I made `build_hash` also hash every `build/round-*.md`. `…only_the_change_folder_moves` and `test_a_check_is_taken_once` went red (`'gate' == 'review'`).
- Any landable edit gates again: I made `build_hash` return a constant. All three `…unsnapshotted` cases went red (`'review' == 'gate'`).
- A fix is always gated again: I made `build_hash` skip the report. `…fix_that_edits_no_code` and `test_the_gate_runs_the_base_branchs_check_and_records_each_attempt` went red (`'fix' == 'gate'`).
- Red hashed after the run: the new test `…fix_not_a_rerun` failed first against the code that hashed before the run (`'gate' == 'fix'`), then passed once the hash moved after the run.
- A green check still taken: `test_a_green_check_is_taken_as_the_rounds_gate` asserts the taken attempt's `Build:` equals `build_hash(root)`, and stays green.

**Runs:** the named tests, 15 passed. The five gate-related files together ran 1,026 tests; the two failures there were the old-rule tests above, now fixed. The full `check` failed once on the shape test above and then passed. Lint and format are clean.

**Docs:** the factory README's gate paragraph now says when a round gate runs again. Its `direct` row now reads "gated again when it edits a landable path". I searched the factory README, `docs/`, the factory's skills and its agents for anything saying a report rewrite re-gates, and found nothing else to change. No `plan.md`; nothing left in `notes.md`.

As the intent says, a change in flight when this lands, whose gate was recorded the old way, is gated once more.

- DECISION: [default: spec] Should a red gate attempt also key on the builder's report, and on the tree as the gate left it? Going ahead with yes.
  - OPTION: yes — a fix that edits no code is gated again, and a gate that writes into the tree sends a fix; the intent's "adds nothing" gains this one rule
  - OPTION: code only for both verdicts — as the intent's Approach says; a no-code fix loops on `fix` without end, and a gate that writes into the tree is rerun instead of fixed
  - WHY: the Outcome says a fix after a red gate is always gated again, and keying on code alone breaks that whenever a fix edits no code
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_factory_gate.py -k "fix_not_a_rerun or edits_no_code or folder_moves or unsnapshotted or third_red or records_each_attempt or taken"
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" tests/test_factory_gate.py tests/test_hand_gate.py tests/test_records_ledger.py tests/test_land.py::test_factory_accept_records_sdlc_accepts_verdict tests/test_land.py::test_land_refuses_a_hand_written_record
$ uv run --group dev ruff check .
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 644
```

The last `check` ended in `✔ Validation passed`, the final step of `check.sh`. The remote gate warned that the mirror's Actions budget is spent, so remote gates run locally until 2027-01-01. Raising it by $152 would carry it there.
