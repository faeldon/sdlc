VERDICT: CHANGES

The landing conflicts in `closing.py`, `tests/test_modules.py` and `AGENTS.md` keep all three changes. There is one problem where this change meets 533 (folding a teammate's fixups), which is now in the base. I traced it in the code and did not reproduce it with a test.

- CHANGE: [correctness] scripts/closing.py:2263 (`_read_proposal`): on a machine that used `checkout`, a teammate's fixups can't be folded, and close tells the person to force-push them away. A checkout's entry has a `url` and no `number`, so once a teammate pushes a commit to the open pull request, `answer["head"] != entry["pushed"]` discards the answer. `_sort_fixups()` then sees no `number` (line 2455, "nothing is proposed") and lists no fixups. It puts the commits in `c.foreign` with `_by_hand()`'s `git push --force-with-lease=… <pushed>:refs/heads/NNN-slug`, which deletes the teammate's work. The machine that proposed the change would have offered to fold them. Fix: also take the answer when it is the pull request the entry already links, that is, skip the `return None` only when `answer["state"] != "unknown"` and either `answer["head"] == entry["pushed"]` or `entry.get("url") == answer["url"]`. The number is then set, the fixups are sorted as on the first machine, the first close still asks (the record holds no `number` or `approved`), and a branch refreshed elsewhere is still refused as rewritten. Add a test in `tests/test_checkout.py`: propose, check out on the second machine, push a plain commit to the branch from a teammate clone (moving the fake pull request's head with it), then `close --check` on the second machine. It should ask the fold question and print no `--force-with-lease`. An entry with no `url` (GitHub unreadable at checkout) has the same gap, so cover it too, or make its refusal not suggest removing the commits.

## Notes

- NIT: scripts/sdlc.py:3325 (`_checkout_commit`): if a teammate's fixups already sit on top of the `Close` commit, the tip isn't a `Close`, so `checkout` refuses with "holds no … intent.md, so it isn't that change's branch"; the refusal is safe, but the message should say the branch has commits after its `Close` and to finish on the machine that proposed it {robustness S med}

**Done well**
- The merged `closing.py` docstring and `CLOSING_NAMES` keep both sides' additions.
- The `AGENTS.md` shortening, done to stay under the section's line cap, keeps the rules I checked: what is refused, that close never merges, and that a release tags only what the remote's base holds as proposed.

**What I ran**
I ran no tests. I read the landing diff of the scripts, `AGENTS.md`, `tests/test_modules.py` and `tests/test_proposal_lifecycle.py`, the close paths in `closing.py`, `run_records.proposal_state()`, the change folder, and the landing gate's record (`./check.sh`, PASS). I did not run the gate or any `checks.md` section. D3's accepted drop behaviour is settled and I have not raised it again.
