DECISION: READY

**Why:** The build does what the intent asks. A default the person answered the other way now counts as built only when the record shows a builder had the answer. The record can show that in three ways: a vouched directed or answered record, a done patch round that was sent the answer, or a restart record that names it. Kept defaults, blocking answers, looks and overturned calls keep today's rules. The restart record gains `ANSWER:` lines, and an older record without them still reads. The factory's copy and `sdlc`'s copy agree, and the parity tests cover both, with and without a ledger. All three round-1 reviewers returned PASS, the gate is green, and the only open findings are three low nits.

**Open items**
- None. The three nits (the `cmd_restart()` docstring wrap, the duplicated `changed_default()` test in `unbuilt_answers()`, and a long README sentence) are already recorded as minor in `findings.md`.

**Decisions to confirm**
- None. `decisions.md` has no open blocking decision and no open default.

**What the person should see at the landing**
- SHOWN: The R28 test and its line in the parity test changed on purpose. A builder's own default answered `by name` is now listed as unbuilt, which the intent's Approach names — it shows the rule now applies to the builder's own defaults.
- SHOWN: The board fixture's `_patched()` now names each answer its patch ask built — it keeps what the fixture means under the stricter rule.
- SHOWN: A restart record written before this change clears no changed default. A changed default answered at `stage: test` on such a change reads as not built, and the next patch round builds it. That is the intent's stated constraint.
- SHOWN: The code reviewer ran no tests. The behaviour reviewer ran 70 tests (all passed), but it didn't run the new tests against the old code. The builder reports each new test red before the fix, except the directed-record one, which passed before too, as intended.

**For the person at ship**
- Look first at `unbuilt_answers()` and `changed_default()` in `plugins/factory/scripts/factory.py`, then at `run_records.unbuilt()`.
- Then look at `cmd_restart()` and `restart_answers()`, which write and read the new `ANSWER:` lines.
- No published interface is touched. The restart record's format is internal to the factory.

- IMPACT: patch — a changed answer to an already-built default now triggers a patch round instead of reading as built. Nobody holding the previous release has to do anything differently.

- UNDONE: `built_after_raise()` (factory.py) and `_built_after_raise()` (run_records.py) now apply only to blocking lines, because a builder's changed default no longer clears on its own round's `BUILT` line (760) and a kept builder default never reached them. Their `(supersedes D<n>)` handling reads a default's raise, so it can no longer change an outcome. That parsing could be dropped from both copies in a change of its own. → seed: Drop the dead `(supersedes D<n>)` parsing from `built_after_raise()` and `_built_after_raise()`
