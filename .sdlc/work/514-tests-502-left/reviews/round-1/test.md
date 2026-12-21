VERDICT: PASS

I found no changes to ask for. The gate record `build/round-1.gate.md` shows `GATE: PASS` for `./check.sh --round`, exit 0. I did not run `checks.md` or any gate command.

## Notes

- **R1 and R2:** `test_a_seeds_preview_names_the_docs_round_its_question_names` has three cases: `sensitive`, `none` and `equal`.
  - It takes the question's text from `out["details"]` and the preview's `Rounds:` line from `out["preview"]`. It asserts that the clause is in the line exactly when it is in the details, and that this matches the case.
  - The `sensitive` case fails without the new `sensitive=sensitive` argument in `seed_preview()`, because the preview would lack the clause the question has.
  - I ran it with `-k docs_round`: 3 passed.
- **R3 and R4:** `test_the_docs_reviewers_session_prompt_names_its_docs` has five cases: `review`, `land-review`, `reask`, `land-reask` and `code`.
  - It records the argv that `cmd_agent` hands to `_claude` and checks the argument after `-p` against a literal `DOCS_TEXT` written in the test, not built by `docs_prompt()`.
  - The `code` case asserts that neither ` Docs: ` nor `Stale lines:` is in the prompt.
  - Only `review` runs the real `_task()`. The other three stand in for it, as the spec allows.
  - I ran it with `-k session_prompt`: 5 passed.
- **R5 to R9 and R11:** the notes' table has 58 rows with all four verdicts. Each `rewritten` row has a `mutation:` with `→`, and the `kept: outside the harness` rows have the one `- [ ]` carry line. The `checks.md` section `## Every board page-text test has a verdict` enforces these rules mechanically. Its logic is sound: it takes the base file through `ast`, requires a row for each test, requires `needs_node` and a harness call in the test that runs it, and requires `portable` to be kept unless the row says `node only`. I expect it to exit 0.
- **R10:** `## The board's page is unchanged` runs `git diff --quiet "$SDLC_BASE" -- scripts/board.html`. `git status` shows `scripts/board.html` untouched, so I expect it to exit 0.
- **Not checked:** I did not repeat the R7 mutations.
- **Test commands I ran:**
  - `uv run --group dev pytest tests/test_factory_seed.py -q -k docs_round -p no:cacheprovider`: 3 passed.
  - `uv run --group dev pytest tests/test_factory_docs.py -q -k session_prompt`: 5 passed.

- NIT: tests/test_factory_docs.py:296: the landing and reask cases stand in for `_task()` with a fixed head, so they don't cover how those tasks build their prompts. The spec allows this. {tests S low}
