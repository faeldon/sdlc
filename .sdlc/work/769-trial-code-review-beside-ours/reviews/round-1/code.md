VERDICT: CHANGES

- CHANGE: [cost] plugins/factory/scripts/trial.py:507: `records()` runs `git show <commit>:<work>/<name>/runs/trial.md` once for every landed change, and this repo has 681 `Close` commits. Almost all of them have no trial record, so nearly every call fails. `standing()` calls it from `left_why()` at each take-in. `in_run()` calls it from `_run_fields()`, `_start_out()` and `cmd_seed_start()`, so every `start` and every seed start pays it, twice for a build's `start`. Name the changes that ever had a record with one call, such as `git log --first-parent --diff-filter=A --name-only --format= -- '<work>/*/runs/trial.md'`, and `show` only those. The same applies to the 4 `Drop` merges, where it is cheaper to read only the named changes.
- DECISION: [default: spec] A round where both reviewers find nothing is never counted. Assuming that stays as built.
  - OPTION: leave it as built — `change_figures()` needs `verified.md`, and no arbiter runs when the round has no `CHANGES`, so the change stays `unsettled`. It holds a place only while open, and once landed it counts toward nothing, though its spend is summed. The spec's literal R14 ("a change counts once its taken round's arbiter answer reads with every mark") is met, and the report and sample have no findings to show for it.
  - OPTION: count a change whose record is `FILED`, with no findings pooled and no answer owed — 30 then means 30 comparisons run, and the mean-cost fallback in R17 is over every change that ran. A clean round says something about both reviewers, but it adds nothing to the "alone found ≥5" test.
  - WHY: the spec doesn't say, and the choice moves when the trial ends and the denominator of the cost tie-break. Say so before the landing rather than leaving it implicit.
- FINDING: the builder's decision D1 (exempting `clone --local` in `test_the_factory_makes_no_network_git_call`) describes a test edit that isn't in the diff. The gate passed without it, so D1 is stale and can be struck.

## Notes
- NIT: plugins/factory/scripts/trial.py:432: `kept` counts every `KEPT` line of the round, other reviewers' included, and the rework share is divided by it. R16 says "split by kept finding", so this is probably intended, but `rework_usd` for a reviewer is diluted by the docs and tests reviewers' kept changes. Say so in the report, or count `code` kept only. {robustness S low}
- NIT: plugins/factory/scripts/trial.py:99: the comment above `TRIAL_CHANGES` and the others only restates the names. Remove it. {style S low}
- Done well:
  - The take-in is written once, under the ledger lock, and `taken()` follows the record without deciding again.
  - Pooling sorts the findings so an id gives no source away, and the arbiter's deny rules cover the three files that name who raised what.
  - The trial sits in one module with a handful of single-call hooks, and with the trial off every hook returns nothing.
  - The tests exercise each requirement against a fake `claude`, and the builder's report describes breaking the code to confirm each test fails.
- Read, not run: I read the gate record, which is PASS (`./check.sh --round --remote`, scope round), and I ran no tests. I did not run any `checks.md` section. I checked R4 (opus/medium only for our code reviewer and the arbiter in round 1) and R5 (`code-review` listed in `missing` only after `code.md`, round held incomplete until settled) by reading the diff. I did not check the `/code-review` flags against the real `claude`. That is the builder's listed paid-run step for the person.
