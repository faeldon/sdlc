VERDICT: PASS

The change covers R1–R19 as I read them: the pure readers, the park and its `verdicts` reading, and the display and doc changes. I checked the spec's design text against the code and the tests' scope. I didn't re-run any tests. The gate record `build/round-1.gate.md` is green.

- NIT: plugins/factory/scripts/factory.py:6578: `_read_memory()` now calls a `ps` for every pressure reading, which includes every gate's wait poll, not only `agent`'s start. The spec limits this to pressure readings and it is bounded by `FIGURES_TIMEOUT`. A cheap guard would be to read the process list only once per wait {robustness S low}
- NIT: plugins/factory/scripts/factory.py:12021: `drop_agent_park()` runs before `_claude()` even when the session then fails to start, so a failed start loses its park. The next `agent` call re-reads memory and re-parks, so this is harmless today {robustness S low}

## Notes
- **Done well:** `outside_pressure()` is pure, and every missing figure reads as not outside, so today's behaviour holds wherever the reading is unclear. The park's vouching and atomic write mirror `_gate_busy()`. The `outside` line in `runs/mended` is skipped by the existing readers and removed again if the rerun fails. The process name stays out of the park record and the committed files.
- **Decisions D1 and D2:** both are open builder defaults and I agree with them.
- **Not run:** I ran no tests and no command from `checks.md`. This review was read-only, from the diff and the gate record.
