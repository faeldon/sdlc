DECISION: READY

**Why:** Every requirement in the intent has code and a test. The 248 round-2 `behaviour.md` is pinned as a fixture and reports no evidence problem. All three round-1 reviewers passed, and the gate is `PASS`. Nothing is open: no Critical or High finding, no disagreement, no departure from the spec. The two nits are about the same README paragraph.

**Open items**
- NIT: `plugins/factory/README.md:299-301`: a short, ragged line before "A reply with no record…" needs re-wrapping (the code and docs reviewers).

**Decisions to confirm**
- SETTLED: D1: The intent's Outcome and Constraints settle it. Only `RUNS_THE_CHANGE` roles, which is the behaviour check, are exit-lenient, and the builder and resolver keep the strict exit rule. The code reviewer traced the exit handling by hand and confirmed that this role is the lenient one.
- CONFIRM: D2: The build leaves the builder, resolver and behaviour prompts unchanged, because they already ask for the exact, unpiped call. The intent's Affected list names no prompt, and `test_the_evidence_prompts_ask_for_citations` pins the current wording. The person's yes at the landing is enough to confirm that a later prompt line isn't wanted.
- CONFIRM: D3: The build matches a cited part with or without a `2>&1` on the call, so `pytest -q t.py` cites `pytest -q t.py 2>&1 | tail`. The intent doesn't mention `2>&1`, and the reviewers accepted it. It only merges output and doesn't change which command ran. The person's yes at the landing is enough.

**For the person at ship**
- Look first at `plugins/factory/scripts/factory.py`: `command_parts()`, `_part_exit()`, `_part_run()` and the new branch in `evidence_problems()`.
- Then look at `tests/test_evidence_record.py`, which holds the 248 fixture.
- The change touches no published interface.

- IMPACT: patch — a factory run no longer stops on how an agent wrote down a command it did run. Nothing anyone holding the previous release must do changes.

There is no `notes.md` in the change folder, so there are no undone items to dispose of.
