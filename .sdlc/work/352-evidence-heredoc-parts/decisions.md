# Decisions

- [ ] D1 (approver round 2, look): `plugins/factory/scripts/evidence.py: _heredoc_end() / command_parts()` — an unquoted heredoc with a body line ending in `\` lets a command that never ran count as run. Fix it before landing.
- [ ] D2 (approver round 2, look): reconsider the approach — Keep the approach and the intent, but fix the trailing-backslash case by hand before this lands, because it lets the evidence check accept a command that never ran.
