VERDICT: PASS

No doc says something false after this diff, and nothing the diff adds is missing from the docs I read.

## Notes
- NIT: plugins/factory/README.md:1360: the shots sentence (each image removed before its command runs) is correct. Its line now wraps short, and it sits in a change about reports, reads and nits. Cost S, value low. {docs S low}
- The new behaviour is documented once in each place a reader would look:
  - **Slot-free reads:** `docs/REFERENCE.md`, `plugins/factory/README.md` (Per-command slots), `plugins/factory/MACHINE.md` and the `command-run` entry in `docs/FEATURES.md` all agree.
  - **Patch round steps:** the `mend` and `stop` rows in the README's patch steps table now name the missing `- BUILT:` line.
  - **`own_report()`:** it is described in the README's filing rule.
  - **`patch_fixed_nits()`:** it is described in the nit-filing paragraph.
- I read the intent, `git diff`, `docs/REFERENCE.md`, the changed README, `MACHINE.md`, `FEATURES.md` and the two prompts (`patch.md` and `mend.md`). I did not read `AGENTS.md`, `README.md` or `docs/CONTRIBUTING.md` closely. I only checked that no line in them names a changed path. I ran nothing beyond `git status`, `git diff` and greps.
- I did not read the spec's R-numbers. The README wording ("unless it was carried to `notes.md`") rests on the intent and the diff alone.
