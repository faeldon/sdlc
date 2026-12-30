DECISION: READY

**Why:** The change does what the intent asked: `.sdlc/config.toml` now has `land = "pr"` and `direct = "admin"`. The `checks.md` check proves both lines, since only a revert could fail it. Both round-1 docs findings, F1 and F2, were fixed, and both round-2 reviews are `VERDICT: PASS`. The gate passed again in round 2 (`factory.py check 705`). I found no `notes.md` or `decisions.md` in the folder, so nothing is open in either.

**Open items:** None. The one remaining finding is F3, a README.md:123 nit raised by the docs reviewer. It is filed as `minor`, below the factory's filing bar, and the builder left that line alone on purpose, because it describes the default local close.

**Decisions to confirm:** None. The intent's one open question, whether releases, retrospectives, setup refreshes and tunes may go through a pull request with no direct answer, was recommended "yes" in the intent itself. It is not a ledger line.

- SHOWN: Landing this change is still local, because `land` is read from the base branch. The change after this one is the first to meet the pull-request question and the `yes, land it directly` option. — the person should expect the new wording there.
- SHOWN: Releases, retrospectives, setup refreshes and factory tunes will now go through a pull request, with no direct answer. — this is the intent's accepted trade-off. The intent suggests a seed if it proves slow.
- PERSON: After landing, run `sdlc.py config` and `sdlc.py pr-check` from the main checkout. Expect `git.land` = `pr`, `git.direct` = `admin` and no unmet prerequisite. The admin account holder runs them.

**For the person at ship:** Look first at `.sdlc/config.toml`, the `[git]` section and the comment above `land`, which should say when and why it changed and name no agent. Then check the two reworded sentences in `docs/CONTRIBUTING.md:43` and `.sdlc/SDLC.md:110`. The change touches no published interface.

- IMPACT: none — this repo's own config changed. No host, script, skill or default moved, and nobody holding the previous release has to do anything differently.

There are no unticked `- [ ]` items in `notes.md` (the file doesn't exist), so no `- UNDONE:` lines are needed.
