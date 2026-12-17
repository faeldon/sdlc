VERDICT: PASS

## Notes
- The docs change kept last round is made. `docs/REFERENCE.md:2183-2186` lists the four PowerShell cmdlets and excludes `New-Item` of a directory.
- The `ac` and `ni` aliases are documented as counted only in a PowerShell call, which matches the reworked code (`PS_WRITE_ALIASES`, gated on `tool == "PowerShell"` in `scripts/metrics.py:899-900`).
- Done well: `_shell()`'s docstring dropped the old sentence naming `Set-Content` and `Out-File` as missed, so the code's own description and REFERENCE.md agree.
- I read `intent.md`, `decisions.md`, the diff of `docs/REFERENCE.md` and `scripts/metrics.py`, and REFERENCE.md around lines 2170-2196. I grepped the repo outside `.sdlc`, `.claude` and `tests` for `shell_edits`, `PS_WRITES` and `Set-Content` and saw no other doc defining the counted shapes. I ran no tests or gate.
