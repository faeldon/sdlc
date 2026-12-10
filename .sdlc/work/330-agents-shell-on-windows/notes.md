# Notes

- [x] `metrics._shell()` misses PowerShell's own cmdlets that write a file (`Set-Content`, → seed: 2026-12-10-12
  `Out-File`, `New-Item`, `Add-Content`): `shell_edits=` stays a lower bound on a Windows host.
  Worth teaching it once a retrospective shows `PowerShell:` calls on hosts (spec, Alternatives).
- [x] `tests/fixtures/stream-powershell-calls.jsonl` is the assumed shape; replace it with a real → seed: 2026-12-10-13
  Windows capture when the person runs the spec's Verification.
