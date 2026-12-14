
**Settled from the code:**

- *Does the board need the hand gate's hold in the factory's file shape, or is a ticket cause enough?* It needs the hold. `machine_use()` sums `used` only from live hold files (sdlc.py ~3849), and `_hand_slot()` drops its ticket once it holds its slots (~4011). The cause on the ticket is still needed for the wait's wording. Both are in R14–R15, and `board.py` needs no edit.
- *How does a held command keep a model-set timeout whole?* `command-run` can't, because the harness's clock starts before the prefix and kills its process. Raising the timeout in the prefix isn't possible either, since the prefix only sees the script. So the design raises the call's own `timeout` before it runs, with a `PreToolUse` hook given only to per-command sessions (R7–R8). Whether Claude Code applies `updatedInput` without a `permissionDecision` can only be confirmed live (Verification).
- *`_append_wait()` making `runs/`:* fixed by the rule `_use_end()` already follows (R13). A factory run always has `runs/` before its first held step.

**Left for you:**

- **Core writes a third file for the factory.** The hand gate's hold changes AGENTS.md's "the two files core writes for the factory to read". It's needed for 2026-12-13-17, but it's a contract edit to confirm.
- **Who captures the prefix fixtures (2026-12-14-8)?** By default, the builder makes one small, paid nested `claude -p` call with a capture prefix and records the `claude` version (Design §2). Or you capture the three scripts before the build starts, which keeps a paid call out of the build but adds a manual step before it.
- **The timeout hook or only documenting the gap (2026-12-14-9).** The hook adds a `--settings` hook and one more `uv run` (a fraction of a second) to every Bash call of a per-command session. A host whose settings disable hooks simply doesn't get it. Documenting the gap instead drops R7–R8 and leaves a call that waited for its slot open to being cut short.
- **The Claude Code behaviour the design assumes but couldn't check here:** that a linked worktree reads the main checkout's project settings (reading them anyway can only add fallbacks), and that `--settings` hooks merge with the host's. Both are in the person's Verification.

**Nits:**

- Took 2026-12-14-14 (non-list `allow`/`deny`/`ask`): it costs S, and this change edits `bash_rules()` in `factory.py`. It is R12 and on the *Nits taken in:* line.
- Left 2026-12-08-34 (D1's `--recheck` docstring claim): it is on `scripts/board.py`, which this design doesn't edit.
