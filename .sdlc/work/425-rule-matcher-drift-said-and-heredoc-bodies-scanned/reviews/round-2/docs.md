VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:569: it says a quoted shell heredoc whose body won't parse whole "is read line by line, and a line that still won't parse is matched on its text, a mention included". The rework changed `_shell_heredoc()` to gather lines until they parse, so an unclosed quote takes every following line into the text-matched tail, including lines that parse on their own. `run_steps()` returns `['new']` for the body `echo we don't wait` / `git commit -m "after sdlc.py new x"` and `[]` for the same two lines in the other order. A chunk that passes `CHUNK_LINES` (200) lines is matched on its text too, with the rest of the body. Edit the sentence to: "A quoted heredoc fed to a shell whose body won't parse whole (an apostrophe in prose) is read as the shell reads its script, lines gathered until they parse; from a quote that never closes to the end of the body (or past 200 gathered lines) it is matched on its text, a mention included."

## Notes

- NIT: plugins/factory/README.md:468: "prints the same as its `Machine` line while any step holds slots" is still true of the slots line, but `■ Machine` now also prints with nothing held when the newer-`claude` note is set; a pointer to line 399 would save a reader the doubt {docs S low}

Done well: the AGENTS.md edit kept from round 1 is made and names `CLAUDE_SEEN` in the list of what core reads of the factory's files. `guard.py`'s module docstring was updated with the rework and mentions the unterminated tail.

Read: the diff of `AGENTS.md`, `docs/REFERENCE.md` and `scripts/guard.py`, `intent.md`, `decisions.md`, and the relevant passages of `plugins/factory/README.md`. I ran `run_steps()` from the worktree's `scripts/guard.py` under Python 3.13 on the bodies above. I didn't run the gate or any tests.
