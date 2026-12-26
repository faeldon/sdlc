VERDICT: PASS

The round does what decision R1 asked. `issue_drop()` reads a drop's reason from a comment only when its association is `OWNER`, `MEMBER` or `COLLABORATOR`, using the same `register_github.TRUSTED` tuple the other readers use.

- **Tracker handoff:** `dropped_issues()` now gives core each comment as `{association, body}` and nothing else. No login reaches core. A missing association becomes `NONE`, so it is untrusted.
- **Callers:** `retro.py` is the only non-test caller, and it passes the result straight to core. I found no other reader of the old comment shape.
- **Docs:** the REFERENCE.md sentence and both docstrings match the new behaviour.
- **Test:** `test_a_drop_s_reason_is_read_from_a_member_s_comment_alone` checks the comment shape, that a trusted comment's reason is read, and that an untrusted comment's reason is not. The builder reports it failing with the filter broken.

## Notes
- Done well: the trust rule reuses the existing constant. The tracker also drops the login, as `_holder()` does.
- Ran: no commands. I read the diff, `patch-1.md` and `decisions.md`, and grepped for `TRUSTED`, `register_github` and `dropped_issues`. I did not rerun the tests; I took the builder's gate record for them.
- NIT: tests/test_archive.py:3636: the test builds its comments with `h.issue` from `issue_history`. Real `gh` replies from earlier changes' dropped issues were not copied in. The new test covers only the filter, which doesn't read agent-written text, so this isn't a finding. {tests S low}
