VERDICT: PASS

- FINDING: The `passage` item reports `required: False`. `complete` is still false while the item is `missing` (checked in a scratch repo), so this doesn't contradict R7.

## Notes

I read each `checks.md` section against the code as it stands. I did not run any of them through `accept`. I ran only their `grep` lines read-only, and every one exited 0.

- **Setup drafts and asks about the passage (R12):** I expect it to pass. All six patterns match `skills/setup/drafts.md`.
- **The reference names the passage (R13):** I expect it to pass. All seven patterns match `docs/REFERENCE.md`.
- **This repo has the passage (R14):** I expect it to pass. All five patterns match `AGENTS.md`, and `readiness` here reports the `passage` item `ok`.
- **The feature map names the passage (R15):** I expect it to pass. The `guide passage` entry matches in `docs/FEATURES.md`.

I did not run `run-cases` (a paid run) or a hand `/sdlc:setup`. The suite's result is in `build/round-1.gate.md`: PASS, exit 0, scope round. I did not run the gate again.

## Evidence

- **This repo.** `sdlc.py readiness` gives `passage` = `{present: AGENTS.md, target: AGENTS.md, declined: false, text: …}`. The `passage` item is `ok` with detail `AGENTS.md`, and `complete` is `True`. The rendered text names `.sdlc/SDLC.md`, `/sdlc:intent` and Tier 0, as R4 and R14 require.
- **Scratch repo, import-only guide.** The repo had a `CLAUDE.md` holding only `@docs/GUIDE.md`, and a `docs/GUIDE.md` without the passage.
  - `readiness` gave `target = docs/GUIDE.md` (R3) and `present = null`.
  - The `passage` item was `missing`, with the detail "setup offers the passage for docs/GUIDE.md".
  - `complete` was false (R7).
- **Scratch repo, declined.** With `[docs] guide_passage = false` in `.sdlc/config.toml`, the item turned `ok` with detail "left out: `docs.guide_passage = false`" (R5, R7).
- **Scratch repo, bad value.** I set `guide_passage = "no"` and ran `sdlc.py config`. The tail of its output showed only an unrelated `docs.process` error. I didn't confirm the "must be true or false" message, so the unit tests have to cover that error.
