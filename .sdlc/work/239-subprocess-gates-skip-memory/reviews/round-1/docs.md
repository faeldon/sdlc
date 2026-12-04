VERDICT: PASS

Nothing in the docs is false after this diff, and the one thing a contributor needs to know is already added.

## Notes
- The `docs/CONTRIBUTING.md` edit (lines 84–90) covers the new `SDLC_NO_MEMORY_READING=1` switch. It says that `conftest.py` sets it for every test not marked `real_memory`, that it also reaches child-process gates, and that a real gate never has it set.
- `docs/REFERENCE.md` (lines 246–249 and 853–854) and `plugins/factory/README.md` (line 209) describe the wait for memory pressure from a host's side. That behaviour is unchanged, and the variable is not a host setting. The variable belongs only in the contributor doc, so REFERENCE and the README need no edit.
- `AGENTS.md` doesn't mention the memory fixture, so no pointer is needed.
- Docs read: AGENTS.md, README.md, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and the factory README. I also read the full diff and `intent.md`. I ran no commands beyond `git` and `grep`.
