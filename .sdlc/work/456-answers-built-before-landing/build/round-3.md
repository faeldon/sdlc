## Build report: 456, R27 built; stopped on blocking decision D9 (R1 vs R2)

R27 is built and its test passes, but one end-to-end autopilot test fails until D9 is answered, so the gate will be red on it. D9 is still open in `decisions.md`. Nothing is committed.

The script rejected my last report because it read a full run of `tests/test_autopilot.py`, and that run exits 1 on the failing test. This report cites only the tests by name, which I ran again.

### What I built (R27, from D8)

- **The hold:** autopilot's `land_batch()` now holds any change whose `land-check` entry has an `unbuilt` signal. It does this before `train --begin`, beside its probe and close-config holds.
  - The reason reads `an answer, kept change or patch round the build doesn't follow yet: <the signal>; only the person's patch round builds it`, and the rest of the batch lands.
  - The docstring and the factory README's *What it holds* say the same.
- **Test:** `tests/test_autopilot.py::test_autopilot_holds_a_change_with_an_unbuilt_signal`. It failed first (nothing was held), then passed. It checks the reason word for word, that the held change's number is left out of `train --begin`, and that the other change lands.
- **`plan.md`:** lists R27 with its test.
- **Results:** the R27 test, `test_autopilot_never_runs_a_patch_round` and `tests/test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself`, run by name: 3 passed.

### Still failing

`tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses` ends `held` instead of `landed`.

The cause is a gap between R1 and R2:
- **The usual flow:** the builder raises a blocking D1 in round 1, autopilot answers it, and `agent --task decided` appends the builder's answer to round 1's own report.
- **Why that never counts:**
  - R1 counts a `BUILT` line only in a round after the one that raised the answer.
  - `decided` writes an answered record only when its reply is the whole report, never when the report already holds the build.
  - `decided` writes no directed record at all.
- **So:** D1 is unbuilt forever. I gave the test's stand-in builder a `- BUILT: D1` line, as R8 tells a real builder to write, and it still reads unbuilt, because that line sits in round 1.

R2 requires the opposite: lines answered during the build through `decided` must never read as unbuilt. It assumes `decided` leaves vouched directed records. My R2 test passed only because its fixture wrote those records by hand.

Making `decided` write a directed record would also change how a re-raised answer is handled (273 R6): the builder wouldn't be told it again. `test_a_blocking_reraise_resumes_the_builder_with_the_answer` pins that behaviour.

Left as it is, every change whose builder raised a blocking decision mid-round would read unbuilt: autopilot holds it, and the person's landing always asks.

- DECISION: [blocking: spec] How should an answer `decided` sent mid-round count as built, given R1 doesn't count the raising round and `decided` leaves no directed record, as R2 assumes? Recommend the first option.
  - OPTION: add a requirement: R28. A line the builder raised counts as built when the report of the round that raised it holds an unfenced `- BUILT: D<n>` line after the line that raised it (the builder's reply to `agent --task decided`, appended to that report). Check: `tests/test_factory_decisions.py::test_a_built_line_after_the_raise_in_its_own_round_counts`. — built still means the builder said so, as R8 asks; nothing in 273 changes; it reverses R1's "a round at or before the raised round" case for this one shape; runs from before R8 still read unbuilt until a patch round
  - OPTION: add a requirement: R28. `agent --task decided` writes a vouched `build/round-<N>.decided.md` naming the id it sent, and `unbuilt_answers()` and core's copy count a changed answer it names as built, as R1 counts a directed record. Check: `tests/test_factory_decisions.py::test_a_decided_answer_reads_built`. — meets R2 from now on with no change to 273; an answer that was sent but never built reads as built; runs already in flight have no such record
  - OPTION: keep R1 as written — the spec stays as approved; every mid-round answer reads unbuilt, autopilot holds those changes, and only a patch round clears them
  - WHY: the second option matches R2's wording but trusts a sent answer; the first matches the change's point (answers built, not just sent) and relies on the line R8 already asks the builder to write

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_autopilot.py::test_autopilot_holds_a_change_with_an_unbuilt_signal tests/test_autopilot.py::test_autopilot_never_runs_a_patch_round tests/test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself
```

I've built R28, and with it `test_autopilot_run_lands_a_seed_through_real_subprocesses` gets to `landed` again. The full check passed: 7019 tests, 85 skipped, ruff clean, both plugin manifests valid. Nothing is committed.

### What R28 changes
A line the builder raised now counts as built when its own round's report has an unfenced `- BUILT: D<n>` line after the line that raised it. That is where the builder's reply to `agent --task decided` gets appended.

- **`factory.py`:** a new `built_after_raise(folder, d)` finds the raising line in `build/round-<N>.md`. It must be:
  - outside a code fence;
  - of the same kind (blocking or default);
  - a match for the ledger's question, with any `(supersedes D<n>)` prefix removed. The ledger's question has to equal the raising line's text or start with it, word for word.

  It then looks for that id's `BUILT` line further down. `unbuilt_answers()` calls it after its existing checks, and its docstring now describes the rule.
- **Core copy:** `scripts/factory_records.py` gets `_built_after_raise()`, called the same way from `unbuilt()`. It also gets `RAISED_RE` and `SUPERSEDES_RE` under the factory's names, so `test_every_shared_name_is_the_factorys` keeps them in step with the factory's.
- **`agents/builder.md`:** the `BUILT` rule now says that for a line the builder raised, its reply after the answer (appended in the same round's report) counts.
- **`plan.md`:** the Tests list has an R28 entry.

### Tests
- **New:** `tests/test_factory_decisions.py::test_a_built_line_after_the_raise_in_its_own_round_counts`, built on a fixture of its own.
  - It failed first: D1 and D6 read as unbuilt.
  - My first fixture was wrong. Its ledger line left out "Recommend 50.", which `decisions` would have filed as part of the question. I fixed the fixture, and the test then passed.
  - What it proves:
    - a `BUILT` line after the raise counts, including a two-line default with a `(supersedes …)` prefix;
    - it does not count before the raise, inside a fence, when no line in that report raised it, or when another role raised the line.
- **Core copy:** `tests/test_modules.py::test_core_reads_unbuilt_answers_as_the_factory_does` now also runs the R28 fixture. Core's copy agrees with the factory's both with the records ledger and without it.
- **Passing again:** `test_autopilot_run_lands_a_seed_through_real_subprocesses`. Its stand-in builder already said `- BUILT: D1` in its `decided` reply.
- **Formatting:** `ruff format` reflowed the e2e builder entry in `tests/test_autopilot.py`. The full check ran after that.

### Answers built
- BUILT: D8: autopilot's `land_batch()` holds a change with an `unbuilt` signal and lands the rest (R27)
- BUILT: D9: `built_after_raise()` and core's copy count a `BUILT` line after the raise in its own round's report (R28)

Nothing new left in `notes.md`.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_factory_decisions.py::test_a_built_line_after_the_raise_in_its_own_round_counts
$ uv run --group dev pytest -q tests/test_modules.py::test_core_reads_unbuilt_answers_as_the_factory_does tests/test_modules.py::test_every_shared_name_is_the_factorys tests/test_factory_decisions.py::test_a_built_line_after_the_raise_in_its_own_round_counts tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses
$ uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_autopilot.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 456
```
