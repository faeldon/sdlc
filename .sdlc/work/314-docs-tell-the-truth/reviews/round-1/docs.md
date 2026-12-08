VERDICT: PASS

- PREEXISTING: [context] plugins/factory/scripts/factory.py:5528: `_run_check()`'s docstring still calls it "the one place this script runs a host's command". `_run_setup()` and `shots()` in the same script run host commands too. This is the same false sentence the change fixes in `landing.py`'s docstring.
- PREEXISTING: [context] docs/FEATURES.md:166: the `checks.md` entry says each block is one "ship reruns before it commits". A factory change's checks are rerun by `factory.py accept` at its landing, which is the case the change adds to `templates/checks.md`'s note.

## Notes

No nits.

**Done well**
- REFERENCE.md's *The machine's share* now says which host commands get `SDLC_CPUS` set and which only inherit it. This matches `child_env()` with and without `jobs`.
- The host-command lists in `landing.py`'s docstring, the factory README and AGENTS.md now name the same three runners: `_run_check()`, `_run_setup()` and `shots()`.
- The `retro.indicators` comment points at `function-heat.py`'s `FILES` instead of giving a count that can go stale.
- AGENTS.md's added `runs/unrecorded` entry agrees with `evidence.py`'s docstring and `evidence_problems()`.

**Read**
- `intent.md`, `plan.md`, the builder's round 1 report, the head of the gate record (PASS) and the full `git diff`. The change has no `spec.md`.
- Docs: AGENTS.md (as loaded), and the relevant parts of `docs/REFERENCE.md` and `plugins/factory/README.md`, found by search. I searched `README.md` and `docs/CONTRIBUTING.md` for the affected terms rather than reading them end to end, and found nothing the diff makes false.
- Code: `child_env()`, `_run_check()`, the `gate` command's calls to it, `function-heat.py`'s `FILES` and `evidence.py`'s record rules.
- Commands: `git status`, `git diff`, `grep` and `git grep`. I did not run the gate or the acceptance checks.
