# 558: build round 1 report (third builder session)

The build is done and the full check passes: the remote round gate passed (run 51789150984), both plugin validates passed, and the check exited 0. Nothing was edited after it. All five acceptance checks pass.

The first two builder sessions wrote the plan, the code, the tests, the docs and `checks.md`, and both stopped before writing a report. This session checked the tree they left, broke each requirement's code again to confirm its test catches the break, and restored every edit. The code is as the second session left it. The only edit this session is a short entry in `notes.md` under *Round 1, third session*.

## Slices built

These follow `plan.md`'s work order:
1. The `[register] backend` key.
2. Reading the issues.
3. Filing, editing, retiring, and the record of sends.
4. Ids.
5. The cache.
6. Close.
7. A seed's issue becoming the change's.
8. Notes.
9. Triage and intake.
10. The retrospective's commit.
11. The factory's reading.
12. The skills' questions, the docs, and the three nits taken in (R23–R25).

The new module is `scripts/register_github.py`, with its tests in `tests/test_register_github.py`.

## Each requirement's broken run

For each one: what I broke, and which test failed on its assertion. Every edit was put back, and every test ran green afterwards. These red runs were made earlier in this session; the code is restored, so they can't be rerun red, and the evidence below cites the green runs.

- **R1:**
  - Made `register_of()` give the issues backend for `"file"` too: `test_an_unset_backend_is_the_file` failed (got `register_github`, expected `register_file`).
  - Made it give the file backend when `backend_problem()` names a conflict: `test_issues_without_the_github_tracker_reads_nothing` failed (4 entries read, expected none).
  - Taking out only the `_Unreadable` refusal kept that test green. The backend's own `_tracker()` refuses for the same reason, so the conflict is held in two places.
