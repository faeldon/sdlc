# Decisions

- [x] D1 (builder round 1, default): A red static step under `--remote` exits 75 with the remote's own "couldn't run" wording, naming the local gate to run. Going ahead with that unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: exit 75 with the remote's line — no factory change; no `Remote:` line for a run that never started; costs about 2 s more and one `Fallback:` line that wasn't an outage
  - OPTION: a new exit code the factory reads — no fallback is recorded; touches the factory's gate code for one repo's need
  - WHY: I checked whether retro or the board would miscount these fallbacks. No code in `scripts/` reads `Fallback:` lines; only `factory.py` writes them. The factory's overhead measurement (`remote_overhead()`) ignores a 75, so this skews no figure.
  - REASON: spec
- [x] D2 (builder round 1, default): Leave `test_a_full_run_s_shards_hold_the_whole_suite` out of the set, as the intent recommends, since it has only failed on the runner (576). Going ahead unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: leave it out — the set stays limited to what can fail here
  - OPTION: add it — one more test in the set, which passes here anyway
  - WHY: a local static step can't catch a failure that only happens on the runner
  - REASON: scope
