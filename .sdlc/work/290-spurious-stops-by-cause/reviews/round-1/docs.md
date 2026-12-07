VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:1492: the list of records `autonomy` is read from names `runs/mended` but not the new `runs/mend-causes`. The by-cause paragraph a few lines below names it, so the reader can still find it. {docs S low}
- NIT: docs/REFERENCE.md:1507: the `spurious_stops` sentence now runs about 180 characters over the wrap that the lines around it keep. {docs S low}

**Done well:**
- REFERENCE.md says what `by_cause` and `by_role` count.
- It says a mend with two causes is counted under each.
- It says a mend from before the causes were kept reads as `unknown`.
- RETRO-SCORECARD's *Where* and *Status* lines were updated with the new record.
- The behaviour brief no longer invites citing a `cat` of the gate record.

**Judged not to need an edit:** AGENTS.md says `verdicts` reads no state file but `runs/mended` and a few other records. `mend_causes()` says `runs/mend-causes` is read by nothing in the run, and my grep found no other reader in `factory.py` or `scripts/`. So that sentence is still true. `plugins/factory/README.md` and CONTRIBUTING.md don't name `runs/mended`, so nothing there is stale.

**Read:**
- The AGENTS.md, README.md, CONTRIBUTING.md and REFERENCE.md passages that mention mends or `runs/mended`
- The full diff of the docs and the behaviour brief
- `intent.md`
- A grep of `factory.py` and `factory_records.py` for `mend-causes`

I ran no gate or tests. I did not open `spec.md`, `plan.md` or `decisions.md`.
