DECISION: READY

**Why:** Both round-2 reviews that ran the code (`code` and `behaviour`) return PASS, as do `docs` and `ux`. The round-2 gate is `GATE: PASS`. The two changes kept from round 1 are fixed: a redirect is no longer read as a test path, and value-taking pytest options such as `--cov src` now fall to `suite`. The sizing errs towards the larger `suite` kind when unsure, so the guard that a fit weight never exceeds the fixed weight still holds. The Outcome's shapes (`./check.sh`, bare `pytest`, `-n 1`, `ruff check`, `git status`) were checked by running `command_kind()`. I didn't see the ui round-2 report, and I haven't seen the plan, the build notes or the diff.

**Open items**
- None open as CHANGE. Three minor NITs are listed only in the reviews: untested `COMMAND_ENDS` tokens (code), reflowing long doc lines in `MACHINE.md` and `README.md` (docs), and the hand-kept `PYTEST_VALUED` list (ux, no change asked). No `notes.md` exists, so none is carried.

**Decisions to confirm**
- No blocking decision and no open default. D1 and D2 are agent findings: neither asks anything of the build, and the landing's question shows them.

**What the person should see at the landing**
- SHOWN: `pytest -k foo`, `cd x && pytest -q`, a bare directory such as `pytest tests`, and `pytest tests/a.py -n auto` are all sized `suite` — this is the conservative side the spec asks for, and it only costs a larger reservation for those shapes (D1, D2).
- SHOWN: the wait cause now reads `cores reserved`, and the step's stderr line names the load beside the reserved total — a wait that used to say "cores busy" will read differently in `status` and the board.

**For the person at ship**
- Start with `command_kind()`, `_pytest_suite` and `PYTEST_VALUED` in `plugins/factory/scripts/factory.py` (about line 9225 on). Then look at `measured_cores()` and the history trim in `machine_pool.py`, and at `CAUSE_WORDS["cpu"]` in `scripts/sdlc.py`.
- The intent says 560 edits the same functions (`command_hold()`, `cmd_command_run()`), so the two land together as a train.
- No published interface is touched beyond what the intent's Affected section names.

- IMPACT: patch — agents' commands are sized by kind, so fewer wait for cores, and the cause wording changes; nobody holding the previous release has to do anything differently.
