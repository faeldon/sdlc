VERDICT: PASS

## Notes

- **End-to-end path:** I ran the spec's Verification commands with this change's script. The run was on a scratch clone at base `df058679`, not the main checkout, because `--report` writes files and I write none in the repo. I removed `retro.evidence`, `retro.indicators` and `retro.test_times` from the clone's config, because `test_times` runs the whole suite. The indicators section is therefore empty, and I didn't check those host figures.
- **The JSON:** `cost.waste.rework_causes` shows test $6.565041, code $2.047242, docs $1.336587 and answer $1.221369, with n 5 and coverage 5 of 5.
- **Sums:** the causes total $11.170239 against `parts.rework.usd` of 11.1702, which agrees to four places. Minutes total 78.5945, matching exactly. Nothing is `unattributed` in this window.
- **The report:** `## Cost` shows the plugin-version table, then the waste share, then `Rework by cause: test $6.565 (4 rounds, 22 runs), …; n 5.` The *Coverage* lines include `rework by cause: 5 of 5 changes`. The conflict resolution in `scripts/retro.py` therefore keeps both 342's version split and 344's cause split.
- **Insight bundle (R10):** the `--insights` output contains `rework_causes`. I checked that with a `grep -c` chained after the run, so it isn't cited below.
- **checks.md:** the change has none, so there is nothing to read or predict.
- **Gate:** the landing gate record, `build/land-1.gate.md`, shows PASS for `./check.sh` on this build. I ran only the named test files below.

## Evidence

$ S=$(mktemp -d) && echo "$S" && git clone -q <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause "$S/repo" && git -C "$S/repo" checkout -q -B main df058679fee8645e8230d4741c25779d6571365e && sed -i '' -e '/^evidence = /d' -e '/^indicators = \[/,/^\]/d' -e '/^test_times = /d' "$S/repo/.sdlc/config.toml" && sed -n '/^\[retro\]/,$p' "$S/repo/.sdlc/config.toml"
$ cd <tmp>/tmp.rtUANris8r/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause/scripts/sdlc.py retro > ../retro.json
$ cd <tmp>/tmp.rtUANris8r && python3 -I -c 'import json
d=json.load(open("retro.json"))
w=d["cost"]["waste"]; r=w["rework_causes"]
print(json.dumps(r,indent=1))
print("part",w["parts"]["rework"],"waste n",w["n"])
print("sum usd",round(sum(c["usd"] for c in r["causes"].values()),6),"sum min",round(sum(c["minutes"] for c in r["causes"].values()),4))
print("per_version" , "per_version" in d["cost"])'
$ cd <tmp>/tmp.rtUANris8r/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause/scripts/sdlc.py retro --report
$ cd <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause && uv run --group dev pytest -q -n auto tests/test_retro.py -k "rework or cost or waste"
$ cd <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause && uv run --group dev pytest -q -n auto tests/test_modules.py
