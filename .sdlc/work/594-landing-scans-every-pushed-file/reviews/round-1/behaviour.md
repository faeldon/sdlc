VERDICT: PASS

- FINDING: The build scans only the terms in `.sdlc/terms.local` outside the change folders. The intent's Outcome says the same shapes as well (`DEFUSE`). The builder filed this as `decisions.md` D1 (default: spec), and I haven't raised it again. If the person picks "patterns and terms", `pushed_leaks()` needs that one change before landing.

## Notes
- `checks.md` doesn't exist for this Tier 1 change, so there are no acceptance checks to read or predict.
- The spec names no separate end-to-end command, so I ran the test the Outcome describes, which lands a change through a stand-in remote gate.
- I did not run the full suite. The gate record `build/round-1.gate.md` says GATE: PASS (`./check.sh --round --remote`, exit 0, tree unchanged).
- I read `pushed_leaks()` and found no problems. It lists the tracked files changed since the merge base with the base branch (`diff --name-only -z --no-renames --diff-filter=d`). It leaves out files under a change folder and skips files that are gone or not UTF-8. It reports `<path>:<line>` only, and it reads nothing when the main checkout has no terms.

## Evidence
I ran `uv run --group dev pytest tests/test_train.py -q -k "pushed_file or leak" -n 1`, and all 6 tests passed. That includes `test_a_term_in_a_pushed_file_is_a_red_landing_gate`. The test has two cases:
- **With the term** (in a doc, from a scratch terms file in the main checkout, through a remote gate that would pass): the gate is red with nothing run, and it names the file and line.
- **Without the term:** the change lands.

The diff matches the Approach. `leak_lines()` now returns both lists, and `_leak_output()` word the non-folder hit as a fix in the change's code or docs, with no `defuse`. I did not run the whole suite or the checks.
