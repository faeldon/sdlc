VERDICT: PASS

## Notes

**End-to-end path.** The spec's own run, `release --check` on `main` in this repo, is left to the person. I ran the closest thing instead: a scratch repo at 1.2.3 with three closed changes marked `major`, `minor` and `breaking`, using this worktree's `sdlc.py`.
- `status` said a release is due for breaking changes 002 and 004, and proposed 1.3.0.
- `release --check` proposed 1.3.0, read the old `major` as `breaking`, listed the breaking changes first under **Breaking changes** and the rest under **Other changes**, and showed `next_major` as "None planned".
- `--version 3.0.0` was accepted and `--version 1.2.3` was refused.
- `release` put both headings in the tag message and the commit message.
- `ship` refused `impact: major`, named `breaking`, exited 1 and left `intent.md` byte for byte.

**Tests and gate.** The new and changed impact tests I selected passed. `drift` reported nothing breaking, to refresh or to report. The gate record for round 1 is a PASS with `Scope: round`, so it is not the whole suite.

**checks.md** (read, not run):
- **The docs name breaking:** I expect exit 0. The guide and REFERENCE.md both have the `breaking` table row and no `major` row. Each says `impact: major` once, in the sentence about history, and names `/sdlc:release X.0.0`. The guide has "never added up from changes", REFERENCE.md has `next_major`, and the direction template has the sentence about a person deciding a major.
- **No skill offers major:** I expect exit 0. My own word search of the listed files found `major` only in wording about major versions or releases, none offering it as an impact. The release skill names `next_major` and holds the required sentence.

**Not run.** My first two shell calls (reading the change folder) exited 75 because the machine's slots stayed short. I read those files with the Read tool instead, and later calls ran normally. The skill cases are paid runs and the person's choice.

## Evidence

```
$ bash "$TMPDIR/b546/e2e.sh" "$PWD"
$ uv run --group dev pytest tests/test_archive.py tests/test_autopilot.py tests/test_bugs.py tests/test_land.py tests/test_metrics.py tests/test_release.py tests/test_release_pull_request.py tests/test_release_units.py tests/test_retro.py tests/test_sdlc.py tests/test_setup_lifecycle.py -q -k "impact_major or change_risk or bug_count or wrapped_line or highest_impact or major_version or next_major or notes_lead or breaking or ship_refuses_major or old_major or next_major_release"
$ uv run --group dev pytest tests/test_train.py tests/test_land.py tests/test_autopilot.py tests/test_feature_map.py -q -k "impact or risk or feature or surface"
$ uv run --quiet --script scripts/sdlc.py drift
```
