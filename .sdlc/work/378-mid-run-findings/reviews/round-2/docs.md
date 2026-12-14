VERDICT: CHANGES

- CHANGE: [context] plugins/factory/README.md:209: the list of what stops a batch passing itself names "an open or assumed decision", but no findings. The rework took open findings out of that signal (R7: a finding isn't a decision) and gave them their own, `a finding no person has read: D<n>` (kind `finding` in `land_signals()`). So a batch whose only signal is an unread finding now asks, for a reason the list doesn't give. Edit: after "an open or assumed decision," add "a finding no person has read,".

## Notes

- NIT: docs/REFERENCE.md:2087: it says the arbiter may write a `- FINDING:` line. `verified.md` is read, but `arbiter.md` never tells the arbiter to write one, and `plugins/factory/README.md:703` lists `verified.md` without saying who. Drop "or the arbiter", or say that only its reply would be read. {docs S low}
- NIT: plugins/factory/README.md:131: the `/sdlc-factory:decide` bullet lists decisions, defaults and looks as what it asks, and leaves out open findings. The finding section below does say it. {docs S low}

**Round 1 items:**
- The kept change is done. The board paragraph in `docs/REFERENCE.md` now lists an open finding under Needs you, a READY change's included.
- I didn't raise the `docs/REFERENCE.md:894` nit again. The sentence added after it now says the `/sdlc-factory:decide` step is named for a finding at `test`.
- The other two nits are still true and are repeated above, word for word. The arbiter line now starts at about line 2088.

**Outside my pass, for the code review or the builder:** I raised this in round 1, and `scripts/board.py` still hasn't changed. From reading the code, a READY change at `test` whose only need is `read finding D<n>` gets a broken `next:` line: `/sdlc-factory:decide NNN for , then /sdlc:ship, …`. The "for …" part is built only from pending, `acknowledge` and `confirm` items. I didn't run it. A board test with a READY change and one open finding would settle it.

**Done well:**
- The `docs/REFERENCE.md` addition says both that the card sits in Needs you and that it stays there until the person ticks the finding.
- The build skill now has the supervisor show the person the exact `words` that `tell` wrote, which matches the script's new output.

**Read:**
- The change folder's `intent.md`, `spec.md`, `decisions.md`, the round 1 docs review and the round 2 builder report.
- The diffs of `docs/`, the factory README, `AGENTS.md`, the build and decide skills, the prompts, the agent files and the scripts.
- The relevant parts of `docs/REFERENCE.md`, `plugins/factory/README.md` and `scripts/board.py`.
- I searched `docs/CONTRIBUTING.md` and `README.md` by grep only and saw nothing this rework makes false.
- Commands were `git status`, `git diff`, `grep`, `sed -n`, `cat` and `ls`. I ran no tests or gate.
