VERDICT: PASS

## Notes

Read: both screenshots, `intent.md`, and `board.html` lines 455–607 (`earlyReasons`, `progressRow`, `problemLine`, `fold`, `card`). I did not read the tests or fixtures, and I did not read the CSS beyond the grep hits.

- **The task:** a run stopped early now shows a neutral `.state` line, not a red `flag`. A card whose problems are unreadable files folds them under `N problems`, and the card's `needs you:` line counts them as `fix its N problems`. The card's own text never repeats them in full. This matches the intent's outcomes.
- **States:** the fold is a native `<details>/<summary>`, so it works with the keyboard and a screen reader. It sits outside the card `<button>`, so there is no interactive element nested in a button.
  - Existing CSS gives the summary a focus-visible outline.
  - A poll keeps an opened fold open and gives focus back to its summary.
  - The red left border on the fold applies only under a `needs-you` card, which is what "red only under Needs you" asks for.
- **Words:** the single reason is said in full as `stopped early: …`. Several reasons are counted as `stopped early, for the approver: N reasons`, and the fold summary reads `N reasons it stopped early`. The wording is consistent, and it answers the intent's open question sensibly: one line for one reason, a fold for more.
- **Reach and phone width:** in the 390px screenshot, card 006 shows its `3 problems` fold as a full-width row below the card, with no overflow. `overflow-wrap: anywhere` on the list handles long messages.
- **Not seen:** neither screenshot shows the stopped-early card or the long-problem card, because they fall below the visible area in the fixture. I judged them from the code, which draws them as described. The fixture for 014 is in the change, so a later look at a full-page shot would confirm the visual.
- **Minor:** a problem fold on a card outside Needs you (such as the stopped-early fold on a Building card) has no marker besides its text. That is intended here, but it is only a disclosure triangle, so it is easy to miss.
- **Done well:** each message is folded away but kept whole. Long code spans in a problem are cut to their first words, with the full command in the span's `title`. State is said in words, not by colour alone.
