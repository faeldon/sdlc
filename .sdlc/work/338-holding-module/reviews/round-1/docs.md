VERDICT: PASS

No doc says something false after this diff, and none needs a new line.

## Notes
- NIT: docs/CONTRIBUTING.md:233: The file map lists `landing.py` but not `parking.py` or the new `holding.py`. It is the same gap as before this change, and the README and AGENTS.md cover the module. {docs S low}
- Done well: `holding.py`'s docstring holds the hold's rules and the line between it and `factory.py`. AGENTS.md and the factory README only point to it, and the AGENTS.md pointer is worded like the `parking.py` one next to it.
- Read: AGENTS.md (diff and the surrounding factory paragraph), the factory README diff, `holding.py`'s docstring, the CONTRIBUTING.md file map and its factory section, and grep results over README.md and docs/REFERENCE.md.
- Checked: README.md and docs/REFERENCE.md don't cite any moved function or path.
- Not checked: whether `tests/test_modules.py` or the gate pass. The gate is the script's.
