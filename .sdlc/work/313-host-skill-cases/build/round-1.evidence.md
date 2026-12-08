# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 154f6d34-e416-477f-b833-5be3c6b8a276
Task: build

### Call 1

Command:
    ls .sdlc/work/313-host-skill-cases/ && cat .sdlc/work/313-host-skill-cases/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `./check.sh`: ruff, the formatter check, `pytest -n auto` and `claude plugin validate --strict`, all green. The new tests are in:
      - `tests/test_config_resolution.py` (R1, R2);
      - `tests/test_evals.py` (R3 to R9, R11 to R15);
      - `tests/test_findings.py` (R10);
      - `tests/test_land.py` (R16, R17);
      - `tests/test_surface.py` (R18);
      - `tests/test_skills.py` and a docs test (R19).
    - `uv run --group dev pytest -q -m portable`: green, for CI's Windows job.
    - `uv run --quiet --script scripts/sdlc.py cases` in this repo: `available: true` with the `evals/` cases, as before. `uv run --quiet --script scripts/sdlc.py config`: no warning.

    **Checks only a person runs**, never a requirement's check:
    - In the host that proposed the keys, after the release: `sdlc.py config` shows `cases.scope` and `cases.run` with no warning. `sdlc.py preflight <NNN>` on a change touching one of its skills shows the scope and its `cap_usd`. `/sdlc:ship`
    - In the same host, with the factory: `/sdlc-factory:land` shows the host's cap in its question, runs `factory.py cases <NNN>` behind the prompt, and shows a failed case as a signal.
    - In this repo, one paid `sdlc.py run-cases <NNN>` on a change touching a skill: same verdicts, note and folder shape as before.

    ?? .sdlc/work/313-host-skill-cases/
    b7b6a5cc Close 308-ready-wait-cleared
    3075c8cb A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready
    c4dd1542 Close 309-gate-slot-queue

### Call 2

Command:
    wc -l scripts/sdlc.py plugins/factory/scripts/landing.py scripts/retro.py && grep -n "_cases_report\|def cmd_run_cases\|def cmd_cases\|CASE_CAP\|def _case_run_dir\|CASES_RE\|def cases_nudge\|def _own_repo\|SHIP_BRANCHES\|def _config_at\|def changed_paths\|def cases_note\|def cases_failures\|def case_tags\|CASE_SCOPE\|\"cases\"" scripts/sdlc.py | head -80
