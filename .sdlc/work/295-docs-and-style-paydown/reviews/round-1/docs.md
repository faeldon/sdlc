VERDICT: PASS

- PREEXISTING: [context] docs/CONTRIBUTING.md:65: it lists `ship`, `drop`, `base`, `sync`, `preflight` and `findings` as the commands that hand themselves to the change's own script. `OWN_SCRIPT_CMDS` in `scripts/sdlc.py` also holds `resolve`, `run-cases` and `gate`.

## Notes

- NIT: plugins/factory/skills/land/SKILL.md:108: the two new `run_in_background` sentences (here and at line 178) were added without rewrapping what follows, leaving lines well past 100 columns in a change that pays down over-long lines {style S low}

**Done well**
- The rewraps in `AGENTS.md`, `docs/REFERENCE.md` and `plugins/factory/README.md` change no words. I compared each file's word sequence with `HEAD`.
- The one new doc sentence, in `docs/CONTRIBUTING.md`, matches the code. `landing.py` runs `preflight` and `ship` with `pinned=True`, and it gives the reason the pin must stay.
- The new background-run sentences in the build and land skills contradict nothing in the docs I was given.

**What I read**
- The change's `intent.md`, `plan.md`, `decisions.md` and `notes.md`. It is Tier 1, so there is no `spec.md`.
- The diff for the docs, skills, agents and scripts. I did not review the diff of the two test files.
- `AGENTS.md`. For `docs/REFERENCE.md` and `docs/CONTRIBUTING.md` I read the changed passages and searched the rest, not every line. `README.md` I only searched for background and foreground wording.
- Searches over the docs and factory skills, the word comparison above, and the relevant parts of `scripts/sdlc.py`, `factory.py` and `landing.py`.
