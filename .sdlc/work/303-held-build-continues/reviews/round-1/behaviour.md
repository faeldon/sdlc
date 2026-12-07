VERDICT: PASS

## Notes

I ran the hold path with the real scripts in scratch repos. It behaved as the spec says.

- **Build approval:** `start` offered `yes, build once 001 land / yes / change the reviewers or rounds / no`, with the plain hold in `typed`.
  - `hold --approves build --run` wrote the four-line record, and `status` read `waits on 001 to land, then builds on its approved run`.
  - After `001` shipped and closed, `hold --wait` returned `starts: true`, and `status` read `/sdlc-factory:build 002 starts its approved run, with no question`.
  - `hold --release` then `fresh` both succeeded, and a second release was refused as spent.
- **Spec approval:** a Tier 2 at `plan` held with `--approves spec` released and freshed the same way.
- **Stops:** with `001` dropped and `rounds` changed on the base branch, `--wait` and `--release` named both reasons. The release wrote nothing, and `start` asked its plain question.
  - That question still said "up to 3 rounds", because it reads the change's checkout before `fresh`. This is related to the open default D1, so I haven't raised it again.
- **Landing report:** I didn't run a real train. R8 rests on its two named tests, which passed.
- **Not run:** no agent session was started, so the build skill's own conduct (background wait, no question, builder start) is only read from `SKILL.md` and its test. The spec's Verification section leaves that paid run to the person.
- **`checks.md`:** the change has none, so there is nothing to predict.
- **Whole suite:** the round's gate record, `build/round-1.gate.md`, reads PASS on its second attempt. I didn't rerun it.

## Evidence

$ S=<tmp>/tmp.8ebNPzuQF0; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; git -C $S/host/.claude/worktrees/001-open-one commit -qm "Add a line" && cd $S/host && uv run --quiet --script "$C" close 001 >/dev/null; git log --oneline -4; cd .claude/worktrees/002-reopen-drafts && uv run --quiet --script "$F" hold 002 --wait; echo "wait exit $?"; uv run --quiet --script "$C" status | grep -A3 '002 '; uv run --quiet --script "$F" start 002 --for build | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['released'],d['hold'],d['refusals'],d['behind'],d['warnings'])"
$ S=<tmp>/tmp.8ebNPzuQF0; F="$PWD/plugins/factory/scripts/factory.py"; cd $S/host/.claude/worktrees/002-reopen-drafts && uv run --quiet --script "$F" hold 002 --release && uv run --quiet --script "$F" fresh 002; echo "exit $?"; cat .sdlc/work/002-reopen-drafts/runs/held.md; git status --short; uv run --quiet --script "$F" hold 002 --release; echo "second release exit $?"
$ S=<tmp>/tmp.8ebNPzuQF0; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; bash $S/setup.sh $S/b "$PWD" >/dev/null && H=$S/b/host && cd $H/.claude/worktrees/002-reopen-drafts && RUN=$(uv run --quiet --script "$F" start 002 --for build | python3 -c "import json,sys;print(json.load(sys.stdin)['hold']['run'])") && uv run --quiet --script "$F" hold 002 --on 001 --approves build --run $RUN >/dev/null && printf 'rounds = 2\n' > $H/.sdlc/factory.toml && git -C $H add -A .sdlc/factory.toml && git -C $H commit -qm rounds && python3 -c "p='$H/.claude/worktrees/001-open-one/.sdlc/work/001-open-one/intent.md';s=open(p).read().replace('stage: plan','stage: dropped');open(p,'w').write(s)" && uv run --quiet --script "$F" hold 002 --wait; uv run --quiet --script "$F" hold 002 --release; echo "release exit $?"; cat .sdlc/work/002-reopen-drafts/runs/held.md; uv run --quiet --script "$F" start 002 --for build | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['question']);print(d['hold'],d['warnings'])"
$ S=<tmp>/tmp.8ebNPzuQF0; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; bash $S/setup.sh $S/c "$PWD" >/dev/null && H=$S/c/host && cd $H/.claude/worktrees/002-reopen-drafts && sed -i '' 's/^tier: 1/tier: 2/' .sdlc/work/002-reopen-drafts/intent.md && git commit -qam tier2 && RUN=$(uv run --quiet --script "$F" start 002 --for build | python3 -c "import json,sys;print(json.load(sys.stdin)['hold']['run'])") && uv run --quiet --script "$F" hold 002 --on 001 --approves spec --run $RUN >/dev/null && python3 -c "import re;p='$H/.claude/worktrees/001-open-one/.sdlc/work/001-open-one/intent.md';s=open(p).read();s=re.sub(r'impact:.*','impact: patch',s);open(p,'w').write(s)" && (cd ../001-open-one && echo two >> app.txt && uv run --quiet --script "$C" ship 001 >/dev/null && git commit -qm "Add a line") && (cd $H && uv run --quiet --script "$C" close 001 >/dev/null) && uv run --quiet --script "$F" hold 002 --wait && uv run --quiet --script "$F" hold 002 --release && uv run --quiet --script "$F" fresh 002
$ uv run --group dev pytest -q tests/test_land.py::test_a_close_reports_the_holds_it_released tests/test_train.py::test_the_loop_reports_released_holds tests/test_modules.py::test_the_held_record_is_one_name
$ uv run --group dev pytest -q tests/test_factory.py -k "held_question_approves or run_digest or approving_hold or hold_from_before or released_hold or release_is_spent or hold_wait or hold_refuses or released_holds or docs_name_the_approving or held_step_names or starts_a_released" tests/test_modules.py
