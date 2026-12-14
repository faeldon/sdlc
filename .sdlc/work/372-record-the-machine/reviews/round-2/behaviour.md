VERDICT: PASS

The change does what the spec describes on the path I ran, and I have nothing to send back.

**One machine.** In a scratch repo, one hand-built and two factory changes each closed with `Sdlc-Machine: cores=10 mem_gb=32 arch=arm64 class=eb898ffd`, just before `Sdlc-Base`. `retro` listed that one class with 3 changes and none unknown. Gates of 100 s and 120 s gave core-seconds with a median of 1100 and an 85th percentile of 1200, and there was no `by_class`.

**Mixed machines.** A second script removed or rewrote the machine line on some `Close` commits.
- **Last window all unknown:** `retro` split the gates into `eb898ffd` and "machine unknown". It said "100% slower than the last window; no class ran in both windows, so whether the machine mix made it can't be told". This is the round 1 fix to the mix note.
- **Same classes, more work on the slower one:** `retro` said "100% slower than the last window, from the machine mix: no class moved as much", with both classes flat and each window's shares.

## Notes

**`checks.md`, read but not run**
- `## The machine line is documented`: I expect exit 0. `scripts/metrics.py`'s docstring names `Sdlc-Machine`, and so does REFERENCE.md's *Metrics*. Its *Retrospectives* section names `Sdlc-Machine`, `by_class`, `gates.mix`, `core_seconds` and `cpu_per_run`.

**For the person at the landing**
- **Your two directions are not built.** The class hashes cores, memory and arch only, with no CPU model or OS name. This follows the answered D1 in `decisions.md`, "follow R2 over R1", which I treat as settled. There "R2" means the spec's requirement and "R1" your direction. Your directions are also numbered R1 and R2, so confirm that is what you meant.
- **A complete switch of machine gets no mix note.** If every change in the last window ran on one class and every change in this one on another, each window holds one group. R12 gives no note then. I take this from the code, not from a run. The intent's "a change of machine mix" may have meant to cover this case.
- **D2 and D3 are still open defaults.** The machine line is the last one measuring writes, not the commit's last line. `machine_facts()` is in `closing.py`, not `sdlc.py`.

**What I didn't run**
- The suite: `build/round-2.gate.md` records this round's gate as PASS, with scope `round`.
- Waits and use split by class: neither script produces a wait or use row, so this path doesn't show them.
- `retro` on this repo itself: its `retro.test_times` command runs the whole suite.
- A machine reading on Windows or Linux: these runs were on macOS only.

## Evidence

$ cd <path-to-clone>/.claude/worktrees/372-record-the-machine && sh <tmp>/tmp.Y0eKZJR0rX/scripts/e2e.sh "$PWD" <tmp>/tmp.Y0eKZJR0rX "$(uv cache dir)"
$ cd <path-to-clone>/.claude/worktrees/372-record-the-machine && sh <tmp>/tmp.Y0eKZJR0rX/scripts/mixed.sh "$PWD" <tmp>/tmp.Y0eKZJR0rX "$(uv cache dir)"
$ cd <path-to-clone>/.claude/worktrees/372-record-the-machine && grep -n -E 'Sdlc-Machine|by_class|gates\.mix|core_seconds|cpu_per_run|^## (Metrics|Retrospectives)' docs/REFERENCE.md scripts/metrics.py
