VERDICT: PASS

## Notes

- NIT: plugins/factory/skills/build/SKILL.md:161 and :397: both give the hold rule as `depends_on` or the same code, but a path git couldn't read (`unread`) also holds. The `waits_on()` docstring that line 161 points to does say so. {docs S low}
- NIT: plugins/factory/README.md:49: the measure is listed as same code, layout only or only mentioned. It leaves out "names a symbol the open change leaves untouched", which the skill does list. {docs S low}

**Done well:** the rework fixed the section comment in `factory.py` that I flagged last round. It now says the hold comes first only when a wait's `hold` is true, lists `depends_on`, the same code and an unread path, and says the hold is offered typed otherwise. The `named_symbols()` docstring also describes the new italic handling (wrapped lines, and code spans inside italics), and a comment explains why the diff flags are passed.

The rework made no doc false.

**Read:**
- `intent.md`, `spec.md`, `plan.md`, `decisions.md` and my round-1 review.
- `git status` and the diff of `factory.py`, the factory README and the build skill.
- `AGENTS.md`, as loaded context.
- Greps of the factory README and build skill for the hold-rule wording.
- Greps of `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for `hold until`, `waits_on`, `named_symbols` and `git diff -U0`.

I didn't open the rework's changes to `tests/test_factory.py`, and I ran no gate or tests.
