VERDICT: PASS

## Notes

- NIT: plugins/factory/scripts/run_state.py:13: the module docstring says `runs/edited.md` records an edit of `decisions.md` or `spec.md`; it can now also record one of `runs/unrecorded` {docs S low}
- NIT: plugins/factory/scripts/factory.py:3556: the `stop` bullet names only `decisions.md` or `spec.md` as the session edits that stop a run; add `runs/unrecorded` {docs S low}
- NIT: plugins/factory/agents/approver.md:140: the brace-list guidance doesn't say a subject naming more than 256 paths now covers nothing, which keeps the change out of the landing {docs S low}

**Done well**
- The rework's new rule, that an unvouched note stays unvouched when rewritten, is written into `_note_unrecorded()`'s docstring along with its one exception (every line was this reply's own).
- The factory README's `runs/unrecorded` row still holds after the rework: a note the ledger doesn't vouch for stops every reply, and another reply's recorded run no longer clears that.
- The rework's other changes are tests, which make no doc false.

**What I read**
- **Change:** `spec.md`, the diff of `evidence.py`, `AGENTS.md` and the factory README, my round 1 review, and the top of `build/round-2.gate.md` (PASS). There is no `decisions.md`.
- **Docs:** I searched `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `AGENTS.md` for `unrecorded`. The matches in `REFERENCE.md` are about metrics, not this note. I did not reread the docs in full, since round 1 passed them.
- **Nits:** I checked the three cited passages in `run_state.py`, `factory.py` and `approver.md`, and all three are still true.
- **Commands:** `git status`, `git diff`, `grep`, `sed` and `head`. I did not run the gate or any tests.
