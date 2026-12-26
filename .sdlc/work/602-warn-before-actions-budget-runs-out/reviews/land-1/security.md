VERDICT: PASS

- FINDING: `.sdlc/work/602-warn-before-actions-budget-runs-out/build/round-1.evidence.md` (Call 7) commits the gate mirror org's real billing figures, and once the change lands they go into this public repo's history for good. They are the Actions budget amount (25), which other products' budgets stop usage, how the month's Actions items split between Linux and Windows, the month's real net and gross (5.76 / 96.014), and the gross per day for 2026-12-26. The org's name and every entity name were redacted to `<x>`, and the owner and mirror appear nowhere in the diff. The intent already publishes the $25 budget, so what is new is the month's spend. Two options: accept it as is, or have the factory's evidence writer (or the builder's capture) print only the reply's keys and types, not its values, for a later change.

## Notes

**What a rebase could have broken (the landing round's own risk)**
- `scripts/sdlc.py`, `machine_use()`: the resolution keeps 598's `_machine_at()`, `room`, `wide`, `agents` and `small`, and adds 602's `remote_warning: None` to the same `out` dict. The file is still read under `suppress(OSError, UnicodeDecodeError)` and checked by `read_remote_warning()`. `status` stays read-only.
- `tests/test_factory_spike.py`: both tests are kept, and nothing security-relevant changed.
- Every other path matches what round 1 passed: `remote_gate.py`, `factory.py`, `run_records.py`.

**Trust boundaries, checked again on the rebased diff**
1. **GitHub billing replies → `tests/remote_gate.py`.**
   - Only two `gh api <path> --hostname github.com` GETs are made. They carry no method, field or input flag, and each has a 10 s timeout.
   - The owner goes through `mirror_of()`'s shape check, so it can't inject into the API path.
   - `gh`'s stderr is captured and never printed.
   - The warning is built only from fixed words and computed figures (`WARN_SOON`, `WARN_SPENT`, `WARN_SHAPE`), so nothing from a reply reaches it.
   - `budget_warning()` turns any exception into None and re-raises `Interrupted`, and the exit-75 fallback is untouched.
2. **A host remote's output → `REMOTE_WARNING` → `status`.**
   - Only the last `SDLC-REMOTE-WARN:` line is read. C0 and C1 control characters are dropped and the text is cut to 300 characters.
   - It is written atomically in the git common dir and checked again on read: control characters, length, the `remote` key's shape, `at`.
   - It is a signal only: there is no verdict or record line.
3. **The spike's names (R17).** The branch and worktree are built only from the seed id, so an edited `state.json` can no longer point `--end` at another checkout or branch.

**Low / Info**
- Low, carried from round 1 (already filed as a NIT): `log_billed()` reads `BILLED_FILE`, then rewrites it, with no lock. Two gates finishing at once can lose a row, which makes the forecast late but leaves every gate unchanged.
- Info: the real warning could sit in a committed gate record's tail. That is accepted by the spec's Design, and it names no owner or mirror.
- Info: the filter keeps Unicode format characters such as U+202E, so a host's own command could garble the status line. The cost is display only.
- The round-1 PREEXISTING point about `_spike_drop_branch()`'s `state['base']` is still filed and was not raised again.

**What I checked and ran**
- I read `intent.md`, `spec.md`, `decisions.md`, `build/land-1.md`, the round-1 security review, and the whole diff from `1e93c172…` to HEAD, in particular `remote_gate.py`, `factory.py`, `run_records.py`, `sdlc.py` and the committed evidence.
- I grepped the diff for the configured mirror's owner and name: no match.
- I found no `build/land-1.gate.md` in the worktree. A train's landing gate may be recorded elsewhere, and the script started this review, so I didn't rule on it.
- On one core (`SDLC_CPUS=1`, `-p no:xdist`), I ran the spike, forecast, billing, billed-minutes and budget tests in `test_factory_spike.py` and `test_remote_gate.py` (52 passed), and the `remote_warning` tests in `test_factory_gate.py` and `test_gate_queue.py` (17 passed).
