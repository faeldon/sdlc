VERDICT: PASS

## Notes

No Critical or High finding. A deploy still runs only after close's yes or the train's yes. The change closes the old way a deploy could run twice: a close killed mid-deploy used to leave `pending`, which a rerun ran again. Now a rerun finds `started` and runs nothing.

**Trust boundaries considered.**
- **The host's deploy output:** it is untrusted text going into `sdlc-deploy.json`, then into `status`, the board, the close report and the train's stop reason.
- **The deploy record and the lock files in the git common dir:** they are local state, written by close alone.
- **The board's `/state.json`:** served on 127.0.0.1 and rendered in the browser.

Thinking through spoofing, tampering, information disclosure and denial of service, the only things worth raising are below.

**Medium: two closes could both hold "the lock" during a narrow window** (`scripts/closing.py`, `_let_deploy_go()` and `_step_deploy()`). `_let_deploy_go()` unlocks the lock file before it deletes it. In that gap, rerun B can open the old file and lock it. Close A then deletes it, and rerun C creates a new file and locks that. B and C now each think they hold the change's lock. If the entry is `deploying` with no `started` (A raised before its deploy step), both write `started` from the entry they read before `_main_lock()`, and both run the deploy.

This needs two reruns of the same change at the same moment A exits, so it is not practically exploitable. But it is the double deploy the change exists to prevent, and either fix is a few lines:
- Under `_main_lock()`, read the entry again before writing `started`, and run nothing unless it is still `deploying` with no `started`. This is the better fix.
- Or, after `_try_lock()` in `_hold_deploy()`, compare `os.fstat(fd).st_ino` with `os.stat(path).st_ino`, and treat a mismatch as not held.

**Low: a deploy can be left running with no timeout** (`_run_deploy()`, `**sdlc._own_group()`). The deploy now runs in a session of its own, so a close killed by SIGHUP or SIGKILL takes neither the deploy nor its timeout with it. Examples are a closed terminal, or the harness killing the shell. Before, the deploy shared close's terminal process group and would usually get the same hangup. Now the deploy keeps running, and the record reads "close stopped before its deploy finished".

A rerun records it as stopped and runs nothing, which is safe. But if the person then runs `deployed`, the next change's close can start its deploy beside the leftover one. Either mention this in REFERENCE.md's deploy section, or keep the deploy's process group id in the `started` write so a rerun can say it may still be running. Not blocking.

**Low: `status` prints host output to the terminal as is** (`scripts/sdlc.py`, `print_status()` and `_tail()`). The kept lines are only right-stripped, so control characters and escape sequences from the deploy's output, which may relay remote logs, reach the person's terminal. Before this change only `line` was printed; now up to 40 lines are. Fix: replace control characters other than tab with `?` or `\xNN` when printing. The board is not affected: its deploy nodes are all built by `h()` as text, with no `innerHTML`.

**Info:** the kept lines can hold whatever the deploy printed, secrets included. They are stored in the git common dir and shown on the board on 127.0.0.1. This is unchanged since 463 and is not this change's to fix.

- NIT: scripts/sdlc.py:14185: show kept deploy output in `status` with control characters escaped, so a deploy's relayed output can't send escape sequences to the terminal {robustness S low}

**Done well.**
- The lock is taken without waiting everywhere, so the two locks can't deadlock.
- `status` and the board open the lock read-only and never create it.
- The file descriptor Python opens for the lock isn't passed to the deploy, so a deploy left running can't hold the lock.
- An older `pending` entry is read as started, so nothing deploys during an upgrade.
- When the lock can't be taken, the deploy is written as stopped and never run.
- Both the train and autopilot stop on any state but `done`, so a report from an older close still stops them.
- The timeout kills the deploy's whole process group, using the existing `_own_group()` and `_communicate_whole()` with no platform-only import at the top.
- `checks.md` runs only `grep`, `tr` and `test`.
- There are no new dependencies and no new permission rules.

**What I checked and ran.**
- Read `intent.md`, `spec.md`, `decisions.md` and the gate record `build/round-1.gate.md`: PASS, round scope, `./check.sh --round`.
- Read the diffs of `scripts/closing.py`, `scripts/sdlc.py`, `scripts/board.py`, `scripts/board.html`, `plugins/factory/scripts/landing.py`, `plugins/factory/scripts/autopilot.py`, `.sdlc/deprecations.toml`, the three skills and `checks.md`.
- Read the existing helpers the change calls: `_try_lock`, `_ticket_alive`, `_own_group`, `_communicate_whole` and `_kill_group`.
- Searched `board.html` for HTML-writing calls (`innerHTML`, `insertAdjacentHTML`, `outerHTML`, `document.write`): none.
- Ran `uv run --group dev pytest tests/test_deploy.py -q -n 1` (one worker, `SDLC_CPUS=1`): 47 passed.
