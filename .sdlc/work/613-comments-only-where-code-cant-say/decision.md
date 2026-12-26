DECISION: READY

**Why:** Both code and docs reviewers passed round 1 with no open CHANGE items. The builder's prompt gains a **Comments.** rule and the code reviewer's readability pass gains a matching check. One test pins both, and the builder showed it fails when either prompt loses its wording. The factory's full check passed, and nothing departs from the intent. There is no `notes.md` or `decisions.md`, so no undone items or open decisions.

**Open items:** none.

**Decisions to confirm:** none.

- SHOWN: tests/test_skills.py:1280 — the code reviewer's only note is a style nit: the new test's docstring opens with "613:" as a change number, as other tests in that file do. It is recorded only and needs no action.
- SHOWN: The builder wrote no `plan.md`, because the intent is Tier 1 and the prompt wrongly called it Tier 2. The build followed the intent's Approach.

**For the person at ship:** Look first at the new **Comments.** paragraph in `plugins/factory/agents/builder.md`, which sits after "Test behaviour, not implementation". Then look at the readability-pass check in `plugins/factory/agents/reviewer-code.md` and `test_a_comment_is_written_only_where_the_code_cant_say_it` in `tests/test_skills.py`. No published interface is touched, and no reply shape, verdict or mend cause is added.

- IMPACT: patch — factory builds from the next one on write fewer needless comments, and the code reviewer asks for the removal of any the change adds. Nothing anyone holding the previous release must do differently.
