---
id: 310
slug: gate-faster
kind: spec
created: 2026-12-07
updated: 2026-12-07
---

# 310 — The gate gets faster: the train reads git once per question, and the slow and drifted tests are pruned · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

1. R1. Within one plain train reading (`factory.landing.cmd_train(root)` with no flag, which is what `train --run` runs as its `factory.py train` subprocess at each step), every git query the memo admits (Design, "What the memo keeps") runs at most once per checkout. `test_a_reading_asks_git_each_question_once` (in `tests/test_train.py`) drives a train of three (`_three`) up to its first `close` reading. It then counts the git subprocesses that one more reading starts, each as its `-C` root plus its argv, and fails if any admitted query appears twice.

2. R2. Over a whole driven train, the plain readings start no more git calls than a fixed bound. `test_a_driven_train_reads_git_within_its_bound` drives `_three` with a passing check to `done` with `drive_train(..., strict=True)`. It counts only the git subprocesses started inside the plain `cmd_train(root)` readings, not inside the steps they name, and fails above `READING_GIT_BOUND`, a constant in the test. The build measures the same count on the base branch first. The bound is at most half that count. Both numbers go in `notes.md` under `## Gate time`.

3. R3. The memo changes no reading. `test_the_memo_changes_no_reading` drives a train that stacks, gates, bisects and ejects (`_three` with `check="test ! -f bb.txt"`). Before each step it reads the train twice, once with the memo off and once with it on, putting the train's state file and each change's `runs/land-step.md` back between the two. It fails if the two JSON outputs differ.

4. R4. Nothing outlives a reading. After `cmd_train` returns, the memo is empty and inactive, so `factory._git` called outside a reading runs git every time. In `test_the_memo_lives_for_one_reading`, a commit made in a change's worktree between two readings shows up as the new `stacked` tip in the second reading. The test also asserts that a `_git` call made after a reading starts a subprocess.

5. R5. A git command the memo doesn't know as a read empties the memo. The next query is answered fresh from git. `test_a_git_write_empties_the_memo` opens a memo scope and reads `rev-parse refs/heads/<b>`. It then commits on `<b>` through `factory._git` inside the same scope, reads again, and fails unless it gets the new tip.

6. R6. `_git` and `_git_z` answers are memoised under separate keys, and `_git_z` stays unstripped (246). `test_the_memo_keeps_git_z_unstripped` lists a path with a leading space through `_git_z` twice inside one scope, once after a `_git` call with the same argv. Both answers must keep the leading space.

7. R7. The memo's tests (R4, R5, R6) are marked `portable` and use git alone, no shebang fakes and no `uv`, so CI's Windows job runs them. `uv run --group dev pytest -q -m portable -k memo` collects all three.

8. R8. The six slow train tests named in the register entry each finish under 15 seconds on the build's machine, or are split into tests that each do: `test_an_ejection_is_recorded_and_amended_in`, `test_train_run_stops_at_a_kept_change_and_resumes`, `test_train_run_ejects_a_gate_fault_and_lands_the_rest`, `test_failing_acceptance_checks_as_stacked_eject_only_that_change`, `test_a_train_run_killed_at_its_gate_resumes` and `test_unchanged_checks_run_as_stacked_without_a_stop`. The `checks.md` section `Slow train tests` runs them, or their successors, with `--durations=0 -n 0`. It fails if any reported call phase reaches 15.0 s.

9. R9. Nothing a test pins today stops being pinned. Every `def test_` the change removes or renames under `tests/` (measured against the base branch) is named in `notes.md` under `## Tests removed`. Each entry says which test now pins its rule, or why the rule no longer exists in the code. The `checks.md` section `Removed tests are accounted for` lists the removed names from `git diff` and fails on any name missing from that section.

10. R10. Every test the docs cite by name still exists. Each `test_…` name cited in `AGENTS.md`, `.sdlc/REVIEW.md`, `docs/*.md` and `plugins/factory/README.md` is still a `def` under `tests/`. The `checks.md` section `Cited tests still exist` greps the names out of those files and fails on any that has no definition.

