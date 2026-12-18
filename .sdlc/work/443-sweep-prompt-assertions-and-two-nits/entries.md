# 443-sweep-prompt-assertions-and-two-nits — entries

Retire 2026-12-17-7: taken in by 443-sweep-prompt-assertions-and-two-nits
Retire 2026-12-18-10: taken in by 443-sweep-prompt-assertions-and-two-nits

## [2026-12-18-13] [nit] Widen the exposed-guard scan to prompts held under other names

Left undone by 443-sweep-prompt-assertions-and-two-nits, filed as a nit when it landed: `test_no_prompt_assertion_guards_a_word_a_slug_can_hold` reads only a prompt a test names `prompt`, `prompts` or `told`. `seen` and `sent` also hold prompts in a few tests, but name other things in `test_machine.py` and `test_push.py`. Today no `seen`/`sent` prompt guard holds a word a slug could hold.
See .sdlc/work/443-sweep-prompt-assertions-and-two-nits/notes.md in its commit.

Theme: tests
Paths: tests/test_prompt_paths.py
Cost: S
Value: low
Raised by: 443-sweep-prompt-assertions-and-two-nits
