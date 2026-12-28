DECISION: ESCALATE

**Why:** Round 2 is all `VERDICT: PASS`. The one change kept from round 1 is made: an end-to-end test now fails if `conftest.py` stops calling `missing()` or `offenders()`. Round 2's gate record is PASS. Both open defaults are ones I may not settle, since D2 is a scope call and D1 sets the meaning of `check.sh`'s exit 75 on a sensitive path. The intent also left both "recommended, not decided". So the decision is ESCALATE until you answer them.

## Open items
- None. No CHANGE is unresolved. The remaining nits (F1, F4, F5, F6, F7) are `minor` in `findings.md`. They are a wall-clock flake risk on the 5 s budget, a missing comment in `conftest.py`, and a step list in `.sdlc/SDLC.md:65` that omits the static step.

## Decisions to confirm
- ESCALATED: D1: A red static step under `--remote` exits 75 with the remote's "couldn't run" wording. That changes what exit 75 means for `check.sh`, which is the contract the factory reads (567, 572), and the factory then records one `Fallback:` line that was no outage. The intent left this "recommended, not decided". The builder found nothing in `scripts/` that reads `Fallback:` lines, and `remote_overhead()` ignores a 75. Only you can choose between this and a new exit code the factory reads.
  - OPTION: exit 75 with the remote's line — no factory change and no `Remote:` line for a run that never started. It costs about 2 s more and one `Fallback:` line that wasn't an outage.
  - OPTION: a new exit code the factory reads — no fallback is recorded, but it touches the factory's gate code for one repo's need.
  - WHY: the default was chosen because the intent recommended it and the builder checked that no retro or board figure counts these fallbacks.
- ESCALATED: D2: Whether `test_a_full_run_s_shards_hold_the_whole_suite` belongs in the static set is a scope call, which I don't settle. The intent recommends leaving it out, since it has only failed on the runner (576).
  - OPTION: leave it out — the set stays limited to what can fail here.
  - OPTION: add it — one more test in the set, which passes here anyway.
  - WHY: a local static step can't catch a failure that only happens on the runner.

## Every other reason you escalate for
- None beyond D1 and D2.

## What the person should see at the landing
- SHOWN: `check.sh` is a sensitive path, and the diff adds a `pytest --static` step before the remote branch and the full pytest. — It changes the order of every gate this repo runs.
- SHOWN: `test_the_set_passes_within_its_budget` asserts under 5 s against a run of about 1.6–2.5 s. — Several factory builds at once could make it flake. Two reviewers noted it, and it is filed `minor`.

## For the person at ship
- Start with `check.sh` (the new step and the `--remote` hand-back) and `tests/conftest.py` (`--static`, `_keep_static`). Then read `tests/static_gate.py` (the set) and `tests/test_static_gate.py` (the guards).
- No published interface is touched, and nothing the plugin ships to a host changes. The change is limited to this repo's own gate.

- IMPACT: none — only this repo's own gate and tests changed, and nothing a plugin user receives.

`notes.md` doesn't exist, so there are no undone items to dispose of. There are also no irreversible paths to give a recovery line for.
