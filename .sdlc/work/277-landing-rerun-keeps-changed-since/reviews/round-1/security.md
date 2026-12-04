VERDICT: PASS

## Notes

**Trust boundaries.** The only boundary here is the change folder's own state: the `stage:` in `intent.md`, `HEAD`'s commit message and `HEAD`'s `intent.md`. That state decides whether the landing reads the paths changed since the last review. No new input arrives from outside, nothing new runs in a shell, and no path is built from untrusted text. `_commit_failed()` uses only git reads (`log -1`, `show HEAD:<rel>`) and was already used three times in `landing.py` before this change.

**STRIDE, from an attacker's side.** The worry would be a change slipping unreviewed edits past the landing's gate. This change narrows that gap instead of opening one. Before it, a `land` rerun after a failed commit ran at `stage: shipped` and read no unreviewed paths. So `land_signals()` raised no "changed since its last review" signal, and a `--by auto` rerun was not refused at "the gate is the person's" (landing.py:1460). Its commit also carried no `unreviewed=<n>`. That was a quiet way around the person's gate: an edit made after review, followed by a commit that fails once (a hook, say), could then land automatically. Now the signal comes back for the rerun. The direction is fail-safe: more signals mean more refusals, never fewer.

**Tampering.** Could a forged state make the read return `[]` again? Only by committing `stage: shipped` or a `Sdlc-Landed:` line at `HEAD`. Both of those count as "landed" under the same rule ship and `land --close` already rely on (`_commit_failed` at 1440, 1493 and 1540), so this change adds no new weakness. A branch that commits its own fake `Sdlc-Landed:` trailer would skip the read. But that `HEAD` would also skip the commit step itself, and that issue predates this change.

**Medium/Low:** none.

**Done well:** the docstring states why reading at `shipped` is safe: no commit was made, so no rebase has moved a file. That keeps the constraint that the count is taken "against the newest review round's snapshot, as today". The test covers all three paths through the code:
- the refused commit;
- `land-check`'s signal on the rerun, with the paths in the commit body and `unreviewed=1`;
- an empty read once the change has landed.

**What I checked:** the diff (`landing.py`, `tests/test_land.py`), `_commit_failed()` and each place it's called, the callers of `_unreviewed_at_test()` (landing.py:900 in `land-check` and 1456 in `land`'s readiness, where the `by == "auto"` refusal sits), and the gate record `build/round-1.gate.md`, which is green. I ran nothing else, and nothing in the change involves a secret, a dependency or anything destructive.
