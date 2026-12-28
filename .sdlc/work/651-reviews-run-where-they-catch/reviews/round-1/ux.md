VERDICT: PASS

This change only touches how the factory decides which reviews run, and how the board and the landing question report that. It adds no page or flow. I judged it from the board screenshots and the changed paths. I didn't read the landing question's wording or `start`'s preview text in the code, so the "said where the panel is said" part is unchecked.

## Notes

- **Read:** the 1280x800 board screenshot (I didn't open the 390x844 one), `intent.md`, and the board's build-track code in `scripts/board.py` (around lines 1077–1089 and 1232).
- **States I couldn't see:** the screenshots don't show a round with a reviewer left out. The only reviews label visible is "reviews 1/1" on 008, with no "left out" text. I judged those states from the code instead.
- **Left-out label:** in the code, the build step's label names the reviewer ("reviews 0/2, left out ui, ux"). The reason is on the step's `title` attribute. That attribute is the same one the existing builder-skip label uses, so the change follows the pattern already there.
- **Reason is hover-only:** the person sees which reviews were left out, but the reason shows only on mouse hover. On a phone-width screen or with a keyboard they see the names without the why. The intent says "with that reason in the panel". The reason is also in the `LEFT-OUT:` line the script writes (`factory.py:5150`). Whether to show it inline on the board is your call, not a required change.
- **Reviewer names:** the change reuses the same words ("skipped", "left out") for the same idea, as the intent asks. The "builder skipped" and "left out" labels are distinct, which is clear enough.
- **Done well:** the board names each trimmed review next to the step it affects, and keeps the builder's skips and the script's left-out reviewers as two separate lists. That means a missing review is never silent.
