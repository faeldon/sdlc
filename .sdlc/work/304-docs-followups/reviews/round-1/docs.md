VERDICT: CHANGES

- CHANGE: [context] plugins/factory/agents/approver.md:13: it now says "the landing shows it with its own review before a person approves the commit. Nothing reaches `main` on your word". `/sdlc-factory:land` runs no review of its own, because the factory's rounds stand in for ship's (`plugins/factory/skills/land/SKILL.md:21`, `plugins/factory/README.md:73-75`). A clear batch also approves itself with no person asked. Both sentences held for `/sdlc:ship`, and "the landing" made them wrong. Edit lines 12-14 to something like: "`factory.py` writes it to `.sdlc/work/NNN-slug/decision.md`, and the landing reads it: `/sdlc-factory:land` asks a person when the batch carries a risk signal (an ESCALATE is one) and otherwise lands on its own; `/sdlc:ship` shows it with its own review before a person approves the commit." Drop or qualify "Nothing reaches `main` on your word" to match, and keep "you never commit, push, merge or change a file".
- CHANGE: [context] plugins/factory/agents/arbiter.md:53: it now says "since the landing reviews the diff again either way". `/sdlc-factory:land` does not review the diff again: reviewers run there only for a conflict resolved or a fix made while landing. Only `/sdlc:ship`, by hand, reviews it again. This matters because the arbiter uses the sentence to weigh what it drops. Edit it to say that a dropped change gets no second review at `/sdlc-factory:land`, only at `/sdlc:ship` for a change shipped by hand, so "When in doubt, read more before you decide; a dropped change that was real is worse than a kept one that wasn't."

## Notes

- NIT: plugins/factory/agents/arbiter.md:13: "a person reads what you dropped at … `/sdlc-factory:land`'s question" overstates it, and the same phrase is in the reviewers' prompts. The question's `shown` text lists checks, steps, cases, undone notes, decisions, recovery lines and nits, not reviews or dropped findings. The intent asked for this wording, so "can read it in the change's folder at the landing" would be closer. {docs S low}
- NIT: plugins/factory/agents/reviewer-behaviour.md:55: "after a person has seen each one" does not hold under autopilot, which runs checks that pass the read-only list with no person reading them. `reviewer-test.md:52` says the same. {docs S low}
- NIT: plugins/factory/agents/approver.md:3: the description has a stray comma and period, "in the change's worktree,.". It was there before this change, on a line this change rewrote. {docs S low}

**Done well:**
- CONTRIBUTING's own-script list now matches `OWN_SCRIPT_CMDS` name for name and in order, and the new test in `tests/test_registry.py` keeps the two in step.
- The rewrap of `docs/REFERENCE.md`, the factory README and the build skill changes no words. I compared them word by word against `HEAD`, ignoring quote markers.
- The only new lines starting with a Markdown marker are the intended `>` lines of the build skill's two quoted questions.

**Read:**
- The change's `intent.md` and `plan.md`; it has no `spec.md` or `decisions.md`.
- The diff of CONTRIBUTING, the agent prompts and the tests, plus the word comparison for the rewrapped files.
- The relevant parts of `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, the factory README and the land skill, found by grep and targeted reads rather than read end to end.
- `OWN_SCRIPT_CMDS` in `scripts/sdlc.py`, and `cmd_accept()` and `checks_clearance()` in the factory's scripts.

One of my comparison commands hung on a stray `cat` and was moved to the background. I killed it and reran the comparison in the foreground; the notice that it "failed" is from that kill. It wrote nothing.
