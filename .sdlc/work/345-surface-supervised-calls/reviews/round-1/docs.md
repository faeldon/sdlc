VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:1529: it says a command nothing called is `unused` "only when a skill that records its calls, one that runs in a change's sessions, ran in the window and didn't call it", which reads as any such skill. In the code (`_states()`, `measured()`), only one of the command's own callers counts. For example, with only `/sdlc:ship` run, `mark-spec` is `unmeasured`, although ship records its calls and didn't call it. Edit to: "A command nothing called is `unused` only when one of its own callers that records its calls, a skill that runs in a change's sessions and whose bash runs the command, ran in the window; when none of them ran it is `unmeasured` (`no skill that records its calls ran`), and in a window whose changes carry no `Sdlc-Skill` line, where no one can tell whether one ran, `no change recorded it`."

## Notes

**Done well**
- The `surface` paragraph now quotes all five whys exactly as the constants spell them, and `test_the_reference_quotes_every_surface_why` keeps them in step.
- The key and `retire` sentences match the new ordering in `_states()` and the windows `_retire()` passes over.
- The side-file rule for `batch.md` is explained with its reason.
- The `SKILL_RUNS` comment and the `_callers()`, `_states()` and `_retire()` docstrings were updated in the same diff.

**Other docs**
- AGENTS.md's *Retrospectives* sentence ("an item no record could show is `unmeasured`, never `unused`") is still true.
- README.md and docs/CONTRIBUTING.md say nothing this diff makes false, and nothing new needs adding to them.

**Read**
- **Change folder:** `intent.md`, `spec.md`, `plan.md`, `decisions.md`, `build/round-1.md` and `build/round-1.gate.md`.
- **Diff:** `git status` and `git diff` for `docs/REFERENCE.md`, `scripts/retro.py` and `tests/test_surface.py`.
- **Docs:** AGENTS.md (as loaded in context). For README.md and docs/CONTRIBUTING.md, I searched for the affected terms rather than reading them in full. In docs/REFERENCE.md, I searched the same way and read the *Retrospectives* section around lines 1505–1580.
- **Command:** a `grep -rnEi` for `unmeasured|SKILL_RUNS|retire|surface\b|never .unused|batch\.md` over those docs, FEATURES.md, PROCESS.md, the factory README, `skills/retro` and `guide`.
