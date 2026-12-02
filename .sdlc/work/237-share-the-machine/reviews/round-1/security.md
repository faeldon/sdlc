VERDICT: PASS

## Notes

**Trust boundaries the diff touches, checked with STRIDE:**

- **`SDLC_CPUS` going into a host's command and an agent's environment.** The script builds the value itself (`str(cpu_share(jobs))`, always an integer of 1 or more) and writes over whatever is already in the environment. Nothing an attacker controls reaches it. A person's shell can't set it and neither can a builder session. A host check that expands it unquoted (`make -j$SDLC_CPUS`) still only ever gets digits. `check.sh` quotes it anyway (`-n "${SDLC_CPUS:-auto}"`). This stops one process from passing a wrong value to another (spoofing/tampering).
- **`gate_jobs`, which sets the share.** The factory reads it through `_gate_jobs()` from the base branch's `factory.toml` (`_base_factory()`, a `git show` of `<base>:...`). The value must be an int of 1 or more and not a bool. A change can't edit its own `factory.toml` to take more cores for its gate or its agents. The hand gate uses its existing base-branch copy, `_gate_jobs_at()`, and its divisor is guarded (`jobs or 1`, `max(1, jobs)`), so there's no divide by zero and no negative share.
- **`agent_env(root)`** still strips both loop markers (`AUTOPILOT_RUN_ENV`, `TRAIN_RUN_ENV`) after it adds the share. The 216 R2 guarantee that no agent inherits a loop's marker still holds, and it does so for the env as built, not the old `os.environ` copy.
- **The memory reading.**
  - The `sysctl` call has a fixed argv, no `shell=True`, `stdin=DEVNULL`, a 10 s timeout, and `encoding="utf-8"`/`errors="replace"`.
  - `/proc` reads use fixed paths.
  - `ctypes` is imported inside the function, and the `GlobalMemoryStatusEx` struct layout matches `MEMORYSTATUSEX`.
  - Every failure gives None or False, so a broken reading can't fail a gate. `sysctl` is found on `PATH`, like `git` and `claude` already are, so this opens no new boundary.
- **Denial of service.** A machine under steady pressure holds a gate for at most `SLOT_WAIT`. It then parks on `memory` or is refused with the existing wording, and the record is left as it was. While waiting, the gate lets the slot lock go, so it starves no other gate. The arrival of sustained pressure is a host-local condition, not something a change can cause on purpose to skip review: a park judges nothing and passes nothing.
- **Contracts.** `_run_check()` and `_claude()` are still the only places the factory runs a host command or `claude`. No new host-command `subprocess.run` was added. The one new subprocess runs the OS's `sysctl`, not a host's command.

**Secrets and data.** Nothing new is logged except the change's name and fixed wording. There are no secrets in code, tests or the change's artifacts.

**Dependencies.** None added. The PEP 723 blocks are untouched. `pyproject.toml` only gains a pytest marker (`real_memory`).

**Destructive operations.** None.

**What I checked.**
- Read `intent.md`, `spec.md`, `decisions.md` and the full code diff (`factory.py`, `sdlc.py`, `check.sh`, `conftest.py`, `factory_helpers.py`).
- Read `load_config()`, `_base_factory()` and `_gate_jobs()` to confirm the share's input comes from the base branch.
- Read the gate record `build/round-1.gate.md`: PASS, exit 0.

**Done well.** The share overwrites any inherited value rather than trusting it (this choice is written up in the spec's rejected alternatives). The marker strip happens after the env is built. A reading that fails counts as no pressure at every layer (`memory_pressure()` and `_short_of_memory()` both catch everything).

Decisions D2 and D3 (the macOS threshold) are an availability question for the person, not a security one. I have nothing to add to them.
