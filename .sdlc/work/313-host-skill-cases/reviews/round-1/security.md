VERDICT: PASS

## Notes

**Trust boundaries the diff touches (STRIDE).**
- **Config comes only from the base branch.** `_host_cases()` reads `[cases]` through `_config_at(home, trunk)` and never through the checkout's `load_config()`. A change therefore can't add, drop or reword its own `scope` or `run` (Tampering, Elevation). `cmd_config()` shows the checkout's table but says it isn't the one read. With no base branch, or a config that won't parse, the table counts as unset. That is fail-closed in the sense that nothing runs, and a hidden scope can't arise from it.
- **Code the change can edit now runs with no prompt.** `preflight` is in `READ_ONLY`, so it is pre-approved through `ALLOW_RULES`. It now runs the host's `scope` from `checkout_of(path)`. If `scope` calls a script in the repo, the change's own version of that script runs with no prompt, at ship and under `land-check`, `train --run` and autopilot. An agent in a session could edit that script and then call `preflight` to run arbitrary code with no prompt. This only happens in a host that sets `[cases]`.
  - The spec names this contract as the person's call. It gives the cost and keeps a rejected safe fallback (*Contracts touched*, *Alternatives rejected*), and the spec was approved.
  - Under the factory, the gate already runs `[commands] check` on the change's code unattended, so the factory's exposure doesn't grow.
  - The `READ_ONLY` comment and `AGENTS.md` both now say it, as the spec required.
  - I count it as settled, not as a CHANGE. A host that sets `scope` should point it at a script whose path the change can't reach, or accept the risk. `docs/REFERENCE.md` already says `scope` runs code the change can edit.
- **Paid `run` stays behind a prompt.** It runs only inside `_run_host_cases()` (`run-cases`), which is still outside `READ_ONLY` and `ALLOW_RULES`. Autopilot holds any change with a `cases` signal, and an `unread` scope now gives that signal too (`_cases_due()`), so a broken scope can't turn into an auto-land. Good.
- **Commands are built safely.**
  - `_fill()` puts each placeholder in with `shlex.quote()`. The values are a git sha and a path the script made itself, never anything from a person or a model.
  - Commands go through `_sh()` with `stdin=DEVNULL` and `encoding="utf-8"`, `errors="replace"`, and never `shell=True`.
- **Output from the host's commands is treated as untrusted.**
  - `scope`'s JSON is checked by type: a dict, a list of `cases` each with a string `name`, a finite non-negative `cap_usd`, and string `skills`. Anything else is `unread`, which counts as due and never as an empty scope.
  - `run` is trusted for one thing only: its last non-empty stdout line, and only if `CASES_RE` matches it. The exit code can only make the verdict stricter. A run with no note is a skip, never a pass.
  - Because the note is one line from `splitlines()`, it can't add lines to `findings.md`.

**Low.**
- `plugins/factory/scripts/landing.py:222`: `_case_failures()` joins `home / note["run"]`. A host's note can now carry its own `run:` part, so a `../` path would read a `scope.json` outside `.sdlc/reports/`. The only thing read is a list of failed graders shown in the question, so the exposure is small. A fix would be to ignore a `run` that leaves the reports folder.
- `scripts/sdlc.py`, `_host_scope()`: if `CASE_SCOPE_TIMEOUT` runs out, the `sh` process is killed, but any process it started may be left running as an orphan. On POSIX `subprocess.run` only waits for `sh`, so `preflight` itself doesn't hang. It is a stray process, not a security problem. A fix would be `start_new_session=True` plus a group kill.
- Case names from `scope` reach the landing's question text unescaped. A name holding a newline could fake lines in the question. The source is base-configured host code, or code the change wrote, which is already arbitrary code under the contract above, so the risk is small.

- NIT: plugins/factory/scripts/landing.py:222: refuse a note's `run:` path that resolves outside `.sdlc/reports/` before reading its scope.json {robustness S low}
- NIT: scripts/sdlc.py:4463: run a host's `scope` in its own process group and kill the group on timeout, so a runaway child isn't left behind {robustness S low}

**Checked.**
- I read the intent, spec and decisions (only D1 is open, and it has no security weight), and the full diff of `scripts/sdlc.py` and `landing.py`.
- I checked `_sh()` and the new `_case_failures()` reader against the host's `scope.json`.
- The gate record `build/round-1.gate.md` shows attempt 2 passed after attempt 1 failed. I didn't run the gate again.
- No new dependency, secret or destructive operation is added. `setup.json` only gains the two key names.
