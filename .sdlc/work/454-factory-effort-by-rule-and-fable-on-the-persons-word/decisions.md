# Decisions

- [x] D1 (builder round 1, default): Re-vouch a seed's moved `runs/session-start.jsonl` under the change's name in `open-seed`, rather than leave it unvouched as the Design says? Going ahead with re-vouching unless told otherwise. → settled by the approver: R5 in the spec needs the no-append-to-unvouched rule, which closes the whole-file re-vouch hole. That rule needs the moved seed `session-start.jsonl` re-vouched, because otherwise a Tier 2 seed's first builder session is refused. The code reviewer agrees. The security reviewer checked that `open-seed` re-vouches only text it read while vouched in the seed folder.
  - OPTION: re-vouch when it was vouched in the seed folder — the change's first new session can append; no seed row was ever an agent's to edit
  - OPTION: leave it unvouched, as the spec's Design says — with no-append-to-unvouched, a Tier 2 seed's first builder session is refused until the person deletes the file
  - OPTION: drop the file at `open-seed` — no refusal, but the change loses the seed spec-writer's start record
  - WHY: the spec's own R5 hole (whole-file vouching re-vouches an edit) needs the refusal, and the refusal needs this
  - REASON: spec
