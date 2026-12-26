VERDICT: PASS

## Notes
- `checks.md`: the change has none, so there was nothing to read or run.
- The spec names no end-to-end command. This is a Tier 1 change to two prompts and a test, so I ran the test that pins them.
- The builder's rule is in `builder.md` as a `**Comments.**` paragraph. It names the three allowed kinds, which are an external reference, a constraint the code can't show, and a pointer to the requirement. It names the three refused kinds, which are restating the code or a docstring, history or narration, and a shortcut's justification. A shortcut's reason goes to a `- DECISION:` line or `notes.md`. It runs 6 lines, so it stays short.
- The code reviewer's readability pass in `reviewer-code.md` asks for a `CHANGE` line, "never a nit", for each added comment outside the three kinds. It also says comments already there are left.
- Nothing adds a reply shape, verdict or mend cause.

## Evidence
I read the diff from the rebase base `15d3856`. It touches the two agent prompts, `tests/test_skills.py`, and the change's own records. I read the round-1 gate record and the landing gate record, `land-1.gate.md`. Both are green, and the landing gate ended with "Validation passed". I did not rerun the gate. I ran only `uv run --group dev pytest tests/test_skills.py::test_a_comment_is_written_only_where_the_code_cant_say_it -q`, which passed (1 passed). Its assertions match the intent's Outcome: the builder's three allowed kinds, three refused kinds, `DECISION` and `notes.md`, and the reviewer's "each comment the diff adds", `CHANGE` line, "never a nit" and "comments already there are left".
