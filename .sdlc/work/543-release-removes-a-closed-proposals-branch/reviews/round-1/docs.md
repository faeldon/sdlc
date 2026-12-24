VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:2074: "the next one through a pull request replaces the commit release left there" follows a list that includes "somebody else pushed to the branch". In that case the next proposal stops instead, as the bullet below and R11 say. Adding "with nothing pushed on top of it" would fix it. {docs S low}
- NIT: docs/REFERENCE.md:2078: nothing here says that a failed proposal now removes a new file `after_bump` staged, so the rerun makes it again. Only `skills/release/pull-request.md` says so. A clause after "A file only your disk has" would cover it. The line at 1926, "a new untracked file it makes is listed", still holds. {docs S low}

**Done well:** the docs name the deletion, what permits it, each reason the branch stays and the ref that is now kept. AGENTS.md's push invariant was rewritten to match the new caller of `_drop_release_branch()`, and the docstring and `RELEASE_RECORD` comment were updated with the code.

**What I read:**
- The change's `intent.md` (partly cut off in the output), `plan.md` and `checks.md`. `spec.md` was mostly cut off; I saw only the R6 and R14 to R16 lines.
- The diff outside the tests and `.sdlc/work/`.
- The release sections of `docs/REFERENCE.md`.
- Searches of `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for the release branch, `after_bump`, pushes and the kept ref.

I ran `git status`, `git diff`, `grep` and `sed` only, not the gate or any tests.