11. R11. Each of the ten drifted files has been read against the code it loads. `notes.md` has a `## Drifted tests` section with one row per file. The files are `test_records_ledger.py`, `test_windows.py`, `test_retro_hosts.py`, `test_metrics.py`, `test_setup_lifecycle.py`, `test_update.py`, `test_archive.py`, `test_readiness.py`, `test_upstream.py` and `test_retro.py`. Each row gives the file's verdict (kept, corrected, merged or removed) and names each test the change touched in it. The `checks.md` section `Drifted files reviewed` fails if any of the ten is missing from that section.

12. R12. No test is hidden instead of fixed. The diff adds no `skip`, `skipif`, `xfail` or `-m "not …"` that drops a test from `./check.sh`'s run, and adds no marker that `check.sh` deselects. The `checks.md` section `Nothing newly skipped` greps the diff's added lines under `tests/`, `check.sh` and `pyproject.toml` and fails on any of them. A `skipif` for a platform the test can't run on is the one exception, and it must be named in `notes.md`.

13. R13. The gate's time is written down before and after the change. `notes.md` has a `## Gate time` section with `Suite before:`, `Suite after:`, `Round before:` and `Round after:` lines, each holding a number of seconds. The suite figure is the sum of the junit `time` attributes from this repo's `retro.test_times` command. The round figure is the wall time of one `./check.sh` with `SDLC_CPUS` unset. The section also holds R2's two git counts. The `checks.md` section `Gate time recorded` fails if any of the six figures is missing.

14. R14. `./check.sh` passes: ruff, format, the suite and `claude plugin validate --strict`.

## Design

### Assumptions checked in the code

- A plain reading is one call to `landing._train_reading()`, reached only through `cmd_train()` with no flag (`plugins/factory/scripts/landing.py`). `train --run`'s loop reads in a subprocess of its own each step (`_run_loop()` → `_run_one(main, ["train"], main)`). A memo scoped to one `_train_reading()` call therefore covers both the skill's readings and the loop's, and lasts exactly one reading.
- Most of the reading's git calls go through `factory._git()` and `factory._git_z()` (`factory.py`), called as `factory.<name>` from `landing.py`. The rest call `subprocess.run(["git", "-C", …])` directly. In `landing.py` (11 sites) these are return-code reads such as `_tree_changed()`'s `diff --quiet`, `_is_ancestor()` and `_z_listing()`.
- The repeated questions come from per-change helpers that each reading calls for every live change, often several times. They include `_rebasing()` and `current_branch()` (`rev-parse --git-path …`, four calls each), `_landing_commit()` (`rev-parse`, `log -1`, `show <sha>:intent.md`), `_base_command()` (`show <base>:.sdlc/config.toml`, read again for `check`, `build` and `build_when`), `_slot_dir()`, `_all_checkouts()`, `merge-base` and `_changed_paths()`.
- The reading writes files (`write_train()`, `_record_land()` through `_train_waits()`, `_fresh_round()`). Its own path runs no git command that moves a ref or the index, but the memo doesn't rely on that (R5).

### The memo

The memo is a module global in `factory.py`, `_GIT_MEMO: dict | None`, and a context manager, `git_memo()`, which sets it to `{}` on entry and back to `None` on exit, including when an exception is raised. `landing._train_reading()` runs its whole body inside `with factory.git_memo():`. Nothing else opens one in this change.

One function, `_git_call(root, args, kind)`, runs every git subprocess the factory starts. It returns `(returncode, stdout)`, and `kind` is `"text"` or `"z"`. `_git()` and `_git_z()` become thin wrappers over it that keep their present signatures and returns. `_git()` still strips its output, and `_git_z()` still splits on `\0` and never strips. The direct `subprocess.run(["git", …])` calls in `landing.py` that a reading reaches (`_tree_changed()`, `_is_ancestor()`, `_z_listing()` and any others found the same way) go through `_git_call()` too. Each call keeps its encoding, `capture_output` and failure behaviour. When no memo is active, `_git_call()` runs git exactly as today.

### What the memo keeps

`_git_call()` sorts each argv into one of three classes, by an explicit allowlist in `factory.py`:

