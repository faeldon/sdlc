---
id: 669
slug: fake-gh-in-process
kind: spec
created: 2026-12-29
updated: 2026-12-29
---

# 669 — The tests' fake gh runs in the test's own process · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

New tests go in a new file, `tests/test_fake_gh.py`, unless the requirement names another file.

R1. **One fake, two transports.** The fake `gh` stops being a script kept in a string (`FAKE_GH`, `tests/conftest.py`). Its body moves to a new module, `tests/fake_gh.py`, as one function. The function takes the argv, a reader for stdin, the environment and what a hang does. It returns `(code, out, err)`. The `gh` fixture still writes `<tmp>/bin/gh`, now a small wrapper that loads that module by path and calls the function. Check: `test_both_transports_answer_alike` runs one list of argvs on two fresh state files, once through the PATH wrapper as a process and once through the in-process stand-in. The list covers each kind of call the fake models:
- issue create, edit, comment, close, view and list, with labels;
- `pr` create, view, list and close;
- `api user`, `api graphql`, a reviews read and post, and a comment edit by id;
- `run list` and `auth token`, with and without `FAKE_GH_NOAUTH`;
- `FAKE_GH_FAIL=all`, `FAKE_GH_FAIL_AFTER`, `FAKE_GH_FAIL_PR`, and an argv the fake doesn't model.

The test asserts the same exit, stdout, stderr and state file, `calls` included. It fails on the first difference.

R2. **Stdin is read only where the fake reads it.** The function reads its input only for the calls that take one: issue create, edit and comment, pr create and edit, a review post, and a comment edit. So the PATH wrapper never waits on a stdin the caller didn't give. Check: in `test_both_transports_answer_alike`, every argv that takes no input is called in-process with a reader that fails the test if it is called.

R3. **The stand-in sits at the one seam, on every copy.** Take a test that uses the `gh` fixture and isn't marked `real_gh`. Every `Tracker._gh` call it makes, on the GitHub tracker of any loaded copy of `sdlc.py`, is answered in the test's own process and starts no process. That covers trackers made through `tracker()`, through `upstream_tracker()`, through another test module's copy, and after `_TRACKERS` is emptied (as `tests/in_process.py` empties it before each call). Check: `test_a_tracker_call_starts_no_gh_process`. It uses the `gh` fixture with `subprocess.Popen` patched to refuse any argv whose first element is `gh`, then:
- creates, views and lists an issue, and lists pull requests, through this file's copy and through `test_pull_request`'s copy;
- calls `upstream_tracker()` and its `login()`;
- empties `_TRACKERS` and asks again.

It fails if any of these starts a process.

