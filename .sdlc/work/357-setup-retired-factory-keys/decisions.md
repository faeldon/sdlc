# Decisions

- [x] D1 (builder round 1, default): When does core drop `FACTORY_KEYS["gate_jobs"]`? Going ahead with: it stays past 1.16.0 until a later release removes it by hand, unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: keep until a later release removes it by hand — hosts on 1.16.0+ still get a `breaking` entry; it isn't tracked in deprecations.toml
  - OPTION: add a deprecations.toml shim entry with a `remove_in` (e.g. 1.18.0) — release enforces its removal; one more shim to carry
  - WHY: the spec's *Contracts touched* leaves which release drops the note to the person, and this entry is a note about a retired key, not a shim
