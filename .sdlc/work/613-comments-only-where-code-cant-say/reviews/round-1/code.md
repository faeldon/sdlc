VERDICT: PASS

## Notes
- The change meets each Outcome item. `builder.md` gains a **Comments.** rule that names the three allowed kinds and the three refused ones, and sends a shortcut's reason to a `- DECISION:` line or `notes.md`. `reviewer-code.md`'s readability pass asks for a `CHANGE` line, never a nit, on each added comment outside the three kinds, and leaves existing comments alone. No new reply shape or verdict was added.
- `test_a_comment_is_written_only_where_the_code_cant_say_it` would fail if either prompt lost its rule. It collapses whitespace before matching, so a re-wrap of the prompt text doesn't break it.
- The additions are small, which respects the constraint on the builder's prompt size.
- NIT: tests/test_skills.py:1280: the test docstring opens with "613:" as a change number. Other tests in the file do the same, so I'm recording it only. {style S low}
- I ran no tests. I read the gate record `build/round-1.gate.md`, whose Attempt 1 shows PASS with `./check.sh --round --remote`, and I read the diff.
