# Decisions

- [x] D1 (builder round 1, default): Keep the spec's Design snippet wrapped as `ruff format` wraps it, in `spec.md` and `runs/spec-draft.md` alike? Going ahead with the wrapped form unless told otherwise. → settled by the approver: the spec's Design snippet is only an example, and wrapping it the way `ruff format` does changes no requirement. `build/round-2.gate.md` shows the format check passing, so the wrapped form stands.
  - OPTION: wrapped — the gate's format check passes; the approved spec's text changed, though only an example's line breaks did
  - OPTION: change the fence from `python` to `text` — the snippet is left as written, but the formatter no longer checks it
  - WHY: the gate failed on that line, and wrapping changes no requirement
- [x] D2 (builder round 1, default): Keep the macOS pressure threshold at level 2 (warn), as R6 says, though this machine read 2 on all seven samples (six of them while the full suite ran) with 4.6 of 6 GB swap used? Going ahead with 2 unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: level 2 (warn) — matches the spec and starts no gate into a machine already swapping; if warn is this machine's normal state, every gate waits its hour and then parks on `memory`
  - OPTION: level 4 (critical) — gates wait only when the machine is close to failing; they would have started on 2026-11-22 until swap ran out
  - WHY: the spec's *Ask first* puts the thresholds to you, and one stretch of readings, taken mostly while the suite ran, can't tell whether warn is normal here
- [x] D3 (builder round 1, default): Keep the macOS pressure threshold at level 2 (warn), as R6 says? This machine reads 1 at rest but read 2 while its own suite ran. Going ahead with 2 unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: level 2 (warn) — matches the spec, and no gate starts into a machine already under pressure; a gate queued behind a heavy suite waits for it to clear
  - OPTION: level 4 (critical) — gates wait only when the machine is close to failing; two gates would still have started together on 2026-11-22
  - WHY: the spec's *Ask first* leaves the thresholds to you, and the readings show warn is a busy-machine state here, not the resting state
- [x] D4 (approver round 2, look): `check.sh` — it is a sensitive path, and the change to `-n "${SDLC_CPUS:-auto}"` should be seen by a person before it lands. → decided: seen
