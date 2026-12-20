DECISION: ESCALATE

**Why:** All five reviewers returned PASS in round 1, R1–R9 each have code and tests, and the round gate is green. The only open item is D1. It is a policy default about whether the approval question should warn when agents run in a permissive mode. It touches the sensitive `landing.py` path, so I can't settle it and can't carry it to the landing as a CONFIRM.

**Open items:** None are CHANGE items. The nits below are minor and none would stop a later run.
- code: `build/SKILL.md` has lines wrapped too wide, and `dialog_answers()` types `typed_only` as `list` but defaults it to a tuple.
- test: the R1 clause check in `test_short_questions.py` is weaker than the exact-equality assertion above it.
- docs: three README wording nits.
- security: `short_question()` doesn't flatten a newline in a signal's text.

**Decisions to confirm:**
- ESCALATED: D1: This is a policy call: whether the short build and seed question should show a `⚠ ` line when `factory.toml`'s `mode` is `bypassPermissions` or `dontAsk`. The approved spec's R3 leaves the permission mode out, but the person may want to know that agents running with no permission prompts is now one answer away.
  - OPTION: no, keep R3 as written — the short form stays the same on every run, and only the base branch sets the mode, so a change can't widen its own agents. The cost is that someone who never opens the details never sees that agents run with no permission prompts.
  - OPTION: add a `⚠ ` line only when the mode is `bypassPermissions` or `dontAsk`. It is a cheap test of a value `start` already has, and R3's fixture uses the default mode, so its test still passes. The cost is one more line on every run in such a repo, which works against "the same on every run stays out".
  - WHY: the person sets the mode on the base branch on purpose, and the approved spec names the permission mode as something to leave out. The person should still hear that this is now one answer away.

**Every other reason you escalate for:**
- ESCALATED: look: plugins/factory/scripts/factory.py: `start` question, the permission mode — D1 is a policy default that only the person can decide.
  - RISK: low: agents may run unprompted in a permissive-mode repo without the short question saying so, though the details still show it.

**What the person should see at the landing:**
- SHOWN: `close_cleanup` and `git.push` appear only in the landing's details, not in its short form. Both come from the base branch's own settings and run behind the same yes, which fits R3's rule.
- SHOWN: A yes approves the details whether or not they were opened. `show the details` approves nothing, and the digests (`run_digest()`, `SEED_SHOWN`) are unchanged.

**PERSON:**
- PERSON: Run `start --for build` once in a repo with a check, a UI setup and a `worktree_setup`. Then confirm the `⚠ ` lines read the way you want. The docs reviewer didn't verify the short form against `factory.py`'s output.

**For the person at ship:** Look first at `plugins/factory/scripts/landing.py` (`land_short()`, `land_signals()`), `factory.py` (`ask_fields()`, `dialog_answers()`, `build_short()`, `seed_short()`) and `holding.py` (`held_lines()`). Then read the WAIT wording in the build and land `SKILL.md` files. I found no published interface that wasn't already approved. R3 and `intent.md` cover the question's shape.

- IMPACT: patch — the factory's approval questions get shorter and the full terms stay one answer away, with no new capability and nothing anyone has to do differently.

There is no `notes.md` in the change folder, so no UNDONE lines are needed.
