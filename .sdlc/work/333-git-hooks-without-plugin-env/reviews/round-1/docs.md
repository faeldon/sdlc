VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:285: "The environment a host's command gets" is where a host would check what its git hooks see, and it names only host commands and agent sessions. The line is still true, and AGENTS.md and `git_env()`'s docstring already state the new rule. One sentence would help, saying that git, and so any hook it fires, gets the same environment. {docs S med}

**Done well**
- The AGENTS.md edit is one clause, added to the existing `host_env()` sentence. It says what the rule is and why: a hook git fires finds the person's `python`.
- The `host_env()`, `child_env()` and `landing._git_run()` docstrings were updated with the code. `_git_run()`'s now matches the new meaning of `env`, which is values laid over the base environment rather than a whole environment.
- The existing doc test now checks that AGENTS.md names `git_env()`, as spec R9 asks.

**Checked**
- **Docs read:** I searched `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for environment, virtualenv and hook wording, and read REFERENCE.md lines 265–308. I found nothing the diff makes false. AGENTS.md I checked against the diff.
- **Beyond the named docs:** I also searched `docs/FEATURES.md` (listed by the same search) and read `plugins/factory/README.md` lines 1005–1029. Nothing there is made false. The only other `AGENTS.md` files are eval fixtures, and neither sits above a changed path.
- **Change records:** `intent.md`, `spec.md`, `plan.md`, `build/round-1.md`, and the diff of `AGENTS.md`, `scripts/` and `plugins/`. There is no `decisions.md`.
- **The "every git call" claim:** I grepped the git calls in `scripts/trackers/`. `github.py:103` (`git remote -v`) still runs without `git_env()`. That is the spec's named exemption, it is in a tracker rather than either script, and it only reads config, so the AGENTS.md sentence holds.
