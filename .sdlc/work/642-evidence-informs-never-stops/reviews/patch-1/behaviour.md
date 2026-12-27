VERDICT: PASS

The round fixes the flagged check. Its first line is now narrowed to the judge's own names, and the `\b` is gone.

## Notes
I read every check in `checks.md` and did not run any of them.

- **The citation judge is gone:**
  - Line 1 searches `plugins/factory/scripts` only, for the judge's `def`s and the `CITED_*`/`SHAPE_*` constants. It no longer reaches `scripts/sdlc.py`'s `CITED_EXTS`, `CITED_TOKEN_RE`, `CITED_NAME_RE` and `CITED_LINE_RE`.
  - Line 2 searches `scripts/` for the judge's exact names only.
  - Each pattern ends on `\(` or on a space or `:`, so GNU and BSD grep read it the same way.
  - Each grep line now ends in `|| exit 1`. Before, only the last command's exit counted under `sh -c`, so the first three lines decided nothing.
  - I expect it to pass. My own greps for the same names found no matches in `plugins/factory/scripts` or `scripts/`. `factory.py` has no `evidence.CITED_…` references, and `evidence.py` is 870 lines, under the 1200 limit.
- **The other two checks:** The builder added `|| exit 1` to *No prompt asks for a citation* and *The docs drop the citation judge*. This is the same fault and doesn't change what they assert. I read them as unchanged in meaning, and I expect both to pass. I did not check the docs wording.
- **Gate:** The gate record is `build/land-1.gate.md`, and the train gates this round at its tip. I did not rerun it.

## Evidence
I read `build/patch-1.md` and the first check in `checks.md`. I ran three read-only greps of my own (not copied from the check) over `scripts/` and `plugins/factory/scripts`, using the judge's names. I also grepped `factory.py` for `evidence.CITED_` and counted `evidence.py`'s lines. All three greps printed nothing, and `wc -l` printed 870. Tracked files differ from the opening tree only in the change's own records, and `checks.md` is modified in the working tree. That is consistent with the builder's report that `checks.md` was the only file it changed.
