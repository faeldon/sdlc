VERDICT: PASS

## Notes
- The gate record `build/round-1.gate.md` is `GATE: PASS`. I also ran the three new tests by name in the foreground, and they pass: `test_a_negated_citation_expects_a_non_zero_exit`, `test_a_negated_citation_of_a_part` and `test_a_requirement_ends_at_a_heading`.
- I didn't run the other two included nits' tests. Their code reads as behaviour-preserving, but I didn't verify them beyond the gate.
- **Done well:**
  - `_expected_run()` and `_flipped()` are small and keep the exit rule unchanged for citations without `!`.
  - An unrun command still fails, with or without the `!`.
  - The tests pin exact messages for each case: expected exit, remaining match, last run wins, never run, no exit, and a part of a chained command.
  - The behaviour reviewer's rule is left alone and tested.
  - The builder's and resolver's briefs and the README all carry the `! git grep …` example, and the brief test checks it.
- DECISION D1 (`!` only, no `expect: <n>`) is an open default, and I agree with it.
- **Not judged:** the diff also holds the taken-in nits: the `requirement_items()` heading fix, the `agent_findings()` `nit_paths` cache and the `cmd_ask` docstring reflow.
- NIT: plugins/factory/scripts/factory.py:2182: a bare run that exits 2 (grep's own error, such as a bad path) also satisfies `! <cmd>`, since the rule is any non-zero exit. That matches the intent, but the brief could say so. {docs S low}
