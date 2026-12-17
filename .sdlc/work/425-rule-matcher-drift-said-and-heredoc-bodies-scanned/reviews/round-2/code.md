VERDICT: PASS

## Notes

All four changes kept from round 1 were made:
- **Comment backslash:** a backslash ending a comment no longer swallows the next line. Both shapes are test cases, and `run_steps()` returns `new` for each.
- **Quote spanning lines:** lines are gathered until they parse, `RUN_RE`'s matches in the body are added, and your body is a test case that returns `new`.
- **`docs/REFERENCE.md`:** the wording on an unparsed quoted shell heredoc is in.
- **`AGENTS.md`:** `CLAUDE_SEEN` is in the list of factory files core reads.

Nits:
- NIT: scripts/guard.py:420: a line that won't parse is matched with `subcommands()`, so prose like `echo we don't call sdlc.py new here` inside the body reads as a run (from reading the code, not run); a test should pin whichever behaviour is meant {tests S low}
  - Still true this round, and now run: that body returns `['new']`. The match is now `NAMED_RE` on the unterminated tail instead of `subcommands()`, and no test pins it.
- NIT: scripts/guard.py:434: a chunk holding a nested heredoc's opener (`cat <<X`) parses alone with an empty body, so the nested body's lines are then read as commands, and an apostrophe in them can pair with a later one and swallow a run. `cat <<X` / `a 'b` / `X` / `sudo … sdlc.py new x` / `echo c' d` / `echo we don't` / `echo it's` returns `[]`. HEAD returns `[]` too, so nothing is lost, but it is a shape the intent's "whatever precedes it" doesn't yet cover; don't accept a chunk whose heredoc hasn't reached its delimiter {robustness S low}

Done well: the rework reuses `_scan()` for continuations and comments instead of joining lines itself, which removes the cause of the first finding. `CHUNK_LINES` bounds the rescanning, and the `large-shell` case covers it.

What I ran:
- The gate's record for round 2: PASS on `./check.sh`.
- `uv run --group dev pytest -q -p no:cacheprovider tests/test_guard.py -k "quoted_shell_heredoc or other_heredocs or apostrophe or large"`: 18 passed.
- Inline `run_steps()` probes of the round-1 shapes, the prose mention and the nested heredoc, plus the nested heredoc against `git show HEAD:scripts/guard.py` loaded in memory.
