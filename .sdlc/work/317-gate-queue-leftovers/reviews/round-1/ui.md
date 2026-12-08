VERDICT: PASS

## Notes

No screenshot shows this change, because it has no visual part. The only board edit is `_release()` in `scripts/board.py`, which now lets go of the lock with `LOCK_UN` on POSIX. `scripts/board.html`, which holds the page's markup and styles, is not among the changed paths.

- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`.
- **What they show:** the board renders at both widths. At 390px the header wraps cleanly and "Needs you" leads the single column, with no sideways clipping in the visible area.
- **Not shown:** neither screenshot shows the gate queue strip, which appears only while a gate is waiting. This change doesn't alter how it looks.
- **Gate:** `build/round-1.gate.md` records `./check.sh` as PASS, exit 0. Its saved last 80 lines don't include a test count.
- **Done well:** the lock fix stays inside `_release()` and imports `fcntl` inside the function, so the board's page and data shape are left alone.