Exit: 0
Output:
    4449:def _case_run_dir(home: Path) -> Path:
    4472:    runs, ceiling = CASE_CAP[scope]
    4502:def cmd_run_cases(root: Path, ident: str | None, keep: bool = False) -> int:
    4514:    report = _cases_report(root, path)
    4519:    cases = report.get("scope", []) if path is not None else sorted(report["cases"])
    4526:    record: dict = {"scope": scope, "change": path.name if path else None, "cases": cases}
    4532:    tags = sorted({t for c in cases for t in report["cases"][c]})
    4558:        ceiling = math.floor(round((float(CASE_CAP["change"][1]) - spent) * 100, 6)) / 100
    4754:    if _cases_report(root, path).get("scope") and found["cases"] is None:
    6352:def _own_repo(main: Path) -> bool:
    7519:    cases = _cases_report(home, None)
    7521:        report["cases"] = {"last_full": cases["last_full"], "claude": _claude_version(),
    9375:SHIP_BRANCHES = {
    9390:        parts["cases"].get("available") and parts["cases"].get("scope")
    9398:    """The files of `SHIP_BRANCHES` that apply to change `path`, given `preflight`'s parts."""
    9399:    return [name for name, applies in SHIP_BRANCHES.items() if applies(parts, path)]
    9430:        "cases": _cases_report(root, path),
    9654:        found["cases"], conflicts_resolved(path), passes, base_ci(home, cfg, CI_FRESH),
    12081:def changed_paths(root: Path, base: str) -> tuple[str, list[tuple[str, str, str | None]]] | None:
    12578:    a["cases_nudge"] = cases_nudge(_cases_report(home, None))

### Call 3

Command:
    sed -n 4000,4640p scripts/sdlc.py
Exit: 0
Output:
    REPORTS = ".sdlc/reports"
    CASES_RUN = "cases"  # a run's folder: `cases-<date>-<n>`
    # What a run grants: a case's own `allowed_tools` grants none of these.
    CASE_TOOLS = ("Bash", "Write", "Edit")
    CASE_CAP = {"change": ("1", "5"), "full": ("3", "20")}  # runs per case, and the USD ceiling
    # What a tool's result says when the eval's macOS sandbox couldn't start git: `/usr/bin/git` is
    # xcrun's stub, which the sandbox refuses its Command Line Tools and its cache. Every run there
    # meets it, so a failed run is the environment's only when it never got past it (267).
    CASE_ENV_MARKERS = ("xcode-select: Failed to locate 'git'",)
    # What a Bash call runs when it is the skill's own flow: a call of it that comes back without an
    # error after the marker is a run that got past the sandbox.
    CASE_SCRIPT = "sdlc.py"
    CASE_RESULTS = ("passed", "passed on rerun", "failed", "environment")
    CAP_WHY = "not rerun: the cost cap"
    UNAVAILABLE = ("currently unavailable", "early access")


    def case_tags(evals: Path) -> dict[str, list[str]]:
    ...
    </persisted-output>

### Call 4

Command:
    sed -n 4740,4770p scripts/sdlc.py && sed -n 6345,6365p scripts/sdlc.py && sed -n 7510,7530p scripts/sdlc.py && sed -n 9370,9440p scripts/sdlc.py && sed -n 12075,12130p scripts/sdlc.py && sed -n 12570,12585p scripts/sdlc.py && sed -n 485,530p scripts/sdlc.py
Exit: 0
Output:
    def _resolve_docs(root: Path, cfg: dict, chosen: set[str]) -> dict:
        """With no CLAUDE.md, the policy is an AGENTS.md if there is one, unless the host set
        `docs.policy` (`chosen`). Every reader takes `cfg["docs"]`, so this is the one place it is
        decided. The base branch is resolved here too, for the same reason (`_resolve_trunk`), and
        `git.push`'s default, which follows the tracker."""
        agents_only = not (root / "CLAUDE.md").is_file() and (root / "AGENTS.md").is_file()
        if "policy" not in chosen and agents_only:
            cfg["docs"]["policy"] = "AGENTS.md"
        cfg["git"]["base"], cfg["git"]["base_source"] = _resolve_trunk(root, cfg["git"]["base"])
        if cfg["git"]["push"] is None:
            cfg["git"]["push"] = list(PUSH_POINTS) if cfg["archive"]["target"] == "github" else []
        return cfg


    def _resolve_trunk(root: Path, given: str | None) -> tuple[str | None, str]:
        """The base branch and where it came from: `git.base` as set (`config`); else `main` when the
        repo has one, else the local branch `origin/HEAD` names (`detected`); else (None, `unset`).
        Never the checkout's current branch or `init.defaultBranch`, which describe one machine, and
        never GitHub's default branch, which would be a network call from core. A detected branch is

### Call 5

Command:
    grep -n "cases\|CASE_CAP" plugins/factory/scripts/landing.py | head -80; grep -n "def read_cases_note\|CASE_CAP_USD\|def cmd_cases\|def _case_failures\|cases_failures" plugins/factory/scripts/factory.py
Exit: 0
Output:
    881:        out.append(f"skills' cases hit the environment: {', '.join(cases['environment'])}")
    882:    if cases.get("skipped"):
    883:        out.append(f"skills' cases skipped: {cases['skipped']}")
    894:    the person), the cases, the base branch's build at the tip (a change
    895:    whose `build` is true, `build_due()`), for failed or skipped cases approved as shown, for the
    897:    only when some change in the batch has one, and the cases' total ceiling, the cap per change
    910:    with_cases = sum(1 for c in batch if c["cases"])
    920:    if with_cases:
    922:            f"its skills' cases run as shown (at most ${factory.CASE_CAP_USD * with_cases})"
    926:    if any((c["cases"] or {}).get("failed") or (c["cases"] or {}).get("skipped") for c in batch):
    927:        parts.append("its failed or skipped skills' cases approved as shown")
    1593:    (`accept`, `cases`); and what the landing reads on the way (`meta`, `pre`, `unreviewed`,
    1635:        if (pre.get("cases") or {}).get("scope") and not _note_says(folder, factory.CASES_RE):
    1636:            out["before"].append("cases")
    1676:        if "cases" in ready_["before"]:
    1677:            why = f"its skills' cases haven't run: run factory.py cases {num}"
    2538:    alone: `commit` (`land <NNN> --by`, after `before`'s `accept` or `cases`), `stack` (`resolve
    8094:CASE_CAP_USD = 5
    8101:def read_cases_note(folder: Path) -> dict | None:
    8541:def cmd_cases(root: Path, ident: str, skip: str | None = None) -> int:

### Call 6

Command:
    sed -n 195,235p plugins/factory/scripts/landing.py; sed -n 530,600p plugins/factory/scripts/landing.py; sed -n 885,935p plugins/factory/scripts/landing.py; sed -n 850,870p plugins/factory/scripts/landing.py; sed -n 1625,1640p plugins/factory/scripts/landing.py; sed -n 8085,8140p plugins/factory/scripts/factory.py; sed -n 8541,8620p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def _record_move(root: Path, folder: Path, cfg: dict) -> str | None:
        """One more move of the base branch, the tip it saw, a line of `runs/land-moves`; or why not:
        the base branch's `[land] moves` already followed."""
        path = folder / LAND_MOVES
        seen = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        base = _base(root) or "the base branch"
        if len(seen) >= cfg["land"]["moves"]:
            num = folder.name.split("-")[0]
            return (
                f"{base} moved {cfg['land']['moves']} times while {folder.name} landed: run "
                f"/sdlc-factory:land again, or /sdlc:close {num} by hand once /sdlc:ship {num} has "
                "brought it up to date"
            )
        tip = _git(root, "rev-parse", f"refs/heads/{base}") or "unknown"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(f"{s}\n" for s in [*seen, tip]), encoding="utf-8", newline="\n")
        return None


    def _moved(folder: Path) -> dict:

### Call 7

Command:
    wc -l tests/test_evals.py tests/test_findings.py tests/test_land.py tests/test_surface.py tests/test_config_resolution.py; grep -n "^def \|^@pytest.fixture\|^import\|^from" tests/test_evals.py | head -120
Exit: 0
Output:
    343:def test_the_behaviour_case_reads_its_branch_and_says_it_ran() -> None:
    371:def _trace(where: Path, lines: list[dict] | None = None) -> Path:
    383:def _a_run(score: float, trace: Path | None = None, failing: tuple[str, ...] = ()) -> dict:
    391:def _a_result(cost: float = 1.0, **cases: list[dict]) -> dict:
    398:def test_a_trace_that_could_not_start_git_is_environment(tmp_path: Path) -> None:
    434:def _bash(n: int, command: str, said: str, error: bool = False) -> list[dict]:
    442:def test_a_run_past_the_sandbox_is_not_environment(tmp_path: Path) -> None:
    462:def _verdicts(scope: str, first: dict, reruns: dict | None = None) -> dict:
    468:def test_a_case_fails_only_twice() -> None:
    486:def test_a_full_run_fails_a_case_on_two_runs() -> None:
    500:def test_the_runs_note_is_composed_once() -> None:
    511:def _run_cases(tmp_path: Path, monkeypatch, replies: list) -> list[list[str]]:
    533:def test_a_failed_case_reruns_once_alone(tmp_path: Path, monkeypatch, capsys) -> None:
    562:def test_the_rerun_ceiling_keeps_its_last_cent(
    574:def test_a_rerun_that_passes_passes_the_run(tmp_path: Path, monkeypatch, capsys) -> None:
    585:def test_a_rerun_the_cap_cant_cover_is_a_failure(
    599:def test_a_sandbox_failure_is_never_rerun_nor_counted(tmp_path: Path, monkeypatch, capsys) -> None:
    610:def test_only_the_evals_own_workspace_is_removed(tmp_path: Path) -> None:
    649:def test_a_runs_summary_reads_verdicts_or_its_result(tmp_path: Path) -> None:
    666:def test_full_runs_are_kept_in_order(tmp_path: Path, monkeypatch) -> None:

### Call 8

Command:
    sed -n 20,66p tests/test_evals.py; sed -n 250,345p tests/test_evals.py; sed -n 505,560p tests/test_evals.py
Exit: 0
Output:
        assert len(calls) == 2, "one rerun, never a third run"
        rerun = calls[1]
        assert rerun[rerun.index("--case") + 1] == "ship" and "--tag" not in rerun
        assert rerun[rerun.index("--max-cost-usd") + 1] == "3.75", "5 less what the first run cost"
        assert rerun[rerun.index("--runs") + 1] == "1" and "--keep-temp" in rerun
        out = json.loads(capsys.readouterr().out)
        run = tmp_path / out["run"]
        assert Path(rerun[rerun.index("--output-dir") + 1]) == run / "rerun-ship"
        assert out["failed"] == ["ship"] and out["passed"] is False
        traces = [r["trace"] for r in out["verdicts"]["ship"]["runs"]]
        assert traces == [f"{out['run']}/traces/ship-1.jsonl", f"{out['run']}/traces/ship-rerun.jsonl"]
        assert (tmp_path / traces[0]).is_file() and (tmp_path / traces[1]).is_file()
        assert out["verdicts"]["close"]["runs"][0]["trace"] is None, "a pass keeps no trace"
        assert out["cost_usd"] == 2.0
        assert json.loads((run / "scope.json").read_text(encoding="utf-8"))["note"] == out["note"]


    @pytest.mark.parametrize(
        "spent, ceiling",
        [(0.65, "4.35"), (0.30000000000000004, "4.7"), (0.305, "4.69")],

### Call 9

Command:
    grep -n "cases\|^def \|^from\|^import\|_cases_report" tests/test_findings.py | head -80
Exit: 0
Output:
    522:def test_finding_by_names_every_factory_reviewer() -> None:
    541:def test_the_trailer_never_counts_an_agent_finding(tmp_path: Path, change, capsys) -> None:
    582:def test_an_old_findings_file_keeps_its_trailer(tmp_path: Path) -> None:
    599:def test_the_note_says_whether_each_pass_ran(tmp_path, line, key) -> None:
    633:def test_behaviour_evidence_is_read_not_counted(tmp_path: Path) -> None:
    654:def test_an_older_exit_line_is_only_output(tmp_path: Path) -> None:
    668:def _applying(monkeypatch, *names: str) -> None:
    675:def _ships_only_with(change, capsys, monkeypatch, applies: str, note: str, unsaid: str) -> None:
    687:def test_ship_refuses_a_security_pass_unsaid(change, capsys, monkeypatch) -> None:
    692:def test_ship_refuses_a_behaviour_check_unsaid(change, capsys, monkeypatch) -> None:
    697:def test_ship_refuses_a_docs_review_unsaid(change, capsys, monkeypatch) -> None:
    702:def test_a_change_with_no_findings_file_ships_without_a_docs_line(change, monkeypatch) -> None:
    711:def test_the_question_says_a_skipped_docs_review() -> None:
    718:def test_ship_refuses_a_ui_review_unsaid(change, capsys, monkeypatch) -> None:
    723:def test_ship_refuses_a_ux_review_unsaid(change, capsys, monkeypatch) -> None:
    732:def test_a_pass_that_doesn_t_apply_needs_no_line(change, monkeypatch) -> None:
    739:def test_a_skipped_ui_review_still_ships(change, monkeypatch) -> None:
    752:def _asked(passes: dict | None) -> str:
    759:def test_the_question_names_the_passes() -> None:
    778:def test_the_command_asks_with_the_passes_that_apply(change, capsys, monkeypatch) -> None:

### Call 10

Command:
    sed -n 76,106p tests/test_findings.py; sed -n 384,400p tests/test_findings.py; grep -n "_own_repo\|OWN_REPO\|has_cases\|cases" scripts/retro.py | head -30; grep -n "test_a_host_never_lists_the_skills_cases" -A30 tests/test_surface.py
Exit: 0
Output:
    175-# ---------------------------------------------------------------- R4, R5, R6: use and state
    176-
    177-
    178-def test_a_call_counts_once(tmp_path: Path) -> None:
    179-    """R4: a command's use is its `Sdlc-Tool` calls; `Sdlc-Calls` splits the same calls by role
    180-    and is never added on top. A skill's is its `Sdlc-Skill` runs, summed across changes."""
    181-    root = _repo(tmp_path)
    182-    _close(root, "001-reopen-drafts", "Sdlc-Skill: sdlc:ship runs=2",
    183-           "Sdlc-Tool: Bash:sdlc.py:preflight calls=3 errors=0",
    184-           "Sdlc-Calls: reviewer Bash:sdlc.py:preflight=3")  # fmt: skip
    185-    _close(root, "002-keep-one-draft", "Sdlc-Skill: sdlc:ship runs=1",
    186-           "Sdlc-Tool: Bash:sdlc.py:preflight calls=1 errors=0")  # fmt: skip
    187-    s = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 24))["surface"]
    188-    assert s == _surface(root), "retro reports the surface"
    189-    assert _item(s, "command", "sdlc.py:preflight")["uses"] == 4
    190-    assert _item(s, "skill", "sdlc:ship")["uses"] == 3
    191-    assert _item(s, "command", "sdlc.py:ship")["state"] == "unused"
    192-
    193-
    194-def test_a_key_is_used_when_the_config_sets_it(tmp_path: Path, monkeypatch) -> None:

### Call 11

Command:
    sed -n 130,165p scripts/retro.py; sed -n 2960,3015p scripts/retro.py; grep -n "_own_repo" scripts/*.py plugins/factory/scripts/*.py | grep -v "def _own_repo"
Exit: 0
Output:
        ]
        script = sdlc.PLUGIN_DIR / FACTORY_DIR / "scripts" / "factory.py"
        if factory and script.is_file():
            found = sorted(set(COMMAND_RE.findall(script.read_text(encoding="utf-8"))))
            items += [{"kind": "command", "name": f"factory.py:{c}", "plugin": "sdlc-factory"}
                      for c in found]  # fmt: skip
    scripts/closing.py:954:    own = sdlc._own_repo(main)
    scripts/retro.py:144:    own = sdlc._own_repo(home)
    scripts/retro.py:2890:        process, autonomy, ways, cost, workarounds, shown if sdlc._own_repo(home) else None,
    scripts/retro.py:2916:    f = report_figures(home, cfg, today, surface=sdlc._own_repo(home))
    scripts/retro.py:2994:    return sdlc._own_repo(home) or sdlc.factory_enabled(home)[0]
    scripts/retro.py:3001:    own = sdlc._own_repo(home)
    scripts/retro.py:3562:    if not sdlc._own_repo(home):
    scripts/retro.py:4869:    if not sdlc._own_repo(home):
    scripts/retro.py:4974:    if not sdlc._own_repo(home):
    scripts/retro.py:5231:        "questions": insight_bundles(out, questions, sdlc._own_repo(home)),
    scripts/sdlc.py:4374:    if not (_own_repo(home) and evals.is_dir()):
    scripts/sdlc.py:6420:    repo (`_own_repo()`, read from its files, so never a host), from a change's checkout whose
    scripts/sdlc.py:6428:        if not _own_repo(main_root(root)):
    scripts/sdlc.py:11474:    out = {"available": False, "why": None, "own_repo": _own_repo(home), "repo": None}

### Call 12

Command:
    grep -n "^CONFIG_KEYS" -A3 scripts/sdlc.py; grep -n '"ui": {' -B2 -A12 scripts/sdlc.py | head -40; grep -n "def load_config" -A45 scripts/sdlc.py | head -70; grep -n "def _apply_config" -A30 scripts/sdlc.py
Exit: 0
Output:
    466-            elif key in LIST_KEYS:
    467-                if isinstance(value, list) and all(isinstance(v, str) for v in value):
    468-                    cfg[section][key] = value
    469-                else:
    470-                    what = "commands" if key in COMMAND_LISTS else "paths"
    471-                    warnings.append(f"{section}.{key} must be a list of {what}")
    472-            elif key in INT_KEYS:
    473-                least = INT_MIN.get(key, 0)
    474-                if isinstance(value, int) and not isinstance(value, bool) and value >= least:
    475-                    cfg[section][key] = value
    476-                else:
    477-                    warnings.append(f"{section}.{key} must be a whole number, {least} or more")
    478-            elif key == "push":
    479-                if isinstance(value, list) and all(v in PUSH_POINTS for v in value):
    480-                    cfg[section][key] = value
    481-                else:
    482-                    warnings.append(f"git.push must be a list of {' and '.join(PUSH_POINTS)}")
    483-            elif key in BOOL_KEYS:
    484-                if isinstance(value, bool):
    485-                    cfg[section][key] = value

### Call 13

Command:
    sed -n 244,422p scripts/sdlc.py; grep -n "def test_every_key_has_a_reader" -A40 tests/*.py | head -60
Exit: 0
Output:
    tests/test_surface.py-405-    assert _item(s, "key", "commands.close_list")["state"] == "unused", "close didn't run"
    tests/test_surface.py-406-    outside = _item(s, "key", "release.after_bump")
    tests/test_surface.py-407-    assert (outside["state"], outside["why"]) == ("unmeasured", sdlc.retro.UNSEEN_READ_WHY)
    tests/test_surface.py-408-
    tests/test_surface.py-409-
    tests/test_surface.py-410-def test_an_unrecorded_item_is_never_unused(tmp_path: Path, monkeypatch) -> None:
    tests/test_surface.py-411-    """R5: a skill run outside a change, a command no skill runs, and anything no change in the
    tests/test_surface.py-412-    window recorded are `unmeasured`, each with why; never `unused`."""
    tests/test_surface.py-413-    monkeypatch.setitem(sdlc.COMMANDS, "made-up", None)
    tests/test_surface.py-414-    root = _repo(tmp_path)
    tests/test_surface.py-415-    _close(root, "001-reopen-drafts")
    tests/test_surface.py-416-    s = _surface(root)
    tests/test_surface.py-417-    assert _item(s, "skill", "sdlc:ship") | {} == {
    tests/test_surface.py-418-        "kind": "skill", "name": "sdlc:ship", "plugin": "sdlc", "uses": 0,
    tests/test_surface.py-419-        "state": "unmeasured", "why": "no change recorded it",
    tests/test_surface.py-420-    }  # fmt: skip
    tests/test_surface.py-421-    assert _item(s, "command", "sdlc.py:ship")["why"] == "no change recorded it"
    tests/test_surface.py-422-    _close(root, "002-keep-one-draft", SKILLS, TOOLS)
    tests/test_surface.py-423-    s = _surface(root)
    tests/test_surface.py-424-    assert _item(s, "skill", "sdlc:ship")["state"] == "unused", "a record could have shown it"

### Call 14

Command:
    grep -n "def _key_readers" -A50 scripts/retro.py | head -70
Exit: 0
Output:
    3266-    for skill, folder in _skill_dirs(factory):
    3267-        for path in sorted(folder.glob("*.md")):
    3268-            for key in named.findall(path.read_text(encoding="utf-8")):
    3269-                found.setdefault(key, set()).add(("skill", skill))
    3270-    _READERS[cache] = found, read_on
    3271-    return _READERS[cache]
    3272-
    3273-
    3274-def _keys_set(home: Path, ref: str | None) -> set[str] | None:
    3275-    """The `section.key`s the config at `ref` sets itself, read raw, never merged over the
    3276-    defaults; None with no ref to read."""
    3277-    if not ref:
    3278-        return None
    3279-    text = sdlc._git(home, "show", f"{ref}:{sdlc.HOST_DIR}/config.toml")
    3280-    try:
    3281-        data = tomllib.loads(text) if text else {}
    3282-    except tomllib.TOMLDecodeError:
    3283-        data = {}
    3284-    return {f"{s}.{k}" for s, table in data.items() if isinstance(table, dict) for k in table}
    3285-

### Call 15

Command:
    ls .sdlc/work/313-host-skill-cases/runs; cat skills/ship/cases.md; grep -n "^READ_ONLY" -B12 -A12 scripts/sdlc.py | head -50
Exit: 0
Output:
    10147-
    10148-# The script's subcommands that only read, which setup proposes allowing without a prompt. The `*`
    10149-# before the path stands in for wherever the plugin is installed, which differs per machine and
    10150-# changes when it updates; a plugin can't ship permission rules of its own. Nothing that writes
    10151-# is here: new, ship and close keep asking, and so does accept, which runs a change's own checks.
    10152-# A state cache in the git common dir, in no checkout, is not a write here: `status` and
    10153-# `preflight` keep the base's CI reading in `CI_CACHE`.
    10154:READ_ONLY = (
    10155-    "status", "vet", "config", "next", "undone", "checks", "context", "readiness", "unreleased",
    10156-    "drift", "next-entry", "bugs", "intake", "closes", "preflight", "nits", "findings", "groups",
    10157-)  # fmt: skip
    10158-ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]
    10159-SETTINGS = ".claude/settings.json"  # as git prints it, on every platform
    10160-# Each person's own settings, which override the shared ones: read, never written.
    10161-LOCAL_SETTINGS = ".claude/settings.local.json"
    10162-# What `git.attribution = false` has setup write into the shared settings: the object form, an
    10163-# empty string hiding each line. Never `"attribution": false`, which Claude Code before v2.1.281
    10164-# rejects, skipping the whole file, allow rules and all.
    10165-ATTRIBUTION_OFF = {"commit": "", "pr": "", "sessionUrl": False}
    10166-

### Call 16

Command:
    cd <path-to-clone>/.claude/worktrees/313-host-skill-cases/.sdlc/work/313-host-skill-cases/runs && cat held.md step.md spec-questions.md | head -80
Exit: 0
Output:
    HELD: 303, 308
    SINCE: 2026-12-07T21:54:16Z
    STEP: build
    ROUND: 1
    LIMIT: 2
    REVIEWERS: code, test, behaviour
    SINCE: 2026-12-08T00:15:11Z
    DEPTH: light

    Resolved:
    - **The intent lists `defaults/config.toml` under Affected.** There's no such file. Setup writes the host's config, and the keys are documented in `docs/REFERENCE.md`, so this change touches no `[review] irreversible` path and needs no `sdl
    - **Q2: is `cap_usd` enforced or only shown?** Only shown. The proposed `run` gets `{base}` and `{out}` only, and sdlc can't measure a host runner's spend, so it has nothing to enforce with. The plugin's own cap is enforced through `plugin
    - **Q3: do the key names stay `scope` and `run`?** Yes, as the host proposed: the host's config already uses them, and `[cases]` matches the `cases` and `run-cases` commands. Renaming would make that host's config warn until it's edited. Th
    - **What `{base}` is.** The merge-base sha that `changed_paths()` diffs from (from the code), so the host's scope and the plugin's own diff from the same commit.
    - **What autopilot does with a host's cases.** It holds the change, needing no edit: `autopilot.py` already holds any change with a `cases` signal.

    Left for you:
    - **Q1: does `scope` run unprompted inside `preflight` and `land-check`?** The draft says yes, and flags it under *Contracts touched*. Yes means the shown scope and cap come before the prompt, autopilot holds only the changes with cases in
    - **R18, the retro surface counting a `[cases]` host's `cases`, `run-cases` and `cases.md`.** The intent doesn't name retro. The draft includes it because otherwise retro's surface never shows a feature the host now uses. Strike R18 if you
    - **A host note that writes an empty list as `failed: none`.** It would read as a case named `none`. The draft documents in `REFERENCE.md` that a list is left out when empty, as `cases_note()` does, and doesn't rewrite the host's line. Say

### Call 17

Command:
    cd <path-to-clone>/.claude/worktrees/313-host-skill-cases && grep -n "cases\|CASE_CAP" tests/test_land.py | head -60; grep -rn "read_cases_note\|CASE_CAP_USD\|cases_failures" tests/*.py | grep -v test_land.py | head
Exit: 0
Output:
    2397:    code, out = _run(capsys, factory.cmd_cases, tree, "001")
    2401:    assert sdlc.findings_entries(folder)["cases"]["ran"] is True
    2403:    code, out = _run(capsys, factory.cmd_cases, tree, "001")
    2409:def test_factory_cases_skip_writes_why_and_runs_nothing(tmp_path, capsys, monkeypatch) -> None:
    2410:    """156 R12: `cases --skip <why>` writes `Skill evals: skipped, <why>` and runs nothing; it
    2411:    refuses an empty why, and a change whose cases already ran."""
    2417:    code, out = _run(capsys, factory.cmd_cases, tree, "001", skip="  ")
    2419:    code, out = _run(capsys, factory.cmd_cases, tree, "001", skip="declined at landing")
    2421:    assert sdlc.findings_entries(folder)["cases"] == {"ran": False, "why": "declined at landing"}
    2424:    code, out = _run(capsys, factory.cmd_cases, tree, "001", skip="declined at landing")
    2429:def _a_failed_run(root: Path, name: str = "cases-2026-11-18-1") -> str:
    2430:    """A run of the skills' cases in the main checkout's reports, `ship-basic` failed twice."""
    2448:    refuses a change whose cases ran with failures, or were skipped: only one where they didn't."""
    2452:    _with_cases(monkeypatch, ["ship-basic", "ship-risky"])
    2459:    assert (f"skills' cases failed: ship-basic (asks-the-question, never-writes), trace in {run}"
    2461:    assert "skills' cases hit the environment: ship-risky" in signals
    2463:    part = batch["batch"][0]["cases"]
    tests/test_factory_depth.py:349:    assert str(factory.CASE_CAP_USD) == sdlc.CASE_CAP["change"][1]
    tests/test_factory_depth.py:360:    assert sdlc.cases_failures(record) == {"a": ["x", "y", "z"], "c": []}
    tests/test_factory_depth.py:362:        assert factory.landing.cases_failures(r) == sdlc.cases_failures(r)

### Call 18

Command:
    sed -n 470,530p tests/test_land.py; sed -n 2429,2475p tests/test_land.py; sed -n 340,365p tests/test_factory_depth.py; sed -n 1,60p tests/test_config_resolution.py
Exit: 0
Output:
        assert set(out["commands"]) == set(sdlc.CONFIG_KEYS["commands"])
        commands = dict(out["commands"])
        assert commands.pop("close_cleanup_runs") is False, "the one switch, off"
        assert all(v is None for v in commands.values())
        assert {t["source"] for t in out["templates"].values()} == {"plugin"}
        assert out["docs"]["review"]["source"] == "plugin"
        assert Path(out["docs"]["review"]["path"]) == sdlc.GUIDE_DIR / "review.md"
        assert Path(out["docs"]["review"]["path"]).is_file()
        assert out["docs"]["review"]["guide"] is None, "the guide alone, read once"
        process = out["docs"]["process"]
        assert (process["exists"], process["layout"]) == (False, "answers")
        assert Path(process["guide"]) == sdlc.GUIDE_DIR / "process.md", "the guide with no answers"


    def test_a_missing_policy_doc_is_reported_not_defaulted(tmp_path: Path, capsys):
        _, out = _config(tmp_path, capsys)
        assert out["docs"]["policy"] == {"path": "CLAUDE.md", "exists": False, "source": "host"}
        assert [d["path"] for d in out["docs"]["context"]] == [
            "CLAUDE.md",
            ".claude/CLAUDE.md",

### Call 19

Command:
    grep -n "def cmd_config" -A60 scripts/sdlc.py | grep -n "review\|metrics\|out\[" | head -30
Exit: 0
Output:
    15:690-    docs["reviewed"] = list(cfg["docs"]["reviewed"])

### Call 20

Command:
    sed -n 676,760p scripts/sdlc.py
Exit: 0
Output:
            "docs": docs,
            # Whether close can archive here, and why not when it can't; no network is touched.
            "archive": {
                **cfg["archive"],
                "unavailable": archive_unavailable(home, cfg),
                "ids_from": ids_mode(home, cfg),
            },
            "release": cfg["release"],
            "retro": cfg["retro"],
            "metrics": cfg["metrics"],
            # This checkout's lists; ship's `risk` reads the base branch's, which a change can't edit.
            "review": cfg["review"],
            "git": cfg["git"],
            # Whether intent may offer to hand the change to the factory: settings files alone.
            "factory": dict(zip(("enabled", "scope"), factory_enabled(home), strict=True)),
            "templates": templates,
            "warnings": warnings,
        }
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0 if parsed else 1

### Call 21

Command:
    tail -30 tests/test_config_resolution.py
Exit: 0
Output:
    @pytest.mark.parametrize("config, want", [
        ("", []),
        ('[archive]\ntarget = "github"\n', ["close", "release"]),
        ('[archive]\ntarget = "github"\n[git]\npush = []\n', []),
        ('[git]\npush = ["close"]\n', ["close"]),
    ])  # fmt: skip
    def test_git_push_defaults_to_both_steps_only_with_github(tmp_path: Path, config, want):
        (tmp_path / ".sdlc").mkdir()
        (tmp_path / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
        cfg = sdlc.load_config(tmp_path)[0]
        assert cfg["git"]["push"] == want


    def test_git_push_names_only_close_and_release(tmp_path: Path):
        (tmp_path / ".sdlc").mkdir()
        (tmp_path / ".sdlc" / "config.toml").write_text('[git]\npush = ["ship"]\n')
        cfg, warnings, _ = sdlc.load_config(tmp_path)
        assert cfg["git"]["push"] == [] and "git.push must be a list of close and release" in warnings

### Call 22

Command:
    cat >> tests/test_config_resolution.py <<'EOF'


    # ── 313: a host's own skills' cases ──────────────────────────────────────────────────────────


    def test_a_hosts_cases_table_is_read_with_no_warning(tmp_path: Path, capsys):
        """313 R1: `[cases] scope` and `run` are known keys, shown by `config`; a value that isn't a
        string warns as any string key does."""
        (tmp_path / ".sdlc").mkdir()
        (tmp_path / ".sdlc" / "config.toml").write_text(
            '[cases]\nscope = "./cases scope {base}"\nrun = "./cases run {base} {out}"\n',
            encoding="utf-8",
        )
        _, out = _config(tmp_path, capsys)
        assert not [w for w in out["warnings"] if "cases" in w], out["warnings"]
        assert out["cases"] == {"scope": "./cases scope {base}", "run": "./cases run {base} {out}"}
        assert sdlc.CONFIG_KEYS["cases"] == {"scope": None, "run": None}
        (tmp_path / ".sdlc" / "config.toml").write_text(
            '[cases]\nscope = 1\nrun = "./cases run"\n', encoding="utf-8"
        )
        assert "cases.scope must be a string" in sdlc.load_config(tmp_path)[1]


    @pytest.mark.parametrize("table", ['scope = "./s"\n', 'run = "./r {out}"\n'])
    def test_a_half_set_cases_table_warns_and_is_unset(tmp_path: Path, table):
        """313 R2: `scope` without `run`, or the other way, warns, and neither is read."""
        (tmp_path / ".sdlc").mkdir()
        (tmp_path / ".sdlc" / "config.toml").write_text(f"[cases]\n{table}", encoding="utf-8")
        warnings = sdlc.load_config(tmp_path)[1]
        assert "cases.scope and cases.run go together: neither is read" in warnings
    EOF
    uv run --group dev pytest -q tests/test_config_resolution.py -k "cases" 2>&1 | tail -5
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_config_resolution.py::test_a_hosts_cases_table_is_read_with_no_warning
    FAILED tests/test_config_resolution.py::test_a_half_set_cases_table_warns_and_is_unset[scope = "./s"\n]
    FAILED tests/test_config_resolution.py::test_a_half_set_cases_table_warns_and_is_unset[run = "./r {out}"\n]
    3 failed, 32 deselected in 0.92s

### Call 23

Command:
    uv run --group dev pytest -q tests/test_config_resolution.py 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...................................                                      [100%]
    35 passed in 4.21s

### Call 24

Command:
    grep -n "def _sh\b" -A20 scripts/sdlc.py; grep -n '_sh(' scripts/sdlc.py scripts/closing.py | head; grep -n 'replace("{' scripts/sdlc.py scripts/closing.py | head
Exit: 0
Output:
    836-
    837-def main_root(root: Path) -> Path:
    838-    """The main checkout, whichever worktree `root` is. Its git dir is the common one, so the
    839-    parent of `--git-common-dir` is the same answer from the main checkout and from every
    840-    worktree. Falls back to `root` outside git, uncached, since `git init` can still make it one.
    841-    Cached per checkout: a checkout's main checkout never changes while a command runs."""
    scripts/sdlc.py:821:def _sh(command: str) -> list[str]:
    scripts/sdlc.py:2748:                    _sh(field["command"].replace("{field}", name)),
    scripts/sdlc.py:3162:                _sh(check["command"]),
    scripts/sdlc.py:3899:                    _sh(command), cwd=checkout, capture_output=True, encoding="utf-8",
    scripts/sdlc.py:7449:                _sh(report["after_bump"]), cwd=home, capture_output=True, encoding="utf-8",
    scripts/sdlc.py:7480:                _sh(report["prepare"]), cwd=home, capture_output=True, encoding="utf-8",
    scripts/sdlc.py:7737:                _sh(report["command"]), cwd=home, capture_output=True, encoding="utf-8",
    scripts/closing.py:1325:            sdlc._sh(c.wipe["command"]), cwd=c.main, capture_output=True, encoding="utf-8",
    scripts/sdlc.py:2748:                    _sh(field["command"].replace("{field}", name)),
    scripts/sdlc.py:6693:            body = body.replace("{{" + key + "}}", value)
    scripts/sdlc.py:7235:    text = text.replace("{{version}}", version).replace("{{date}}", today)
    scripts/sdlc.py:7236:    return text.replace("{{notes}}", notes).rstrip("\r\n") + "\n"
    scripts/sdlc.py:8003:    pattern = cfg["release"]["tag"].replace("{version}", "*")
    scripts/closing.py:851:    plan = {"command": re.sub(r"^!\s*", "", command.replace("{id}", number)), "runs": False}

### Call 25

Command:
    grep -n '{worktree}\|shlex' scripts/sdlc.py plugins/factory/scripts/factory.py | head; grep -n "^import\|^from" scripts/sdlc.py | head -30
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

### Call 26

Command:
    sed -n 14,75p tests/test_findings.py; grep -n "def checkout_of" -A15 scripts/sdlc.py
Exit: 0
Output:
    # 001 — Reopen drafts
    """


    907:def checkout_of(folder: Path) -> Path:
    908-    """The checkout a change folder `<checkout>/<WORK or HISTORY_WORK>/NNN-slug` sits in, read from
    909-    its path alone, so it holds outside git too, and for a path history or a transcript holds."""
    910-    parent = folder.parent
    911-    if parent.name == Path(WORK).name and parent.parent.name == Path(WORK).parent.name:
    912-        return parent.parent.parent
    913-    return parent.parent
    914-
    915-
    916-def _number(name: str) -> int:
    917-    m = DIR_RE.match(name)
    918-    return int(m.group(1)) if m else -1
    919-
    920-
    921-def names_change(name: str, ident: str) -> bool:
    922-    """Whether `ident`, as a human types it, names the change folder or branch `name`: `42`,

### Call 27

Command:
    sed -n 252,262p tests/test_findings.py; grep -n "def test_preflight_carries_the_findings_part" -A8 tests/test_findings.py; grep -n "def cmd_status\|def cmd_ship" scripts/sdlc.py
Exit: 0
Output:
        sdlc.cmd_preflight(root, "001")
        out = json.loads(capsys.readouterr().out)
        assert [e["id"] for e in out["findings"]["entries"]] == ["F1", "F2", "F3", "F4"]


    def test_check_reports_a_malformed_file_but_not_an_open_finding(change) -> None:
        root, folder = change
        _write(folder, FINDINGS.replace("Disposition: fixed", "Disposition: open"))
    252:def test_preflight_carries_the_findings_part(change, capsys) -> None:
    253-    root, folder = change
    254-    _write(folder, FINDINGS)
    255-    sdlc.cmd_preflight(root, "001")
    256-    out = json.loads(capsys.readouterr().out)
    257-    assert [e["id"] for e in out["findings"]["entries"]] == ["F1", "F2", "F3", "F4"]
    258-
    259-
    260-def test_check_reports_a_malformed_file_but_not_an_open_finding(change) -> None:
    4676:def cmd_ship(
    9644:def cmd_ship_question(root: Path, ident: str, context: bool, nits: bool,
    9722:def cmd_ship_preview(root: Path, ident: str, changed: list[str] | None = None) -> int:

### Call 28

Command:
    sed -n 4676,4700p scripts/sdlc.py; grep -n "^def cmd_status\|^def cmd_config\|def cli_status" -A3 scripts/sdlc.py | head -20
Exit: 0
Output:
        what its `entries.md` holds (`register_plan()`), so ship refuses an uncommitted edit to it and
        says what close will do. Runs after ship's WAIT; every refusal comes before the first write,
        and a rerun is harmless. Never commits. After a yes to `Fix …, then commit`, `fixed` names the
        findings the yes approved fixing and `through` the highest id the question was asked over: it
        refuses unless each of them reads `fixed` and the rerun review raised nothing new, so a
        surprise asks again. A factory run's ledger lands with no line open: `confirmed` names the
        defaults the yes confirmed as shown, which it ticks as the landing does (`_tick_confirmed()`),
        and it refuses while any other default or blocking line is open (254)."""
        path = _one_change(root, ident)
        if path is None:
            return 1
    689:def cmd_config(root: Path) -> int:
    690-    """The resolved settings as JSON, for every skill's Step 0. Writes nothing; exit 1 only when
    691-    `.sdlc/config.toml` exists and won't parse, because then nothing it says can be trusted."""
    692-    cfg, warnings, parsed = load_config(root)
    --
    12476:def cli_status(root: Path, home: Path, args) -> int:
    12477-    a = analyze(root)
    12478-    if getattr(args, "json", False):
    12479-        # The factory's autopilot reads its candidates here (216 R10): `next_up()`'s items, in

### Call 29

Command:
    grep -n "^def main" -A12 scripts/sdlc.py; grep -rn "sdlc.main(\[\"status" tests | head -3
Exit: 0
Output:
    844-        return _MAIN_ROOTS[key]
    845-    out = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    846-    if not out:
    847-        return root
    848-    _MAIN_ROOTS[key] = Path(out).parent
    849-    return _MAIN_ROOTS[key]
    --
    12622:def main() -> int:
    12623-    _utf8_streams()
    12624-    ap = _parser(
    12625-        "Track the change artifacts under .sdlc/work/ (see the repo's process doc).", False
    12626-    )
    12627-    # Before parsing: the change's own script may take a flag this copy doesn't know.
    12628-    if len(sys.argv) > 1 and sys.argv[1] in OWN_SCRIPT_CMDS and (own := _own_script(repo_root())):
    12629-        code = _run_own(own, sys.argv[1:])
    12630-        if code is not None:
    12631-            return code
    12632-    args = ap.parse_args()
    12633-    root = repo_root()
    12634-    # State, the lock and the worktree list belong to the main checkout; change folders are found

### Call 30

Command:
    awk 'NR>=12540 && NR<=12600 && /^def /{print NR": "$0}' scripts/sdlc.py; grep -n 'a\["cases_nudge"\]' scripts/sdlc.py
Exit: 0
Output:
    12593:    a["cases_nudge"] = cases_nudge(_cases_report(home, None))

### Call 31

Command:
    awk 'NR>=12400 && NR<=12593 && /^def /{print NR": "$0}' scripts/sdlc.py
Exit: 0
Output:
    12476: def cli_status(root: Path, home: Path, args) -> int:

### Call 32

Command:
    uv run --group dev pytest -q tests/test_host_cases.py 2>&1 | grep -E "^(FAILED|ERROR|[0-9]+ )" | head -40
Exit: 0
Output:
    FAILED tests/test_host_cases.py::test_the_plugins_own_repo_keeps_its_suite - ...
    FAILED tests/test_host_cases.py::test_a_half_set_table_runs_nothing - Attribu...
    FAILED tests/test_host_cases.py::test_the_scope_runs_from_the_checkout_on_the_merge_base
    FAILED tests/test_host_cases.py::test_without_a_change_the_scope_never_runs
    FAILED tests/test_host_cases.py::test_a_scope_that_fails_is_unread_never_empty[a case not an object]
    FAILED tests/test_host_cases.py::test_a_scope_that_fails_is_unread_never_empty[a case with no name]
    FAILED tests/test_host_cases.py::test_a_scope_that_fails_is_unread_never_empty[cap a string]
    FAILED tests/test_host_cases.py::test_a_scope_that_fails_is_unread_never_empty[cases not a list]
    FAILED tests/test_host_cases.py::test_a_scope_that_fails_is_unread_never_empty[exit]
    FAILED tests/test_host_cases.py::test_a_scope_that_fails_is_unread_never_empty[negative cap]
    FAILED tests/test_host_cases.py::test_a_scope_that_fails_is_unread_never_empty[no cap]
    FAILED tests/test_host_cases.py::test_a_scope_that_fails_is_unread_never_empty[not an object]
    FAILED tests/test_host_cases.py::test_a_scope_that_fails_is_unread_never_empty[not json]
    FAILED tests/test_host_cases.py::test_a_scope_that_fails_is_unread_never_empty[oserror]
    FAILED tests/test_host_cases.py::test_a_scope_that_fails_is_unread_never_empty[timeout]
    FAILED tests/test_host_cases.py::test_preflight_carries_the_hosts_cap - KeyEr...
    FAILED tests/test_host_cases.py::test_ship_refuses_a_host_change_whose_note_says_nothing_of_its_cases[named]
    FAILED tests/test_host_cases.py::test_ship_refuses_a_host_change_whose_note_says_nothing_of_its_cases[unread]
    FAILED tests/test_host_cases.py::test_an_empty_host_scope_gets_no_branch - Ke...
    20 failed, 3 passed in 13.37s

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    old1 = '''    report = _cases_report(root, path)
        if report["available"]:
            report["claude"] = _claude_version()'''
    new1 = '''    report = _cases_report(root, path)
        if report["available"] and report.get("source") != "host":
            report["claude"] = _claude_version()'''
    old2 = '''    cases = _cases_report(home, None)
        if cases["available"]:
            report["cases"] = {"last_full": cases["last_full"], "claude": _claude_version(),
                               "full_history": cases["full_history"]}  # fmt: skip
    '''
    new2 = '''    if (cases := _release_cases(home)) is not None:
            report["cases"] = cases
    '''
    old3 = '''    "cases.md": lambda parts, path: bool(
            parts["cases"].get("available") and parts["cases"].get("scope")
        ),'''
    new3 = '''    "cases.md": lambda parts, path: bool(
            parts["cases"].get("available")
            and (parts["cases"].get("scope") or parts["cases"].get("unread"))
        ),'''
    old4 = '''    # Nor, in this plugin's repo, does a diff reaching a skill with cases land with them silently
        # unrun.
        if _cases_report(root, path).get("scope") and found["cases"] is None:'''
    new4 = '''    # Nor does a diff reaching a skill with cases land with them silently unrun, in this plugin's
        # repo or in a host with `[cases]`, whose scope that failed to read counts as one (313 R10).
        cases = _cases_report(root, path)
        if (cases.get("scope") or cases.get("unread")) and found["cases"] is None:'''
    for o, n in ((old1, new1), (old2, new2), (old3, new3), (old4, new4)):
        assert s.count(o) == 1, o[:60]
        s = s.replace(o, n)
    p.write_text(s)
    EOF
    grep -n "def cmd_release" scripts/sdlc.py
Exit: 0
Output:
    7426:def cmd_release(

### Call 34

Command:
    grep -n "313 R10" -A10 scripts/sdlc.py; sed -n 7415,7426p scripts/sdlc.py
Exit: 0
Output:
    4864-        print(
    4865-            f"⚠  {path.name} touches a skill with cases, and its {FINDINGS} doesn't say whether "
    4866-            "they ran: add `Skill evals: ran, <score>`, or `Skill evals: skipped, <why>`, to its "
    4867-            "note and re-run. Not stamping.",
    4868-            file=sys.stderr,
    4869-        )
    4870-        return 1
    4871-


    @command(
        "unreleased",
        "the changes landed since the last release tag, as JSON; writes nothing",
        arg("--metrics", action="store_true", help=METRICS_HELP),
    )
    def cli_unreleased(root: Path, home: Path, args) -> int:
        return cmd_unreleased(root, args.metrics)


    def cmd_release(

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    old = '''        print(
                f"⚠  {path.name} touches a skill with cases, and its {FINDINGS} doesn't say whether "
                "they ran: add'''
    new = '''        what = (f"its [cases] scope didn't read ({cases['unread']})" if cases.get("unread")
                    else "touches a skill with cases")  # fmt: skip
            print(
                f"⚠  {path.name} {what}, and its {FINDINGS} doesn't say whether "
                "they ran: add'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''def cmd_release(
    '''
    new = '''def _release_cases(home: Path) -> dict | None:
        """What release's question says of this plugin's own skills' cases: the last full run, the
        Claude Code version now, and every full run. Advice, never a refusal; None in a host, whose
        `[cases]` keeps no full runs (313 R7)."""
        cases = _cases_report(home, None)
        if not cases["available"] or cases.get("source") == "host":
            return None
        return {"last_full": cases["last_full"], "claude": _claude_version(),
                "full_history": cases["full_history"]}  # fmt: skip


    def cmd_release(
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_host_cases.py 2>&1 | grep -E "^(FAILED|ERROR|E  |[0-9]+ )" | head -40
Exit: 0
Output:
    E       assert ('001-reopen-drafts' in "⚠  001-reopen-drafts's findings.md doesn't say whether Docs review ran, and it applies: add `Docs review: ran`, or `Docs review: skipped, <why>`, to its note and re-run. Not stamping.\n" and 'Skill ev
    E       assert ('001-reopen-drafts' in "⚠  001-reopen-drafts's findings.md doesn't say whether Docs review ran, and it applies: add `Docs review: ran`, or `Docs review: skipped, <why>`, to its note and re-run. Not stamping.\n" and 'Skill ev
    E       AssertionError: assert 1 == 0
    E        +  where 1 = <function cmd_ship at 0x10af79080>(PosixPath('<tmp>/pytest-of-<user>/pytest-3517/test_an_empty_host_scope_gets_0/repo/.claude/worktrees/001-reopen-drafts'), '001')
    E        +    where <function cmd_ship at 0x10af79080> = sdlc.cmd_ship
    E        +    and   PosixPath('<tmp>/pytest-of-<user>/pytest-3517/test_an_empty_host_scope_gets_0/repo/.claude/worktrees/001-reopen-drafts') = Host(root=PosixPath('/private/var/folders/7
    FAILED tests/test_host_cases.py::test_ship_refuses_a_host_change_whose_note_says_nothing_of_its_cases[named]
    FAILED tests/test_host_cases.py::test_ship_refuses_a_host_change_whose_note_says_nothing_of_its_cases[unread]
    FAILED tests/test_host_cases.py::test_an_empty_host_scope_gets_no_branch - As...
    3 failed, 20 passed in 26.15s

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_host_cases.py")
    s = p.read_text()
    s = s.replace('FINDINGS = "# Findings\\n\\n> Nothing to fix.\\n"',
     'FINDINGS = "# Findings\\n\\n> Nothing to fix.\\n> Docs review: skipped, no docs here\\n"')
    s = s.replace('    note = "# Findings\\n\\n> Nothing to fix.\\n> Skill evals: skipped, declined\\n"\n    (h.folder / "findings.md").write_text(note, encoding="utf-8")',
     '    note = FINDINGS + "> Skill evals: skipped, declined\\n"\n    (h.folder / "findings.md").write_text(note, encoding="utf-8")')
    p.write_text(s)
    EOF
    grep -n "^FINDINGS\|note = FINDINGS" tests/test_host_cases.py; uv run --group dev pytest -q tests/test_host_cases.py 2>&1 | grep -E "^(FAILED|ERROR|E  |[0-9]+ )" | head -20
Exit: 0
Output:
    297:FINDINGS = "# Findings\n\n> Nothing to fix.\n> Docs review: skipped, no docs here\n"
    313:    note = FINDINGS + "> Skill evals: skipped, declined\n"
    23 passed in 23.01s

### Call 37

Command:
    cat >> tests/test_host_cases.py <<'EOF'


    # ---------------------------------------------------------------- R11 to R15: run-cases


    def _run(h: Host, capsys, monkeypatch, said: str = "", code: int = 0) -> tuple[int, dict]:
        monkeypatch.setenv("FAKE_RUN", said)
        monkeypatch.setenv("FAKE_RUN_EXIT", str(code))
        got = sdlc.cmd_run_cases(h.tree, "001")
        return got, _json(capsys)


    def test_a_host_run_gets_its_base_and_a_fresh_folder_with_its_scope(
        tmp_path, monkeypatch, capsys
    ) -> None:
        """R11: `scope` runs again, then `scope.json` is written into a fresh folder, then `run` runs
        from the checkout with `{base}` the merge base and `{out}` that folder's absolute path."""
        h = _host(tmp_path, monkeypatch)
        note = "Skill evals: ran, 2 of 2; environment: none-here"
        code, out = _run(h, capsys, monkeypatch, f"working\n{note}\n\n")
        base = sdlc.changed_paths(h.tree, "main")[0]
        run = h.root / out["run"]
        assert [c["kind"] for c in h.calls()] == ["scope", "run"]
        ran = h.calls("run")[0]
        assert ran["argv"] == [base, run.resolve().as_posix()] or ran["argv"] == [base, run.as_posix()]
        assert ran["cwd"] == h.tree.resolve().as_posix() and ran["scope_json"] is True
        record = json.loads((run / "scope.json").read_text(encoding="utf-8"))
        assert {k: record[k] for k in ("scope", "change", "cases", "source", "skills", "cap_usd")} == {
            "scope": "change", "change": "001-reopen-drafts",
            "cases": ["reopen-drafts", "keep-one-draft"], "source": "host", "skills": ["drafts"],
            "cap_usd": 2,
        }  # fmt: skip
        assert out["run"].startswith(".sdlc/reports/cases-")
        assert out["note"] == f"{note}; run: {out['run']}", "the run's folder appended"
        assert (code, out["passed"], out["environment"]) == (0, True, ["none-here"])


    @pytest.mark.parametrize("scope, said", [
        ({**SCOPE, "cases": []}, "no case covers the skills this diff touches"),
        (None, "the host's scope failed: exit 4"),
    ])  # fmt: skip
    def test_a_host_run_with_nothing_to_run_makes_no_folder(
        tmp_path, monkeypatch, capsys, scope, said
    ) -> None:
        """R11: an empty scope, or one unread, is a skip with why, with no folder and no `run`."""
        h = _host(tmp_path, monkeypatch)
        if scope is None:
            monkeypatch.setenv("FAKE_SCOPE_EXIT", "4")
        else:
            monkeypatch.setenv("FAKE_SCOPE", json.dumps(scope))
        code, out = _run(h, capsys, monkeypatch, "Skill evals: ran, 1 of 1\n")
        assert code == 0 and out["skipped"].startswith(said) and "run" not in out
        assert not (h.root / sdlc.REPORTS).exists() and h.calls("run") == []


    ROWS = [
        # run's exit, its last line, then run-cases' exit and what it says
        (0, "Skill evals: ran, 2 of 2", 0, {"passed": True, "failed": []}),
        (0, "Skill evals: ran, 1 of 2; failed: reopen-drafts", 1,
         {"passed": False, "failed": ["reopen-drafts"]}),
        (1, "Skill evals: ran, 1 of 2; failed: reopen-drafts; passed on rerun: keep-one-draft", 1,
         {"passed": False, "failed": ["reopen-drafts"], "passed_on_rerun": ["keep-one-draft"]}),
        (1, "Skill evals: ran, 1 of 2; environment: keep-one-draft", 1,
         {"passed": False, "failed": [], "inconclusive": True, "environment": ["keep-one-draft"]}),
        (2, "Skill evals: ran, 2 of 2", 0,
         {"skipped": "the host's run refused {out}: it was reused"}),
        (3, "Skill evals: ran, 2 of 2", 0, {"skipped": "the host's run exited 3"}),
        (0, "all good", 0,
         {"skipped": "the host's run printed no Skill evals note (exit 0): all good"}),
        (0, "", 0, {"skipped": "the host's run printed no Skill evals note (exit 0): "}),
        (0, "Skill evals: skipped, no budget left", 0, {"skipped": "no budget left"}),
    ]  # fmt: skip


    @pytest.mark.parametrize("ran, last, code, says", ROWS)
    def test_a_host_runs_exit_and_note_are_read_as_the_table_says(
        tmp_path, monkeypatch, capsys, ran, last, code, says
    ) -> None:
        """R12, R13: only the last non-empty line counts, and only a `Skill evals:` note; the exit
        makes a verdict stricter, never a pass of its own."""
        h = _host(tmp_path, monkeypatch)
        got, out = _run(h, capsys, monkeypatch, f"Skill evals: ran, 2 of 2\n{last}\n", ran)
        assert got == code, out
        for key, value in says.items():
            assert out[key] == value if key != "skipped" else out[key].startswith(value), (key, out)
        if "skipped" not in says:
            assert out["note"].startswith(last) and out["note"].endswith(f"; run: {out['run']}")
            assert out.get("inconclusive", False) is says.get("inconclusive", False)
            for key in ("failed", "environment", "passed_on_rerun", "note", "run"):
                assert key in out, key


    def test_a_hosts_note_naming_its_run_keeps_it(tmp_path, monkeypatch, capsys) -> None:
        """R12: a note with its own `run:` part is taken as it is."""
        h = _host(tmp_path, monkeypatch)
        note = "Skill evals: ran, 2 of 2; run: elsewhere/run-7"
        code, out = _run(h, capsys, monkeypatch, note + "\n")
        assert (code, out["note"]) == (0, note)


    def test_full_in_a_host_runs_nothing(tmp_path, monkeypatch, capsys) -> None:
        """R14: `run-cases --full` has no meaning for a host's diff-scoped suite."""
        h = _host(tmp_path, monkeypatch)
        assert sdlc.cmd_run_cases(h.tree, None) == 0
        assert _json(capsys) == {"skipped": "a host's [cases] runs a change's scope only"}
        assert h.calls() == []


    def test_only_run_cases_starts_a_hosts_run(tmp_path, monkeypatch, capsys) -> None:
        """R15: `preflight`, `status`, `config` and `ship` may run `scope`, never `run`; `cases` and
        `run-cases` stay out of the read-only list."""
        h = _host(tmp_path, monkeypatch)
        (h.folder / "findings.md").write_text(FINDINGS + "> Skill evals: skipped, x\n", "utf-8")
        sdlc.cmd_preflight(h.tree, "001")
        sdlc.cli_status(h.tree, h.root, types.SimpleNamespace(json=True))
        sdlc.cmd_config(h.tree)
        sdlc.cmd_ship(h.tree, "001")
        capsys.readouterr()
        assert {c["kind"] for c in h.calls()} == {"scope"}
        assert not {"cases", "run-cases"} & set(sdlc.READ_ONLY)


    def test_the_notes_lists_are_read_as_the_factory_reads_them(tmp_path) -> None:
        """R12: `cases_note_lists()` is the factory's `read_cases_note()` parse, line for line."""
        fspec = importlib.util.spec_from_file_location(
            "factory_host_cases", ROOT / "plugins" / "factory" / "scripts" / "factory.py"
        )
        factory = importlib.util.module_from_spec(fspec)
        fspec.loader.exec_module(factory)
        lines = [
            "Skill evals: ran, 1 of 4; failed: a, b; environment: c; passed on rerun: d; run: r/1",
            "Skill evals: ran, 2 of 2",
            "> Skill evals: ran, 0 of 1; failed: a",
            "Skill evals: skipped, no claude on PATH",
            "Skill evals: skipped",
            "Skill evals: ran, 1 of 1; elsewhere: x; run: ",
            "not a note",
        ]
        for line in lines:
            (tmp_path / "findings.md").write_text(f"# Findings\n\n{line}\n", encoding="utf-8")
            assert sdlc.cases_note_lists(line) == factory.read_cases_note(tmp_path), line
    EOF
    uv run --group dev pytest -q tests/test_host_cases.py 2>&1 | grep -E "^(FAILED|ERROR|[0-9]+ )" | head -30
Exit: 0
Output:
    FAILED tests/test_host_cases.py::test_a_host_run_gets_its_base_and_a_fresh_folder_with_its_scope
    FAILED tests/test_host_cases.py::test_a_host_run_with_nothing_to_run_makes_no_folder[None-the host's scope failed: exit 4]
    FAILED tests/test_host_cases.py::test_a_host_runs_exit_and_note_are_read_as_the_table_says[0-Skill evals: ran, 2 of 2-0-says0]
    FAILED tests/test_host_cases.py::test_a_host_runs_exit_and_note_are_read_as_the_table_says[0-Skill evals: ran, 1 of 2; failed: reopen-drafts-1-says1]
    FAILED tests/test_host_cases.py::test_a_host_runs_exit_and_note_are_read_as_the_table_says[1-Skill evals: ran, 1 of 2; failed: reopen-drafts; passed on rerun: keep-one-draft-1-says2]
    FAILED tests/test_host_cases.py::test_a_host_runs_exit_and_note_are_read_as_the_table_says[1-Skill evals: ran, 1 of 2; environment: keep-one-draft-1-says3]
    FAILED tests/test_host_cases.py::test_a_host_runs_exit_and_note_are_read_as_the_table_says[2-Skill evals: ran, 2 of 2-0-says4]
    FAILED tests/test_host_cases.py::test_a_host_runs_exit_and_note_are_read_as_the_table_says[3-Skill evals: ran, 2 of 2-0-says5]
    FAILED tests/test_host_cases.py::test_a_host_runs_exit_and_note_are_read_as_the_table_says[0-all good-0-says6]
    FAILED tests/test_host_cases.py::test_a_host_runs_exit_and_note_are_read_as_the_table_says[0--0-says7]
    FAILED tests/test_host_cases.py::test_a_host_runs_exit_and_note_are_read_as_the_table_says[0-Skill evals: skipped, no budget left-0-says8]
    FAILED tests/test_host_cases.py::test_a_hosts_note_naming_its_run_keeps_it - ...
    FAILED tests/test_host_cases.py::test_full_in_a_host_runs_nothing - KeyError:...
    FAILED tests/test_host_cases.py::test_the_notes_lists_are_read_as_the_factory_reads_them
    14 failed, 25 passed in 61.10s (0:01:01)

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_host_cases.py")
    s = p.read_text()
    old = '''    (0, "", 0, {"skipped": "the host's run printed no Skill evals note (exit 0): "}),'''
    new = '''    (0, "", 0, {"skipped": "the host's run printed no Skill evals note (exit 0): nothing"}),'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''    got, out = _run(h, capsys, monkeypatch, f"Skill evals: ran, 2 of 2\\n{last}\\n", ran)'''
    new = '''    said = f"Skill evals: ran, 2 of 2\\n{last}\\n" if last else "\\n\\n"
        got, out = _run(h, capsys, monkeypatch, said, ran)'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 39

Command:
    uv run --group dev pytest -q -n 8 tests/test_host_cases.py 2>&1 | grep -E "^(FAILED|ERROR|E  |[0-9]+ )" | head -30
Exit: 0
Output:
    39 passed in 9.59s

### Call 40

Command:
    uv run --group dev pytest -q -n 8 tests/test_evals.py tests/test_findings.py tests/test_factory_depth.py 2>&1 | grep -E "^(FAILED|ERROR|E  |[0-9]+ )" | head -30
Exit: 0
Output:
    183 passed in 80.44s (0:01:20)

### Call 41

Command:
    sed -n 522,580p tests/test_land.py; sed -n 700,740p tests/test_land.py; grep -n "^def _ready\|^def _repo\|^def _folder\|^def _run\b\|^needs_uv\|^def _entry" tests/test_land.py
Exit: 0
Output:
            "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as "
            "shown, or the one you give, "
            "committed, stacked in this order on main, gated once at the tip (a red tip bisected, "
            "the change at fault left out with why and the rest landed; a conflict resolved by one "
            "landing agent and reviewed again), brought up to date as often as main moves while "
            "landing, up to 3 times (a move that touches only the register rebased as each "
            "change closes, never gated or reviewed again), and closed in order, pushed as git.push "
            "says? "
            "(yes / yes, with a change / leave one out / no)"
        )
        moving = factory.landing.land_question([_entry("001-a")], "main", 5)
        assert "as often as main moves while landing, up to 5 times" in moving, "the base's land.moves"
        check = {"name": "x", "command": "true"}
        cases = {"scope": ["ship-basic"], "cap_usd": 5}
    41:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    58:def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    176:def _repo(tmp_path: Path) -> Path:
    187:def _ready(
    449:def _folder(tree: Path) -> Path:
    718:def _entry(name: str, **parts) -> dict:

### Call 42

Command:
    grep -n '"preflight"' plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py | head; sed -n 176,200p tests/test_land.py
Exit: 0
Output:
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        return root


    def _ready(
        root: Path, slug: str, first_line: str, impact: str = "minor", reviewed: bool = True
    ) -> Path:
        """A change made by `sdlc.py new`, built (its README's first line), at `stage: test` with the
        approver's READY and its proposed impact, as a factory run leaves one: with `reviewed`, one
        build round, snapshotted, that every reviewer at the full depth passed."""
        code, _, said = factory._sdlc(["new", slug, "--tier", "1", "--worktree"], root)
        assert code == 0, said
        tree = next(p for p in (root / ".claude" / "worktrees").iterdir() if p.name.endswith(slug))
        folder = tree / ".sdlc" / "work" / tree.name
        intent = folder / "intent.md"
        intent.write_text(
            intent.read_text(encoding="utf-8").replace("stage: plan", "stage: test"), encoding="utf-8"
        )

### Call 43

Command:
    sed -n 2475,2490p tests/test_land.py && cat >> tests/test_land.py <<'EOF'


    # ---------------------------------------------------------------- 313: a host's own skills' cases


    def _with_parts(monkeypatch, parts: dict[str, dict]) -> None:
        """`sdlc.py` as it is, but for `preflight`'s cases part, given per change by its slug: a host's
        `[cases]` whose `scope` printed a cap, or failed to read."""
        real = factory._sdlc

        def fake(args: list[str], cwd: Path, **kw):
            code, data, out = real(args, cwd, **kw)
            if args[0] == "preflight" and data is not None:
                data["cases"] = next(p for slug, p in parts.items() if args[1].endswith(slug))
            return code, data, out

        monkeypatch.setattr(factory, "_sdlc", fake)


    @needs_uv
    def test_a_hosts_cases_show_its_cap_and_an_unread_scope_is_due(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """313 R16: a host's change shows the cap its `scope` printed, never the plugin's $5; one
        whose `scope` failed to read is due its cases step, a signal, and never lands by `auto`."""
        root = _repo(tmp_path)
        capped = _ready(root, "capped", "capped's one")
        unread = _ready(root, "unread", "unread's one")
        _with_parts(monkeypatch, {
            "capped": {"available": True, "source": "host", "skills": ["drafts"],
                       "scope": ["reopen-drafts"], "cases": {}, "cap_usd": 2},
            "unread": {"available": True, "source": "host", "scope": [], "unread": "exit 1"},
        })  # fmt: skip
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        by = {c["change"]: c for c in batch["batch"]}
        assert by[capped.name]["cases"]["cap_usd"] == 2
        assert "Skills' cases (at most $2): reopen-drafts" in batch["shown"]
        assert by[unread.name]["cases"]["unread"] == "exit 1"
        assert "skills' cases' scope unread: exit 1" in by[unread.name]["signals"]
        assert "(at most $7)" in batch["question"], "$2, and the plugin's $5 for a scope unread"
        assert factory.landing._land_readiness(unread, _folder(unread), "person")["before"] == [
            "cases"
        ]
        code, out = _run(capsys, factory.landing.cmd_land, unread, "002", "auto")
        assert code == 1 and "the gate is the person's" in out["refusals"][0], out


    def test_the_questions_ceiling_sums_each_changes_cap() -> None:
        """313 R16: two changes capped at $2 and $3 are at most $5 between them."""
        asked = factory.landing.land_question(
            [_entry("001-a", cases={"scope": ["a"], "cap_usd": 2}),
             _entry("002-b", cases={"scope": ["b"], "cap_usd": 3})], "main",
        )  # fmt: skip
        assert "its skills' cases run as shown (at most $5)" in asked


    def test_a_hosts_run_record_without_verdicts_lists_the_notes_failures(tmp_path: Path) -> None:
        """313 R17: a host run's `scope.json` holds no verdicts: its failed cases are the note's,
        with no graders, never an exception."""
        run = tmp_path / ".sdlc" / "reports" / "cases-2026-12-08-1"
        run.mkdir(parents=True)
        record = {"scope": "change", "source": "host", "cases": ["reopen-drafts"], "cap_usd": 2}
        (run / "scope.json").write_text(json.dumps(record), encoding="utf-8")
        note = {"failed": ["reopen-drafts"], "run": ".sdlc/reports/cases-2026-12-08-1"}
        assert factory.landing._case_failures(tmp_path, note) == [
            {"case": "reopen-drafts", "graders": []}
        ]
    EOF
    uv run --group dev pytest -q -n 4 tests/test_land.py -k "hosts_cases or ceiling_sums or without_verdicts" 2>&1 | grep -E "^(FAILED|ERROR|E  |[0-9]+ )" | head -20
Exit: 0
Output:
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out

        other = _ready(root, "skipping", "skipping's one")
        skipped = _folder(other)
        assert factory.landing._land_readiness(other, skipped, "person")["before"] == ["cases"]
        factory._note_line(skipped, factory.CASES_RE, "Skill evals: skipped, declined at landing")
        assert factory.landing._land_readiness(other, skipped, "person")["before"] == []
        signals, _ = factory.landing.land_signals(skipped, other, "READY", cfg)
        assert "skills' cases skipped: declined at landing" in signals
        # With no readable record, the note alone still names the failed case.
        factory._note_line(
            skipped,
            factory.CASES_RE,
            "Skill evals: ran, 1 of 2; failed: ship-basic; run: .sdlc/reports/gone",
    E       assert "its skills' cases run as shown (at most $5)" in "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as shown, or the one you give, it...ated or reviewed again), and closed in order, pushed as
    E       assert 5 == 2
    FAILED tests/test_land.py::test_the_questions_ceiling_sums_each_changes_cap
    FAILED tests/test_land.py::test_a_hosts_cases_show_its_cap_and_an_unread_scope_is_due
    2 failed, 1 passed in 8.78s

### Call 44

Command:
    sed -n 640,700p plugins/factory/scripts/landing.py; grep -n "scope = (pre.get(\"cases\")\|_cases_part(\|get(\"cases\")" plugins/factory/scripts/*.py
Exit: 0
Output:
    def _cases_shown(cases: dict) -> list[str]:
        """The lines under a change's cases that its yes accepts: each failed case with its failing
        graders and where its traces are, the cases the sandbox spoiled, and a skip with why."""
        lines = []
        where = f", trace in {cases['run']}/traces" if cases.get("run") else ""
        for f in cases.get("failed") or []:
            graders = f" ({', '.join(f['graders'])})" if f["graders"] else ""
            lines.append(f"  - failed: {f['case']}{graders}{where}")
        if cases.get("environment"):
            lines.append(f"  - hit the environment: {', '.join(cases['environment'])}")
        if cases.get("skipped"):
            lines.append(f"  - skipped: {cases['skipped']}")
        return lines

    plugins/factory/scripts/landing.py:540:    scope = (pre.get("cases") or {}).get("scope") or []
    plugins/factory/scripts/landing.py:564:        "cases": _cases_part(root or folder.parents[2], folder, scope) if scope else {},
    plugins/factory/scripts/landing.py:578:def _cases_part(root: Path, folder: Path, scope: list[str]) -> dict:
    plugins/factory/scripts/landing.py:859:    if n := len((pre.get("cases") or {}).get("scope") or []):
    plugins/factory/scripts/landing.py:1635:        if (pre.get("cases") or {}).get("scope") and not _note_says(folder, factory.CASES_RE):

### Call 45

Command:
    grep -n "cases" plugins/factory/scripts/autopilot.py | head
Exit: 0
Output:
    840:    `read_only_command()` refuses. Skills' cases, and what `land-check`
    1259:    `land-check` (a change it excludes, or one with skills' cases in scope or a person's step,
    1291:        if any(k == "cases" for k, _ in pairs):
    1292:            held[entry["change"]] = "skills' cases are in its scope: they never run unattended"

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    reps = [
    ('''    scope = (pre.get("cases") or {}).get("scope") or []
        found = nit_findings''',
    '''    found = nit_findings'''),
    ('''        "cases": _cases_part(root or folder.parents[2], folder, scope) if scope else {},''',
    '''        "cases": _cases_part(root or folder.parents[2], folder, pre["cases"])
            if _cases_due(pre) else {},'''),
    ('''def _cases_part(root: Path, folder: Path, scope: list[str]) -> dict:
        """A change's skills' cases as the landing shows them: the `scope` and `cap_usd`, whether its
        note says anything yet (`noted`), and from it the cases that `failed` (each with its failing
        graders), hit the `environment`, or why they were `skipped`, and the `run`."""
        note = factory.read_cases_note(folder)
        return {
            "scope": scope, "cap_usd": factory.CASE_CAP_USD, "noted": note is not None,
            "failed": _case_failures(root, note) if note else [],
            "environment": note["environment"] if note else [],
            "skipped": note["skipped"] if note else None, "run": note["run"] if note else None,
        }  # fmt: skip''',
    '''def _cases_due(pre: dict) -> bool:
        """Whether a change's skills' cases are due at the landing, from `preflight`'s cases part:
        a scope that names a case, or a host's `[cases]` scope that failed to read (313 R16)."""
        cases = pre.get("cases") or {}
        return bool(cases.get("scope") or cases.get("unread"))


    def _cases_part(root: Path, folder: Path, cases: dict) -> dict:
        """A change's skills' cases as the landing shows them: the `scope` and `cap_usd` from
        `preflight`'s cases part (a host's own cap, else the plugin's, 313 R16), a host's scope that
        failed to read (`unread`), whether its note says anything yet (`noted`), and from it the cases
        that `failed` (each with its failing graders), hit the `environment`, or why they were
        `skipped`, and the `run`."""
        note = factory.read_cases_note(folder)
        cap = cases.get("cap_usd")
        if isinstance(cap, bool) or not isinstance(cap, int | float):
            cap = factory.CASE_CAP_USD
        return {
            "scope": cases.get("scope") or [], "cap_usd": cap, "noted": note is not None,
            **({"unread": cases["unread"]} if cases.get("unread") else {}),
            "failed": _case_failures(root, note) if note else [],
            "environment": note["environment"] if note else [],
            "skipped": note["skipped"] if note else None, "run": note["run"] if note else None,
        }  # fmt: skip


    def _usd(amount: float) -> str:
        """A cap as the question shows it: `5`, `2.5`."""
        return f"{amount:g}"'''),
    ('''            lines.append(f"  Skills' cases (at most ${c['cases']['cap_usd']}): {scope}")''',
    '''            lines.append(f"  Skills' cases (at most ${_usd(c['cases']['cap_usd'])}): {scope}")'''),
    ('''    where = f", trace in {cases['run']}/traces" if cases.get("run") else ""
        for f in''',
    '''    where = f", trace in {cases['run']}/traces" if cases.get("run") else ""
        if cases.get("unread"):
            lines.append(f"  - scope unread: {cases['unread']}")
        for f in'''),
    ('''    if n := len((pre.get("cases") or {}).get("scope") or []):
            add("cases", f"skills' cases in scope: {n}", *_cases_signals(parts["cases"]))''',
    '''    if _cases_due(pre):
            n = len(pre["cases"].get("scope") or [])
            said = (f"skills' cases' scope unread: {pre['cases']['unread']}"
                    if pre["cases"].get("unread") else f"skills' cases in scope: {n}")  # fmt: skip
            add("cases", said, *_cases_signals(parts["cases"]))'''),
    ('''    with_cases = sum(1 for c in batch if c["cases"])''',
    '''    ceiling = sum(c["cases"]["cap_usd"] for c in batch if c["cases"])'''),
    ('''    if with_cases:
            parts.append(
                f"its skills' cases run as shown (at most ${factory.CASE_CAP_USD * with_cases})"
            )''',
    '''    if any(c["cases"] for c in batch):
            parts.append(f"its skills' cases run as shown (at most ${_usd(ceiling)})")'''),
    ('''        if (pre.get("cases") or {}).get("scope") and not _note_says(folder, factory.CASES_RE):''',
    '''        if _cases_due(pre) and not _note_says(folder, factory.CASES_RE):'''),
    ]
    for o, n in reps:
        assert s.count(o) == 1, o[:70]
        s = s.replace(o, n)
    p.write_text(s)
    EOF
    grep -n "the cases' total ceiling, the cap per change" -A2 plugins/factory/scripts/landing.py
Exit: 0
Output:
    920:    only when some change in the batch has one, and the cases' total ceiling, the cap per change
    921-    with any; what the train does (stacked in this order, gated once at the
    922-    tip, a red tip bisected and the change at fault left out, a conflict resolved by one landing

### Call 47

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    o = '''and the cases' total ceiling, the cap per change
        with any;'''
    n = '''and the cases' total ceiling, the sum of each
        change's own cap (313 R16);'''
    assert s.count(o) == 1; s = s.replace(o, n); p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 8 tests/test_land.py 2>&1 | grep -E "^(FAILED|ERROR|E  |[0-9]+ )" | head -20
Exit: 0
Output:
    Command did not complete within its 120s timeout and was moved to the background (ID: bg6gnuhht). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-313-host-skill-cases/154f6d34-e4

### Call 48

Command:
    grep -n "^def _repo\|^def _surface" -A14 tests/test_surface.py | head -40; grep -n "prose_metrics" tests/*.py | head
Exit: 0
Output:
    72-
    73-def _close(root: Path, name: str, *trailers: str, impact: str = "patch") -> None:
    74-    nid, slug = name.split("-", 1)
    --
    101:def _surface(root: Path) -> dict:
    102-    """The surface as `retro()` computes it, without the rest of the retrospective."""
    103-    cfg = sdlc.load_config(root)[0]
    104-    since = sdlc.last_retrospective(root, cfg["git"]["base"])
    105-    changes = sdlc.closed_changes(root, since["sha"] if since else None, cfg["git"]["base"])
    106-    return sdlc.retro.surface(root, cfg, changes, since)
    107-
    108-
    109-def _item(surface: dict, kind: str, name: str) -> dict:
    110-    return next(i for i in surface["items"] if (i["kind"], i["name"]) == (kind, name))
    111-
    112-
    113-SKILLS = "Sdlc-Skill: sdlc:spec runs=1"
    114-TOOLS = "Sdlc-Tool: Bash:sdlc.py:ship calls=1 errors=0"
    115-
    tests/test_retro.py:175:    "prose_metrics", "_release_of", "_evidence", "_product", "COMPARED", "_stop_target",

### Call 49

Command:
    grep -n "^import pytest\|^def prose_metrics" tests/test_surface.py scripts/retro.py; sed -n 165,185p scripts/retro.py
Exit: 0
Output:
        docs = {}
        wanted = [(k, cfg["docs"][k]) for k in ("process", "policy", "review") if cfg["docs"][k]]
        for key, rel in [*wanted, *(("context", rel) for rel in cfg["docs"]["context"])]:
            found = sdlc.doc_path(home, key, rel)
            path = Path(found["path"]) if Path(found["path"]).is_absolute() else home / found["path"]
            if found["exists"] and found["path"] not in docs:
                size = path.stat().st_size
                docs[found["path"]] = {"bytes": size, "est_tokens": size // 4}
        script = sdlc.PLUGIN_DIR / "scripts" / "sdlc.py"
        return {
            "estimate": "est_tokens is bytes / 4",
            "skills": skills,
            "docs": docs,
            "sdlc_py_lines": len(script.read_text(encoding="utf-8").splitlines()),
        }


    def _release_of(home: Path, cfg: dict, sha: str) -> str | None:
        """The first release tag that holds a change's commit: when its users could have had it. None
        while no release does."""

### Call 50

Command:
    uv run --group dev pytest -q tests/test_surface.py -k "cases" 2>&1 | grep -E "^(FAILED|ERROR|E  |[0-9]+ )" | head -20
Exit: 0
Output:
    E       AssertionError: assert ({'sdlc.py:cas...py:run-cases'} <= {'archive.com...ld_when', ...}
    E
    E         Extra items in the left set:
    E         'sdlc.py:run-cases'
    E         'sdlc.py:cases') is True
    FAILED tests/test_surface.py::test_a_host_with_its_own_cases_lists_them[[cases]\nscope = "./cases scope {base}"\nrun = "./cases run {base} {out}"\n-True]
    1 failed, 3 passed, 23 deselected in 2.78s

### Call 51

Command:
    grep -E "^(FAILED|ERROR|E  |[0-9]+ )" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-313-host-skill-cases/154f6d34-e416-477f-b833-5be3c6b8a276/tasks/bg6gnuhht.output | head
Exit: 0
Output:
    169 passed in 137.58s (0:02:17)

### Call 52

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()
    reps = [
    ('''# Side files a host's session never reads: ship's branch for the skills' cases, which
    # `SHIP_BRANCHES` names only where the suite is (`_cases_report()`), this plugin's own repo.''',
    '''# Side files a host's session never reads: ship's branch for the skills' cases, which
    # `SHIP_BRANCHES` names only where a suite is (`_cases_report()`): this plugin's own repo, or a
    # host whose base branch sets `[cases]` (`sdlc.has_cases()`, 313 R18).'''),
    ('''    their branch applies, are its `branches`, and its commands are counted across them all. And
        the host docs the skills read on top. Tokens are an estimate, bytes / 4. In a host, the
        branches only this plugin's own repo reads (`OWN_REPO_BRANCHES`) are left out."""
        own = sdlc._own_repo(home)''',
    '''    their branch applies, are its `branches`, and its commands are counted across them all. And
        the host docs the skills read on top. Tokens are an estimate, bytes / 4. In a repo with no
        skills' cases (`sdlc.has_cases()`), the branches only a suite calls for (`OWN_REPO_BRANCHES`)
        are left out."""
        own = sdlc.has_cases(home)'''),
    ('''# The skills' cases' commands, this plugin's own like ship's branch for them (`OWN_REPO_BRANCHES`):
    # a host's surface never lists them.''',
    '''# The skills' cases' commands, like ship's branch for them (`OWN_REPO_BRANCHES`): a surface lists
    # them only in a repo with a suite, `sdlc.has_cases()`.'''),
    ('''    factory = _factory_in_play(home)
        own = sdlc._own_repo(home)
        items = [''',
    '''    factory = _factory_in_play(home)
        cases = sdlc.has_cases(home)
        items = ['''),
    ('''        if own or c not in OWN_REPO_COMMANDS''',
    '''        if cases or c not in OWN_REPO_COMMANDS'''),
    ]
    for o, n in reps:
        assert s.count(o) == 1, o[:70]
        s = s.replace(o, n)
    p.write_text(s)
    EOF
    grep -n "\bown\b" scripts/retro.py | sed -n 1,20p | grep -n "3[0-9][0-9][0-9]:" 
Exit: 0
Output:
    (Bash completed with no output)

### Call 53

Command:
    sed -n 3000,3030p scripts/retro.py | grep -n "own"; uv run --group dev pytest -q -n 8 tests/test_surface.py tests/test_retro.py 2>&1 | grep -E "^(FAILED|ERROR|E  |[0-9]+ )" | head -20
Exit: 0
Output:
    E       AssertionError: assert {'assumed.md'...tory.md', ...} == {'assumed.md'...docs.md', ...}
    E
    E         Extra items in the right set:
    E         'cases.md'
    E         Use -v to get more diff
    FAILED tests/test_retro.py::test_prose_counts_each_of_the_plugins_skills - As...
    1 failed, 333 passed in 62.42s (0:01:02)

### Call 54

Command:
    grep -n "def test_prose_counts_each_of_the_plugins_skills" -A25 tests/test_retro.py
Exit: 0
Output:
    663-    # A skill's size is what every run reads; the files beside it are its branches.
    664-    ship = prose["skills"]["ship"]
    665-    skill = (ROOT / "skills" / "ship" / "SKILL.md").read_text(encoding="utf-8")
    666-    assert ship["lines"] == len(skill.splitlines())
    667-    beside = {p.name for p in (ROOT / "skills" / "ship").glob("*.md")} - {"SKILL.md"}
    668-    # 170: a host never reads the skills' cases' branch, which only this repo's ship names.
    669-    assert set(ship["branches"]) == beside - {"cases.md"}
    670-    assert set(retro["branches"]) == {"insights.md"}, "189: the insights are retro's branch"
    671-    monkeypatch.setattr(sdlc, "_own_repo", lambda home: True)
    672-    assert set(_retro(root)["prose"]["skills"]["ship"]["branches"]) == beside
    673-    setup = prose["skills"]["setup"]
    674-    skill = (ROOT / "skills" / "setup" / "SKILL.md").read_text(encoding="utf-8")
    675-    assert setup["lines"] == len(skill.splitlines()) and set(setup["branches"]) == {"drafts.md"}
    676-    assert prose["sdlc_py_lines"] > 1000
    677-
    678-
    679-# ---------------------------------------------------------------- transcripts
    680-
    681-
    682-def _home(tmp_path: Path, monkeypatch) -> Path:

### Call 55

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_prose_counts_each_of_the_plugins_skills tests/test_surface.py 2>&1 | grep -E "^(FAILED|ERROR|E  |[0-9]+ )" | head
Exit: 0
Output:
    28 passed in 13.03s

### Call 56

Command:
    grep -n '^\[\|^```' docs/REFERENCE.md | head -60; grep -n "placeholder\|{suffix}\|{worktree}" docs/REFERENCE.md | head -20
Exit: 0
Output:
    1165:```
    1248:```markdown
    1250:```
    1275:```toml
    1276:[[shim]]
    1281:```
    1723:```
    1728:```
    34:worktree_setup = "make setup {worktree}"    # after /sdlc:intent or /sdlc-factory:build makes a worktree, from the main checkout
    35:close_list = "ls /tmp/cache-{suffix}"       # read-only: what a closed change left outside git
    93:The placeholders:
    98:- `commands.worktree_setup`: `{worktree}` is the new worktree's path, and `{main}` the main
    100:- `commands.close_list`: `{suffix}` is the change's branch name with `-` as `_`.
    283:paths and your scan's shapes as placeholders, and cut to 200 characters; a missing resource or
    372:own can add the sections its domain needs and prompts in its own words; keep the placeholders
    387:placeholders are `{{version}}`, `{{date}}` and `{{notes}}`, filled as plain text, so a brace in a
    391:`issue.md` here replaces the layout of the change's issue. Its placeholders are `{{title}}`,
    465:plugin doesn't read), a template override lacking a heading, frontmatter key or placeholder the
    1117:placeholder, and a field that still names it is left out, saying so. The issue sets no label,
    1763:Value band, the coverage lines and the *By way of building* table, and every older placeholder

### Call 57

Command:
    sed -n 76,135p docs/REFERENCE.md; grep -n "skills' cases\|run-cases" docs/REFERENCE.md | head -20
Exit: 0
Output:
    it was before the merge, so a change that turns the switch on, or edits the command, takes effect
    from the next close. A cleanup that fails or times out is reported as `cleanup_failed` and handed to
    the human; the close has landed all the same, and won't run it again.

    A version line is `"version": "1.2.0"` (JSON) or `version = "1.2.0"` (TOML). A file with none,
    or more than one, is refused rather than guessed at.

    A `[docs]` path under `.sdlc/work/` is read like any other, from the checkout `config` runs in.

    ### Risky paths: `[review]`

    `sensitive` and `irreversible` each list repo-relative paths: an entry ending in `/` names every
    path under it, any other is an fnmatch glob (`*` crosses `/`), and a renamed file counts by both its
    names. `sdlc.py preflight NNN` reports what the change's diff touches of each as its `risk` part,
    read from the base branch's checkout, so a change can't lighten its own review by editing them. A
    diff touching a `sensitive` path is `deep`: `/sdlc:ship` runs `commands.build` whatever
    `build_when` says, has the plugin's `sdlc:reviewer` agent review the diff in a fresh context (its
    findings marked `By: fresh` in `findings.md`) and its `sdlc:security` agent review it for
    security beside it (`By: ship-security`), and its question names the paths. One touching an
    1418:skills' cases, which belong to this plugin's own repo; `prose` leaves out ship's branch for them.

### Call 58

Command:
    sed -n 1410,1422p docs/REFERENCE.md; grep -n "skills' cases\|The skills' cases" docs/CONTRIBUTING.md plugins/factory/README.md README.md | head -20
Exit: 0
Output:
    *What changed underneath* line, after the coverage lines, gives each dimension against the last
    window and says which changed. It is read from history alone: retro reads no transcript and runs
    no `claude`.

    `process.window.factory` counts the window's changes with `Sdlc-Mode: factory`, and
    `mode_unknown` those with no `Sdlc-Mode`. With no factory change, `process.landing_catches` is
    null and the report says `No factory changes in this window.` in place of the catches line,
    naming the changes with no way recorded. In a host, neither `retro` nor its report mentions the
    skills' cases, which belong to this plugin's own repo; `prose` leaves out ship's branch for them.

    Its `surface` is how much of the plugin the window used, read-only like the rest. `items` lists
    every skill, every `sdlc.py` command and every config key, built from the code as it runs, never
    from a list kept by hand, with the factory's skills and `factory.py` commands (`plugin:
    docs/CONTRIBUTING.md:110:## The skills' cases
    plugins/factory/README.md:194:  passed on the build as it stands, skills' cases in
    plugins/factory/README.md:205:  skills' cases with their cost cap, run before the question through `factory.py cases`, behind
    plugins/factory/README.md:881:skills' cases in scope, since neither runs unattended; and a blocking call with no recommendation,
    plugins/factory/README.md:960:its acceptance checks and skills' cases (`accept`, `cases` and `cases --skip`, never pre-approved,

### Call 59

Command:
    cat >> tests/test_host_cases.py <<'EOF'


    # ---------------------------------------------------------------- R19: the docs


    def test_the_docs_name_a_hosts_cases() -> None:
        """R19: REFERENCE.md's config block holds `[cases]` with both keys; ship's cases branch names
        the scope's `cap_usd`, never a dollar figure; AGENTS.md no longer keeps the cases to this
        plugin's repo."""
        ref = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
        block = ref.split("```toml\n", 1)[1].split("```", 1)[0]
        table = block.split("[cases]\n", 1)[1].split("\n[", 1)[0]
        assert re.search(r"^scope = ", table, re.M) and re.search(r"^run = ", table, re.M), table
        branch = (ROOT / "skills" / "ship" / "cases.md").read_text(encoding="utf-8")
        assert not re.search(r"\$\s?\d", branch) and "cap_usd" in branch
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        para = agents.split("**The skills' cases: `evals/`.**", 1)[1].split("\n\n", 1)[0]
        assert "in this plugin's repo only" not in " ".join(para.split())
    EOF
    sed -i '' 's/^import json$/import json\nimport re/' tests/test_host_cases.py 2>/dev/null; grep -n "^import" tests/test_host_cases.py
Exit: 0
Output:
    11:import importlib.util
    12:import json
    13:import re
    14:import shlex
    15:import subprocess
    16:import sys
    17:import types
    20:import pytest
    28:import json, os, sys, time
    [This command modified 1 file you've previously read: tests/test_host_cases.py. Call Read before editing.]

### Call 60

Command:
    ls tests/test_host_cases.py*; uv run --group dev pytest -q tests/test_host_cases.py::test_the_docs_name_a_hosts_cases 2>&1 | grep -E "^(E  |[0-9]+ )" | head -5
Exit: 0
Output:
    tests/test_host_cases.py
    E       IndexError: list index out of range
    1 failed in 0.06s

### Call 61

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/ship/cases.md")
    s = p.read_text()
    reps = [
    ('''`preflight`'s `branches` names this file when its `cases` part has a `scope`: in this plugin's own
    repo, the diff reaches a skill whose behaviour the suite in `evals/` checks under a model.''',
    '''`preflight`'s `branches` names this file when its `cases` part has a `scope`, or an `unread`: the
    diff reaches a skill whose behaviour a suite checks under a model. The suite is this plugin's own
    `evals/`, in its own repo, or a host's `[cases]` (`source: host`), whose `scope` command named the
    cases, or failed to read (`unread`, with why).'''),
    ('''Show the cases in `scope` and that the run is paid and capped (at
    most $5), and only then run''',
    '''Show the cases in `scope` (or that a host's
    scope is `unread`, and why) and that the run is paid and capped at the part's `cap_usd`, and only
    then run'''),
    ('''harness refuses from a worktree. A case that fails reruns alone,''',
    '''harness refuses from a worktree. A host's run is the host's own runner, and `run-cases` reads
    only its last line, the note; everything below about reruns and the sandbox is this plugin's suite.
    In this plugin's suite, a case that fails reruns alone,'''),
    ('''A `skipped` run (no `claude`, an unavailable eval, the cost ceiling) never stops ship:''',
    '''A `skipped` run (no `claude`, an unavailable eval, the cost ceiling, a host's scope unread or its
    run with no note) never stops ship:'''),
    ('''A case in `environment` or `passed on
    rerun` is no finding: the note names it.''',
    '''A case in `environment` or `passed on
    rerun` is no finding: the note names it. A host's run that is `inconclusive`, with no case failed,
    is one **Important** `[correctness]` finding of its own, `open`: its `Evidence:` the note and the
    run's folder.'''),
    ]
    for o, n in reps:
        assert s.count(o) == 1, o[:60]
        s = s.replace(o, n)
    p.write_text(s)
    EOF
    cat skills/ship/cases.md
Exit: 0
Output:
    (`passed`, `passed on rerun`, `failed`, `environment`) with each run's score, failing graders and
    kept trace, the lists `failed`, `environment` and `passed_on_rerun`, and `note`, the line Step 3
    writes. A `skipped` run (no `claude`, an unavailable eval, the cost ceiling, a host's scope unread or its
    run with no note) never stops ship:
    Step 3's note says why. A failed case doesn't stop here either: Step 3 makes it a finding.

    ## Step 3

    **The note says what the skills' cases did too:** run-cases' `note`, copied as `run-cases`
    printed it (`Skill evals: ran, <passed> of <cases>`, then the cases that failed, hit the
    environment or passed on rerun, and the run), or `Skill evals: skipped, <why>` when Step 1's run
    was skipped or the person declined its prompt. Each case in `failed` is an **Important**
    `[correctness]` finding, `open`: its `Evidence:` the case, its failing graders and its kept trace's
    path, its `Class:` a skill doing what its text forbids. A case in `environment` or `passed on
    rerun` is no finding: the note names it. A host's run that is `inconclusive`, with no case failed,
    is one **Important** `[correctness]` finding of its own, `open`: its `Evidence:` the note and the
    run's folder. One the person says failed for the model's sake, not the
    change's, is answered `wrong` with why, never left out. As with the
    fresh review, the question names a skip, and `sdlc.py ship` refuses a scoped diff whose note says
    neither.

### Call 62

Command:
    grep -n "The skills' cases: \`evals/\`" -A6 AGENTS.md; sed -n 105,135p docs/CONTRIBUTING.md
Exit: 0
Output:
    ```bash
    uv run --quiet --script scripts/sdlc.py cases               # the cases and the last runs
    uv run --quiet --script scripts/sdlc.py run-cases 053       # the cases a change's diff calls for (≤ $5)
    uv run --quiet --script scripts/sdlc.py run-cases --full    # every case, three runs each (≤ $20)
    uv run --quiet --script scripts/sdlc.py cases compare .sdlc/reports/cases-<date>-<n>
    ```

    `/sdlc:ship` offers the scoped run when a change touches a skill with cases, the factory's
    `/sdlc-factory:land` runs it before its question, and `/sdlc:release` offers the full one, the
    measure of the skills, whose verdicts it sets beside the full run before. Results go under
    `.sdlc/reports/`, never committed. In a change's scope a case that fails reruns alone, once, in the
    same call and under the same cap, and fails only when the rerun fails too (`passed on rerun`
    otherwise); a full run reruns nothing, and a case fails on two failed runs of its three. On macOS
    the sandbox can't start `/usr/bin/git`, xcrun's stub (`xcode-select: Failed to locate 'git'` in a
    tool's result), and every run meets it; a session gets on only with a git it finds itself. A
    failed run that never got past it, with no later `sdlc.py` call that came back without an error,
    is `environment`: never rerun, never counted against the skill. One that got past it failed on
    its graders. Each failed run's trace is copied into the run's `traces/`, and each run's temporary
    workspace is removed after; `run-cases --keep` keeps the workspaces too. The run prints, and

### Call 63

Command:
    sed -n 185,212p plugins/factory/README.md; grep -n "host's command\|host command\|only host\|open-seed.*shots\|\`shots\`" plugins/factory/README.md | head
Exit: 0
Output:
      recorded as `Sdlc-Landed: by=auto` on the change's commit and never as your review. Otherwise
      its one question shows what your yes approves, for each change: each acceptance check's name
      and command, each one not already passed (shown as passed otherwise) run then through
      `factory.py accept` behind the harness's own prompt (a failure stops that change and those after
      it, and a rebased change runs its acceptance checks again, by the loop itself: unattended only
      for the commands your yes showed, or, for one changed since, when every added or edited command
      passes the read-only list and the approver judges it harmless, its
      judgement filed in `build/land-<n>.checks.md`; the approver's word alone never runs one), and the
      skills' cases with their cost cap, run before the question through `factory.py cases`, behind
      the same prompt, so it shows each case that failed (with its failing graders and its traces),
      hit the sandbox, or was skipped (`cases --skip` when you decline the run), which your yes
      accepts as shown, as ship's `wrong` does; each undone note carried to the
      register as a seed or dropped, as its approver proposed, and a `pre-existing:` one it proposed
      as a bug filed as a `[bug]` with its severity and paths (`filed as a bug, <severity>: <title>
      (<paths>)`); each nit its agents weighed to file, as a `[nit]` entry with its theme, paths,
      cost and value (`[nit] <title> (<theme>, <cost>, <value>; <paths>)`); each assumed decision
    795:same diff. Before each shot, `shots` copies it afresh to
    943:through one function (`_run_check()`), the only places it runs a host's command (but for
    953:byte (`write-spec`); the screenshots a UI review reads, from `[ui]`'s own commands (`shots`, which
    989:Every host command and agent session the factory starts (the check and the build, the worktree

### Call 64

Command:
    sed -n 940,958p plugins/factory/README.md
Exit: 0
Output:
    `upgrade`); the gate itself, the base branch's check run on each build and recorded attempt by
    attempt (`gate`), its `[commands] build` once at a landing train's tip (`gate --land --build`, into
    `build/land-<n>.build.md`), and an agent's full run of the check that records nothing (`check`),
    through one function (`_run_check()`), the only places it runs a host's command (but for
    `open-seed`, which runs `[commands] worktree_setup` once after build's yes, the question naming it,
    and never under autopilot, `_run_setup()`), each gate holding one of `gate_jobs` slots,
    an OS lock on `sdlc-factory-gate-<k>.lock` in the git common dir that the OS frees however the gate
    ends, and that `sdlc.py gate`, the gate run by hand, takes too, through pinned copies; the change
    brought up to the base before a run (`fresh`, through `sdlc`'s own `base` and `resolve`); a seed's
    private draft folder before its yes (`seed`, and `seed --discard`), and the change opened from it
    after (`open-seed`, through `sdlc`'s own `new` and `sync`); each agent
    session, its prompt, model and reply's file, and the session ids under `runs/` that measuring reads
    (`agent`, the one place it runs `claude`); an approved spec draft copied into `spec.md` byte for
    byte (`write-spec`); the screenshots a UI review reads, from `[ui]`'s own commands (`shots`, which
    `agent` runs first); the changes ready to land and their order (`ready`); the landing's batch, its
    signals and its question (`land-check`), the train and its next step (`train`, with `--begin`, its
    `--fix`, once for each change, `--eject` and `--stop`; `train --run`, the loop that takes each step,
    under the run lock, and `--cancel`), each change's landing (`land`, `resolve --onto`, `land-fix`,
    `land-verdicts`), each landing step recorded as it starts in `runs/land-step.md` for the board's

### Call 65

Command:
    uv run --group dev ruff format scripts/sdlc.py scripts/retro.py plugins/factory/scripts/landing.py tests/test_host_cases.py tests/test_land.py tests/test_surface.py tests/test_config_resolution.py tests/test_retro.py && uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files reformatted, 6 files left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    383 files already formatted
    [This command modified 2 files you've previously read: tests/test_host_cases.py, tests/test_land.py. Call Read before editing.]

### Call 66

Command:
    uv run --group dev pytest -q -n 8 tests/test_host_cases.py tests/test_skills.py tests/test_defaults.py tests/test_feature_map.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py tests/test_config_resolution.py tests/test_surface.py 2>&1 | grep -E "^(FAILED|ERROR|E  |[0-9]+ )" | head -20
Exit: 0
Output:
    E       AssertionError: this repo's setup has drifted from defaults/; for each `record` line, bring .sdlc/ in step with defaults/, then run `uv run --quiet --script scripts/sdlc.py record` from this checkout
    E           cases.scope (new): record
    E           cases.run (new): record
    E       assert not ['cases.scope (new): record', 'cases.run (new): record']
    E       assert [296] == []
    E
    E         Left contains one more item: 296
    E         Use -v to get more diff
    FAILED tests/test_defaults.py::test_this_repos_setup_record_is_current - Asse...
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [2...
    2 failed, 1006 passed in 98.06s (0:01:38)

### Call 67

Command:
    sed -n 288,297p AGENTS.md | awk '{print length": "$0}'
Exit: 0
Output:
    96: **The skills' cases: `evals/`.** A `claude plugin eval` suite in this plugin's repo, or a host's
    94: own suite, declared by its base branch's `[cases]` `scope` and `run` (`_cases_report()`, which
    98: takes `evals/` first, `has_cases()`, 313). No command name holds `eval`, which the harness refuses
    98: from a worktree session. Every run is a paid model call (by the host's contract, for a host's), so
    84: `run-cases`, the only caller of a host's `run`, is never in `ALLOW_RULES`, a skill's
    96: `allowed-tools`, `check.sh` or CI. A host's `scope`, offline and free by its contract, runs from
    95: the change's checkout inside `preflight` and the factory's `land-check`: the one host command a
    95: `READ_ONLY` command runs, and code the change can edit, with no prompt (REFERENCE.md, *Your own
    147: skills' cases*). A host's run is trusted for its last line alone, the `Skill evals:` note. `tests/test_evals.py` builds every fixture and runs `vet
    83: --strict` on it, so a script change that breaks one fails the gate, not a paid run.

### Call 68

Command:
    uv run --quiet --script scripts/sdlc.py record && git diff --stat .sdlc/setup.json
Exit: 0
Output:
      wrote  .sdlc/setup.json  (plugin 1.13.0, 3 doc(s))
     .sdlc/setup.json | 2 ++
     1 file changed, 2 insertions(+)

### Call 69

Command:
    git diff .sdlc/setup.json && uv run --group dev pytest -q tests/test_defaults.py::test_this_repos_setup_record_is_current tests/test_feature_map.py::test_agents_md_fits_100_columns 2>&1 | tail -1
Exit: 0
Output:
    diff --git a/.sdlc/setup.json b/.sdlc/setup.json
    index 39ea6733..4e6b9b37 100644
    --- a/.sdlc/setup.json
    +++ b/.sdlc/setup.json
    @@ -3,6 +3,8 @@
       "config_keys": [
         "archive.command",
         "archive.target",
    +    "cases.run",
    +    "cases.scope",
         "commands.build",
         "commands.build_when",
         "commands.check",
    2 passed in 0.14s

### Call 70

Command:
    uv run --group dev pytest -q -n 8 tests/test_host_cases.py tests/test_config_resolution.py tests/test_surface.py tests/test_retro.py::test_prose_counts_each_of_the_plugins_skills tests/test_evals.py tests/test_findings.py tests/test_factory_depth.py 2>&1 | tail -1
Exit: 0
Output:
    286 passed in 36.09s

### Call 71

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 313
Exit: 0
Output:
    313-host-skill-cases: waiting for a gate slot (1 of 1 in use)
    313-host-skill-cases: place 3 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    313-host-skill-cases: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 324s)
    Command did not complete within its 600s timeout and was moved to the background (ID: bkqz2zuey). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-313-host-skill-cases/154f6d34-e4

### Call 72

Command:
    uv run --group dev pytest -q -n 8 tests/test_host_cases.py tests/test_config_resolution.py tests/test_surface.py tests/test_retro.py::test_prose_counts_each_of_the_plugins_skills tests/test_evals.py tests/test_findings.py tests/test_factory_depth.py tests/test_defaults.py tests/test_feature_map.py tests/test_skills.py tests/test_modules.py tests/test_windows.py
Exit: 0
Output:
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 12%]
    ........................................................................ [ 18%]
    ........................................................................ [ 24%]
    ........................................................................ [ 30%]
    ........................................................................ [ 36%]
    ........................................................................ [ 42%]
    ........................................................................ [ 48%]
    ........................................................................ [ 54%]
    ........................................................................ [ 60%]
    ........................................................................ [ 66%]
    ........................................................................ [ 72%]
    ........................................................................ [ 79%]
    ........................................................................ [ 85%]
    ........................................................................ [ 91%]
    ........................................................................ [ 97%]
    ................................                                         [100%]
    1184 passed in 67.36s (0:01:07)

### Call 73

Command:
    uv run --group dev pytest -q -n 8 tests/test_land.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 42%]
    ........................................................................ [ 85%]
    .........................                                                [100%]
    169 passed in 199.33s (0:03:19)

### Call 74

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    383 files already formatted

### Call 75

Command:
    tail -5 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-313-host-skill-cases/154f6d34-e416-477f-b833-5be3c6b8a276/tasks/bkqz2zuey.output; cd <path-to-clone>/.claude/worktrees/313-host-skill-cases && git status --short
Exit: 0
Output:
    313-host-skill-cases: waiting for a gate slot (1 of 1 in use)
    313-host-skill-cases: place 3 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    313-host-skill-cases: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 324s)
    313-host-skill-cases: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 702s)
     M .sdlc/setup.json
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M scripts/retro.py
     M scripts/sdlc.py
     M skills/ship/cases.md
     M tests/test_config_resolution.py
     M tests/test_land.py
     M tests/test_retro.py
     M tests/test_surface.py
    ?? .sdlc/work/313-host-skill-cases/
    ?? tests/test_host_cases.py

### Call 76

Command:
    pgrep -fl "factory.py check 313" ; pkill -f "factory.py check 313"; sleep 1; pgrep -fl "factory.py check 313" || echo stopped
Exit: 0
Output:
    84606 /bin/zsh -c source <home>/.claude/shell-snapshots/snapshot-zsh-1796688914715-1ar2eg.sh 2>/dev/null || true && \builtin setopt NO_EXTENDED_GLOB NO_BARE_GLOB_QUAL NO_BRACE_CCL NO_MAGIC_EQUAL_SUBST NO_RC_QUOTES NO_EQUALS 2>/dev
    84618 uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 313
    84627 <home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305/bin/python <path-to-clone>/plugins/factory/scripts/factory.py check 313
    stopped

## Run 2

Session: 154f6d34-e416-477f-b833-5be3c6b8a276
Task: fix

### Call 1

Command:
    grep -E "FAILED|Error|error|assert" .sdlc/work/313-host-skill-cases/build/round-1.gate.md | head -40; git diff --stat tests/test_host_cases.py; git status --short
Exit: 0
Output:
        >       assert not misplaced, f"{path.name}: adapters not beside their handler: {misplaced}"
        E       AssertionError: sdlc.py: adapters not beside their handler: [('run-cases', 'cmd_run_cases', '_run_host_cases')]
        E       assert not [('run-cases', 'cmd_run_cases', '_run_host_cases')]
        tests/test_registry.py:112: AssertionError
        FAILED tests/test_registry.py::test_each_command_sits_beside_its_handler[sdlc]
     M .sdlc/setup.json
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M scripts/retro.py
     M scripts/sdlc.py
     M skills/ship/cases.md
     M tests/test_config_resolution.py
     M tests/test_land.py
     M tests/test_retro.py
     M tests/test_surface.py
    ?? .sdlc/work/313-host-skill-cases/
    ?? tests/test_host_cases.py

### Call 2

Command:
    sed -n 60,115p tests/test_registry.py
Exit: 0
Output:
        after = {a.name: b.name for a, b in zip(functions, functions[1:], strict=False)}
        misplaced = []
        for name, entry in mod.COMMANDS.items():
            adapter = _top(tree, entry.run.__name__)
            called = {
                node.func.id
                for node in ast.walk(adapter)
                if isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id.startswith("cmd_")
                and node.func.id in defined
            }
            if len(called) == 1:
                (handler,) = called
                if after.get(handler) != adapter.name:
                    misplaced.append((name, handler, after.get(handler)))
        assert not misplaced, f"{path.name}: adapters not beside their handler: {misplaced}"


    def test_main_runs_a_stand_in_handler(monkeypatch, tmp_path) -> None:

### Call 3

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    start = s.index("def _run_host_cases(")
    end = s.index("@command(\n    \"run-cases\",")
    block = s[start:end]
    s = s[:start] + s[end:]
    anchor = s.index("def cmd_run_cases(")
    s = s[:anchor] + block + s[anchor:]
    p.write_text(s)
    EOF
    uv run --group dev ruff format scripts/sdlc.py && uv run --group dev ruff check scripts/sdlc.py && grep -n "^def _run_host_cases\|^def cmd_run_cases\|^def cli_run_cases" scripts/sdlc.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    4637:def _run_host_cases(root: Path, path: Path | None, report: dict) -> int:
    4709:def cmd_run_cases(root: Path, ident: str | None, keep: bool = False) -> int:
    4813:def cli_run_cases(root: Path, home: Path, args) -> int:
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 4

Command:
    uv run --group dev pytest -q -n 8 tests/test_registry.py tests/test_host_cases.py tests/test_evals.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 63%]
    .........................................                                [100%]
    113 passed in 79.99s (0:01:19)

### Call 5

Command:
    grep -cE "^\s*FAILED" .sdlc/work/313-host-skill-cases/build/round-1.gate.md; grep -E "passed|failed" .sdlc/work/313-host-skill-cases/build/round-1.gate.md | tail -3
Exit: 0
Output:
    1
        1 failed, 5125 passed, 30 skipped in 491.87s (0:08:11)

