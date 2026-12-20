VERDICT: PASS

I read the diff, the tests and the round-1 gate record. The gate passed. I ran no tests myself.

Intent has no `spec.md`, because this is Tier 1. I checked each Outcome item against the code.

- **`$'…'` quoting:** `_split()` and `_still_open()` now share a `$` quote state. Inside it, `\` escapes the next character and only `'` closes it, as `_quoted_words()` does. `$'` inside `"…"` or after a `\` opens nothing, because the `\` and `"` branches come first. A `$(` check still runs before it.
- **Line breaks:** `_lines()` splits at `\r\n`, `\r` and `\n` only. It replaces `splitlines()` where calls are written and read: `_indented`, `read_evidence_record`, `record_runs`, `cited_commands`, the output tail, the printed-line set and the run counter. Text with none of the extra break characters splits exactly as before. Keeping `\r` as a break is sensible, since a text-mode read turns a lone `\r` into `\n` anyway, and the hash vouch check depends on that.
- **Tests:** the builder's report says the new tests failed before the fix. They also check that both existing evidence fixtures read unchanged.
- **`gate_jobs`:** the parameter is gone from all six slot functions, `machine_of`, `_take_place` and their callers. The copies in `factory_records.py` and the `machine` dict in `sdlc.py` match. The only `gate_jobs` left in code is the `REMOVED_KEYS` and `FACTORY_KEYS` warning entries and the tests that check them, which the intent says to keep.

## Notes

- NIT: plugins/factory/scripts/evidence.py:730: `call["output"].splitlines()` still breaks recorded output at U+2028 and similar characters, so it is the one `splitlines()` left that the other readers don't share. It only picks the last non-empty output line, so it is harmless, but `_lines()` would make it consistent. {robustness S low}
- NIT: plugins/factory/README.md:348, plugins/factory/MACHINE.md:45: both still mention `gate_jobs`. Docs accuracy is the docs reviewer's call, so I only point at them. {docs S low}
- Done well: the new quote state reuses the key's existing ANSI-C rule instead of adding a second one. `_lines()` keeps byte-identical behaviour for records written before this change. The tests that passed a turn count were rewritten to the one-turn pool, not dropped, so they still prove the same things.
- Ran: none beyond reading `build/round-1.gate.md`, which is `GATE: PASS` (`./check.sh --round`, exit 0).
