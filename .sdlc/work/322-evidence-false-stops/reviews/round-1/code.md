VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/evidence.py:782: a citation whose every run was refused can still pass with no problem, which breaks R3. Refused calls are now left out of `calls`, so `call` and `part` are both None. The copied-output skip (`_command_key(f"$ {command}") in printed: continue`) then runs before the `_refused_why()` check. Any call whose output holds the line `$ <command>` triggers it, for example a mend session that runs `cat` or `tail` on its earlier report, whose `## Evidence` lines are at the end. Before this change that citation stopped as `CITED_NO_EXIT`. Fix: look up `why = _refused_why(...)` when `call` and `part` are None, skip as copied output only when `why` is None, and otherwise count the citation and raise `CITED_REFUSED`. Add a case to `test_a_citation_only_refused_says_to_rerun_it_alone` where another call prints `$ {PYTEST}` and a second cited command ran green.

## Notes

- NIT: plugins/factory/agents/reviewer-behaviour.md:112: the rewrapped paragraph leaves one line far longer than its neighbours ("is no `$ ` line: list it under `## Notes` …"); rewrap it {style S low}

**Done well**
- The new judgement works on the real case. Run read-only against 313's actual round-3 behaviour reply and record, `evidence_problems()` now returns no problem. The home and away walk follows the trips and reset lines call by call.
- `_home_calls()` accepts everything `_stayed()` did: with no moves in a record, every call is kept.
- Refusals are matched by the harness's own wording only, so a timeout or a lost result still stops. The record format is unchanged.

**What I ran**
- `uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py -k "refus or cd_home_after or cd_into or cd_elsewhere or judging or started_with_no_exit or response_of_its_own or mend_markers"`: 12 passed.
- A throwaway probe script in `/tmp`, since removed, that called `evidence_problems()` and `_home_calls()` on 313's record.
- The CHANGE above comes from reading the code; I did not run a reproduction of it.

The gate record shows `./check.sh` passing with exit 0. The output tail it keeps shows no test count.