R4. **The stand-in answers only where a process would reach this test's fake.** It answers when `shutil.which("gh")`, read at call time, resolves to the script the fixture wrote. Otherwise it calls the module's own `_gh` unchanged. So a PATH with no `gh` raises the `OSError` that `_read()` words, and a PATH naming another `gh` reaches that one. The fixture still writes the PATH script for every test, and `shutil.which` is never patched by it. Check: `test_the_stand_in_answers_only_for_the_fixtures_gh`. With `gh` and PATH set to a folder holding only `git`, `proposal()` is `unknown` with a `failed:` reason. With PATH naming a second stand-in script that logs its argv, the call reaches that script. The existing tests that hide `gh` (`tests/test_archive.py`'s `_no_gh`, `tests/test_pull_request.py:812`) pass unchanged.

R5. **The answer has the shape `_gh` returns from a process.** It is a `subprocess.CompletedProcess` with:
- `args` equal to `["gh", *args]`;
- the fake's exit code;
- stdout and stderr exactly as the fake printed them, `print`'s trailing newline included, each passed through the tracker module's own `_text()`.

An argument `subprocess.run` would refuse (not a `str`, `bytes` or path-like) raises the `TypeError` it would. A path-like or `bytes` argument reaches the fake as the text a process would see. The stand-in ignores `timeout`: R8 makes sure no in-process call can wait. Check: `test_both_transports_answer_alike` compares at the `_gh` level, the module's own `_gh` against the stand-in, so `args` and the decoded streams are compared too. `test_a_bad_argument_is_refused_as_a_process_would` passes an `int` and asserts the same `TypeError` from both.

R6. **A fault inside the fake is a process's fault, never the tracker's.**
- An exception raised while answering gives exit 1 with its traceback on stderr. The state is left unsaved, as a crashed process leaves it.
- An argv the fake doesn't model gives exit 2 with `unexpected:` on stderr.
- Neither raises inside the tracker.

Check: `test_a_fault_in_the_fake_is_an_exit`. An `issue edit` of a number the state lacks returns exit 1 with `Traceback` on stderr, raises nothing, and leaves the state file's `calls` as they were. The unmodelled argv is in R1's list.

R7. **One state file, under one lock.** The state file named by `FAKE_GH_STATE` stays the one store for both transports. An in-process answer loads, changes and saves the state under one lock held for the whole answer. It saves by replace, through a temporary name unique to the process and the thread. Every `FAKE_GH_*` name is read from `os.environ` at call time, so a re-pointed `FAKE_GH_STATE` and an in-process `sdlc.py` call's swapped environment are both honoured. The `git rev-parse` under `FAKE_GH_REMOTE` stays a git process. Check: `test_threads_share_one_state`, where two threads each make 50 in-process `issue create` calls on one state and the state ends with 100 issues and 100 calls. `test_register_github.py`'s re-pointing test, the tests that write the state directly, and those that assert on `calls` after real children all pass unchanged.

R8. **A hang knob fails the test in-process.** An in-process call that would hang is one of two cases: `run list` with `FAKE_GH_SLEEP` above 0, or a `pr` call while the file `FAKE_GH_HOLD_PR` names exists. Such a call waits for nothing. It answers exit 1 with stderr naming the `real_gh` marker and `REAL_GH_TESTS`, and records a refusal. The `gh` fixture's teardown fails the test while any refusal is recorded, naming the test and the marker, whatever the test itself asserted. Check: `test_a_hang_knob_in_process_names_the_marker` sets each knob and asserts the call returns at once with that exit and text. It then calls the teardown's check directly and asserts that it fails, naming the marker. Last, it clears the refusals so its own teardown passes.

R9. **Undone at teardown, and loads nothing.** The stand-in is installed through the test's `monkeypatch`. It wraps `_tracker_module` on each loaded copy of `sdlc.py`, found as `_scripts_that_read_memory()` finds copies (here by `_tracker_module`). It sets `Tracker._gh` on each module that function returns, and only while `Tracker._gh` is still the module's own definition. So a test's own `_gh` (`tests/test_upstream.py`'s `_logged_in`) is never overwritten by a later `_tracker_module` call. Installing it loads no tracker module. Check: `test_the_stand_in_is_undone_and_loads_nothing`. Inside its own `pytest.MonkeyPatch.context()` it installs the stand-in and asserts `_TRACKERS` is unchanged. It sets a `_gh` of its own, asks `_tracker_module` again and asserts the test's own `_gh` still stands. After the context exits, it asserts each copy's `_tracker_module` and each module's `Tracker._gh` are the originals.

R10. **A named set keeps a real `gh` process.** `pyproject.toml` declares a `real_gh` marker. `REAL_GH_TESTS` in `tests/fake_gh.py` names the tests that carry it, and the `gh` fixture installs no stand-in for them: their `gh` is the PATH script alone. The set covers what only a process proves: a limit that kills one, the environment a process is given, a `gh` run only by a child process, and the transports compared. It is exactly these:
- `test_base_ci.py::test_a_hanging_gh_is_unknown`
- `test_pr_reading.py::test_a_proposal_that_times_out_or_won_t_start_is_unknown`
- `test_pr_reading.py::test_a_failed_reading_is_said_and_kept` (the whole function: its `hangs` case is the one that needs it)
- `test_pr_reading.py::test_every_read_of_a_run_shares_one_limit`
- `test_pr_reading.py::test_a_poll_never_waits_for_github`
- `test_adoption.py::test_a_change_closing_an_issue_lands_with_its_closes_line`
- `test_adoption.py::test_the_plugins_own_pull_request_is_proposed_through_both_handoffs`
- `test_adoption.py::test_the_plugins_own_merged_pull_request_finishes_through_both_handoffs`
- `test_remote_gate.py::test_every_gh_call_names_github_com`
- `test_remote_gate.py::test_a_signal_cancels_and_removes_the_ref`
- `test_fake_gh.py::test_both_transports_answer_alike`
- `test_remote_gate.py::test_the_gate_stub_answers_alike_both_ways` (R12)

