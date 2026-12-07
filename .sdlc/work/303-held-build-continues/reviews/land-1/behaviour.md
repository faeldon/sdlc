VERDICT: PASS

## Notes

The rebased change does what the spec says on the hold path. I ran the real `factory.py` and `sdlc.py` from this worktree against a scratch repo.

- **Approving hold:** `start` offered `yes, build once 288 land`, with the whole run named in the question. `hold` refused a stale digest, then wrote `HELD:`, `SINCE:`, `APPROVES:` and `RUN:`.
- **Release:** it was refused while 288 was open. After the close, `hold --wait` and `start` both gave `starts: true`. `hold --release` succeeded once, refused a second time, and the next `start` gave `released: null`.
- **Changed config:** with `rounds` changed on the base branch, `start` gave `starts: false`, named why and spent the yes (`voided`). Restoring `rounds` did not bring the approval back.
- **Plain hold:** it wrote no approval, and `start` gave `released: null` after the close.
- **`status`:** it read `waits on 294 to land, then builds on its approved run` while waiting. Once 294's worktree was gone, it read `/sdlc-factory:build 011 starts its approved run, with no question`.
- **Scratch closes:** these were empty `Close <change>` commits, not a real ship and close. `status` went on showing a wait until I also removed the closed change's worktree and branch, as a real close does. The other held changes in that output still show a wait for this reason.
- **Landing conflicts:** `tests/test_modules.py`, resolved in `build/land-1.md`, passes all 103 of its tests. I found no conflict markers in the code, tests, docs or `AGENTS.md`.
- **Named tests:** the 145 selected hold and release tests passed, including those for the landing's and the train's `released` report. I ran no real train.
- **Not run:** I started no agent session, so the build skill's background wait and its start with no question remain the person's paid check in the spec's Verification section.
- **Whole suite:** I saw no gate record for this landing round, and `build/land-1.md` says the gate runs the full suite at the train's tip. `build/round-4.gate.md` is from before the rebase. I did not run the suite.
- **`checks.md`:** the change has none, so there is nothing to predict.

## Evidence

$ S=<tmp>/tmp.q1ZcONDO4o; R=$(mktemp -d) && python3 -I $S/e2e.py $R "$PWD" && python3 -I $S/status.py $R "$PWD" && git -C $R/host worktree remove --force .claude/worktrees/294-fourth-wait && git -C $R/host branch -q -D 294-fourth-wait && W="$PWD" && cd $R/host && uv run --quiet --script "$W"/scripts/sdlc.py status
$ uv run --group dev pytest -q -n 4 tests/test_factory.py tests/test_factory_seed.py tests/test_land.py tests/test_train.py tests/test_board.py tests/test_modules.py tests/test_skills.py -k "held or hold or released or release_is_spent or run_digest or run_fields or seen_names or approving or land_skill_reports or record_is_one_name or record_names"
$ uv run --group dev pytest -q -n 4 tests/test_modules.py
$ git grep -n -E '^(<<<<<<<|>>>>>>>) ' -- plugins scripts tests docs AGENTS.md
