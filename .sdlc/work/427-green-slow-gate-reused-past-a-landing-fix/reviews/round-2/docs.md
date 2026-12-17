VERDICT: PASS

## Notes
- NIT: plugins/factory/skills/land/SKILL.md:282: the `build` step's description (and the WAIT's "its slow gate run once at the tip", line 154) doesn't mention that an earlier landing's green build may be reused instead. A clause pointing at the factory README's rule would keep them in step. {docs S low}
- NIT: docs/REFERENCE.md:453: the added sentence leaves lines 453–454 unevenly wrapped (one long line, then a short `whole repo:` line). Reflowing the paragraph would fix it. {docs S low}

**Done well:** The rework touched only `tests/test_train.py`, so it made no doc false. The new tests match what the docs already claim: no reuse for another order or for an unset or invalid `build_when`, and the loop's output names a reuse, as `plugins/factory/README.md:188` says.

**Read:** `intent.md`, `decisions.md` (D1 is an open default, and the docs match it), `git status` and the full `git diff`. I grepped AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md for the slow gate and `[commands] build`, and read `docs/REFERENCE.md:446-458` and `plugins/factory/skills/land/SKILL.md:278-288`. All kept changes from round 1 were test changes, so none was a doc edit for me to check.
