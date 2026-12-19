---
id: 455
slug: board-reads-at-a-glance
tier: 2
impact: minor
stage: shipped
created: 2026-12-19
opened: 2026-12-19T01:58Z
updated: 2026-12-19
shipped: 2026-12-19
idea: [2026-12-19-5, 2026-12-19-6, 2026-12-19-9, 2026-12-19-10, 2026-12-19-11]
depends_on:
serves: [O6]
origin: self
---

# 455 — The board reads at a glance

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

The board (`scripts/board.html`, served by `scripts/board.py`) is where the person sees what the
factory needs from them, and a review of its screenshots on 2026-12-19 found it explains itself in
sentences where a glance should do. The five seeds this change takes each fix one part:

- **The header and Machine strip (2026-12-19-5).** The Seeds button counts nits an open change
  already takes in and ideas still waiting on an `After:` seed, because `register()` sums
  `next_up()`'s theme counts. The subtitle repeats the base branch. The Machine strip is a
  sentence about the pool, "N of M slots in use" and a fit/weight split, where a CPU reading, a
  memory word and a legend of what holds the slots would say it at a glance; its meter is
  `aria-hidden` because the sentence named it. Gate queue rows show the change's folder name,
  which `overflow-wrap: anywhere` breaks mid-word, and Waiting on others rows don't say how long
  each has waited (a hold's `SINCE:` and a change's `opened:` stamp never reach the card).
- **The attention band and card colour (2026-12-19-6).** Needs you and Stalled sit as two
  columns, 3fr to 1fr, each saying "nothing waiting here" when empty, so an empty band still takes
  a strip of the page. A card's state is told by a fill in one column (`--ready-bg`), a stripe in
  others, and nothing on an owed deploy. An empty column is a sentence. The page has no SVG and
  `h()` builds HTML elements only, so no icon can be drawn without one.
- **The card body (2026-12-19-9).** A factory card's meta line lists the tier and documents, a
  progress track and a row of round chips say the same rounds twice, a decision pill repeats what
  the column already says, the machine wait is a box, "touched" and "API-equivalent" need
  explaining, and size, review depth and the builder's model aren't shown at all.
- **Typical step times (2026-12-19-10).** `typical_times()` keys its medians by step and tier
  only, so a light run and a full one share one median, too long for the first and too short for
  the second, though `runs/step.md` already records each run's `DEPTH:`.
- **The register drawer (2026-12-19-11).** `seedRow()` prints a bug, an idea and a nit alike, with
  a small grey kind pill; commands aren't marked as commands; the Copy button writes its feedback
  into its own text, so it can't hold an icon; theme headings don't say how many seeds they show;
  and waiting bug rows carry no severity, since `_next_themes()` in `scripts/sdlc.py` leaves it out.

Each seed's entry, in this change's folder, holds the detail: the exact words, colours, icons,
fields and the tests whose pinned words change.

## Outcome

The board as the design canvas "Board redesign from the review" shows it, item by item as the five
entries describe:

- The Seeds button counts only seeds no change works on that can start now (a count `next_up()`
  returns beside `themes`); the subtitle reads only the open count.
- The Machine strip shows "cpu L/C" and "mem ok|pressure" beside its heading, a CPU-load bar and
  a legend of slot kinds in their meter colours under the meter, the meter aria-labelled, the
  reading's time and the fit/weight split on hover; gate queue rows are one line by change number;
  Waiting on others rows end with how long each has waited.
- One attention section, "Needs you N · Stalled N", one gallery, a slim muted line when empty;
  every card's state is a 3px left stripe (red, orange, blue, the gate teal-green in Landing),
  never a fill; an empty column shows a dashed-card icon built by a `createElementNS` builder that
  parses no markup.
- A factory card shows a size line of four icons (tier, requirements, depth, builder model), a foot
  "opened 3d · run 1h 12m · $2.04" (quiet only past `QUIET_HOURS`), one block of round rows with
  landing L rows and a "→ now:" line, a one-line machine wait, no decision pill, and an estimate
  "16s · ~14s typical" whose basis is on hover; the drawer gains a rounds table.
- The typical time uses a step/tier/depth median when that depth has 3 or more closed changes for
  the step, else step and tier, and the progress dict names the basis it used.
- Register rows lead with a tinted kind pill and icon (bug in rose with its severity, idea in
  violet, nit in slate-teal), commands in blue with a copy icon after each, feedback outside the
  icon, theme headings counting what the filter shows, and waiting bug rows carrying severity.
- The browser and unit tests that pin the old words are updated to the new ones, and REFERENCE.md's
  and FEATURES.md's board lines match the page.

## Adds or removes

It adds one count to `next_up()`'s output, severity on waiting rows, a hold's `SINCE:` and the
`opened:` stamp to what a card reads, the step record's depth to the history samples, an SVG
builder, and the icons and rows above. It removes more than it adds from the page: the pool
sentence, the slot count, the base branch in the subtitle, the second attention column, the empty
sentences, the fill colours, the decision pill, the progress track's second copy of the rounds,
"touched", and "API-equivalent". Nothing underneath would do instead: the data the page lacks
(the seed count without taken and waiting seeds, waited time, depth per sample) isn't read today.

## Affected

- **Area:** the board (page and server), and the read-only parts of `sdlc.py` it shares with
  `status`.
- **Files & components:** `scripts/board.html`, `scripts/board.py` (`register()`, `card_reading()`,
  `_progress()`, `_entry()`, `_mark_machine_waits()`, `history_samples()`, `typical_times()`),
  `scripts/sdlc.py` (`next_up()`, `_next_themes()`), `scripts/factory_records.py` (a pinned copy of
  `holding.py`'s `SINCE:` reading), `tests/test_board*.py`, `docs/REFERENCE.md`,
  `docs/FEATURES.md`.
- **Downstream:** the person reading the board; `status --json`'s `next_up`, which gains a field;
  nothing writes from it.
- **Contracts:** the board writes nothing and serves `127.0.0.1` alone; the page builds every node
  with `textContent`, never a string of HTML (the SVG builder too); the register is one `next_up()`
  call, never ranked again; `factory_records.py`'s copies of `factory.py`'s parsing stay pinned by
  `tests/test_modules.py`; `column()` and `needs_of()` decide a card's column, unchanged.

## Constraints

- `status` keeps listing every open entry in its Themes line, and the register drawer keeps every
  entry; only the Seeds button's count narrows.
- A closed change with no `DEPTH:` line counts toward the step-and-tier median only, never as
  light.
- Colours meet contrast in light and dark, and every icon has an aria-label; no emoji.
- No new command, config key or write.

## Open questions

- ~~Do the five seeds land as one change, or does the spec split the drawer (2026-12-19-11) or the
  depth split (2026-12-19-10) out if the spec grows past what one review reads well?~~ Resolved:
  one change; the spec groups its requirements A to E by seed, and the run's yes kept them whole.
- ~~The builder model on the card reads "–" until the builder runs, since `models_at` lives only in
  `start`'s output: is that enough, or should a card read the run's planned model from somewhere
  it is recorded?~~ Resolved: the spec's R16 reads it from `runs/session-start.jsonl`, written as the
  builder's session starts, and "–" before that.
