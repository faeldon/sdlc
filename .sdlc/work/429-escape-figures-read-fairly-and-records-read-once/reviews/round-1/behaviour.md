VERDICT: PASS

The spec names no command a person would run, so I ran the closest path: the change's own tests for each new reading. These cover the by-close escape rate, the 28-day version horizon, the `names` reading of findings, and the retro memo. They all pass.

## Notes
- **Spec path:** none. The new readings live in `bugs_retro()`, `render_report()` and `retro()`, so the tests are the closest exercise.
- **Gate:** the gate record `build/round-1.gate.md` for this round reads `GATE: PASS` (`./check.sh`, exit 0). I did not rerun it.
- **Run first, then quoted:** two commands were blocked and didn't run on the first try.
  - Two shell calls exited 75 because the machine's slots stayed short; the same `grep` ran on a later try.
  - One `pytest` call was refused because a hook changed its input. I reissued it unchanged and it ran.
- **Check *Escape findings read by names*:** I expect it to pass. In `docs/REFERENCE.md` and `skills/retro/SKILL.md`, I counted one hit each for "each finding marked `names` when the bug" and for `on_paths` followed by "shares a file". The skill also holds "no finding that `names` it" once. I ran those greps myself, not the check's script.
- **Check *Profile recorded*:** I expect it to fail. I ran its awk pipeline on `notes.md` and it exited 0, which passes. The pipeline needs `### Before` and `### After` headings, each followed by a `| **total**` row, under `## Git reads per retro()`. The notes file holds both.
- **Pre-run state:** nothing in the worktree was changed by me.

## Evidence

```
$ uv run --group dev pytest tests/test_bugs.py -q -k "by_close or horizon or version or names or fixed_bug or older or report_names or without_two" -n 1
$ uv run --group dev pytest tests/test_retro.py -q -k "memo or evidence_runs or retro_commit_never" -n 1
```
