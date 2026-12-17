VERDICT: PASS

## Notes

- NIT: plugins/factory/skills/land/SKILL.md:282: the `build` step's description (and the WAIT's "its slow gate run once at the tip", line 154) doesn't mention that an earlier landing's green build may be reused instead. A clause pointing at the factory README's rule would keep them in step. {docs S low}
- NIT: docs/REFERENCE.md:453: the added sentence leaves lines 453–454 unevenly wrapped (one long line, then a short `whole repo:` line). Reflowing the paragraph would fix it. {docs S low}

**Done well:** The reuse rule is documented in both places a reader would look. `docs/REFERENCE.md:451` gives the host the short contract. `plugins/factory/README.md:186` gives the exact conditions (same base commit, same changes in the same order, paths missing both `build_when` and `[review] sensitive`) and how a reuse shows up in the record and the loop's output, and both match `_reusable_build()` and `_reuse_build()`.

**Read:** `intent.md`, `plan.md` and `decisions.md` (Tier 1, so there is no `spec.md`), and the full uncommitted diff. I grepped AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md and the factory README for every mention of the slow gate, `build_when`, `commands.build` and the build record, and read the surrounding passages plus `plugins/factory/skills/land/SKILL.md:278-291`. AGENTS.md:358 ("once at a train's tip when a change calls for it") still works as the map's summary, with the exception stated in the factory README. I ran no tests or gate.