- **R2:** proved by the `checks.md` check *Sensitive path*, plus `tests/test_modules.py`.
- **R3:** reversed `render()`'s id order: `test_issues_and_file_read_alike` failed (entries differ at index 0).
- **R4:** took out the member check in `_entry_of()`: `test_a_hostile_comment_changes_no_neighbour[stranger]` failed (the stranger's nit was read).
- **R5:** opened an idea's issue with no labels: `test_filing_on_issues_commits_nothing` failed (labels came back empty).
- **R6:**
  - Skipped the comment edit in `_update()`: `test_an_edit_on_issues_keeps_its_place` failed (the comment body was unchanged).
  - Cut the nit's move to a new theme: the same test failed (`KeyError: 'Nits: ui'`, no such issue was opened).
- **R7:** skipped `_retire()`'s close: `test_retiring_on_issues` failed (the issue was still `OPEN`).
- **R8:** made `plan()` ignore the send record (`resumed = frozenset()`): `test_a_stopped_filing_reruns_once` and `test_a_stopped_retirement_reruns_once` both failed (the reruns were refused).
- **R9:** made `ids_used()` count nothing on GitHub: `test_ids_on_issues` failed (gave `-5`, expected `-8`).
- **R10:**
  - Made the cached copy never count as young: `test_register_cache` failed (GitHub was asked again, not served from the copy).
  - Turned off the board's copy-only reading: `test_board.py::test_the_board_reads_the_register_cache` failed (the board asked GitHub).
- **R11:**
  - Made close's pull-request `register` step return at once: `test_close_files_on_issues_once[pr]` failed (the issue was still `OPEN`).
  - Skipped the local close's issues write: `test_close_files_on_issues_once[local]` failed the same way.
- **R12:** skipped the edit in `adopt()`: `test_a_seed_issue_becomes_the_change_issue` failed (no `sdlc`, `tier:` or `stage:` labels).
- **R13:** made `give_back()` do nothing: `test_a_dropped_change_leaves_its_seed_open` failed (the change's labels stayed on).
- **R14:** made `post_notes()` return at once: `test_notes_go_with_the_entry[issues]` failed (IndexError: the issue had no notes comment).
- **R15:**
  - Stopped `_verdicts()` reading the verdict comments: `test_triage_on_issues` failed (`KeyError: 11`, no record for the verdict's issue).
  - Dropped the `#M` from the wording: the same test failed (`… in the register on GitHub issues.` where `… in #12.` was expected).
- **R16:** took `SEED_LABELS` out of the tracker's `intake()` skip: `test_intake.py::test_intake_skips_seed_issues` failed (`[1, 2, 3, 4, 5]`, expected `[1]`).
- **R17:** made `files()` return the register path: `test_retro_commit_on_issues` failed (the commit refused on `.sdlc/work/inbox.md`).
- **R18:** made `register_text()` read the file even with issues on: both failed, `test_autopilot.py::test_autopilot_reads_the_register_through_sdlc_on_issues` and `test_factory_seed.py::test_the_factory_reads_the_register_through_sdlc_on_issues`.
- **R19:** inverted the count in `leftover_register()`: `test_a_leftover_file_is_named` failed (no line named the leftover file).
- **R20:** proved by `checks.md`'s *Issues-mode questions*, plus `READS_CONFIG` in `tests/test_skills.py`.
- **R21:** added a "Generated with Claude Code" line to `seed_body()`: `test_issue_text_names_no_agent` failed on it.
- **R22, R24, R25:** proved by `checks.md`'s *The docs name the issues register*, *Retag wording gone* and *Close deletes each nit*. All five checks pass under `sdlc.py accept 558`.
- **R23:** put back the old `not entry and r.remote_branch` condition: `test_release_pull_request.py::test_a_stopped_proposal_names_its_leftover` failed (the question didn't say what it replaces).

## Tests run

- **Named tests:** all of `tests/test_register_github.py`, `tests/test_modules.py` and the named tests in the board, intake, release, autopilot and factory-seed files: 242 passed.
- **Ruff:** lint and format check both clean.
- **Acceptance checks:** all five pass.
- **Leftovers from the proofs:** none in the code.

## Other changes and what's left open

- **`plan.md`:** unchanged this session.
- **The docs' lists:** I searched AGENTS.md, `docs/` and the factory README for the new `[register]` key, the `REGISTER_CACHE` state write (now five of them) and the module table. Each place is in line, and no doc still says four writes.
- **`notes.md`:** two unticked lines remain from the earlier sessions, for ship to settle:
  - R8's two skips inside `_Run.once()` (skip a send recorded `done`; look on GitHub for one left `sending`) aren't what the rerun tests rest on. Breaking either keeps the tests green, because `plan()` reads GitHub fresh first. Either add a test where GitHub's listing lags a write, or drop the two skips.
  - Bug retirements on issues carry no `Sdlc-Retired:` trailer, so the retrospective counts none until 2026-12-24-20.

- DECISION: [default: policy] Raise `tests/test_train.py`'s `TRAIN_GIT_BOUND` from 515 to 532, the exact count after this change's reading of the base branch's `[register] backend`? Going ahead with 532 unless told otherwise.
  - OPTION: 532 — the measured count exactly, so the next added git call shows at once; but no headroom
  - OPTION: 585 (532 plus 10%) — the margin earlier bounds kept; a small regression could slip in unnoticed
  - WHY: before this change the base branch sat exactly at its bound of 515, and the cuts in `notes.md` (*The train's git bound*) brought this change down from 563 to 532

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -p no:xdist tests/test_register_github.py tests/test_modules.py "tests/test_board.py::test_the_board_reads_the_register_cache" "tests/test_intake.py::test_intake_skips_seed_issues" "tests/test_release_pull_request.py::test_a_stopped_proposal_names_its_leftover" "tests/test_autopilot.py::test_autopilot_reads_the_register_through_sdlc_on_issues" "tests/test_factory_seed.py::test_the_factory_reads_the_register_through_sdlc_on_issues" "tests/test_factory_seed.py::test_nothing_else_names_the_notes"
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 558 > /tmp/558-accept.json && python3 -c "import json; d=json.load(open('/tmp/558-accept.json')); print(d['passed'], [c['name'] for c in d['checks'] if c['passed']])"
$ git grep -n "REGISTER_CACHE\|sdlc-register.json" -- AGENTS.md docs plugins/factory/README.md
$ git grep -n "\[register\]" -- docs/REFERENCE.md
$ ! git grep -n "four writes made\|the four caches" -- AGENTS.md docs README.md plugins/factory/README.md
$ ! grep -nE "and False|if False|False and|Generated with|young = False|only = False|resumed = frozenset\(\)|reverse=True\)\]" scripts/register_github.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 558
```
