
Resolved from the code:
- The builder's model before the builder ends: `runs/session-start.jsonl` gets a builder row as each session starts, with `model`, `effort` and `role` (`factory.py`, `record_session_start()` and its callers near lines 10731 and 12537). So the card shows the model from the builder's start, not only once it ends. Before the first builder session it reads `–`, since `models_at` exists only in `start`'s output and nothing records it (R16). Strike R16's first source if you'd rather keep strictly to `costs.jsonl`.
- Where `opened` comes from: `new` writes `opened:` in `OPENED_FORMAT` (`sdlc.py`, `_with_opened()`), and `closing.py`'s `opened_at()` already reads it. It moves to `sdlc.py` so the board and close share one reader. This touches a `[review] sensitive` path, so the change gets the deep review.
- Where a hold's `SINCE:` comes from: `holding.py` writes `SINCE:` in the same stamp form `factory_records.SINCE_RE` already matches, so the new reader reuses that pinned regex.
- Whether the queue ticket's `weight` reaches the board: `sdlc.gate_queue()` already returns it, and only `_mark_machine_waits()` drops it.
- Which tests pin the old words, beyond those the seeds name:
  - `test_the_strip_says_cpu_only_when_read` (the sentence and `aria-hidden`);
  - `test_the_machine_doc_quotes_what_the_code_prints` (MACHINE.md's strip line);
  - the `#totals` and Copy assertions in `test_board_browser.py`;
  - the page-word check for `estimate`.
- Which docs change: MACHINE.md's strip section quotes the strip, so it changes too (R30), beside REFERENCE.md and FEATURES.md.

Left for you:
- **One change or a split?** The requirements are grouped A to E by seed:
  - **One change:** one long review, but the SVG builder (R14), the node harness change and the fixture are each written once.
  - **Split off E (the drawer, R25 to R28):** E needs only R14's builder, so it could land after A and B.
  - **Split off D (depth, R23 and R24):** D builds on R18's basis title, so it would follow C.

  Either split leaves the rest whole.
- **What the Stalled header link points to.** It now goes to the one band (`#col-needs-you`), as the seed says. A `#stalled` anchor inside the gallery would land on the first Stalled card instead, but it is a second id to keep in step. I kept the seed's version.

Nits: 2026-12-19-4 (`fable_recorded()` and `run_first()`, `plugins/factory/scripts/factory.py`), cost S, was offered and left out. This design doesn't edit `factory.py`, and the nit isn't about the board. No nit is taken in, so the spec has no `Nits taken in:` line.
