VERDICT: PASS

## Notes

The rework only changes text in `plugins/factory/skills/land/SKILL.md`. No code, trust boundary, command, permission rule or write is added or moved, so I found nothing exploitable to raise in this round.

**The change kept last round is done.** The Step 2 paragraph at lines 191–197 is now wrapped at 90–97 columns. The line of about 160 characters from round 2 is gone. That also clears my round-2 nit at `plugins/factory/skills/land/SKILL.md:193`, so I don't raise it again.

**Security points I re-checked on the reworked text:**
- **Permission rule.** Step 2 adds a `land-check <NNN…> --asking` bash block. The skill's existing rule, `Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py land-check *)` at line 10, covers it. The rule uses the literal script form and no new or wider grant is added.
- **What the text says about the write.** It says the `--asking` write is "in the git common dir, never a checkout". That matches the code. `write_shown()` in `landing.py:1028` still refuses an agent's session (`AGENT_SESSION_ENV`, line 1060) and a running autopilot (`autopilot_running`, line 1065). The skill text doesn't loosen either guard.
- **Prompt as boundary.** The text says to ask only from that run's output and never to word the question by hand. It also says a refusal is a stop and that `clear` true approves itself only as Step 1 says. This keeps the script's question as the approval surface, so the prompt is not the only control.
- **Details path.** `show the details` still "writes nothing and approves nothing" and reuses the same `--asking` output, so it never runs a second recording write.

**Pre-existing, style only, not this rework's.** `plugins/factory/skills/land/SKILL.md:223` is 104 columns. It is an unchanged context line in the diff, so I don't raise it.

**What I checked and ran:**
- `git status`
- `git diff -- plugins/factory/skills/land/SKILL.md`
- an `awk` check of line lengths over the reworked lines
- a `grep` for the allowed-tools rule and for `write_shown`'s guards in `landing.py`

The gate record `build/round-3.gate.md` reads `GATE: PASS` (`./check.sh --round`, Scope: round, exit 0). I didn't run the gate myself.
