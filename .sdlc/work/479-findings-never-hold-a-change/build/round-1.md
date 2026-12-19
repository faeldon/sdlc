I built all of 479, and it's uncommitted in the worktree. Every test this change added, edited or relies on passes when run by name (23). The one full run of the suite had a single failure, in a board test I've since fixed. I haven't rerun the full suite since, so the gate's run is the first full check of that fix.

**Plan.** `plan.md` is written: four slices, the files, which test proves which requirement, and rollback. Nothing outside the repo needs undoing: a `findings` key in the train state is harmless to older code.

**Slices built**
1. **Core (R1–R4).** `needs_of()` no longer turns an open finding into a need, and `decide_step()` no longer counts one as a reason to name `/sdlc-factory:decide`. A change whose only open lines are findings now sits where its work puts it, on the board and in `status`. I also fixed the "378 R9" note in `factory_records.reading()`'s docstring to "378 R7".
2. **The landing shows them (R5, R6).**
   - `land_parts()` gives each change a `findings` part (new `open_findings()`).
   - The dialog lists them under `Findings to read:`, between `Shown at landing:` and `Looks filed:`.
   - The question adds `its agents' findings read as shown` only when some change has a finding; otherwise it is unchanged.
3. **The yes ticks them and the commit says so (R7–R9).**
   - `train --begin` records the open finding ids on each change's train entry.
   - `land --by person` alone (never autopilot or `auto`) ticks each recorded finding still open, `→ decided: seen at landing`, before `sdlc.py ship`, so the ticks land in the commit.
   - The commit message gets a `Findings seen:` paragraph after `Shown at landing:`.
4. **Docs (R11).** `REFERENCE.md`, the factory README, and the land and build skills are updated. `checks.md` has one section, `Findings never hold a change, in the docs`, which passes.

**Tests added:** the nine the spec names, one per requirement (R1, R2, R4–R9): two in `test_sdlc.py`, one in `test_board.py`, four in `test_land.py`, one in `test_train.py`.

**Tests edited:**
- R3's assertion in `test_an_escalation_on_answered_lines_is_ready`.
- `test_two_needs_keep_the_first_state_and_count_the_rest`: a stopped patch round now stands in for the finding.
- `test_the_card_names_its_unbuilt_answers`: the full run found it. Its "decision still to make" was an open finding on a READY change, and a READY now has no decide step, so it checks the finding leaves the next step `/sdlc-factory:build 052 builds them, then /sdlc-factory:land`. `plan.md` records this.

**Red first:**
- R1, R4, R5–R9 failed before the fix for the reasons expected: the finding was still a need or still named decide, and there was no `findings` part, key, tick or paragraph.
- R2 and R3 were checked red by running them against HEAD's `sdlc.py`, which I put in place and then restored.
- R10's five guard tests (the `finding` signal, autopilot's two, `verdicts`, `ask`) pass unedited.

**The full run:** `factory.py check 479` gave 7316 passed, 1 failed (the test above), 69 skipped. Its exit was 1, so I don't cite it below.

**`notes.md`:** nothing left there.

- BUILT: none
- UNTESTABLE: none
- PERSON: the spec's Verification walk-through, the maintainer: in a scratch host with the factory, build a change whose builder raises a `- FINDING:` up to READY. Check it sits under `■ Ready` with its `1 open finding` line. Check `/sdlc-factory:land` shows `Findings to read:` and the clause. After the yes, check `→ decided: seen at landing` in the ledger and `Findings seen:` in `git log -1`.

No decisions raised.

## Evidence

```
$ uv run --group dev pytest -q -p no:randomly tests/test_sdlc.py::test_an_open_finding_is_never_a_need tests/test_sdlc.py::test_decide_step_never_names_decide_for_findings_alone tests/test_board.py::test_a_finding_alone_never_holds_a_card tests/test_board.py::test_an_escalation_on_answered_lines_is_ready tests/test_board.py::test_two_needs_keep_the_first_state_and_count_the_rest tests/test_board.py::test_the_card_names_its_unbuilt_answers tests/test_land.py::test_land_parts_lists_only_open_findings tests/test_land.py::test_findings_are_listed_and_named_in_the_question tests/test_land.py::test_land_by_person_ticks_only_the_findings_its_yes_saw tests/test_land.py::test_the_commit_lists_the_findings_seen_at_landing tests/test_land.py::test_the_landing_question_names_only_what_the_batch_holds tests/test_land.py::test_shown_notes_are_asked_shown_and_committed tests/test_train.py::test_train_begin_records_the_findings_its_yes_saw tests/test_factory_decisions.py::test_the_landing_reads_an_unread_finding_as_no_decision tests/test_factory_decisions.py::test_ask_lists_open_findings tests/test_autopilot.py::test_autopilot_never_answers_a_finding tests/test_autopilot.py::test_autopilot_holds_an_unseen_finding tests/test_factory_loop.py::test_verdicts_lists_open_findings_beside_any_step
$ uv run --group dev ruff check scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/landing.py tests/test_sdlc.py tests/test_board.py tests/test_land.py tests/test_train.py
$ uv run --group dev ruff format --check scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/landing.py tests/test_sdlc.py tests/test_board.py tests/test_land.py tests/test_train.py
$ ! grep -q "read finding D" docs/REFERENCE.md plugins/factory/README.md scripts/sdlc.py && grep -q "its agents' findings read as shown" plugins/factory/skills/land/SKILL.md && grep -q "Findings to read" plugins/factory/skills/land/SKILL.md && grep -q "Findings seen:" plugins/factory/skills/land/SKILL.md && tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF "offered by \`/sdlc-factory:decide\` to a person who wants to answer it first, and otherwise listed at the landing" && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "seen at landing"
```
