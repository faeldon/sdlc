VERDICT: CHANGES

- CHANGE: [correctness] scripts/retro.py:921: each cause's dollars are rounded to 4 places on their own, so the causes don't add up to `waste.parts.rework.usd`, which breaks R7. A $0.10 run split three ways gives 0.0333 × 3 = 0.0999 against a part of 0.1 (I reproduced the shares). Keep 6 places in the block (`round(..., 6)`), so the 4-place rounding of the sum matches the part. Round to 4 only for display in `_rework_text()`. Add a test with a three-way split that fails on the current code.
- CHANGE: [correctness] scripts/retro.py:924: `rounds` counts `(change, None)` as a round sent back. `sent` is None for a row with no task or round, a follower with no sender and an unknown task, so `unattributed` reports rounds that don't exist. R7 counts distinct (change, round sent back) pairs. Count only shares with `s["sent"] is not None`, and add an assertion on a change whose only rework row has no sender (`rounds` 0, `runs` 1).

- DECISION: [default] Should a `decided` or `direct` run made before round R was reviewed count as one that sent round R back? Assuming yes, as the spec's tag rule says.
  - OPTION: yes, every `decided` or `direct` run tagged `round: R` is a sender — it matches R3's second sentence and the code as built; an answer or direction that only shaped round R's build takes a share of round R+1's review and arbitration
  - OPTION: no, only a run that comes after a `review` row of round R in `costs.jsonl` is a sender — it matches R3's "the runs that sent round R−1 back" and needs no new field; it adds an ordering rule and a test
  - WHY: the approved spec defines senders by tag; records aren't changed, so the rule can be tightened later and past figures recomputed

  The detail behind it: `run_state.py` names `direct` before review (`unreviewed and directing`), and `factory.py` appends such a run to the same round's report. A builder's blocking question answered mid-build does the same with `decided`. So the spec's premise that these write round R+1 doesn't always hold. I reproduced one case: build, `decided` before review (part `build`), `rework` with only `code` KEPT, then round 2's review. The review splits half `code`, half `answer`, though the answer sent nothing back. This skews the "which cause sends builds back" figure the intent wants.

## Notes

- NIT: scripts/retro.py:2513: the report line reads "1 rounds, 1 runs"; word the singular {style S low}

**Done well**
- The split itself is exact: `Fraction` weights and largest remainder over integer units, with a fixed tie order.
- All record reading stays in `factory_records.py`, `spend_rows()` changes are additive, and `factory.py` is untouched.
- The tests cover R1 to R6 with concrete figures. R7 keeps the `_state(root) == before` check.
- The one edit to an existing test only adds the new coverage line to an expected set.

**Ran**
- I did not run the gate or any tests. `build/round-1.gate.md` records attempt 2 passing with `./round-check.sh` (round scope).
- One foreground `.venv/bin/python` snippet, with bytecode writing off, loaded `factory_records.py` and reproduced the rounding and pre-review cases. `git status` showed only the change's own files afterwards.
