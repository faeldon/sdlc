VERDICT: PASS

## Notes

I found no Critical or High issue. This change schedules local work and adds no new way in for untrusted input. It sends nothing over the network, runs no new host command, adds no dependency and writes no new artifact.

**Where untrusted data enters (STRIDE):**
- **`[machine] slots` and `gate_jobs`.** `_machine()` reads both from the base branch alone, through `_base_factory()`, so a change can't widen its own pool. A value that isn't a whole number of 1 or more, or isn't an int (a bool included), leaves the default and gives a warning. An unknown `machine.*` key gets a warning too. Tampering is ruled out.
- **`SDLC_MACHINE_HELD`.** A model's session can set this, so treat it as untrusted. `held_weight()` takes only digits greater than 0; anything else counts as 0.
  - An agent could forge a large value so that its own `factory.py check` takes no slot. That only removes its own wait. It gains nothing it couldn't already do by running the test runner directly, and the spec's *Contracts touched* accepts it as a hint, not a boundary. This is Info only.
  - `child_env()` strips the variable from every host command. `UNSET_FOR_SDLC` strips it from `sdlc.py`'s environment, and no file under `scripts/` reads it (I grepped).
  - So it can't reach a host's check, its build, its setup, `[ui] serve` or `shoot`, or the hand gate. Elevation of privilege is ruled out.
- **Ticket files in the git common dir.** Only a process running as the same user can write them. `read_ticket()` (and the copy in `factory_records.py`) refuses a non-dict, a bool or non-int `weight`/`pid`/`dependents`, a `weight` below 1, and an unknown `kind` or `level`. A forged ticket with a huge weight could only delay others until `SLOT_WAIT`: denial of service on the user's own machine, by the user. The R5 "could start" rule even leaves out a ticket that can never fit. Accepted.
- **The board strip.** `kind` and `weight` render through `h()` with text children, and `gateQueue()` takes no HTML from a string. Cross-site scripting is ruled out.

**Low / Info:**
- Low: `machine_slots()` opens one descriptor per slot, `os.open` for each `k in range(slots)`. A base branch that sets a huge `[machine] slots`, say 100000, would hit the file-descriptor limit. The `OSError` would then come out of every step rather than a clear message. Only the repo owner's base-branch config can cause this, and nothing is exploitable. An upper bound in `_machine()`, for example a multiple of `usable_cores()`, would make the failure readable.
- Info: under its old default, an agent session was told every core in `SDLC_CPUS`. Now it is told its share. That narrows exposure rather than widening it. The agents' prompts ask in plain words to keep within the share, with no flag injected, so nothing is put into a shell.
- NIT: plugins/factory/agents/reviewer-security.md:35: the added line says the whole check runs only through the `check` command, but the paragraph just above still says "never run the gate yourself". A security reviewer reads these as two rules that don't agree. Say the `check` command is for a builder, or that a reviewer may run named tests only. {docs S low}

**What is done well:** stale holds can't happen because the OS frees each lock when its holder dies, rather than a count being kept in a file. The new ticket fields are additive, so an older reader still works and a newer reader treats an older ticket as one gate slot. Config is read from the base branch only, and the agent's hint is stripped from every host command and from `sdlc.py`.

**What I checked:** `intent.md`, `spec.md`, `decisions.md` and `build/round-1.gate.md`. The gate passed with `./round-check.sh`, scope round. I didn't run it myself.

**What I ran:**
- `git status --short` and `git diff --stat`.
- `git diff` of `factory.py`, `board.html`, `agents/builder.md` and `agents/reviewer-security.md`.
- I read these functions and constants in `factory.py`: `_machine()`, `step_weight()`, `read_ticket()`, `_take_ticket()`, `machine_slots()`, `held_weight()`, `child_env()`, `_run_check()`, the `env` of `_claude()`, and `UNSET_FOR_SDLC`.
- `grep -rn "MACHINE_HELD" scripts/`, which found no match.
