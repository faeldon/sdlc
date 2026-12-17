DECISION: READY

**Why:** The change only rewords printed text, as the plan says. The fallback is announced once, with the new slot count, on stderr. The Machine line says `slots by measured fit N, by fixed weight M` in both `status` and the board. The README sentence is now qualified by the default `gate_jobs`. Every round-1 reviewer returned PASS, and the build gate is green (`./check.sh`, exit 0). The reviewers' Bash calls all exited 75 because the machine's slots stayed short, so none of them ran a test or saw the diff itself. The green gate covers the tests, and `checks.md` pins the two doc claims.

**Open items:** None. The two NITs are minor and have no `notes.md` line:
- code reviewer: `plugins/factory/README.md:372-373` has one over-long line, and the next wraps unevenly.
- docs reviewer: `docs/REFERENCE.md:327-328` doesn't say that a mid-wait fallback is announced once.

**Decisions to confirm:** None. There is no `decisions.md`, and no default is open.

**For the person at ship:**
- Look first at the fallback branch of `machine_slots()` in `plugins/factory/scripts/factory.py`, near line 5965, and at `test_a_fallback_mid_wait_is_announced_once` in `tests/test_machine.py`. No reviewer ran or saw that test.
- Then look at the Machine line in `scripts/sdlc.py` (near line 12477) and `machineLine()` in `scripts/board.html`.
- No published interface is touched. The intent's Contracts say no record or JSON field changes, only printed words.

- IMPACT: patch — a person watching a wait or the Machine line gets clearer words, and nothing anyone must do or can newly do has changed.

**Undone items:** `notes.md` has none.
