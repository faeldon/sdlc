I've built 691. The full gate is green: `factory.py check 691` exited 0 and the remote gate passed (run 52798155028). Nothing is committed.

## The split

| Family | File | Lines |
|---|---|---|
| train | `train_helpers.py` | 516 |
| | `test_close_lock.py` | 760 |
| | `test_train.py` | 1,566 |
| | `test_train_gate.py` | 2,096 |
| | `test_train_loop.py` | 2,009 |
| | `test_train_marshal.py` | 1,959 |
| | `test_train_patch.py` | 975 |
| | `test_train_resolve.py` (new) | 979 |
| land | `land_helpers.py` | 370 |
| | `test_land.py` | 1,970 |
| | `test_land_question.py` | 2,342 |
| | `test_land_checks.py` | 2,584 |
| | `test_land_base.py` | 2,505 |

I generated the files with a script (`/tmp/691/split.py`). It moves whole sections in order, sends a helper used by one file into that file, and sends one used by several files, or by `test_patch_round.py` or `test_train_lifecycle.py`, into the family module. Test bodies are untouched: each file imports its helpers by name.

**Where I left the Approach's seams:**
- **A seventh train file.** The gate's group came to 3,000 lines. Its first section is 940 lines of conflict-resolution tests (139, 289), so I gave those a file of their own, `test_train_resolve.py`, under a new heading.
- **Kept changes.** The landing's "a kept change at landing" section went to `test_land.py`, mirroring `test_train.py`, because `test_land_base.py` would have been 2,875 lines.
- **Shared copies.** The helpers identical in both families and in `factory_helpers.py` (`ROOT`, `_load`, `needs_uv`), plus `_folder`, which I added there, now come from `factory_helpers.py`. The families' `_git` stays in two copies because `factory_helpers` has a different one; this is in `notes.md`.
- **Per-file fixtures.** Each file keeps its own `pytestmark` and `_in_process` (and `_editor_fails` for the train). Each new file gets a copy of the guard test `test_this_files_steps_run_in_process`: 9 added tests. The family's `ejecting` fixture is made available in a file with `ejecting = train_helpers.ejecting`, since a plain import of it trips ruff.

**The lists:** `TRIGGERS` gives each new file itself, its helper module and the landing's paths, and `test_close_lock.py` also gets `scripts/closing.py`. `REAL_PROCESS_TESTS` names each test under its new file. I updated the imports in `test_patch_round.py` and `test_train_lifecycle.py`, and every comment and doc that named an old file (`git grep` for both names). `.sdlc/DIRECTION.md` and the retros still quote the old line counts; they are dated figures, so I left them.

## The nits
- **-70:** `land_parts()` now gives each assumed default a `replaces` list, followed back through the ledger's `superseded_by`. The question shows it as `(replaces D2, raised by code round 2; D1, raised by security round 1)`. A default that replaced none reads as it does today. The README's paragraph on defaults says so.
- **-71:** `GIT_PUSH` now matches an attribute as the first argument. There are planted cases for `closing.py` and `land_change.py`.

## Tests added and broken runs
- Files ≤ 2,600 lines (a `checks.md` check, not a suite test): it passes the read-only list, passes here, and fails on the base commit's export.
- Every test kept (the proof script, `/tmp/691/proof.py`, a `checks.md` check, not a suite test):
  - All 297 train tests and 307 landing tests are each in exactly one place, with the same syntax tree, comments and marks; nothing is defined twice in a family.
  - Collected tests go from 1,048 to 1,058, which is the 9 guard copies plus -70's test; none is gone.
  - For every trigger path, no test a round ran before is left out now. `scripts/closing.py` now brings back 17 of the lock's `tmp_path` tests.
- A change to `closing.py` brings back the lock's tests: taking `scripts/closing.py` out of `test_close_lock.py`'s triggers turned `test_left_out_is_every_file_none_of_whose_triggers_changed` red. I rewrote that test for the new files.
- The lists bite on faults planted in new files:
  - A stray `real_processes` mark in `test_train_gate.py` turned `test_the_boundary_set_is_named` red.
  - `factory.autopilot` planted in `test_land_checks.py` turned `test_every_load_of_a_left_out_file_is_named` red.
- -70: `_replaced()` returning `{}` turned `test_an_assumed_default_names_each_line_it_replaced` red, and so did dropping the `(replaces …)` text in `_assumed_shown()`.
- -71: before the regex change, the two new planted cases failed on their assertion; green after.

Everything I broke was put back with Edit and rerun green.

In my agent session (`SDLC_FACTORY_AGENT_SESSION=1`), `test_train_lifecycle.py`'s 11 train tests (errors at setup) and `test_a_put_back_change_takes_its_patch_into_its_landing_commit` (a failure) are refused. They fail the same way on the base commit, so this change didn't cause it; without the variable they pass. It's in `notes.md`.

`notes.md` also says that `_git` stays in two copies and that `test_land_checks.py` is at 2,584 lines, close to the limit. There is no `plan.md`.

- DECISION: [default: spec] Show who raised a replaced default in the ledger's own words (`raised by security round 1`) rather than reworded (`the security reviewer in round 1`)? Going ahead with the ledger's words.
  - OPTION: the ledger's words — exactly what `decisions.md` holds, for every source, builder and approver included; reads a little terse
  - OPTION: reworded per role — reads as prose; needs a mapping for every source, and `builder round 2` has no natural "reviewer" form
  - WHY: the intent asks for "the ledger's own words for who raised it"
- PERSON: rebuild the impact map once this lands (`uv run --group dev --with coverage python tests/impact_map.py build`), since it knows tests by file — the maintainer

## Evidence

- `uv run --group dev pytest -q` on the seven train files plus `test_patch_round.py` and `test_train_lifecycle.py`, in my session: 594 passed, 1 skipped, 1 failed, 11 errors. The failure and errors are the agent-session refusals above.
- `env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q` on the put-back test and `test_train_lifecycle.py`: 44 passed.
- `env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q` on the four landing files, `test_patch_round.py`, `test_round_gate.py` and `test_close_lock.py`: 524 passed.
- `uv run --group dev pytest -q tests/test_skills.py -k push`: 16 passed.
- `uv run --group dev python /tmp/691/proof.py`: PROOF PASSES.
- `uv run --group dev ruff check .` and `ruff format --check .`: clean.
- `uv run --quiet --script …/factory.py check 691`: exit 0, remote gate passed (run 52798155028), `claude plugin validate --strict` passed.
