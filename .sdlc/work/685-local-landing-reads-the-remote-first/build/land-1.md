I merged the two conflicted files, but the 685 tests in `tests/test_base_pull.py` still fail (37 failed, 50 passed). The cause is a name clash in `scripts/closing.py`, which I can't edit. I left it alone.

## Report

**`AGENTS.md`, the "Writes before a WAIT" paragraph.**
- From the base (683): `pull-base` alone, which a factory train's begin runs after the landing's yes under `land = "pr"` (683).
- From 685: close and release also make the same pull, after their yes and inside its approval rather than as exceptions (`closing.landing_pull()`, 685).
- I combined them in one sentence: the base's `pull-base` wording, then 685's clause on close and release, and then the rest of the paragraph unchanged.

**`tests/test_base_pull.py`.**
- Both sides only added tests at the end of the file, so I kept both blocks: the 683 `pull-base` tests first, then the 685 tests, with two blank lines between them.
- I removed the conflict markers.
- I didn't change the 683 tests, and the 685 tests were already in the file.

**What I couldn't resolve (the failures).**
- `scripts/closing.py` now has two functions named `_landing_refusals`, at about lines 1611 and 2981.
  - 685's version (line 1611) reads the remote's base before close's merge.
  - The base change 682 added a different function with the same name (line 2981). It checks the issue number, other changes' open deploys, carried commits, output gaps and the register plan.
- The later definition wins, so 685's remote reading never runs and `report["pull"]` is never set. That makes the 685 landing tests fail (for example `test_a_landing_reports_the_pull_in_one_shape` with `KeyError: 'pull'`).
- The fix is to rename one function and its call sites in `scripts/closing.py`, for example 685's to `_remote_refusals`. Doing it needs someone allowed to edit that file, because I may only edit the two conflicted files.
- Some call sites may use both names, for example `_proposal_refusals` at line 2978, which calls the 682 one.

## Evidence

- `grep -c` for conflict markers in both files: 0 in each.
- `uv run --group dev pytest -q tests/test_base_pull.py -n 2`: 37 failed, 50 passed.
- The same file with `-x`: it stopped at `test_a_landing_reports_the_pull_in_one_shape[check-current]` with `KeyError: 'pull'`, after 36 passes.
- `grep -n "_landing_refusals" scripts/closing.py`: two `def`s, at lines 1611 and 2981. Reading the code at those lines showed they do different jobs.
- I ran no full suite and no other git commands beyond reads.
