VERDICT: PASS

The seed fix, both new factory tests and the board rewrites all hold up. I found nothing that needs rework.

- **R1/R2 (seed preview):** `cmd_seed_start()` now computes `sensitive` once and gives it to the question, the hold's digest and `seed_preview()`. `seed_preview()` passes it on to `build_preview()`. The new test covers the three cases: sensitive, no list, and equal rounds. I removed the `sensitive=` argument by hand and ran the test. The `sensitive` case failed on the preview's assertion, as the spec says it should. I put the line back.
- **R3/R4 (docs prompt):** `test_the_docs_reviewers_session_prompt_names_its_docs` runs `cmd_agent` with a stand-in `_claude`. It checks the literal docs text for the four reviewing tasks and checks that the code reviewer's prompt has none. The expected string is written out in the test, not built by `docs_prompt()`. The `review` case runs the real `_task()`.
- **R10 (board page unchanged):** `scripts/board.html` has no diff.
- **R5–R11 (board tests):** `notes.md` has 58 rows. Each rewritten row names a mutation with `→`, and each kept row says why. The one unticked `- [ ]` line for the outside-the-harness leftovers is present. The round-1 gate record is `GATE: PASS`.
- **Not run:** I did not run `checks.md`, and I did not run the whole `tests/test_board.py` file. The only tests I ran were the eight factory seed and docs tests, in the foreground.

## Notes
- NIT: plugins/factory/scripts/factory.py:12263: `sensitive: list[str] = ()` has a default that isn't a list. Use `Sequence[str]` or `tuple[str, ...]`. {style S low}
- Done well: the table's detail lines name a real mutation for each rewrite. Each removed row names the tests that went red on the rule.
- Ran: `pytest tests/test_factory_seed.py tests/test_factory_docs.py -k "docs_round or session_prompt"` (8 passed), plus the one-line revert described above.
