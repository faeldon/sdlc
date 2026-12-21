VERDICT: PASS

The end-to-end path works as the spec describes. In the train fixtures, the check written with `"$SDLC_BASE"` passes before the stack and as stacked. The same check written with `git merge-base` fails as stacked. The 81 selected tests in `tests/test_acceptance.py`, `tests/test_train.py` and `tests/test_land.py` all pass. They cover R1–R8 (base value, `--base`, the train's `on`, the `merge-base` warnings, the landing's details and signal, and the approve part). I expect all three checks in `checks.md` to pass.

## Notes
The gate record `build/round-1.gate.md` is PASS (`./check.sh --round`, exit 0). I did not rerun the gate or the whole suite.

I read each check in `checks.md` and did not run it, then compared its strings with the diff of `builder.md`, `REFERENCE.md` and `ship/SKILL.md`:
- **The builder names SDLC_BASE:** I expect it to pass. All four strings are in `builder.md`, each on a single line:
  - ``names `"$SDLC_BASE"`, quoted, and never `git merge-base` ``
  - ``` `git diff --quiet "$SDLC_BASE" -- <file>` ```
  - `HEAD <base>) sh -c`
  - `compares against the index instead and passes silently`
- **The reference states SDLC_BASE:** I expect it to pass. All four strings are in the acceptance-checks paragraph of `REFERENCE.md`, each within one line: `Every check `accept` runs is told `SDLC_BASE``, `` `accept --base <commit>` ``, `variable is unset`, and ``is warned about (the `warnings` of `checks`, `accept` ``.
- **Ship shows the warnings:** I expect it to pass. Step 1 of `skills/ship/SKILL.md` has both strings: `command, as listed, with each line of the part`, and `` `warnings` naming it, and only then run `sdlc.py accept ``.

I did not run the greps from `checks.md` myself, per the rules. I confirmed by the `sdlc.py checks` listing below that all three parse with `problems: []` and `warnings: []`.

## Evidence

```
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_acceptance.py tests/test_train.py tests/test_land.py -k "base or SDLC or merge_base or warning or stack"
$ git diff $(git merge-base HEAD main) -- plugins/factory/agents/builder.md docs/REFERENCE.md skills/ship/SKILL.md
$ uv run --quiet --script scripts/sdlc.py checks 511-checks-know-their-base
```
