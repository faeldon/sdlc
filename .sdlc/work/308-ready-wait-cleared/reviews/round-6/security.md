I checked the one change kept from round 5, and the rework makes it. Writing up the verdict now.

VERDICT: PASS

## Notes

- **The kept change is made.** `factory.accept_build()` (`plugins/factory/scripts/factory.py:7786`) now uses the uncommitted build's digest for a change that is `stage: shipped` but whose commit failed (`_commit_failed()`). The digest covers the diff against the base and `checks.md`. So if `checks.md` or the code is edited after a refused commit, it no longer matches the `PASS` that `precheck` recorded. `_accept_state()` then returns None, the checks show unpassed, `land_signals()` raises the checks signal, and `land --by auto` is refused. A person or the builder can't edit a command after a refused commit and have the train run it unattended as `by=auto`. That was the one way an unread command could be approved, and it's closed.
- **The new test proves it.** `tests/test_land.py::test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed` follows the steps from round 5: a passed `precheck`, a refused commit, `checks.md` edited, and no `accept`. It then asserts the checks are unpassed, `land-check` isn't `clear`, `auto` is refused, and no `Sdlc-Landed` commit is made.
- **Earlier fixes still hold.** The round 3 rerun test (`test_an_auto_landing_with_passed_checks_commits_on_rerun`) still passes, so the digest stays stable across ship's stamp. That works because ship writes only inside the change's folder, which the digest leaves out. The round 5 `FAIL` case (`test_a_fail_after_a_refused_commit_leaves_the_checks_unpassed`) also still passes.
- **The new record names are pinned.** In `scripts/factory_records.py`, the new names (`READY_WAITS`, `TRAIN_LOG`, `PRECHECK_BY`, `landing_accepts`) are added to `RECORD_NAMES` in `tests/test_modules.py`, and a new test compares three of them against the factory's values.
- **One Low finding, metrics only, not a CHANGE.** `landing_accepts()` decides an attempt came from `precheck` by finding a line equal to `By: precheck`. The checks' output is indented, so a command's output can't produce that line. Even a forged line would only lower the retrospective's count of accept stops; nothing is gated on it.
- **My round 5 nit is resolved.** The comment at `landing.py:553` now says the record holds "one verdict for the change's checks together, never each its own".
- **What I checked and ran.** I read the round 6 gate record: `GATE: PASS`, `./check.sh`, exit 0. I ran `uv run --group dev pytest -q tests/test_land.py -k "refused_commit or commits_on_rerun or passed or precheck"`: 22 passed.