Check: `test_the_real_gh_set_is_named` reads every `tests/test_*.py` that mentions `real_gh`, and asserts that the functions decorated `pytest.mark.real_gh` are exactly `REAL_GH_TESTS`. It fails on a mark with no name or a name with no mark. `test_both_transports_answer_alike` also asserts that its tracker's `_gh` is the module's own.

R11. **The tracker's `gh auth token` call goes through `_gh`.** `readiness()` in `scripts/trackers/github.py` asks `self._gh("auth", "token")`, as `upstream_unavailable()` already does, and reads only its exit. The only list literal starting `"gh"` handed to a `subprocess` call in that file is the one in `_gh`. Check: `test_readiness_asks_through_gh_alone`. With `gh` and `subprocess.Popen` refusing `gh`, `readiness()` says `ok`, and `missing` under `FAKE_GH_NOAUTH`. `test_every_gh_process_the_tracker_starts_is_gh_s` walks the file's AST and fails on a second such call.

R12. **The remote gate's own fake runs in-process too, from its test file.** With the `world` fixture and no `real_gh` mark, `remote_gate.Gate.gh` is answered in the test's process by the same stub body the shim runs: one function in `GH_STUB`'s text, run as a script by the shim and called directly in-process. The in-process call takes the environment the call is given (`self.env`). It writes the same `GH_LOG` line and `.host` line, and moves the same per-kind counters beside `GH_PLAN`, so `_gh_calls()` reads one list whichever transport made the calls. The answer is a `CompletedProcess` whose streams are read as `_call`'s text mode reads them (`\r\n` and `\r` as `\n`). It answers only where `shutil.which("gh", path=self.env["PATH"])` resolves to the world's shim, and calls the real `Gate.gh` otherwise. A plan answer with `sleep` above 0 is refused as in R8 and fails the test at teardown, naming the marker. The shim stays on PATH for every test, so `Gate.net`'s `gh auth git-credential` helper and `read_billing()`'s own `gh` calls stay real processes. `tests/remote_gate.py` is not edited. Check, both in `tests/test_remote_gate.py`:
- `test_the_gate_stub_answers_alike_both_ways`: one plan and one list of `Gate.gh` argvs, through the shim and in-process, give the same answers, log lines and counters.
- `test_a_gate_run_starts_no_gh_process`: a passing `_gate` run with `subprocess.Popen` refusing an argv starting `gh` exits 0 and logs its calls.

R13. **The new module is reached as the gate's.** `tests/fake_gh.py`, imported by `conftest.py`, is in `REACHES_ALL` in `tests/impact_gate.py`. Check: the existing `test_every_gate_module_reaches_all`.

R14. **No test is renamed, merged or deleted.** Every `def test_` name defined in a `tests/` file at the merge base is still defined in the same file, and every parametrize id there is unchanged. Check: the `checks.md` section `## No test renamed, merged or deleted`.

R15. **The contributor doc says where the fake answers.** `docs/CONTRIBUTING.md`'s offline sentence (line 89) says three things: the fake `gh` answers in the test's own process behind `Tracker._gh`; it is still a script on `PATH` for child processes; and the `real_gh` set (`REAL_GH_TESTS`) keeps a process. Check: the `checks.md` section `## CONTRIBUTING says where the fake answers`, which greps that file for `Tracker._gh` and `real_gh`.

R16. **The sensitive gate helper is untouched.** `tests/remote_gate.py` has no diff against the merge base. Check: the `checks.md` section `## tests/remote_gate.py is unchanged`.

## Design

**`tests/fake_gh.py` (new, stdlib only).** It is loaded two ways: imported by name from `conftest.py`, and by path from the wrapper, under whatever `python3` the wrapper's `#!/usr/bin/env python3` finds, as today's script is. It holds:

