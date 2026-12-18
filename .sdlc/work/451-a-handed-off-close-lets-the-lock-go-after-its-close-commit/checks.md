# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The docs say the hold ends at the child's Close commit

R11: AGENTS.md's *Closing* paragraph, closing.py's module docstring, the comment above
`_LOCK_DEPTH` and the docstrings of `_inherit_lock()`, `_handoff()`, `cmd_close()` and
`_run_close_steps()` name `LOCK_RELEASE_ENV`, and `_inherit_lock()`'s says "for the life of the
process" only of a parent that asked nothing: prose only a deliberate rewrite takes back.

```sh
f=scripts/closing.py
flat() { tr -s '[:space:]' ' '; }
fn() { awk -v s="def $1(" 'index($0, s) == 1 {on = 1; print; next} on && /^(def |@|class )/ {exit} on {print}' "$f" | flat; }
tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'inherits it through `LOCK_HELD_ENV` until the child' &&
  tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '`LOCK_RELEASE_ENV`' &&
  awk 'NR == 1, /^"""$/' "$f" | grep -q 'LOCK_RELEASE_ENV' &&
  awk '/^# How deep each thread/, /^_LOCK_DEPTH = /' "$f" | grep -q 'LOCK_RELEASE_ENV' &&
  fn _inherit_lock | grep -qF 'LOCK_RELEASE_ENV' &&
  fn _handoff | grep -qF 'LOCK_RELEASE_ENV' &&
  fn cmd_close | grep -qF 'LOCK_RELEASE_ENV' &&
  fn _run_close_steps | grep -qF 'LOCK_RELEASE_ENV' &&
  ! fn _inherit_lock | grep -qF 'waits on this process, for the life of the process' &&
  ! fn _inherit_lock | sed 's/with none, as an older parent passes it, it stands for the life of the process//' | grep -qF 'for the life of the process'
```
