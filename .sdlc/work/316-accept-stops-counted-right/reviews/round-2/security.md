VERDICT: PASS

## Notes

- Round 1's kept change was made. `docs/REFERENCE.md` now adds the clause word for word after the `By: autopilot` one: "a loop's attempt recorded before its `By:` line existed can't be told from a person's, and is counted". The text it qualifies, that a loop's attempt isn't counted, now matches what `landing_accepts()` does with older records.
- No new trust boundary. The rework touched only docs, so there is no new input or exposed path and nothing destructive.
- Still true from round 1, and raised again: `_accept_by()` (factory.py:8510–8518) still labels an attempt by the env marker alone, and its docstring doesn't say the label is self-reported.
- NIT: plugins/factory/scripts/factory.py:8510: `_accept_by()` labels an attempt by the env marker alone, unlike `autopilot_running()`, which also checks the lock is held; a docstring line saying the label is self-reported and only counted, never trusted for a verdict, would stop a later reader from leaning on it {docs S low}
- Medium/Low: none. One small thing: the rewrapped paragraph leaves line 1674 (`` `By:` line existed … `` through `` `DEPTH: full` ``) past the file's wrap width. That's style only, not a finding.
- What I checked: `git diff -- docs/REFERENCE.md`, and `_accept_by()` and `cmd_accept()` in factory.py. I ran nothing else. The gate record is the script's, so I didn't run the gate.
