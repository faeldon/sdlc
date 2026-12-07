DECISION: READY

**Why:** All three round 2 reviews pass, and the two false sentences that round 1 kept (in `arbiter.md` and `approver.md`) are fixed. I read the new `approver.md` text and grepped the new `arbiter.md` lines. The round 2 gate record shows `./check.sh` passing, and the new test covers CONTRIBUTING's own-script list. There is no `decisions.md`, and nothing in the reviews suggests the intent was wrong.

**Open items:** no CHANGE is unresolved. These nits were set aside as minor in `findings.md`:
- `approver.md:3` has a stray "worktree,." in its description (code, docs). The docs reviewer says it was there before this change.
- `reviewer-behaviour.md:55` and `reviewer-test.md` say a person has seen each check before it runs, which does not always hold (code, docs).
- `arbiter.md:13` and the reviewers' prompts say a person reads their work at the landing's question, but the question does not show reviews or dropped findings (docs). The intent asked for this wording.

**Decisions to confirm:** none.

**For the person at ship:**
- Look first at `plugins/factory/agents/approver.md` (lines 10–16) and `arbiter.md` (lines 52–54). They now describe when a person is asked and when a diff gets a second review.
- The builder narrowed the second pattern in `checks.md` during round 2, so that the correct hand-ship clause would not trip it. The builder reports that it still fails against the base commit's files. The reviewers read the checks but did not run them.
- The rewrap of `docs/REFERENCE.md`, the factory README and the build skill changes no words, by the reviewers' comparisons.

- IMPACT: patch — the docs and agent prompts that ship with the plugin are more accurate, and nothing a skill or the script does changes.

- UNDONE: `plugins/factory/agents/builder.md` still quotes `templates/checks.md`'s note, which says `/sdlc:ship` reruns the checks; a factory change's checks are rerun by `/sdlc-factory:land`'s `factory.py accept`. The note is the template's own text, so a rewording belongs in the template (and the builder's copy beside it), not here. → seed: Name the factory's landing in the checks.md template note
- UNDONE: `tests/test_skills.py` reads the build skill's quoted question by dropping its `>` markers in two tests; a shared helper would serve any other test that reads a wrapped `>` quote. → dropped: only two tests in one file need it, so a helper is not worth a change of its own
