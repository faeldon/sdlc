VERDICT: PASS

## Notes

This patch round does what D6 asked. Every `gate <NNN> --land` now runs the leak scan over the change folders it covers before anything else. That includes the gate that would be reused and the `land_rest` one. A hit is a red record (`Exit: leak`) with nothing run and no slot taken. I found no Critical or High issue in what the round changed.

**Trust boundaries and STRIDE.**
- **Inputs:**
  - the files in the change folders, written by the person, by agents (already scrubbed as they are written) and by the landing's own records;
  - the train state's `worktree` paths, which the factory writes in the git common dir;
  - the main checkout's gitignored `.sdlc/terms.local`.
- **Information disclosure** is the risk this round addresses:
  - What close would push is now scanned at every landing gate, so a home path or private term the person wrote after the last round gate stops the landing instead of reaching the public repo.
  - The red record names only `<change>/<path>:<line>`, never the text. That output also goes through `_placeholders()`, then `_defused()`. A file whose name holds a term would show as `<term>` in the record, and the record would not trip the next scan.
  - The folder prefix `NNN-slug/` doesn't match the bare-number shape `\bwork/\d{3,}\b(?!-)`. So an earlier red record left in the folder can't keep the gate red for good.
- **Tampering and elevation:**
  - A leak now skips both the reuse and the remainder (`found = ... if named and not leaks else None`). In `_gate_step()`, `land_rest_for(root, base, None)` can't then turn the command into `land_rest`, and the `leaks` branch decides the verdict before any check result could.
  - In `_train_gate()`, a full-scope reuse is never settled while a leak is present: the gate step is named and comes back red. A round-scope one still reaches `gate --land`, which scans again and goes red.
  - A red gate never reaches close, so the scan runs before anything is pushed.
- **Injection and denial of service:**
  - No shell or git call takes new input.
  - The `terms.local` regexes are the person's own and are already compiled and checked by `_terms()`.
  - The worktree paths come from the train state, not from anything the change writes.
- **The shapes match the repo's own scan.** `forbidden_lines()` uses `DEFUSE` plus `_terms(root)`, the main checkout's file. `tests/test_factory_gate.py:509` pins `DEFUSE` to `tests/test_nothing_local.py`'s `PATTERNS`. The landing scan reads every file in the folder, more than the repo scan's `SUFFIXES`, so it covers at least as much.

**Low:**
- **Disk, not commit.** `leak_lines()` reads each folder from its worktree on disk, not from the commit that close merges and pushes.
  - A committed file deleted on disk without staging would go unscanned.
  - If a live change's recorded `worktree` is missing, `rglob` on it finds nothing and passes silently.
  - Neither is likely for text written by mistake. A sturdier fix would read the stacked commit's tree (`git ls-tree` / `git show`), or treat a missing folder as red.
- **Undecodable files.** `forbidden_lines()` skips a file it can't decode as UTF-8, where `tests/test_nothing_local.py` would raise. A non-UTF-8 `.md` holding a home path would get past this scan but break the full check. This is existing behaviour of `forbidden_lines()`.
- **Gaps the builder documented** (`plan.md`, Patch round 1):
  - Text written between the green gate and close's push isn't scanned.
  - A host with no `[commands] check` has no landing gate, so nothing is scanned there.
  
  These belong under the person's D6 answer, and are not new risks from this round.

**Done well:**
- The scan sits before the reuse decision in both places that reuse a gate, so neither path can skip it.
- A leak takes no machine slot, and the red record has no `Scope:` or `Reused:` line, so it can't be read back as a reuse.
- A train scans every change of the gated prefix, each folder in its own worktree. Bisection then ejects the change that holds the leak (`test_a_leak_under_the_tip_ejects_the_change_that_holds_it`).
- The tests build their leak line from two pieces, so the test file holds none itself. They also check that the text appears neither in the record nor in the train's readings.

**What I checked and ran:**
- Read `decisions.md` (D4, D6, D7), my round-1 review, `build/patch-1.md` and `build/patch-1.gate.md`. The gate passed: `./check.sh --round`, `Scope: round`.
- Read `git diff 6abf509a…` for the seven paths this round changed, and `_gate_step()` in full around the change.
- Read `forbidden_lines()`, `DEFUSE`, `_terms()`, `_placeholders()` and `train_names()`, and compared them with `tests/test_nothing_local.py`'s `PATTERNS`, its file reading and the pin in `tests/test_factory_gate.py`.
- I ran no tests and not the gate.
