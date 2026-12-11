# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 77f6901c-55e4-44a3-9220-d8cc4ed90b34
Task: build

### Call 1

Command:
    ls .sdlc/work/332-host-commands-without-plugin-env && cat .sdlc/work/332-host-commands-without-plugin-env/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Restore the person's original environment.** This would mean a wrapper that saves `PATH` and `VIRTUAL_ENV` before `uv` starts the script. Every skill's call is literally `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/<script>`
    - **Strip any `PATH` folder whose parent holds a `pyvenv.cfg`.** That takes out the person's own venv too, which is exactly what they meant their bare `python` to find.
    - **Strip every `UV_*` variable.** Those are the person's (`UV_CACHE_DIR`, `UV_INDEX_URL`), and their commands may rely on them. `uv` reads them; it doesn't set them to point at the script.
    - **Run host commands with `env -i`, a login shell, or a fixed `PATH`.** That changes everything else the person's shell gives a command and starts commands a new way, which the intent's constraints forbid.
    - **Have `verdicts` read a red gate as an environment failure** (seconds under a threshold, `No module named`, an interpreter under `uv`'s cache in the output). A real missing dependency in the build looks the same, so this guesses. A wrong
    - **A `start` warning when the check's first word resolves inside the plugin's environment.** Once `host_env()` is applied, nothing does, except a host command naming that folder by absolute path, which is the host's choice. A warning would
    - **Change `_sh()` to take the environment.** That would bundle two concerns into a pinned copy that `trackers/command.py` also keeps, and would hide the `env=` from the AST check that proves each site uses it.

    ## Verification

    - `./check.sh`: ruff, the format check, pytest and `claude plugin validate --strict` all pass. Healthy output ends with pytest's `passed` line and no failures, and the validate reports no errors.
    - `uv run --group dev pytest -q -m portable`: R1–R3's tests run and pass, as CI's Windows job will run them.
    - `uv run --group dev pytest -q tests/test_windows.py tests/test_modules.py tests/test_autopilot.py tests/test_hand_gate.py tests/test_adoption.py`: the new tests from R1–R10 pass. Reverting `host_env()` to `return dict(os.environ)` makes R
    - `uv run --group dev pytest -q tests/test_hand_gate.py::test_the_record_is_the_factorys_shape_line_for_line`: passes, and both records carry the same `Python:` line.
    - The person's, on a host whose `[commands] check` calls a bare `python` (ideally a Windows host, as in #331): run one factory build to its gate. The gate record's `Python:` line names the host's interpreter, not one under `uv`'s cache, and

    ?? .sdlc/work/332-host-commands-without-plugin-env/
    82e18623 File 2026-12-11-1
    53731549 Release 1.14.0
    9842970c Close 330-agents-shell-on-windows

### Call 2

Command:
    grep -n "_sh(" scripts/*.py scripts/trackers/*.py | grep -v "def _sh" ; echo ---; grep -n "def _sh\|def _run_own\|def _handoff\|def _function\|UNSET_FOR_SDLC\|def child_env\|def _sdlc\b\|def _sdlc(" scripts/*.py plugins/factory/scripts/*.py tests/test_windows.py
Exit: 0
Output:
    scripts/sdlc.py:825:def _sh(command: str) -> list[str]:
    scripts/sdlc.py:964:def _shown(path: Path, root: Path) -> str:
    scripts/sdlc.py:3407:def _short_of_memory() -> bool:
    scripts/sdlc.py:5605:def _shipped(folder: Path) -> bool:
    scripts/sdlc.py:6170:def _ship_marker_path(root: Path, change: str) -> Path | None:
    scripts/sdlc.py:6784:def _run_own(script: Path, argv: list[str]) -> int | None:
    scripts/sdlc.py:8569:def _shipped_refs(rec: dict) -> list[str]:
    plugins/factory/scripts/factory.py:623:def _sh(command: str) -> list[str]:
    plugins/factory/scripts/factory.py:5452:def _short_of_memory() -> bool:
    plugins/factory/scripts/factory.py:5671:def child_env(jobs: int | None = None) -> dict[str, str]:
    plugins/factory/scripts/factory.py:8266:UNSET_FOR_SDLC = ("SDLC_CLOSE_RAN", OWN_SCRIPT_ENV, "VIRTUAL_ENV")
    plugins/factory/scripts/factory.py:8351:def _sdlc(args: list[str], cwd: Path, *, pinned: bool = False) -> tuple[int, dict | None, str]:
    plugins/factory/scripts/factory.py:8362:    env = {k: v for k, v in os.environ.items() if k not in UNSET_FOR_SDLC}
    plugins/factory/scripts/factory.py:9675:def _sha(path: Path) -> str:
    plugins/factory/scripts/factory.py:9860:def _shown_refusals(main: Path, folder: Path, seed: str, tier: str | None) -> list[str]:
    plugins/factory/scripts/factory.py:9942:def _shown_setup(folder: Path) -> str | None:
    plugins/factory/scripts/landing.py:1843:def _ship_args(root: Path, folder: Path) -> tuple[list[str], str | None, str | None]:
    tests/test_windows.py:243:def _shell_calls(source: Path | str) -> list[int]:
    tests/test_windows.py:515:        "def _shared(p):\n"
    tests/test_windows.py:586:def _function(path: Path, name: str) -> str:

### Call 3

Command:
    sed -n 800,850p scripts/sdlc.py; echo ----; sed -n 2740,2765p scripts/sdlc.py; echo ---; sed -n 3155,3180p scripts/sdlc.py; echo ---; sed -n 3895,3915p scripts/sdlc.py; echo; sed -n 4530,4560p scripts/sdlc.py; echo ---; sed -n 4790,4810p scripts/sdlc.py
Exit: 0
Output:
        write()
        command = _fill(host["run"], base=base, checkout=checkout.resolve().as_posix(),
                        out=run.as_posix())  # fmt: skip
        with _base_tree(home, host["commit"]) as tree:
            if tree is None:
                record["skipped"] = _no_tree(host["commit"])
                write()
                return say({"run": rel, **record})
            try:
                done = subprocess.run(
                    _sh(command), cwd=tree, capture_output=True, encoding="utf-8", errors="replace",
                    stdin=subprocess.DEVNULL,
                )  # fmt: skip
                code, lines = done.returncode, [x.strip() for x in (done.stdout or "").splitlines()]
            except OSError as e:
                code, lines = None, [f"didn't run: {e}"]
        last = next((x for x in reversed(lines) if x), "")
        note = cases_note_lists(last)
        if code == 2:
            record["skipped"] = "the host's run refused {out}: it was reused"

### Call 4

Command:
    sed -n 7778,7825p scripts/sdlc.py; echo ---; sed -n 8060,8080p scripts/sdlc.py; echo ---; sed -n 6784,6815p scripts/sdlc.py; echo; sed -n 807,850p scripts/closing.py; echo; sed -n 1320,1335p scripts/closing.py; sed -n 200,215p scripts/retro.py; sed -n 1,70p scripts/trackers/command.py
Exit: 0
Output:
        def archive(self, change: dict) -> tuple[str | None, str | None]:
            """(where, None) when the host's command exits 0 and prints where it put the change."""
            command = self.cfg["archive"]["command"].format(
                dir=shlex.quote(str(change["folder"])),
                id=change["id"],
                slug=change["slug"],
                sha=change["sha"],
            )
            try:
                ran = subprocess.run(
                    _sh(command), cwd=self.home, capture_output=True, encoding="utf-8", errors="replace"
                )
            except OSError as e:
                return None, f"archive.command didn't run: {e}"
            lines = [ln.strip() for ln in ran.stdout.splitlines() if ln.strip()]
            if ran.returncode != 0 or not lines:
                why = ran.stderr.strip() or "it printed nowhere"
                return None, f"archive.command exited {ran.returncode}: {why}"
            return lines[-1], None

### Call 5

Command:
    sed -n 610,640p plugins/factory/scripts/factory.py; echo ---; sed -n 5660,5700p plugins/factory/scripts/factory.py; echo ---; sed -n 8255,8380p plugins/factory/scripts/factory.py
Exit: 0
Output:
        argv = [uv, "run", "--quiet", "--script"] if uv else [sys.executable]
        env = {k: v for k, v in os.environ.items() if k not in UNSET_FOR_SDLC}
        if pinned:
            env[OWN_SCRIPT_ENV] = "factory"
        try:
            done = subprocess.run(
                [*argv, str(path), *args], cwd=cwd, capture_output=True, encoding="utf-8",
                errors="replace", stdin=subprocess.DEVNULL, env=env, timeout=SDLC_TIMEOUT,
            )  # fmt: skip
        except (OSError, subprocess.TimeoutExpired) as e:
            return 1, None, f"sdlc.py {args[0]} couldn't run: {e}"
        try:
            data = json.loads(done.stdout)
        except ValueError:
            data = None
        return done.returncode, data if isinstance(data, dict) else None, done.stdout + done.stderr


    def cmd_fresh(root: Path, ident: str) -> int:
        """Bring change `ident`'s branch up to date with the base branch before a run starts, through

### Call 6

Command:
    grep -n "Exit:\|_placeholders\|def read_gate_file\|def read_gate_attempts" scripts/*.py plugins/factory/scripts/*.py | head -40; grep -n "line_for_line" -A60 tests/test_hand_gate.py | head -90
Exit: 0
Output:
    294-@pytest.mark.portable
    295-def test_the_copies_are_the_factorys() -> None:
    296-    """R3: the record's regexes and figures are `factory.py`'s."""
    297-    for name in ("ATTEMPT_VERDICT_RE", "BUILD_RE", "SECONDS_RE", "PATH_TOKEN_RE", "SCOPE_RE"):
    298-        assert getattr(sdlc.factory_records, name).pattern == getattr(factory, name).pattern, name
    299-    for name in ("GATE_TAIL", "GATE_TIMEOUT"):
    300-        assert getattr(sdlc, name) == getattr(factory, name), name
    301-    for name in ("CLONE_MARK", "HOME_MARK", "TMP_MARK", "USER_MARK"):
    302-        assert getattr(sdlc.factory_records, name) == getattr(factory, name), name
    303-
    304-
    305-def test_a_main_checkout_through_a_symlink_is_marked(repo, monkeypatch) -> None:
    306-    """305: from a worktree reached through a symlink, the main checkout's path through that
    307-    link is `<path-to-clone>` too, as is its resolved path, in both copies, whether the root is
    308-    the resolved one a real run has (`repo_root()`, from git) or the path through the link; a
    309-    path beside it isn't."""
    310-    monkeypatch.setenv("HOME", str(repo.parent / "home"))
    311-    tree = repo / ".claude" / "worktrees" / "009-elsewhere"
    312-    _git(repo, "worktree", "add", "-q", "-b", "009-elsewhere", str(tree), "main")
    313-    link = repo.parent / "link"

### Call 7

Command:
    sed -n 5860,5935p plugins/factory/scripts/factory.py; echo ----; sed -n 3915,3960p scripts/sdlc.py; echo ---; sed -n 4558,4600p plugins/factory/scripts/factory.py; sed -n 1475,1515p scripts/factory_records.py
Exit: 0
Output:
                attempts[-1]["scope"] = m.group(1)
            elif attempts and TAIL_RE.match(line):
                in_tail = True
            elif attempts and (m := ATTEMPT_VERDICT_RE.match(line)):
                attempts[-1]["verdict"] = m.group(1)
            elif attempts and (m := BUILD_RE.match(line)):
                attempts[-1]["build"] = m.group(1)
            elif attempts and line.startswith("Exit: "):
                attempts[-1]["exit"] = line[len("Exit: ") :].strip()
            elif attempts and (m := SECONDS_RE.match(line)):
                attempts[-1]["seconds"] = float(m.group(1))
            elif attempts and (m := WAITED_RE.match(line)):
                attempts[-1]["waited"] = float(m.group(1))
        return attempts


    def _login() -> str | None:
        """The login name, as pytest names its temp folder by it; None when the platform can't say.
        A copy of `factory.py`'s `_login()`."""
        try:

### Call 8

Command:
    sed -n 5700,5730p plugins/factory/scripts/factory.py; echo ----; grep -n "def _masked" -A12 tests/test_hand_gate.py; echo ---; sed -n 575,640p tests/test_windows.py; echo ---; grep -n "_function(" tests/*.py | head -20; echo ---; grep -n "def test_every_host_command_gets_child_env" -A50 tests/test_modules.py; grep -n "child_env\b\|child_env()" tests/test_modules.py | head
Exit: 0
Output:
    904-    "VERDICT_RE", "DECISION_RE", "CHANGE_RE", "LEDGER_RE", "REASON_RE", "LOOK_SOURCE_RE",
    905-    "KEPT_RE", "DROPPED_RE", "STOPPED_RE", "NEXT_RE", "PROBLEM_RE", "STEP_RE", "AFTER_RE",
    906-    "ROUND_RE", "UPGRADED_FILE_RE", "LIMIT_RE", "REVIEWERS_RE", "SINCE_RE", "STUCK_RE",
    907-    "UNTESTABLE_RE", "MOVES_RE", "TRAIN_RE", "WAITS_RE", "GATE_FAIL_RE", "ATTEMPT_VERDICT_RE",
    908-    "BUILD_RE", "SECONDS_RE", "WAITED_RE", "DEPTH_RE", "TRAIN_GATE_RE", "SCOPE_RE",
    909-    # constants and paths
    910-    "REASON_KINDS", "DECIDED", "SETTLED", "STOPPED", "STEP", "LAND_STEP", "LAND_STOPS",
    911-    "LAND_STEPS", "AGENT_TIMEOUT", "RECONSIDER", "VERIFIED", "COSTS", "LAND_TIMES", "PAUSES",
    912-    "REVIEWERS", "OPEN_BOX", "NO_DECISION", "GARBLED_LEDGER", "HAND_GATE", "CLONE_MARK",
    913-    "HOME_MARK", "TMP_MARK", "USER_MARK", "TERM_MARK", "DEFUSE", "TERMS_FILE", "DECISION_FILE",
    618:    """293 R12: the factory README and AGENTS.md name `parking.py` and `child_env()`, and leave
    624:        assert "child_env()" in text, f"{path.name} doesn't name child_env()"
    804:# marker on purpose. Every other child is git's, or is given `child_env()`.
    807:# The host's commands and `claude`, each of which must take `child_env()`: the check, the build
    830:def _given_child_env(call: ast.Call) -> ast.Call | None:
    831:    """The `child_env()` call `call` passes as `env=`, bare or as `factory.child_env()`, or as the
    832:    first entry a dict unpacks, values over it (`{**child_env(jobs), **extra}`, 321); None when
    840:            if isinstance(func, ast.Name) and func.id == "child_env":
    844:                and func.attr == "child_env"
    863:def test_every_host_command_gets_child_env() -> None:

### Call 9

Command:
    sed -n 610,630p tests/test_modules.py; sed -n 780,862p tests/test_modules.py; echo ---; grep -n "def test_child_env_drops_the_markers_and_sets_the_share" -A30 tests/test_autopilot.py; grep -n "ROUND_ENV" tests/test_autopilot.py | head
Exit: 0
Output:
    1843-        assert not [n for n in MARKERS if n in env], env
    1844-        assert env["SDLC_SOMETHING_ELSE"] == "kept"
    1845-    assert (shared["SDLC_CPUS"], plain["SDLC_CPUS"]) == ("9", "77")
    1846-    assert all(n in factory.os.environ for n in MARKERS), "it never edits this environment"
    1847-    monkeypatch.delenv("SDLC_CPUS")
    1848-    assert "SDLC_CPUS" not in factory.child_env()
    1849-
    1850-
    1851-@pytest.mark.portable
    1852-def test_an_agent_session_gets_the_share(tmp_path, monkeypatch) -> None:
    1853-    """237 R3: an agent session runs with `SDLC_CPUS` set to the share of the base branch's
    1854-    `gate_jobs`, over any value already set, the loops' markers still left out."""
    1855-    root = _change(tmp_path)
    1856-    _on_main(root, "gate_jobs = 2\n")
    1857-    monkeypatch.setattr(factory.os, "process_cpu_count", lambda: 18, raising=False)
    1858-    monkeypatch.setenv("SDLC_CPUS", "77")
    1859-    monkeypatch.setenv(factory.landing.TRAIN_RUN_ENV, "held")
    1860-    env = factory.child_env(factory.load_config(root)[0]["gate_jobs"])
    1861-    assert env["SDLC_CPUS"] == "9" and factory.landing.TRAIN_RUN_ENV not in env
    1862-    real, seen = factory.subprocess.run, []

### Call 10

Command:
    sed -n 1,120p tests/test_adoption.py; grep -n "^def \|accept\|\"gate\"" tests/test_adoption.py | head -60
Exit: 0
Output:
    67:def _land(root: Path, number: str, slug: str, rel: str) -> None:
    87:def test_a_change_closing_an_issue_lands_with_its_closes_line(tmp_path: Path, gh) -> None:
    136:def test_a_repo_moved_off_the_old_folder_numbers_on_from_its_history(tmp_path: Path) -> None:
    159:def test_a_bare_repo_runs_a_change_from_new_to_close(tmp_path: Path, trunk: str) -> None:
    287:def _bare(tmp_path: Path) -> Path:
    298:def test_a_bare_repo_files_a_bug_and_closes_the_change_that_fixes_it(tmp_path: Path) -> None:
    344:def test_a_bare_repo_releases_and_publishes_what_it_closed(tmp_path: Path, trunk: str) -> None:
    406:def test_before_the_first_change_and_after_the_last_everything_answers(tmp_path: Path) -> None:
    422:def test_with_no_tracker_a_change_runs_where_gh_doesnt_exist(tmp_path: Path) -> None:
    463:def _plugin_copy(dest: Path) -> Path:
    471:def _probe(tree: Path, word: str) -> None:
    480:def _by(script: Path, cwd: Path, *args: str, ran: str | None = None, env: dict | None = None):
    497:def test_with_the_index_unreachable_a_copy_of_the_script_runs_from_uvs_cache(
    511:def test_with_the_index_unreachable_and_nothing_cached_the_test_skips_naming_the_network(
    522:def _stand_in_uv(monkeypatch, *replies: tuple[int, str]) -> list[list[str]]:
    541:def test_an_unreached_index_runs_the_script_again_from_the_cache(tmp_path, monkeypatch) -> None:
    563:def test_an_uncached_script_skips_however_uv_words_it(tmp_path, monkeypatch, said) -> None:
    582:def test_a_script_saying_offline_is_its_own_failure(tmp_path, monkeypatch, said) -> None:
    593:def test_the_plugins_own_close_runs_mains_code_then_the_merged_code(tmp_path: Path) -> None:
    648:def test_a_host_hears_what_an_update_changed_and_can_take_setup_out(tmp_path: Path) -> None:

### Call 11

Command:
    sed -n 159,200p tests/test_adoption.py; grep -n "def cmd_accept" -A40 scripts/sdlc.py | head -60; grep -n '"accept"' scripts/sdlc.py | head
Exit: 0
Output:
    3167-                cwd=checkout,
    3168-                capture_output=True,
    3169-                encoding="utf-8",
    3170-                errors="replace",
    3171-                timeout=CHECK_TIMEOUT,
    3172-                stdin=subprocess.DEVNULL,
    3173-            )
    3174-            code, output = run.returncode, run.stdout + run.stderr
    3175-        except subprocess.TimeoutExpired as e:
    3176-            code = None
    3177-            output = f"{text(e.stdout)}{text(e.stderr)}\ntimed out after {CHECK_TIMEOUT}s"
    3178-        except OSError as e:
    3179-            code, output = None, f"didn't run: {e}"
    3180-        seconds = round((datetime.now(UTC) - start).total_seconds(), 1)
    3181-        left = sorted(_status_lines(checkout) - before)
    3182-        results.append(
    3183-            {
    3184-                "name": check["name"],
    137:    "findings", "accept", "gate", "cases", "run-cases", "drop", "upgrade", "base", "resolve",
    3200:    "accept",

### Call 12

Command:
    sed -n 3182,3200p scripts/sdlc.py; head -40 scripts/sdlc.py | grep -n "import"; sed -n 1,60p plugins/factory/scripts/factory.py | grep -n "^import\|^from"; grep -n "^import\|^from" scripts/sdlc.py | head -30
Exit: 0
Output:
    50:import importlib.util
    51:import json
    52:import math
    53:import os
    54:import re
    55:import shlex
    56:import shutil
    57:import subprocess
    58:import sys
    59:import tempfile
    60:import time
    61:import tomllib
    62:import unicodedata
    63:from collections import Counter
    64:from collections.abc import Callable, Iterator
    65:from contextlib import contextmanager, nullcontext, suppress
    66:from datetime import UTC, date, datetime
    67:from pathlib import Path, PurePosixPath
    69:import frontmatter
    70:import yaml

### Call 13

Command:
    sed -n 1,40p tests/test_windows.py; tail -20 tests/test_windows.py
Exit: 0
Output:
    def test_the_factory_s_shell_is_sdlc_s() -> None:
        """The factory runs the host's gate and `[ui]`'s commands, and its cached copy has no
        `sdlc.py`, so it keeps a copy of `_sh`, pinned here."""
        factory = REPO / "plugins" / "factory" / "scripts" / "factory.py"
        assert _function(factory, "_sh") == _function(SDLC_PY, "_sh")


    def test_the_factory_s_streams_are_sdlc_s() -> None:
        """Nit 2026-11-04-14: the factory's cached copy has no `sdlc.py` to import, so it keeps a copy
        of `_utf8_streams`, pinned here as the other copies are."""
        factory = REPO / "plugins" / "factory" / "scripts" / "factory.py"
        assert _function(factory, "_utf8_streams") == _function(SDLC_PY, "_utf8_streams")


    def test_paths_shown_are_posix(tmp_path: Path) -> None:
        """R9: a repo path is what git prints, forward slashes, whatever the platform's separator."""
        root = tmp_path / "r"
        assert sdlc._shown(root / "scripts" / "ci.sh", root) == "scripts/ci.sh"

### Call 14

Command:
    cat >> tests/test_windows.py <<'EOF'


    # 332: a host's commands run without the plugin's own environment.
    ENV = "/x/env"
    ENV_BIN = "/x/env/bin"


    def _host_env(env: dict, prefix: str = ENV, base: str = "/usr", platform: str = "posix") -> dict:
        return sdlc.host_env(env, prefix=prefix, base_prefix=base, platform=platform)


    def test_host_env_takes_the_plugin_s_environment_off_path() -> None:
        """332 R1: the running environment's `bin`, first on `PATH` and again deeper, and the
        `VIRTUAL_ENV` naming it, are left out; every other entry stays, in its order, empty ones
        included, and so does every other variable."""
        given = {
            "PATH": f"{ENV_BIN}:/home/<name>/bin::/usr/bin:{ENV}/bin/../bin:/x/env-other/bin:{ENV}",
            "VIRTUAL_ENV": ENV,
            "UV_CACHE_DIR": "/c",
            "PYTHONPATH": "/p",
            "SDLC_CPUS": "3",
        }
        out = _host_env(given)
        assert out["PATH"] == "/home/<name>/bin::/usr/bin:/x/env-other/bin"
        assert "VIRTUAL_ENV" not in out
        assert {k: out[k] for k in ("UV_CACHE_DIR", "PYTHONPATH", "SDLC_CPUS")} == {
            "UV_CACHE_DIR": "/c", "PYTHONPATH": "/p", "SDLC_CPUS": "3"}  # fmt: skip
        assert given["VIRTUAL_ENV"] == ENV, "it never edits what it was given"


    def test_host_env_keeps_a_person_s_own_venv() -> None:
        """332 R1: a person's own venv, its `bin` on `PATH` and a `VIRTUAL_ENV` naming it, is kept."""
        given = {"PATH": f"{ENV_BIN}:/home/<name>/venv/bin:/usr/bin", "VIRTUAL_ENV": "/home/<name>/venv"}
        out = _host_env(given)
        assert out == {"PATH": "/home/<name>/venv/bin:/usr/bin", "VIRTUAL_ENV": "/home/<name>/venv"}


    def test_host_env_outside_a_venv_changes_nothing() -> None:
        """332 R1: with `sys.prefix` equal to `sys.base_prefix`, the copy is what it was given, and a
        `PATH` that is absent stays absent."""
        given = {"PATH": f"{ENV_BIN}:/usr/bin", "VIRTUAL_ENV": ENV}
        assert _host_env(given, prefix="/usr", base="/usr") == given
        assert _host_env({"HOME": "/h"}) == {"HOME": "/h"}


    def test_host_env_reads_this_process_by_default(monkeypatch) -> None:
        """332 R1: with nothing given, it reads `os.environ`, `sys.prefix` and `sys.base_prefix`."""
        monkeypatch.setattr(sdlc.sys, "prefix", ENV)
        monkeypatch.setattr(sdlc.sys, "base_prefix", "/usr")
        monkeypatch.setenv("PATH", os.pathsep.join([str(Path(ENV) / "bin"), str(Path("/usr/bin"))]))
        monkeypatch.setenv("VIRTUAL_ENV", ENV)
        out = sdlc.host_env()
        assert out["PATH"] == str(Path("/usr/bin")) and "VIRTUAL_ENV" not in out


    def test_host_env_on_windows_shapes() -> None:
        """332 R2: on Windows, `PATH` splits on `;`, the env's `Scripts` goes in any case or slash
        direction, and the variable is found however its name is cased, and kept under that name."""
        env = r"C:\Users\u\AppData\Local\uv\cache\environments-v2\sdlc-abc"
        scripts = env + r"\Scripts"
        given = {
            "Path": ";".join([
                scripts,
                r"C:\Users\u\bin",
                scripts.upper().replace("\\", "/"),
                r"C:\Users\u\AppData\Local\uv\cache\environments-v2\sdlc-abcd\Scripts",
                r"C:\Windows",
            ]),
            "virtual_env": env.lower().replace("\\", "/"),
        }
        out = _host_env(given, prefix=env, base=r"C:\Python313", platform="nt")
        assert out == {"Path": ";".join([
            r"C:\Users\u\bin",
            r"C:\Users\u\AppData\Local\uv\cache\environments-v2\sdlc-abcd\Scripts",
            r"C:\Windows",
        ])}  # fmt: skip


    def test_the_copies_of_host_env_are_sdlc_s() -> None:
        """332 R3: `factory.py` and `trackers/command.py` can't import `sdlc.py`, so each keeps a copy
        of `host_env`, pinned here; the factory's `python_found` too, for the gate's record."""
        factory = REPO / "plugins" / "factory" / "scripts" / "factory.py"
        tracker = REPO / "scripts" / "trackers" / "command.py"
        for copy in (factory, tracker):
            assert _function(copy, "host_env") == _function(SDLC_PY, "host_env"), copy.name
        assert _function(factory, "python_found") == _function(SDLC_PY, "python_found")
    EOF
    uv run --group dev pytest -q tests/test_windows.py -k "host_env" 2>&1 | tail -5
Exit: 0
Output:
    FAILED tests/test_windows.py::test_host_env_outside_a_venv_changes_nothing - ...
    FAILED tests/test_windows.py::test_host_env_reads_this_process_by_default - A...
    FAILED tests/test_windows.py::test_host_env_on_windows_shapes - AttributeErro...
    FAILED tests/test_windows.py::test_the_copies_of_host_env_are_sdlc_s - ValueE...
    6 failed, 238 deselected in 0.46s

### Call 15

Command:
    uv run --group dev pytest -q tests/test_windows.py -k "host_env" 2>&1 | tail -5
Exit: 0
Output:
    tests/test_windows.py:590: ValueError
    =========================== short test summary info ============================
    FAILED tests/test_windows.py::test_the_copies_of_host_env_are_sdlc_s - ValueE...
    1 failed, 5 passed, 238 deselected in 0.19s

### Call 16

Command:
    grep -n "^import\|^from" plugins/factory/scripts/factory.py | head -30
Exit: 0
Output:
    113:import keyword
    114:import os
    115:import re
    116:import shlex
    117:import shutil
    118:import socket
    119:import stat
    120:import subprocess
    121:import sys
    122:import tempfile
    123:import time
    124:import tomllib
    125:import uuid
    126:from collections.abc import Iterator
    127:from contextlib import contextmanager, nullcontext, suppress
    128:from datetime import UTC, date, datetime
    129:from pathlib import Path, PurePosixPath, PureWindowsPath
    130:from string import Template
    131:from typing import BinaryIO
    132:from urllib.parse import urlparse

### Call 17

Command:
    cat > /tmp/copy332.py <<'EOF'
    import re, sys
    from pathlib import Path
    src = Path("scripts/sdlc.py").read_text()
    def grab(name):
        m = re.search(rf"\ndef {name}\(.*?(?=\n\n\n)", src, re.S)
        return m.group(0).lstrip("\n")
    host, py = grab("host_env"), grab("python_found")
    def redoc(fn, doc):
        return re.sub(r'    """.*?"""', '    """' + doc + '"""', fn, count=1, flags=re.S)
    fdoc_h = ("A copy of `sdlc.py`'s `host_env()`, pinned by a test: `env` (`os.environ`) without the\n"
              "    running script's own virtual environment, its `PATH` entries and a `VIRTUAL_ENV` naming it,\n"
              "    which `child_env()` and `_sdlc()` start from (332).")
    fdoc_p = ("A copy of `sdlc.py`'s `python_found()`, pinned by a test: the gate record's `Python:`, the\n"
              "    first `python`, else `python3`, `env`'s `PATH` finds, or `none on PATH` (332 R9).")
    tdoc_h = ("A copy of `sdlc.py`'s `host_env()`, since a tracker never imports it, pinned to it by a\n"
              "    test: `env` (`os.environ`) without the running script's own virtual environment (332).")
    f = Path("plugins/factory/scripts/factory.py"); t = f.read_text()
    anchor = "\n\ndef repo_root() -> Path:"
    assert anchor in t
    t = t.replace(anchor, "\n\n" + redoc(host, fdoc_h) + "\n\n\n" + redoc(py, fdoc_p) + "\n" + anchor, 1)
    t = t.replace("import keyword\nimport os\n", "import keyword\nimport ntpath\nimport os\nimport posixpath\n", 1)
    f.write_text(t)
    c = Path("scripts/trackers/command.py"); t = c.read_text()
    anchor = "\n\nclass Tracker:"
    t = t.replace(anchor, "\n\n" + redoc(host, tdoc_h) + "\n" + anchor, 1)
    t = t.replace("import os\nimport shlex\nimport shutil\nimport subprocess\n", "import ntpath\nimport os\nimport posixpath\nimport shlex\nimport shutil\nimport subprocess\nimport sys\n", 1)
    c.write_text(t)
    EOF
    python3 /tmp/copy332.py && git diff --stat && uv run --group dev pytest -q tests/test_windows.py -k "host_env" 2>&1 | tail -3
Exit: 0
Output:
     plugins/factory/scripts/factory.py | 50 ++++++++++++++++++++++
     scripts/sdlc.py                    | 56 +++++++++++++++++++++++++
     scripts/trackers/command.py        | 42 +++++++++++++++++++
     tests/test_windows.py              | 86 ++++++++++++++++++++++++++++++++++++++
     4 files changed, 234 insertions(+)
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    6 passed, 238 deselected in 0.40s

### Call 18

Command:
    grep -n "^ROOT\|^FACTORY_PY\|^def _tree\|^SDLC_PY\|^CLOSING_PY" tests/test_modules.py
Exit: 0
Output:
    19:ROOT = Path(__file__).resolve().parents[1]
    20:SDLC_PY = ROOT / "scripts" / "sdlc.py"
    21:CLOSING_PY = ROOT / "scripts" / "closing.py"
    25:FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    327:def _tree(path: Path) -> ast.Module:

### Call 19

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_every_core_host_command_gets_host_env 2>&1 | grep -E "Assert|assert|passed|failed" | head -5
Exit: 0
Output:
    >       assert not wrong, f"these start a host command without host_env(): {wrong}"
    E       AssertionError: these start a host command without host_env(): ['closing.py:817 in _handoff', 'closing.py:1328 in _step_cleanup', 'retro.py:208 in _evidence', 'sdlc.py:2807 in cmd_lookup', 'sdlc.py:3221 in cmd_accept', 'sdlc.py:3962
    E       assert not ['closing.py:817 in _handoff', 'closing.py:1328 in _step_cleanup', 'retro.py:208 in _evidence', 'sdlc.py:2807 in cmd_lookup', 'sdlc.py:3221 in cmd_accept', 'sdlc.py:3962 in cmd_gate', ...]
    tests/test_modules.py:954: AssertionError
    1 failed in 0.26s

### Call 20

Command:
    cat > /tmp/sites332.py <<'EOF'
    from pathlib import Path
    def sub(path, old, new, count=1):
        p = Path(path); t = p.read_text()
        assert t.count(old) == count, (path, old, t.count(old))
        p.write_text(t.replace(old, new))
    sub("tests/test_modules.py", '"cmd_lookup", "cmd_accept", "cmd_gate", "_run_scope", "cmd_run_cases", "cmd_release",',
        '"cmd_lookup", "cmd_accept", "cmd_gate", "_host_scope", "_run_host_cases", "cmd_release",')
    S = "scripts/sdlc.py"
    sub(S, """                    cwd=home, capture_output=True, encoding="utf-8", errors="replace",
                    )  # fmt: skip
                except OSError as e:
                    row["error"] = f"the lookup command didn't run: {e}\"""",
        """                    cwd=home, capture_output=True, encoding="utf-8", errors="replace",
                        env=host_env(),
                    )  # fmt: skip
                except OSError as e:
                    row["error"] = f"the lookup command didn't run: {e}\"""")
    sub(S, """                timeout=CHECK_TIMEOUT,
                    stdin=subprocess.DEVNULL,
                )
                code, output = run.returncode, run.stdout + run.stderr""",
        """                timeout=CHECK_TIMEOUT,
                    stdin=subprocess.DEVNULL,
                    env=host_env(),
                )
                code, output = run.returncode, run.stdout + run.stderr""")
    sub(S, "env={**os.environ, SDLC_CPUS: str(cpu_share(jobs or 1))},", "env={**host_env(), SDLC_CPUS: str(cpu_share(jobs or 1))},")
    sub(S, """stderr=subprocess.PIPE, encoding="utf-8", errors="replace", **group,""",
        """stderr=subprocess.PIPE, encoding="utf-8", errors="replace", env=host_env(), **group,""")
    sub(S, """                _sh(command), cwd=tree, capture_output=True, encoding="utf-8", errors="replace",
                    stdin=subprocess.DEVNULL,
                )  # fmt: skip""",
        """                _sh(command), cwd=tree, capture_output=True, encoding="utf-8", errors="replace",
                    stdin=subprocess.DEVNULL, env=host_env(),
                )  # fmt: skip""")
    sub(S, """                errors="replace", timeout=AFTER_BUMP_TIMEOUT, stdin=subprocess.DEVNULL,
                )  # fmt: skip""",
        """                errors="replace", timeout=AFTER_BUMP_TIMEOUT, stdin=subprocess.DEVNULL,
                    env=host_env(),
                )  # fmt: skip""", count=2)
    sub(S, """                _sh(report["command"]), cwd=home, capture_output=True, encoding="utf-8",
                    errors="replace", stdin=subprocess.DEVNULL,
                )  # fmt: skip""",
        """                _sh(report["command"]), cwd=home, capture_output=True, encoding="utf-8",
                    errors="replace", stdin=subprocess.DEVNULL, env=host_env(),
                )  # fmt: skip""")
    sub(S, "env=os.environ | {OWN_SCRIPT_ENV: \"ran\"},", "env={**host_env(), OWN_SCRIPT_ENV: \"ran\"},")
    C = "scripts/closing.py"
    sub(C, "env=os.environ | {HANDOFF_ENV: ran} | passed,", "env={**sdlc.host_env(), HANDOFF_ENV: ran, **passed},")
    sub(C, """            errors="replace", timeout=CLEANUP_TIMEOUT, stdin=subprocess.DEVNULL,
            )  # fmt: skip""", """            errors="replace", timeout=CLEANUP_TIMEOUT, stdin=subprocess.DEVNULL,
                env=sdlc.host_env(),
            )  # fmt: skip""")
    sub("scripts/retro.py", """                sdlc._sh(command), cwd=home, capture_output=True, encoding="utf-8",
                    errors="replace", timeout=timeout,
                )  # fmt: skip""", """                sdlc._sh(command), cwd=home, capture_output=True, encoding="utf-8",
                    errors="replace", timeout=timeout, env=sdlc.host_env(),
                )  # fmt: skip""")
    sub("scripts/trackers/command.py", """                _sh(command), cwd=self.home, capture_output=True, encoding="utf-8", errors="replace"
                )""", """                _sh(command), cwd=self.home, capture_output=True, encoding="utf-8",
                    errors="replace", env=host_env(),
                )  # fmt: skip""")
    EOF
    python3 /tmp/sites332.py && uv run --group dev pytest -q tests/test_modules.py::test_every_core_host_command_gets_host_env 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 0.23s

### Call 21

Command:
    sed -n 406,462p tests/test_adoption.py; grep -n "def acceptance" -A25 scripts/sdlc.py | head -30
Exit: 0
Output:
    1322-        return out
    1323-    try:
    1324-        text = path.read_text(encoding="utf-8")
    1325-    except (OSError, UnicodeDecodeError) as e:
    1326-        out["problems"].append(f"{CHECKS} can't be read: {e}")
    1327-        return out
    1328-    if is_unfilled(path):
    1329-        out["problems"].append(f"{CHECKS} is still the template: fill it or delete it")
    1330-        return out
    1331-    sections: list[tuple[str | None, list[str]]] = [(None, [])]
    1332-    fence: list[str] | None = None
    1333-    sh = False
    1334-    for line in text.splitlines():
    1335-        if FENCE_RE.match(line):
    1336-            if fence is None:
    1337-                fence, sh = [], bool(SH_FENCE_RE.match(line))
    1338-            else:
    1339-                if sh:
    1340-                    sections[-1][1].append("\n".join(fence))
    1341-                fence = None

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_adoption.py"); t = p.read_text()
    anchor = "# ---------------------------------------------------------------- the plugin closing its own"
    new = '''@pytest.mark.skipif(os.name == "nt", reason="the fake python is a shebang script")
    def test_a_host_command_finds_the_persons_python(tmp_path: Path) -> None:
        """332 R8: started as the skills start it, `uv run --script`, which puts its own environment's
        `bin` first on `PATH`, the script runs a host's check calling a bare `python` with the
        person's `PATH`: the person's `python` answers, never the plugin's."""
        bin_dir = tmp_path / "bin"
        bin_dir.mkdir()
        fake = bin_dir / "python"
        fake.write_text("#!/bin/sh\\necho the-persons-python\\n", encoding="utf-8", newline="\\n")
        fake.chmod(0o755)
        root = tmp_path / "host"
        root.mkdir()
        (root / ".gitignore").write_text(".claude/worktrees/\\n", encoding="utf-8")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        path = os.pathsep.join([str(bin_dir), os.environ["PATH"]])
        made = _run(root, "new", "check-python", "--tier", "1", "--worktree", path=path)
        assert made.returncode == 0, made.stderr
        folder = root / ".claude" / "worktrees" / "001-check-python" / ".sdlc" / "work"
        (folder / "001-check-python" / "checks.md").write_text(
            "# Checks\\n\\n> The change's checks.\\n\\n## A bare python is the person's\\n\\n"
            "Only a revert fails it.\\n\\n```sh\\npython\\n```\\n",
            encoding="utf-8",
            newline="\\n",
        )
        ran = _run(root, "accept", "001", path=path)
        out = json.loads(ran.stdout)
        assert out["checks"][0]["output"] == "the-persons-python", out


    '''
    assert anchor in t
    p.write_text(t.replace(anchor, new + anchor, 1))
    EOF
    uv run --group dev pytest -q tests/test_adoption.py::test_a_host_command_finds_the_persons_python 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 70.19s (0:01:10)

### Call 23

Command:
    uv run --group dev pytest -q tests/test_adoption.py::test_a_host_command_finds_the_persons_python 2>&1 | grep -E "^E .*output|passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: {'change': '001-check-python', 'checks': [{'name': "A bare python is the person's", 'command': 'python', 'exit': 0, 'passed': True, ...}], 'passed': True, 'problems': []}
    1 failed in 0.40s

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_autopilot.py"); t = p.read_text()
    anchor = "@pytest.mark.portable\ndef test_an_agent_session_gets_the_share("
    new = '''def _fake_env(monkeypatch, tmp_path) -> tuple[str, str]:
        """This process as if `uv run --script` started it in `<tmp>/env`: that env's `bin` first on
        `PATH`, `VIRTUAL_ENV` naming it. The env's `bin` and the person's, as text."""
        env, person = tmp_path / "env", tmp_path / "person-bin"
        own = str(env / ("Scripts" if os.name == "nt" else "bin"))
        monkeypatch.setattr(factory.sys, "prefix", str(env))
        monkeypatch.setattr(factory.sys, "base_prefix", str(tmp_path / "base"))
        monkeypatch.setenv("PATH", os.pathsep.join([own, str(person)]))
        monkeypatch.setenv("VIRTUAL_ENV", str(env))
        return own, str(person)


    def test_child_env_leaves_out_the_plugins_environment(monkeypatch, tmp_path) -> None:
        """332 R6: `child_env()` starts from `host_env()`: neither it nor `child_env(2)` holds the
        running environment's `bin` or its `VIRTUAL_ENV`, while the person's `PATH` entry, and what
        `test_child_env_drops_the_markers_and_sets_the_share` asserts, still hold."""
        own, person = _fake_env(monkeypatch, tmp_path)
        for name in MARKERS:
            monkeypatch.setenv(name, f"{name}-value")
        monkeypatch.setattr(factory.os, "process_cpu_count", lambda: 18, raising=False)
        for env in (factory.child_env(), factory.child_env(2)):
            assert env["PATH"] == person and "VIRTUAL_ENV" not in env, env
            assert not [n for n in MARKERS if n in env], env
        assert factory.child_env(2)["SDLC_CPUS"] == "9"


    @pytest.mark.parametrize("pinned", [False, True])
    def test_sdlc_runs_without_the_factorys_environment(monkeypatch, tmp_path, pinned) -> None:
        """332 R7: `_sdlc()` starts from `host_env()`, then drops `UNSET_FOR_SDLC`: `sdlc.py` sees no
        trace of the factory's environment on `PATH`, and `SDLC_OWN_SCRIPT` only when pinned."""
        own, person = _fake_env(monkeypatch, tmp_path)
        monkeypatch.setenv(factory.OWN_SCRIPT_ENV, "ran")
        monkeypatch.setattr(factory, "sdlc_path", lambda: (tmp_path / "sdlc.py", None))
        seen = {}

        def run(argv, **kw):
            seen.update(kw["env"])
            return subprocess.CompletedProcess(argv, 0, "{}", "")

        monkeypatch.setattr(factory.subprocess, "run", run)
        factory._sdlc(["status"], tmp_path, pinned=pinned)
        assert seen["PATH"] == person and "VIRTUAL_ENV" not in seen, seen
        assert seen.get(factory.OWN_SCRIPT_ENV) == ("factory" if pinned else None)


    '''
    assert anchor in t
    p.write_text(t.replace(anchor, new + anchor, 1))
    EOF
    grep -n "^import\|^from\|^MARKERS" tests/test_autopilot.py | head; uv run --group dev pytest -q tests/test_autopilot.py -k "plugins_environment or factorys_environment" 2>&1 | tail -4
Exit: 0
Output:
    10:from __future__ import annotations
    12:import json
    13:import re
    14:import shlex
    15:import subprocess
    16:from pathlib import Path
    18:import pytest
    19:from factory_helpers import (
    31:from train_driver import fake_claude
    717:import contextlib  # noqa: E402
    FAILED tests/test_autopilot.py::test_child_env_leaves_out_the_plugins_environment
    FAILED tests/test_autopilot.py::test_sdlc_runs_without_the_factorys_environment[False]
    FAILED tests/test_autopilot.py::test_sdlc_runs_without_the_factorys_environment[True]
    3 failed, 108 deselected in 0.44s

### Call 25

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "plugins_environment or factorys_environment" 2>&1 | grep -E "^E " | head -4
Exit: 0
Output:
    E       NameError: name 'os' is not defined. Did you forget to import 'os'
    E       NameError: name 'os' is not defined. Did you forget to import 'os'
    E       NameError: name 'os' is not defined. Did you forget to import 'os'

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_autopilot.py"); t = p.read_text()
    t = t.replace("import json\nimport re\n", "import json\nimport os\nimport re\n", 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "plugins_environment or factorys_environment" 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed" | head -6
Exit: 0
Output:
    E           AssertionError: {'AI_AGENT': 'claude-code_2-1-332_agent', 'CLAUDECODE': '1', 'CLAUDE_CODE_AGENT': 'sdlc-factory:builder', 'CLAUDE_CODE...ersonal-sdlc--claude-worktrees-332-host-commands-without-plugin-env/77f6901c-55e4-44a3-9220
    E           assert ('/private/var..._0/person-bin' == '/private/var..._0/person-bin'
    E       AssertionError: {'AI_AGENT': 'claude-code_2-1-332_agent', 'CLAUDECODE': '1', 'CLAUDE_CODE_AGENT': 'sdlc-factory:builder', 'CLAUDE_CODE...ersonal-sdlc--claude-worktrees-332-host-commands-without-plugin-env/77f6901c-55e4-44a3-9220-d8c
    E       assert ('/private/var...c0/person-bin' == '/private/var...c0/person-bin'
    E       AssertionError: {'AI_AGENT': 'claude-code_2-1-332_agent', 'CLAUDECODE': '1', 'CLAUDE_CODE_AGENT': 'sdlc-factory:builder', 'CLAUDE_CODE...ersonal-sdlc--claude-worktrees-332-host-commands-without-plugin-env/77f6901c-55e4-44a3-9220-d8c
    E       assert ('/private/var...c1/person-bin' == '/private/var...c1/person-bin'

### Call 27

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def sub(path, old, new):
        p = Path(path); t = p.read_text()
        assert t.count(old) == 1, (old, t.count(old))
        p.write_text(t.replace(old, new))
    F = "plugins/factory/scripts/factory.py"
    sub(F, """    `_run_check()` sets, for a round check (321 R5).\"\"\"
        markers = (AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV, *ROUND_ENV)
        env = {k: v for k, v in os.environ.items() if k not in markers}""",
    """    `_run_check()` sets, for a round check (321 R5). It starts from `host_env()`, so none of
        them finds the plugin's own virtual environment on `PATH` (332).\"\"\"
        markers = (AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV, *ROUND_ENV)
        env = {k: v for k, v in host_env().items() if k not in markers}""")
    sub(F, """    env = {k: v for k, v in os.environ.items() if k not in UNSET_FOR_SDLC}
        if pinned:""", """    env = {k: v for k, v in host_env().items() if k not in UNSET_FOR_SDLC}
        if pinned:""")
    sub(F, """# virtualenv, so `uv` builds the script's own. The landing's""",
    """# virtualenv, so `uv` builds the script's own, and from `host_env()`, so nothing `sdlc.py` runs
    # finds this script's environment on `PATH` behind its own (332). The landing's""")
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "plugins_environment or factorys_environment or child_env or share" 2>&1 | tail -2
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 106 deselected in 0.20s

### Call 28

Command:
    sed -n 1,60p tests/test_hand_gate.py; grep -n "^def _record\|^def _base_check" -A10 tests/test_hand_gate.py
Exit: 0
Output:
    73-    if here != "main":
    74-        _git(root, "checkout", "-q", "main")
    75-    text = '[git]\nbase = "main"\n'
    76-    if command is not None:
    77-        text += f"[commands]\ncheck = {json.dumps(command)}\n"
    78-    _write(root / ".sdlc" / "config.toml", text)
    79-    _git(root, "add", ".sdlc/config.toml")
    80-    _git(root, "commit", "-q", "-m", "gate")
    --
    177:def _record(root: Path) -> str:
    178-    return (_folder(root) / sdlc.factory_records.HAND_GATE).read_text(encoding="utf-8")
    179-
    180-
    181-def test_the_gate_runs_the_base_branchs_check_never_the_checkouts(repo, capsys) -> None:
    182-    """R1: a change can't edit the gate it is judged by."""
    183-    mine = '[git]\nbase = "main"\n[commands]\ncheck = "echo mine"\n'
    184-    _write(repo / ".sdlc" / "config.toml", mine)
    185-    code, out = _gate(repo, capsys)
    186-    assert code == 0 and out["verdict"] == "PASS"
    187-    record = _record(repo)

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_hand_gate.py"); t = p.read_text()
    anchor = "def test_check_and_the_hand_gate_stay_full("
    new = '''def test_the_record_names_the_python_the_check_finds(repo, capsys, monkeypatch, tmp_path) -> None:
        """332 R9: each attempt, the factory's and the hand gate's, says after `Exit:` which `python`
        the check's `PATH` finds first, written as the record's other paths are."""
        bin_dir = tmp_path / "fakebin"
        bin_dir.mkdir()
        fake = bin_dir / ("python.exe" if os.name == "nt" else "python")
        fake.write_text("#!/bin/sh\\n", encoding="utf-8")
        fake.chmod(0o755)
        monkeypatch.setenv("PATH", os.pathsep.join([str(bin_dir), os.environ["PATH"]]))
        _base_check(repo, "echo ran")
        _write(_folder(repo) / "build" / "round-1.md", "Built slice 1.\\n")
        assert factory.cmd_gate(repo, "008") == 0
        assert sdlc.cmd_gate(repo, "008") == 0
        capsys.readouterr()
        shown = factory._placeholders(f"Python: {fake}", repo)
        for record in (_record(repo), (_folder(repo) / "build" / "round-1.gate.md").read_text("utf-8")):
            lines = record.splitlines()
            assert shown in lines, record
            assert lines[lines.index(shown) - 1].startswith("Exit: "), record


    @pytest.mark.portable
    def test_a_path_with_no_python_says_so(tmp_path) -> None:
        """332 R9: with no `python` or `python3` on the check's `PATH`, the line says so."""
        for copy in (sdlc, factory):
            assert copy.python_found({"PATH": str(tmp_path)}) == "none on PATH"
            assert copy.python_found({}) == "none on PATH"


    '''
    assert anchor in t
    p.write_text(t.replace(anchor, new + anchor, 1))
    EOF
    uv run --group dev pytest -q tests/test_hand_gate.py -k "python" 2>&1 | grep -E "^E  +Assert|passed|failed" | head
Exit: 0
Output:
    E           AssertionError: GATE: PASS
    1 failed, 1 passed, 79 deselected in 0.41s

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def sub(path, old, new):
        p = Path(path); t = p.read_text()
        assert t.count(old) == 1, (old, t.count(old))
        p.write_text(t.replace(old, new))
    F = "plugins/factory/scripts/factory.py"
    sub(F, """    output = _placeholders(output, root)
        tail = "".join(f"    {line}\\n" for line in output.rstrip().splitlines()[-GATE_TAIL:])
        tail = tail or "    (no output)\\n"
        tree = f"changed: {', '.join(changed)}" if changed else "unchanged"
        # Only a round check's""", """    output = _placeholders(output, root)
        # The `python` the check's `PATH` finds first, so an interpreter not the host's shows (332).
        python = _placeholders(python_found(child_env()), root)
        tail = "".join(f"    {line}\\n" for line in output.rstrip().splitlines()[-GATE_TAIL:])
        tail = tail or "    (no output)\\n"
        tree = f"changed: {', '.join(changed)}" if changed else "unchanged"
        # Only a round check's""")
    sub(F, """        f"Build: {built}\\nExit: {exit_text}\\nSeconds: {seconds}\\nWaited: {waited}\\n\"""",
           """        f"Build: {built}\\nExit: {exit_text}\\nPython: {python}\\nSeconds: {seconds}\\n"
            f"Waited: {waited}\\n\"""")
    S = "scripts/sdlc.py"
    sub(S, """    output = factory_records.placeholders(output, checkout, _hand_main(checkout))
        tail =""", """    output = factory_records.placeholders(output, checkout, _hand_main(checkout))
        # The `python` the check's `PATH` finds first, as `factory.py gate` records it (332).
        python = factory_records.placeholders(python_found(host_env()), checkout, _hand_main(checkout))
        tail =""")
    sub(S, """        f"Build: {build}\\nExit: {exit_text}\\nSeconds: {seconds}\\nWaited: {waited}\\n\"""",
           """        f"Build: {build}\\nExit: {exit_text}\\nPython: {python}\\nSeconds: {seconds}\\n"
            f"Waited: {waited}\\n\"""")
    EOF
    uv run --group dev pytest -q tests/test_hand_gate.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 88%]
    .........                                                                [100%]
    81 passed in 27.22s

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py"); t = p.read_text()
    old = '''        assert "child_env()" in text, f"{path.name} doesn't name child_env()"
    '''
    new = '''        assert "child_env()" in text, f"{path.name} doesn't name child_env()"
            assert "host_env()" in text, f"{path.name} doesn't name host_env() (332 R10)"
    '''
    assert t.count(old) == 1
    t = t.replace(old, new).replace('"""293 R12: the factory README and AGENTS.md name `parking.py` and `child_env()`, and leave',
      '"""293 R12, 332 R10: the factory README and AGENTS.md name `parking.py`, `child_env()` and\n    `host_env()`, and leave', 1)
    p.write_text(t)
    EOF
    sed -n 616,622p tests/test_modules.py; uv run --group dev pytest -q tests/test_modules.py::test_the_docs_point_to_the_parking_module 2>&1 | grep -E "^E  +Assert|passed|failed"; grep -n "machine's share" docs/REFERENCE.md | head -3; grep -n "child_env()" plugins/factory/README.md AGENTS.md
Exit: 0
Output:
    def test_the_docs_point_to_the_parking_module() -> None:
        """293 R12, 332 R10: the factory README and AGENTS.md name `parking.py`, `child_env()` and
        `host_env()`, and leave
        the park's rules to the module's docstring: neither names a function it defines."""
        functions = set(_functions(_tree(PARKING_PY)))
        for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
    E           AssertionError: README.md doesn't name host_env() (332 R10)
    1 failed in 0.07s
    280:### The machine's share: `SDLC_CPUS`
    1003:memory pressure before it takes a free slot (*The machine's share*), printing `NNN-slug: waiting
    plugins/factory/README.md:1014:`child_env()`: this one without the loops' markers, and with `SDLC_CPUS` for the check, the build
    AGENTS.md:336:`SDLC_FORK`, which `child_env()` strips from every other child), and `[commands] build` for
    AGENTS.md:405:from `child_env()`, which leaves out the loops' markers; `STEPS` and the factory README's

### Call 32

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py"); t = p.read_text()
    t = t.replace('''    """293 R12, 332 R10: the factory README and AGENTS.md name `parking.py`, `child_env()` and
        `host_env()`, and leave
        the park's rules to the module's docstring: neither names a function it defines."""''',
    '''    """293 R12, 332 R10: the factory README and AGENTS.md name `parking.py`, `child_env()` and
        `host_env()`, and leave the park's rules to the module's docstring: neither names a function
        it defines."""''', 1)
    p.write_text(t)
    EOF
    sed -n 275,300p docs/REFERENCE.md; echo ----; sed -n 1008,1020p plugins/factory/README.md; echo ---; sed -n 402,407p AGENTS.md
Exit: 0
Output:
    The park (the host's busy answer, `runs/parked.md`, `park --wait` and `park --clear`) and `ready`'s
    list live in `scripts/parking.py`, loaded and bound the same way. Its docstring is the park's
    rules and what `ready` lists: change a rule there, not here.

    Every host command and agent session the factory starts (the check and the build, the worktree
    setup, the UI server, the screenshot command, and `claude`) gets its environment from one helper,
    `child_env()`: this one without the loops' markers, and with `SDLC_CPUS` for the check, the build
    and `claude` alone.

    The landing's own code (`land`, `land-check`, `train`, `resolve` and `land-verdicts`, the one place
    the factory commits) lives in `scripts/landing.py` beside it, which `factory.py` loads by path and
    binds to a live view of its own names; its docstring says where the line between the two falls.
    It is apart so a repo's `[review] sensitive` can name it, as this one's does, without naming the
    ---
    with a deadline from the base branch alone, past which it stops, by the rules
    `plugins/factory/scripts/parking.py`'s docstring states, loaded and bound as `landing.py` is, with
    `ready`'s list; every host command and agent session the factory starts gets its environment
    from `child_env()`, which leaves out the loops' markers; `STEPS` and the factory README's
    table bound every step. A builder report and a behaviour check end with `## Evidence`, citing
    the commands their claims rest on, which `evidence_problems()` alone judges against the record

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def sub(path, old, new):
        p = Path(path); t = p.read_text()
        assert t.count(old) == 1, (path, t.count(old))
        p.write_text(t.replace(old, new))
    sub("docs/REFERENCE.md", "### The machine's share: `SDLC_CPUS`\n",
    """### The environment a host's command gets

    Every host command the plugin runs (the gate's check and build, `accept`'s checks, the cases'
    `scope` and `run`, `close_cleanup`, release's `after_bump`, `prepare` and `publish`, the lookup and
    `archive.command`, the worktree setup and `[ui]`'s commands) and every agent session the factory
    starts gets the environment the plugin was started in, minus the plugin's own virtual
    environment: the `VIRTUAL_ENV` naming it and every `PATH` entry inside it. `uv run --script` puts
    that environment first on `PATH`, so without this a bare `python` in a host's command would be the
    plugin's, with none of the host's packages. Everything else reaches the command as it was: your
    `PATH` in its order, your own virtualenv's folder on it, and every other variable. One case can't
    be undone: `uv` sets `VIRTUAL_ENV` before the plugin's first line runs, so a `VIRTUAL_ENV` you had
    set yourself is gone by then, though your venv's folder on `PATH` stays. Each gate attempt's record
    says, on its `Python:` line after `Exit:`, the `python` (else `python3`) that the check's `PATH`
    finds first, or `none on PATH`: an interpreter that isn't the host's shows there at a glance.

    ### The machine's share: `SDLC_CPUS`
    """)
    sub("plugins/factory/README.md", """`child_env()`: this one without the loops' markers, and with `SDLC_CPUS` for the check, the build
    and `claude` alone.""", """`child_env()`: this one without the loops' markers, and with `SDLC_CPUS` for the check, the build
    and `claude` alone. It starts from `host_env()`, which leaves out the plugin's own virtual
    environment (its `VIRTUAL_ENV` and its `PATH` entries), so a bare `python` in a host's command is
    the person's; each gate attempt's `Python:` line names the one its `PATH` finds first.""")
    sub("AGENTS.md", """from `child_env()`, which leaves out the loops' markers; `STEPS`""",
    """from `child_env()`, which leaves out the loops' markers and starts from `host_env()`, the
    environment without the plugin's own virtual environment that core's host commands get too (332);
    `STEPS`""")
    EOF
    uv run --group dev pytest -q tests/test_modules.py::test_the_docs_point_to_the_parking_module 2>&1 | tail -1
Exit: 0
Output:
    1 passed in 0.07s

### Call 34

Command:
    uv run --group dev ruff format scripts plugins tests && uv run --group dev ruff check . && git diff --stat
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files reformatted, 203 files left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (113 > 100)
        --> plugins/factory/scripts/factory.py:8318:101
         |
    8316 | # itself to the main checkout's script and then the merged one, and without this session's
    8317 | # virtualenv, so `uv` builds the script's own, and from `host_env()`, so nothing `sdlc.py` runs
    8318 | # finds this script's environment on `PATH` behind its own (332). The landing's `ship` and `preflight` are pinned
         |                                                                                                     ^^^^^^^^^^^^^
    8319 | # (`_sdlc(..., pinned=True)`) to this factory's own version, never the change's, so the half of a
    8320 | # landing that calls them and the half that answers always come from one tree (269).
         |

    Found 1 error.
    [This command modified 2 files you've previously read: tests/test_modules.py, tests/test_windows.py. Call Read before editing.]

### Call 35

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    392 files already formatted

### Call 36

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 332 > /tmp/check332.log 2>&1; echo "exit $?"; tail -30 /tmp/check332.log
Exit: 0
Output:
    ........................................................................ [ 95%]
    ........................................................................ [ 97%]
    ........................................................................ [ 98%]
    ..........................................s............................. [ 99%]
    .................                                                        [100%]
    =================================== FAILURES ===================================
    ____________________ test_nothing_in_the_repo_is_forbidden _____________________
    [gw12] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/332-host-commands-without-plugin-env/.venv/bin/python

        def test_nothing_in_the_repo_is_forbidden() -> None:
    >       assert forbidden(ROOT, main_checkout() / LOCAL) == []
    E       assert ['tests/test_...ome/u/venv"}'] == []
    E
    E         Left contains 4 more items, first extra item: 'tests/test_windows.py:636: "PATH": f"{ENV_BIN}:/home/<name>/bin::/usr/bin:{ENV}/bin/../bin:/x/env-other/bin:{ENV}",'
    E         Use -v to get more diff

    tests/test_nothing_local.py:112: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_nothing_local.py::test_nothing_in_the_repo_is_forbidden - a...
    1 failed, 5433 passed, 55 skipped in 288.54s (0:04:48)

### Call 37

Command:
    uv run --group dev pytest -q tests/test_nothing_local.py 2>&1 | grep -oE "tests/test_[a-z_]+\.py:[0-9]+" | sort -u
Exit: 0
Output:
    tests/test_nothing_local.py:112
    tests/test_windows.py:636

### Call 38

Command:
    uv run --group dev pytest -q tests/test_nothing_local.py -vv 2>&1 | grep -E "^E\s+'tests" | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 39

Command:
    uv run --group dev pytest -q tests/test_nothing_local.py -vv 2>&1 | grep -E "test_windows.py:[0-9]+" -o | sort -u
Exit: 0
Output:
    test_windows.py:636

### Call 40

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_windows.py"); t = p.read_text()
    head, sep, tail = t.partition("# 332: a host's commands run")
    tail = tail.replace("/home/<name>/", "/opt/p/").replace("C:\\Users\\u\\AppData\\Local", "D:\\Cache").replace("C:\\Users\\u\\bin", "D:\\Tools")
    p.write_text(head + sep + tail)
    EOF
    grep -n "home/u\|Users" tests/test_windows.py tests/test_autopilot.py tests/test_hand_gate.py tests/test_adoption.py tests/test_modules.py | grep -v "^.*:#" | head; grep -n "Users" docs/REFERENCE.md | head -3; uv run --group dev pytest -q tests/test_nothing_local.py tests/test_windows.py 2>&1 | tail -1
Exit: 0
Output:
    tests/test_hand_gate.py:409:        "046*, /Users/"
    tests/test_hand_gate.py:421:    assert "work/<046>*, /Users/<name>/x, /home/<name>/x and ~/<dir>/x" in ours
    252 passed in 5.88s

### Call 41

Command:
    uv run --group dev pytest -q -n 4 tests/test_windows.py tests/test_modules.py tests/test_autopilot.py tests/test_hand_gate.py tests/test_nothing_local.py tests/test_adoption.py::test_a_host_command_finds_the_persons_python
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 12%]
    ........................................................................ [ 25%]
    ........................................................................ [ 37%]
    ........................................................................ [ 50%]
    ........................................................................ [ 63%]
    ........................................................................ [ 75%]
    ........................................................................ [ 88%]
    ...................................................................      [100%]
    571 passed in 25.58s

### Call 42

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    392 files already formatted

