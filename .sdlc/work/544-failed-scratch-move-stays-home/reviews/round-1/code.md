VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/evidence.py:861: the person's direction R1 in `decisions.md` isn't built. A cited `$ ` command that writes a heredoc and carries on after its `EOF` line still ends at `EOF`. I fed `cited_commands()` the shape `cat > "$S/e2e.py" <<'EOF'` / body / `EOF` / `uv run python "$S/e2e.py"`, and it returned only the text through `EOF`, so the citation can't match the one call that ran it. The real reply has this shape: `reviews/land-1/behaviour.md` in 542's worktree, lines 26 to 38. Make the citation also take the lines after the closing delimiter, up to the next `$ ` line, fence close or `## ` heading, and match that one call with its exit. Decide this against the session's calls, so pasted output under a heredoc citation doesn't break a citation that matches today. A citation that matches no call must still be refused. Add tests with 542's shape and the refused case. R1 names `tests/test_evidence.py`, but that file tests this repo's retro evidence script, so put them in `tests/test_evidence_record.py` and say so in the report. Update the `cited_commands()` docstring too.

## Notes

- **R1's timing:** `decisions.md` was last modified after the builder's report (22:11 against 21:34), so the builder probably never saw R1.
- **The scratch-directory fix:** it does what the intent asks, and I found nothing to change in it.
  - `_scratch()` is narrow: it takes one word, literally under `<tmp>/`, with no `..`, `$`, backtick or backslash.
  - The tests cover the accepted case and every refusal the Outcome names: a successful move with no reset line, another change's worktree and the main checkout.
  - Pinning `BARE_TMP` to `run_records.TMP_MARK` keeps the two from drifting apart.
  - 540's committed record shows the literal `cd <tmp>/…/host && …` shape the tests are built on.
- **Tests run:** I ran these three by name, and all 3 passed:
  - `test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing`
  - `test_a_scratch_move_that_may_have_carried_still_leaves`
  - `test_the_evidence_marks_are_the_factorys`
- **Gate:** I didn't run it. `build/round-1.gate.md` records a PASS with `Scope: round`.
- **Other commands:**
  - `git status` and `git diff`
  - a short `python -c` call to `cited_commands()` with the heredoc shape above
  - `git log`, `git show` and `grep` over 540's and 542's records
