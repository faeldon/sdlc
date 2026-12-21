VERDICT: PASS

No doc is false after this diff, and I found nothing to add.

## Notes
- NIT: `plugins/factory/skills/land/resume.md:15` and `plugins/factory/skills/autopilot/SKILL.md:124`: both still say only "a deploy that stopped". The train and autopilot now also stop on a `waiting` deploy. The README covers the waiting case, so this is a small gap. {docs S low}
- NIT: `docs/REFERENCE.md`, in the *Configuration* paragraph on `land_deploy`: the key's example comment says "recorded waiting" but doesn't name `person_command`. The prose below the example does, so this is cosmetic. {docs S low}

**Done well:**
- The new `land_deploy_handover` key appears in the REFERENCE config block, the `land_deploy` prose, the record's three states, `status` and the board, and the close SKILL.
- AGENTS.md, the factory README and `orienting.md` carry the same changes, and "either state" is now "any state" throughout.
- `person_command` is stated to be shown and never run, which matches `_person_command()`.

**Read:** AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md, plus the diffs of AGENTS.md, REFERENCE.md, the factory README, `skills/close/SKILL.md`, `orienting.md`, `train.py`, `sdlc.py` and `closing.py`. I ran a grep for leftover "either state" or "two states" wording and found none. I did not read `intent.md`, `spec.md` or `plan.md`. I did not read the board diff (`board.py`, `board.html`, `run_records.py`) in full, so the REFERENCE text on patch-round rows and the "now: patching" line is unchecked against the code.
