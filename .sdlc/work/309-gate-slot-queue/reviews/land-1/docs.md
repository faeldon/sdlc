VERDICT: PASS

## Notes

No doc line is made false by the rebased diff. The landing's one conflict was in `tests/test_board.py`, where the tests from both changes were kept. The doc claims about the gate queue still hold on top of the held-build change underneath it, and `■ Needs you` is still the last section `status` prints.

I raise no new nits. My two earlier ones on `docs/REFERENCE.md` (the urgent mark on a hand gate, and the board's gate queue strip) still apply and are already in `findings.md`.

One related point is already filed as nit `2026-12-08-9` in `entries.md`. Under sustained memory pressure, only the gate at the head of the line reads memory, so the gates behind it would expire as a slot wait, not a memory wait. The "parks the change on `memory`" sentences in `docs/REFERENCE.md` and the factory README describe the head's case. Whoever fixes that nit should check both sentences.

**Done well:** the `AGENTS.md` edits are brief and point to `queue_order()` and `cmd_urgent()` without repeating their detail. The factory README keeps the queue's rules and the `urgent` command in one place, and `docs/REFERENCE.md` points there.

**Read:**
- **Change files:** `intent.md`, `spec.md`, `plan.md`, `decisions.md`, `entries.md`, `build/land-1.md`, the top of `build/land-1.gate.md` (PASS) and my two earlier reviews.
- **Diff:** from `0e4fbb3e`, covering `AGENTS.md`, `docs/REFERENCE.md`, `plugins/factory/README.md`, `scripts/sdlc.py` and `scripts/board.py`. I saw only a preview of the `factory.py` diff, and read `gate_slot()` and `cmd_urgent()` directly. I did not read the test diffs.
- **Docs:** `AGENTS.md`, plus the parts of `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`, the factory README and `skills/status/SKILL.md` that bear on the change. `README.md` had no matches in my searches for gate slots or the queue.
- **Commands:** `git status`, `git log`, `git diff` and greps only.