- `answer(args, read_stdin, env, hang) -> (code, out, err)`. This is today's `FAKE_GH` body with its process edges replaced:
  - `done()` raises a private exit carrying the code, instead of calling `sys.exit`;
  - `print(...)` and `print(..., file=sys.stderr)` write to two buffers, each value as `print` would write it, trailing newline included;
  - `sys.stdin.read()` and `json.load(sys.stdin)` call `read_stdin()`;
  - `os.environ` becomes `env`;
  - `pr_waits()` and the `FAKE_GH_SLEEP` sleep call `hang(kind, seconds_or_path)`.

  The wrapper passes a `hang` that waits as today. The stand-in passes one that records the refusal and answers exit 1 naming `real_gh` (R8). This is the only place the two transports differ. Any other exception is caught at the top and becomes exit 1 with `traceback.format_exc()` on stderr and nothing saved (R6). State reads and writes use `encoding="utf-8"`, writes `newline="\n"`, and the temporary name carries the pid and the thread id (R7).
- `_LOCK`, a `threading.Lock` held around each in-process `answer` (R7). The board reads pull requests on a thread (`scripts/board.py`), and two in-process answers must not interleave a load and a save. Between processes, the replace keeps today's behaviour.
- `stand_in(monkeypatch, script, copies)`. For each copy of `sdlc.py`, it sets `_tracker_module` to a wrapper that calls the copy's own loader. If the returned module's `Tracker.__dict__["_gh"]` is still the module's own function, the wrapper keeps that function and sets, through `monkeypatch`, a `_gh(self, *args, stdin=None, timeout=None)` that does the following:
  1. Checks the argument types as `subprocess.run` would (R5).
  2. Calls the kept original unless `shutil.which("gh")` resolves to `script` (R4).
  3. Under `_LOCK`, calls `answer(args, lambda: stdin or "", dict(os.environ), refuse)`.
  4. Returns a `CompletedProcess(["gh", *args], code, mod._text(out.encode()), mod._text(err.encode()))`.

  The loader wrapper returns the same module object, so `_TRACKERS` and every patch a test makes through the loader (`tests/test_pr_reading.py:295`) see the one module.
- `REAL_GH_TESTS`, a `frozenset` of `file::function` names (R10), and `refused()` / `check_refusals()` for the fixture's teardown (R8).

**`tests/conftest.py`.** `FAKE_GH` becomes the wrapper's text: it loads `tests/fake_gh.py` by its absolute path, written in at fixture time, and calls `answer(sys.argv[1:], sys.stdin.read, dict(os.environ), wait)`. It writes `out` and `err` and exits with the code. The `gh` fixture takes `request`. It writes the wrapper and sets PATH, `FAKE_GH_STATE` and the `delenv`s exactly as today, and returns the same reader. Unless the test carries `real_gh`, it calls `fake_gh.stand_in(...)` with the copies found by a walk shaped like `_scripts_that_read_memory()`, keyed on `_tracker_module`. A finalizer runs `check_refusals()`. Two loads go round the loader and stay as they are: `tests/test_base_ci.py:31`, used for constants and pure functions, and `tests/test_windows.py:232`, the byte-for-byte test of `_gh` through a real pipe. A copy of `sdlc.py` loaded inside a test, after the fixture ran, isn't wrapped; its calls reach the PATH script, which is slower but just as correct.

**`scripts/trackers/github.py`.** In `readiness()`, the `subprocess.run(["gh", "auth", "token"], capture_output=True)` call becomes `self._gh("auth", "token")`. Only the exit is read. The call now runs in `self.home`, and its token output is decoded and dropped, as before. A missing `gh` raises `FileNotFoundError` from `subprocess.run` either way, so `cmd_readiness()` sees no difference.

**`tests/test_remote_gate.py`.** `GH_STUB` becomes a function `stub(args, env, hang) -> (code, out, err)` plus a `__main__` block that calls it with `sys.argv[1:]` and `os.environ`. The file is still written to `gh_stub.py` for the shim, and its text is compiled once at import for the in-process side. The `world` fixture takes `request` and, unless the test carries `real_gh`, sets `remote_gate.Gate.gh` through `monkeypatch` to a stand-in per R12. It keeps the real `Gate.gh` for the fallback. The existing test that wraps `Gate.gh` (`:1084`) captures the stand-in and still works. The signal tests run `remote_gate.py` as a child, so they reach the shim whatever the parent does. Their mark says so and pins it.

**`pyproject.toml`** gains `real_gh: runs gh as a real process, which every other test using the gh fixture or the remote gate's world answers in-process (tests/fake_gh.py)`. **`tests/impact_gate.py`** adds `tests/fake_gh.py` to `REACHES_ALL`. No `tests/` module that `test_land.py`, `test_train.py` or `test_retro.py` imports by name changes, so `tests/round_gate.py` is untouched.

