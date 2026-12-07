The kept fix is in place and 10 named tests pass; I'm writing up the round 6 review now.

VERDICT: PASS

## Notes

**The change kept from round 5 is made.**
- `accept_build()` now keeps the uncommitted digest while a change is shipped and its commit has failed. An edit to `checks.md`, or to the build, after a refused commit therefore makes the `PASS` stale.
- The `_shipped_uncommitted()` / `settled=True` branch is gone from `land_parts()`.
- `test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed` follows the reported steps. It expects the checks unpassed, `clear` false, `auto` refused and no landing commit.
- An unedited rerun still commits as `by=auto`.

Moving `_commit_failed()` into `factory.py` follows the script and module boundary that `tests/test_modules.py` enforces. Its body is unchanged and all its callers in `landing.py` now point to it. I found nothing the rework broke.

The round 5 nit is still true; the line is now at 744:

- NIT: plugins/factory/skills/build/SKILL.md:719: the new `precheck` paragraph has a line well past the wrap width of its neighbours {style S low}

**Done well:** the fix changes how a pass is matched to the build, rather than adding another condition to `land_parts()`. One rule now covers `stage: build`, `stage: test` and a refused commit.

**What I ran:** `uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py -k "refused_commit or passed_checks_commits_on_rerun or failed_held_or_stale or pass_recorded_at_build or commit_failed_commits_on_rerun or unvouched_pass"`, with 10 passed. The round 6 gate record shows `./check.sh` passed (exit 0). The part of its output I read has no test count.
