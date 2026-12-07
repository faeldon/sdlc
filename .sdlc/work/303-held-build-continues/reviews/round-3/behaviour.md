VERDICT: PASS

## Notes

I ran the hold path with the real scripts in scratch repos, and it did what the spec and decision D5 say.

- **Kept change from last round:** it is made, so I don't raise it again. `test_the_run_fields_are_the_run_start_names` runs on a host with non-default base-branch values, a gate and a sensitive list. It compares every `RUN_KEYS` field with `start`'s output, has `hold` accept `start`'s digest, and has `hold` refuse it once the sensitive list changes. It passed among the named tests.
- **Approved hold, then landing:**
  - The question offered `yes, build once 001 land` first, with the plain hold as a typed answer.
  - `status` read `waits on 001 to land, then builds on its approved run`.
  - After 001 shipped and closed, `hold --wait` gave `starts: true`, and `status` named the approved run with no question.
  - `start` gave `starts: true` and left the record unspent.
  - `hold --release` and then `fresh` succeeded, and `start` then gave `released: null`.
- **Release while still waiting:** it was refused with `still waits on 001`.
- **D5, base config changed after the yes:**
  - `hold --wait` named the reason and wrote nothing.
  - `start` added `RELEASED:` and reported it as `released.voided`.
  - After the config was reverted, `start` gave `released: null` and asked its ordinary question, so the old yes started nothing.
- **D5 side effect, from reading the code:** running `/sdlc-factory:build NNN` while the hold is still waiting also uses up the yes, because that run asks a question. This follows the D5 answer, and the builder's report names it for ship.
- **My setup slips:** two attempts to ship 001 in the scratch repo were refused, first for a missing `impact:` and then for an untracked file. Both came from my scratch setup, and the third attempt landed.
- **Not run:**
  - I started no agent session, so the build skill's background wait and builder start are only read from `SKILL.md`. The spec's Verification section leaves that paid run to the person.
  - I ran no real train. The landing's report rests on its tests in `tests/test_land.py` and `tests/test_train.py`.
- **`checks.md`:** the change has none, so there is nothing to predict.
- **Whole suite:** `build/round-3.gate.md` reads PASS. I didn't rerun it.

## Evidence

$ S=<tmp>/tmp.GB7KU1CdWE; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; H=$S/a/host; cd $H/.claude/worktrees/002-reopen-drafts && uv run --quiet --script "$F" start 002 --for build > $S/start.json && python3 -I -c "import json,sys;d=json.load(open(sys.argv[1]));print(d['question']);print(d['hold']);print(d['released'],d['refusals'])" $S/start.json && RUN=$(python3 -I -c "import json,sys;print(json.load(open(sys.argv[1]))['hold']['run'])" $S/start.json) && uv run --quiet --script "$F" hold 002 --on 001 --approves build --run $RUN && cat .sdlc/work/002-reopen-drafts/runs/held.md && uv run --quiet --script "$C" status
$ S=<tmp>/tmp.GB7KU1CdWE; F="$PWD/plugins/factory/scripts/factory.py"; cd $S/a/host/.claude/worktrees/002-reopen-drafts && uv run --quiet --script "$F" hold 002 --release
$ S=<tmp>/tmp.GB7KU1CdWE; F="$PWD/plugins/factory/scripts/factory.py"; C="$PWD/scripts/sdlc.py"; H=$S/a/host; cd $H/.claude/worktrees/001-open-one && uv run --quiet --script "$C" ship 001 --add src/one.py >/dev/null && git add -A && git commit -qm "Add one" && cd $H && uv run --quiet --script "$C" close 001 >/dev/null && git log --oneline -3 && cd $H/.claude/worktrees/002-reopen-drafts && uv run --quiet --script "$F" hold 002 --wait && uv run --quiet --script "$C" status | grep -A3 ' 002 ' && uv run --quiet --script "$F" start 002 --for build | python3 -I -c "import json,sys;d=json.load(sys.stdin);print('start released',d['released'],d['hold'],d['refusals'])" && cat .sdlc/work/002-reopen-drafts/runs/held.md && uv run --quiet --script "$F" hold 002 --release && uv run --quiet --script "$F" fresh 002 && cat .sdlc/work/002-reopen-drafts/runs/held.md && uv run --quiet --script "$F" start 002 --for build | python3 -I -c "import json,sys;d=json.load(sys.stdin);print('after release',d['released'])"
$ S=<tmp>/tmp.GB7KU1CdWE; F="$PWD/plugins/factory/scripts/factory.py"; bash $S/setup.sh $S/b && H=$S/b/host && cd $H/.claude/worktrees/002-reopen-drafts && RUN=$(uv run --quiet --script "$F" start 002 --for build | python3 -I -c "import json,sys;print(json.load(sys.stdin)['hold']['run'])") && uv run --quiet --script "$F" hold 002 --on 001 --approves build --run $RUN >/dev/null && git -C $H commit -q --allow-empty -m "Close 001-open-one" && printf 'rounds = 2\n' > $H/.sdlc/factory.toml && git -C $H add .sdlc/factory.toml && git -C $H commit -qm rounds && cp .sdlc/work/002-reopen-drafts/runs/held.md $S/held.before && uv run --quiet --script "$F" hold 002 --wait && cmp $S/held.before .sdlc/work/002-reopen-drafts/runs/held.md && echo "wait wrote nothing" && uv run --quiet --script "$F" start 002 --for build | python3 -I -c "import json,sys;d=json.load(sys.stdin);print('start released',d['released'],d['refusals'])" && cat .sdlc/work/002-reopen-drafts/runs/held.md && git -C $H revert --no-edit HEAD >/dev/null && uv run --quiet --script "$F" start 002 --for build | python3 -I -c "import json,sys;d=json.load(sys.stdin);print('after revert',d['released'],d['question'][:80])"
$ uv run --group dev pytest -q -n 4 tests/test_factory.py tests/test_factory_seed.py tests/test_land.py tests/test_train.py tests/test_board.py tests/test_modules.py tests/test_skills.py -k "held_question_approves or run_digest or run_fields or approving_hold or hold_from_before or released_hold or release_is_spent or hold_wait or hold_refuses or mixed_wait or past_where_it_stands or released_holds or holds_it_released or docs_name_the_approving or held_step_names or starts_a_released or waits_out_a_hold or held_record or stop_that_asks or land_skill_reports"
