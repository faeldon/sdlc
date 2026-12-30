VERDICT: PASS

I found no Critical or Required findings in the diff, which covers R1–R17.

## Notes
- NIT: plugins/factory/scripts/factory.py:6580: `moved_paths()` and `_undo_lines()` each call `_tree_moves()` on the same trees, so `git diff-tree` runs twice per move. Passing the first result through would save the second call. {refactor S low}
- NIT: plugins/factory/scripts/factory.py:3358: `finished_marked()` reads the mark for every round of every `verdicts` call and doesn't skip a round that is already `complete`, though the `or` short-circuits it. It also does nothing for a round whose number collides with another kind, but I found no such collision. {robustness S low}

**Done well**
- **R1 and R5:** the first reading is taken just before `_claude()` and the second before `session_edits`, `record_cost` and the reply's filing. The check writes nothing but its record.
- **R2:** the record names concurrent sessions as `RUNNING:` and never as the mover.
- **R3:** the stop comes through `edit_problems()`, so `landing.py` and `patch_round.py` stay unedited.
- **R10:** the new lock is never taken while the records ledger's lock is held, and `tell` takes the ledger's lock inside it, which matches the spec.
- **R12–R15:** `finished` is only added for the findings' readers, and `complete` keeps its meaning for every other reader.
- **R16:** `REFUSED_UNFLOORED` is gone, and the README rows and `checks.md` match.

**Checked**
- **Gate:** `build/round-1.gate.md` is PASS, with exit 0 and no contradiction in the evidence record.
- **Tests:** I ran 11 of the new `tests/test_factory_edits.py` tests by name, covering the stash, copy-stage, record, stop, nothing-put-back, in-flight and never-trip cases. All pass. I didn't run the other test files, and I ran no `checks.md` section.
- **Presence:** every test the spec names exists in the diff.
