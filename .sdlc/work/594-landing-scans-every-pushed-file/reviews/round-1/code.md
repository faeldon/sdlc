VERDICT: PASS

I found no Critical or Required findings. I read the diff and the gate record but ran no tests myself. `build/round-1.gate.md` shows a green round gate (`./check.sh --round --remote`), and I did not run the gate.

- DECISION: [default] (builder's D1, still open) Outside the change folders, scan only for the main checkout's `.sdlc/terms.local` terms, not the `DEFUSE` shapes. I'd keep it.
  - OPTION: terms only — this closes the bug. The remote runner is missing the terms file but already runs the shape scan. `tests/test_nothing_local.py` plants home paths on purpose, so scanning shapes would fail any landing that edits it.
  - OPTION: terms and shapes, as the intent's Outcome says — this also catches shapes in code. It needs a skip list or config key, which is new scope.
  - WHY: the intent's open question and its Approach both lean toward shapes, so the person should confirm this narrowing. The code is correct either way.

## Notes
- NIT: docs/REFERENCE.md:815: the edit left the `commands.bisect_check` sentence as one over-long line, joined to the end of the previous paragraph's wrap. Re-wrap it. {docs S low}
- NIT: plugins/factory/scripts/train.py:1379: `leak_lines()` stays as a thin wrapper. Its only other caller is `_train_gate` (`train.py:977`), which uses it as a boolean. Fine, but `leak_scan` is the real API now. {refactor S low}

**Done well:**
- `pushed_leaks()` skips untracked files and deleted files (`--diff-filter=d`). It skips non-UTF-8 files and returns early when no terms are set.
- It reads a train's tip against the merge base, so stacked changes are covered.
- It excludes only files under a change's folder, not `inbox.md` directly under `work/`.
- Output names `<path>:<line>` and never quotes the text.
- It correctly offers no `defuse` for code or docs.
- The new test covers both cases: with the term the gate goes red and the change is ejected, and without it the change lands through the remote stand-in.

**Ran:** nothing myself beyond reading the diff, intent, decisions and the gate record.
