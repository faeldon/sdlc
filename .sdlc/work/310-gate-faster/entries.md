# 310-gate-faster — entries

## [2026-12-08-20] [idea] Test that gate --land refuses an unvouched landing gate record

No test drives `gate --land` into a landing gate record it didn't write (`factory.py`'s `_unvouched_refusal()` on `land_gate_path`); only the verdict's stop on one is pinned. Left for later in `.sdlc/work/310-gate-faster/notes.md`, in 310's commit.
Theme: tests

## [2026-12-08-21] [idea] Windows scans cover Popen calls too

`test_windows.py`'s encoding and `shell=` scans read `subprocess.run` calls alone, never `Popen`; both `Popen` calls keep the rules today, but a new one wouldn't be checked. Left for later in `.sdlc/work/310-gate-faster/notes.md`, in 310's commit.
Theme: tests

## [2026-12-08-22] [idea] Weigh a git memo for each landing step

The steps a train takes (`land`, `gate --land`, `land-verdicts`, `land --close`) still ask git the same questions within one call; 310's spec ruled a memo per step out of its scope ("no step of the landing opens one"). Weigh it, with 2026-12-08-23's fix first. Left for later in `.sdlc/work/310-gate-faster/notes.md`, in 310's commit.
Theme: gate

## [2026-12-08-23] [nit] landing.py's git writes bypass _git_call(), so they never empty an open memo

The commit, `rebase --onto`, `reset --keep` and `rebase --continue` in `landing.py` run git directly; while only a plain reading and `load_config()` open a memo nothing reads stale, but a memo per landing step would. Call `factory._git_forget()` beside each, or route them through `_git_call()`.
Theme: factory
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: med
Raised by: 310-gate-faster (correctness)
