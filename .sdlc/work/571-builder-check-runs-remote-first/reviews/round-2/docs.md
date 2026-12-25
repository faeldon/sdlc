VERDICT: PASS

Both changes kept last round are done in `docs/CONTRIBUTING.md`.
- **Gate share, around line 92:** the passage now says `factory.py check` gets a gate's share only when it runs `check` here, after `round_remote` exits 75.
- **Plain `./check.sh`, around line 140:** the sentence now lists `factory.py check` beside CI, the landing's gate, ship and the hand gate. It adds the clause that it first tries the remote round gate, and the lines are reflowed.

## Notes
- NIT: plugins/factory/README.md:384: "voided too by a new `round_remote`" is terse. Say what voids the pass, for example the command changing on the base branch. {docs S low}
- NIT: docs/CONTRIBUTING.md:93-96: the text now ends a line at "No test reads this machine's memory pressure:", and the next line starts with a backtick. That is harmless, but the line wrap there is uneven. {docs S low}
- Done well: the `factory.py check` rules are now consistent across `CONTRIBUTING.md` and the factory README. Both say it tries `round_remote` first and runs `check` here only on exit 75.
- Read: the diff for `docs/CONTRIBUTING.md` and `plugins/factory/README.md`, and the `round_remote` mentions in `CONTRIBUTING.md`. I didn't re-read `AGENTS.md`, `README.md` or `docs/REFERENCE.md` this round, because the rework didn't touch them.
