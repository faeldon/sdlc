# Notes

> What the build left for later.

## Left undone

- [x] `test_no_prompt_assertion_guards_a_word_a_slug_can_hold` reads only a prompt a test names → nit: 2026-12-18-13
  `prompt`, `prompts` or `told`. `seen` and `sent` also hold prompts in a few tests, but name other
  things in `test_machine.py` and `test_push.py`. Today no `seen`/`sent` prompt guard holds a word
  a slug could hold.
- [x] `test_land.py`'s own copy of `factory.py` (`factory_landing`) is out of `slug_holding()`'s → dropped: that prompt carries no path, so a slug can't reach it, and the guard can't go red from a slug today.
  reach. Its one guard a slug could hold, `moved` (a 40-hex commit id on a land-review prompt,
  which carries no path), is left as it is.
