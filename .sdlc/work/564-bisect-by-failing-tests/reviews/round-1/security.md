VERDICT: PASS

No Critical or High findings. A `bisect_check` pass can't make anything land without a full gate. The command and the record path never reach a shell unquoted, and no path from this machine reaches a committed record.

## Notes

**Trust boundaries and STRIDE**

- **Which command runs.** `bisect_check` is read only through `_base_command(tree, state["base"], "bisect_check")`, which uses `git show <base>:.sdlc/config.toml`. A change can't name its own bisect (tampering). The R2 test sets the key only in a change's checkout and confirms nothing runs it.
- **What the command is told.** `SDLC_RED_GATE` and `SDLC_RED_ATTEMPT` go into the child's environment through `extra`. They never enter the command string, so nothing can be injected through them. `child_env()` strips `BISECT_ENV` alongside `ROUND_ENV`, so no other child inherits them. The path is built from the factory's own train state (the tip's `worktree` plus `work_rel()` plus `red["file"]`), and no agent writes that state.
- **What gets recorded.** The `Bisects:` line names a path relative to the change folders. The one line that could print an absolute path is the reader's `couldn't read {path}` message on stderr, which lands in the output tail. That tail goes through `_placeholders()`, which replaces the main checkout, the home directory and the temp directory as whole paths, and the leak scan runs at every landing gate. Nothing leaks.
- **Can a bisect pass become a landing verdict?** This was the main risk, and I traced every reader of a landing gate record:
  - **`_named_gate()`:** it drops bisect entries at the tip's prefix, and any whose `bisects` isn't the tip's current red. It lands only when `green == m and covers(verdicts[m])`.
  - **`_land_gate_state()`:** the train cover uses `covers()`. Its fallback to the change's own record now skips bisect attempts.
  - **`gate_kind()` and `train_record()`'s `TIP GATE:` line:** both use `covers()`.
  - **Other readers:** `reusable_gate()` and `_matching_attempt()` read only round and patch records (`ROUND_GATE_RE`), never `land-N.gate.md`. `hand_gate_state()` reads `build/gate.md`, and `run_state.prechecked()` reads the accept record. None of them can see a bisect attempt.
  - **Forged records:** `_read_gates()` still refuses an unvouched record before any of this, so a builder can't forge a `Scope: bisect` line.
- **A wrong answer from the host's command.** A false green at a prefix moves the blame upward. A false red ejects the change on its own, and ejection is reversible (`git reset --keep` to the change's pre-train commit). Either way the new tip is gated whole by `check`, as the Constraints say. A stale bisect pass can't survive an ejection: an ejection re-stacks the tip onto a new commit (so the old red stops matching), or makes a different change the tip (so a different file). The red's identity includes the attempt number, so "once per red" holds.
- **This repo's reader.** `tests/failed_gate.py` opens the file read-only with `encoding="utf-8"`. The ids it names are matched against `nodeid` as set members in `conftest.py`, never passed on pytest's command line or to a shell. Exit 5 counts as a pass only under `--failed` when ids were named. A collection error still exits 1 or 2, so it can't pass as "not collected".
- **What the host's script is.** `./check.sh` at a prefix comes from that prefix's own tree, so a change could rewrite `--failed`. That trust model is the same as for `check` and `round_check` today, and this change doesn't widen it.

**Low and Info**

- **Low (robustness):** `_named_gate()` keeps a bisect entry that has no `Bisects:` line whenever the tip has no red (`None != None` is false). Only the script writes bisect attempts, always with that line, and records are vouched, so I don't see a way to exploit it. The filter should still be explicit.
- **Info:** `runs/land-train.md` lists bisect passes as plain `GATE: <p> PASS …` lines, with no scope. Its reader (`run_records`' `train_gates`) only counts them for metrics and claims no coverage, so they don't matter for security. They could mislead a person reading the file.

- NIT: plugins/factory/scripts/train.py:324: drop a bisect-scope entry whose `bisects` is None as well (`g.get("bisects") is None or g["bisects"] != bound`), so an attempt with no `Bisects:` line never counts as a verdict, even when the tip has no red {robustness S low}
- NIT: plugins/factory/scripts/train.py:362: mark a bisect gate's line in `runs/land-train.md` (e.g. `GATE: 2 PASS … (bisect)`, if `TRAIN_GATE_RE` is widened to match), so a person reading the record doesn't take it for a full pass {docs S low}

**Done well:** one `covers()` predicate is shared by every reader that counts a train's pass. The red record is pinned by file and attempt, so a pass can't carry over to another red. The reader falls back to the whole check whenever it can't name the ids exactly. The environment variables are stripped from every other child.

**What I checked and ran:** I read the intent, the spec, and the diff of `check.sh`, `factory.py`, `train.py`, `landing.py`, `run_records.py`, `retro.py`, `sdlc.py`, `conftest.py` and the new `tests/failed_gate.py`. I also read every caller of `read_gate_file()` and `land_gate_path()`, plus `_placeholders()` and `_base_command()`. The gate record (`build/round-1.gate.md`) is a PASS with `Scope: round`. I ran `pytest -n 1 tests/test_land.py tests/test_train.py tests/test_failed_gate.py -k "bisect or failed"`: 45 passed.
