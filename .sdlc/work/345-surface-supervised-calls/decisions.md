# Decisions

- [x] D1 (builder round 1, default): Keep `sdlc.py:lookup` on the retire list while a by-hand `/sdlc:intent` runs recorded, as the spec's Design says. Going ahead unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: keep it, per the spec — the rule stays "a recorded caller ran"; but `/sdlc:intent` calls `lookup` only when `docs.project.fields` names fields, and this repo names none, so here the call could never have happened
  - OPTION: also count the caller as idle when its call depends on config that's off — `lookup` would leave the list here, but it needs a per-call-site condition, which the spec rejected as an alternative
  - WHY: R1–R7 settle the rule, and the Design names this exact outcome for `lookup` as the person's call
