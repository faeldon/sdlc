VERDICT: PASS

I found no false doc lines and no CHANGE items. The diff renames the `yes, with a fix` answer to `yes, with a change` and adds `train --begin --impact <NNN>=<part>`. Each doc now matches the code:

- **`docs/REFERENCE.md`:** the new `Sdlc-Landed: by=person impact=<part> proposed=<part|unset>` form matches `landing.py`, which writes it before `unreviewed=`.
- **`plugins/factory/README.md`:** the answer name, the `--impact` flag and the trailer all match the code and the skill.
- **`plugins/factory/skills/land/SKILL.md`:** the question text, the description and Step 3 all use the new answer and the flag.
- **`AGENTS.md`, root `README.md`, `docs/CONTRIBUTING.md`:** none names the old answer or the new flag, so they are untouched and still true.
- **Stale `with a fix` strings:** a grep for the old answer found none in the docs. The only hits are in tests: a comment in `tests/test_factory_agent.py` and a docstring in `tests/test_train.py` that don't claim the old answer is offered, plus a lookup in `tests/test_land.py:1177` for `"yes, with a fix"` in preview text. I didn't open that test to see whether it needs the new wording, and it isn't a doc.

## Notes
- NIT: plugins/factory/README.md:98: the bullet now breaks after "or the one you give, and" and leaves a short dangling line, so it reads awkwardly; reflow it. {docs S low}
- Done well: the REFERENCE.md, README and `metrics.py` docstring entries all give the trailer field order as `impact=`, `proposed=`, then `unreviewed=`. The README also notes that an approver's `impact: major` stays a risk signal whatever the person gives.
- Read: the four named docs, the diffs of `REFERENCE.md`, the factory README, `skills/land/SKILL.md`, `metrics.py` and `factory.py`, and `landing.py`'s commit-message builder. I ran one grep. I did not run the gate.
