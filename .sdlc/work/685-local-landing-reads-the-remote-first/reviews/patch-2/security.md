VERDICT: PASS

## Notes

**Does the round fix the red landing gate?** Yes. Attempt 1 of `build/land-1.gate.md` failed 52 tests for a single reason: `scripts/closing.py` defined `_landing_refusals()` twice. This change's version came first (line 1611). 682's direct and pull-request landing check came later (line 2981) and replaced it at import. So `_close_refusals()` ran 682's checks instead of this change's reading of the remote's base. No `pull` key was written, which explains the `KeyError: 'pull'` failures. The pull refusals never ran, and the deploy and output checks ran twice (the unpack errors in `test_deploy.py`, the output differences in `test_archive.py`).

The round renames this change's function to `_pull_refusals()` in all four places: the definition, its one call in `_close_refusals()`, and the docstrings of `cmd_close()` and `landing_pull()`. I checked:
- **682's code is unchanged.** `git grep` shows every `_landing_refusals` that's left is 682's: its definition at 2981, its callers `_proposal_refusals()` (2978) and the direct landing (4111), and its tests in `test_deploy_lifecycle.py` and `test_direct_landing.py`.
- **No name is defined twice any more.** An `ast` scan of top-level definitions in `scripts/closing.py` and `scripts/sdlc.py` found no repeats. `_release_pull_refusals()` in `sdlc.py` is a different name and doesn't clash.
- **The builder's evidence covers the failures.** It shows 423 + 2 named tests passing and a remote gate run (52674523007) passing. The factory re-runs the landing gate, and I didn't run it.

**Trust boundaries and STRIDE.** The round adds no input, command, path or dependency. Its only security effect is to bring back controls that the shadowing had silently switched off for a local close:
- **Tampering / elevation:** the D4 guard is back. A pull that changes the deploy or cleanup command after the yes was given is refused, so a command fetched from the remote can't run on a yes that didn't name it.
- **Integrity:** a base that has diverged from the remote's is refused again. So is a base the pull couldn't bring up to date, and, where close pushes, a remote that can't be read.

While the bug stood, a local close would have merged and pushed without these checks. That makes the fix a security improvement, not a new risk. It only ever existed when the two changes were stacked in the train, so it never reached the base branch.

**Medium (worth guarding against next time):** shadowing a name silently switched off a security-relevant check. The gate caught it only because tests happened to depend on the `pull` key. As the builder says, ruff doesn't flag a name that's redefined after it has already been used. A static test that fails when a module in `scripts/` or `plugins/factory/scripts/` defines the same top-level name twice would catch this whenever two changes meet in a train.

- NIT: tests/test_modules.py:1: no static test refuses a top-level function defined twice in a script module; a train that stacks two changes can silently replace one's security check with the other's (the land-1 failure). Add an `ast` scan to `--static` {tests S med}

**Checked:**
- the round's diff against 6933416
- `git status`
- `git grep` for both names across `scripts`, `tests` and `docs`
- the `ast` scan for names defined twice
- `_pull_refusals()`, `_close_refusals()`, `_proposal_refusals()` and 682's `_landing_refusals()` as they now read
- the builder's report and evidence

The other files in the diff are factory run records (costs, times, sessions), with no secrets in them. `land-1.gate.md` only shows as deleted because it is now untracked.
