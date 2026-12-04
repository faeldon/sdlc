VERDICT: PASS

I found no Critical or Required problems. The gate's record for this round (`build/round-1.gate.md`) is `GATE: PASS`. I read that record and the diff but ran no tests myself.

## Notes

- Each requirement R1–R17 has code, and a named test that would fail without it (`tests/test_ship_rounds.py`, plus the changes to `tests/test_skills.py`, `tests/test_ship_marker.py` and `tests/test_modules.py`).
- Ship's `findings --shipping` is the only step that writes rounds. `_write_ship_marker` carries `reviews` over for `base`, `resolve`, `preflight` and `accept`, as R3 asks, and `shipping_of()` is untouched.
- `fix_scope()` writes nothing: it uses `hash-object` without `-w` and reads blobs through `cat-file`. It falls back to `full` for every unusable-last-round case in R7, and for a path no earlier round read (R6).
- The wind-down sits inside the `fix` branch of `_question_head()`, so it can never recommend filing an Important or a finding still `open` (R12).
- `cmd_ship_question()` reads the rounds from the marker itself, so the skill can't leave one out (R14).
- AGENTS.md and `docs/REFERENCE.md` were updated to say the marker holds review rounds and that a deep diff leaves blobs in the object store.
- NIT: skills/ship/SKILL.md:361: the new wind-down sentence and the edited bullets in Steps 5 and 6 run far past the file's wrapped line width. Re-wrap them. {style S low}
- NIT: scripts/sdlc.py:5668: when the git calls fail, `fix_scope()` returns `full` with `why` set but `paths` and `new_paths` empty, so a reviewer can't tell it from a clean full round. This is harmless; the `why` text covers it. {robustness S low}
- Commands: I read the diff, the gate record and the test list. I ran no named test.
