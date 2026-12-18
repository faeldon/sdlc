VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:73-74: The new `[[release.unit]]` sample sits before `due_after_changes` and `due_after_days`, in the middle of the `[release]` block. In TOML those two keys now read as part of the last unit, which is false. `release.due_after_changes` is a `[release]` key (see line 1417). Move the `[[release.unit]]` block after `due_after_days`, so that it ends the `[release]` sample, just before `[retro]`.

## Notes
- NIT: docs/REFERENCE.md:1541-1543 {docs S low}: The shim paragraph's new text runs into "A path kept for good…" on the same line. Start that sentence on a new line, or start a new paragraph.
- Done well: the *Units* section in REFERENCE.md covers the config sample, the refusals, the changelog headings and the shim `unit =` key. The skill text in release and publish follows the script's new `units` output. FEATURES.md and PROCESS.md are updated.
- Read: AGENTS.md, README.md and CONTRIBUTING.md (searched for release mentions, nothing false), the REFERENCE.md, FEATURES.md and PROCESS.md diffs, both skill diffs, `intent.md`, and `setup.json`. I did not read `scripts/sdlc.py` closely, so I did not check each claimed behaviour (the `--unit` flag, `releases nothing:`, the warnings list) against the code.
