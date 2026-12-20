VERDICT: PASS

No required changes.

## Notes
- **What I read:** both screenshots (1280 and 390), `orienting.md` in full, `intent.md`, and the panel's CSS and `instructionsBand()` in `scripts/board.html`.
- **What I didn't read:** the other changed files, the spec, the gate record and `decisions.md`.
- **The panel isn't in the screenshots.** The fixture has no open instructions, so `#instructions` stays hidden. I judged it from the code instead.
  - Each row is a native `details`/`summary`, so it opens by keyboard and has a name.
  - The summary shows id, rank, then the name, or the words when there's no name.
  - Opened, a row shows the words, what it names, any until/points/stale lines, and the how-to-check words.
  - The summary is one line with an ellipsis, so a long name or long words are cut on a phone, but opening the row shows them in full.
  - The panel has a `role="region"` with the label "Focus priorities", and its heading carries the open count.
  - An empty list hides the panel, so there's no blank region. The screenshots confirm the layout above and below it is unaffected at both widths.
- **The update follows R1–R4 as the person worded them** (read in `orienting.md`).
  - Three bold capitalised parts are separated by `---`, with no checkboxes.
  - Focus priorities is one line per ranked instruction, with a count or a description.
  - Counts-read and read-elsewhere sit in one small line.
  - Where things stand has two top-level bold bullets, In progress and Blocked, with nested items and no blank line between them. Landing goes under In progress, and needs-you or stalled goes under Blocked, with the blocker said first.
  - Next for you is numbered, with 2.1 sub-steps, each leading with code and then a few words of why.
  - The nothing-changed one-liner is there.
  - The example is labelled as one possible rendering.
- **Smaller finding:** the example's `**010** (S2): gate green…` doesn't show the "what it waits on" wording for a blocked item beyond "needs you: …". That's fine as an example.
- **Done well:**
  - The panel is coloured apart from the Machine strip.
  - It uses the page's existing colour variables.
  - A line with no name falls back to the person's words, so old instructions still read.
