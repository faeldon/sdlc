VERDICT: PASS

## Notes

I read each check in `checks.md` and did not run any of them. I expect all three to exit 0.

- **`marshal-goal`:** I expect it to pass. `agents/marshal.md` has each required sentence. These are the "Your goal" lines ("Land every change the person's yes covers that can land on its terms.", "Put back, with why, what can't.", "Stop for the person when the call is theirs.", "Never land the batch at any cost"), plus "You never edit a file, commit, push or run a step." and "checks it before acting on it". The last one is split across a line break, and the check collapses whitespace before matching.
- **`marshal-docs`:** I expect it to pass.
  - **README:**
    - The agents table has the `| `marshal` |` row at line 1245.
    - The models paragraph (line 401) says the marshal runs on opus "since a train acts on its rulings with no question".
    - Line 222 has "the `marshal`, a read-only agent, rules where a fixed…".
    - The Mechanism paragraph (line 1911) has "`agent --task marshal`, the loop's step `marshal`".
    - Lines 1449–1451 name `runs/marshal-<k>.md` and `runs/marshal-<k>.checked.md`.
  - **land skill:** Step 3 (lines 218–357) has the **`marshal`** step and "`cause` `marshal`" at lines 321–322. Step 4 (line 358 on) names `marshal` at lines 363–365. `resume.md` has "step `marshal`" and "`cause` `marshal`, which the loop makes itself" at lines 42–48.
- **`round-diffs-cite-d1`:** I expect it to pass. The `_round_diffs()` docstring in `train.py` says "by 581's D1, in place of R15's diff from the first train round's `BASE-TREE` to the stacked tip". It also says "so a change below it, or a move of the base, isn't carried with it", and it no longer contains "(581 R15)".

I did not run the whole suite. The gate record `build/round-1.gate.md` is the suite's result, and it is green. Its last attempt is `./check.sh --round --remote` with Scope: round, exit 0.

## Evidence

The spec's path is the train driven through a fake marshal, so I ran its tests. I ran `pytest tests/test_train.py` with `-k` filters covering the marshal, rulings, put back, order ruling, plan, loop, second resolution, who-broke-whom, train-of-one and `step_memos`. That gave 38 passed in 84s with `SDLC_CPUS=2`. These tests cover the spec's R1–R14 behaviours:

- the plan sets the stack order, and bad plans are refused;
- each ruling (`CONTINUE`, `PUT BACK`, `STOP`, `ORDER`) is acted on;
- a repeated patcher/broken pair and a second resolution call the marshal;
- each failure records who broke whom;
- a train of one never calls the marshal.

I also ran `tests/test_patch_round.py -k marshal`, which passed 1 test (a second train round asks the marshal first).

The rebase's one conflict was `TRAIN_GIT_BOUND` (546) in `tests/test_train.py`. The `step_memos` test that pins that bound passed in my run. I saw no failures, and nothing outside this change's code failed.
