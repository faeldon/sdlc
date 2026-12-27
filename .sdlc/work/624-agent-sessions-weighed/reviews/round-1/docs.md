VERDICT: PASS

The `FEATURES.md` markers use the grammar that `FEATURES.md` line 15 and `docs/REFERENCE.md` (*Retrospectives*) define. They put `keep` before `Specified:`. The factory README paragraph agrees with the markers. I found nothing in `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` or `docs/REFERENCE.md` that the diff makes false. I did not run the feature-map test.

## Notes
- NIT: `plugins/factory/README.md`:1258: the paragraph ends "no counterpart either way". The sentence it closes is about guards, so "either way" reads oddly. A plain "no built-in counterpart" would be clearer. {docs S low}
- Done well: the rationale is stated once, in the factory README where the mechanism is described, and `FEATURES.md` only carries the markers. The paragraph also names the evidence each part rests on (reply, `stream-json` events, exit, worktree).
- Read: the diff, `intent.md`, `AGENTS.md`, `docs/FEATURES.md` (grammar and entry), and `docs/REFERENCE.md` (the overlaps block). I did not read `evaluation.md` for correctness, so I can't confirm the README's claims about the built-ins against it.
