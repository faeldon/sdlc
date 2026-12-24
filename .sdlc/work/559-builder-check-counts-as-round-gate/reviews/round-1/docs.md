VERDICT: PASS

- NIT: docs/REFERENCE.md:2551: the added sentence runs past the other lines' wrap width in a re-wrapped paragraph. {docs S low}
- NIT: plugins/factory/README.md:371 and agents/builder.md:262: the new text leaves one long line in each re-wrapped paragraph. {docs S low}
- NIT: plugins/factory/README.md:1145: the record-shape listing for `build/round-<N>.gate.md` doesn't mention the `From: check` attempt line. The line is described in the gate section, so a reader isn't misled. {docs S low}

## Notes

I found no CHANGE and no PREEXISTING item.

Done well:
- Every doc that said `check` records nothing or never stands in for the gate was updated, and I found none left stale. That covers the README's "Agents leave the whole suite to the gate" bullet, its module list, `cmd_check()`'s docstring, and `builder.md`.
- `builder.md` tells the builder to run `check` last, and says that any later edit, even to `plan.md`, `notes.md` or `checks.md`, or staging a file voids it. The README and REFERENCE give the same rule.
- REFERENCE.md's `round_check` paragraph and its retrospective gate-figures paragraph (`from_check`, in neither `seconds` nor `wait`) match the code in `retro.py` and `run_records.py`.
- The ledger-row comment in `run_records.py` is accurate.

Docs I read:
- `AGENTS.md`
- `docs/REFERENCE.md` (the diff hunks)
- `docs/CONTRIBUTING.md` (grep of its gate and check mentions)
- `plugins/factory/README.md`
- `plugins/factory/agents/builder.md`
- `cmd_check()`'s docstring and the `From: check` writer in `factory.py`
- the change's `intent.md`

I ran no commands beyond reading and grepping. I did not read `spec.md` or `plan.md`, so I checked the doc claims against the diff and `factory.py` rather than against the spec's requirement numbers. `README.md` and `docs/CONTRIBUTING.md` needed no change: they don't describe `factory.py check` or the gate record's shape. I did not trace every `check`/`snapshot` edge case the README lists, such as the `build/` and `runs/` exemption or the new `[commands] check` voiding, against `take_check()`. The tests in `tests/test_factory_gate.py` would settle that.
