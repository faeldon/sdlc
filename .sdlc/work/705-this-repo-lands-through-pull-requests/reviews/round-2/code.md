VERDICT: PASS

Both changes kept last round were made, word for word as the prompt quoted them.

- `docs/CONTRIBUTING.md:42`: now reads "reaches them when `main` in the clone holds it: `/sdlc:close` fast-forwards it for a direct landing, or pulls it once the pull request has merged (`land = "pr"`), never while it is still in its worktree."
- `.sdlc/SDLC.md:109`: now reads "as soon as the change is on `main` in the clone (close's direct landing, or its pull after the pull request merges)."

## Notes
- Both edits are prose and nothing else in the rework changed behaviour. I didn't re-review code the earlier round passed.
- I didn't run the gate or any test. I only read the diff of the two reworked files, `git diff -- .sdlc/SDLC.md docs/CONTRIBUTING.md`.
- Done well: the rewording matches the `_close_pr()` and `_land_direct()` behaviour in AGENTS.md. It keeps the direct-landing path and adds the pull-after-merge path.
