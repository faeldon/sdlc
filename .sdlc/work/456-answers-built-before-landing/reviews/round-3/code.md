VERDICT: PASS

I found no Critical or Required findings. Round 3 built the two requirements the person added, and both are done. I ran the R28 test, the R27 test and the core-copy test by name, and all three passed.

## Notes
- R27 (D8): `land_batch()` in `autopilot.py` holds a change with an `unbuilt` signal, and the reason line reads as the spec words it. The R27 test checks the reason, that the held change stays out of `train --begin`, and that the rest of the batch lands.
- R28 (D9): `built_after_raise()` counts a `- BUILT: D<n>` line only when it is unfenced and comes after the unfenced raising line. The raising line must be of the same kind as the ledger line, and its text, with any `(supersedes …)` prefix removed, must equal the ledger's question or begin it. Core's copy in `factory_records.py` is pinned to the factory's by `test_core_reads_unbuilt_answers_as_the_factory_does`.
- What was done well: the round fixed the real gap between R1 and R2 as the person decided. The test's first fixture was wrong, and the builder said so and corrected it.
- I read `build/round-3.gate.md`. The gate's validation passed; its last lines are the plugin validator's output. I ran no gate myself.
- NIT: `.sdlc/work/456-answers-built-before-landing/decisions.md`: D1 widens R2 by counting vouched `answered` records as built, besides the directed records the spec names. It is recorded as an open default, and I judge it reasonable. The person should tick it before landing. {docs S low}
- NIT: `plugins/factory/scripts/factory.py:4176`: the docstring says only a `done` patch round's report builds an answer, as R15 says, but the spec's R1 and Design text say "any patch report". The builder's D3 finding already notes this. A spec wording fix would remove the contradiction. {docs S low}
- The `unbuilt_answers()` docstring at `factory.py:4198` now covers the R28 rule.
