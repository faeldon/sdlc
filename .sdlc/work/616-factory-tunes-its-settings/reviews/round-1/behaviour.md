VERDICT: PASS

## Notes

- **`checks.md`, R17 (the tune skill holds its rules):** I expect it to pass. I read the block's phrase list, joined the whitespace the way the check does, and found all nine phrases in `plugins/factory/skills/tune/SKILL.md`. `pr.md` exists, as the block also needs.
- **`checks.md`, R20 (the docs name the factory's tune):** I expect it to pass. Each `AGENTS.md` fragment, the README's `### Tuning the settings` section and the MACHINE.md sentence are present. The section holds `/sdlc-factory:tune`, `factory.py tune` and `--commit`. I did not run either block.
- **Not run:** `tune --commit` without `--check`, because it writes. I also ran no part of the gate, since `build/round-1.gate.md` records PASS twice (`Scope: round`).
- **Agent-session refusal:** my own session has `SDLC_FACTORY_AGENT_SESSION` set, so `tune --commit --check` refused here, as R14 says it should. The commit path under a real person's session is untested by me.

## Evidence

- **Run:** `uv run --script plugins/factory/scripts/factory.py tune` from the worktree.
- **Result:** exit 0, one JSON object with the parts `window`, `keys`, `overall`, `max_runs` and `warnings`, as R1 requires.
- **`window`:** 30 changes, 29 of them factory builds.
- **`keys`:** 72 rows, each key once, in a fixed order: `reviewers`, `rounds`, `light.*`, `models.<role>`, `effort.<role>`, then `mode`, `land.*`, `ui.*`, `autopilot.*`.
- **Row shape:** each row carries `value`, `default`, `set`, `guards_review` and its `figures`.
  - `reviewers` shows each reviewer's `CHANGE` lines asked for, dropped and kept share (code asked 3, dropped 1, kept 0.67), plus its spend.
  - `light.rounds` shows 1 round per change at the median and p85, 0 changes reaching the 2 rounds set, and the approver's decisions.
  - `models.builder` shows spend per change on opus, with `n` 29.
  - `guards_review` is true on these three keys, as R3 expects.
- **`overall`:** red round gates (0 of 35 builds), mends by cause and role, and spend per factory change.
- **Writes:** the worktree's `git status --short` showed the same 18 entries before and after the run, so the run wrote nothing.
- **Not exercised:** R13's unparseable-config path.
