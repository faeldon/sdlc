VERDICT: PASS

- PREEXISTING: plugins/factory/scripts/factory.py:14609: `_spike_drop_branch()` still takes `state['base']` from `state.json` and passes it to `git log` as `f"{state['base']}..{branch}"`. If someone edits a `base` to begin with `-`, for example `--output=<path>`, git reads it as an option and writes a file. R17 is guarding against exactly that kind of `state.json` edit, but this change doesn't touch the base. Fix: check `base` against a full hex object id before using it, or put `--end-of-options` before the range.

## Notes

**Trust boundaries looked at**

1. **GitHub billing replies → `tests/remote_gate.py`.**
   - Tampering: the readers raise on any reply they can't place, so the read fails and no warning shows.
   - Information disclosure: the warning is built only from fixed words and the computed figures (`WARN_SOON` and `WARN_SPENT`, matched by `WARN_SHAPE`). Nothing from a reply reaches it, and the test asserts that the owner and the mirror never appear.
   - Elevation: both calls are `gh api <path> --hostname github.com` GETs, with no method, field or input flag (R6). The owner comes from `git config gate.mirror` through `MIRROR_SHAPE` (`[A-Za-z0-9][A-Za-z0-9-]*`), so it can't inject into the API path. `gh`'s stderr is captured and never printed, so no token or error text leaks.
   - Denial of service: each call has a 10 s timeout and the read is cached for a day, a failed read included. `budget_warning()` turns any exception except `Interrupted` into None, so the gate's exit doesn't change.
2. **A host remote's output → the factory's note → `status`.**
   - The text comes from the last `SDLC-REMOTE-WARN:` line only. C0 and C1 control characters are dropped, it is cut to 300 characters, and it is a signal only, never a verdict.
   - The file is written through `_record_write()`'s atomic replace in the git common dir. `read_remote_warning()` checks it again on read (control characters, length, `remote` key shape, `at` format), so a hand-edited file can't put terminal escapes into `status`.
3. **`state.json` → spike branch and worktree removal (R17).** Every reader now builds both names from the seed id, which `ENTRY_ID_RE` checks (or `_spike_refusals()` on begin). An edited `state.json` can no longer point `--end` at another worktree or branch. This is a real hardening.

**Low / Info**

- **Low: lost-update race on `BILLED_FILE`.** `Gate.log_billed()` reads the whole file, then replaces it, with no lock. Two remote gates finishing at the same moment from different worktrees can drop one row. The forecast's own burn rate then runs late, but taking the larger of that and the report's last full day limits the error, and the gate is unaffected. This is about reliability, not security.
- **Info: the warning can end up in a committed gate record.** The warning is the first line of the remote's output. On a short run (a quick red, or an early 75) it falls inside the record's last 80 lines, which are committed with the change. It names no owner or mirror, only a few days and a dollar amount, so it is roughly what the spec's Design accepts ("the line may sit there") and what the intent's "beyond what the warning needs" allows. This is not a new decision.
- **Info: Unicode format characters can still reach `status`.** The text filter drops C0 and C1 control characters, but not Unicode format characters such as U+202E (right-to-left override). Only the host's own command writes this text, so the only cost is a garbled display.
- **D3 (the builder's live capture):** the builder made two read-only GETs and deleted the capture; only the reply's shape was kept, with names replaced and figures made up. That stays inside R6's read-only rule.

- NIT: tests/remote_gate.py:1004: `log_billed()`'s read-then-replace of `BILLED_FILE` can lose a row when two gates finish at once; an append-only write (`O_APPEND`, trimmed only on a later rewrite) would avoid it {robustness S low}

**Done well:** the warning is made only from fixed words and figures, so it doesn't rely on `say()`'s redaction (which covers `owner/name` but not the owner alone). Failed reads are cached, so a token without `admin:org` doesn't retry on every gate. `budget_warning()` re-raises `Interrupted`, so a signal still stops the gate. And status re-checks the note when it reads it, not just when it is written.

**What I checked and ran:** I read `intent.md`, `spec.md`, `decisions.md`, the round-1 gate record (PASS, scope round, remote) and the full diff of `tests/remote_gate.py`, `factory.py`, `run_records.py` and `sdlc.py`. I also looked at the test fixtures' owner and mirror names (they are neutral), `MIRROR_SHAPE`, `_record_write()`, `_slot_dir()`, the spike's id check and the remaining `state[...]` reads. I ran `pytest -p no:xdist tests/test_remote_gate.py -k "forecast or billing or billed or budget or warning"` on one core: 50 passed, 72 deselected.
