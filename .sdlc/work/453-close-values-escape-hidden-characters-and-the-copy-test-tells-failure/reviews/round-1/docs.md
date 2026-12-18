VERDICT: PASS

No doc says something false after this diff, and nothing in it needs a new doc line.

- The change adds escaping of Unicode Cf, Zl and Zp characters to `_close_value()`, and its docstring already says so. It also adds a test, and splits the board's Copy browser test into a success case and a failure case.
- A grep of `docs/*.md`, `README.md`, `AGENTS.md` and `plugins/factory/README.md` for `_close_value`, `ensure_ascii` and `json.dumps` found no mention of the old rendering.

## Notes
- No stale lines were named in the prompt.
- Done well: the docstring states the escape format, including `\UXXXXXXXX` past the BMP, and the rule that a value holding none of these characters renders as before.
- I read `intent.md` and the diff of `landing.py`. I grepped the four named docs and the factory README. I ran nothing else.
- I did not read the two test diffs line by line. They are not docs, so this doesn't change the verdict.
