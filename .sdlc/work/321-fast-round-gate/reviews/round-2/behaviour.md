VERDICT: PASS

## Notes

**End-to-end path.** I used a scratch copy of the worktree whose base branch sets `round_check = "./round-check.sh"`. The change was one comment in a test file and one new text file.

- **First attempt:** `factory.py gate 321` recorded `Command: ./round-check.sh` and `Scope: round`. It failed in 0.7 s at `ruff format --check`, because my scratch edit was badly formatted. The check stopped at that step, as it should.
- **Second attempt:** after I fixed the edit, it passed in 23.6 s, under the 60 s target for a small round, and both validates passed.

**Last round's misses are fixed:**

- Breaking `_inherit_lock` in `scripts/closing.py` now selects `tests/test_cleanup.py` and `tests/test_push.py` (33 files picked).
- `callers({"pipeline_counts"})` now includes `_pipeline`.
- A change inside `cmd_ship` now selects `tests/test_ship_rounds.py` and `tests/test_ship_marker.py` (43 files picked).

**Other kept changes.** The test and docs changes kept last round are all present in `tests/test_round_tests.py`, `docs/REFERENCE.md` and the agent files, so I raise none again.

**This round's gate.** `build/round-2.gate.md` is green and ran `./check.sh` in full, with no `Scope:` line. That is expected: the real base branch has no `round_check` yet.

**Speed on large rounds.** The 60 s target is for a typical round, and I only timed a very small one. The builder reports 66 or 67 of 73 test files picked for a change to `factory_records.py` or `factory.py` on this change's diff, so those rounds will probably take much longer. The spec leaves the timing for the person to check after landing, and D2 is still an open default.

**checks.md.** This change has none, so there is nothing to predict.

**Not run.** I did not run the landing gate or the hand gate end to end, since either would run the whole suite. Their tests are among the 580 that passed.

## Evidence

$ cd /tmp/beh321.QXPGOA/repo && python3 -c "
p='scripts/closing.py';s=open(p).read();open(p,'w').write(s.replace('    key = str(_lock_path(home))\n    if held != key:','    key = str(_lock_path(home))\n    if held == key:',1))" && SDLC_CHANGED=scripts/closing.py SDLC_FORK=$(git rev-parse HEAD) uv run --quiet --script .sdlc/round-tests.py > ../picked.txt; echo $?; wc -l ../picked.txt; grep -E "test_(cleanup|push|close|adoption)" ../picked.txt; git checkout -q scripts/closing.py
$ cd /tmp/beh321.QXPGOA/repo && python3 -c "
import importlib.util,pathlib
s=importlib.util.spec_from_file_location('rt','.sdlc/round-tests.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
r=pathlib.Path('.')
print('_pipeline' in m.callers(r,{'pipeline_counts'}))
c=m.callers(r,{'cmd_ship'});run={v for d,v in m.commands(r).items() if d in c};print(sorted(run))
" && python3 -c "
p='scripts/sdlc.py';s=open(p).read();i=s.index('def cmd_ship(');j=s.index('\"\"\"',i)+3;open(p,'w').write(s[:j]+'x '+s[j:])" && SDLC_CHANGED=scripts/sdlc.py SDLC_FORK=$(git rev-parse HEAD) uv run --quiet --script .sdlc/round-tests.py > ../ship.txt; wc -l ../ship.txt; grep -E "test_ship_(rounds|marker)" ../ship.txt; git checkout -q scripts/sdlc.py
$ cd /tmp/beh321.QXPGOA/repo && uv run --quiet --script plugins/factory/scripts/factory.py gate 321
$ cat /tmp/beh321.QXPGOA/repo/.sdlc/work/321-fast-round-gate/build/round-1.gate.md
$ uv run --group dev pytest -q -n 4 tests/test_round_tests.py tests/test_factory_gate.py tests/test_hand_gate.py tests/test_retro.py tests/test_config_resolution.py tests/test_factory_docs.py
