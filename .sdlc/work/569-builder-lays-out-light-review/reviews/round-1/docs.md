VERDICT: PASS

No doc now says something false, and I found nothing the change adds that a reader needs and can't find.

## Notes
- NIT: docs/REFERENCE.md:2290: the parenthesis opened at `window.by_way` now holds `by_approval` and `by_panel` and nests a second list. It reads heavily but is correct. {docs S low}
- Done well: the change documents each new fact once, where it belongs.
  - REFERENCE.md covers the board's `reviews <k>/<n>, builder skipped …` cell and `window.by_panel` with its five classes.
  - The factory README covers the builder-laid panel and its rules, the `build/round-N.panel.md` record, the `SKIPPED:` line in `runs/step.md`, the `[light]` config comment and the rationale.
- Docs I read: the `git diff` for REFERENCE.md and the factory README, plus `intent.md`. I also grepped AGENTS.md, README.md and CONTRIBUTING.md for light-panel claims, `by_approval` and `SKIP REVIEW`, and found nothing stale.
- I didn't read the full AGENTS.md architecture text against the factory code. Nothing in it describes the light panel.
- I didn't verify the `by_panel` class semantics against `scripts/retro.py`. I took the REFERENCE.md text as written.
