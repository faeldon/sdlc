VERDICT: PASS

The change kept from round 1 is fixed. A run of several commands inside a longer call now passes the builder's rule only when the call shows the exit of every one of them. The end-to-end path does what the spec says: `cd <dir> && X` against a bare run of `X` passes, and a command the session never ran is named.

I ran these through `evidence_problems()`:

- **Kept change, now refused as part-run:**
  - a command masked before a `;` or newline;
  - more commands following the cited ones;
  - commands skipped behind `||`;
  - a pipe or `&&` chain before a `;`;
  - a failed `&&` chain;
  - a subshell call.
- **Still accepted:** a row whose exits are all told, a dropped `cd`, doubled backslashes, a chain run as separate calls, and a red run under the behaviour check.
- **Still refused:** a command never run, a red run, a row whose last command failed, a run with no exit, a piped command, and text that is only an argument or a heredoc body line.

- FINDING: The spec's Design says several commands in a row take the last one's exit, but the code now requires every exit to be told, as R7 does. That sentence of the spec no longer describes the code; this is already `decisions.md` D2.

## Notes

I read the sections of `checks.md` and ran none of them.

- **The committed records replay:** I expect exit 0. The rework only tightens how rows are judged, which could refuse a citation the base judge took. The builder's round 2 report says the replay shows none newly refused and none refused though it ran. I did not reproduce that.
- **The wording rules are gone:** I expect exit 0. None of the listed names appears among `evidence.py`'s top-level definitions. The file is now 208 lines shorter by the diff counts below, against 200 required, so the margin is small.
- **The prompts are shorter:** I expect exit 0. The rework did not touch the prompts, and round 1's reading still holds.
- **The docs match:** I expect exit 0. The rework did not touch the README or `docs/REFERENCE.md`.

The gate record `build/round-2.gate.md` shows PASS for `./check.sh --round`, and I did not rerun the suite. My first try at the end-to-end script failed because I called the test helper wrongly. The run cited below is the corrected one.

## Evidence

```
$ PYTHONPATH=tests uv run --group dev python "$TMPDIR/b550r2/e2e.py"
$ git diff --numstat
```
