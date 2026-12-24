VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/evidence.py:929: the builder's rule now passes a command that never ran. When a citation of several commands in a row sits inside a longer call, only the last command's exit is checked (`_part_exit(parts, last, …)`).
  - `pytest -q; git status` passes against `test -f nope && pytest -q; git status` with exit 0.
  - `pytest -q && echo ok` passes against `true || pytest -q && echo ok`.
  - A newline-joined citation passes against `false && pytest -q\ngit status`.
  - The base judge refuses the first two as never ran; I ran both judges on them. A red `pytest` behind `cd x &&` and before a `;` also reads as green.
  - This breaks R7 ("before a `;`" stops), the Constraint "never read as a pass" and the *Never* boundary.
  - Fix: in `_run_in`, treat a row as told only when `_part_exit` is not None for the last stage of every pipeline unit in the row, not just the last one. Otherwise return it untold, so it stops as `part-run`; the behaviour check is unaffected.
  - R1's present `told` cases (`cd wt; row`, `row && ls`, `row; ls`) keep their results.
  - Add tests with the three calls above, and update the "Several commands in a row take the last one's" sentence in the module docstring.

## Notes

- NIT: plugins/factory/scripts/evidence.py:1010: a citation with two leading `cd`s (`cd a && cd b && X && Y`) is never read as its commands. The form left after dropping one `cd` still matches `LEADING_CD_RE`, so `_chain` is skipped, although R4 and the Design say a non-leading `cd` is a command like any other. It only refuses, never passes wrongly. {robustness S low}
- D1 (`2>&1`) is already on the ledger, so I haven't raised it again.

**Done well**
- One ordered lookup (`_found`) replaces the directory walk and its special cases.
- The new tests use several call shapes for each requirement.
- `replay.py` checks the new judge against real history rather than invented replies. It lists what only the new judge accepts, but it could not have caught the case above, since no committed reply has that shape.

**What I ran**
- I did not run the gate. Its round-1 record is PASS with `Scope: round`.
- I ran no named tests and did not run any `checks.md` section.
- I ran two small probe scripts in `/tmp` with `uv run --group dev python -B`, loading the new judge and the `HEAD` judge. My first run of the second one failed with a TypeError in the probe itself; I fixed it and reran it. Both scripts are removed, and the worktree is as I found it.
