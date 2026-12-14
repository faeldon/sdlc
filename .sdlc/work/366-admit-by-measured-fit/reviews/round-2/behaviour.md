VERDICT: PASS

The reworked build does what the spec describes on the closest path I could run: `factory.py check` and `sdlc.py status` in throwaway repos, with `gate_jobs = 2` and 10 cores.

## Notes

**End-to-end**

The spec's Verification is a person's paid factory run, which I didn't do.

- With no history, a check ran at its fixed weight and was told `SDLC_CPUS=3`. Each of five runs added a history row.
- With light history (about 1 core), two checks ran at once, each at 1 slot. `status` said `by measured fit 2, by fixed weight 0`.
- With heavy history (9 cores, written by hand), the second check printed `waiting for cores (9.0 of 10 in use, this step needs 9.0)`. `status` showed `cores busy`, and it started after the first ended. Its wait row counted the 15.1s under `pool`.
- With the same heavy history and both checks inside an agent's session (`SDLC_MACHINE_HELD=1`), neither waited on cores. This is the rework's D3 behaviour, still an open default on the ledger.
- With the CPU reading off, and again with the history deleted, a check went back to 3 slots by fixed weight.
- In run C of the first script, the light nested check needed no further slot, so it wrote no hold. The script's "timed out waiting" line there is expected.

**Rework tests**

The 12 named tests I picked pass. They cover the Linux CPU pressure branch, declared cores, the nested-check exemption, not overtaking a head waiting for cores, the cores written into the ticket, the lone step and the CPU wait. I didn't run the Linux-only `; CPU is stalled` message live, as this is macOS.

**`checks.md`** (read against the diff and the README, REFERENCE.md and AGENTS.md changes, not run)

1. Factory README: I expect it to pass. All four phrases are there, including the `cpu` cause sentence in *The gate queue*.
2. REFERENCE.md: I expect it to pass. "admitted by **measured fit**", the history file name and "falls back to its fixed weight" are all there.
3. AGENTS.md: I expect it to pass. The reflowed factory paragraph still has the "measured fit weight" wording and the history file name.
4. Docstrings: I expect it to pass. `step_weight()` and `machine_slots()` carry both phrases.

**Gate**

`build/round-2.gate.md` ends green on attempt 2, with `Scope: round`. I didn't run it or the suite again.

**Not run**

I didn't open the board in a browser. A real factory run with agents and a landing is the person's to do. D2 is answered, so I haven't raised it again.

## Evidence

$ python3 /tmp/b366r2.SHWiwu/drive.py "$PWD"
$ python3 /tmp/b366r2.SHWiwu/drive2.py "$PWD"
$ SDLC_CPUS=1 uv run --group dev pytest -q tests/test_machine.py -k "linux_cpu or declared_cores or inside_an_agent_never or never_overtakes or puts_them or lone_step or cpu_wait"
