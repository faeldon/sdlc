VERDICT: PASS

No doc needs a change. The diff reorders two checks in `_hand_slot()` so the "waiting for…" line prints before the timeout check. It adds a test. It changes no command, flag, key, path or default. No doc I read describes the order of the hand gate's wait, so no doc says anything false now.

## Notes
- The grep of `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for gate-wait wording (`gives up`, `SLOT_GRACE`, `stays quiet`) found nothing that touches this behaviour.
- Done well: the intent says the change keeps the same limits, refusals and lines, and the diff matches that. The new test starts with a limit already past, so it fails on the old code every time.
- I read the intent, the diff, and those four docs through that grep, not line by line. I haven't confirmed the docs never describe the wait in other words. A full read of the gate sections would settle that.
