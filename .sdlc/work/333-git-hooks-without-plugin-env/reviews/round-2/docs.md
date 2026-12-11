VERDICT: PASS

## Notes

No nits. The one handed to the builder last round (`docs/REFERENCE.md:285`) is done: lines 291–293 now say that git commands get the same environment, so a hook git fires finds the person's `python`.

**Done well**
- The new sentence sits in *The environment a host's command gets*, where a host with a failing hook would look. It comes right after the `VIRTUAL_ENV` caveat, so that limit visibly applies to hooks too.
- It names real hooks (`pre-commit`, `post-checkout`, `pre-push`) and says what the reader will see, without exposing the `git_env()` internals.
- The AGENTS.md clause says the same rule from the maintainer's side, naming `git_env()`, and the two agree.

**Checked**
- **Docs:** I read `docs/REFERENCE.md` lines 270–300, and searched `AGENTS.md`, `README.md` and `docs/` for hook and environment wording. I found nothing this diff makes false.
- **Rework:** of the two reworked paths, only `docs/REFERENCE.md` is a doc. `tests/test_modules.py` changes nothing a doc claims. The two changes kept last round are test-pass findings, so they aren't mine to re-judge.
- **"Every git command":** I grepped the git calls in `scripts/`, `plugins/factory/scripts/` and `hooks/`. The one I saw without `git_env()` is the GitHub tracker's `git remote -v` (`scripts/trackers/github.py:103`), the plan's named exemption. It fires no hook, so what the sentence tells a host still holds.
- **Change records:** the diff of `AGENTS.md`, `docs/REFERENCE.md`, `scripts/` and the factory's scripts, `plan.md`, part of `intent.md` (the output was truncated), and round 1's `docs.md`. There is no `decisions.md`.
