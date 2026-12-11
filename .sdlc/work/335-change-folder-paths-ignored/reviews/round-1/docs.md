VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:1128: "The main checkout stays on `main`" now trails the new ignore-rule text in the same paragraph, away from the `.claude/worktrees/` sentence it used to follow. Start it as its own paragraph. {docs S low}
- NIT: docs/REFERENCE.md:746: the edited line was not rewrapped and runs well past the width of the lines around it. {docs S low}

**Done well**
- `docs/REFERENCE.md` says what a host needs in both places the behaviour shows: the next-up fallback to `/sdlc:setup`, and the worktrees section. The latter covers who refuses, where each rule is named and that the fix is the host's.
- The intent, status and setup skill texts were updated with the code, so none still treats an ignored `.sdlc/work/` as the only case.
- The docstrings of `folder_ignores()`, `_ours()` and the comment on `RECORD_PROBES` explain the probe list where someone adding a record would look, so `AGENTS.md` needs no new text.

**What I read**
- The change's `intent.md`, `spec.md`, `plan.md` and `decisions.md`. D1, skipping the check outside git, needs no doc line.
- `git status`, and `git diff` for `docs`, `scripts` and `skills`. I did not read the test diffs.
- A grep for `ignored`, `check-ignore`, `gitignore`, `work.ignored` and `readiness` across `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, the guides, the skills and the factory README. I judged the docs from those matches and the diff, not by reading each doc end to end.

I found no line in the four named docs that the diff makes false. I did not run the gate or any test.
