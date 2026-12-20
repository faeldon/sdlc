# Decisions

- [x] D1 (builder round 1, default): A stop left by a crashed close reads `(its close ended before recording how the deploy ended)`, without R8's `never ran:` prefix, since it may have run. Going ahead with that unless told otherwise. → settled by the approver: R6 and the spec's Design edge case already say a close that died after `started` "never ran" is shown as "its close ended before recording how the deploy ended". The builder's wording follows the spec's own rule that the record says only what happened, and it affects one wording only.
  - OPTION: drop `never ran:` when a close had started it — the line stays true; it differs from R8's literal pattern for this one case
  - OPTION: `(never ran: <why>)` as R8 words it — matches the spec letter; says "never ran" about a deploy that may well have run
  - WHY: the change's point is that the record says only what happened
  - REASON: spec
- [x] D2 (builder round 1, default): The `older-deploy-record` shim has `remove_in = "3.1.0"`. Going ahead with 3.1.0 unless told otherwise. → decided: 2.1.0
  - OPTION: 3.1.0 — the major this change brings (3.0.0) carries it across the upgrade; the release after drops it
  - OPTION: 3.0.0 — gone sooner; `/sdlc:release` would refuse the very release this change makes, since the shim would be due in it
  - WHY: a shim is due in the release named by its `remove_in`, and the upgrade release must still carry it
  - REASON: policy
- [x] D3 (ux round 1, finding): The screenshots show no deploy card, because the fixture has no open deploy. I judged the deploy card and drawer from `scripts/board.html` alone. Nobody has seen them rendered at either width. → decided: seen at landing
- [x] D4 (approver round 1, look): `scripts/closing.py: _let_deploy_go() / _step_deploy()` — the deploy-lock unlock-then-unlink gap (the Medium above) can let two simultaneous reruns each run the deploy. The person decides whether to accept it as built, file it, or send it back for the re-read fix. → decided: fix: before writing `started`, re-read the deploy entry under _main_lock() and don't run the deploy if another close already started it
  - RISK: medium: a deploy runs twice, in a rare race.
- [x] D5 (approver round 1, look): `scripts/closing.py: _run_deploy()` — the deploy runs in its own session, so a killed close leaves it running with no timeout. The person decides whether to accept it, document it in REFERENCE.md, or record the process group id in `started`. → decided: accepted as built
  - RISK: low: after a hangup, a later change's deploy can overlap the leftover one.