- **Kept: reads of refs and objects.** `rev-parse` (refs, `--git-path`, `--git-common-dir`, `--path-format=…`), `show <rev>[:<path>]`, `log` with an explicit revision, `merge-base` (`--is-ancestor` included), `rev-list`, `cat-file`, `diff` naming two revisions, `branch --show-current` and `worktree list --porcelain`. The key is `(str(root), kind, args)`, and both the return code and stdout are kept, so a failed read stays failed within the reading.
- **Passed through: reads of the working tree or index.** `status`, `diff` with fewer than two revisions, and `ls-files`. These run every time. The reading writes records into the worktree, so these answers can change between two calls in one reading.
- **Everything else** (any verb or shape not on the two lists: `commit`, `rebase`, `reset`, `add`, `rm`, `checkout`, `switch`, `update-ref`, `worktree add/remove`, …) empties the memo before it runs. An argv the allowlist doesn't recognise is treated as a write, which makes the cache err towards asking git again rather than towards a stale answer.

Inside a reading, a branch tip is therefore read once, as the intent asks. A ref moved by another process mid-reading is seen by the next reading, never by this one. The same was true before, since today's reading takes its reads at separate moments anyway.

### The tests for the memo

A shared helper in `tests/factory_helpers.py`, `git_calls(monkeypatch)`, wraps `subprocess.run` as `factory` and `landing` see it. It records each argv whose first element is `git` and then calls the real `subprocess.run`. R1, R2 and R3 count with it. R3 turns the memo off by monkeypatching `factory.git_memo` with a `nullcontext`-returning stand-in.

### The slow tests

The memo itself cuts most of each driven train's time. Beyond that, the build may use the following, each test by its own measure:

- Split a test that drives two separate trains (`test_an_ejection_is_recorded_and_amended_in` drives an eject train and a stop train) into two tests, one per train, so `-n auto` runs them side by side. Each keeps its docstring's requirement id.
- Drive only as far as the test pins, with `drive_train(..., until=…)`, where it pins nothing after that step.
- Make changes in process with `sdlc.cmd_new` (as `_shipped()` already does) instead of `factory._sdlc(["new", …])` through `uv`, where the test pins nothing about the `uv` path. `tests/test_adoption.py` and the `train --run` tests, which run `factory.py` as a subprocess, still cover that path.
- Use two changes instead of three where the rule it pins needs only two. One example is `_killed_at_its_gate()`'s "no `Close` carries another change's folder", which needs two.

Whatever the build does, each of the six keeps its assertions or moves them to a named successor (R9). The tests that kill a real process keep doing so.

### The drifted files

For each of the ten, the builder lists the functions the file loads or calls and reads each test's docstring rule against the code as it is. A test whose rule the code no longer has is removed, with the reason. A test that pins a rule another test also pins is merged into the stronger one. A test whose assertion has drifted from its own docstring is corrected. Every verdict goes in `notes.md` (R11). A test cited by name in the docs is kept under that name (R10). Changes to these files are the review's to weigh, as the register entry asks.

## Contracts touched

- **The factory's git reads and the 246 rule** (`_git_z()`'s docstring: never through `_git()`'s strip). The two keep separate keys and separate post-processing over one runner (R6). Neither one's return changes for any caller.
- **"Git state read after the step that changed it"** (`.sdlc/REVIEW.md`, Pass 1). This change could introduce exactly that failure. The design guards against it in two ways: any unrecognised git command empties the memo (R5), and working-tree and index reads are never kept. The memo also lives only inside a reading, and no step of the landing (`land`, `resolve`, `gate`, `--eject`, `--close`) opens one.
- **The scripts run on Windows** (`tests/test_windows.py`). `_git_call()` keeps `encoding="utf-8"` and `shell` unset on every call, and the direct calls it replaces keep `errors=` where they set it now. No module is imported at the top level. The memo's tests are `portable` (R7).
- **Modules loaded by path; `landing.py` bound to `factory.py`'s globals.** `_GIT_MEMO` and `git_memo()` live in `factory.py`, and `landing.py` reaches them as `factory.<name>`, as it reaches `_git` today. `tests/test_modules.py`'s placement rule is met: the memo is shared, not the landing's own.
- **`factory.py` never imports `sdlc.py`; `factory_records.py` is pure.** Neither one is touched. `factory_records.py` makes no git calls.
- **`[review] sensitive`.** `landing.py` is named there, so the change gets the full review. That is intended, not a side effect.
- **Tests cited by the docs** (`.sdlc/REVIEW.md` names `test_paths_shown_are_posix`, `test_a_non_ascii_hotspot_on_the_base_branch_is_not_gone`, `test_a_question_ends_with_a_question_mark_its_answers_after_it_or_not`, `test_a_skill_the_session_starts_counts_as_typed`, and others in files on the drifted list). These keep their names (R10). Renaming one would require editing the doc in the same change.
- **Nothing local** (`tests/test_nothing_local.py`). `notes.md`'s figures are seconds and counts only, with no machine paths. New test data uses neutral names.
- **`evals/` and paid runs.** Not touched. No requirement's check is a paid run.

