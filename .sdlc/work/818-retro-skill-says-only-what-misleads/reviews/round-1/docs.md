VERDICT: PASS

No doc is made false by this diff, and none needs a new line.

- **`docs/REFERENCE.md`:** the edit adds the `retro` output facts that the skill's Step 0 no longer says. The facts are `since`, the `changes` row fields, `cycle`, `time`, `wip`, `capacity`, `metrics.in_change`, `prose`, `hosts.read.unlisted`, `hosts.busiest`, and the `product.uncited` `reaches` and `why` values. I read the diff of this file only. I did not check the new text against `sdlc.py retro`'s output.
- **Budget docs:** `AGENTS.md` and `docs/CONTRIBUTING.md` refer to "the skills' budgets" in general terms. The new retro budget test is in `tests/static_gate.py`'s static list, so neither doc needs an edit. No doc states the retro skill's size.
- **Stale lines:** none were given, and a grep found no doc that cites the old 48,282-byte figure.

## Notes
- NIT: `docs/REFERENCE.md`:2974: the new paragraph is long and dense. Splitting it per key, `process` then `metrics`, would read better. {docs S low}
- Done well: every fact cut from the skill now lives in REFERENCE.md, which is the one place a reader looks for a host-facing contract. The docs gain no duplicate of the skill's prose.
- Read: `AGENTS.md`, `docs/CONTRIBUTING.md` (budget mentions), `docs/REFERENCE.md` (the diff), `intent.md`, and the diffs of `tests/static_gate.py` and `docs/REFERENCE.md`. I did not read `README.md` closely. It has no retro-output claims that I grepped for.
