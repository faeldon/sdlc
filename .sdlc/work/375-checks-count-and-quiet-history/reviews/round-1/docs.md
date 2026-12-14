VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:319: it says "every measured block adds the cores it used to `sdlc-factory-machine-history.jsonl`". That is no longer true: `_use_end()` now adds a row only when `wall >= HISTORY_MIN_WALL` (2.0 s). Change it to "every measured block that held 2 seconds or more adds the cores it used to". The factory README's machine-history paragraph already says this.

## Notes

- NIT: plugins/factory/README.md:681: the `reviewer-code` row could say it "reads `checks.md`, never runs it", as the `reviewer-test` and `reviewer-behaviour` rows do {docs S low}

**Done well:**
- The factory README states the floor, what kind of block falls under it and why skipping it matters, right where the history is described.
- `_use_end()`'s docstring and the comment on `HISTORY_MIN_WALL` match the code.
- `AGENTS.md` only points at `measured_cores()` for the history, so it stays true. So does its statement that no agent but the builder runs `checks.md`, since `reviewer-code.md` now says never to run a section.

The floor is still an open default (D1, 2.0 s). If the person picks another value, the number in both docs has to change with it.

**Read:**
- **Change folder:** `intent.md`, `plan.md`, `decisions.md`, `checks.md` and `build/round-1.md`. There is no `spec.md`; this is a Tier 1 change.
- **Diff:** `git status` and `git diff`.
- **Docs:** I searched `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and the factory README with grep for the history, `checks.md`, reviewer and approver wording, and read the matching passages in `REFERENCE.md` and the factory README. `AGENTS.md` I had in full from the session context. I did not read `README.md` or `CONTRIBUTING.md` end to end.
- **Commands:** only `git`, `ls`, `cat`, `grep`, `sed` and `find`. I ran no tests or gate.
