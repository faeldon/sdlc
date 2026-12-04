VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:477: the `runs/edited.md` entry says "decisions.md or spec.md", but the record can also name `runs/edited.md` itself, because `WATCHED` includes it. A reader who sees that section won't be surprised. {docs S low}
- Done well: the README entry for `runs/edited.md` says who writes the record, how to restore the file (`runs/<name>.before`) and that the record is vouched. I checked all of it against `session_edits()` and `edit_problems()`, and it matches. The AGENTS.md sentence on `verdicts` reading `runs/edited.md` is accurate, and the `run_state.py` docstring is updated to match.
- Read: AGENTS.md, `plugins/factory/README.md`, the diff of `run_state.py`, `landing.py` and `factory.py`, and the change's `intent.md`. I did not open README.md, docs/CONTRIBUTING.md or docs/REFERENCE.md in full. I grepped the repo for `edited.md` and `session_edits` and found no mention in those three docs, and the diff changes nothing they describe. I ran no commands beyond reads and greps.
