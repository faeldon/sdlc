VERDICT: PASS

## Notes

No Critical or High findings. The trust boundaries this change touches, and what I concluded for each:

**1. Remote content moving the local base without a yes.**
- **Spoofing / Tampering.** The commits that come in are the ones `[release] remote` already holds on the base branch. Only someone with push rights to that branch can put them there. Close's pull-request path fast-forwards to the same tip (`_move_base()`), and a local close's push is refused until the person pulls. So this exposes nothing new; it only moves the same exposure to `new`, `base` and `resolve`.
- **Later steps.** Steps that read the base branch's config (`_config_at()`: deploy, cleanup, `[review] sensitive`, `[commands] check`) now read the remote's config earlier than before. That config comes from the shared base, never from the change itself, so a change still can't lighten its own review. The spec calls this intended, and REFERENCE.md says so.
- **Guards.** The fast-forward is guarded as the spec says. It only moves forward: `holds(local, tip)` is checked under the lock, and git's own `--ff-only` refuses anything else. It never forces, stashes or rebases. It needs a clean tracked tree with the base checked out, both re-read under `_main_lock()`. Git refuses to overwrite untracked files.
- **No deploy.** `pull_base()` runs no host command and writes no deploy record (R13).

**2. Config values in git argv.**
- `remote` can only reach `fetch` after `git remote get-url <remote>` succeeds. A value starting with `-` fails there as an unknown option, so `pull_base` returns None.
- `trunk` goes through `trunk_refusal()` first (a real `refs/heads/<trunk>`, and branch names can't start with `-`). In the fetch refspec it only appears after `+refs/heads/`.
- `tip` is a sha from `rev-parse`.
- None of this is shell: no `shell=True`, all argv lists. Close's `_read_base()` already had the same fetch.

**3. Denial of service from an unreachable or slow remote.**
- The fetch is bounded by `PULL_BASE_TIMEOUT` and runs in its own process group, which `_communicate_whole()` ends whole on a timeout or Ctrl-C. A transport helper can't hold the wait open.
- The fetch runs outside `_main_lock()`, so a hung remote can't stall `claim()` or close (R10).
- In `new` the pull runs before the number is claimed, so a stall opens no issue.
- Starting a new session also takes away ssh's controlling terminal, so ssh can't sit on a `/dev/tty` passphrase prompt. That's an improvement on the no-timeout path.

**4. The plugin's own code under a running process (R12).** The pull is held back only when `PLUGIN_DIR` resolves to the main checkout, `_own_repo(main)` holds, and the range touches `RUNNING_CODE`. Autopilot's coverage is pinned by `test_running_code_covers_what_autopilot_watches`. When a change hands off to its own script, `PLUGIN_DIR` is the worktree, so the guard correctly doesn't apply.

**5. Tests can't reach the network (R18).** `conftest.py` sets `protocol.{http,https,ssh,git}.allow=never`. `file://` stays allowed for the local bare remotes the tests use.

Medium / Low / Info:
- **Low, untrusted text reaching the model.** The fetch's stderr goes verbatim into `why`, and can include the server's own `remote: …` lines. The intent skill relays `new`'s line "as it is", and ship, build and land relay `why`. A hostile or compromised remote server could put text in front of the model. `pull_line()` folds it onto one line, so it can't forge a `CREATED_RE` or `ISSUE_OPENED_RE` line; the `^`-anchored regexes plus the line's `  left     ` prefix hold. Close's `_read_base()` has done this since before this change; this change only makes it more frequent. A possible fix (optional): cut `why` to git's last line or about 200 characters, or tell the skills to treat it as data.
- **Low, robustness.** On a timeout, `_kill_group()` sends SIGKILL. If git dies inside its ref transaction, it can leave `refs/remotes/<remote>/<base>.lock`. That lock would then make every later fetch fail, close's `_read_base()` included, until someone removes it. The window is tiny, because git writes refs at the end and a timeout almost always hits during the network wait. SIGTERM first, with a short grace before SIGKILL, would let git clean up its lockfiles.
- **Info.** `train --begin` now reads `base_tip` and `expected` again after the bring-up (R17). A base move made by another session during the bring-up is now taken as the train's start, not counted as a move. The window is small, and the stacked changes are still checked against the base. This is for the correctness pass, not a security problem.
- - NIT: scripts/closing.py:2507: the hand command `git -C {main.as_posix()} merge --ff-only …` leaves the path unquoted, so a main checkout path with spaces breaks when pasted (`shlex.quote`) {robustness S low}

What is done well:
- Writes to the base branch go through one helper. `_ff_base()` is shared with close, and `test_pull_base_never_forces` pins its source.
- `_read_base()` now calls the lifted `_fetch_base()` with no timeout, so close's existing behaviour doesn't change.
- `factory.py` still makes no network call (R16), and a regex copy pins how it reads `new`'s pull line.

What I checked: `intent.md`, `spec.md` and `decisions.md` (D1 is a skill-budget question, not a security one); the full diff of `scripts/closing.py`, `scripts/sdlc.py`, `factory.py`, `train.py`, the skills and `conftest.py`; `_own_group()`, `_communicate_whole()`, `_kill_group()` and `trunk_refusal()`; and the factory's `CREATED_RE`, `ISSUE_OPENED_RE` and `PULL_LINE_RE` together with how `open-seed` reads `new`'s output.

What I ran: the round gate's record (`build/round-1.gate.md`) shows `./check.sh --round --remote` as PASS, Scope: round, exit 0. It doesn't hold the test count ("its output went to the session that ran the check"). I didn't run the gate or any tests myself.
