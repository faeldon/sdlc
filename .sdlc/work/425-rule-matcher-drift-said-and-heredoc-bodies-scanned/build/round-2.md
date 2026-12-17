I addressed all four KEPT lines from round 1. Both guard misses the reviewers found are now refused again. The guard tests pass (131), as do the two doc-checking test files, and lint is clean. I left the full suite to the gate.

**Code 1, a comment's trailing backslash:**
- `_shell_heredoc()` no longer joins backslash-newlines itself. It gathers lines and hands each chunk to the guard's existing parser, which treats a backslash-newline as a continuation and ends a comment at its newline, as bash does.
- Matches the plain-form check (`RUN_RE`) finds in the body are now added too, so this path can't lose a plain run.
- I added the `# clean up \` and `cd /tmp  # then \` shapes as cases in `test_a_quoted_shell_heredoc_is_read_line_by_line`.

**Code 2, a quote spanning lines:**
- The body is now read the way bash reads it. Lines are gathered until they parse, and each chunk that parses is scanned as commands.
- A tail that never parses (an unmatched quote to the end of the body) is matched on its text. That match now uses `NAMED_RE`, the guard's first filter, because `subcommands()` can't see across a backslash-newline: the existing `backslash-newline` case failed on it.
- To keep a long body cheap, past `CHUNK_LINES` (200) lines the rest is matched on its text. A new `large-shell` case (12,000 lines with apostrophes) runs in 0.07s.
- I added your `echo 'a` / `b'; … new x; echo 'c` / `d'` body as the `quotes-spanning-lines` case. That test now compares steps as a set, because adding `RUN_RE`'s matches can name a step twice; `decide()` drops the repeat anyway.

**Docs 1, `docs/REFERENCE.md`:** I put in your wording on how an unparsed quoted shell heredoc is read.

**Docs 2, `AGENTS.md`:** I added `CLAUDE_SEEN` to the list of factory files core reads, for `status`'s newer-`claude` note (425).

**Plan:** `plan.md`'s guard entry now describes the read as built. Nothing new in `notes.md`.

**Defaults:**
- Round 1's first default (the call no longer also gets `RUN_RE`'s whole-call match) is narrower now: the heredoc body gets `RUN_RE`'s matches again. Outside the heredoc, the only thing no longer refused is a run-shaped mention inside quotes or a comment, such as `git commit -m "a; sdlc.py new x"`.
- Round 1's second default (the newer-`claude` line on every `start` and `agent` output) is unchanged.

No new decisions this round.

## Evidence

```
$ uv run --group dev pytest -q tests/test_guard.py --durations=3
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --group dev pytest -q tests/test_guard.py tests/test_nothing_local.py tests/test_feature_map.py
```
