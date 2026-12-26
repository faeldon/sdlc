DECISION: READY

**Why:** Every requirement from R1 to R11 has code and a test, or a `checks.md` check. All six reviewers returned PASS in round 1, and the gate record (`./check.sh --round --remote`) is PASS. The change touches the factory's admission rules, and the reviewers found the spec's contracts kept. `run_records.py` stays pure, the room is read from the base branch's config and never the checkout's, and `CAUSE_WORDS` is untouched. `plan.md` explains the work beyond the spec: the extra docs and the existing tests it updated. There is no `notes.md` and no `decisions.md`, so there are no open decisions, defaults or undone items.

**Open items:**
- None. The four nits in `findings.md` were weighed minor, and the UI and UX reviewers' swatch point is under *SHOWN*.

**Decisions to confirm:**
- None.

**What the person should see at the landing:**
- SHOWN: `scripts/board.html:1536`, the new `agents N of M` item in the Machine legend — the UI and UX reviewers both say it gets the same accent swatch as the slot kinds, so it may look like another kind. Both suggest `.legend li.room::before { display: none; }`. It is cosmetic, and neither screenshot showed it, because the fixture had no live slots.
- SHOWN: `scripts/board.html:1534`, the same item — it is drawn only while some slot is in use, so on an idle machine the figure appears and disappears with load.
- SHOWN: the reviewers' nits, in `findings.md` as F1–F4, all weighed minor:
  - `scripts/sdlc.py:4877`: `_machine_at()` and `factory._round_remote()` may read an odd-typed command value differently, and no test settles it.
  - `tests/test_machine.py:520`: `_room_full()` fills the room with whole-session holds, where the spec says "agent holds". This changes nothing.
  - `docs/REFERENCE.md:1906-1910`: the `Machine:` sentence is very long.
  - `docs/REFERENCE.md:1933` and `plugins/factory/README.md:524-539`: both picked up an unwrapped long line.
- SHOWN: the builder reports that every `load_config()` now makes the same base-branch reads `_round_remote()` already does for a `factory.py check`. It left that as it is.

**A check only the person runs:**
- PERSON: During a factory run with remote round gates and several reviewers starting together, run `sdlc.py status`. It should show `agents 6 of 6, small commands <n> of 17`. Afterwards, `runs/machine-waits.jsonl` should show no `step: command` row with seconds on the pool while `small commands` was under 17. The spec lists this under Verification.
- PERSON: During a fallback (no `gate.mirror`, so `round_remote` exits 75), a round's local `check` should start once the running commands end. Its `Waited:` should be close to what it was before this change.

**For the person at ship:**
- Look first at `scripts/run_records.py`: `slot_range()`, `take_plan()` (the waiting-gate rule) and `read_ticket()`. Then `machine_pool.py`'s `command_hold()`, the one caller that passes `wide`, and `sdlc.py`'s `_machine_at()`.
- No published interface is touched. The ticket gains an optional `wide` field that older tickets read as narrow, and no config key, frontmatter key or trailer changes.

- IMPACT: patch — a host that runs round gates remotely first gets more agent commands running at once, and `status` and the board show the agents' room. A host without remote round gates sees nothing different, and nothing anyone must do changes.
