VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:468: "prints the same as its `Machine` line while any step holds slots" is still true of the slots line, but `■ Machine` now also prints with nothing held when the newer-`claude` note is set; a pointer to line 399 would save a reader the doubt {docs S low}
- NIT: docs/REFERENCE.md:571: in a body that won't parse whole, `RUN_RE` is also matched over the whole body, so a plain-form mention in a line that does parse is refused too (`git commit -m "a; uv run --quiet --script /x/sdlc.py new x"` above `echo we don't wait` returns `['new']`, and `[]` without the second line); "as is a mention in the plain form anywhere in that body" would say so {docs S low}

Done well: the change kept from round 2 was made as written (REFERENCE.md:569-573). It covers the unclosed-quote tail and the 200-line bound (`CHUNK_LINES`), and keeps the plain-form rule for every other unparsed line.

Read: `docs/REFERENCE.md:560-575`, `scripts/guard.py` (`_shell_heredoc()`, `_judge()`, `run_steps()`, `RUN_RE`, `NAMED_RE`), `decisions.md`, the `AGENTS.md` diff and `plugins/factory/README.md:465-473`. I ran `run_steps()` on both line orders of the apostrophe body and on a plain-form mention with and without the apostrophe line, under Python ≥3.11 (the system 3.9 can't run the scanner). I did not run the gate or the suite.
