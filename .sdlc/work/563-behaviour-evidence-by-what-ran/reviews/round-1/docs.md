VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:720: the line that follows the "A citation is matched by what ran…" sentence still opens "Every builder report and resolver report… cited as `$ <command>`", which is right. The "A citation is matched…" sentence now follows the behaviour-check sentence, so a reader may take it to cover the behaviour check. It only covers builder and resolver citations. {docs S low}

Done well:
- The docs and prompts the diff touched all say the same thing.
  - The `plugins/factory/README.md` *Shown, not said* bullet now says a behaviour check is judged by its record alone, that its `## Evidence` is prose the script never parses, and that its failing command is a finding.
  - The `evidence.py` docstring, the `reviewer-behaviour.md` closing instruction, the new `behaviour-evidence` part of `prompts/mend.md`, and the build SKILL Step 1 text match the README.
- No stale line was left behind. A grep of `README.md`, `docs/` and `AGENTS.md` found no mention of the old behaviour-citation rule. `docs/REFERENCE.md`, `docs/CONTRIBUTING.md` and `AGENTS.md` don't describe it, so the diff leaves them true.

Docs read: AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md (all four by grep for the behaviour-evidence rule), `plugins/factory/README.md` (the changed section), `intent.md`, and the diff of the README, `evidence.py`, `reviewer-behaviour.md`, `mend.md` and the build skill. I ran no command beyond `git` and `grep` reads.
