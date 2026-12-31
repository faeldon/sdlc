VERDICT: PASS

The rework doesn't touch any doc claim. `records()` now runs `_ever_recorded()`, one `git log --full-history --diff-filter=A --name-only` over `<work>/*/runs/trial.md`, and runs `git show` only for the changes that ever held a record. Landed and dropped changes both go through that filter. No doc describes this lookup, so none is made false.

## Notes
- NIT: plugins/factory/README.md:1926: the reflowed "read from the base branch's copy" paragraph has one line longer than its neighbours, so the wrap is ragged. {docs S low}
  - It is still true. The "never a change's own, so a change can't narrow…" line is much longer than the rest, and the "its own records' redaction" line is short.
- Done well:
  - The README lists `[trial]` among the settings read from the base branch's copy, so the doc matches the rule.
  - The new `_ever_recorded()` docstring says why it exists.
- I read AGENTS.md, plugins/factory/README.md (the base-branch settings paragraph), and `trial.py`'s `records()` and `_ever_recorded()`. I timed the new log command in the worktree: 0.03s. I did not read docs/CONTRIBUTING.md, docs/REFERENCE.md or the top-level README.md for this round, because nothing in the rework touches what they say.
- I did not run the gate, as instructed. I did not check that `tests/test_trial.py` covers `_ever_recorded()`, since that is a code-review question rather than a docs one.
