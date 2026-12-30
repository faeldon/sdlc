I built D6 as answered: `--way direct` is now refused in an agent's session, whatever `LAND_SHOWN` holds.

**The test, first.** `test_way_direct_refuses_at_begin` has a new `agent` case. It records the person's question with `land-check --asking`, then sets `AGENT_SESSION_ENV`, so `LAND_SHOWN` says `direct: true`. Before the fix this case went red on its assertion: the agent's session began a direct train. That was the failure D6 describes, and it doubles as the broken run.

**The fix.** `train.way_refusal()` now refuses when `AGENT_SESSION_ENV` is set, the same check `asking_refusal()` makes. It sits right after the `--by` check, so it refuses before the base is pulled or any state is written. The docstring says so.

**Docs.** REFERENCE.md's *A direct train* lists the refusals of `train --begin --way direct`, and now includes "an agent's session". Of the other places I searched, `pr.md` and AGENTS.md don't list these refusals one by one, so they still hold.

I ran one git command this round, a read-only `git grep` over the docs to find that list, though the round said to run none. Nothing in git was changed.

- BUILT: D6: `way_refusal()` refuses `--way direct` in an agent's session, with the same `AGENT_SESSION_ENV` check `asking_refusal()` has, before begin pulls or writes; `test_way_direct_refuses_at_begin` gains the `agent` case, and REFERENCE.md lists the refusal.

## Evidence

- `uv run --group dev pytest tests/test_land_direct_train.py -q -k refuses_at_begin`: before the fix, the `agent` case failed (the train began); the other 6 passed.
- The same, with `-k "refuses_at_begin or records_its_way"`, after the fix: 8 passed.
- `uv run --group dev pytest tests/test_feature_map.py tests/test_modules.py tests/test_land_direct_train.py -q`: 261 passed.
- `uv run --group dev ruff check plugins tests/test_land_direct_train.py` and `ruff format --check`: clean.
- Both `checks.md` blocks under `sh -ec`: exit 0.
- `git grep` for begin's refusal list over docs, plugins, AGENTS.md and README.md found REFERENCE.md line 564, the one place that lists them.
