# Decisions

- [x] D1 (builder round 1, default): Should `n` in `rework_causes` count every weighed change with a rework run (the changes whose dollars the block covers), or only the measured ones? Going ahead with every such change unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: every change with a rework run — matches the dollars the block sums, which include `unattributed`; `n` and coverage's measured count can differ
  - OPTION: measured changes only — the same as `waste.n`; but `n` would then undercount the dollars shown
  - WHY: the block's dollars add up to `waste.parts.rework`, so its `n` should count the same changes
- [x] D2 (code round 1, default): Should a `decided` or `direct` run made before round R was reviewed count as one that sent round R back? Assuming yes, as the spec's tag rule says. → decided: the assumed default, confirmed when landing
  - OPTION: yes, every `decided` or `direct` run tagged `round: R` is a sender — it matches R3's second sentence and the code as built; an answer or direction that only shaped round R's build takes a share of round R+1's review and arbitration
  - OPTION: no, only a run that comes after a `review` row of round R in `costs.jsonl` is a sender — it matches R3's "the runs that sent round R−1 back" and needs no new field; it adds an ordering rule and a test
  - WHY: the approved spec defines senders by tag; records aren't changed, so the rule can be tightened later and past figures recomputed
