VERDICT: PASS

No doc this diff touches now says something false, and nothing the diff added is missing from the docs.

## Notes
- NIT: plugins/factory/README.md:199: "One that `fresh` refuses for another reason" is a little loose. `begin` also leaves a change out when `resolve --abort` fails, not only when `fresh` refuses. {docs S low}
- Done well: `docs/REFERENCE.md` gains the `landing stopped at begin: <why>: <the way on>` need beside the existing stop wording. The README's `ejections.jsonl` line now says begin's refusal rows are recorded, and its Needs-you pointer matches the code's `needs_of()` output.
- Read: the diff for `docs/REFERENCE.md`, `plugins/factory/README.md`, `train.py`, `factory.py`, `sdlc.py` and `run_records.py`, plus `intent.md`. I grepped `docs/REFERENCE.md`, `plugins/factory/README.md` and `docs/CONTRIBUTING.md` for `STEP: eject`, `AFTER:` and "left out" and found no other stale line. I did not read `AGENTS.md` or `README.md` in full, and the diff changes neither.
