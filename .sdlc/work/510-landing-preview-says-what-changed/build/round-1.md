All ten requirements are built and their tests pass, but the one full-suite run I made failed. Two older tests broke because of this change; I fixed both and ran each by name, and both pass now. I didn't rerun the whole suite, so the gate's run will be the first full one over the finished tree. Nothing is committed. `HEAD` is still `483aa447`.

## What was built

The landing's question now leads with what changed since the person last saw it.

- **Plan (slices 1–2):** `plan.md` is written. `land_shown()` now joins the new `land_blocks()`, so `shown` comes from the same blocks as before, and the record stores exactly those blocks (R5).
- **Reading the difference:** `block_items()`, `read_shown()` and `shown_changes()` work out what each change gained or lost, item by item under its part's heading.
- **`land-check`:** its output gains `changed` and `preview`. `preview` is cut by the existing `_preview_cut()`.
- **Writing the record:** `write_shown()` writes both files with `_write_atomic()` and drops entries for changes that no longer exist. `--asking` is a new flag on `land-check`.
- **Refusal (slice 3):** `asking_refusal()` refuses `--asking` inside an agent's session and under autopilot (R7).
- **Skill (slice 4):** Step 2 of the land skill now runs `land-check <NNN…> --asking` once and asks only from that output. Its preview text names `land-check --asking`'s `preview`. Step 0 lists the two new keys.
- **Docs (R10):** AGENTS.md now names `land-check`'s `preview`. The factory README describes the two files. `cmd_land_check()`'s docstring says what `--asking` writes.
- **`checks.md`:** has the R10 section, and it passes.

Two existing tests needed updating:
- `test_an_unset_probe_runs_nothing_and_land_check_reads_as_before` pins `land-check`'s output keys, so it gains `changed` and `preview`.
- `test_every_signal_has_a_kind` in `tests/test_autopilot.py` replaced `land_shown`, which `cmd_land_check()` no longer calls. It now replaces `land_blocks` instead.

## Proving each test can fail

For each requirement I broke the code with an Edit, watched its test go red on an assertion, put the code back, and reran it green:

- **R1:** let the plain run write. `test_land_check_without_asking_writes_nothing` went red (the record file exists).
- **R2:** dropped the `not clear` condition. `test_asking_records_only_a_question_asked` went red ("a clear batch asks nothing").
- **R3:** removed the pruning. `test_the_shown_record_keeps_each_change_until_it_is_gone` went red (the removed change's entry was kept).
- **R4:** dropped the part heading from `+`/`−` lines, and `test_land_check_names_a_line_gained_between_two_questions` went red. Then dropped the "left the batch" lines, and `test_changed_names_who_joined_and_who_left` went red.
- **R4, single lines:** stopped a single line from heading the items under it. `test_an_item_carries_its_parts_head` went red.
- **R5:** set `shown` to the preview text. `test_the_terms_are_the_same_with_a_record` went red.
- **R6:** cut the preview without naming the file. `test_the_preview_leads_with_what_changed_and_names_its_file` went red.
- **R7:** the agent half went red before the code existed (exit 0, not 1). Then I flipped the autopilot condition and the autopilot half went red.
- **R8:** removed the write warning, then the read warning. `test_a_broken_shown_record_is_a_warning_never_a_refusal` went red each time.
- **R9:** `test_every_wait_names_its_preview[sdlc-factory:land]` went red until the skill named `land-check --asking`'s `preview`.
- **R10:** proved by the `checks.md` check, which needs no broken run.

## Tests run

- The ten new `test_land.py` tests: 10 passed.
- `tests/test_modules.py`, `tests/test_windows.py` and `tests/test_skills.py`: 1058 passed.
- The two updated tests: 2 passed.
- ruff check and format check on all five changed Python files: clean.
- `sdlc.py vet`: no problems.
- The `checks.md` command passes.

The full run through the factory's `check` failed only on those two older tests, which pass now. ruff and `claude plugin validate` passed in that run. I don't cite it below because its last run failed.

`notes.md`: nothing left. `- UNTESTABLE: none`

## Decisions

- DECISION: [default: spec] Treat the single lines `land_shown()` writes (`Impact`, `Skills' cases`, `Host's probe`, `Deploy after its close`, `Cleanup after its close`) as items of their own, each heading the `  - ` items under it? Going ahead with that unless told otherwise.
  - OPTION: known single lines — a case failure reads `+ Skills' cases: failed: …`, and a single line after a list is never taken as the last item's continuation; the label list must stay in step with `land_shown()`
  - OPTION: the spec's rule as written (head = last `  <Head>:` line) — simpler; a case failure would read under the previous part's heading, and `  Host's probe: …` after a list item would be glued onto that item
  - WHY: continuation lines and single lines have the same two-space indent, so only their labels tell them apart
- DECISION: [default: spec] A record file that doesn't exist yet counts as none with no warning; a record missing its keys warns as the wrong shape. Going ahead with that unless told otherwise.
  - OPTION: no warning when there is no file — every first landing stays quiet
  - OPTION: warn whenever there is no record — R8's "missing" taken literally; every first landing question carries a warning
  - WHY: a first showing is the normal case, and R8's own test checks a corrupt record, not an absent one

## Evidence

```
$ uv run --group dev pytest -q tests/test_land.py -k "without_asking or terms_are_the_same or broken_shown or asking_records or keeps_each_change or line_gained or joined_and or leads_with or carries_its_parts_head or refused_to_an_agent"
$ uv run --group dev pytest -q -n 1 tests/test_modules.py tests/test_windows.py tests/test_skills.py
$ uv run --group dev pytest -q tests/test_land.py::test_an_unset_probe_runs_nothing_and_land_check_reads_as_before tests/test_autopilot.py::test_every_signal_has_a_kind
$ uv run --group dev ruff check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_skills.py tests/test_autopilot.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_skills.py tests/test_autopilot.py
$ grep -q "sdlc-factory-land-shown" plugins/factory/README.md && grep -q "land-check\`'s \`preview\`" AGENTS.md && ! grep -q "land-check\`'s \`shown\`), and as text" AGENTS.md
$ uv run --quiet --script scripts/sdlc.py vet
$ ! git grep -n "land-check\`'s \`shown\`" -- AGENTS.md README.md docs plugins/factory/README.md
```
