VERDICT: PASS

## Notes

**Round 2. The kept change is done.** No files were reworked this round, but `checks.md` already has the fix. The two literals with `${SDLC_CPUS:-auto}` in them now use `grep -qF`, and the README check now also looks in `plugins/factory/README.md`. I ran the check's `sh` block from the worktree root and it exited 0.

**Trust boundaries the diff touches, with STRIDE applied to each:**

- **`SDLC_CPUS` in the environment of a host's check and an agent's session** (`share_env()`, `agent_env()`, and the hand gate's `cmd_gate`):
  - The value is always `str(int)` from `cpu_share()`, and it overwrites anything already in the environment. No outside text ever becomes the value.
  - In `check.sh` the variable is expanded inside double quotes (`-n "${SDLC_CPUS:-auto}"`), so a value a person sets by hand can't split into extra words or glob.
  - The worst a hostile value could do is make pytest reject its own argument, which turns the gate red. That fails safe.
- **How `gate_jobs` is read:**
  - `agent_env(root)` now calls `load_config(root)`. That goes through `_gate_jobs`, the same reader the gate already used.
  - The hand gate still reads `gate_jobs` from the base branch (`_gate_jobs_at`), so a change can't give its own gate more room.
  - Even if a change did set its own `gate_jobs`, it would only change a core count. That is not a privilege.
  - `agent_env` still strips `AUTOPILOT_RUN_ENV` and `TRAIN_RUN_ENV`, after the merge, so the 216 R2 boundary holds. `tests/test_autopilot.py:1378` and `:1390` still check this.
- **Reading memory pressure** (`memory_pressure()`):
  - On macOS it runs `sysctl` as a fixed argument list with no shell, a 10-second timeout, and stdin closed. On Linux it reads fixed `/proc` paths. On Windows it uses `ctypes` with a structure the code builds itself.
  - Parsing is narrow: `int` or `float`, inside try/except. Any failure counts as no pressure, so a read error can never cause a red gate or a crash.
  - `sysctl` is found through the user's `PATH`. That is the same trust as every other tool the script runs, so it adds no new exposure.
- **Denial of service:**
  - Another process on the same machine could hold memory pressure high and so delay a gate. That needs local access already.
  - The delay is capped by the existing `SLOT_WAIT`. After that the factory's gate parks the change on `memory`, and the hand gate refuses with "run it again".
  - Neither path records a verdict when the check never ran (`before = after = {}`).
- **Lock handling:** a slot found free under pressure is unlocked again before the wait. `MemoryWaitExpired` and `MemoryTimeout` are subclasses of the slot-timeout exceptions, so the existing handlers still catch them, and the existing `finally` blocks still close every descriptor.
- **Secrets, dependencies and destructive operations:** there are no secrets in the code, logs or artifacts. The `pyproject.toml` change is one line, and I didn't flag it. Nothing new deletes, pushes or overwrites anything.

**Medium, Low and Info:** none. Whether a pressure level of 2 or 4 should make a gate wait (D2 and D3) is a question of how much a gate gets used, not a security question. I'm leaving it to the person.

**What is done well:** every part of the reading fails toward running the gate. The single shared clock means the two waits together can never exceed the old limit. And no outside text reaches a shell.

**What I checked and ran:**
- `git status` and `git diff HEAD` on `factory.py`, `sdlc.py` and `check.sh`.
- `load_config`, and every caller of `agent_env`.
- The `checks.md` block, which exited 0.
- The gate record `build/round-2.gate.md`: PASS, exit 0, tree unchanged.
