VERDICT: PASS

The round-1 CHANGE is done. The `[[release.unit]]` sample now follows `due_after_days` and ends the `[release]` sample, just before `[retro]`. The two test findings concern tests, not docs, so I didn't judge them.

## Notes
- NIT: docs/REFERENCE.md:1541-1543: The shim paragraph's new text runs into "A path kept for good…" on the same line. Start that sentence on a new line, or start a new paragraph. {docs S low}

What is done well: the `[[release.unit]]` sample now reads correctly in TOML. Each key carries a comment saying what it does and what it inherits.

Read:
- `docs/REFERENCE.md`, the `[release]` sample and the shim paragraph.
- `tests/test_release_units.py`, by grep only.

I ran no gate or test. My first shell call exited 75 because the machine's slots stayed short, and the retry ran.
