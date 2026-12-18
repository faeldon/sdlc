VERDICT: PASS

## Notes

**Trust boundaries the diff touches.** The change adds one new boundary and a second variable on an existing one:

- **The child's stderr, read by the parent.** It is now read line by line while the child runs. Anything the child or its subprocesses write there gets compared with `RELEASE_LINE` and the token.
- **A new variable, `LOCK_RELEASE_ENV`.** It goes from parent to child next to `LOCK_HELD_ENV`.

**STRIDE**
- **Spoofing (a false release line), the main risk.** If something wrote the line early, the parent would release before the child's `Close` commit, and a `File` commit could land between the merge and the `Close`. It is guarded in two ways:
  - The token is a fresh `secrets.token_hex(8)` for each handoff, and the line must match it exactly (`_handoff()`, `scripts/closing.py:1034`).
  - `cmd_close()` pops `LOCK_RELEASE_ENV` before `main_root()`'s first git call (`closing.py:1238-1239`). So no git hook, host command or deploy that the child starts can see the token, and only `_hand_back()` can print it.
- **Tampering with the lock's order.** `_hand_back()` sets the depth to 0 before it prints the line (`closing.py:211-213`). So any later `_main_lock()` in the child takes a real OS lock and can't nest on a hold nobody owns. It only runs at depth exactly 1, once, and only when it has a token. A failed `remove folder` step returns before `_hand_back()`, so the parent keeps the lock until the child exits.
- **Elevation, or a hold the parent doesn't own.** The parent only asks for a release when the lock is its own OS lock at depth 1 and not one it inherited (`closing.py:1013`), so a grandparent's hold is never ended. `release` is `hold.close` on the thread that took the lock, which matters on Windows, where `msvcrt` ties the lock to its process. `ExitStack.close()` can safely run twice when the `with` exits.
- **Denial of service.** Interrupts are covered: if the wait fails, the child is killed and waited for (`except BaseException`), so it never keeps running without a lock. An endless or unterminated stderr was already a hang risk with `subprocess.run(capture_output=True)`, so it isn't new. `errors="replace"` stops a stray non-UTF-8 byte from killing the wait.
- **Information disclosure.** The token is a one-time value that only another process of the same user can see. Anyone who can see it could already delete or take the lock file, so this is no new boundary. No secrets, credentials or new dependencies are involved. `secrets` is from the standard library.
- **Destructive operations.** Nothing new. The release only moves the lock's tail to after the `Close` commit.

**Medium / Low / Info**
- **Low.** If a later merge brought back a child that doesn't pop `LOCK_RELEASE_ENV`, the child would pass the token on to its git hooks and host commands, and one of them could print the release line early. In practice the merged code is always this version or newer, and hooks are code the repo owner wrote, so I'm not counting it as exploitable. A rewrite of `cmd_close()`'s pop should keep both variables together.
- **Info.** If the parent is interrupted after the release, the kill reaches only the child, not a deploy the child started. That deploy keeps running and its record stays `pending`. This is 448's existing design and matches R7. It is not a security gap.
- NIT: scripts/closing.py:1050: on the exception path `child.stdout` is never closed, and the daemon reader thread keeps the pipe until the process exits; closing it in the `finally` along with `stderr` would tidy it {robustness S low}

**Done well**
- The signal is a pipe line carrying a token, not a file in the git common dir, so nothing stale is left behind and it adds no write before a WAIT.
- The parent releases on the thread that took the lock.
- The depth goes to 0 before the line is printed.
- An older parent, which doesn't ask, gets today's behaviour unchanged.

**What I checked and ran**
- Read `intent.md`, `spec.md`, `checks.md` and the gate record `build/round-1.gate.md` (PASS, `Scope: round`, exit 0). There is no `decisions.md`.
- Read the whole diff (`scripts/closing.py`, `AGENTS.md`, the tests) and every `_main_lock()` and `_handoff()` call site in `scripts/`.
- The check in `checks.md` only reads files.
- Ran `uv run --group dev pytest tests/test_train.py -q -n 0 -k "asks_for_the_release or says_it_let_go or lets_go_when or never_says_so or fails_while_waiting or childs_lock_is_real"`: 10 passed.
