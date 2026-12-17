VERDICT: PASS

I found nothing that needs rework, and the gate record (`build/round-1.gate.md`) says `GATE: PASS` with exit 0.

- **R1–R2, R9:** `artifact_gaps()` covers each intent field the spec lists. It also covers a Tier 2's spec and plan, with the factory's plan-writing exemption. `GAP_STEPS` is the single source for every gap's wording, and `tests/test_output_checks.py` pins it to the skill files.
- **R3–R5:**
  - `cmd_sync()` runs the check before it reaches any tracker.
  - `cmd_ship()` runs it before every other refusal and before any write.
  - Close runs it only when the change is shipped and not yet merged, so a resumed close and a dropped change are never refused. Close also reads the entries in `entries.md`.
- **R6:** `entry_problems()` is built from the existing readers. `_inbox_commit()` checks only the entries it adds or changes, so an older broken entry never blocks filing.
- **R7:** `vet` reports each gap as kind `gap`, and it skips the missing or template spec and plan that it already reports.
- **R10:** `git grep` finds no `guard.py` or `user-only guard` outside `.sdlc/work/` and `.sdlc/retros/`. `hooks.json` keeps the `SessionStart` entry alone.
- **R12–R14:**
  - `step` events carry the active skill.
  - `Sdlc-ByHand` is written when the transcripts were read and left out when coverage is `none`.
  - It parses back as a list, or `None` when the line is absent.
  - Retro splits the escape rate into hand, skill and unrecorded, with unrecorded as its own column.
- **R15:** `ASK_RULES` is in `readiness` and never changes `complete`. `uninstall` removes the plugin's `ask` rules.

## Notes
- NIT: scripts/metrics.py:~322: `BY_HAND_OPENERS["close"]` includes `sdlc:drop`, which R13's list leaves out. It is sensible, because drop runs `close`. Say so in the spec or the docs. {docs S low}
- NIT: scripts/sdlc.py:12417: in `cmd_uninstall`, `data["permissions"]["ask"]` raises a `KeyError` if the settings changed between the plan and the edit. Use `.get("ask", [])`. {robustness S low}
- NIT: scripts/closing.py:626: the `measure_change` docstring was rewrapped in an unrelated hunk. It adds diff noise and nothing else. {style S low}
- Done well:
  - The per-entry problem readers are factored out of `nit_entries()` and `bug_entries()`, so `vet` and `inbox-commit` share one rule.
  - Gaps stay out of `load_change()`'s `errors`, as the spec chose.
- I ran no tests. I relied on the gate record and read the diff.
