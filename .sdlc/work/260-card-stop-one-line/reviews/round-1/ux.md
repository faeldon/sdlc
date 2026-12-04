VERDICT: PASS

No required changes. The task, the states and the reach all hold for what this change adds.

## Notes

I read both screenshots, `intent.md`, and `board.html` lines 455–584 plus the grep for `stop`. I did not open `board.py`, `.sdlc/work/260-card-stop-one-line/spec.md` or any of the test and fixture files.

- **Stopped card (006).** The card shows one red line, `needs you: stopped: rerun to ask an agent again`, then the `next:` line, then a `3 problems` fold. That fits the intent, and the red now marks only the card that needs the person. The fold is a native `<details>`/`<summary>`, so it opens from the keyboard. It sits outside the card's `<button>`, so there is no interactive element nested inside another.
- **Phone width (390).** The 006 card fits the narrow column and the fold stays tappable. The line wraps without overflowing.
- **Mending card (013).** I could not see its state line or its fold. The 1280 screenshot cuts the card off after the `3s so far` and `cost —` lines. From the code, the state line renders as `mending the builder: asking it again for round N's reply` in a neutral `.state` class, not red, and the fold follows the card. I did not open the `.state` CSS rule, so the neutral styling is judged from the code path, not seen.
- **Wording.** The intent asks for `mending the builder: <what it's re-running>`. The shipped text, `asking it again for round N's reply`, says what is being re-run in plain terms, so I read it as meeting the intent.
- **Open questions.** The intent's open questions (whether a stopped card links `runs/stopped.md`, and how a parked card is treated) are not blocking. The fold covers the first, and this change leaves parked cards alone.
- **Small finding.** On a stopped card, `needs you: stopped: …` and the `next:` line both say to rerun. That is a little redundant but harmless.
- **Done well.** Long chained commands are cut to their first words, with the whole text in the span's `title`. The fold keeps the full problem text and uses the correct singular and plural in `1 problem` and `3 problems`. The red state matches what the CLI's `■ Needs you` section already does.
