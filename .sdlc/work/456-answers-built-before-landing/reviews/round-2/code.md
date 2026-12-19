VERDICT: PASS

The change kept last round is done. `test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself` now exists in `tests/test_land.py`. It reaches the first bullet of `unbuilt_signals()`: an unbuilt answer is a signal, and a later round's `BUILT` line clears it. It also reaches the fourth: a patch round that stopped is a signal. `test_land_check_signals_or_excludes_a_kept_change` covers the second bullet. `test_a_carried_fix_is_offered_as_a_patch` covers the third. I ran the unbuilt and kept-change tests by name in the foreground. All three passed.

## Notes
- NIT: `.sdlc/work/456-answers-built-before-landing/decisions.md`: D1 widens R2 by counting vouched `answered` records as built, besides the directed records the spec names. It is recorded as an open default, and I judge it reasonable. The person should tick it before landing. {docs S low}
- NIT: `plugins/factory/scripts/factory.py:4176`: the docstring says only a `done` patch round's report builds an answer, as R15 says, but the spec's R1 and Design text say "any patch report". The builder's D3 finding already notes this. A spec wording fix would remove the contradiction. {docs S low}
- Done well: the stopped-round signal is tested through the real `land-check` path, with only `vouched` stubbed. The wording of each signal is pinned exactly.
- Run: `uv run --group dev pytest -q tests/test_land.py -k "unbuilt or kept_change"` with `SDLC_CPUS=2`. I did not run the gate.
