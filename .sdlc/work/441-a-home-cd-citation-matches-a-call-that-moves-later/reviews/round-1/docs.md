VERDICT: PASS

No doc is made false by the diff, and it adds nothing that a reader needs and can't already find.

The change is internal to `evidence_problems()` in `plugins/factory/scripts/evidence.py`. A citation `cd <own checkout> && <rest>` now counts as run when `<rest>` matches a recorded call whole and the call started at home, whatever `cd` it makes later. The module docstring already says this (441, `_home_run()`), and so do the new `_home_walk()` and `_home_run()` docstrings. `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` don't mention `_home_cd()`, `_home_calls()` or this cd-home rule. Neither does `plugins/factory/README.md`. There are no stale lines.

## Notes
- NIT: `plugins/factory/scripts/evidence.py:538`: `_home_calls()` is now a one-line wrapper, and `_ran_in()` and `evidence_problems()` no longer call it directly. The docstring and `AGENTS.md` still name it, but `AGENTS.md` doesn't name it in a way that is now false. {docs S low}
- Done well: the module docstring says what the change does and where it stops. A part of a call that moved away is still never read as run at home.
- Read: `intent.md`, the full diff, and `AGENTS.md`. I grepped `README.md`, `docs/` and `plugins/factory/README.md` for these names and found no mention. I did not read the rest of `README.md`, `docs/CONTRIBUTING.md` or `docs/REFERENCE.md`, nor `spec.md` or `plan.md`. I ran no commands beyond `git` and `grep`.
