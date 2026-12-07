VERDICT: PASS

## Notes

- PREEXISTING: [context] AGENTS.md:369: the list of state files `verdicts` reads ("reads no state file but …") leaves out `runs/unrecorded`. `run_state.py` already read it through `evidence_problems()` before this change.
- NIT: plugins/factory/scripts/run_state.py:13: the module docstring says `runs/edited.md` records an edit of `decisions.md` or `spec.md`; it can now also record one of `runs/unrecorded` {docs S low}
- NIT: plugins/factory/scripts/factory.py:3556: the `stop` bullet names only `decisions.md` or `spec.md` as the session edits that stop a run; add `runs/unrecorded` {docs S low}
- NIT: plugins/factory/agents/approver.md:140: the brace-list guidance doesn't say a subject naming more than 256 paths now covers nothing, which keeps the change out of the landing {docs S low}

**Done well**
- The factory README's folder table gained rows for `build/land-<n>.untracked` and `runs/unrecorded`, and both match the code: each is read only while the records ledger vouches for it, and an unvouched note stops the reply.
- The `runs/edited.md` row and the `AGENTS.md` sentence both name the new watched file.
- The docstrings and comments in `evidence.py` and `landing.py`, and the `RECORDS_LEDGER` and `WATCHED` comments, were updated with the behaviour.

**What I read**
- **Change:** `intent.md`, `spec.md`, `plan.md`, the diff of `AGENTS.md` and `plugins/`, and the top of `build/round-1.gate.md` (PASS). There is no `decisions.md`.
- **Docs:** `AGENTS.md`. I searched `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for terms the diff touches and read the matching passages of `REFERENCE.md`, not any of the three in full.
- **Also checked:** the relevant parts of `plugins/factory/README.md`, `agents/approver.md`, `run_state.py` and `factory.py`.
- **Commands:** `git status`, `git diff`, `grep` and `sed`. I did not run the gate or any tests.
