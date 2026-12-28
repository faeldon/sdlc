VERDICT: PASS

The kept change is settled and the rework handled it. I'm not raising it again.

The Machine-strip description at `docs/REFERENCE.md:2033` now reads "kind and step, which wait it is and how long it has waited…". The shorthand example `1. 003 gate · memory pressure · waited 2m` is still there. The finding allowed leaving it, so it isn't a CHANGE.

## Notes
- **Screenshots read:** I read `index-1280x800.png`. In it the Gate queue shows "no step waits for a slot", so it shows the empty state in words and not a blank region. The Machine strip, the Waiting on others row and the cards all render cleanly.
- **Screenshot not read:** I didn't open the 390x844 one.
- **Code read:** `scripts/board.html`, the `gateQueue()` function at lines ~1558–1575.
- **Waiting row, which the screenshots can't show:** I judged it from the code. Each row gives place, change number, kind and step, then the plain-words wait (`g.said`, with `CAUSE_WORDS` and an "unknown" word as fallbacks), then "waited <duration>". The slots, level, why it is urgent, dependents, folder and full wait go in the row's hover title. A row can't render blank. Place and wait are plain text, so they reach keyboard and screen-reader users. The strip is a `role="region"` labelled "Machine".
- **Smaller finding:** the details sit only in a `title` tooltip, which touch and keyboard users don't get. They are secondary to the visible line, so this isn't blocking.
- **Done well:** the row now names which wait it is, in words, with the step beside the kind. A person can see why a change is stuck without hovering.
