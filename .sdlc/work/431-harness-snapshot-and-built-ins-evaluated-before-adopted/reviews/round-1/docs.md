VERDICT: PASS

No doc says something false after this diff, and nothing the diff adds is missing from the docs I was given.

## Notes
- NIT: docs/REFERENCE.md:831: the register-entry section lists `Priority:` and `Origin:` but not the new `Evaluates:` key. The key is documented only in the harness paragraph (about line 1975), so a reader of the entry format would miss it. One pointer sentence there would close the gap. {docs S low}
- NIT: docs/REFERENCE.md:563: the added `harness` makes the line run past the wrap width the neighbouring lines keep. Rewrap it. {docs S low}
- Done well:
  - AGENTS.md carries one compact pointer for `harness`, and the detail lives once in REFERENCE.md.
  - The REFERENCE.md guard list now names `harness` as not guarded, which matches the AGENTS.md claim that it is in neither `READ_ONLY` nor `ALLOW_RULES`.
  - The overlap-marker grammar is stated once, in FEATURES.md, and the retro skill and REFERENCE.md point to it.
  - guide/process.md gives the adopt, wrap and keep rules without repeating the reference text.
- Read: AGENTS.md, docs/REFERENCE.md and docs/FEATURES.md diffs, guide/process.md and skills/retro/SKILL.md diffs, and the `scripts/sdlc.py` diff. I grepped README.md and docs/CONTRIBUTING.md for `harness`, `Origin:`, `Priority:` and `hosts` and found nothing stale.
- I did not run `sdlc.py harness` or check each described JSON field against the code. If those descriptions drift, a read of `scripts/retro.py`'s `cmd_harness` would settle it.
