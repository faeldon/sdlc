# Decisions

- [x] D1 (builder round 1, default): Make the tries and the wait constants, 4 tries with a 2-second wait before each retry, rather than a `[land]` key. Going ahead with that unless told otherwise. → settled by the approver: the intent's open question allows a constant, `GATE_FIXES` is the precedent, and the security and behaviour reviews agreed. `LOCK_TRIES = 4` and `LOCK_WAIT = 2.0` are internal to `landing.py`, so this is not a published interface or a policy.
  - OPTION: constants (`LOCK_TRIES = 4`, `LOCK_WAIT = 2.0`) — simple, like `GATE_FIXES`; a host can't tune them
  - OPTION: a `[land]` config key — a host can tune them; one more key to document, record in setup and check for drift
  - WHY: another process's lock lasts seconds, so about 6 seconds of waiting covers it, and no host has needed to tune it
