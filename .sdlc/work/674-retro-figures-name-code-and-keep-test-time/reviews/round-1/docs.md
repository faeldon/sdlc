VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:~2829–2833: the `hotspots`/`co_change` paragraph has uneven line wrapping after the edit, and the same goes for the `{{tests}}` sentence near 3295. {docs S low}
- NIT: docs/REFERENCE.md:~3300: "The report runs one host command, `retro.indicators`" is still true. It now sits beside a clause about `## Tests` that reads as a second source, so one clause saying the Tests figures come from the kept reading and run nothing would read more clearly. {docs S low}
- Done well:
  - Per-kind hotspot and co-change ranking is carried through REFERENCE, the retro skill's reading guide and its "mixed pair" rule.
  - The new `TESTS_READING` write is added to AGENTS.md's list of no-WAIT writes, with the count moved to six.
  - The by-hand suite record, its two-day expiry and the "never old figures" rule are each said once, in CONTRIBUTING.
  - REFERENCE says when a suite near the limit should read a kept report, and that trends only hold between reports from the same kind of run.
  - The template's note and the optional `{{tests}}` placeholder match the new `## Tests` section.
- Docs read: AGENTS.md, README.md (it has no mention of this area), docs/CONTRIBUTING.md and docs/REFERENCE.md in the changed areas, `skills/retro/SKILL.md`, `templates/retro.md` and `.sdlc/config.toml`. I ran no commands beyond `git status`, `git diff` and grep.
- I did not read the code to check that the documented keys and names match it, for example the `sdlc-retro-tests.json` file name, the `MAX_AGE` constant and the `files` keys. I checked only that the docs agree with each other.
