VERDICT: PASS

No doc now says something false after this diff. The one addition a reader needs is already in `docs/REFERENCE.md` and `plugins/factory/README.md`.

- `docs/REFERENCE.md` covers the `previous_at_end` key, the new `Escape rate, by closing window` row and the report-date notes on the other escape rows. It also covers Autonomy's extra insight row.
- `plugins/factory/README.md` now says how a trial round's `findings.md` records a dropped finding: `minor`, `intentional` for `spec`, or whatever the `same C<k>` finding was given.
- `docs/REFERENCE.md` line 2408 lists `fixed`, `recorded` and `wrong` as dispositions. It is about ship's own `findings.md`, so it stays true.

## Notes
- NIT: docs/REFERENCE.md:2945-2955: the edit leaves a stray `and` on its own line, and the sentence wraps unevenly ("…before as it ended, then saying what that one reads with every bug reported since. And `important`…"). Rewrapping it would read better. {docs S low}
- NIT: docs/REFERENCE.md:3576-3582: the scorecard-rows list is now one long line after the edit. It needs a rewrap only. {docs S low}
- Done well: the REFERENCE text says how each escape row is dated and why `last` compares the window before as it stood when it ended. That matches the code in `scorecard()` and `bugs_retro()`.
- Read: `intent.md`, the full diff, `AGENTS.md`, and the REFERENCE and factory README sections the diff touches. I grepped `README.md` and `docs/CONTRIBUTING.md` for escape-rate mentions and found none that the diff makes stale. I ran no commands beyond reads.
