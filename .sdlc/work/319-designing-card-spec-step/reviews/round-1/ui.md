VERDICT: PASS

## Notes

**Screenshots read:** `index-1280x800.png` and `index-390x844.png`.

- **What each shows:** the desktop shot shows both new states, card 015 (`now: spec`, `4s so far · running`) and card 016 (`waiting on you: spec draft`). The phone shot ends inside Needs you, above Designing, so it shows neither card. They reuse the existing track and meta rows, and the longest new chip is shorter than the card width on desktop, so I see no overflow risk. That is inferred, not seen.
- **Done well:** the new step looks like the rest of the board. It goes through `progressRow()` and the existing `.step.current` and `.step.paused` styles, with no new CSS, colour or class.
- **Readable without colour:** the two states differ in words (`now:` and `waiting on you:`) and in border style (solid and dashed), not only in blue and red. Both use theme tokens. Neither shot shows a dark theme.
- **Smaller finding:** on card 016 the line under the red chip reads `$0.80 API-equivalent · 7 min`. That is the existing cost line, but a quick reader could take "7 min" for how long the draft has been waiting.
- **Smaller finding:** card 016 says `waiting on you` but sits in Designing, and the header's "4 need you" appears not to count it. The intent asks for the card under Designing to say so, so I don't ask for a change.
- **Smaller finding:** cards 015 and 016 both end `next: /sdlc:spec`, including 015 while its spec-writer is still running. The chip and timer make the state clear, but the `next:` line doesn't tell the two apart.
