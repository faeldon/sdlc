Both kept changes from round 2 are fixed: a file staged in the change's worktree can no longer slip into a relanded change's commit at close. The guards on who counts as the person are now pinned by a test. Lint is clean and the train's relanded, kept, fix and close tests pass (21). I didn't run the full suite; the factory's gate runs it next.

- KEPT code (`--only` on the amend): `_relanded_by_person()` now amends with `--only`, which changes the message alone. Anything staged stays out of the commit, and close then refuses it as a stray.
  - New test: `test_a_relanded_close_never_commits_a_staged_stray`. A change is committed by auto, a train by person takes it again, a file outside its folder is staged, then `land --close` runs.
  - Before the fix it failed as the reviewer said: close exited 0 and the staged file landed.
  - After the fix, close exits 1, and neither `HEAD` nor `main` holds the file.
- KEPT test (the guards): new test `test_only_the_persons_train_records_a_relanded_landing_as_theirs`.
  - It calls `_relanded_by_person()` on a `by=auto` landing commit under a live train for three cases: an `auto` train with `relanded` true, an `autopilot` train with `relanded` true, and a `person` train with `relanded` false. Each leaves the message unchanged.
  - Then a `person` train with `relanded` true on `Sdlc-Landed: by=autopilot impact=minor proposed=patch unreviewed=2`: only `by=` becomes `person`, and a second call changes nothing.
  - It passed first time against the current guards, as a pin. I didn't remove a guard to watch it fail.

`plan.md` still describes what was built, and nothing new went into `notes.md`.

- BUILT: D2: `_relanded_by_person()` now amends with `--only`, so recording the rerun as the person's never commits a staged file
- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_train.py -k "records_a_relanded"
$ uv run --group dev pytest -q tests/test_train.py -k "staged_stray"
$ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py
$ uv run --group dev pytest -q -n 4 tests/test_train.py -k "kept or fix or relanded or stray or close"
