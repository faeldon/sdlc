- KEPT: behaviour: C1: .sdlc/work/642-evidence-informs-never-stops/checks.md:50: the first line's `CITED_[A-Z_]+` and `scripts` path also cover `CITED_EXTS`, `CITED_TOKEN_RE`, `CITED_NAME_RE` and `CITED_LINE_RE` in `scripts/sdlc.py` (lines 13118-13124), which belong to the context-doc citation reader. The trailing `\b` is also unreliable across regex engines.

## Notes
- I read the check and `scripts/sdlc.py` lines 13118-13154. I ran only read-only `git grep` commands, not the check itself.
- Under `-P` the pattern `^(def )?CITED_[A-Z_]+\b` matches `scripts/sdlc.py:13118`, `:13123` and `:13124`, so the `!` would fail. I didn't see `CITED_LINE_RE` in the `-P` output, but that was only because I cut the output with `head -3`.
- Under macOS `git grep -E`, the same pattern matched nothing (exit 1). The check would therefore pass vacuously, whatever the judge's code looked like.
- The report's fix is right: narrow the path to `plugins/factory/scripts`, name only the judge's own constants, and drop the `\b`.
