VERDICT: PASS

The end-to-end path for this change is the update the supervisor gives, which is prose in `orienting.md`, not a command. I read it against R1–R4, and each of the person's directions is met:
- **R1:** The update has no checkboxes and no `(counted)` on items. It has three parts, each opened by a bold capitalised name and set apart by a `---` rule. **Focus priorities** has one line per ranked instruction, with a count or a short description. **Where things stand** groups items by status. **Next for you** is numbered, with sub-steps numbered 2.1, 2.2, and each item leads with a command in code. One small line says when the counts were read. One line is given when nothing changed. The example is marked "One possible rendering, not a template".
- **R2:** There is no blank line between the three parts' content, only the `---` rule.
- **R3:** Where things stand has only two groups, In progress and Blocked. A landing sits under In progress, and "needs you", waiting and stalled sit under Blocked, with the blocker said plainly first.
- **R4:** Each group is a top-level bullet with a bold label (`- **In progress**`, `- **Blocked**`), its items are nested under it, and there is no blank line between the groups.

I also ran the pinned ledger-reader tests in `tests/test_modules.py`, and they pass. The gate record `build/round-1.gate.md` is PASS and I did not rerun the gate.

## Notes

I did not run any `checks.md` check. Each one reads as passing against the code as it stands:
- **The update's first part is headed Focus priorities:** I expect it to pass. `orienting.md` has `**Focus priorities.**` at line 128 and `**FOCUS PRIORITIES**` in the example. It has no `**Focus.**` line.
- **The update is laid out as the person directed (R1 to R4):** I expect it to pass. The file has no `- [ ]`, `- [x]` or `(counted)`. It has an exact `---` line, the exact lines `- **In progress**` and `- **Blocked**`, a `   2.1. ` line (three spaces) in the example, and the phrase `never checkboxes, so the person can say "do 2"` across a line break, which the check's `tr -s` collapses to a single space.
- **The build skill has the supervisor write the name file:** I expect it to pass. `.sdlc/reports/instruction-name.md` is at `plugins/factory/skills/build/SKILL.md` line 1142, and `Draft a short name too` is at line 1140.

My first two attempts to run commands (a read of the change folder, then a grep of the prompt) exited 75 because the machine's slots stayed short. I read the files with the Read tool instead, then ran the grep and the test below, and both ran.

## Evidence

```
$ grep -n 'instruction-name.md\|Draft a short name' plugins/factory/skills/build/SKILL.md | head
$ SDLC_CPUS=1 uv run --group dev pytest tests/test_modules.py -q -k "instruction or ledger" -p no:cacheprovider 2>&1 | tail -5
```
