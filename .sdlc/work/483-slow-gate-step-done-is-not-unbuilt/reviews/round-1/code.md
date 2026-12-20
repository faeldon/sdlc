VERDICT: PASS

I found nothing that needs rework. No requirement is missing from the code. The gate record (`build/round-1.gate.md`) is `GATE: PASS`.

## Notes
- **Correctness, requirement by requirement.**
  - `slow_gate_settled()` in `factory.py` skips a blocking `Before the slow gate:` line when its answer, version dropped, trimmed and lowercased, is `done` or `not needed`.
  - `unbuilt()` in `factory_records.py` applies the same rule.
  - An answer in the person's own words, or a plain blocking line answered `done`, still counts as changed.
  - The options are defined once in `BEFORE_BUILD_OPTIONS`, and `before_build_raises()` now builds its option list from that constant instead of repeating the words.
- **Tests.**
  - `test_a_slow_gate_step_answered_done_is_never_unbuilt` covers `done`, `Not needed @ v1`, the person's own words, and a plain blocking line answered `done`.
  - It also checks `ask --answered` gives `next=ship` once the changed lines are built.
  - `test_core_reads_a_slow_gate_step_as_the_factory_does` runs the same fixture through both copies, with and without the ledger. It also pins the prefix and the answer words by name.
  - Both tests would fail on the old code, because it listed D2 and D3 as changed. I did not run them, since the gate record already shows them green.
- **Contract.** The core copy is pinned to `factory.py`'s by `tests/test_modules.py`, and the change adds no command, key or record. The README sentence is in place.
- **Decision D1.** The case-insensitive, trimmed match is an open default. It agrees with the existing `BEFORE_BUILD_SETTLED_RE`, so I agree with it.
- **Done well.** The change is small and shares one options constant, so the two copies can't drift apart unnoticed.
- NIT: scripts/factory_records.py:1087: the `# fmt: skip` on a wrapped condition is a little awkward. Bind `settled_step = ...` on its own line to avoid it. {style S low}
- I ran no tests or commands beyond reading the diff, the gate record and `decisions.md`.
