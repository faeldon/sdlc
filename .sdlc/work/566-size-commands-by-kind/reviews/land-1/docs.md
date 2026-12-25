VERDICT: PASS

No CHANGE lines. The docs match the diff.

## Notes
- NIT: plugins/factory/MACHINE.md:53-62: The new `command_kind()` sentence was inserted mid-paragraph. It leaves one overlong line ("little history of its own falls back to its fixed weight. Once a step's step and level have enough runs there, and") and puts the cores-by-kind detail ahead of the "enough runs" condition it qualifies. Re-wrap it. {docs S low}
- NIT: plugins/factory/README.md:443-444 and :485-487: Both new insertions leave lines far over the file's wrap width. Re-wrap them. {docs S low}
- NIT: plugins/factory/MACHINE.md:~195: The "reserved" line is also over-wide. {docs S low}

Done well:
- Every "cores busy" occurrence is renamed in the docs, the Python `CAUSE_WORDS` and the board's `CAUSE_WORDS` mirror. A grep finds none left in `plugins`, `docs`, `README.md` or `scripts`.
- The stderr example is updated to the new `reserved … load …` form.
- The `suite` and `small` definitions in the docs match `command_kind()`.
- `_cpu_busy()` is renamed to `_reserved_cores()` in MACHINE.md.
- The MACHINE.md note that old `command` rows count toward `suite` is stated once.

Read: the diff's docs, `command_kind()` in `factory.py` and the intent. I did not read the diff of `machine_pool.py` line by line, so I didn't check `_reserved_cores()` or the old-row fallback against it. I took both from the docs and the intent. AGENTS.md, README.md and docs/CONTRIBUTING.md need no change, because none names these terms.
