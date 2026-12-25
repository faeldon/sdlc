VERDICT: PASS

I found no Critical or Required problems in the rebased diff. I haven't run any tests myself. The gate record `build/land-1.gate.md` says PASS.

## Notes

- **Landing resolution:** it kept both sides of each conflict. `slot_free()` and the `bash` structure from 560 sit beside `command_kind()` and `size=command_kind(command)` from 566. A slot-free read skips the pool, so it is never sized. Every other Bash command is sized by its kind.
- **History keys:** `measured_cores()` reads only the rows of a command's own size, and a `suite` also reads the older untagged rows, as the intent requires. The trim in `_append_history()` keys on `(step, level, size)`, so untagged rows are kept apart from sized ones. A `small` command with no history falls back to the fixed weight.
- **Wording:** `CAUSE_WORDS["cpu"]` now reads `cores reserved`. The stderr line says "N of M reserved, load X", and `_cpu_busy()` became `_reserved_cores()` with the same max-of-load-and-reserved rule in the caller.
- NIT: plugins/factory/scripts/factory.py:~9355: `_pytest_suite()` treats a bare directory with no `/`, such as `pytest tests`, as no test path, so it counts as a suite. That errs conservative, and the docstring says so. {robustness S low}
- **Done well:** the classifier is pure and handles `eval`, redirects, `-n`, `--numprocesses` and option values. Unknown words err toward the conservative `suite` kind.
- **Not run:** I read the diff and `build/land-1.md` only. I ran no tests and no commands from `checks.md`.
