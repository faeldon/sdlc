I've built change 294, and all 11 requirements now have a test. My own full-suite run didn't finish: I ran the gate's `check` in the foreground, it overran the 10-minute limit and moved to the background, and it was stopped at the background limit before printing anything. I haven't restarted it. Your gate run will be the first full-suite result. The named tests, the other test files that touch this code, and ruff across the whole repo all pass. Everything is uncommitted.

**`plan.md`:** written before any code: which files change, five slices, the test for each requirement, and rollback. The build followed it with no departures.

**Slices**
1. **What `status` knows about each seed (R1–R4).** `next_up()` in `scripts/sdlc.py` now returns `seeds`, keyed by register id. Each record gives:
   - the seed's state and the open change taking it;
   - each `After:` seed, with its id, title, whether it's still in the register, and the change that took it;
   - `depends_on`: those changes' numbers, sorted by value so 1000 comes after 999.

   A change at `stage: dropped` takes no `After:` seed. `status --json` adds `next_up.seeds`, and `items` is unchanged.
2. **`seed` reads it (R5–R7).** `factory.py seed` now outputs `depends_on` for the whole group, plus a warning when an `After:` seed is only tagged `[building]` with no change to name. One new function, `not_open()`, words every refusal, for both `seed` and `open-seed`. It says the seed waits on its `After:` seeds (naming each and the change that took it, or none), that an open change or a `[building]` tag already takes it, or that no entry has that id. The old "unknown, or an open change takes it" text is gone.
3. **`start` checks the wait and offers the hold alone (R8, R9).** A new `missing_waits()` makes `start` refuse a draft whose `depends_on:` leaves out one of those numbers. A Tier 2 with no spec draft, a `depends_on` wait and no nit in its group now gets the hold-only question:
   - Its answers are `yes, hold until <on> land / draft the spec now / edit the intent / change the tier`.
   - It has no plain `yes` and no "write this spec" clause.
   - `shown` records `"spec": null, "hold_only": true`.

   The no-spec refusal still applies whenever those three conditions don't all hold.
4. **`open-seed` on a hold-only seed (R10).** It opens the change as a Tier 2 at `stage: plan`, with the scaffold `spec.md` and the draft's `depends_on:`. It refuses if a spec draft appeared after `start` showed none. `hold`, then `start` on the new change, both work.
5. **Skills and docs (R11).**
   - Build skill: S1 names `depends_on`, S2 copies it onto the draft as given, and a Tier 2 that waits skips S3. It also describes `draft the spec now`, and says a hold-only seed runs `open-seed` and `hold` only.
   - Intent skill: Step 0 reads `next_up.seeds` from `status --json` when given register ids.
   - `docs/REFERENCE.md` and `plugins/factory/README.md` describe the same behaviour.

**Tests added**
- In `tests/test_next_up.py`:
  - R1 `test_a_seeds_standing_names_each_after_seed_and_its_change`
  - R2 `test_an_after_seed_held_only_by_a_dropped_change_still_waits`
  - R3 `test_an_opened_and_held_seed_is_building_not_waiting`
  - R4 `test_status_json_carries_each_seeds_standing`
- In `tests/test_factory_seed.py`:
  - R5 `test_seed_gives_the_after_seeds_changes_as_depends_on`
  - R6 `test_seed_refusals_say_why_a_seed_is_not_open`
  - R7 `test_open_seed_says_why_a_seed_is_no_longer_open`
  - R8 `test_seed_start_refuses_a_draft_that_drops_an_after_wait`
  - R9 `test_seed_start_offers_the_hold_alone_to_a_tier_2_with_no_spec`
  - R10 `test_a_held_seed_opens_at_plan_with_no_spec_and_holds`
  - R11 `test_build_and_intent_write_the_after_wait`

Before each fix, I saw them fail for the reason expected:
- R1–R4 failed on the missing `seeds` key.
- R6 and R7 failed with the old refusal text.
- R8 gave no refusal, and R9 was refused.
- R10's `open-seed` refused.

R5 wasn't selected in my first red run, and I didn't see it fail before its code went in. R11 checks prose I wrote before its test, so instead of watching it fail I confirmed its key phrases are absent on the base branch.

Existing tests updated: the refusal cases expect the new wording, `test_seed_start_writes_only_shown` includes `hold_only: false`, and `test_next_up_is_empty_without_registers` includes `"seeds": {}`.

**Test runs**
- `test_next_up.py`, `test_factory_seed.py` and `test_skills.py`: 616 passed.
- The board, autopilot, bugs, factory, prompts, modules, inbox and feature-map test files: 794 passed, 29 skipped.

Nothing was added to `notes.md`.

- DECISION: [default] A seed held only by a dropped change still reads as `building` itself, while seeds that come after it wait (the R2 refusal says "no change has taken it"). Going ahead with this unless told otherwise.
  - OPTION: keep it `building` — the list of what's being built is unchanged, as the spec's design says; the refusal's wording is slightly loose
  - OPTION: read it as `ready` — status would put it forward again; that changes what `status` shows as being built for every dropped change
  - WHY: the spec says the list of seeds being built stays as it was, apart from the `After:` wait
- UNTESTABLE: none
- PERSON: run `sdlc.py run-cases` for the `build` and `intent` cases (paid), the maintainer
- PERSON: one real `/sdlc-factory:build <id>` on a seed whose `After:` seed is an open change, checking that no spec-writer runs, the first answer is `yes, hold until <n> land`, the change ends at `stage: plan` with `runs/held.md`, and `/sdlc:status` shows it held, the maintainer

## Evidence

$ uv run --group dev pytest -q -n auto tests/test_next_up.py tests/test_factory_seed.py tests/test_skills.py
$ uv run --group dev pytest -q -n 4 tests/test_board.py tests/test_autopilot.py tests/test_bugs.py tests/test_factory.py tests/test_prompts.py tests/test_modules.py tests/test_inbox.py tests/test_feature_map.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .

I fixed the red gate. It failed on one thing: `test_no_test_takes_a_fixture_it_never_uses` caught my new R7 test, `test_open_seed_says_why_a_seed_is_no_longer_open`, asking for a `monkeypatch` fixture it never used. Nothing else failed: 4,857 passed and 30 were skipped.

- **Fix:** I removed the unused `monkeypatch` argument from that test in `tests/test_factory_seed.py`. Nothing else changed.
- **Tests run:** the suite-shape test file and the edited test, by name: 3 passed.
- **Not run:** the whole suite. Your next gate run will be the first full check of the fix.

`plan.md` is unchanged, nothing new is in `notes.md`, and I raised no decisions this round.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_suite_shape.py tests/test_factory_seed.py::test_open_seed_says_why_a_seed_is_no_longer_open
