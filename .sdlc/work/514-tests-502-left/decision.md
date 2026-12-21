DECISION: READY

**Why:** The seed's preview now gets the same `sensitive` list as its question, the docs reviewer's session prompt is tested through `cmd_agent`, and the board rewrites are decided in a 58-row table. All four round-1 reviewers returned PASS and the gate is `GATE: PASS`. `scripts/board.html` has no diff, as the intent requires. Nothing suggests the spec was wrong. The only leftover is the unticked board-test item in `notes.md`.

**Open items:**
- None blocking.
- Code reviewer NIT: `factory.py:12263`, `sensitive: list[str] = ()` has a default that isn't a list. This is style only and low value.
- Test reviewer NIT: `tests/test_factory_docs.py:296`, the landing and reask cases stand in for `_task()` with a fixed head. The spec allows this.

**Decisions to confirm:** None. I found no `decisions.md` entries in the change folder.

- SHOWN: Of the 58 board page-text tests, 11 are kept as "outside the harness" and 4 rewritten ones keep such a part. They still read the page as text, so they can pass when the behaviour breaks. — this is the one deferred item, and the person should know the board page-text job is not fully finished.
- SHOWN: Reviewers expected both `checks.md` sections to exit 0, but none of them ran those sections. — this is an expectation, not a run.

**For the person at ship:**
- Start with `plugins/factory/scripts/factory.py`: `cmd_seed_start()` binds `sensitive = _sensitive(main, base)` once, and `seed_preview()` passes it on to `build_preview()`.
- Then look at the new tests in `tests/test_factory_seed.py` and `tests/test_factory_docs.py`.
- No published interface is touched. The intent names none as changed, and the board page is unchanged.

- IMPACT: none — only an internal preview argument and tests changed. Nothing a holder of the previous release receives is different, other than the seed preview now agreeing with its question.

- UNDONE: 11 board page-text tests are kept: outside the harness, and 4 rewritten ones keep a part outside the harness (the table above). They read `render()`, `poll()`, `say()`, `columnOrder()`, `trapTab()`, `paint()`, `show()` and the drawer's openers, which `_run_cards()` doesn't load. Running them needs a fuller stand-in DOM (`$`, `document`, `window`, `fetch`, `localStorage`), or `_drawer()` for `paint()` and `show()`. Carry it to a seed, or drop it. → seed: Run the board's outside-the-harness page-text tests under node with a fuller stand-in DOM
