
Resolved, with where the answer came from:

- **What "what its kind measured" is:** the 90th percentile by nearest rank of `cpu / wall` over the last 20 runs of the same `(step, level)`, counted from 5 runs. It is high because `README.md` and `_use_end()` state the CPU figure is a lower bound. It is keyed by level too because `step: gate` covers both a round's `round_check` and a landing's full `check` (R1).
- **Where history lives:** a new `sdlc-factory-machine-history.jsonl` in the git common dir, appended by `_use_end()`. The trailers would need a `git log` per admission and hold only sums, and the per-change files vanish at close (R4).
- **Does a step admitted by fit still take slots:** yes. Its fit weight comes through the unchanged queue, capped at the fixed weight, so `[machine] slots`, the agents' room (`slot_range()`) and the hand gate's ticket all keep working (R2, R6, R14).

Left for the person:

- **The target.** The draft uses the usable core count, a plugin constant with no new key. A fraction (say 0.9× the cores) would leave headroom for your own session, at the cost of more waiting. A `[machine] target` key would let a host choose, but it is a new config key: it would need setup drift, `REFERENCE.md`, the factory's `factory.toml` default and `FACTORY_KEYS` handling, which is why the draft avoids it.
- **The thresholds** `CPU_PSI` (50.0), `HISTORY_ROWS` (20) and `HISTORY_MIN` (5). These are the draft's guesses, and step 3 of the Verification is where they get tested. Say if you want different starting values.
- **Admission is skipped for the hand gate** (R14). That keeps core free of a CPU reader and a history reader. If you'd rather the hand gate admit by fit too, it adds two pinned copies to `sdlc.py`.
