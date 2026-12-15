VERDICT: PASS

The diff only changes factory internals and tests. It doesn't change any command, flag, key, path, default or behaviour that a named doc describes. I grepped the four docs and the factory README for `git_memo` and "memo". The only hits were about memory pressure, which this change doesn't touch.

## Notes
- NIT: AGENTS.md:~300: it says 385's memo is opened by `main()`, and now every `cmd_*` also opens it through `memo_call`. AGENTS.md never mentions the memo, so nothing there is false. A one-line pointer to the `memo_call` docstring would be optional. {docs S low}
- Done well: the new behaviour is documented in docstrings (`memo_call`, `_memo_commands`, `_main_thread`), and `tests/test_git_reads.py` pins the invariant that every command function carries the wrapper.
- Docs read: AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md and plugins/factory/README.md, all by grep for the memo. I also read `intent.md` and the factory.py diff, filtered to its `def`/memo lines rather than line by line.
