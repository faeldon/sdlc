VERDICT: PASS

## Notes

This round has no Critical or High findings. The change kept from round 1 has been made.

**The kept change: an unreadable register must hide no draft.** This is fixed at both points named.
- `next_up()` now uses `nits, nit_problems = nit_entries(home)`. It sets `unread` when there are no nits and a problem starts with `can't be read:`. In that case `standing` stays `None` (scripts/sdlc.py:13652–13653, 13711–13714).
- `nit_entries()` returns `[], ["can't be read: …"]` when `register_of().read()` raises (sdlc.py:2841–2844). That is the same failure that makes `inbox_entries()` return `[]`, so the two readers agree.
- `standing=None` reaches `seed_context()` and then `run_records.seed_drafts()`. That path keeps every card, with an empty `gone` and `holds` set to the card's own ids.
- The `drafts` this returns is what `status --json` reports, so `_other_folders()` in the factory treats each draft as still holding its ids.
- The board's `register()` returns `found["standing"]`, which is now `None` on a failed read. `state()` pops it and passes it to `seed_drafts()`.
- `tests/test_board.py:9281–9294` raises `OSError` from the register read and asserts that both drafts are kept.

**The reworked paths, from a security angle:**
- `scripts/board.html`: the card's number span now joins `held` (the register ids left after the gone ones are removed) instead of `d.ids`. It is still built through `h()`, which appends every child as `createTextNode` (board.html:563–575), and `goneLine()` still uses `textContent`. So entry ids and change names from the register still can't inject markup. The new `.gone` CSS rule is static.
- `scripts/sdlc.py`: the rework only reads. It adds no subprocess, network call, path built from input, secret or dependency.
- `tests/test_board.py`: test code only.

**Trust boundaries, as in round 1:** what the change shows comes from the register and from `runs/land-step.md`. The `PATCH-ROUNDS:` line is read through an anchored regex and `int()`. A builder that edits it could only change a card, not a landing: `/sdlc-factory:land` checks again from scratch. The board still serves only `127.0.0.1`. Nothing here deletes anything.

**Medium / Low:** none.

**What I checked:** I read the change's intent, my round-1 review and the round-2 gate record, which passed: `./check.sh --round --remote`, round scope, exit 0. I also read the diffs of `scripts/board.html`, `scripts/board.py`, `scripts/run_records.py` and the standing and drafts parts of `scripts/sdlc.py`, along with `nit_entries()`, `inbox_entries()`, the page's `h()` helper and the new unreadable-register test. I did not run the gate.
