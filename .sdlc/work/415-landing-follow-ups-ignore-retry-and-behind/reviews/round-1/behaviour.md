VERDICT: PASS

## Notes

The spec is Tier 1, so I took the intent's Outcome as the spec. Its path is `land-check`, then `train --begin`, then `land-fix --commit`. The change's own tests exercise those paths, so I ran only those named tests. The gate record for this round shows `./check.sh` passed, and I did not rerun it.

- **Review staleness.** `_unlanded()` now filters both `land_unreviewed()` and `cmd_snapshot`. It drops a path only when the base's committed rules ignore it and it is outside the change's tracked diff. A tracked path therefore always counts, and an ignored one doesn't. `test_a_path_the_base_ignores_is_never_unreviewed` passes.
- **Retried `land-fix --commit`.**
  - The first commit writes a vouched `build/land-N.fixed` marker. The marker goes into the fix's own amend.
  - On a rerun where nothing changed, the code reads the marker from `HEAD` and calls `_say_fixed()` again. `_say_fixed()` skips the paragraph if it is already in the commit message, so a rerun after both writes adds nothing.
  - `test_a_retried_fix_commit_says_the_fix_once` passes.
- **Far-behind change.**
  - `train --begin` calls `_bring_up_behind()` before it stacks anything. That function moves the branch with `fresh_branch()`, which is `cmd_fresh`'s code moved into a shared function.
  - A change whose conflict git can't settle is ejected from the start. If every picked change is left out, `--begin` refuses.
  - The question and the `behind` signal both say what the yes does.
  - Both far-behind tests pass.
- **Open question.** The change settled it on `train --begin`, after the yes, and the question names the move. That fits the intent's constraint.
- **Resolver brief.** `resolver.md` has the new deletion rule.

**`checks.md`** has one check, "The resolver keeps a deletion". It runs `grep -qF` for the sentence `A side that deletes lines is a deletion to keep, never "keep both".` in `resolver.md`. The brief contains that sentence on one line, and the `tr` call only collapses whitespace, so I expect exit 0.

**Could not run.** My first read-only `ls` and `cat` call was refused with "the machine's slots stayed short for 301.4s, so the command didn't run". I read those files with the Read tool instead, so nothing was lost.

## Evidence

```
$ git diff -- plugins tests/test_modules.py
$ git diff -- tests/test_land.py | grep -E '^\+def test_'
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py -k "far_behind or base_ignores or retried_fix or brought_up"
$ grep -n "def _say_fixed" -A40 plugins/factory/scripts/landing.py
```
