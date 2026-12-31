VERDICT: PASS

## Notes

The round-3 rework touched only `plugins/factory/README.md`. It adds no trust boundary, input path, secret or destructive step, and it changes no code.

**The two changes kept last round are both done:**
- "A busy file no process holds stops nothing." now comes right after "...and a later tick carries on." The paragraph around it is rewrapped within the file's 100-column width.
- The cancel text near line 2184 is rewrapped within the width. It now says that a loop which reads the cancel within `CANCEL_WAIT` makes `--cancel` report the run as cancelled (`CANCEL_DONE`), and that `nothing cancelled` is said only of a run that ended for another reason.

**What I checked:**
- The README claims match the code. `CANCEL_WAIT = 2.0` is at `autopilot.py:65`. `CANCEL_DONE` is at `:71` and is emitted at `:2253`. The breakaway fallback (`_breakaway()` and the `alone` flag) is at `:2303` and `:2340–2355`.
- I measured line widths with `awk`. Neither rewrapped block has a line past 100 columns. The long lines `awk` still lists (for example lines 85 and 150) are outside this rework.
- The round-3 gate record is green: `./check.sh --round --remote`, `Scope: round`, exit 0.
- I did not raise the settled code points from round 2 again.

**My round-2 nit is still true** (the fallback at `:2348` still catches every `OSError`):

- NIT: plugins/factory/scripts/autopilot.py:2340: the Windows breakaway fallback catches every `OSError`. Matching only the job refusal (`winerror` 5, access denied) would keep `alone=False` from being reported wrongly when the interpreter is missing {robustness S low}
