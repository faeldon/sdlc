DECISION: READY

**Why:** Every review in round 1 is `VERDICT: PASS`, and the gate record is green. The reviewers found a test or a `checks.md` check for each of R1–R15. No Critical or High finding is open, and the build follows the spec. The security reviewer's one Medium is a bypass that needs deliberate sabotage by an agent. It is no weaker than the same-user guards `tell` and `instruct` already use, so I don't treat it as blocking, but the person should see it at the landing.

**Open items:**
- Medium (security): an agent in the landing stage (stage `test`) has Bash. It can strip `SDLC_FACTORY_AGENT_SESSION` and run `factory.py fable NNN`, which writes a vouched `FABLE:` record. A later plain `yes` to the restart question would then run Fable, though the person never chose `yes, on Fable`. The reviewer's fix is to refuse `fable` unless a build question is pending, or to require the digest `start` showed.
- Low (security): `land-fix` and `resolve` resume a builder that started on Fable on Fable again, and `land-check`'s `shown` doesn't say so.
- Low (security): `costs.jsonl` isn't vouched, so its `model_from` and `effort` fields are information only. Nothing should gate on them.
- NIT (code): `cmd_fable` records `newest_round() + 1`, but `fable_recorded()` looks up `run_first()`. They differ only on a path that is unreachable today.
- NIT (code): `touches_sensitive()` runs more than once per call.
- NIT (code): `record_session_start()` re-reads and re-vouches the whole file on every new session.
- NIT (test): `test_autopilot_never_runs_fable` has no resume-path assertion.
- NIT (test): `test_a_resumed_session_keeps_its_model_and_effort` bundles four scenarios.
- NIT (docs): `plugins/factory/README.md:66` cites change number 454 in a user-facing doc.
- NIT (docs): `AGENTS.md:454` leaves `` `Issue:` `` alone on a short line.

The behaviour reviewer couldn't confirm two `checks.md` greps. I found the `start <NNN> --for build --model fable` string in the build `SKILL.md` at lines 121 and 124. I didn't confirm the `[effort]` and "usage credits" strings the docs check also needs, and the gate is green.

**Decisions to confirm:**
- SETTLED: D1: R5 in the spec needs the no-append-to-unvouched rule, which closes the whole-file re-vouch hole. That rule needs the moved seed `session-start.jsonl` re-vouched, because otherwise a Tier 2 seed's first builder session is refused. The code reviewer agrees. The security reviewer checked that `open-seed` re-vouches only text it read while vouched in the seed folder.

**For the person at ship:**
- Start with `plugins/factory/scripts/factory.py`: `cmd_fable`, `fable_refusals()`, `_unvouched_refusal()`, `record_session_start()`, `run_model()` and `effort_for()`.
- Then check the autopilot guards in `plugins/factory/scripts/autopilot.py`, a sensitive path: `begin_refusals()` and the `agent` backstop.
- Read the Medium above and decide whether to accept it or have it fixed as a follow-up.
- No published interface that the person hasn't approved was found. The new `[effort]` config table and the `fable` command are both in the approved spec.

- IMPACT: minor — a host can now set a per-role effort in `[effort]`, and the person can choose to run a build on Fable with `--model fable` or the `fable` command.

There is no `notes.md`, so there are no `- UNDONE:` items to give a disposition.
