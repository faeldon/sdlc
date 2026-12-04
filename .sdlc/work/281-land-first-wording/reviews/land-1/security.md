VERDICT: PASS

## Notes

This change has no security surface. Every code and doc edit in `git diff 575b71d2…HEAD` is wording:

- The two READMEs, the `build` and `land` descriptions, `decide`'s and `status`'s SKILL.md, and `factory.py` (the docstring and help text of `ready`) now say "ready to land" and name `/sdlc-factory:land` as the hand-off.
- One test is added to `tests/test_skills.py`.

**Trust boundaries:** none crossed or changed. The `ready` command's name, behaviour and output are the same. Only its help string and docstring changed, as the intent's Constraints require.

**STRIDE, in short:** nothing new to spoof, tamper with, deny, leak or escalate.
- No input parsing, subprocess, path handling, permission rule, `allowed-tools` entry or WAIT was changed.
- The new docs say `/sdlc-factory:land`'s approval "approves itself only when no change in it carries a risk signal". That matches what the docs already said about the train's self-approval, and it doesn't weaken the rule that risky changes need the person's approval.
- `/sdlc:ship` stays the documented path for a change that land refuses. That includes the irreversible-path case in land's "Not for" clause, which is unchanged.

**The new test:** it uses a fixed regex on files in the repo, with no untrusted input. Its `split(...)[1]` raises an IndexError if the README heading is renamed. That is a robustness issue, not a security one, and the gate catches it.

**Landing round:** the one conflict, in the `description:` line of `land`'s SKILL.md, keeps 275's "the one the person gives" clause, and adds 281's one-word edit on top. No security wording was lost.

**Change artifacts:** I searched every added line under `.sdlc/work/281-land-first-wording/` (evidence, gate record, run logs) for token, secret and API-key patterns, private-key headers and home-directory paths. None were found.

**What I checked:** the intent, the full diff, `build/land-1.md` and `build/round-1.gate.md` (PASS, `./check.sh`, exit 0). This landing round left no `build/land-1.gate.md` record. The landing record says it ran only `pytest tests/test_skills.py`, and the script runs the gate at the train's tip. I didn't run the gate myself.
