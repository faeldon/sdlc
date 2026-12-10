# 330-agents-shell-on-windows — entries

## [2026-12-10-12] [idea] Count PowerShell's file-writing cmdlets in shell_edits

Left undone by 330-agents-shell-on-windows, carried forward when it landed: `metrics._shell()` misses PowerShell's own cmdlets that write a file (`Set-Content`, `Out-File`, `New-Item`, `Add-Content`): `shell_edits=` stays a lower bound on a Windows host. Worth teaching it once a retrospective shows `PowerShell:` calls on hosts (spec, Alternatives).
See .sdlc/work/330-agents-shell-on-windows/notes.md in its commit.
Raised 2026-12-10.

## [2026-12-10-13] [idea] Replace the assumed PowerShell stream fixture with a real Windows capture

Left undone by 330-agents-shell-on-windows, carried forward when it landed: `tests/fixtures/stream-powershell-calls.jsonl` is the assumed shape; replace it with a real Windows capture when the person runs the spec's Verification.
See .sdlc/work/330-agents-shell-on-windows/notes.md in its commit.
Raised 2026-12-10.

## [2026-12-10-14] [nit] R8's test uses only a short preview, so it would still pass if the note went in before the 40-line cut, which would drop it from a long upgraded preview; call `build_preview(..., note=SHELL_UNKNOWN)` with a spec over `PREVIEW_LINES` and assert the last line is the note

Raised by the test review of 330-agents-shell-on-windows, round 1: tests/test_factory_agent.py:1634: R8's test uses only a short preview, so it would still pass if the note went in before the 40-line cut, which would drop it from a long upgraded preview; call `build_preview(..., note=SHELL_UNKNOWN)` with a spec over `PREVIEW_LINES` and assert the last line is the note

Theme: tests
Paths: tests/test_factory_agent.py
Cost: S
Value: med
Raised by: 330-agents-shell-on-windows (correctness)
