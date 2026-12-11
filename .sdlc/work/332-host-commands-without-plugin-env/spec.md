---
id: 332
slug: host-commands-without-plugin-env
kind: spec
created: 2026-12-11
updated: 2026-12-11
---

# 332 — A host's commands run in the person's environment, not the plugin's own · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

1. **R1. One rule, `host_env()`, in `scripts/sdlc.py`.** It returns a copy of the environment (by default `os.environ`). When the running interpreter is in a virtual environment (`sys.prefix` differs from `sys.base_prefix`), the copy leaves out two things. First, `VIRTUAL_ENV`, but only when it names that environment. Second, every `PATH` entry inside that environment: the environment itself or a folder under it. Everything else is kept exactly as it was. That covers the other `PATH` entries in their order, empty entries included, a `VIRTUAL_ENV` naming any other folder, and every other variable (`UV_*`, `PYTHONPATH` and `SDLC_CPUS` included). Outside a virtual environment the copy equals what it was given. The environment, prefix, base prefix and platform can each be passed in, so the rule is testable without the real interpreter. A `portable` test in `tests/test_windows.py` uses POSIX path shapes and fails without the function. It covers these cases: the env's `bin` stripped from the front of `PATH`; the same `bin` deeper in `PATH` also stripped; a person's own venv `bin` and `VIRTUAL_ENV` kept; nothing in a venv means nothing changed; and a path that only starts with the prefix as text (`/x/env-other/bin` against `/x/env`) kept.
2. **R2. Windows path shapes.** With the platform given as Windows, `host_env()` handles `PATH` like this: it splits on `;`, removes the env's `Scripts` folder, matches without regard to case or slash direction, and finds the variable however its name is cased (`Path` or `PATH`). A `portable` test feeds it `C:\Users\u\AppData\Local\uv\cache\environments-v2\sdlc-abc\Scripts`-shaped entries, in mixed case and with forward slashes. It runs on POSIX in CI and in the Windows job, and fails without the change.
3. **R3. Pinned copies.** `plugins/factory/scripts/factory.py` and `scripts/trackers/command.py` each keep a copy of `host_env()`, since neither may import `sdlc.py`. Tests in `tests/test_windows.py` pin each copy to `sdlc.py`'s with `_function()`, as `_sh` and `_utf8_streams` are pinned. A copy that differs fails.
4. **R4. Every core host command takes it.** Every `subprocess.run` or `subprocess.Popen` call in `scripts/` (including `closing.py`, `retro.py` and `trackers/command.py`) whose argv is `_sh(...)` or `sdlc._sh(...)` passes `env=` built from `host_env()`. It can be bare (`host_env()`, `sdlc.host_env()`) or the first entry a dict unpacks, with values over it. Today that is `cmd_lookup`'s command, `cmd_accept`'s checks, the hand gate's check (with `SDLC_CPUS` over it), the cases' `scope` and `run`, `after_bump`, `prepare`, `release.publish`, retro's `_evidence()`, close's `close_cleanup`, and the command tracker's `archive.command`. An AST test in `tests/test_modules.py`, modelled on `test_every_host_command_gets_child_env`, lists any such call without it and fails. It also fails when it finds fewer of them than that list.
5. **R5. The script's re-runs of itself start clean.** `closing.py`'s `_handoff()` and `sdlc.py`'s `_run_own()` build their child's environment from `host_env()`, with their own markers over it. A host command the child runs then never sees the parent's environment behind the child's own. The R4 test also asserts these two.
6. **R6. `child_env()` starts from `host_env()`.** With `sys.prefix` and `sys.base_prefix` monkeypatched to a fake environment, and `PATH`/`VIRTUAL_ENV` naming it, neither `child_env()` nor `child_env(2)` holds that environment's `bin` or its `VIRTUAL_ENV`. Everything `test_child_env_drops_the_markers_and_sets_the_share` and the `ROUND_ENV` test assert still holds. A new test in `tests/test_autopilot.py` beside those fails without the change.
7. **R7. `factory.py`'s `_sdlc()` starts from `host_env()`.** It then drops `UNSET_FOR_SDLC` as today. `sdlc.py`, started under its own `uv` environment, then sees no trace of the factory's environment on `PATH`. A test captures the `env=` that `_sdlc()` passes (stubbing `subprocess.run` and `sdlc_path()`) and asserts that the fake factory env's `bin` is absent, `VIRTUAL_ENV` is absent and `SDLC_OWN_SCRIPT` is set only when pinned. It fails without the change.
8. **R8. End to end, as `uv run --script` starts it.** A test in `tests/test_adoption.py` starts `scripts/sdlc.py` by `uv run --quiet --script` in a bare scratch repo, with `VIRTUAL_ENV` dropped as the file's other runs do. Its `PATH` begins with a temp folder holding an executable `python` that prints a fixed marker. The repo's host command calls a bare `python`: the hand gate's `[commands] check`, or an `accept` check, whichever the file's existing scaffolding reaches more simply. The test asserts the marker appears in the output. Without the change, `uv`'s own environment's `python` comes first on `PATH` and the marker doesn't print, so the test fails. POSIX only (a shebang fake). R2 covers the Windows shapes.
9. **R9. The gate's record names the interpreter.** Each attempt that `factory.py gate` and `sdlc.py gate` record gains one line, `Python: <path>`. The path is the first `python`, else `python3`, that the `PATH` of the environment given to the check finds. It is written through the record's `_placeholders()`, as the output is, or as `Python: none on PATH`. The line sits after `Exit:`. `read_gate_file()` and `factory_records.read_gate_attempts()` read every other field as before. `test_the_record_is_the_factorys_shape_line_for_line` (`tests/test_hand_gate.py`) still passes with the new line in both records. A new test asserts the line names the fake `python` put first on `PATH`, and reads `none on PATH` when `PATH` holds no Python. It fails without the change.
10. **R10. The docs say it.** `docs/REFERENCE.md` gets a short paragraph: every host command the plugin runs, and every agent session, gets the environment it was started in, minus the plugin's own virtual environment (its `VIRTUAL_ENV` and its `PATH` entries), so a bare `python` is the person's. It sits beside *The machine's share*. The paragraph also says the gate record's `Python:` line names the interpreter the check found. In `plugins/factory/README.md`, the `child_env()` paragraph says the same, and so does `AGENTS.md`'s sentence on `child_env()`. `test_modules.py`'s check that the README and `AGENTS.md` name `child_env()` (293 R12) is extended to require `host_env()` too, and fails without the edit.

