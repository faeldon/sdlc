VERDICT: PASS

This round's change is one line in `tests/test_autopilot.py`: `Steps.sdlc` now takes `*, pinned=False`. It matches the signature of `factory._sdlc`, so the docs don't change with it. The earlier README edits still agree with the code: the `held` land signal and the hand-back at `stage: test`. The round-2 docs review passed them.

## Notes
- NIT: plugins/factory/README.md:807: the sentence says a held change "READY or ESCALATE" is handed back, and that "a move the hold couldn't make is retried as the run ends". Round 2 found that the end-of-run retry only covers a run whose `verdicts` read `done`, so a reader could think it also covers an ESCALATE. Settled in round 2, so I raise it only as a nit. {docs S low}
- Done well:
  - The README names the new `held` signal in the land-signal list.
  - The README explains why the landing always asks for a held change.
  - The land-2 fix leaves the docs alone, as it should.
- Read: the full diff since the rebase commit, `build/land-2.md` and `reviews/round-2/docs.md`. I didn't read AGENTS.md, README.md, docs/CONTRIBUTING.md or docs/REFERENCE.md in full. The diff touches none of the things they describe. Among the docs, it changes only `plugins/factory/README.md`. I ran no commands beyond `git diff`, `git status` and reading files.
