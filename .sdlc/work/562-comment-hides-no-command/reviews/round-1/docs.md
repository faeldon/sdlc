VERDICT: PASS

No doc says something the diff made false. Nothing the diff adds needs a new line in a doc a reader would check. Comment handling is an internal rule of `read_only_command()`/`_simple_commands()`, and both docstrings now state it. The docs I read only say that checks run when every command is on the read-only list. That still holds.

## Notes
- NIT: plugins/factory/scripts/landing.py:`_simple_commands` docstring: it says a comment starts after a space, tab, newline or separator, and the code's set is `" \t\n;|&"`. They agree. {docs S low}
- Done well: both docstrings state the new rule and why, with the change number.
- Read: AGENTS.md, `docs/REFERENCE.md`, README.md, `docs/CONTRIBUTING.md`. I grepped them, `plugins/factory/README.md` and `docs/FEATURES.md` for `read-only list`, `_simple_commands` and `read_only_command`. I also read `intent.md` and the diff to `landing.py`. I did not read the `tests/test_train.py` diff.
