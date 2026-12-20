I built 486 to the spec, R1–R17, and left it uncommitted. The tests and checks I cite at the end all pass. My one full-suite run failed on four tests, which I fixed and reran on their own. I haven't rerun the full suite since: the gate will.

**What it does now**
- **Seed path:** the supervisor may write `notes.md` in the seed folder. `start` gives a `notes` field and puts a hash of the notes in `shown`. The preview gains one `Design notes:` line after the setup line, and the question's wording is unchanged. `open-seed` refuses if the notes were added, edited or removed after `start`. An old `shown` with no `notes` key still opens. After the yes, `open-seed` moves the notes to `<worktree>/.sdlc/reports/notes.md`, never into the change's folder. A rerun after a stop finishes the move.
- **Open change:** `start --for spec|build` makes `.sdlc/reports/` ignore itself and gives `notes` as an absolute path, whether they exist, and their line count.
- **Spec runs:** a first draft, an upgraded draft and a revision are told the notes' path; a recheck never is. `agent` gives `notes` in its JSON. It refuses, before any session, when git tracks the notes or doesn't ignore them.
- **Nothing else** names the notes: one test checks the other prompt files, core scripts, `landing.py` and `autopilot.py`. In `factory.py` only the seed and spec code uses them. A seed or change with no notes sends the same prompt as before and gets the same preview.

**Slices and tests** (`tests/test_factory_seed.py`, new section "486: the design notes")
1. Prompt part and a seed's spec run: `test_discard_removes_a_seeds_notes` (R1), `test_a_seed_spec_run_reads_the_notes` (R2, R3, R5), `test_a_seed_spec_run_refuses_notes_git_doesnt_ignore` (R6). Also a `spec-notes` case in `tests/test_prompts.py`, with its recorded copy `tests/prompts/spec-notes.txt` and a `PROSE` line.
2. A change's spec run: `test_a_change_spec_run_reads_the_notes` (R4, R5), `test_a_change_spec_run_refuses_notes_git_doesnt_ignore` (R6).
3. `start` for a change: `test_start_gives_a_change_the_notes_path[spec|build]` (R7).
4. The seed's question: `test_the_seed_preview_places_the_notes_after_the_setup`, `test_the_seed_question_shows_the_notes`, `test_open_seed_refuses_notes_changed_since_shown[added|edited|removed]`, `test_an_old_shown_with_no_notes_still_opens` (R8, R9). `test_seed_start_writes_only_shown` now expects `"notes": None` in `shown`.
5. The move: `test_open_seed_moves_the_notes_to_the_worktree` (R10). `test_a_worktree_with_notes_is_removed_by_a_plain_remove` (R11) pins git's own behaviour and needed no code.
6. `test_nothing_else_names_the_notes` (R12). It passed as soon as it was written, so I added one mention to `landing.py`, saw it fail, and restored the file.
7. Skills, agent and docs: `checks.md` sections R13–R16, all passing through `sdlc.py accept 486`.

Every other test failed first for the reason expected: a missing constant, a missing prompt part, or no refusal yet.

**Fixed after the full-suite run**
- `test_start_takes_back_an_escalated_change` in `tests/test_factory_decisions.py` pinned "start writes nothing". Because of R7, `start --for build` now writes `.sdlc/reports/.gitignore`, so that test now allows that one file and nothing else.
- One new test took a fixture it never used, and one was marked `portable` while calling `_host`, which isn't Windows-safe. I fixed both.
- A line in `AGENTS.md` went past 100 columns; I rewrapped it.

**Counts:** `tests/test_factory_seed.py` plus the three fixed tests, 194 passed. The prompt, skill, docs, preview, shape and Windows test files, 1152 passed. Ruff check and format check are clean.

**plan.md:** written first. Since then it also lists the `test_factory_decisions.py` edit, which I hadn't planned. **notes.md:** nothing left in it.

- DECISION: [default] Should `start --for build` make `.sdlc/reports/` ignore itself even on a restart or a patch round, where no spec-writer runs? Going ahead with yes, as R7 says, unless told otherwise.
  - OPTION: always, as R7 says — one ignored file, so notes written at any spec run are covered; the older "start writes nothing" test now allows that one file
  - OPTION: only when a spec-writer will run (a Tier 2 at plan, an upgrade, a released spec hold) — keeps that older pin as it was; more conditions, and a path missed would leave notes unignored
  - WHY: R7 words it for every `--for build` start, and its test checks the `.gitignore` is there after `start`
  - REASON: spec

- UNTESTABLE: none
- PERSON: run the spec's Verification 1–4 (design a seed in discussion, check the notes are shown and the `Design notes:` line is in the preview, edit the notes after the question and see `open-seed` refuse, then close the change and see the worktree and notes removed). This is a paid run, for the maintainer.

## Evidence

```
$ uv run --group dev pytest -q tests/test_factory_decisions.py::test_start_takes_back_an_escalated_change tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding tests/test_factory_seed.py
$ uv run --group dev pytest -q tests/test_prompts.py tests/test_skills.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_holding.py tests/test_factory_depth.py tests/test_suite_shape.py tests/test_windows.py
$ uv run --quiet --script scripts/sdlc.py accept 486
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
```
