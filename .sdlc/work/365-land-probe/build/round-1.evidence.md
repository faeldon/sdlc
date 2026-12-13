# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7eb86637-e45e-45ab-9d76-41e4286607f9
Task: build

### Call 1

Command:
    ls .sdlc/work/365-land-probe && cat .sdlc/work/365-land-probe/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Verification

    Run unattended (the factory's gate):

    ```
    ./check.sh
    uv run --group dev pytest -q tests/test_land.py -k probe
    uv run --group dev pytest -q tests/test_autopilot.py -k probe
    uv run --group dev pytest -q tests/test_windows.py tests/test_factory_docs.py tests/test_skills.py
    uv run --group dev pytest -q -m portable
    ```

    Healthy: every command exits 0. `-k probe` selects the R1–R11 tests and all pass. `-m portable` includes the R5/R6 parsing tests, and the pinned-copy test for R12 passes. `claude plugin validate --strict` reports no error.

    A person's check, not a requirement's: on a scratch host with the factory enabled, set `[land] probe = "sh {checkout}/../probe.sh"` (a script that prints `SDLC-PROBE: refuse: table empty for widget-x`) on the base branch, bring one change t

    ?? .sdlc/work/365-land-probe/
    d8a1a3f3 Close 360-measure-step-cores
    98210659 Measure the cores and memory each heavy factory step uses
    90f08fc5 File 2026-12-13-26

### Call 2

Command:
    wc -l plugins/factory/scripts/*.py scripts/sdlc.py && grep -n "def land_signals\|def cmd_land_check\|def _land_readiness\|SIGNAL_KINDS\|def land_shown\|def land_question\|^import\|^from" plugins/factory/scripts/landing.py | head -50
Exit: 0
Output:
    38:from __future__ import annotations
    40:import hashlib
    41:import json
    42:import os
    43:import re
    44:import shlex
    45:import subprocess
    46:import sys
    47:import tempfile
    48:import time
    49:from collections.abc import Iterator
    50:from contextlib import ExitStack, contextmanager
    51:from pathlib import Path
    669:def land_shown(batch: list[dict]) -> str:
    777:SIGNAL_KINDS = (
    798:def land_signals(
    820:    `kinds`, when given, gets each signal's kind (`SIGNAL_KINDS`) added, one for each string, in
    962:def land_question(
    1055:def cmd_land_check(root: Path, idents: list[str]) -> int:
    1692:def _land_readiness(root: Path, folder: Path, by: str) -> dict:

### Call 3

Command:
    grep -n "def _base_tree\|def _git_env\|def _remove_workspace\|def _kill_group\|def _their_words\|def _fill\|def _host_scope\|CASE_SCOPE_TIMEOUT =\|def host_env\|def _sh\b\|def _sh(" scripts/sdlc.py
Exit: 0
Output:
    835:def _sh(command: str) -> list[str]:
    848:def host_env(
    4278:CASE_SCOPE_TIMEOUT = 60
    4430:def _remove_workspace(ws: Path) -> bool:
    4674:def _fill(command: str, **values: str) -> str:
    4681:def _git_env(root: Path, env: dict[str, str], *args: str) -> str | None:
    4695:def _base_tree(home: Path, commit: str) -> Iterator[Path | None]:
    4720:def _their_words(line: str) -> str:
    4726:def _kill_group(proc: subprocess.Popen) -> None:
    4757:def _host_scope(tree: Path, checkout: Path, merge_base: str, command: str) -> dict:

### Call 4

Command:
    sed -n 4270,4290p scripts/sdlc.py && sed -n 4425,4460p scripts/sdlc.py && sed -n 4660,4830p scripts/sdlc.py
Exit: 0
Output:
            return unread("`cap_usd` isn't a non-negative number")
        skills = data.get("skills", [])
        if not isinstance(skills, list) or not all(isinstance(s, str) for s in skills):
            return unread("`skills` isn't a list of names")
        return {
            "skills": skills,
            "scope": list(dict.fromkeys(c["name"] for c in cases)),
            "cases": {c["name"]: {"suite": c.get("suite"), "allowance": c.get("allowance")}
                      for c in cases},
            "cap_usd": cap,
        }  # fmt: skip


    def _cases_report(root: Path, path: Path | None) -> dict:
        """What `cases` prints and `preflight` carries: whether this repo has the suite, its cases,
        for change `path` the ones its diff calls for and the cap, and the last runs. Two sources, in
        order (313): this plugin's own `evals/`, then a host's `[cases]` from the base branch, whose
        `scope` runs only for a change (`_host_scope()`); with neither, `available` false and nothing
        else is read."""
        home = main_root(root)

### Call 5

Command:
    grep -n "_host_scope(\|_base_tree(" scripts/sdlc.py | head; grep -n "def git_env\|def child_env\|def host_env\|def _sh\b\|def _sh(\|def _base(\|def main_root\|def _git(\|def _fill\|def _base_factory\|def _land(\|^DEFAULTS\|\"land\": {" plugins/factory/scripts/factory.py
Exit: 0
Output:
    4683:    (`_base_tree()`)."""
    4695:def _base_tree(home: Path, commit: str) -> Iterator[Path | None]:
    4757:def _host_scope(tree: Path, checkout: Path, merge_base: str, command: str) -> dict:
    4758:    """Run a host's `scope` once, from the base branch's `tree` (`_base_tree()`, 325 R1),
    4788:        # `subprocess.run` would, before `_base_tree()` removes its working directory.
    4828:    `scope` runs only for a change (`_host_scope()`); with neither, `available` false and nothing
    4848:        with _base_tree(home, host["commit"]) as tree:
    4851:            return out | _host_scope(tree, checkout.resolve(), base, host["scope"])
    4982:    `run` from a fresh checkout of the base branch (`_base_tree()`, 325), `{base}` the merge base,
    254:DEFAULTS: dict = {
    260:    "land": {"auto": True, "batch": 5, "moves": 3, "behind": 20},
    617:def _git(root: Path, *args: str) -> str | None:
    639:def _sh(command: str) -> list[str]:
    652:def host_env(
    692:def git_env(over: dict[str, str] | None = None) -> dict[str, str]:
    879:def _base_factory(root: Path) -> dict:
    919:def _land(root: Path) -> tuple[dict, list[str]]:
    1270:def _base(root: Path) -> str | None:
    5666:def child_env(cpus: int | None = None) -> dict[str, str]:
    10012:def _fill(command: str, **values: object) -> str:

### Call 6

Command:
    F=plugins/factory/scripts/factory.py; sed -n 250,275p $F; sed -n 610,720p $F; sed -n 875,960p $F; sed -n 1265,1290p $F; sed -n 5660,5690p $F; sed -n 4835,4860p scripts/sdlc.py; grep -n "def git_env" -A15 scripts/sdlc.py
Exit: 0
Output:
            paths = [p for _, p_, to in (found[1] if found else []) for p in (p_, to) if p]
            out["scope"] = cases_scope(paths, tags)
            out["cap_usd"] = int(CASE_CAP["change"][1])
        runs = _case_runs(home)
    895:def git_env(over: dict[str, str] | None = None) -> dict[str, str]:
    896-    """The environment for every git call the scripts make (333): `host_env()`, so a hook git
    897-    fires finds the person's `python`, never the plugin's, with `over` (a call's own
    898-    `GIT_EDITOR`, `GIT_TERMINAL_PROMPT`, `GIT_INDEX_FILE`) laid on top. A new dict each call,
    899-    read then, never cached. `factory.py` keeps a copy, pinned."""
    900-    return {**host_env(), **(over or {})}
    901-
    902-
    903-def python_found(env: dict[str, str]) -> str:
    904-    """The gate record's `Python:` (332 R9): the first `python`, else `python3`, that `env`'s
    905-    `PATH` finds, or `none on PATH`. What this `PATH` finds first, never proof of what a check ran:
    906-    on Windows, Git's `sh` searches its own translation of it. `factory.py` keeps a copy, pinned."""
    907-    path = next((v for k, v in env.items() if k.upper() == "PATH"), None)
    908-    found = path and (shutil.which("python", path=path) or shutil.which("python3", path=path))
    909-    return found or "none on PATH"
    910-

### Call 7

Command:
    sed -n 4640,4660p scripts/sdlc.py; L=plugins/factory/scripts/landing.py; sed -n 1,37p $L; sed -n 52,80p $L; sed -n 660,1130p $L
Exit: 0
Output:
        """A host's `[cases]` `scope` and `run`, read from the base branch's config alone
        (`_config_at()`), so a change can't add, drop or reword its own (313 R4), and the `commit`
        they were read at, the base branch's tip, whose tree they run from (`_base_tree()`, 325): one
        commit for the config and the code, however the branch moves. None when the table names only
        one of them (R2), when there is no base branch, or when its config won't parse."""
        commit = _git(home, "rev-parse", "--verify", "-q", f"{trunk}^{{commit}}") if trunk else None
        cfg = _config_at(home, commit) if commit else None
        table = (cfg or {}).get("cases") or {}
    """landing — the factory's landing and train, apart from `factory.py` so a review can name them.

    What lives here is the factory's one place that commits, and the code that moves a host's
    branches: `land` (`cmd_land()`, `cmd_land_close()`, `cmd_land_fix()`), `land-check`, `train`
    (`cmd_train()`, its state `TRAIN_STATE` in the git common dir, and `train --run`'s loop under
    `TRAIN_RUN_LOCK`), `resolve` (`cmd_resolve()` and the rebase it stacks a change with) and
    `land-verdicts`. This repo lists the file in `[review] sensitive`, read from the base branch, so a
    change touching it is reviewed at full depth with the security reviewer, while a change elsewhere
    in `factory.py` can stay light.

    ...
    </persisted-output>

### Call 8

Command:
    L=plugins/factory/scripts/landing.py; sed -n 1685,1760p $L; grep -n "def land_batch" -A80 plugins/factory/scripts/autopilot.py | head -120; grep -n "RISK_OTHER\|SIGNAL_KINDS\|risk_weights" plugins/factory/scripts/autopilot.py | head -20
Exit: 0
Output:
    1328-    rec = factory.closes(main, base)[0].get(name)
    1329-    if not upstream or not rec:
    1330-        return False
    1331-    close = factory._git(main, "log", "--first-parent", "--format=%H %s", base) or ""
    1332-    sha = next((ln.split()[0] for ln in close.splitlines()
    1333-                if ln.split(" ", 1)[-1] == f"{factory.CLOSE_PREFIX}{name}"), None)  # fmt: skip
    1334-    if not sha:
    1335-        return False
    1336-    done = subprocess.run(
    65:# `[autopilot.risk_weights]`. `impact` weighs 3 only for a major impact.
    68:RISK_OTHER = 1
    180:        if key in ("debt_weights", "risk_weights") and isinstance(value, dict):
    190:    risk = table.get("risk_weights") if isinstance(table.get("risk_weights"), dict) else {}
    195:    kinds = {*factory.landing.SIGNAL_KINDS, *RISK_FACTORS}
    196:    base_risk = {**{k: RISK_OTHER for k in factory.landing.SIGNAL_KINDS}, **RISK_WEIGHTS}
    197:    cfg["risk_weights"], more = _weights({**base_risk, **RISK_FACTORS}, risk, "risk_weights", kinds)
    532:    weights = state["config"]["risk_weights"]
    541:                total += RISK_OTHER
    543:                total += weights.get(kind, RISK_OTHER)
    1850:        f"- change risk limit {cfg['risk']}, weights {json.dumps(cfg['risk_weights'])}",

### Call 9

Command:
    ls tests | head -80; grep -n "def test_a_timed_out_scope_takes_its_children_with_it" -A50 tests/*.py | head -70; grep -n "_utf8_streams\|def _body\|def _source\|inspect.getsource" tests/test_windows.py | head -20
Exit: 0
Output:
    tests/test_host_cases.py-585-    and the wait after it is `CASE_KILL_GRACE`, even when the pipes never close."""
    tests/test_host_cases.py-586-    started: list[dict] = []
    tests/test_host_cases.py-587-    waits: list[float | None] = []
    tests/test_host_cases.py-588-    killed: list[list[str]] = []
    tests/test_host_cases.py-589-
    tests/test_host_cases.py-590-    closed: list[str] = []
    tests/test_host_cases.py-591-
    tests/test_host_cases.py-592-    class Pipe:
    tests/test_host_cases.py-593-        def __init__(self, name):
    tests/test_host_cases.py-594-            self.name = name
    tests/test_host_cases.py-595-
    tests/test_host_cases.py-596-        def close(self):
    tests/test_host_cases.py-597-            closed.append(self.name)
    tests/test_host_cases.py-598-
    tests/test_host_cases.py-599-    class Proc:
    tests/test_host_cases.py-600-        pid = 4321
    tests/test_host_cases.py-601-        returncode = None
    tests/test_host_cases.py-602-
    612:    of `_utf8_streams`, pinned here as the other copies are."""
    614:    assert _function(factory, "_utf8_streams") == _function(SDLC_PY, "_utf8_streams")

### Call 10

Command:
    sed -n 1,80p tests/test_windows.py; grep -n "def _function" -A25 tests/test_windows.py; grep -n "signal\|top.level\|def test_no_platform" tests/test_windows.py | head -20
Exit: 0
Output:
    593-        fn.body = fn.body[1:]
    594-    return ast.unparse(fn)
    595-
    596-
    597-def test_the_command_tracker_s_shell_is_sdlc_s() -> None:
    598-    """R7: `trackers/command.py` can't import `sdlc.py`, so it keeps a copy, pinned here."""
    599-    tracker = REPO / "scripts" / "trackers" / "command.py"
    600-    assert _function(tracker, "_sh") == _function(SDLC_PY, "_sh")
    601-
    602-
    603-def test_the_factory_s_shell_is_sdlc_s() -> None:
    604-    """The factory runs the host's gate and `[ui]`'s commands, and its cached copy has no
    605-    `sdlc.py`, so it keeps a copy of `_sh`, pinned here."""
    606-    factory = REPO / "plugins" / "factory" / "scripts" / "factory.py"
    607-    assert _function(factory, "_sh") == _function(SDLC_PY, "_sh")
    608-
    609-
    610-def test_the_factory_s_streams_are_sdlc_s() -> None:
    611-    """Nit 2026-11-04-14: the factory's cached copy has no `sdlc.py` to import, so it keeps a copy
    612-    of `_utf8_streams`, pinned here as the other copies are."""

### Call 11

Command:
    wc -l tests/test_land.py tests/factory_helpers.py; sed -n 1,80p tests/test_land.py; grep -n "^def \|^from\|^import" tests/factory_helpers.py | head -80
Exit: 0
Output:
    189:def _main_moves(root: Path, *names: str) -> None:
    202:def _verdicts(root, capsys, head=None) -> dict:
    209:def _record(root, capsys, head: str) -> tuple[int, dict]:
    213:def _head(root: Path) -> str:
    223:def _touch(root: Path, path: str) -> None:
    228:def _report(root: Path, n: int, text: str) -> None:
    238:def _from_main(tmp_path: Path, stage: str = "design") -> tuple[Path, Path]:
    253:def _on_main(root: Path, factory_toml: str) -> None:
    266:def _gate_config(root: Path, command: str, extra: str = "") -> None:
    278:def _gate(root, capsys) -> tuple[int, dict]:
    282:def _fixed(root: Path, n: int = 1) -> None:
    292:def _step(root: Path) -> Path:
    296:def _fields(root: Path) -> dict:
    310:def _escalated(root: Path, rounds: int = 3, decision: str = RECONSIDERED) -> Path:
    320:def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:
    330:def _commit_on_main(root: Path, name: str, text: str) -> None:
    336:def _files(folder: Path) -> dict[str, bytes]:
    359:def _tier1_run(
    374:def _upgraded(root: Path, folder: Path, n: int = 2) -> None:
    431:def _answered_round(root: Path, capsys, monkeypatch, *paths: str) -> Path:

### Call 12

Command:
    grep -n "^def \|cmd_land_check" tests/test_land.py | head -150
Exit: 0
Output:
    2569:def test_gate_land_refuses_a_landing_record_it_didnt_write(tmp_path, capsys) -> None:
    2595:def test_a_failed_held_or_stale_precheck_lands_as_today(tmp_path, capsys, how) -> None:
    2618:def _ledger_rows(tree: Path) -> list[dict]:
    2626:def test_accept_vouches_for_its_record_and_refuses_one_it_didnt_write(tmp_path, capsys) -> None:
    2651:def test_a_record_forged_while_accept_ran_is_never_appended_to(tmp_path, capsys) -> None:
    2675:def _forge(path: Path, head: str, build: str) -> None:
    2686:def test_land_refuses_a_hand_written_record(tmp_path, capsys, record) -> None:
    2710:def test_factory_cases_writes_the_note_ship_reads_or_stops(tmp_path, capsys, monkeypatch) -> None:
    2763:def test_factory_cases_skip_writes_why_and_runs_nothing(tmp_path, capsys, monkeypatch) -> None:
    2783:def _a_failed_run(root: Path, name: str = "cases-2026-11-18-1") -> str:
    2799:def test_a_failed_case_is_a_signal_not_a_refusal(tmp_path, capsys, monkeypatch) -> None:
    2816:    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    2852:def test_accept_and_cases_record_their_landing_step(tmp_path, capsys, monkeypatch) -> None:
    2883:def test_land_refuses_a_change_whose_checks_or_cases_havent_run(
    2925:def test_a_landing_carries_drops_and_confirms_once(tmp_path, capsys) -> None:
    2993:def test_a_carried_note_keeps_its_continuation_lines(tmp_path, capsys) -> None:
    3005:    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    3021:def test_an_unproposed_seed_is_titled_from_its_first_sentence(tmp_path) -> None:
    3046:def test_the_approver_proposes_dispositions_and_recovery(tmp_path, capsys) -> None:
    3068:    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])

### Call 13

Command:
    sed -n 420,480p tests/test_land.py; sed -n 720,800p tests/test_land.py; sed -n 985,1000p tests/test_land.py; sed -n 1455,1478p tests/test_land.py; sed -n 250,266p tests/factory_helpers.py; grep -n "def _land_cfg\|probe\|def _host\b\|def _host(" tests/test_land.py tests/test_host_cases.py | head
Exit: 0
Output:
        tmp_path, capsys
    # ---------------------------------------------------------------- the [ui] table and its reviewers


    def _on_main(root: Path, factory_toml: str) -> None:
        """Commit `factory_toml` as the base branch's `.sdlc/factory.toml`, back on the change after."""
        _git(root, "checkout", "-q", "main")
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "factory.toml").write_text(factory_toml, encoding="utf-8")
        _git(root, "add", ".sdlc/factory.toml")
        _git(root, "commit", "-q", "-m", "factory")
        _git(root, "checkout", "-q", NAME)


    # ---------------------------------------------------------------- the gate


    def _gate_config(root: Path, command: str, extra: str = "") -> None:
    tests/test_host_cases.py:128:def _host(tmp_path: Path, monkeypatch, config: str | None = "", branch_config: str | None = None,
    tests/test_host_cases.py:324:        (tmp_path / "probe").symlink_to("nowhere")

### Call 14

Command:
    sed -n 1,60p tests/in_process.py; grep -n "Popen\|def in_process\|REAL_PROCESS_TESTS" tests/in_process.py | head -20
Exit: 0
Output:
        ("retro", "_READERS"),
    )
    # The module-level names bound to an empty value that are no cache, each with its reason;
    # `test_every_module_cache_is_reset_or_named` fails on any other.
    EXEMPT = {
        "COMMANDS": "filled at import, by each `@command`",
        "LOOP_MARKERS": "put back after each call, as the call found it",
        "_GIT_MEMO": "checked: a step is refused while it is open",
        "_LOCK_DEPTH": "checked: a call is refused while it shows `_main_lock()` held",
        "RETIRED_KEYS": "a constant table no code writes",
        "_READING": "cleared by `_read_memory()` before each memory reading it keeps",
        "factory": "a binding, set to `factory.py`'s globals as the module loads",
    9:boundary set (`REAL_PROCESS_TESTS`, marked `real_processes`), which keeps real child processes
    26:REAL_PROCESS_TESTS = frozenset(
    65:_REAL_POPEN = subprocess.Popen
    90:    """`subprocess.Popen`, refusing a script process outside the boundary set (R7): `run`,
    91:    `check_output` and `Popen` itself all start through it."""
    97:                "mark the test real_processes and add it to REAL_PROCESS_TESTS"
    233:def in_process(monkeypatch, factory, sdlc) -> None:
    240:    monkeypatch.setattr(subprocess, "Popen", _Guarded)

### Call 15

Command:
    sed -n 62,110p tests/in_process.py
Exit: 0
Output:
        `check_output` and `Popen` itself all start through it."""

        def __init__(self, args, *rest, **kwargs) -> None:
            if _script_argv(args):
                raise InProcessRefused(
                    f"a script process outside the boundary set: {args!r}; run it in-process, or "
                    "mark the test real_processes and add it to REAL_PROCESS_TESTS"
                )
            super().__init__(args, *rest, **kwargs)


    def _bound(sdlc, name: str):
        return sdlc if name == "sdlc" else getattr(sdlc, name, None)


    @contextmanager
    def _as_a_child(factory, sdlc, argv: list[str], cwd: Path, env: dict[str, str], step: bool):
        """The process state a child would start with, for the `with` block: `sys.argv`, the working
        directory, `os.environ` (cleared and refilled from `env`), an empty stdin, stdout and stderr
        captured into the two `io.StringIO`s it yields, `factory.LOOP_MARKERS` empty, the caches a

### Call 16

Command:
    grep -n "land_batch\|person's step is in it\|skills' cases are in its scope" tests/test_autopilot.py | head; grep -n "def main_root" plugins/factory/scripts/factory.py
Exit: 0
Output:
    354:    got = ap.land_batch(tmp_path, state, [stepped, plain])
    356:        stepped: "a person's step is in it: only the person runs or confirms it"
    363:def test_land_batch_skips_a_current_pass(tmp_path, monkeypatch) -> None:
    385:    got = ap.land_batch(tmp_path, state, [passed, plain])
    649:    assert state["config"]["land_batch"] == 5, "land.batch fixed at --begin"
    1502:    "cases": (ENABLED, "skills' cases are in its scope"),

### Call 17

Command:
    sed -n 310,395p tests/test_autopilot.py; sed -n 1490,1560p tests/test_autopilot.py
Exit: 0
Output:
        steps.hooks["carry"] = approve
        real_reply = steps.reply

        def reply(argv, cwd):
            out = real_reply(argv, cwd)
            folder = cwd / ".sdlc" / "work" / cwd.name
            if argv[0] == "agent" and "approve" in argv and cause in ("reconsider", "gate reason"):
                tail = (
                    "\n## Reconsider the approach\n\nSplit it.\n"
                    if cause == "reconsider"
                    else "\n- ESCALATED: gate: the suite fails on main\n"
                )
                (folder / "decision.md").write_text(
                    decision.replace("READY", "ESCALATE") + tail, encoding="utf-8"
                )
            if argv[0] == "land-check" and cause in ("excluded", "cases"):
                name = out["batch"][0]["change"]
                if cause == "excluded":
                    return {"batch": [], "excluded": [{"change": name, "excluded": ["no recover"]}]}

### Call 18

Command:
    S=plugins/factory/skills/land/SKILL.md; grep -n "cases approved as shown\|person's steps to run\|signal\|fullest" $S | head -30; grep -n "fullest\|approved as shown" tests/test_skills.py | head; grep -n "\[land\]" plugins/factory/README.md docs/REFERENCE.md | head; grep -n "the one host command a" AGENTS.md
Exit: 0
Output:
    84:signal.
    90:decision, its impact, the changes it overlaps (where a rebase may conflict), and each signal.
    110:its rerun too), one the sandbox spoiled, or a skipped run is no stop here but a signal the question
    116:run twice, each run being paid. Then run `land-check <NNN…>` again over the batch, so its signals,
    120:`its failed, inconclusive or skipped skills' cases approved as shown`, whose yes approves them as `/sdlc:ship`'s
    124:asking`, and go to Step 3 with `--by auto`. A signal is anything the plugin's rules don't let it
    143:your own. Its fullest form, each clause there only when some change in the batch has what it
    146:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when
    296:  A fix made while landing stays a signal for the change, so a later landing never passes it by
    1684:    assert clause in wait, "the question's fullest form names the gate"
    1905:    assert "approved as shown" in step1
    plugins/factory/README.md:159:  `[land] behind` commits behind the base branch is a signal, so you see it before the yes. Then the
    plugins/factory/README.md:162:  train, every change not landed re-stacks onto it and the tip is gated again, up to `[land] moves`
    plugins/factory/README.md:164:  no new gate or review and nothing counted against `[land] moves`. A rerun resumes a train under
    plugins/factory/README.md:816:[land]                                     # /sdlc-factory:land, read from the base branch
    plugins/factory/README.md:863:`mode`, `gate_jobs`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[land]`, `[autopilot]` and
    docs/REFERENCE.md:948:often the base branch has moved out of `[land] moves`, register-only moves aside, a change's
    docs/REFERENCE.md:1994:a batch with no risk signal (`[land] auto` in `.sdlc/factory.toml`, read from the base branch,
    docs/REFERENCE.md:1995:default on; `[land] batch`, default 5; `[land] behind`, default 20, the commits a change's branch
    297:change's checkout given to it as `{checkout}`: the one host command a `READ_ONLY` command runs,

### Call 19

Command:
    grep -rn "must be auto = true\|_land(\b\|factory._land(" tests/ | head; grep -n "NAME =\|^def _repo\|^def _change" tests/factory_helpers.py tests/test_autopilot.py | head
Exit: 0
Output:
    tests/test_archive.py:2981:    factory._record_land(root, folder, "checks")
    tests/test_archive.py:2982:    factory._record_land(root, folder, "ship")
    tests/test_board.py:935:def test_reviews_count_up_as_they_land(repo) -> None:
    tests/test_adoption.py:67:def _land(root: Path, number: str, slug: str, rel: str) -> None:
    tests/test_adoption.py:152:    _land(root, "002", "after-the-move", ".sdlc/work")
    tests/test_land.py:5239:    factory._record_land(root, folder, "checks")
    tests/test_land.py:5240:    factory._record_land(root, folder, "ship")
    tests/test_land.py:5241:    factory._record_land(root, folder, "ship")
    tests/test_land.py:5242:    factory._record_land(root, folder, "gate")
    tests/test_land.py:5269:    factory._record_land(root, folder, "stop", problems)
    tests/factory_helpers.py:30:NAME = "008-reopen-drafts"
    tests/factory_helpers.py:77:def _change(
    tests/factory_helpers.py:228:def _report(root: Path, n: int, text: str) -> None:
    tests/test_autopilot.py:760:def _repo(tmp_path: Path, toml: str = ENABLED) -> Path:

### Call 20

Command:
    grep -rn "land.behind must\|\[land\]\\\\n" tests/*.py | head
Exit: 0
Output:
    tests/test_autopilot.py:596:        "land.auto off": ENABLED + "\n[land]\nauto = false\n",
    tests/test_land.py:4041:    (root / ".sdlc" / "factory.toml").write_text(f"[land]\nmoves = {moves}\n", encoding="utf-8")
    tests/test_land.py:4092:    (root / ".sdlc" / "factory.toml").write_text("[land]\nbehind = 5\n", encoding="utf-8")
    tests/test_land.py:4099:        (root / ".sdlc" / "factory.toml").write_text(f"[land]\nbehind = {bad}\n", "utf-8")
    tests/test_land.py:4105:    (root / ".sdlc" / "factory.toml").write_text("[land]\nbehind = 5\n", encoding="utf-8")
    tests/test_land.py:4333:    (root / ".sdlc" / "factory.toml").write_text("[land]\nmoves = 10\n", encoding="utf-8")
    tests/test_train.py:1967:    (root / ".sdlc" / "factory.toml").write_text("[land]\nmoves = 1\n", encoding="utf-8")
    tests/test_train.py:2063:    (root / ".sdlc" / "factory.toml").write_text("[land]\nmoves = 1\n", encoding="utf-8")

### Call 21

Command:
    sed -n 4080,4125p tests/test_land.py; tail -40 tests/test_land.py
Exit: 0
Output:
        def run(argv, **kwargs):
            seen.append((argv, kwargs.get("env")))
            return subprocess.CompletedProcess(argv, 0, b"" if "encoding" not in kwargs else "x\n", "")

        monkeypatch.setattr(factory.subprocess, "run", run)
        plain = factory.git_env()
        assert own not in plain["PATH"].split(os.pathsep) and "VIRTUAL_ENV" not in plain
        factory._git(tmp_path, "status")
        with factory.git_memo():
            factory._git(tmp_path, "rev-parse", "HEAD")
            factory._git(tmp_path, "rev-parse", "HEAD")
        assert [argv[3:] for argv, _ in seen] == [["status"], ["rev-parse", "HEAD"]], "kept once"
        assert all(env == plain for _, env in seen), seen
        seen.clear()
        editor = {"GIT_EDITOR": "true"}
        factory.landing._git_run(tmp_path, ["rebase", "--continue"], env=editor)
        factory.landing._git_run(tmp_path, ["cat-file", "blob", "abc"], binary=True)
        assert [env for _, env in seen] == [factory.git_env(editor), plain], seen
        assert seen[0][1]["GIT_EDITOR"] == "true"

### Call 22

Command:
    cat >> tests/test_land.py <<'EOF'


    # ---------------------------------------------------------------- the host's landing probe (365)


    def _probe_main(root: Path, toml: str) -> None:
        """Commit `toml` as the base branch's `.sdlc/factory.toml`, from the main checkout."""
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "factory.toml").write_text(toml, encoding="utf-8", newline="\n")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "factory.toml")


    def test_the_probe_is_the_base_branchs_alone(tmp_path) -> None:
        """365 R1: `[land] probe` is read from the base branch alone, unset by default; a change that
        sets or edits its own is never read."""
        root = _repo(tmp_path)
        assert factory.load_config(root)[0]["land"]["probe"] is None, "unset by default"
        _git(root, "checkout", "-q", "-b", "change")
        (root / ".sdlc").mkdir()
        (root / ".sdlc" / "factory.toml").write_text('[land]\nprobe = "sh mine.sh"\n', "utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "a change sets its own probe")
        assert factory.load_config(root)[0]["land"]["probe"] is None, "never the change's own"
        _git(root, "checkout", "-q", "main")
        _probe_main(root, '[land]\nprobe = "sh probe.sh {checkout}"\n')
        _git(root, "checkout", "-q", "change")
        _git(root, "merge", "-q", "-X", "ours", "main", "-m", "edit it")
        (root / ".sdlc" / "factory.toml").write_text('[land]\nprobe = "true {checkout}"\n', "utf-8")
        _git(root, "commit", "-q", "-am", "a change edits the base branch's probe")
        assert factory.load_config(root)[0]["land"]["probe"] == "sh probe.sh {checkout}"


    @pytest.mark.parametrize("bad", ["3", '""', '"   "', "true", '["sh"]'])
    def test_a_probe_that_isnt_a_command_warns_and_runs_nothing(tmp_path, monkeypatch, bad) -> None:
        """365 R1: a non-string or blank `probe` is a warning, and counts as unset."""
        root = _repo(tmp_path)
        _probe_main(root, f"[land]\nprobe = {bad}\n")
        cfg, warnings = factory.load_config(root)
        assert cfg["land"]["probe"] is None, bad
        assert any("land.probe" in w for w in warnings), (bad, warnings)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "probe_is_the_base or isnt_a_command" 2>&1 | tail -5
Exit: 0
Output:
    FAILED tests/test_land.py::test_a_probe_that_isnt_a_command_warns_and_runs_nothing[""]
    FAILED tests/test_land.py::test_a_probe_that_isnt_a_command_warns_and_runs_nothing["   "]
    FAILED tests/test_land.py::test_a_probe_that_isnt_a_command_warns_and_runs_nothing[true]
    FAILED tests/test_land.py::test_a_probe_that_isnt_a_command_warns_and_runs_nothing[["sh"]]
    6 failed, 195 deselected in 2.65s

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/factory.py"); s=p.read_text()
    s=s.replace('''    "land": {"auto": True, "batch": 5, "moves": 3, "behind": 20},''','''    # `probe`: the host's command `land-check` runs for each change from the base branch's tree
        # (365), unset by default.
        "land": {"auto": True, "batch": 5, "moves": 3, "behind": 20, "probe": None},''',1)
    old='''    many commits behind the base branch a change is before `land-check` signals it (289 R1). A
        change can't turn any of them for itself."""'''
    new='''    many commits behind the base branch a change is before `land-check` signals it (289 R1), and
        `probe`, the host's command `land-check` runs for each change (`landing.run_probe()`, 365 R1),
        a non-blank string. A change can't turn any of them for itself."""'''
    assert old in s; s=s.replace(old,new,1)
    old='''            out[key] = value
            else:
                warnings.append(
                    f"land.{key} must be auto = true|false, batch, moves or behind = a whole number"
                )'''
    new='''            out[key] = value
            elif key == "probe" and isinstance(value, str) and value.strip():
                out["probe"] = value
            else:
                warnings.append(
                    f"land.{key} must be auto = true|false, batch, moves or behind = a whole number, "
                    "or probe = a command"
                )'''
    assert old in s; s=s.replace(old,new,1)
    p.write_text(s)
    p=Path("tests/test_land.py"); s=p.read_text()
    s=s.replace("def test_a_probe_that_isnt_a_command_warns_and_runs_nothing(tmp_path, monkeypatch, bad) -> None:","def test_a_probe_that_isnt_a_command_warns_and_runs_nothing(tmp_path, bad) -> None:")
    p.write_text(s)
    EOF
    grep -n "must be auto = true\|land must be a table" -r plugins tests docs | head
Exit: 0
Output:
    plugins/factory/scripts/factory.py:931:        return out, ["land must be a table of auto, batch, moves and behind"]
    plugins/factory/scripts/factory.py:946:                f"land.{key} must be auto = true|false, batch, moves or behind = a whole number, "

### Call 24

Command:
    sed -i '' 's/"land must be a table of auto, batch, moves and behind"/"land must be a table of auto, batch, moves, behind and probe"/' plugins/factory/scripts/factory.py && grep -n "land must be a table" plugins/factory/scripts/factory.py
Exit: 0
Output:
    931:        return out, ["land must be a table of auto, batch, moves, behind and probe"]

### Call 25

Command:
    git status --short && uv run --group dev pytest -q tests/test_land.py -k "probe_is_the_base or isnt_a_command" 2>&1 | tail -3
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M tests/test_land.py
    ?? .sdlc/work/365-land-probe/
    ......                                                                   [100%]
    6 passed, 195 deselected in 1.98s

### Call 26

Command:
    cat >> tests/test_land.py <<'EOF'


    # What a probe script on the base branch says: its first argument must be the change's checkout.
    PROBE_SH = (
        'test "$#" -eq 1 && test -d "$1" || { echo "SDLC-PROBE: refuse: bad args $#"; exit 0; }\n'
        'echo "SDLC-PROBE: refuse: base says no to $1"\n'
    )


    def _probed(tmp_path: Path, name: str = "change tree") -> tuple[Path, Path]:
        """A main checkout whose base branch holds `probe.sh`, and a worktree for branch `change`
        at a path holding a space, with one commit of its own."""
        root = _repo(tmp_path)
        (root / "probe.sh").write_text(PROBE_SH, encoding="utf-8", newline="\n")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "probe")
        tree = root / ".claude" / "worktrees" / name
        _git(root, "worktree", "add", "-q", "-b", "change", str(tree))
        (tree / "README.md").write_text("changed\n", encoding="utf-8", newline="\n")
        _git(tree, "commit", "-q", "-am", "change")
        return root, tree


    @pytest.mark.portable
    @pytest.mark.parametrize(
        "stdout, want",
        [
            ("SDLC-PROBE: pass\n", None),
            ("noise\nSDLC-PROBE: pass\n\n\n", None),
            ("SDLC-PROBE: pass\r\n\r\n", None),
            ("SDLC-PROBE: refuse: table empty\n", ("refused", '"table empty"')),
            ("x\r\nSDLC-PROBE: refuse: table empty  \r\n", ("refused", '"table empty"')),
            ("SDLC-PROBE: refuse: " + "y" * 300 + "\n", ("refused", '"' + "y" * 200 + '"')),
        ],
    )
    def test_the_probe_answer_is_read_from_its_last_line(stdout, want) -> None:
        """365 R5: an exit 0 is read from its last non-empty stdout line: `pass` is no signal, a
        refusal is the host's reason, quoted and cut to 200 characters."""
        assert factory.landing.probe_answer(0, stdout, "") == want


    @pytest.mark.portable
    @pytest.mark.parametrize(
        "code, stdout, stderr, said",
        [
            (3, "SDLC-PROBE: pass\n", "", 'exit 3, the probe said: "SDLC-PROBE: pass"'),
            (1, "out\n", "boom\n", 'exit 1, the probe said: "boom"'),
            (2, "", "", "exit 2"),
            (0, "", "", "printed nothing"),
            (0, "all good\n", "", '"all good"'),
            (0, "SDLC-PROBE: refuse:\n", "", '"SDLC-PROBE: refuse:"'),
            (0, "SDLC-PROBE: refuse:   \n", "", "SDLC-PROBE: refuse:"),
            (0, "SDLC-PROBE: maybe\n", "", '"SDLC-PROBE: maybe"'),
        ],
    )
    def test_a_probe_answer_that_doesnt_read_is_unread(code, stdout, stderr, said) -> None:
        """365 R6: a non-zero exit, no line, or a last line that is neither answer (a refusal with an
        empty reason among them) is `unread`, with why, never a pass."""
        got = factory.landing.probe_answer(code, stdout, stderr)
        assert got is not None and got[0] == "unread" and said in got[1], got


    def test_the_probe_runs_the_base_branchs_script(tmp_path) -> None:
        """365 R3, R4: the probe runs from the base branch's tree, so a change that edits the script
        it names still gets the base branch's answer, and a worktree path holding a space reaches it
        as one argument."""
        root, tree = _probed(tmp_path)
        (tree / "probe.sh").write_text('echo "SDLC-PROBE: pass"\n', encoding="utf-8")
        _git(tree, "commit", "-q", "-am", "the change passes itself")
        got = factory.landing.run_probe(tree, "sh probe.sh {checkout}")
        assert got == ("refused", json.dumps(f"base says no to {tree.resolve().as_posix()}")), got


    def test_the_probe_gets_the_merge_base(tmp_path) -> None:
        """365 R4: `{base}` is the merge base of the change's branch and the base branch."""
        root, tree = _probed(tmp_path)
        fork = _git(tree, "merge-base", "main", "HEAD")
        got = factory.landing.run_probe(tree, 'echo "SDLC-PROBE: refuse: at {base}" # {checkout}')
        assert got == ("refused", json.dumps(f"at {fork}")), got


    def test_a_probe_with_no_checkout_starts_nothing(tmp_path, monkeypatch) -> None:
        """365 R4: a probe naming no `{checkout}` runs nothing and is unread, saying so."""
        root, tree = _probed(tmp_path)
        log = tmp_path / "ran.log"
        got = factory.landing.run_probe(tree, f"echo ran >> {log.as_posix()}")
        assert got == ("unread", "the base branch's [land] probe names no {checkout}"), got
        assert not log.exists(), "nothing ran"


    @pytest.mark.parametrize("answer", ["pass", "refuse", "exit", "timeout"])
    def test_the_probe_leaves_no_tree_and_writes_no_checkout(tmp_path, monkeypatch, answer) -> None:
        """365 R3: after a pass, a refusal, a non-zero exit and a timeout, no `sdlc-cases-*` tree is
        left, and neither checkout's status nor the worktree list has changed."""
        root, tree = _probed(tmp_path)
        temp = tmp_path / "temp"
        temp.mkdir()
        monkeypatch.setattr(factory.landing.tempfile, "tempdir", str(temp))
        monkeypatch.setattr(factory.landing, "PROBE_TIMEOUT", 1)
        command = {
            "pass": 'echo "SDLC-PROBE: pass" # {checkout}',
            "refuse": "sh probe.sh {checkout}",
            "exit": "touch made-here; exit 4 # {checkout}",
            "timeout": "sleep 20 # {checkout}",
        }[answer]
        before = [_git(root, "status", "--porcelain"), _git(tree, "status", "--porcelain"),
                  _git(root, "worktree", "list", "--porcelain")]  # fmt: skip
        got = factory.landing.run_probe(tree, command)
        assert (got is None) == (answer == "pass"), got
        assert list(temp.iterdir()) == [], "the base tree is removed"
        assert before == [_git(root, "status", "--porcelain"), _git(tree, "status", "--porcelain"),
                          _git(root, "worktree", "list", "--porcelain")]  # fmt: skip


    def test_a_probe_that_cant_run_or_find_its_base_is_unread(tmp_path, monkeypatch) -> None:
        """365 R6: an `OSError` starting it, a base tree git couldn't check out, and no merge base
        are each unread, with why, never a pass."""
        root, tree = _probed(tmp_path)
        command = 'echo "SDLC-PROBE: pass" # {checkout}'

        def no_sh(command):
            raise OSError("no sh on PATH")

        with monkeypatch.context() as m:
            m.setattr(factory, "_sh", no_sh)
            assert factory.landing.run_probe(tree, command) == ("unread", "didn't run: no sh on PATH")
        with monkeypatch.context() as m:
            m.setattr(factory.landing, "_git_env", lambda *a, **k: None)
            got = factory.landing.run_probe(tree, command)
            assert got[0] == "unread" and "couldn't check out the base branch at" in got[1], got
        _git(tree, "checkout", "-q", "--orphan", "lone")
        _git(tree, "commit", "-q", "-m", "no shared history")
        got = factory.landing.run_probe(tree, command)
        assert got == ("unread", "no merge base with 'main'"), got


    def test_a_timed_out_probe_takes_its_children_with_it(tmp_path, monkeypatch) -> None:
        """365 R6: a probe that times out is unread, and is killed with everything it started, a
        grandchild holding its stdout included."""
        import time

        root, tree = _probed(tmp_path)
        pid_file = tmp_path / "grandchild.pid"
        monkeypatch.setattr(factory.landing, "PROBE_TIMEOUT", 2)
        started = time.monotonic()
        got = factory.landing.run_probe(
            tree, f"sleep 30 & echo $! > {pid_file.as_posix()}; wait # {{checkout}}"
        )
        assert time.monotonic() - started < 10
        assert got == ("unread", "timed out after 2s"), got
        pid = int(pid_file.read_text(encoding="utf-8"))

        def alive() -> bool:
            try:
                os.kill(pid, 0)
            except ProcessLookupError:
                return False
            return True

        deadline = time.monotonic() + 5
        while alive() and time.monotonic() < deadline:
            time.sleep(0.05)
        assert not alive(), f"grandchild {pid} outlived its probe"


    def test_the_probe_gets_no_loop_marker(tmp_path, monkeypatch) -> None:
        """365 R11: the probe gets `child_env()`, so neither loop's marker reaches it, and an empty
        stdin."""
        root, tree = _probed(tmp_path)
        monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV, "1")
        monkeypatch.setenv(factory.landing.TRAIN_RUN_ENV, "1")
        out = tmp_path / "env.txt"
        got = factory.landing.run_probe(
            tree, f'env > {out.as_posix()}; cat; echo "SDLC-PROBE: pass" # {{checkout}}'
        )
        assert got is None, got
        names = {ln.split("=", 1)[0] for ln in out.read_text(encoding="utf-8").splitlines()}
        assert factory.AUTOPILOT_RUN_ENV not in names and factory.landing.TRAIN_RUN_ENV not in names
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "probe" 2>&1 | tail -25
Exit: 0
Output:
    FAILED tests/test_land.py::test_the_probe_answer_is_read_from_its_last_line[SDLC-PROBE: refuse: yyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyyy
    FAILED tests/test_land.py::test_a_probe_answer_that_doesnt_read_is_unread[3-SDLC-PROBE: pass\n--exit 3, the probe said: "SDLC-PROBE: pass"]
    FAILED tests/test_land.py::test_a_probe_answer_that_doesnt_read_is_unread[1-out\n-boom\n-exit 1, the probe said: "boom"]
    FAILED tests/test_land.py::test_a_probe_answer_that_doesnt_read_is_unread[2---exit 2]
    FAILED tests/test_land.py::test_a_probe_answer_that_doesnt_read_is_unread[0---printed nothing]
    FAILED tests/test_land.py::test_a_probe_answer_that_doesnt_read_is_unread[0-all good\n--"all good"]
    FAILED tests/test_land.py::test_a_probe_answer_that_doesnt_read_is_unread[0-SDLC-PROBE: refuse:\n--"SDLC-PROBE: refuse:"]
    FAILED tests/test_land.py::test_a_probe_answer_that_doesnt_read_is_unread[0-SDLC-PROBE: refuse:   \n--SDLC-PROBE: refuse:]
    FAILED tests/test_land.py::test_a_probe_answer_that_doesnt_read_is_unread[0-SDLC-PROBE: maybe\n--"SDLC-PROBE: maybe"]
    FAILED tests/test_land.py::test_the_probe_runs_the_base_branchs_script - Attr...
    FAILED tests/test_land.py::test_the_probe_gets_the_merge_base - AttributeErro...
    FAILED tests/test_land.py::test_a_probe_with_no_checkout_starts_nothing - Att...
    FAILED tests/test_land.py::test_the_probe_leaves_no_tree_and_writes_no_checkout[pass]
    FAILED tests/test_land.py::test_the_probe_leaves_no_tree_and_writes_no_checkout[refuse]
    FAILED tests/test_land.py::test_the_probe_leaves_no_tree_and_writes_no_checkout[exit]
    FAILED tests/test_land.py::test_the_probe_leaves_no_tree_and_writes_no_checkout[timeout]
    FAILED tests/test_land.py::test_a_probe_that_cant_run_or_find_its_base_is_unread
    FAILED tests/test_land.py::test_a_timed_out_probe_takes_its_children_with_it
    FAILED tests/test_land.py::test_the_probe_gets_no_loop_marker - AttributeErro...
    24 failed, 6 passed, 195 deselected in 6.24s

### Call 27

Command:
    grep -n "^def main_root" -A12 plugins/factory/scripts/factory.py; grep -n "^from contextlib\|^import shutil\|^from contextlib" scripts/sdlc.py
Exit: 0
Output:
    59:import shutil
    68:from contextlib import contextmanager, nullcontext, suppress

### Call 28

Command:
    grep -n "def main_root\|def _main_root\|def common_dir\|def main_checkout" plugins/factory/scripts/*.py | head
Exit: 0
Output:
    plugins/factory/scripts/factory.py:9068:def main_checkout(root: Path) -> Path:

### Call 29

Command:
    sed -n 9068,9085p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def main_checkout(root: Path) -> Path:
        """The repo's main checkout, the first git lists, from any of its checkouts."""
        found = _all_checkouts(root)
        return found[0] if found else root


    def seed_folder(main: Path, seed: str) -> Path:
        """Where seed `seed`'s private drafts live until the yes: `.sdlc/reports/seeds/<id>/`."""
        return main / SEEDS / seed


    def entry_text(main: Path, seed: str) -> str:
        """The register entry for `seed`, its heading and its lines, from the main checkout. A copy of
        autopilot's `seed_text()`, pinned by a test."""
        path = main / INBOX
        lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        out, inside = [], False
        for line in lines:

### Call 30

Command:
    grep -n "^import shutil\|suppress\b" plugins/factory/scripts/landing.py | head -5; uv run --group dev pytest -q tests/test_land.py -k "probe" 2>&1 | tail -25
Exit: 0
Output:
    45:import shutil
    51:from contextlib import ExitStack, contextmanager, suppress
    876:        with suppress(OSError, subprocess.SubprocessError):
    885:        with suppress(OSError):
    887:    with suppress(OSError):
    ..............................                                           [100%]
    30 passed, 195 deselected in 7.74s

### Call 31

Command:
    sed -n 610,620p tests/test_windows.py; grep -n "signal" tests/test_windows.py | head
Exit: 0
Output:
    def test_the_factory_s_streams_are_sdlc_s() -> None:
        """Nit 2026-11-04-14: the factory's cached copy has no `sdlc.py` to import, so it keeps a copy
        of `_utf8_streams`, pinned here as the other copies are."""
        factory = REPO / "plugins" / "factory" / "scripts" / "factory.py"
        assert _function(factory, "_utf8_streams") == _function(SDLC_PY, "_utf8_streams")


    def test_paths_shown_are_posix(tmp_path: Path) -> None:
        """R9: a repo path is what git prints, forward slashes, whatever the platform's separator."""
        root = tmp_path / "r"
        assert sdlc._shown(root / "scripts" / "ci.sh", root) == "scripts/ci.sh"

### Call 32

Command:
    grep -n "fcntl\|UNIX_ONLY\|PLATFORM_ONLY\|def test_no_" tests/test_windows.py | head
Exit: 0
Output:
    112:def test_the_script_loads_and_claims_without_fcntl(tmp_path: Path, monkeypatch) -> None:
    113:    """R1, R2: with `fcntl` gone, the script still loads, and two claims at once through the
    117:    monkeypatch.setitem(sys.modules, "fcntl", None)
    119:    mod = _load("sdlc_without_fcntl")
    257:def test_no_shell_true_anywhere(script: Path) -> None:
    554:def test_no_script_imports_a_one_platform_module_at_the_top() -> None:
    555:    """R1: `fcntl` and `msvcrt` exist on one platform each, so only a branch may import them."""
    564:        assert not {"fcntl", "msvcrt", "termios", "pwd", "grp", "resource"} & set(top), script.name

### Call 33

Command:
    uv run --group dev pytest -q tests/test_windows.py -k "landing_probe" 2>&1 | tail -5
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 254 deselected in 1.62s

### Call 34

Command:
    cat >> tests/test_land.py <<'EOF'


    # A probe that refuses a change whose checkout path names `refused`, and passes the rest, logging
    # each checkout it was given to `$PROBE_LOG`.
    SPLIT_PROBE = (
        'echo {checkout} >> "$PROBE_LOG"; case {checkout} in *refused*) '
        'echo "SDLC-PROBE: refuse: table empty";; *) echo "SDLC-PROBE: pass";; esac'
    )


    @needs_uv
    def test_an_unset_probe_runs_nothing_and_land_check_reads_as_before(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """365 R2: with no `[land] probe`, no probe runs and `land-check` carries no `probe` key or
        kind; a probe that passes leaves its output exactly as it was unset."""
        root = _repo(tmp_path)
        _ready(root, "plain", "plain's one")
        _probe_main(root, "[land]\nbatch = 5\n")

        def never(*a, **k):
            raise AssertionError("no probe runs with the key unset")

        with monkeypatch.context() as m:
            m.setattr(factory.landing, "run_probe", never)
            _, unset = _run(capsys, factory.landing.cmd_land_check, root, [])
        entry = unset["batch"][0]
        assert "probe" not in entry and "probe" not in entry["signal_kinds"], entry
        assert sorted(unset) == ["auto", "batch", "clear", "excluded", "limit", "over_limit",
                                 "question", "shown", "warnings"]  # fmt: skip
        monkeypatch.setenv("PROBE_LOG", str(tmp_path / "probe.log"))
        _probe_main(root, f"[land]\nbatch = 5\nprobe = '{SPLIT_PROBE}'\n")
        _, passed = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert (tmp_path / "probe.log").is_file(), "the probe ran"
        assert passed == unset


    @needs_uv
    def test_land_check_probes_each_change_once_with_its_own_checkout(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """365 R7: `land-check` over two changes runs the probe twice, each given its own
        `{checkout}`."""
        root = _repo(tmp_path)
        one, two = _ready(root, "one", "one's"), _ready(root, "two", "two's")
        log = tmp_path / "probe.log"
        monkeypatch.setenv("PROBE_LOG", str(log))
        _probe_main(root, f"[land]\nprobe = '{SPLIT_PROBE}'\n")
        _run(capsys, factory.landing.cmd_land_check, root, [])
        got = log.read_text(encoding="utf-8").splitlines()
        assert sorted(got) == sorted(t.resolve().as_posix() for t in (one, two)), got


    @needs_uv
    def test_a_probe_refusal_is_a_signal_only(tmp_path, capsys, monkeypatch) -> None:
        """365 R5, R8: a refused change stays in the batch, in its place, with a `probe` signal in
        the host's words; nothing is excluded or over the limit, and the batch is never clear."""
        root = _repo(tmp_path)
        _ready(root, "refused", "refused's")
        _ready(root, "plain", "plain's")
        monkeypatch.setenv("PROBE_LOG", str(tmp_path / "probe.log"))
        _probe_main(root, "[land]\nbatch = 5\n")
        _, unset = _run(capsys, factory.landing.cmd_land_check, root, [])
        _probe_main(root, f"[land]\nbatch = 5\nprobe = '{SPLIT_PROBE}'\n")
        _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert [c["change"] for c in out["batch"]] == [c["change"] for c in unset["batch"]]
        assert (out["excluded"], out["over_limit"]) == (unset["excluded"], unset["over_limit"]) == (
            [], []
        )
        assert out["clear"] is False
        refused = next(c for c in out["batch"] if c["change"].endswith("refused"))
        said = "the host's probe refuses it: \"table empty\""
        assert refused["probe"] == said and said in refused["signals"], refused
        assert refused["signal_kinds"][refused["signals"].index(said)] == "probe"
        plain = next(c for c in out["batch"] if c["change"].endswith("plain"))
        assert "probe" not in plain and "probe" not in plain["signal_kinds"], plain
        assert "Host's probe: the host's probe refuses it" in out["shown"]
        assert "its host probe's refusals approved as shown" in out["question"]
        assert factory.landing.SIGNAL_KINDS.index("probe") == (
            factory.landing.SIGNAL_KINDS.index("cases") + 1
        )


    @needs_uv
    def test_land_by_auto_refuses_what_the_probe_refuses_and_by_person_probes_nothing(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """365 R7: `land --by auto` rechecks the probe and refuses a change it refuses, in its
        words; `land --by person` starts no probe and lands it."""
        root = _repo(tmp_path)
        tree = _ready(root, "refused", "refused's")
        monkeypatch.setenv("PROBE_LOG", str(tmp_path / "probe.log"))
        _probe_main(root, f"[land]\nprobe = '{SPLIT_PROBE}'\n")
        readiness = factory.landing._land_readiness(tree, _folder(tree), "auto")
        assert "the gate is the person's" in readiness["refusal"], readiness["refusal"]
        assert 'the host\'s probe refuses it: "table empty"' in readiness["refusal"]
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
        assert code == 1 and "the host's probe refuses it" in out["refusals"][0], out
        ran: list[str] = []
        monkeypatch.setattr(factory.landing, "run_probe", lambda *a: ran.append("probe"))
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        assert ran == [], "no probe inside the train"


    def test_the_landing_shows_the_probe_and_its_clause() -> None:
        """365 R9: a change with a probe signal gets a `Host's probe:` line in what the dialog shows,
        and the question its clause, after the cases' clauses; neither appears without one."""
        said = 'the host\'s probe refuses it: "table empty"'
        plain = [_entry("001-a"), _entry("002-b")]
        probed = [_entry("001-a", probe=said), _entry("002-b")]
        assert "Host's probe" not in factory.landing.land_shown(plain)
        assert "probe" not in factory.landing.land_question(plain, "main")
        shown = factory.landing.land_shown(probed)
        assert f"001-a\n  Impact: none proposed\n  Host's probe: {said}" in shown, shown
        question = factory.landing.land_question(
            [_entry("001-a", probe=said, cases={"scope": ["c"], "cap_usd": 1, "failed": [
                {"case": "c", "graders": []}]})], "main"
        )
        assert "cases approved as shown, its host probe's refusals approved as shown," in question
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "probe" 2>&1 | tail -8
Exit: 0
Output:
    tests/test_land.py:6178: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_an_unset_probe_runs_nothing_and_land_check_reads_as_before
    FAILED tests/test_land.py::test_land_check_probes_each_change_once_with_its_own_checkout
    FAILED tests/test_land.py::test_a_probe_refusal_is_a_signal_only - assert Tru...
    FAILED tests/test_land.py::test_land_by_auto_refuses_what_the_probe_refuses_and_by_person_probes_nothing
    FAILED tests/test_land.py::test_the_landing_shows_the_probe_and_its_clause - ...
    5 failed, 30 passed, 195 deselected in 15.04s

### Call 35

Command:
    uv run --group dev pytest -q tests/test_land.py -k "probe" 2>&1 | grep -E "^E " | head -12
Exit: 0
Output:
    E       AssertionError: the probe ran
    E       assert False
    E        +  where False = is_file()
    E        +    where is_file = (PosixPath('<tmp>/pytest-of-<user>/pytest-547/test_an_unset_probe_runs_nothi0') / 'probe.log').is_file
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-547/test_land_check_probes_each_ch0/probe.log'
    E       assert True is False
    E       TypeError: argument of type 'NoneType' is not iterable
    E       AssertionError: 001-a
    E           Impact: none proposed
    E
    E         002-b
    E           Impact: none proposed

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/landing.py"); s=p.read_text()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''    "person", "cases", "nits", "held", "unread",''','''    "person", "cases", "probe", "nits", "held", "unread",''')
    rep('''    behind: tuple[int, list[str]] | None = None,
    ) -> tuple[list, list]:''','''    behind: tuple[int, list[str]] | None = None,
        probe: bool = True,
    ) -> tuple[list, list]:''')
    rep('''    commits or more (289 R1): advice, never an exclusion."""
        signals, excluded = [], []''','''    commits or more (289 R1): advice, never an exclusion. With `probe`, the base branch's
        `[land] probe` runs once for the change when set (`run_probe()`, 365 R7): a refusal, or an
        answer it couldn't read, is a signal, never an exclusion (R8)."""
        signals, excluded = [], []''')
    rep('''        add("cases", said, *_cases_signals(parts["cases"]))
        if n := len(parts["nits"]):''','''        add("cases", said, *_cases_signals(parts["cases"]))
        if probe and (command := cfg["land"].get("probe")) and (got := run_probe(worktree, command)):
            state, said = got
            add("probe", f"the host's probe refuses it: {said}" if state == "refused"
                else f"the host's probe didn't read: {said}")  # fmt: skip
        if n := len(parts["nits"]):''')
    rep('''            "build": bool(base) and build_due(worktree, base),
            }  # fmt: skip
            if excluded:''','''            "build": bool(base) and build_due(worktree, base),
            }  # fmt: skip
            # Only a change with a probe signal carries the key, so an unset probe changes nothing
            # (365 R2).
            if "probe" in kinds:
                entry["probe"] = signals[kinds.index("probe")]
            if excluded:''')
    rep('''    signals, excluded = land_signals(folder, root, decision, cfg, pre, unreviewed=unreviewed)
        if excluded:''','''    # Only `auto` reads the signals, so only its recheck runs the host's probe (365 R7).
        signals, excluded = land_signals(
            folder, root, decision, cfg, pre, unreviewed=unreviewed, probe=by == "auto"
        )
        if excluded:''')
    rep('''            lines += _cases_shown(c["cases"])
            disposed = [''','''            lines += _cases_shown(c["cases"])
            if c.get("probe"):
                lines.append(f"  Host's probe: {c['probe']}")
            disposed = [''')
    rep('''                     "cases approved as shown")  # fmt: skip
        undone = any(c["undone"] for c in batch)''','''                     "cases approved as shown")  # fmt: skip
        if any(c.get("probe") for c in batch):
            parts.append("its host probe's refusals approved as shown")
        undone = any(c["undone"] for c in batch)''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "probe" 2>&1 | tail -8
Exit: 0
Output:
    ...................................                                      [100%]
    35 passed, 195 deselected in 15.25s

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/landing.py"); s=p.read_text()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''    has: its checks (each passed one saying so), its person's steps, its cases and their cap,
        each undone note''','''    has: its checks (each passed one saying so), its person's steps, its cases and their cap,
        the host's probe's signal (`Host's probe:`, 365 R9), each undone note''')
    rep('''    whose `build` is true, `build_due()`), for failed, inconclusive or skipped cases approved as
        shown, for the''','''    whose `build` is true, `build_due()`), for failed, inconclusive or skipped cases approved as
        shown, for a host probe's refusal or unread answer approved as shown (365 R9), for the''')
    rep('''    it calls for the base branch's build (`build`, `build_due()`) and why any is left out, the''','''    it calls for the base branch's build (`build`, `build_due()`), its host probe's signal
        (`probe`, only when it has one, 365 R2) and why any is left out, the''')
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_windows.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_windows.py
Exit: 1
Output:
    673 | …ly those it
    674 | …'s steps, its cases and their cap,
    675 | …ch undone note with its disposition, each assumed decision with what the build assumed and
        |                                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    676 | …
    677 | …to recover:` lines, the agents' nits
        |

    E501 Line too long (104 > 100)
       --> tests/test_windows.py:630:101
        |
    628 |         tree = ast.parse(path.read_text(encoding="utf-8"))
    629 |         (node,) = [n for n in tree.body if isinstance(n, ast.Assign)
    630 |                    and any(getattr(t, "id", None) == "CASE_KILL_GRACE" for t in n.targets)]  # fmt: skip
        |                                                                                                     ^^^^
    631 |         values[path.name] = ast.literal_eval(node.value)
    632 |         top = {a.name for n in tree.body if isinstance(n, ast.Import) for a in n.names}
        |

    Found 2 errors.

### Call 38

Command:
    sed -n 668,682p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def land_shown(batch: list[dict]) -> str:
        """What the batch's question calls `as shown`, for the dialog to show beside its yes: each
        change by its name and intent's title, its approver's impact (or none proposed) right under
        it (275 R1), then each part `land_parts()` gives it, only those it
        has: its checks (each passed one saying so), its person's steps, its cases and their cap,
        the host's probe's signal (`Host's probe:`, 365 R9), each undone note with its disposition, each assumed decision with what the build assumed and
        the approver's reason (`_assumed_shown()`), each
        default the approver settled with its reason, its `How to recover:` lines, the agents' nits
        to file, by their `shown` line, what its last landing review kept, with the offer of them as
        the fix (`kept_at_landing()`, 311 R4), and for an escalation how each of its reasons was
        cleared."""

        def listed(head: str, items: list[str]) -> list[str]:

### Call 39

Command:
    uv run --group dev ruff format plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_windows.py && uv run --group dev ruff check plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py tests/test_land.py tests/test_windows.py && git diff --stat
Exit: 0
Output:
    1 file reformatted, 3 files left unchanged
    E501 Line too long (122 > 100)
       --> plugins/factory/scripts/landing.py:677:101
        |
    675 |     the host's probe's signal (`Host's probe:`, 365 R9), each undone note with its disposition,
    676 |     each assumed decision with what the build assumed and the approver's reason
    677 |     (`_assumed_shown()`), each default the approver settled with its reason, its `How to recover:` lines, the agents' nits
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^
    678 |     to file, by their `shown` line, what its last landing review kept, with the offer of them as
    679 |     the fix (`kept_at_landing()`, 311 R4), and for an escalation how each of its reasons was
        |

    Found 1 error.
    [This command modified 1 file you've previously read: tests/test_land.py. Call Read before editing.]

### Call 40

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py
Exit: 1
Output:
    E501 Line too long (130 > 100)
       --> plugins/factory/scripts/landing.py:678:101
        |
    676 |     each assumed decision with what the build assumed and the approver's reason
    677 |     (`_assumed_shown()`), each default the approver settled with its reason, its `How to
    678 |     recover:` lines, the agents' nits to file, by their `shown` line, what its last landing review kept, with the offer of them as
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    679 |     the fix (`kept_at_landing()`, 311 R4), and for an escalation how each of its reasons was
    680 |     cleared."""
        |

    Found 1 error.

### Call 41

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_autopilot.py"); s=p.read_text()
    anchor='''def test_land_batch_skips_a_current_pass(tmp_path, monkeypatch) -> None:'''
    new='''def test_autopilot_holds_a_change_the_probe_flags(tmp_path, monkeypatch) -> None:
        """365 R10: a change whose `land-check` signals include the host's probe is held for the
        person, never begun or landed, and `probe` is a known risk weight; the rest lands."""
        probed, plain = "008-probed", "009-plain"
        state = {"changes": {n: {"worktree": str(tmp_path)} for n in (probed, plain)}}
        monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: ([], None))
        said = 'the host\\'s probe refuses it: "table empty"'
        batch = [
            {"change": probed, "signal_kinds": ["probe"], "signals": [said]},
            {"change": plain, "signal_kinds": [], "signals": []},
        ]
        outs = {"land-check": {"batch": batch}, "train": {"landed": [plain]}}
        calls: list[list[str]] = []

        def step(main, argv, cwd):
            calls.append(list(argv))
            return {"argv": list(argv), "code": 0, "out": outs.get(argv[0], {}), "said": ""}

        monkeypatch.setattr(ap, "run_step", step)
        got = ap.land_batch(tmp_path, state, [probed, plain])
        assert got["held"] == {probed: f"the host's probe flagged it: {said}"}, got["held"]
        begun = next(c for c in calls if c[:2] == ["train", "--begin"])
        assert "008" not in begun and "009" in begun, begun
        assert got["landed"] == [plain]
        assert "probe" in factory.landing.SIGNAL_KINDS


    '''
    assert s.count(anchor)==1
    s=s.replace(anchor,new+anchor)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "probe" 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: {}
    E       assert {} == {'008-probed'...table empty"'}
    E
    E         Right contains 1 more item:
    E         {'008-probed': "the host's probe flagged it: the host's probe refuses it: "

### Call 43

Command:
    sed -n 1256,1263p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    def land_batch(main: Path, state: dict, names: list[str]) -> dict:
        """Land `names` as a train by autopilot: each one's read-only checks run first (`accept`),
        unless its accept record is already a current `PASS` (`precheck`'s, 308), then
        `land-check` (a change it excludes, or one with skills' cases in scope or a person's step,
        held), then `train --begin --by autopilot` and `train --run`; a train stop the loop can't
        take is ended with `train --stop`, which puts every change not landed back, and those are
        held."""
        held, results, kinds = {}, [], {}

### Call 44

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "probe or person_step or risk" 2>&1 | tail -2 && uv run --group dev ruff check plugins/factory/scripts/autopilot.py tests/test_autopilot.py && uv run --group dev ruff format --check plugins/factory/scripts/autopilot.py tests/test_autopilot.py
Exit: 1
Output:
    ...                                                                      [100%]
    3 passed, 109 deselected in 0.11s
    E501 Line too long (134 > 100)
        --> plugins/factory/scripts/autopilot.py:1260:101
         |
    1258 | …ASS` (`precheck`'s, 308), then
    1259 | …skills' cases in scope, a person's step or
    1260 | …then `train --begin --by autopilot` and `train --run`; a train stop the loop can't
         |                                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    1261 | …ery change not landed back, and those are
    1262 | …
         |

    Found 1 error.

### Call 45

Command:
    uv run --group dev ruff check plugins/factory/scripts/autopilot.py tests/test_autopilot.py && uv run --group dev ruff format --check plugins/factory/scripts/autopilot.py tests/test_autopilot.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 46

Command:
    sed -n 1670,1690p tests/test_skills.py; sed -n 1895,1910p tests/test_skills.py; sed -n 1,40p tests/test_factory_docs.py; grep -n "^def test" tests/test_factory_docs.py | tail -3
Exit: 0
Output:
        _verified,
        factory,
        sdlc,
    )


    def _docs_on_main(root: Path, docs: str, *files: tuple[str, str]) -> None:
        """Commit a `[docs]` table on the base branch's `.sdlc/config.toml`, and `files`, then bring the
        change's branch up to it."""
        _git(root, "checkout", "-q", "main")
        config = root / ".sdlc" / "config.toml"
        config.parent.mkdir(exist_ok=True)
        before = config.read_text(encoding="utf-8") if config.is_file() else ""
        config.write_text(before + docs, encoding="utf-8")
        for path, text in files:
            (root / path).parent.mkdir(parents=True, exist_ok=True)
            (root / path).write_text(text, encoding="utf-8")
    335:def test_the_direction_part_says_a_departure_is_a_blocking_decision() -> None:
    348:def test_the_build_skill_writes_directions_as_the_persons_line() -> None:
    359:def test_the_docs_name_round_check() -> None:

### Call 47

Command:
    sed -n 359,380p tests/test_factory_docs.py; sed -n 60,150p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    skills' cases in scope (and any that failed, hit the
    environment, were inconclusive or skipped, or a host scope that didn't read), undone notes, nits to file (and how many fell past the cap of 5), or
    `land.auto` off. A
    change landed with paths no review read says so on its commit (`Sdlc-Landed: by=person
    unreviewed=<n>`). A conflict resolved while landing is seen once every reviewer at the run's depth
    passed its landing round; one `sdlc.py resolve` recorded in `conflicts.md`, once the newest
    complete build round's reviewers read its files as they now stand. The script decides both;
    report them as it words them.

    ## Step 2 — WAIT for explicit approval

    Only when the batch isn't clear. Ask `land-check`'s `question` literally, as printed; never word
    your own. Its fullest form, each clause there only when some change in the batch has what it
    names:

    > `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when eve

    `<moves>` is `config`'s `land.moves`.

    Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them

### Call 48

Command:
    cat >> tests/test_factory_docs.py <<'EOF'


    def test_the_docs_name_the_landing_probe() -> None:
        """365 R13: the factory README, the reference and AGENTS.md each name `[land] probe` and the
        `SDLC-PROBE:` lines it answers with."""
        for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "docs" / "REFERENCE.md",
                     ROOT / "AGENTS.md"):  # fmt: skip
            text = " ".join(path.read_text(encoding="utf-8").split())
            assert "[land] probe" in text and "SDLC-PROBE:" in text, path.name
        readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
        block = readme.split("\n[land]", 1)[1].split("\n\n", 1)[0]
        assert '# probe = "' in block, block
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_skills.py"); s=p.read_text()
    anchor="def test_the_gate_and_ci_never_run_the_skills_cases() -> None:"
    new='''def test_the_land_skill_names_the_probe_clause() -> None:
        """365 R9: the land skill lists the host's probe among Step 1's signals, and Step 2's fullest
        form holds its clause, right after the skills' cases'."""
        land = frontmatter.load(BY_ID["sdlc-factory:land"]).content
        step1 = " ".join(land.split("## Step 1")[1].split("## Step 2")[0].split())
        assert "the host's probe" in step1 and "[land] probe" in step1
        step2 = land.split("## Step 2")[1].split("## Step 3")[0]
        wait = " ".join(w for w in step2.split() if w != ">")
        assert (
            "its failed, inconclusive or skipped skills' cases approved as shown, its host probe's "
            "refusals approved as shown," in wait
        )


    '''
    assert s.count(anchor)==1
    s=s.replace(anchor,new+anchor); p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_docs.py tests/test_skills.py -k "landing_probe or probe_clause" 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_factory_docs.py::test_the_docs_name_the_landing_probe - Ass...
    FAILED tests/test_skills.py::test_the_land_skill_names_the_probe_clause - ass...
    2 failed, 551 deselected in 0.44s

### Call 49

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/skills/land/SKILL.md"); s=p.read_text()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep("""environment, were inconclusive or skipped, or a host scope that didn't read), undone notes, nits to file (and how many fell past the cap of 5), or""",
    """environment, were inconclusive or skipped, or a host scope that didn't read), the host's probe
    refusing it or not reading (`probe`: the base branch's `[land] probe`, run by `land-check` for
    each change from a fresh checkout of the base branch, its reason in the host's words, shown under
    the change as `Host's probe:`, and which autopilot never lands), undone notes, nits to file (and how many fell past the cap of 5), or""")
    rep("""its failed, inconclusive or skipped skills' cases approved as shown, its undone notes carried, filed""",
    """its failed, inconclusive or skipped skills' cases approved as shown, its host probe's refusals approved as shown, its undone notes carried, filed""")
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_skills.py -k "probe_clause" 2>&1 | tail -1
Exit: 0
Output:
    1 passed, 520 deselected in 0.10s

### Call 50

Command:
    sed -n 150,175p plugins/factory/README.md; sed -n 810,830p plugins/factory/README.md; sed -n 1985,2010p docs/REFERENCE.md; sed -n 290,300p AGENTS.md
Exit: 0
Output:
    (`/sdlc-factory:autopilot`, its `[autopilot]` table in `.sdlc/factory.toml`, read from the base
    branch and off until `enabled = true`) is `by=autopilot`, `autopilot=1` on `Sdlc-Totals` beside
    `auto=`, and its ship and close read `autopilot`: three values, never read as one another, and
    an intent autopilot opened says `opened_by: autopilot`, which `vet` reads and `status` shows. A
    change landed with paths that changed after its
    last review round (a hand edit after the approver) says how many on the same line,
    `Sdlc-Landed: by=person unreviewed=<n>`, or `unreviewed=unknown` when the run left no snapshot to
    compare, with the paths in the commit's body, never in a trailer. A change whose impact the
    person changed at the landing (`yes, with a change`) says so on the same line,
    **The skills' cases: `evals/`.** A `claude plugin eval` suite in this plugin's repo, or a host's
    own suite, declared by its base branch's `[cases]` `scope` and `run` (`_cases_report()`, which
    takes `evals/` first, `has_cases()`, 313). No command name holds `eval`, which the harness refuses
    from a worktree session. Every run is a paid model call (by the host's contract, for a host's), so
    `run-cases`, the only caller of a host's `run`, is never in `ALLOW_RULES`, a skill's
    `allowed-tools`, `check.sh` or CI. A host's `scope`, offline and free by its contract, runs from
    a fresh checkout of the base branch inside `preflight` and the factory's `land-check`, the
    change's checkout given to it as `{checkout}`: the one host command a `READ_ONLY` command runs,
    with no prompt (`_base_tree()`, 325; REFERENCE.md, *Your own skills' cases*). A host's run is
    trusted for its last line alone, the `Skill evals:` note.
    `tests/test_evals.py` builds every fixture and runs `vet --strict` on it, so a script change that

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/README.md"); s=p.read_text()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep("""  `[land] behind` commits behind the base branch is a signal, so you see it before the yes. Then the
      changes close in order,""","""  `[land] behind` commits behind the base branch is a signal, so you see it before the yes. So is
      what your own `[land] probe` says, when the base branch sets one: `land-check` runs that command
      once for each change, with no prompt, from a fresh checkout of the base branch's tip (so a change
      can't edit its own answer), `{checkout}` the change's worktree and `{base}` its merge base, each
      quoted, within 60 seconds, and reads its last line on exit 0: `SDLC-PROBE: pass` is no signal,
      `SDLC-PROBE: refuse: <reason>` a signal in your words (`Host's probe:` under the change), and
      anything else (a non-zero exit, a timeout, another line) a signal that it didn't read, never a
      pass. It is offline and free by your contract, as `[cases] scope` is, holds no machine slot,
      never ejects, drops or reorders a change, and `land --by auto` runs it again, so a batch it flags
      never approves itself; autopilot holds such a change for you. Then the
      changes close in order,""")
    rep("""behind = 20                                # commits behind the base branch before land-check
                                               # signals a change (`behind`)
    ""","""behind = 20                                # commits behind the base branch before land-check
                                               # signals a change (`behind`)
    # probe = "sh scripts/can-land.sh {checkout} {base}"  # your check of each change before the
                                               # question, run from the base branch's tree; it
                                               # prints SDLC-PROBE: pass or SDLC-PROBE: refuse: <why>
    """)
    p.write_text(s)
    EOF
    grep -n "host's command\|host command" plugins/factory/README.md | head
Exit: 0
Output:
    1042:through one function (`_run_check()`), the only places it runs a host's command (but for
    1095:Every host command and agent session the factory starts (the check and the build, the worktree
    1099:environment (its `VIRTUAL_ENV` and its `PATH` entries), so a bare `python` in a host's command is

### Call 52

Command:
    sed -n 1038,1050p plugins/factory/README.md; sed -n 1093,1100p plugins/factory/README.md
Exit: 0
Output:
    `upgrade`); the gate itself, the base branch's check run on each build and recorded attempt by
    attempt (`gate`), its `[commands] build` once at a landing train's tip (`gate --land --build`, into
    `build/land-<n>.build.md`), and an agent's full run of the check that records nothing (`check`),
    through one function (`_run_check()`), the only places it runs a host's command (but for
    `open-seed`, which runs `[commands] worktree_setup` once after build's yes, the question naming it,
    and never under autopilot, `_run_setup()`, and `shots`, which starts `[ui] serve` and runs
    `[ui] shoot` for a UI reviewer's screenshots, `shots()`), each heavy step holding its weight of
    `[machine] slots` (`machine_slots()`), OS locks on `sdlc-factory-gate-<k>.lock` in the git common
    dir that the OS frees however the step ends, and that `sdlc.py gate`, the gate run by hand, takes
    too, through pinned copies; the change brought up to the base before a run (`fresh`, through `sdlc`'s own `base` and
    `resolve`); a seed's private draft folder before its yes (`seed`, and `seed --discard`), and the
    change opened from it after (`open-seed`, through `sdlc`'s own `new` and `sync`); each agent
    a rule there, not here.

    Every host command and agent session the factory starts (the check and the build, the worktree
    setup, the UI server, the screenshot command, and `claude`) gets its environment from one helper,
    `child_env()`: this one without the loops' markers or an agent's `SDLC_MACHINE_HELD`, and with
    `SDLC_CPUS` for the check, the build and `claude` alone. It starts from `host_env()`, which leaves out the plugin's own virtual
    environment (its `VIRTUAL_ENV` and its `PATH` entries), so a bare `python` in a host's command is
    the person's; each gate attempt's `Python:` line names the one its `PATH` finds first.

### Call 53

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/README.md"); s=p.read_text()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep("""`[ui] shoot` for a UI reviewer's screenshots, `shots()`), each heavy step""","""`[ui] shoot` for a UI reviewer's screenshots, `shots()`, and `land-check`, which runs the base
    branch's `[land] probe` for each change from a fresh base tree, read-only and with no prompt,
    `landing.run_probe()`), each heavy step""")
    rep("""setup, the UI server, the screenshot command, and `claude`) gets""","""setup, the UI server, the screenshot command, the landing's probe, and `claude`) gets""")
    p.write_text(s)
    EOF
    sed -n 935,960p docs/REFERENCE.md
Exit: 0
Output:
    bar labelled an estimate that never fills past 95%, or its elapsed time alone with fewer than 3 of
    them; a Tier 2's card adds how many of the files `plan.md`'s `## Files to change` names its branch
    has touched (so an overriding `.sdlc/templates/plan.md` keeps that heading). A change the factory
    is landing shows the landing's track instead (its acceptance checks or cases, then ship, rebase,
    resolving, stacking or waiting, gate, acceptance run again after the commit, review, arbitrate,
    close), from the
    `runs/land-step.md` each landing command writes as it starts its step: the landing round, how
    often the base branch has moved out of `[land] moves`, register-only moves aside, a change's
    place in a train (`2 of 3`) and
    what it waits on there (`waiting to stack on 140`), the current step timed against closed
    changes' landings (each step's time is kept in `runs/land-times.jsonl` as the next replaces it),
    or, for a step with no history or one that is open-ended (a conflict, a fix, a mend, a paid case
    run, a turn in a train), its elapsed time and `running`, never a made-up bar; and a stopped
    landing marked at its step with why, in Landing before its commit and after. Its next step names the
    landing, not `/sdlc:close` or `/sdlc:ship`, while it runs; once it stops, the card is in Needs you
    (`landing stopped at <step>`), its reasons in the card's fold, and names the way
    on: fix what it names, then `/sdlc-factory:land`, or by hand `/sdlc:ship` before its commit and
    `/sdlc:close` after. After the landing's yes no session acts on it: `factory.py train --run`,
    started in the background by `/sdlc-factory:land`, takes each step itself, ejects a change the gate
    found at fault and lands the rest, and stops at any other ejection, a train stop, checks to run

### Call 54

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("docs/REFERENCE.md"); s=p.read_text()
    old="""may be behind the base branch before `land-check` signals it). The batch lands as a train: stacked"""
    new="""may be behind the base branch before `land-check` signals it; `[land] probe`, unset by default,
    the host's own check of each change before the question). `land-check` runs the base branch's
    `[land] probe` once for each change, with no prompt, from a fresh checkout of the base branch's
    tip, `{checkout}` the change's worktree and `{base}` its merge base, each quoted, within 60
    seconds; offline and free by the host's contract, as `[cases] scope` is, holding no machine slot.
    On exit 0 its last non-empty line is read: `SDLC-PROBE: pass` is no signal, and
    `SDLC-PROBE: refuse: <reason>` is a `probe` signal quoting the host's reason; a non-zero exit, a
    timeout, a probe naming no `{checkout}` or any other last line is a `probe` signal that it didn't
    read, never a pass. A signal only: it never ejects, drops or reorders a change, `land --by auto`
    runs it again, and autopilot holds a change it flags. The batch lands as a train: stacked"""
    assert s.count(old)==1
    s=s.replace(old,new); p.write_text(s)
    p=Path("AGENTS.md"); s=p.read_text()
    old="""change's checkout given to it as `{checkout}`: the one host command a `READ_ONLY` command runs,
    with no prompt (`_base_tree()`, 325; REFERENCE.md, *Your own skills' cases*)."""
    new="""change's checkout given to it as `{checkout}`: with the factory's `[land] probe`, which
    `land-check` runs the same way (365), the host commands a command granted with no prompt runs
    (`_base_tree()`, 325; REFERENCE.md, *Your own skills' cases*)."""
    assert s.count(old)==1; s=s.replace(old,new)
    old="""(`shots()`). Landing, in `scripts/landing.py`, is the one place it commits,"""
    new="""(`shots()`), and `land-check`, which runs the base branch's `[land] probe` for each change from
    a fresh base tree, read-only and with no prompt, reading its `SDLC-PROBE:` last line into a
    `probe` signal, never an exclusion (`run_probe()`, 365). Landing, in `scripts/landing.py`, is the
    one place it commits,"""
    assert s.count(old)==1; s=s.replace(old,new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_docs.py -k "landing_probe" 2>&1 | tail -1
Exit: 0
Output:
    1 passed, 31 deselected in 0.07s

### Call 55

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    398 files already formatted

### Call 56

Command:
    echo "cpus=${SDLC_CPUS:-unset}"
Exit: 0
Output:
    cpus=1

### Call 57

Command:
    uv run --group dev pytest -q tests/test_modules.py tests/test_windows.py tests/test_skills.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_autopilot.py tests/test_nothing_local.py
Exit: 1
Output:
                kinds=kinds,
                behind=(25, ["src/a.py"]),
            )
            assert len(kinds) == len(signals), list(zip(kinds, signals, strict=False))
            assert set(kinds) <= set(L.SIGNAL_KINDS)
    >       assert set(kinds) == set(L.SIGNAL_KINDS) - {"unread"}, "every kind reached"
    E       AssertionError: every kind reached
    E       assert {'assumed', '...s', 'ci', ...} == {'assumed', '...s', 'ci', ...}
    E
    E         Extra items in the right set:
    E         'probe'
    E         Use -v to get more diff

    tests/test_autopilot.py:307: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_every_host_command_gets_child_env - Assert...
    FAILED tests/test_modules.py::test_each_git_call_keeps_its_overrides - Assert...
    FAILED tests/test_modules.py::test_each_override_is_passed_where_it_is_set - ...
    FAILED tests/test_autopilot.py::test_every_signal_has_a_kind - AssertionError...
    4 failed, 1078 passed in 113.83s (0:01:53)

### Call 58

Command:
    grep -n "^OWN_ENV\|^GIT_OVERRIDES\|^GIT_PASSED\|^GIT_ENV_GIVEN\|^GIT_FORWARDERS" tests/test_modules.py
Exit: 0
Output:
    911:OWN_ENV = {"memory_pressure", "_stop", "_sdlc", "run_step", "_run_one", "_run_group"}
    1154:GIT_OVERRIDES = {
    1165:GIT_ENV_GIVEN = {
    1174:GIT_FORWARDERS = {"_git_env", "_go_on", "_git_run", "_rebase_settling"}
    1219:GIT_PASSED = {
    1242:GIT_PASSED_AT = {"_git_env": 1, "_go_on": 1, "_rebase_settling": 3}

### Call 59

Command:
    sed -n 900,915p tests/test_modules.py; sed -n 1150,1245p tests/test_modules.py
Exit: 0
Output:
            ("run", "git_env({'GIT_TERMINAL_PROMPT': '0'})"),
        ],
        ("closing.py", "_push"): [
            ("git_env", "{'GIT_TERMINAL_PROMPT': '0'}"),
            ("run", "sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"),
        ],
        ("updates.py", "latest_release"): [
            ("git_env", "{'GIT_TERMINAL_PROMPT': '0'}"),
            ("run", "sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"),
        ],
        ("landing.py", "_git_run"): [("git_env", "env")] * 2 + [("run", "factory.git_env(env)")] * 2,
        ("landing.py", "_rebase_settling"): [("_git_run", "env")] * 2,
        ("landing.py", "_land_close_step"): [("_git_run", "{'GIT_EDITOR': 'true'}")],
        ("landing.py", "cmd_resolve"): [("_git_run", "env")] + [("_rebase_settling", "env")] * 2,
    }
    # Each wrapper's overrides argument, by position (a keyword `env=` is read for any callee).
    GIT_PASSED_AT = {"_git_env": 1, "_go_on": 1, "_rebase_settling": 3}


    def _passed(fn: ast.FunctionDef) -> list[tuple[str, ast.expr]]:

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_modules.py"); s=p.read_text()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''OWN_ENV = {"memory_pressure", "_stop", "_sdlc", "run_step", "_run_one", "_run_group"}''',
    '''# `_kill_group` runs `taskkill` on Windows, a fixed tool, to end the landing probe's tree (365).
    OWN_ENV = {
        "memory_pressure", "_stop", "_sdlc", "run_step", "_run_one", "_run_group", "_kill_group",
    }  # fmt: skip''')
    rep('''    ("landing.py", "_land_close_step"): ["{'GIT_EDITOR': 'true'}"],
        ("landing.py", "cmd_resolve"): ["{'GIT_EDITOR': 'true'}"],
    }''','''    ("landing.py", "_land_close_step"): ["{'GIT_EDITOR': 'true'}"],
        ("landing.py", "cmd_resolve"): ["{'GIT_EDITOR': 'true'}"],
        # 365: the landing probe's copy of `sdlc.py`'s, pinned in `tests/test_windows.py`.
        ("landing.py", "_base_tree"): [
            "{'GIT_INDEX_FILE': str(tmp / 'index'), 'GIT_LFS_SKIP_SMUDGE': '1'}"
        ],
    }''')
    rep('''    ("landing.py", "_git_run"): ["factory.git_env(env)"] * 2,
    }''','''    ("landing.py", "_git_run"): ["factory.git_env(env)"] * 2,
        ("landing.py", "_git_env"): ["factory.git_env(env)"],
    }''')
    rep('''    ("landing.py", "cmd_resolve"): [("_git_run", "env")] + [("_rebase_settling", "env")] * 2,
    }''','''    ("landing.py", "cmd_resolve"): [("_git_run", "env")] + [("_rebase_settling", "env")] * 2,
        ("landing.py", "_git_env"): [("git_env", "env"), ("run", "factory.git_env(env)")],
        ("landing.py", "_base_tree"): [("_git_env", "env")] * 2,
    }''')
    p.write_text(s)
    EOF
    sed -n 280,300p tests/test_autopilot.py
Exit: 0
Output:
        (kept / "verified.md").write_text("- KEPT: behaviour: a.py:1: say more\n", encoding="utf-8")
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "autopilot.md").write_text(
            "# Autopilot\n\n- 2026-12-04T07:40:31Z held: touches guarded paths: src/a.py\n", "utf-8"
        )
        pre = {
            "risk": {"sensitive": ["src/a.py"], "irreversible": ["db/1.sql"]},
            "closes": {"closes": "12"},
            "undone": {"items": [{"text": "x"}]},
            "checks": {"checks": [{"name": "c"}]},
            "cases": {"scope": ["skills/x"]},
            "ci": {"state": "red", "branch": "main", "sha": "abcdef1234567890", "url": "https://ci/1"},
        }
        kinds: list[str] = []
        signals, _ = L.land_signals(
            folder,
            root,
            "ESCALATE",
            {"land": {"auto": False}},
            pre,

### Call 61

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_autopilot.py"); s=p.read_text()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''    monkeypatch.setattr(L, "read_impact", lambda folder: "major")
        _ledger(
            folder,
            DEFAULT_LINE,''','''    monkeypatch.setattr(L, "read_impact", lambda folder: "major")
        monkeypatch.setattr(L, "run_probe", lambda tree, command: ("refused", '"table empty"'))
        _ledger(
            folder,
            DEFAULT_LINE,''')
    rep('''        "ESCALATE",
            {"land": {"auto": False}},
            pre,
            unreviewed=None,''','''        "ESCALATE",
            {"land": {"auto": False, "probe": "sh probe.sh {checkout}"}},
            pre,
            unreviewed=None,''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py tests/test_autopilot.py -k "child_env or overrides or every_signal_has_a_kind" 2>&1 | tail -2
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 251 deselected in 1.30s

### Call 62

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 365 2>&1 | tail -30
Exit: 0
Output:
    Command did not complete within its 600s timeout and was moved to the background (ID: bza0pr8a8). Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-365-land-probe/7eb86637-e45e-45a

### Call 63

Command:
    uv run --group dev pytest -q tests/test_land.py -k probe
Exit: 0
Output:
    ...................................                                      [100%]
    35 passed, 195 deselected in 16.47s

### Call 64

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "probe or every_signal_has_a_kind"
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 110 deselected in 0.24s

### Call 65

Command:
    uv run --group dev pytest -q tests/test_windows.py tests/test_factory_docs.py tests/test_skills.py tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [  7%]
    ........................................................................ [ 15%]
    ........................................................................ [ 22%]
    ........................................................................ [ 30%]
    ........................................................................ [ 37%]
    ........................................................................ [ 45%]
    ........................................................................ [ 52%]
    ........................................................................ [ 60%]
    ........................................................................ [ 68%]
    ........................................................................ [ 75%]
    ........................................................................ [ 83%]
    ........................................................................ [ 90%]
    ........................................................................ [ 98%]
    ................                                                         [100%]
    952 passed in 34.41s

### Call 66

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    398 files already formatted

### Call 67

Command:
    F=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-365-land-probe/7eb86637-e45e-45ab-9d76-41e4286607f9/tasks/bza0pr8a8.output; for i in $(seq 55); do test -s $F && break; sleep 10; done; cat $F | tail -30
Exit: 0
Output:
                    continue
                argv = node.args[0]
                first = argv.elts[0] if isinstance(argv, ast.List) and argv.elts else None
                if isinstance(first, ast.Constant) and first.value == "git" and id(node) not in inside:
                    found.append(node.lineno)
    >       assert found == [], f"landing.py starts git outside _git_run() at lines {found}"
    E       AssertionError: landing.py starts git outside _git_run() at lines [827]
    E       assert [827] == []
    E
    E         Left contains one more item: 827
    E         Use -v to get more diff

    tests/test_train.py:4379: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_config_defaults_and_its_warnings - As...
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
    FAILED tests/test_train.py::test_landing_starts_git_only_through_its_runner
    3 failed, 5841 passed, 62 skipped in 826.80s (0:13:46)

    [exited with code 0]

### Call 68

Command:
    F=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-365-land-probe/7eb86637-e45e-45ab-9d76-41e4286607f9/tasks/bza0pr8a8.output; grep -n "^E " $F | head -30; cd <path-to-clone>/.claude/worktrees/365-land-probe && grep -n "def test_landing_starts_git_only_through_its_runner" -B3 -A8 tests/test_train.py; grep -n "def _git_run" -A30 plugins/factory/scripts/landing.py
Exit: 0
Output:
    2084-    `factory._git_class()` calls a `write` (the commit, an amend, a rebase, a reset) empties an
    2085-    open memo first, so a read after it is git's; nothing it runs is kept. Raises what
    2086-    `subprocess.run` raises."""
    2087-    if factory._git_class(args) == "write":
    2088-        factory._git_forget()
    2089-    if binary:
    2090-        return subprocess.run(
    2091-            ["git", "-C", str(root), *args], capture_output=True, env=factory.git_env(env)
    2092-        )
    2093-    return subprocess.run(
    2094-        ["git", "-C", str(root), *args], input=input, capture_output=True, encoding="utf-8",
    2095-        env=factory.git_env(env),
    2096-    )  # fmt: skip
    2097-
    2098-
    2099-def _land_commit(
    2100-    root: Path,
    2101-    folder: Path,
    2102-    by: str,
    2103-    nits: list[str],

### Call 69

Command:
    F=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-365-land-probe/7eb86637-e45e-45ab-9d76-41e4286607f9/tasks/bza0pr8a8.output; grep -n "test_config_defaults_and_its_warnings\|test_no_test_takes_a_fixture_it_never_uses" $F | head; grep -n "AssertionError" $F | head
Exit: 0
Output:
    27:FAILED tests/test_factory_loop.py::test_config_defaults_and_its_warnings - As...
    28:FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
    19:E       AssertionError: landing.py starts git outside _git_run() at lines [827]
    25:tests/test_train.py:4379: AssertionError

### Call 70

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_config_defaults_and_its_warnings tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses 2>&1 | grep -E "^E " | head -20
Exit: 0
Output:
    E       AssertionError: assert {'reviewers':...els': {}, ...} == {'reviewers':...els': {}, ...}
    E
    E         Omitting 10 identical items, use -vv to show
    E         Differing items:
    E         {'land': {'auto': True, 'batch': 5, 'moves': 3, 'behind': 20, ...}} != {'land': {'auto': True, 'batch': 5, 'moves': 3, 'behind': 20}}
    E         Use -v to get more diff
    E       AssertionError: drop the argument:
    E         test_land.py: test_a_probe_with_no_checkout_starts_nothing: monkeypatch
    E       assert ['test_land.p... monkeypatch'] == []
    E
    E         Left contains one more item: 'test_land.py: test_a_probe_with_no_checkout_starts_nothing: monkeypatch'
    E         Use -v to get more diff

### Call 71

Command:
    grep -n "def test_config_defaults_and_its_warnings" -A30 tests/test_factory_loop.py | grep -n "land" 
Exit: 0
Output:
    10:66-        "land": {"auto": True, "batch": 5, "moves": 3, "behind": 20},

### Call 72

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, old, new):
        p=Path(path); s=p.read_text(); assert s.count(old)==1, old; p.write_text(s.replace(old,new))
    rep("tests/test_factory_loop.py", '''        "land": {"auto": True, "batch": 5, "moves": 3, "behind": 20},''',
        '''        "land": {"auto": True, "batch": 5, "moves": 3, "behind": 20, "probe": None},''')
    rep("tests/test_land.py", "def test_a_probe_with_no_checkout_starts_nothing(tmp_path, monkeypatch) -> None:",
        "def test_a_probe_with_no_checkout_starts_nothing(tmp_path) -> None:")
    EOF
    sed -n 4366,4380p tests/test_train.py
Exit: 0
Output:
        )
        inside = {id(n) for n in ast.walk(runner)}
        found = []
        for node in ast.walk(tree):
            if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)):
                continue
            owner = node.func.value
            if not (isinstance(owner, ast.Name) and owner.id == "subprocess" and node.args):
                continue
            argv = node.args[0]
            first = argv.elts[0] if isinstance(argv, ast.List) and argv.elts else None
            if isinstance(first, ast.Constant) and first.value == "git" and id(node) not in inside:
                found.append(node.lineno)
        assert found == [], f"landing.py starts git outside _git_run() at lines {found}"

### Call 73

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_train.py"); s=p.read_text()
    old='''    argv is a list starting with `"git"` anywhere else would read stale under a step's memo."""
        import ast

        path = ROOT / "plugins" / "factory" / "scripts" / "landing.py"
        tree = ast.parse(path.read_text(encoding="utf-8"))
        runner = next(
            n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "_git_run"
        )
        inside = {id(n) for n in ast.walk(runner)}'''
    new='''    argv is a list starting with `"git"` anywhere else would read stale under a step's memo. But
        for `_git_env()`, the landing probe's pinned copy of `sdlc.py`'s (365 R12), which reads no
        memo and writes only a throwaway index under the temp dir (`_base_tree()`)."""
        import ast

        path = ROOT / "plugins" / "factory" / "scripts" / "landing.py"
        tree = ast.parse(path.read_text(encoding="utf-8"))
        runners = [
            n
            for n in ast.walk(tree)
            if isinstance(n, ast.FunctionDef) and n.name in ("_git_run", "_git_env")
        ]
        assert sorted(n.name for n in runners) == ["_git_env", "_git_run"]
        inside = {id(n) for runner in runners for n in ast.walk(runner)}'''
    assert s.count(old)==1; p.write_text(s.replace(old,new))
    EOF
    uv run --group dev ruff format tests/test_train.py && uv run --group dev ruff check tests/test_train.py tests/test_land.py tests/test_factory_loop.py
Exit: 0
Output:
    1 file left unchanged
    All checks passed!

### Call 74

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_config_defaults_and_its_warnings tests/test_suite_shape.py tests/test_train.py::test_landing_starts_git_only_through_its_runner
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed in 2.49s

### Call 75

Command:
    uv run --group dev pytest -q tests/test_land.py -k probe
Exit: 0
Output:
    ...................................                                      [100%]
    35 passed, 195 deselected in 20.25s

### Call 76

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    398 files already formatted

### Call 77

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M tests/test_autopilot.py
     M tests/test_factory_docs.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_skills.py
     M tests/test_train.py
     M tests/test_windows.py
    ?? .sdlc/work/365-land-probe/
    d8a1a3f3 Close 360-measure-step-cores