**Edge cases.**
- A test that re-points PATH mid-test to hide `gh` reaches the real `_gh` and its `OSError` (R4).
- A test that writes the state file while an in-process answer runs sees it whole, through the replace.
- An in-process `sdlc.py` call (`tests/in_process.py`) swaps `os.environ` and empties `_TRACKERS`. The stand-in reads the swapped environment, and the loader wrapper patches the freshly loaded module.
- `tests/in_process.py`'s `_Guarded` still refuses script processes. It never sees a `gh` process from the stand-in.
- A converted test that leaned on a hang now fails, naming the marker (R8), instead of passing without waiting.

**Boundaries.**
- *Always:* a stand-in undone at teardown; the PATH script on PATH; the state file as the one store.
- *Ask first:* any change to what a user's command sends to GitHub, which is none here.
- *Never:* a helper in `scripts/`, an edit to `tests/remote_gate.py`, a renamed or deleted test, a `gh` call the stand-in answers where a process would have reached another `gh`.

Another seed's timing work shortens the limits of the same four `tests/test_pr_reading.py` tests. Whichever lands second keeps their names as they are.

## Contracts touched

- **Core never calls `gh` itself** (`test_core_never_calls_gh_itself`). The stand-in lives in `tests/`. `scripts/trackers/github.py` keeps the `"gh"` literal in `_gh` and `_read`, so the test's own assertion that the tracker holds it still passes. No core module changes.
- **A module in `scripts/trackers/` is an archive target** (`test_archive_targets_are_the_tracker_modules`). No module is added there.
- **`[review] sensitive`.** `scripts/trackers/` is edited (R11), so the change gets the deep review. `tests/remote_gate.py` is sensitive and is not edited (R16). Its seam for billing is turned down below.
- **Scripts run on Windows.** `tests/fake_gh.py` imports nothing platform-only, writes its state with `encoding="utf-8"` and `newline="\n"`, and starts no process but the git call it already makes. The PATH wrapper stays a shebang script, so the gh tests that skip on Windows still skip. Marking converted tests `portable` is left to another seed.
- **In-process mode** (`tests/in_process.py`). Its environment swap, its stream swap and the `RESET` of `_TRACKERS` are unchanged. The stand-in is placed at the loader so it survives the reset, and it reads the environment at call time.
- **`REAL_PROCESS_TESTS` and `real_processes`** are untouched. `real_gh` is a separate marker with its own pin, since `test_the_boundary_set_is_named` reads only `test_train.py` and `test_land.py`, and none of those 18 tests uses the `gh` fixture.
- **The gate's own modules reach all** (`test_every_gate_module_reaches_all`). `tests/fake_gh.py` joins `REACHES_ALL` (R13).
- **Nothing about a project.** The fake's data stay neutral (`o/r`, `001-thing`). The spec and the code cite no report path outside the repo.
- **Design rule, a prescription added.** The `real_gh` marker and its pin tell a test author something. The intent says why no fact or tool would do: a timeout test moved in-process by mistake would pass without ever timing out. R8 makes that failure loud as well.

No invariant needs to change.

## Alternatives rejected

