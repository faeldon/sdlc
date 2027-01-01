VERDICT: PASS

## Notes

All six `checks.md` sections are ones I expect to pass. I read each one and ran only their plain `grep` and `test` lines, never the sections themselves.
- **The bugs question claims no finding was the bug:** I expect a pass. Its first line starts with `-- `, and neither that line nor the `AS` names (`fixed`, `traced`, `reviewed`, `left_unfixed`, `on_file`, `left_one`) contain `caught`, `missed`, `named` or `was the bug`. ` AS left_unfixed` is present.
- **This repo's question is a file, and no plugin code names it:** I expect a pass. `.sdlc/questions/code-review-trial.sql` exists and its first line starts `-- How the /code-review trial is going`. No file outside `.sdlc/` names `code-review-trial`.
- **The retro skill names the questions field (two checks):** both pass. The `questions` bullet is in Step 0 and `.sdlc/questions/*.sql` is named.
- **The docs name the questions (four checks):** all four pass. I found the REFERENCE heading and its changed sentence, and both CONTRIBUTING rows.

`.sdlc/questions/code-review-trial.sql` is untracked. The spec reads repo questions from the base branch's commit, so this repo's own question doesn't show in `retro` yet. That is the spec working as written. The landing commits the file, and it will then run.

I did not rerun the gate or the suite. The gate record `build/round-1.gate.md` is PASS (`./check.sh --round --remote`, exit 0, attempt 1).

## Evidence

From the worktree I ran `uv run --quiet --script scripts/sdlc.py retro`, the path the spec describes. It exited 0 and its JSON has a `questions` key. `problems` is empty.
- **Order and shape:** it lists two plugin questions in name order, `bugs-past-review` then `stops-by-stage`. Each entry has `name`, `asks`, `source: plugin`, `state: ok`, `columns`, `rows`, `more: 0` and `why: null`.
- **`bugs-past-review`:** it answered with no rows. The columns are `severity`, `fixed`, `traced`, `reviewed` and `left_unfixed`.
- **`stops-by-stage`:** it answered with live data: `intent` measured 3, stops 2, response 30, away 0, and `ship` measured 3, stops 3, response 2, away 0.
- **Not run:** I did not run the named tests or render the report's `## Questions` section. The round gate covers them.
