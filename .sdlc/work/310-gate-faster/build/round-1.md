The change is built and every test I ran passes. In a full gate round run through the factory's `check` command, all 5,084 tests passed. That run was in the background, so it isn't in the cited evidence; the script's own gate will run it again.

The headline result: a driven train of three used to make 743 git calls across its 12 readings and now makes 352. The new bound in the test is 370, under half. On a loaded machine the seconds I measured can't show whether the gate got faster, and R8's 15-second line is unproven (details below).

**Slices built**
1. **One reading asks git each question once.** `factory.py` has one function, `_git_call()`, that runs every git command the factory reads through. `_git()` and `_git_z()` now wrap it and keep their signatures and returns, so the 246 rule holds. A memo (`git_memo()`) keeps answers about refs and commits for the length of one reading. Reads of the working tree or index (`status`, `ls-files`, `diff` with fewer than two revisions) run every time. Any command it doesn't recognise as a read empties the memo, and so does a call to `sdlc.py` through `_sdlc()`. In `landing.py`, `cmd_train()` opens the memo for a plain reading only; its body moved to `_train_command()`, and the reading's three direct git calls now go through the same function.
2. **`load_config()` reads the base branch's config once per call.** Each call used to read `factory.toml` six times, 12 git calls in all. Inside one train test this cut `rev-parse` calls from 422 to 297 and `show` from 258 to 133.
3. **The six slow tests.** All six keep their names and assertions; only setup and the number of changes changed.
   - `_ready()` now makes its change with `sdlc.cmd_new` in process instead of through `uv`.
   - The stop half of `test_an_ejection_is_recorded_and_amended_in` moved into `test_a_stopped_trains_rows_name_it`, which already drove the same stop train. The ejection test now also asserts that the changes after the ejected one land.
   - Four tests now use two changes instead of three. Each docstring names the test that still drives a third change past an ejection.
4. **The ten drifted files.** Four read-only agents read them; I checked each finding against the code before changing anything.
   - Seven files corrected, two tests removed or renamed, three files kept. Every verdict is in `notes.md`.
   - The widened Windows scan caught `.sdlc/evidence.py`, whose two `subprocess.run` calls named no encoding. They now use `encoding="utf-8"`.

**Tests added and what they prove**
- R1 `test_a_reading_asks_git_each_question_once`: one reading asks no kept question twice.
- R2 `test_a_driven_train_reads_git_within_its_bound`: the readings of a train driven to `done` stay within 370 git calls. It failed first at 743, then at 505 before the memo covered all of `cmd_train`.
- R3 `test_the_memo_changes_no_reading`: through stacking, gating, bisecting and ejecting, each reading prints the same JSON with the memo off and on.
- R4 `test_the_memo_lives_for_one_reading`, R5 `test_a_git_write_empties_the_memo` and R6 `test_the_memo_keeps_git_z_unstripped` cover the memo's lifetime, its emptying on a write, and the separate keys for `_git()` and `_git_z()`.
- R7: those three are marked `portable`. All six failed first because `git_memo` didn't exist yet.

**Named runs**
- The R1–R6 tests plus the merged stop test: 8 passed.
- Portable tests matching `memo`: 10 passed, my three among them.
- The touched drifted files: 747 passed, and 307 in `test_retro.py`.
- The six slow tests run serially: 6 passed, at 23–40 s each.
- Ruff: clean. The five fast acceptance checks pass and leave the tree unchanged.

**Measurement caveat.** Other builds kept the load average between about 60 and 140 while I measured. The suite's junit sum went from 6,484 s to 15,258 s, which includes tests this change never touched, so neither those seconds nor the 556 s → 488 s pytest time inside a gate round can be read as before and after. The git counts are exact on any machine. `notes.md` records every figure with the load beside it.

**`plan.md`:** written against the build. It departs from the spec's Design in that the memo is opened by `cmd_train()`'s plain reading and by `load_config()`, not by `_train_reading()` alone (D1, D2 below).

**`notes.md`:** `## Gate time`, `## Tests removed`, `## Drifted tests`, `## The slow train tests`, and three unticked lines under `## Left for later`:
- No test drives `gate --land` into a landing gate record the script didn't write.
- The Windows scans check `subprocess.run` calls but never `Popen`.
- A memo for each landing step is left alone, since the spec rules it out.

- DECISION: [default] Open the memo for a plain `cmd_train(root)` reading, not only inside `_train_reading()`? Going ahead with `cmd_train` unless told otherwise.
  - OPTION: `cmd_train`'s plain reading — R1 counts the whole `cmd_train(root)`, including its preamble (`worktrees`, `load_config`); the body moved to `_train_command()`
  - OPTION: `_train_reading()` alone — matches the Design's wording; the preamble's reads repeat, so R1 fails
  - WHY: R1 measures `cmd_train(root)`, and only this scope satisfies it
- DECISION: [default] Also open the memo for one `load_config()` call? Going ahead with it unless told otherwise.
  - OPTION: open it in `load_config()` — the base branch's `factory.toml` is read once per call instead of six times; nothing is kept past the call, and no git write happens inside it
  - OPTION: reading only — keeps the Design's "nothing else opens one"; every step and reading keeps 12 git calls per config load
  - WHY: it was the biggest remaining source of repeated reads in the train's steps, and it keeps nothing past one call
- DECISION: [default] Measure the "Round" figures through `factory.py check` and take pytest's own seconds within the round? Going ahead with that unless told otherwise.
  - OPTION: `factory.py check`, pytest's seconds — follows my instruction never to run a bare `./check.sh`; `SDLC_CPUS` is the slot's share, not unset, and the wall time including slot waits is recorded beside it
  - OPTION: a bare `./check.sh` with `SDLC_CPUS` unset — R13's own wording; runs outside a gate slot and slows every other build
  - WHY: the builder's rules forbid the bare run, and both rounds were measured the same way
- DECISION: [default] Keep R8's 15-second line as written, judged by the `Slow train tests` check at landing? Going ahead with it unless told otherwise.
  - OPTION: keep 15 s and run the check on a quiet machine — the spec's line; under a load average of 60–120 the six measure 23–40 s, against the register's 28–35 s from a quiet machine, so this machine today can't show it either way
  - OPTION: lower the bar or measure it differently — the spec's Boundaries say to ask before lowering it
  - WHY: the spec asks first before lowering it, and today's numbers come from an overloaded machine
- PERSON: R8: run `checks.md`'s `Slow train tests` on a quiet machine before the yes and confirm no call phase reaches 15 s, the maintainer.
- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 6 tests/test_train.py -k "memo or git_each or within_its_bound or every_step_a_reading or stopped_trains_rows"
$ uv run --group dev pytest -q -m portable -k memo
$ uv run --group dev pytest -q -n 8 tests/test_metrics.py tests/test_archive.py tests/test_records_ledger.py tests/test_readiness.py tests/test_setup_lifecycle.py tests/test_windows.py tests/test_modules.py
$ uv run --group dev pytest -q -n 8 tests/test_retro.py
$ uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
$ sh /tmp/310/check-2.sh && sh /tmp/310/check-3.sh && sh /tmp/310/check-4.sh && sh /tmp/310/check-5.sh && sh /tmp/310/check-6.sh
