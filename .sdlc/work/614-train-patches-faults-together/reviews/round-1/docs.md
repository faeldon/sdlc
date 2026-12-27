I'm reading the diff against the docs. I've checked the changed docs and the new script names (`patch-aside`, `landing_facts`). I'm writing the verdict now.

VERDICT: PASS

## Notes

- NIT: plugins/factory/README.md:992 (the `handback` row): `stage <NNN> test` and a patch round's `done` now print a `landing` block of facts. Only `skills/build/SKILL.md` and `patch-round.md` say so, and the README row doesn't. One clause would let a README reader find it. {docs S low}
- NIT: docs/REFERENCE.md:1867-1870 and plugins/factory/README.md:345: the added text leaves one overlong line each, where the paragraph was wrapped near 100 columns. Re-wrapping is cosmetic. {docs S low}
- NIT: plugins/factory/skills/build/patch-round.md:51: the last line runs past the wrap width. {docs S low}

Done well:
- The paired-round behaviour is stated once in the factory README's patch section and pointed to from the other docs. These are AGENTS.md's one-line map entry, REFERENCE's summary, the marshal agent and prompt, `land/steps.md`, and the records table (`PAIRED-*`, `aside.md`, `GATE: tip`).
- The `PATCH_LIFECYCLE` diagram in `docs/PROCESS.md` has the new `aside` state and its moves.
- The `mend` row now covers a train round's unreadable `verified.md`.
- The `--aside` step is added to the run-lock list and to the command inventory.
- `patch-aside` appears in `train.py`'s step table, so the `land/steps.md` text matches the code.
- `handback`'s landing facts are in the build skill's report step.

I read AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md, plus `docs/PROCESS.md`, the factory README, the marshal agent and prompt, the patch prompt, and the build and land skills (the changed parts). I also read `intent.md` and grepped `train.py` and `factory.py` for step names and `landing_facts`. I did not read every line of the code diff. I did not check whether `docs/CONTRIBUTING.md` needs an entry, since nothing in the diff touches what it covers.
