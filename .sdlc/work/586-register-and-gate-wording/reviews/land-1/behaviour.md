VERDICT: PASS

This change only corrects wording, so it has no end-to-end path to run. The nearest path is the refusal texts that `inbox-commit` prints, which the tests in `tests/test_bugs.py` pin. They pass.

## Notes
- **Check 1, "Close, not ship, takes a seed out of the register in the docs":** I expect it to pass.
  - `skills/idea/SKILL.md` has no "at ship" left. My grep found none.
  - `guide/process.md` no longer has the "sdlc.py ship deletes the entry" sentence. It now reads "Close takes the entry out of the register in the change's `Close` commit".
  - `templates/inbox.md` reads "that change's close removes the entry, in its `Close` commit". The check collapses whitespace and `>` first, so the line wrapping doesn't break the match.
- **Check 2, "Every reviewer and the arbiter name a bisect attempt as the bisect's":** I expect it to pass. I ran the same whitespace-collapsed match of the clause on the arbiter and the seven reviewer prompts. Each file matched once, so eight of eight.
- **Gate:** `build/round-1.gate.md` records Exit 0 for its attempts. I did not run the gate again.
- **Not run:** nothing else. I did not run the checks themselves.

## Evidence
- `git diff 5f7fece...HEAD` shows only wording edits.
  - **Docs and prompts:** the guide, the inbox template, the idea skill, `docs/REFERENCE.md` and the eight factory agent prompts.
  - **Refusals and tests:** the two refusal strings in `scripts/sdlc.py` and their pinned copies in `tests/test_bugs.py`.
  - **Setup record:** `.sdlc/setup.json`, whose guide hash conflict was resolved.
- `sdlc.py drift` exited 0 with `breaking`, `refresh` and `report` all empty, so the guide edit left no drift. The `.sdlc/PRODUCT.md` entry that `land-1.md` mentions did not show up in the output I read.
- `grep "at ship" scripts/sdlc.py` for "removes" or "retires" found nothing.
- I ran only `tests/test_bugs.py` and `tests/test_skills.py` (776 passed), because those are the tests the change touches or pins.
