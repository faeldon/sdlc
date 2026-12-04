VERDICT: PASS

## Notes
- The diff changes how `environment` is judged. A failed run is `environment` only if it never got past the sandbox's git failure. That also changes `in_place()` so it treats an unreadable `.git` as in place. `docs/CONTRIBUTING.md` (*The skills' cases*, lines 120–128) was updated to match the first change, and it matches the new `_environment_run()` and `CASE_SCRIPT`. A grep of `README.md`, `docs/REFERENCE.md` and `AGENTS.md` found no other mention of the marker or the `environment` verdict.
- The `AGENTS.md` line "a copy read in place (`in_place()`, its root has `.git`)" is still true. Its new refused-read case is an edge case covered by the docstring.
- Done well: the CONTRIBUTING edit states both halves of the rule, that every macOS run meets the git stub and that only a run that never got past it is `environment`. It names the "no later `sdlc.py` call without an error" test, so a reader can predict the verdict.
- Docs read: `AGENTS.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, `README.md` (by grep only). I did not run any command or read `intent.md` past its Outcome section.