No invariant needs to change.

## Alternatives rejected

- **`functools.lru_cache` on `_git()`.** It lasts for the whole process. The tests' in-process driver and autopilot both read many times in one process, so they would see stale tips. The intent rules out anything kept across readings.
- **Keeping answers in the train's state file between readings.** Every step moves refs, so the answers would be stale by the next reading, and invalidating them would cost more git reads than it saves.
- **One long-lived `git cat-file --batch` process per reading.** It would cut subprocess starts further, but it brings pipe handling that differs on Windows and changes every read's shape. Worth a later change if R2's bound turns out not to be enough.
- **A git library (`pygit2`, `dulwich`).** It would add a dependency to the PEP 723 block and the `dev` group, a binary wheel on Windows, and a second reader of the repo alongside the git CLI the rest of the plugin trusts.
- **Moving the slow tests behind a marker that `check.sh` deselects, or raising nothing but `-n`.** The rules they pin would then go unchecked at every landing. R12 forbids this.
- **Building `_three` once per module and copying it into each test.** A worktree's `.git` file holds an absolute path, so a copied repo needs `git worktree repair`, which is fragile on Windows. Per-test isolation is also what makes `-n auto` safe.
- **Deleting the drifted files outright.** Some of them hold tests the docs cite (R10) and rules nothing else pins. The register entry asks for each test to be looked at, not for whole files to go.

## Verification

- `./check.sh`: ruff clean, format clean, every test passes, `claude plugin validate --strict` passes.
- `uv run --group dev pytest -q tests/test_train.py -k "git or memo"`: R1 to R6 pass. On the base branch, R2's test fails, which shows the bound is below today's count.
- `uv run --group dev pytest -q -m portable -k memo`: the three memo tests are collected and pass (R7).
- `uv run --group dev pytest -q -n 0 --durations=0` over the six slow tests or their successors: no call phase reaches 15 s (R8).
- `GIT_TRACE=1 uv run --scripts plugins/factory/scripts/factory.py train` in a scratch host with a train under way, before and after: on stderr, the count of `trace: built-in: git` lines for one reading drops, with no repeated `rev-parse --git-path` lines for a given worktree.
- `uv run --script scripts/sdlc.py accept NNN`: every `checks.md` section above passes.
- The person's: whether M24's figure has improved (the gate round median under 160 seconds, and two gates at once without filling swap) can only be read from real factory rounds after this lands. The next retrospective reads it from `Sdlc-*` trailers and `retro.test_times`. So does a real train's landing bookkeeping time, compared with the trains before it.

## Boundaries

- **Always:** keep each reading's JSON byte-for-byte what it is today (R3); keep every pinned rule pinned (R9); keep every test the docs cite (R10); record the before and after figures (R13).
- **Ask first:** removing a test whose rule might still hold but whose author's intent is unclear (leave it in and raise it as a question in `notes.md` for review); lowering R8's 15-second line or raising R2's half-count bound because the build can't reach them.
- **Never:** keep a git answer past one reading; memoise a working-tree or index read; skip, xfail or deselect a test to win time; change `check.sh`'s gate command or `-n` policy; touch `factory_records.py`'s copies or `sdlc.py`.

