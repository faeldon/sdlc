VERDICT: PASS

## Notes

- NIT: plugins/factory/README.md:188: the `Sdlc-Landed: by=person` rewrite is described only for a change ejected for kept changes. `_relanded_by_person()` applies it to any change an earlier landing committed that a train you began takes again, such as one the gate ejected. Nothing there is false, and the docstring of `cmd_land_close()` states the wider rule, but the sentence could say it too. {docs S low}

**What is done well:** The rework adds `--only` to the amend, with a comment beside it saying why: staged files stay out of the commit and `_amend_record()` refuses them. This makes no line in the docs I was given false.

**What I read:**
- `intent.md`, `spec.md` and `decisions.md`.
- `git status`, and the diffs of `plugins/factory/scripts/landing.py`, `plugins/factory/README.md` and the land skill.
- `AGENTS.md`, as loaded in this session.
- A grep of `AGENTS.md`, `README.md`, `docs/*.md` and the factory README for the landing record and kept-change terms. I did not reread `README.md`, `docs/CONTRIBUTING.md` or `docs/REFERENCE.md` in full, since this round's rework touched only `landing.py` and `tests/test_train.py`.

I did not run the gate or any tests.
