VERDICT: PASS

The change does what the spec describes on the closest path I could run: `factory.py check` and `sdlc.py status` in throwaway repos, with `gate_jobs = 2` and 10 cores. Last round's kept change is in. A step alone in the pool now waits while a step ahead of it in line is waiting for cores.

## Notes

**The kept fix, run with real processes (run H)**
- `001` held slots while `002` waited for cores. `003` was launched as soon as no hold was live.
- They started in the order `001`, `002`, `003`.
- `003` printed `waiting for cores (14.4 of 10 in use, this step needs 9.0)`. That fits the machine's load plus the 9 cores owed to `002`, so it did not take the lone-step exemption.

**Rest of the end-to-end path**
The spec's Verification is a person's paid factory run, which I didn't do.
- With no history, a check ran by fixed weight and was told `SDLC_CPUS=3`. Each of five runs added a history row.
- With light history (about 1 core), two checks ran at once by measured fit, at 1 slot each, and `status` said so.
- With heavy history (9 cores, written by hand), the second check waited for cores. `status` showed `cores busy`, it started after the first ended, and its wait row counted 15.0s under `pool`.
- Two checks inside agent sessions (`SDLC_MACHINE_HELD=1`) did not wait on cores. This is D3, which is already answered.
- With the CPU reading off, and again with the history deleted, a check went back to 3 slots by fixed weight.
- Run C printed "timed out waiting", as expected: a light nested check needs no further slot, so it writes no hold.

**Named tests**
The 15 I picked pass. They include both "never overtakes" cases (with and without a live hold) and the case where a step behind is not counted.

**`checks.md`** (read against the files and diff, not run)
1. Factory README: I expect it to pass. The rework left all four phrases in place.
2. REFERENCE.md: I expect it to pass. The rework didn't touch it.
3. AGENTS.md: I expect it to pass. The "measured fit weight" wording and the history file name are there.
4. Docstrings: I expect it to pass. `step_weight()` and `machine_slots()` still carry both phrases.

**Spec wording**
R7's text in `spec.md` still says less than the code now does. That is already on the ledger as D6, an open default, so I haven't raised it again.

**Gate**
`build/round-3.gate.md` is green with `Scope: round`. I didn't run it or the suite again.

**Not run**
I didn't open the board in a browser, and I didn't run the Linux-only `; CPU is stalled` message live, as this is macOS.

## Evidence

$ python3 /tmp/b366r3.Trhhgc/drive3.py "$PWD"
$ python3 /tmp/b366r3.Trhhgc/drive.py "$PWD"
$ python3 /tmp/b366r3.Trhhgc/drive2.py "$PWD"
$ SDLC_CPUS=1 uv run --group dev pytest -q tests/test_machine.py -k "linux_cpu or declared_cores or inside_an_agent_never or never_overtakes or never_counts or puts_them or lone_step or cpu_wait"
