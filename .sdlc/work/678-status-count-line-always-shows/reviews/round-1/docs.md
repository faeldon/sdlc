VERDICT: PASS

The docs still tell the truth after this diff.

- **`docs/REFERENCE.md` ~1521–1572** says `status` ends with a `■ Next up` section and that its first line gives the counts. Both statements hold after the change. The docs never said the section is skipped when the registers hold nothing, so the new condition (print it while a seed is in progress) contradicts no doc.
- **`README.md:138`** only mentions Next up in passing. It stays true.
- **`AGENTS.md`, `docs/CONTRIBUTING.md`** don't describe the print condition or the `r["id"] or r["title"]` fallbacks. The removed fallbacks are consistent with REFERENCE's statement that a heading without its count is not an entry.

## Notes
- NIT: docs/REFERENCE.md:1570: `docs {M? S low}`. The count line is never named as printed even when nothing else is put forward. Adding "whenever a seed is in progress" would make the 678 rule explicit, but nothing there is false today.
- Done well: the diff makes no doc-visible change, and the new test pins the case it fixes.
- Read: `intent.md`, the diff, and the `Next up` passages in README and REFERENCE. I ran no commands beyond `git` and `grep`.