## Design

**What "the plugin's own environment" is.** It is the folder `sys.prefix` names when `sys.prefix != sys.base_prefix`. I checked how `uv run --script` starts each script. It builds a cached environment for the script's PEP 723 block, runs the script with that environment's interpreter, sets `VIRTUAL_ENV` to it and puts its `bin` (on Windows, `Scripts`) first on `PATH`. So the running interpreter knows the one folder to take out, with nothing guessed from `PATH`'s shape. No folder is matched by holding a `pyvenv.cfg`: that would also strip a person's own venv. Paths are compared after `normpath` and `normcase` (the `ntpath` or `posixpath` flavour that matches the given platform), and as whole components only: `<prefix>` itself or `<prefix><sep>…`, never a text prefix. That is REVIEW.md's *path compared as text* failure, designed out.

**A person's own virtualenv.** If the person had a venv active before the plugin ran, that venv's `bin` is on `PATH` behind uv's entry. `host_env()` keeps it, so once the plugin's entry is gone, a bare `python` is theirs again. Their `VIRTUAL_ENV` value is a different matter. `uv` overwrote it before the script's first line ran, so the script never sees the old value and can't hand it back. The rule drops `VIRTUAL_ENV` only when it names the plugin's environment. In every case where `VIRTUAL_ENV` survives to the script naming the person's folder (a script run by a bare interpreter, `_script_cmd()`'s fallback with no `uv`), it reaches the command untouched. This is the one place the intent's constraint can't be met in full. It is listed for the person below.

**Where it's applied.**
- In core, `host_env()` sits in `sdlc.py` beside `_sh()`. `closing.py` and `retro.py` reach it through their live binding as `sdlc.host_env()`. `trackers/command.py` keeps a pinned copy, as it does for `_sh`.
- Each `_sh(...)` call site passes `env=host_env()`. The hand gate's call becomes `{**host_env(), SDLC_CPUS: …}`. Call sites that passed no `env=` until now (they inherited `os.environ`) now pass one.
- `_handoff()` and `_run_own()` build from `host_env()` too. In this repo, a close hands off to another copy of `sdlc.py`, often under another uv environment. Without this, the child's `close_cleanup` would see the parent's `bin` behind its own and still find the wrong `python`.
- In the factory, `child_env()`'s first line becomes `host_env()` in place of `os.environ`, and the rest is unchanged. All five host children (`_run_check`, `_claude`, `_run_setup`, `_serve`, `shots`) already take `child_env()`, and `test_every_host_command_gets_child_env` already fails on a sixth that doesn't.
- `_sdlc()` builds from `host_env()` and then drops `UNSET_FOR_SDLC`. That way the `accept` and `ship` that `sdlc.py` runs for a landing don't inherit the factory's environment behind `sdlc.py`'s own.
- The loops' own children (`run_step`, `_run_one`, `_run_group`) are left as they are. They run `sys.executable`, the same interpreter with the same prefix, so each child's own `host_env()` strips the same folder.

**The gate's `Python:` line.** The script can't tell a check that failed because of its environment from a red build without guessing. A short run and `No module named …` are also what a real missing dependency looks like. So `verdicts` is unchanged. The gate records the interpreter instead: `shutil.which("python", path=<the env's PATH>)`, else `python3`, worked out before the run from the same `env` the check is given. This is an approximation of what the host's `sh` finds: on Windows, Git's `sh` searches its own translation of `PATH`. The record says "the `python` this `PATH` finds first", never "the interpreter the check ran". With the plugin's environment stripped, the failure in #331 can't happen. The line exists so that a host's own missing interpreter shows at a glance in the record and in the tail the builder is shown. It is one extra line in each attempt and changes no field a reader parses. The hand gate writes the same line, since the two records are pinned line for line.

**Edge cases.**
- An empty `PATH` entry (the current folder, on POSIX) is kept.
- An entry repeated elsewhere in `PATH` is removed everywhere it is inside the plugin's environment, and nowhere else.
- A `PATH` that is absent stays absent.
- On Windows, the variable is looked up case-insensitively and written back under the name it had.
- `_sh()` still finds `sh` from the script's own `PATH` (an absolute path in the argv), so the strip can't hide Git's `sh`.
- `uv`, `git`, `claude` and `gh` aren't inside the plugin's environment, so an agent session and the plugin's own `uv run --script` calls find them as before.

**Boundaries.**
- *Always:* every host command and agent session gets `host_env()`'s environment, and every gate attempt records its `Python:`.
- *Asks first:* nothing new. No WAIT changes, and no command runs that didn't before.
- *Never:* adds or reorders a `PATH` entry, removes a variable other than a `VIRTUAL_ENV` naming the plugin's environment, starts a command a new way (no `shell=True`, no new interpreter, no `env -i`), or changes what `verdicts` decides.
- Out of scope: a `start` warning and any change to how skills call the scripts.

## Contracts touched

- **The scripts run on Windows** (`tests/test_windows.py`). `host_env()` imports nothing platform-only. `ntpath` and `posixpath` exist on every platform and are chosen by the platform argument. Every call site keeps its `encoding="utf-8"` and `errors="replace"`, and no `shell=True` is added. R1 and R2's tests are marked `portable`, so CI's Windows job runs them.
- **`child_env()` is the one builder of a factory host command's or agent's environment (293 R8).** It stays the one builder. `host_env()` is what it starts from, not a second builder. `test_one_env_builder` bans only `share_env` and `agent_env`, and `test_every_host_command_gets_child_env` is unchanged.
- **The loops' markers stay out (216 R2, 321 R5).** `child_env()` still drops `AUTOPILOT_RUN_ENV`, `TRAIN_RUN_ENV` and `ROUND_ENV` after `host_env()`. `loop_env()` and `take_markers()` are untouched.
- **`factory.py` never imports `sdlc.py`, and a tracker never imports either.** Each keeps a copy, pinned by `_function()` (R3), as `_sh` and `_utf8_streams` are.
- **Modules loaded by path.** `closing.py` and `retro.py` call `sdlc.host_env()` through their binding, so a test's stand-in reaches them, and neither imports it.
- **Logic a permission rule must cover goes in the script.** All of this is in the scripts. No skill's bash and no `allowed-tools` rule changes.
- **The read-only list's rule that `preflight` and `land-check` run a host's `[cases] scope` unprompted.** The same command runs from the same tree. Only the plugin's own environment leaves it, so nothing new runs without a prompt.
- **`[review] sensitive`.** The change edits `scripts/closing.py` (`_handoff()`), which this repo's config names as sensitive, so ship's review goes deep there. `landing.py` is untouched.
- **What a host already has means (SDLC.md, *Always Tier 2*).** The gate record gains a line. No existing line or field changes meaning, and readers skip lines they don't know (`read_gate_file()`, `read_gate_attempts()`). This is additive.
- **This repo's own gate, cases and landing behave as today.** `./check.sh` and `./round-check.sh` call `uv run --group dev` (or `uv`), which isn't inside the plugin's environment. One behaviour does change under pytest. The suite runs in the dev `.venv`, which is the running interpreter's environment, so a test's host command that named a bare `python` would now get the machine's. I checked: no test runs a host command with a bare `python` today. Fixtures that need one use `sys.executable`. The plan's tests keep to that.

No invariant needs to change.

## Alternatives rejected

- **Strip only `VIRTUAL_ENV`.** `UNSET_FOR_SDLC` already does this for `_sdlc()`. It doesn't help: `python` is found by `PATH`, not `VIRTUAL_ENV`.
- **Restore the person's original environment.** This would mean a wrapper that saves `PATH` and `VIRTUAL_ENV` before `uv` starts the script. Every skill's call is literally `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/<script>`, pinned by `tests/test_skills.py` and matched by permission rules. A wrapper would change every call and every rule to recover one variable.
- **Strip any `PATH` folder whose parent holds a `pyvenv.cfg`.** That takes out the person's own venv too, which is exactly what they meant their bare `python` to find.
- **Strip every `UV_*` variable.** Those are the person's (`UV_CACHE_DIR`, `UV_INDEX_URL`), and their commands may rely on them. `uv` reads them; it doesn't set them to point at the script.
- **Run host commands with `env -i`, a login shell, or a fixed `PATH`.** That changes everything else the person's shell gives a command and starts commands a new way, which the intent's constraints forbid.
- **Have `verdicts` read a red gate as an environment failure** (seconds under a threshold, `No module named`, an interpreter under `uv`'s cache in the output). A real missing dependency in the build looks the same, so this guesses. A wrong guess either withholds a fix the builder could make or spends one it can't. Once the environment is stripped, the plugin-caused case can't happen, and the `Python:` line covers the rest.
- **A `start` warning when the check's first word resolves inside the plugin's environment.** Once `host_env()` is applied, nothing does, except a host command naming that folder by absolute path, which is the host's choice. A warning would only cover the bug this change removes.
- **Change `_sh()` to take the environment.** That would bundle two concerns into a pinned copy that `trackers/command.py` also keeps, and would hide the `env=` from the AST check that proves each site uses it.

## Verification

- `./check.sh`: ruff, the format check, pytest and `claude plugin validate --strict` all pass. Healthy output ends with pytest's `passed` line and no failures, and the validate reports no errors.
- `uv run --group dev pytest -q -m portable`: R1–R3's tests run and pass, as CI's Windows job will run them.
- `uv run --group dev pytest -q tests/test_windows.py tests/test_modules.py tests/test_autopilot.py tests/test_hand_gate.py tests/test_adoption.py`: the new tests from R1–R10 pass. Reverting `host_env()` to `return dict(os.environ)` makes R1, R2, R6, R7 and R8 fail.
- `uv run --group dev pytest -q tests/test_hand_gate.py::test_the_record_is_the_factorys_shape_line_for_line`: passes, and both records carry the same `Python:` line.
- The person's, on a host whose `[commands] check` calls a bare `python` (ideally a Windows host, as in #331): run one factory build to its gate. The gate record's `Python:` line names the host's interpreter, not one under `uv`'s cache, and the check runs with the host's packages instead of failing in under a second with `No module named pytest`.

