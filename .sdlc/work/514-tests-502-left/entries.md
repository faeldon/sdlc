# 514-tests-502-left — entries

## [2026-12-22-3] [idea] Run the board's outside-the-harness page-text tests under node with a fuller stand-in DOM

Left undone by 514-tests-502-left, carried forward when it landed: 11 board page-text tests are kept: outside the harness, and 4 rewritten ones keep a part outside the harness (the table above). They read `render()`, `poll()`, `say()`, `columnOrder()`, `trapTab()`, `paint()`, `show()` and the drawer's openers, which `_run_cards()` doesn't load. Running them needs a fuller stand-in DOM (`$`, `document`, `window`, `fetch`, `localStorage`), or `_drawer()` for `paint()` and `show()`. Carry it to a seed, or drop it.
See .sdlc/work/514-tests-502-left/notes.md in its commit.
Raised 2026-12-22.
