VERDICT: PASS

## Notes

**End-to-end path.** I cloned this worktree into a scratch directory, set `main` to `cc75ae07`, removed `origin` and ran the change's own `sdlc.py` there. The clone command used a `$(mktemp -d)` substitution, so it isn't cited.

- `release --check` proposed 2.3.0 from 2.2.0, with this change as `breaking`. The notes open with `**Breaking changes**`, then `**Other changes**`, and `next_major` shows the direction doc's section.
- `release` made the release in the clone, and the `v2.3.0` tag message keeps both headings.
- After undoing that release in the clone, `--version 3.0.0` was accepted with no refusals.
- The `ship` refusal of `impact: major`, the already-shipped case and the tracker label swap were run as named tests, not by hand. They are among the 31 that passed.
- `drift` reports nothing breaking, to refresh or to report in this repo.

The spec also leaves the person a run of `release --check` on the real `main` after landing. The clone run stands in for it until then.

**Gate.** `build/land-2.gate.md` is a PASS of `./check.sh` on build `cc75ae07447f5c66`. The failure in `land-1.gate.md` (the `AGENTS.md` map running past 400 lines) does not recur there.

**checks.md** (read, not run). `build/land-accept.md` records both passing on this build.

- **The docs name breaking:** I expect exit 0. The guide and REFERENCE.md are unchanged since the build that record covers, and `drift` is clean.
- **No skill offers major:** I expect exit 0, for the same reason. The listed files are part of that same build.

## Evidence

```
$ cd <tmp>/tmp.0Gq54t468L/repo && uv run --quiet --script scripts/sdlc.py release --check
$ cd <tmp>/tmp.0Gq54t468L/repo && uv run --quiet --script scripts/sdlc.py release
$ cd <tmp>/tmp.0Gq54t468L/repo && git tag -l --format='%(contents)' v2.3.0
$ cd <tmp>/tmp.0Gq54t468L/repo && git tag -d v2.3.0 && git reset -q --keep HEAD~1 && uv run --quiet --script scripts/sdlc.py release --check --version 3.0.0 | grep -E '"(version|next|tag|refusals)"'
$ cd <path-to-clone> && uv run --group dev pytest -q tests/test_release.py tests/test_sdlc.py tests/test_archive.py -k "breaking or impact_major or next_major or next_version or major"
$ cd <path-to-clone> && uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_autopilot.py tests/test_retro.py tests/test_bugs.py tests/test_setup_lifecycle.py tests/test_metrics.py -k "breaking or impact or major or fixes or bug_count or requirements or wrapped"
$ cd <path-to-clone> && uv run --quiet --script scripts/sdlc.py drift
```
