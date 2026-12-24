- KEPT: code: C1: plugins/factory/scripts/evidence.py:861: the person's direction R1 isn't built, so a cited heredoc command that carries on after its `EOF` line is still cut at `EOF` and matches no call; it must match the one call that ran it, with its exit, still refuse a citation matching no call, and have tests for both

## Notes

**Why it's kept**
- `decisions.md` holds R1 as the person's checked direction.
- `git diff` shows no change to `cited_commands()` or `_still_open()`. `_still_open()` closes the heredoc at the `EOF` line, so `cited_commands()` stops reading on there and skips the next line, which doesn't start with `$ `.
- 542's `reviews/land-1/behaviour.md` has that shape: `cat > "$S/e2e.py" <<'EOF'`, the body, `EOF`, then `uv run … "$S/e2e.py"` before the next `$ ` line.
- The builder's report, `build/round-1.md`, doesn't mention R1.

**What I ran:** only reads (`git diff`, `git status`, `grep`, `sed`, `cat`). I ran no test and didn't call `cited_commands()` myself, so that behaviour rests on reading the code. One command didn't run because the machine's slots were short, and I redid it with narrower reads.

**For the rework**
- `factory.py` also calls `cited_commands()`, at line 9873. Check that the longer citation still reads correctly there.
- The tests belong in `tests/test_evidence_record.py`, near `test_a_cited_heredoc_and_the_line_after_it_count_as_run`. R1 names `tests/test_evidence.py`, so the report should say why they went elsewhere.