- **Running the fake's script text in-process** by swapping `sys.argv`, the streams and `SystemExit`. Three test findings proposed it. It is unsafe because the board reads pull requests on a thread while another thread may hold the swapped streams. A function that takes its inputs and returns its outputs has no shared process state to swap.
- **Patching `subprocess.run` globally for an argv starting `gh`.** This would catch `readiness()` and direct test calls without the tracker edit. But the intent puts the seam at `Tracker._gh`, and this route would have to emulate `subprocess.run`'s whole contract (bytes or text, `check`, `timeout`, `env`, `Popen` users) on every one of about 556,000 git calls, where `_gh` already reduces a run to three values. It would also catch the remote gate's shim and `read_billing()`.
- **Making `which("gh")` say found, or dropping the PATH script.** This is the subtraction. `unavailable()` must stay true to PATH for the tests that hide `gh` (`tests/test_archive.py:321`, `tests/test_pull_request.py:812`, `tests/test_pr_reading.py:390`). Real children (`uv run --script` in `tests/test_adoption.py` and `tests/test_factory_seed.py`) and the direct call at `tests/test_record_pull_request.py:1090` need a `gh` on PATH.
- **Each test file handing its module in.** `tests/test_register_github.py:683` drives `test_pull_request`'s copy inside its own test, so the fixture must find every copy. The walk costs a few milliseconds of setup, paid only by tests that use `gh`.
- **Marking only the `hangs` case** of `test_a_failed_reading_is_said_and_kept`. That would need `FAILURES` rebuilt as `pytest.param`s and a pin that reads parameter marks, not decorators. The other three cases make a handful of `gh` calls, so marking the whole function costs well under a second.
- **Switching one file at a time, opting in.** The notes suggested a build order starting with `tests/test_register_github.py`. The fixture switches every test at once. `test_both_transports_answer_alike` and the suite's own assertions on `calls` and outcomes do the comparing. A builder may still convert and check file by file, but no requirement or code path depends on it.
- **A faster fake process** (a compiled fake, a lighter interpreter start). It keeps the process and most of its cost.
- **A real in-process wait for the hang knobs** (a timer thread standing in for `subprocess.run`'s timeout). It would prove nothing about a process being killed, which is what those tests are for.
- **A seam for `read_billing()`.** It would edit `tests/remote_gate.py` (its own `subprocess.run`), a `[review] sensitive` file. The billing reads stay on the shim.
- **Fewer `gh` calls in the product** (a blind `gh label create` per label, one `gh issue list` per label per register reading, a tracker rebuilt at each call site). These change what a person's command sends to GitHub, and they save the suite no processes once this change lands. They are a possible later seed, judged on run time alone.
- **Extracting planners from the tracker.** The skeptic's verdict was that it does not hold: the tracker already takes a dict, and `tests/test_pull_request.py` builds one on a bare folder 22 times.
- **Landing the `gh auth token` fix first, on its own.** The notes recommended this. The intent's Outcome lists it in this change, and it is one line routed through an existing function. Until it lands, `tests/test_readiness.py`'s three `gh` cases would stay on processes.
- **Leaving the remote gate's fake to a later change after a re-measure.** The notes recommended this. The intent's Affected names `tests/test_remote_gate.py`, and its Outcome counts all 16,484 starts down to the named set and real children, which can't hold with 656 shim calls left.

## Verification

Run unattended:

- `./check.sh`: green, with ruff, the formatter, `pytest --static`, the full pytest run and `claude plugin validate --strict` passing, and nothing collected as zero.
- `uv run --group dev pytest -q tests/test_fake_gh.py tests/test_remote_gate.py tests/test_readiness.py`: all pass.
- `uv run --group dev pytest -q -m real_gh -n auto --dist worksteal`: the named set alone passes. The 12 functions collect to 16 items, counting the parametrized cases (four for `test_a_failed_reading_is_said_and_kept`, three for the signal test, two for the squash and rebase adoption test).
- `uv run --group dev pytest -q tests/test_pr_reading.py tests/test_base_ci.py`: the hang tests still take their seconds and pass, so a timeout is still proven.
- The three `checks.md` sections (R14–R16) exit 0 through ship's or the landing's `accept`.

The person's (a measurement on a quiet machine; it is not a requirement's check):

- Re-run the full suite with the spawn profiler from the 2026-12-29 test-speed review (the review's measuring pytest plugin, kept outside the repo), on the same machine and the same 18 cores, and compare with that run. Healthy output looks like this:
  - `gh` processes fall from 16,484 to the named set's own calls plus those of real children.
  - Child processes fall from 576,501 by about 16,000: about 15,500 from the tracker's fake and up to 656 from the remote gate's shim.
  - Git processes in the 1,120 cases stay at 147,448. A move there means a test changed behaviour.
  - Test-seconds fall by roughly 650 s of the 8,171.
- On the remote runners (`./check.sh --remote`, which spends runner minutes), compare each file's seconds in the gate's kept times with the review's (`test_pull_request.py` 171.2 s, `test_register_github.py` 98.4 s). The estimate across the five findings was about 117 s of 3,009 test-seconds, and it overlaps the shared-setup findings.
- `TRAIN_GIT_BOUND`, `READING_GIT_BOUND` and `STEP_GIT_BOUND` in `tests/test_train.py` count git and should not move.

