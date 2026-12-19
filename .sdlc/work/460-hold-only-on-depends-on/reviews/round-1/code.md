VERDICT: PASS

I found no Critical or Required findings. The change meets R1–R10 and the Constraints.

## Notes
- The core change is one expression: `waits_on()` now holds only for `depends_on` or an `unread` path.
- `release_state()` now counts only waits with `hold` true as new, so a new overlap no longer spends the yes. I found no stray reader of the old rule.
- `same_code()` and `_overlaps()` are small and live only in `holding.py`.
- `held_question()` words the same-code overlap as the spec's R4 and R6 give it. When no overlap is in the same code, the text is as it was, so the unedited 302 R9 test still pins that.
- `cmd_hold()` and the `runs/held.md` shape are unchanged, and `autopilot.py` is not edited, as the spec says.
- The `checks.md` section is one `sh` block of `grep -qF` calls. I matched each phrase against the diff and each sits on a single line in its file. I did not run it.
- NIT: plugins/factory/skills/build/SKILL.md:208: the new line "nothing: the landing train absorbs it. A `depends_on:` id that names a dropped change, or no change at all, is a `warnings`" runs well past the 100-column wrap used elsewhere in the file. {style S low}
- NIT: plugins/factory/scripts/holding.py:133: the docstring line "first (291 R3)," breaks mid-sentence after the edit. {style S low}
- **Done well:** the same-code measure stays (R3), and each rule is stated once where it is read (`waits_on()`, the build skill, the README).
- **Ran:** `pytest tests/test_holding.py` with `SDLC_CPUS=2` and two workers (83 passed). I read `round-1.gate.md`, which says GATE: PASS. I did not run the gate or `checks.md`.
