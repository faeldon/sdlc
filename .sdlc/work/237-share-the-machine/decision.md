DECISION: ESCALATE

**Why:** Round 2 is all `VERDICT: PASS` and the gate is green (`./check.sh`, exit 0). All 14 requirements are built and tested by the reviewers' account. The change can't land yet because D2 and D3 are the same question, the macOS memory-pressure threshold, and the spec's *Ask first* leaves thresholds to the person. The diff also touches the sensitive path `check.sh`, so neither can be carried with CONFIRM.

**Open items:** None are CHANGE items. Round 2 left three nits, all low:
- code reviewer: the hand gate checks the wait bound before it prints the memory line, while `factory.py` prints first.
- docs reviewer: one `wait` line in `docs/REFERENCE.md` runs past 100 columns. The code reviewer's round-2 notes say no added line is over 140, so this may already be moot.
- test reviewer: `_cores` and `_readings` are copied into three test files.

**Decisions to confirm:**
- SETTLED: D1: the spec's Design snippet is only an example, and wrapping it the way `ruff format` does changes no requirement. `build/round-2.gate.md` shows the format check passing, so the wrapped form stands.
- ESCALATED: D2: this is a threshold, which the spec's *Ask first* leaves to the person, and it is a policy call. Level 2 (warn) matches R6, but this machine read 2 on all seven samples, so every gate could wait an hour and then park on `memory`. Level 4 (critical) would let gates start while the machine is swapping.
  - OPTION: level 2 (warn) — matches the spec and starts no gate into a machine already swapping. If warn is this machine's normal state, every gate waits its hour and then parks on `memory`.
  - OPTION: level 4 (critical) — gates wait only when the machine is close to failing. They would have started on 2026-11-22 until swap ran out.
  - WHY: the spec's *Ask first* puts the thresholds to you, and one stretch of readings, taken mostly while the suite ran, can't tell whether warn is normal here.
- ESCALATED: D3: this is the same threshold as D2, and the person must decide it before the landing. The readings differ: D3 says 1 at rest and 2 under load, D2 says 2 on every sample. The person should answer both together.
  - OPTION: level 2 (warn) — matches the spec, and no gate starts into a machine already under pressure. A gate queued behind a heavy suite waits for it to clear.
  - OPTION: level 4 (critical) — gates wait only when the machine is close to failing. Two gates would still have started together on 2026-11-22.
  - WHY: the spec's *Ask first* leaves the thresholds to you, and the readings show warn is a busy-machine state here, not the resting state.

**Every other reason you escalate for:**
- ESCALATED: look: `check.sh` — it is a sensitive path, and the change to `-n "${SDLC_CPUS:-auto}"` should be seen by a person before it lands.

**For the person at ship:**
- Look first at `scripts/factory.py`: `gate_slot()`, `cpu_share()`, `memory_pressure()` and `MemoryWaitExpired`.
- Then at `scripts/sdlc.py`: `_hand_slot()`, `cmd_gate()` and the copied constants, `pressure_of()` and `cpu_share()`.
- Then `check.sh`.
- Published interfaces: the new `SDLC_CPUS` variable, and `RESOURCE: memory` in a park.
- The spec's *Contracts touched* names the contracts, so the person approved them with the spec. The spec doesn't list `SDLC_CPUS` as a published interface, though R14 documents it in REFERENCE.md.

- IMPACT: minor — a host's check, build and agents newly receive `SDLC_CPUS`, and gates newly wait on memory pressure. Nothing anyone holding the previous release has to do differently.

**Undone items:** `notes.md` doesn't exist in this change folder, so there are no unticked items.
