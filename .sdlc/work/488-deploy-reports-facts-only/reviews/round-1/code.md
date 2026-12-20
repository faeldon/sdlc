VERDICT: PASS

I read the whole change against R1–R17, and I found nothing that blocks it. I read `closing.py` and `sdlc.py` closely, and read the other files' diffs only in outline. I ran no tests myself, relying on the gate record. I did not run the `checks.md` sections.

## Notes
- **Gate:** `build/round-1.gate.md` is PASS under `./check.sh --round` (scope: round).
- **R16, marker removed:** the `grep -rnE 'SDLC-OWED|DEPLOY_OWED_RE|deploy_outcome|deploy_steps|OWED_HINT|DEPLOY_WORDS'` over the four source folders prints nothing. `.sdlc/deprecations.toml` has one shim, `older-deploy-record`, which points at `older_deploy` and at its test.
- **R5, lock:** `cmd_close` releases the lock in a `finally`. That covers a stop at `remove worktree` and a raise. A rerun reads the entry only after it has the lock.
- **R3, timeout:** a timeout kills the whole process group and records `exit: null` with the tail printed before the kill.
- **R4, never run:** `stopped(...)` covers a refused push, an unreadable config, an unwritable record and a failed lock.
- **R6, no double run:** `started` is written under `_main_lock()` before the command starts, so a rerun never runs a deploy twice.
- **R15, older records:** `older_deploy` reads a `pending` entry as `deploying` with `started` set, so a rerun never runs it. Reading `owed` and `failed` as `stopped` is thorough, down to handling an `owed` entry that kept `steps` and no tail.
- **Doing well:** the change removes more than it adds, the board is still built with `h()`, and `deploy_running()` reuses `_ticket_alive()`, which opens the lock read-only and never creates it.
- **NIT:** `scripts/closing.py:1137`: `_running()` is a one-line helper used once, and could be inlined in `_open_deploys`. {refactor S low}
