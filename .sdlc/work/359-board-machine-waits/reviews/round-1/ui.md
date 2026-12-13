VERDICT: PASS

## Notes

I read `index-1280x800.png` and `index-390x844.png`. **Neither screenshot shows the change.** No card has a machine-wait line and there is no slots or queue strip above the columns, presumably because the served data had no waiting step or live hold. So the new lines are judged from `scripts/board.html` alone and have not been seen rendered. The person's look in the spec's Verification still needs to cover them at both widths and in dark mode.

Smaller findings:
- `scripts/board.html:750`: the band prints the reading's raw UTC stamp (`… at 2026-12-13T19:58:02Z`), while the header shows local time (`7:58:02 PM`). The autopilot band's "ended" line also prints a raw stamp, so this has a precedent. A local time would read more easily.
- `scripts/board.html:228`: `#gate-queue` is labelled "Gate queue" but can now hold only the slots and memory line, with nothing queued. A label such as "Machine and gate queue" would fit both cases.
- `scripts/board.html:739`: the card's wait line uses the same muted 12px style as the metadata around it, so "why is this stuck" doesn't stand out on a busy card. It is rightly not red, since it asks nothing of the person.
- `scripts/board.html:765`: each queue entry is now a long run of ` · ` parts, with the cause last. I expect it to wrap rather than overflow at 390px, but no screenshot shows it.

Done well:
- Both new lines reuse what the page already has (`.meta`, `.queue-strip`, `plural`, `dur`, `h()`). They add no colours or sizes, so both themes should follow from the existing tokens.
- The causes are written in words (`slots full`, `memory pressure`, `cause unknown`), so nothing depends on colour.
