VERDICT: PASS

## Notes

**Kept changes**
- **Docs:** made. `docs/REFERENCE.md:1528-1534` now carries the requested sentence. It matches `measured()` in `_states()`: only a command's own `inside` callers count. A window with no `Sdlc-Skill` line reads `no change recorded it`, and a window where none of those callers ran reads `no skill that records its calls ran`.
- **Test:** made. `test_an_idle_window_is_passed_over_in_the_retire_walk` now has the third repo, with the newest window idle, and asserts `"sdlc.py:mark-spec" in names and windows == 4`. I read it but did not run it.

**Done well**
- The new sentence states the rule by each command's own callers, so `mark-spec` after a ship-only window now reads correctly.
- The `retire` sentences agree with `_retire()`: a window that couldn't measure an item is passed over, and an item no record can ever show is never named.

**Read**
- **Change folder:** `intent.md` (the preview only), `spec.md` (from its requirements onward), `decisions.md` and `reviews/round-1/docs.md`.
- **Diff:** `git status`, `git diff --stat`, and `git diff` for `docs/REFERENCE.md` and `tests/test_surface.py`.
- **Code:** `_callers()`, `_states()`, `surface()` and `_retire()` in `scripts/retro.py`.
- **Docs:** `AGENTS.md` as loaded in context. In `docs/REFERENCE.md`, I read the `surface` paragraph and the text around it. I only searched `README.md`, `docs/CONTRIBUTING.md`, `docs/FEATURES.md` and `docs/PROCESS.md` for the affected terms, and nothing there is made false by this diff.
- **Commands:** `grep -nE "unmeasured|retire|no skill|no change recorded|runs outside"` over those docs, plus `sed -n` reads of `docs/REFERENCE.md` and `scripts/retro.py`.
