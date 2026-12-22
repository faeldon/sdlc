VERDICT: PASS

## Notes

**What I read**
- Both board screenshots (1280×800 and 390×844).
- `intent.md`, `spec.md`, the build report and the gate record. The gate passed, with scope `round`.
- The patch-round paths in `landing.py` (`unbuilt_signals()`, `patch_unreviewed()`, `_unreviewed_at_test()`), `patch_round.py` (`patch_kept()`, `patch_offer()`, the question and preview), `sdlc.py` (`patching_step()`, `_close_line()`, `needs_of()`, `column()`) and `board.py`.
- The matching passages in the factory README, `REFERENCE.md`, and the land and status skills.

**States I couldn't see**
Neither screenshot has a change with a patch round, so I judged these from the code:

| State | What the person gets |
| --- | --- |
| Running, at the landing | An `unbuilt` signal, listed first, saying to wait, with the command to use if the session ended. |
| Running, on a change a train put back | `status`'s Landing line and the board's next step give the same words, from one function. |
| Stopped | The signal keeps its old words and names `/sdlc-factory:build NNN again`. |
| Done | The wait goes. A put-back change's unreviewed paths are still signalled. |
| A round that won't read | The landing falls back to `no snapshot of its last review`, so it asks. |

The screenshots show nothing broken at either width. The changed board code only alters where the patch-round wait text comes from.

**Smaller findings**
1. `skills/status/SKILL.md` (lines 56–57 and 184–185) still says a put-back change's line names `/sdlc-factory:land NNN`. Its next-step list has no case for the wait line. The line itself says what to do, and the builder recorded this in `notes.md`.
2. On a put-back change with a stopped landing, `status` can show the wait line with `needs you: landing stopped at …` right under it. The board's row says in one sentence that the patch round is fixing it and to wait, and `status` doesn't join the two.
3. While a round runs, the landing can show "wait for it" next to "`/sdlc-factory:build NNN` builds them" for the same change's kept lines or answers. The wait comes first, which limits the confusion.
4. The running signal says to wait, but a person's yes can still land the change. The spec chooses this on purpose (no exclusion, no refusal of an approved yes), so I don't raise it.

**What the change does well**
Each new wait message says what is happening (patch round `<k>` is running), what to do now (wait), and what to do if that fails (`/sdlc-factory:build NNN` if its session ended). `status` and the board take those words from `patching_step()`, so they can't drift apart.
