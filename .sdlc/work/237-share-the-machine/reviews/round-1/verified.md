- KEPT: behaviour: C1: .sdlc/work/237-share-the-machine/checks.md:12: `grep -q 'pytest -n "${SDLC_CPUS:-auto}"' docs/REFERENCE.md` fails because the `$` is read as an anchor, so `accept` would fail. Use `grep -qF` or `[$]{`.

## Notes
- I ran that grep pattern against a matching line in the foreground. It returned rc=1, so the defect is real. The text is at `docs/REFERENCE.md:240`.
- `untouched` doesn't apply. `checks.md` belongs to this change, and the problem is in its own check.
- The second claim, about the README check, is wrong. Every README grep in the block uses a plain `SDLC_CPUS`, `parks on` or `cores / gate_jobs` string with no `$`, so those lines are fine. The fix is only line 12.
