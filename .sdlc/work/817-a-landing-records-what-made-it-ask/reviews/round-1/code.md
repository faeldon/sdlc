VERDICT: PASS

## Notes

Nothing blocks this round. I read all 16 requirements against the code, and each one has code and a test that breaks without it. R16 has no suite test, but its `checks.md` check *The field is documented* covers it. I read that check and did not run it. The two open defaults, D1 (the bounds at 267 and 187) and D2 (no `cases` kind in a host's `raised`), are reasonable. The person can overrule either.

- NIT: plugins/factory/scripts/train.py:850: `--signals` given without `--begin` is silently ignored. `--way` in the same situation is refused ("--way goes with --begin alone"), so a mistyped call gets no warning. Refusing it the same way would match. {robustness S med}
- NIT: scripts/retro.py:4568: when kinds were raised but no kind or pair clears anything, the line says `removed in turn, clearing nothing`. R10's format never names that wording, and no test renders it. One assertion in `test_the_landing_signals_line_says_when_none_were_raised` would pin it. {tests S low}
- NIT: plugins/factory/scripts/train.py:1251: `begin_signals()` by `person` takes `kinds` from whatever question last asked the change. If a later question about a clear batch wrote nothing, the entry could be older than the yes being given. `checks_unshown()` has the same weakness today, so this is within the spec, but it is worth knowing when reading the new figures. {robustness M low}

What is done well:
- `_signals_set()` keeps `signals=` in front of `gate=` however the relanded commit's line is written. It also swaps the fixed reason paragraph, and the test with the reason paragraph shows the full rebuilt message.
- The R14 reference (`_as_the_base_reads()`) reads the old way inside the test itself. It compares whole entries with and without the host's probe, so a cut that changed any signal would show.
- `_signals()` counts over the same factory landings as `_gated()`. A line from before this change is unrecorded, never `none`, as R9 requires.

What I checked and ran:
- I read the round's gate record (`round-1.gate.md`: PASS, `Scope: round`), the spec, the decisions, the builder's report, and the whole diff.
- I searched that nothing `train --begin` calls reads a ready entry's `paths` or `overlaps` (`_persons_impacts`, `_bring_up_behind`, `checks_unshown`, `_member_entry`). The only callers that read them, `nearly_ready` and the marshal's list, call `ready()` with the default, which still gives both keys.
- I checked that a joined change's entry carries `by: auto`, so R5's `none` rule applies to it.
- I ran `uv run --group dev pytest -q -p no:xdist tests/test_retro.py -k "clearing or landing_signals_line" tests/test_metrics.py::test_landed_signals_reads_what_a_landing_recorded`: 5 passed. The `-k` filter probably also deselected the named metrics test, so I take only the retro clearing and line tests as run.
