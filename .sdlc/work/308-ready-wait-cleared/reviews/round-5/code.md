VERDICT: PASS

## Notes

The one change kept from round 4 is made. In `plugins/factory/scripts/landing.py`, the shipped-but-uncommitted branch of `land_parts()` now also requires the latest vouched attempt to be `PASS`. `test_a_fail_after_a_refused_commit_leaves_the_checks_unpassed` covers the reported steps: `precheck` passes, the commit is refused, `accept` then fails, the checks show unpassed and `auto` is refused. My round-4 nit about that branch ignoring the record's verdict is fixed by the same edit.

- NIT: plugins/factory/skills/build/SKILL.md:719: the new `precheck` paragraph has a line well past the wrap width of its neighbours {style S low}

The long line now sits at about line 744.

**One limit of the shipped-but-uncommitted branch, for the person to know about.** I found this by reading the code and did not run it. It is not a finding against this rework, because the branch's skipping of the digest comparison was already there in round 4. The branch reads the last verdict without comparing what it ran on. So if someone edits `checks.md` after a refused commit and does not run `accept` again, the new command would still show as passed. It takes a hand edit inside that narrow window.

**Done well:** the new test reproduces the reported sequence end to end, through a real commit hook and a real `accept`, and checks both what is shown and that the landing is refused. The comment above the branch says why the digest is not compared there.

**What I ran:** `uv run --group dev pytest -q tests/test_land.py -k "refused_commit or passed_checks_commits_on_rerun or failed_held_or_stale"`, with 6 passed. The round-5 gate record shows `./check.sh` passed (exit 0). I read its verdict and the end of its output, which does not include the test count.
