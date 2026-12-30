VERDICT: PASS

- NIT: docs/REFERENCE.md:3861: the line "each with its count, and the report names them after the ready wait's. A row of `runs/machine-waits.jsonl`…" runs far past the file's wrap width. Re-wrap it. {docs S low}
- NIT: docs/REFERENCE.md:3855: "A change built by hand, one with no events…" also runs past the wrap width after the edit. Re-wrap it with the same fix. {docs S low}

## Notes
- Done well: REFERENCE.md's *Metrics* now says what `idle_hold` and `idle_stall` read, in what order they claim minutes (hold before stall, so older causes keep theirs), and that a stall can't say why. It keeps the rule that a `Close` commit without the new fields is unsplit, never 0. The factory README adds a short pointer for the new rows it reads. It doesn't repeat the REFERENCE text.
- I read the diff of `docs/REFERENCE.md`, `plugins/factory/README.md` and `scripts/run_records.py`, and `intent.md`. I grepped the docs for other places that list the idle causes (`idle_pool`, `idle_memory`, `idle_rest`). The only hits were REFERENCE.md's *Metrics* and the factory README at line 818, which is a prefix list that needs no change.
- The prompt named AGENTS.md, README.md and CONTRIBUTING.md. None of them mentions the idle causes, so nothing in them went false.
- I didn't read the full code diff. I took the threshold ("longer than ten minutes") and the `status` and board wording from the REFERENCE text. I didn't check them against the code.
