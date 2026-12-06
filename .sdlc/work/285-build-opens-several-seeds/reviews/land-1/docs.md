VERDICT: PASS

The docs still match the diff, so there are no CHANGE lines.

I found no false line. The diff changes `/sdlc-factory:build` to take a group of seeds and to run `worktree_setup` after its yes. `AGENTS.md` and the factory README cover both, and `docs/REFERENCE.md` covers the setup change and the new `taken_by` key on nits. I checked each of these against the diff:
- **`AGENTS.md`:** the *Writes before a WAIT* paragraph now says "a seed group", names `<lead>` as the folder, and says no host command runs until `open-seed`. The factory paragraph names `_run_setup()` as the exception to `_run_check()` being the only place a host command runs.
- **`plugins/factory/README.md`:** the seed path says it takes a group, shows the setup command in the question, and runs it once from the main checkout. It says a `;` batch goes through `/sdlc:intent`. The `_run_check()` paragraph carries the same exception.
- **`docs/REFERENCE.md`:** the `worktree_setup` comment names `/sdlc-factory:build`, and the `nits` paragraph adds the `taken_by` key, which the `_nits_report` change in `scripts/sdlc.py` supports.
- **`docs/FEATURES.md:95`:** "given a seed's register id" is narrower than the new behaviour, but not false. That doc's line is a one-line summary, so I raise nothing on it.

## Notes
- NIT: docs/FEATURES.md:95: the build summary says "a seed's register id", where it now takes several ids. {docs S low}
- NIT: plugins/factory/README.md:30: the README says the seed folder is "named by its first id", and the sentence then breaks across lines. It reads fine, but it could say "the group's lead id" to match the code and `AGENTS.md`. {docs S low}
- Done well: the same exception wording appears in `AGENTS.md` and the factory README, and the register reference gets its new key in the paragraph that already describes the `building` key.
- Docs read: `AGENTS.md`, `docs/REFERENCE.md`, `docs/FEATURES.md`, `docs/PROCESS.md`, `README.md` and `plugins/factory/README.md` (all as diff hunks or by grep for `worktree_setup`, "register id" and seed). I also read `intent.md` and the `sdlc.py` hunk. I did not read the full `spec.md` or `plan.md`.
