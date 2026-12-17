VERDICT: PASS

No CHANGE lines. The diff leaves the docs true, and the new behaviour has one place each: REFERENCE.md has the `sdlc.py harness` and `retro` `harness` contract, and FEATURES.md has the entries and marker grammar. The remaining additions point at those two instead of repeating them: AGENTS.md has the boundary line, `skills/retro/SKILL.md` has the step and the closing nudge, and `guide/process.md` has the evaluation policy.

I read the whole diff against the commit this round rebased onto, not only the round-2 fix. I did not read the code diff to confirm the round-2 changes to `scripts/retro.py`, and I did not check that the *What Claude Code offers* Trust-band section exists in the generated report. I did not run any commands.

## Notes
- NIT: docs/REFERENCE.md:~2000: the sentence on the Trust band's *What Claude Code offers* section is the only claim I didn't verify against `retro.py`'s report renderer. {docs S low}
- Done well: the markers, the snapshot, the `propose` rule and the `unmeasured` cases are each stated once, with pointers elsewhere. AGENTS.md also keeps `harness` out of `READ_ONLY` and `ALLOW_RULES`, matching the REFERENCE.md text.
- Docs read: AGENTS.md, README.md (searched for `harness`, no mention needed), docs/CONTRIBUTING.md (same search), docs/REFERENCE.md, docs/FEATURES.md, guide/process.md and skills/retro/SKILL.md. For the last four I read the diff hunks only, not the whole files.
