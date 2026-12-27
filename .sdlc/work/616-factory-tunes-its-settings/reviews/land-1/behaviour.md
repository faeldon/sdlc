VERDICT: PASS

## Notes

- **`## The tune skill holds its rules`:** I expect exit 0. I normalised whitespace the way the check does and found each phrase in `SKILL.md` and `pr.md`: the figure-and-`n` rule, the `few` rule, `lightens review:` in both places, the three outlets, the no-edit stop and `as \`pr.md\` says`. `pr.md` also has `commits`, word for word, and `tune --commit --approved <approves>`.
- **`## The docs name the factory's tune`:** I expect exit 0.
  - AGENTS.md has the `tune` writing-skills list, the `tune --commit … setup-commit` sentence and the `tuning.py` bound-modules list.
  - The factory README has `### Tuning the settings`, with `/sdlc-factory:tune`, `factory.py tune` and `--commit` before `## Autopilot`.
  - MACHINE.md has the `/sdlc-factory:tune puts [machine] slots` line.
- **Not run:** I did not run the checks, the whole suite or the gate. `build/round-1.gate.md` and `build/land-1.gate.md` both record GATE: PASS. `R21` rests on those records.
- **Side effect:** `factory.py tune --commit --check` exits 1 here, because this session sets `SDLC_FACTORY_AGENT_SESSION`. That is the R14 refusal working as specified, so I could not see the real `dirty` and `commits` output.

## Evidence

- **`factory.py tune`:**
  - It ran from the worktree and exited 0. It printed one JSON object with `window` (30 of 30 changes, 29 factory and 1 by hand, from `606-real-skip-review-cases` to `623-newest-notes-and-ready-at-begin`), then `keys`, `overall` and `max_runs`.
  - The output shows `max_runs` 35 and no warnings. It lists 72 keys, a line each, in the specified order: `reviewers`, `rounds`, `light.*`, `models.*`, `effort.*`, `mode`, `land.*`, `ui.*`, `autopilot.*` and the weights.
  - Each key carries `key`, `value`, `default`, `set`, `guards_review` and `figures`. `reviewers` has per-role rows with `n`, the `few: true` flag on the `ui` and `ux` rows (n=1), and the fixed unmeasured escapes row whose reason names `/sdlc-factory:eval`.
  - `light.reviewers` carries the "unset" note, which is what R12 expects, since `[review] sensitive` isn't set and the note holds. `overall` has the red gates per build (0 of 35), the mends by cause and role, and spend per change.
- **Writes:** Before and after the run, `git status` showed only the factory's own run-record files, which were already changed or untracked. I didn't touch them.
- **Agent-session refusal:** With `SDLC_FACTORY_AGENT_SESSION=1`, `tune --commit --check` printed the refusal "never an agent's" and exited 1. It ran no `setup-commit`.
- **Docs and skill:** I read the skill and its side file in full and grepped the README and MACHINE.md for the phrases the checks need. Every grep matched.
