VERDICT: PASS

## Notes

No changes and no nits this round.

**Kept changes.** The rework made all nine.
- **Mix note with no shared class:** `_mix_notes()` now gives `mix` as None. Case (e) asserts that value, the new wording and the kept shares.
- **Wait and use sub-lines:** the text test now asserts both, plus "CPU s per run". The round 1 test findings on `tests/test_retro.py:7197` and `scripts/retro.py:2813` are both covered.
- **Cores and memory values:** `test_machine_facts_never_raises` asserts 12 cores and 16 GB from stubbed readings, and on Windows that the real reading gives at least 1 GB.
- **No-subprocess assertion:** the stubs now record their calls, so it can fail.
- **Hash input:** it is pinned to the SHA-256 of `cores=8 mem=16 arch=arm64`.
- **One-group guard:** case (f) fails if the guard is removed, and case (g) fails if its `and` becomes `or`.
- **Docs:** both `docs/REFERENCE.md` edits are in.

**Earlier nits.** All are done.
- The `Sdlc-Coverage` trailer line is now asserted to carry ` machine=partial`.
- Case (b) renders the wording that names each class's own move.
- The `tests/test_retro.py:7178` nit no longer holds. Case (e) has a class in only one window, listed in the shares with no move, and an unknown group left out of `classes`.

**Directions R1 and R2.** `decisions.md` D1 answers them "follow R2 over R1", which its option text defines as the spec's class, without CPU model or OS name. I treat that as settled and ask for nothing to be undone.

**Windows, not verified.** From my memory of CPython 3.11, the first `platform.machine()` call on Windows can run `cmd /c ver`. That would go against R5's "no subprocess" and could fail the new assertion there. 3.12 asks WMI first, so I don't expect it on the current CI runner. I couldn't check this on this machine, and it isn't raised as a finding.

**Acceptance check (`checks.md`, "The machine line is documented").** I did not run it. By reading it, I expect it to pass on this build, fail without the documentation and leave the tree unchanged.

**Gate.** `build/round-2.gate.md` records PASS, exit 0 (`./round-check.sh`, `Scope: round`, 829.8 s). Its saved tail holds only plugin validation output, so there is no pytest count in the record.

**My run.** 5 passed:

`uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py::test_machine_facts_never_raises tests/test_metrics.py::test_a_machine_class_is_stable_and_ignores_small_memory_differences tests/test_retro.py::test_a_trend_from_the_machine_mix_is_named tests/test_retro.py::test_the_speed_text_names_classes_and_the_mix tests/test_archive.py::test_a_machine_reading_that_fails_leaves_every_other_line`
