# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1f777edb-949f-424e-a416-782cfca3ffdb
Task: build

### Call 1

Command:
    ls .sdlc/work/293-park-module-and-child-env && cat .sdlc/work/293-park-module-and-child-env/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    That `factory.py` shrank and the module holds the code:

    ```sh
    wc -l plugins/factory/scripts/factory.py plugins/factory/scripts/parking.py
    ```

    Healthy: `factory.py` is a few hundred lines shorter than 9,649, and `parking.py` holds the difference.

    Optional, the person's, in a host repo with the factory installed: `uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py ready` and `… park NNN --wait` print what they printed before the change. The suite already cover

    Boundaries:
    - **Always:** move code verbatim; keep every command's name, arguments, output and refusals; keep every constant in `factory.py`; route every host command and `claude` through `child_env()`.
    - **Ask first:** any change to what a command prints or refuses, to `[review] sensitive`, or to which commands get `SDLC_CPUS`; routing git, `sdlc.py` or the loops' children through `child_env()`.
    - **Never:** remove `take_markers()`, give a loop's marker to a host command or an agent, remove or rename a test, or edit `factory_records.py`'s copies.

    ?? .sdlc/work/293-park-module-and-child-env/
    d38f0b37 Close 292-evidence-module
    0825e0ba The factory's evidence check has a module of its own
    685f11b1 Close 291-hold-until-dependencies-land

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/293-park-module-and-child-env/plugins/factory/scripts && ls && wc -l *.py && grep -nE "^(def|class|[A-Z_]+ *=|@command)|_load_|_Names\(" factory.py | grep -nE "park|Park|PARK|ready|_until|_pause|_waits|busy|BUSY|_gate_busy|share_env|agent_env|cpu_share|SDLC_CPUS|_load|_Names|take_markers|_run_check|_run_setup|_serve|shots|_claude|_clock|_stamp|UNTIL|CONTROL_RE|STAMP|SLOT_BUSY|MEMORY_BUSY"
Exit: 0
Output:
    519:6137:def agent_env(root: Path) -> dict[str, str]:
    520:6148:def _claude(
    551:7298:def _waits(change: dict, names: list[str]) -> bool:
    552:7304:def cmd_ready(root: Path) -> int:
    554:7317:def cli_ready(root: Path, args) -> int:
    555:7321:def ready(root: Path) -> list[dict]:
    689:8844:def _run_setup(main: Path, command: str, tree: Path) -> dict:
    712:9180:def _serve(
    713:9234:def shots(root: Path, folder: Path, label: str, ui: dict, role: str) -> tuple[list[Path], dict]:
    714:9291:def cmd_shots(root: Path, ident: str, n: int, role: str) -> int:
    716:9311:def cli_shots(root: Path, args) -> int:
    728:9462:def _load_landing():
    729:9471:    mod.factory = _Names(globals())
    730:9475:landing = _load_landing()
    731:9478:def _load_run_state():
    732:9487:    mod.factory = _Names(globals())
    733:9491:run_state = _load_run_state()
    734:9494:def _load_autopilot():
    735:9503:    mod.factory = _Names(globals())
    736:9507:autopilot = _load_autopilot()

### Call 3

Command:
    sed -n 120,160p factory.py && sed -n 770,840p factory.py && sed -n 4530,4550p factory.py && sed -n 4655,4680p factory.py && sed -n 4760,5240p factory.py
Exit: 0
Output:
    evidence = _load_evidence()


        if not isinstance(jobs, int) or isinstance(jobs, bool) or jobs < 1:
            return DEFAULTS["gate_jobs"], [
                f"gate_jobs must be a whole number of 1 or more, so {DEFAULTS['gate_jobs']} runs"
            ]
        return jobs, []


    # The minutes `[park] deadline` and `retry` may be: at least one, and at most a day.
    PARK_MINUTES = (1, 1440)


    def _park(root: Path) -> tuple[dict, list[str]]:
        """`[park]` as the base branch holds it (222 R1, R4): a change can neither turn busy on for
    ...
    </persisted-output>

### Call 4

Command:
    sed -n 6130,6200p factory.py; echo ----; sed -n 7290,7400p factory.py; echo ----; sed -n 8840,8880p factory.py; echo -----; sed -n 9175,9300p factory.py; echo ----; sed -n 9455,9649p factory.py
Exit: 0
Output:
    def main() -> int:
        _utf8_streams()
        take_markers()
        ap = _parser("The sdlc-factory layer's mechanism.", True)
        args = ap.parse_args()
        root = repo_root()
        # A command about one change runs in its checkout; `seed`'s ids (a list) name register
        # entries, never a change, so they leave `root` as it is.
        if isinstance(ident := getattr(args, "id", None), str) and ident:
            root = change_root(root, ident)
        try:
            return COMMANDS[args.cmd].run(root, args)
        except UsageError as e:
            ap.error(str(e))


    if __name__ == "__main__":
        sys.exit(main())

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/293-park-module-and-child-env && sed -n 1,60p plugins/factory/scripts/run_state.py; echo ----; grep -rnE "\b(_park|busy_of|busy_line|park_fields|park_text|read_park|capped_park|park_now|_gate_busy|cmd_park|cmd_ready|ready|_until|_pause|_waits|share_env|agent_env)\(" plugins/factory/scripts/*.py | grep -v "^plugins/factory/scripts/factory.py:.*def "
Exit: 0
Output:
    plugins/factory/scripts/factory.py:4949:        park = read_park(path.read_text(encoding="utf-8"))
    plugins/factory/scripts/factory.py:4954:    park = capped_park(park, cfg)
    plugins/factory/scripts/factory.py:4999:        busy = busy_of(done.returncode, (done.stdout or "") + (done.stderr or ""), cfg, root)
    plugins/factory/scripts/factory.py:5001:            print(f"{folder.name}: {busy_line(busy)}", file=sys.stderr, flush=True)
    plugins/factory/scripts/factory.py:5027:        out["problem"] = f"the landing's gate was answered {busy_line(busy)}: run it again then"
    plugins/factory/scripts/factory.py:5032:        old = read_park(path.read_text(encoding="utf-8"))
    plugins/factory/scripts/factory.py:5033:    fields, notes = park_fields(old, busy, cfg, _clock(), "gate", n)
    plugins/factory/scripts/factory.py:5034:    text = park_text(fields, notes)
    plugins/factory/scripts/factory.py:5042:    print(f"{folder.name}: {busy_line(busy)}: parked until {fields['retry']}, deadline "
    plugins/factory/scripts/factory.py:5116:        busy = busy_of(code, output, cfg, root)
    plugins/factory/scripts/factory.py:5121:        return _gate_busy(root, folder, n, busy, cfg, land)
    plugins/factory/scripts/factory.py:5193:        park = park_now(root, folder, cfg, _clock())
    plugins/factory/scripts/factory.py:5206:        park = park_now(root, folder, cfg, now)
    plugins/factory/scripts/factory.py:5212:        _pause(min(PARK_POLL, (until - now).total_seconds()))
    plugins/factory/scripts/factory.py:5230:    return cmd_park(root, args.id, args.wait, args.clear)
    plugins/factory/scripts/factory.py:6144:    env = share_env(load_config(root)[0]["gate_jobs"])
    plugins/factory/scripts/factory.py:6159:            stdin=subprocess.DEVNULL, timeout=AGENT_TIMEOUT, env=agent_env(cwd),
    plugins/factory/scripts/factory.py:7310:    return emit({"ready": [{k: v for k, v in r.items() if k != "paths"} for r in ready(root)]})
    plugins/factory/scripts/factory.py:7318:    return cmd_ready(root)
    plugins/factory/scripts/factory.py:7345:        free = [r for r in left if not _waits(r, names)]

### Call 6

Command:
    grep -rnE "factory\.(_park|busy_of|busy_line|park_fields|park_text|read_park|capped_park|park_now|_gate_busy|cmd_park|cmd_ready|ready|_until|_pause|_waits|share_env|agent_env)\b" tests plugins scripts | grep -v "^plugins/factory/scripts/(run_state|landing).py" | awk -F: '{print $1}' | sort | uniq -c; grep -rnE "\b(share_env|agent_env)\b" tests plugins scripts docs AGENTS.md | grep -v "factory.py:" 
Exit: 0
Output:
       2 plugins/factory/scripts/landing.py
       3 plugins/factory/scripts/run_state.py
       4 tests/test_autopilot.py
       3 tests/test_board.py
       3 tests/test_factory_decisions.py
       2 tests/test_factory_gate.py
      17 tests/test_factory_park.py
       1 tests/test_hand_gate.py
       3 tests/test_modules.py
       1 tests/test_train.py
    tests/test_autopilot.py:1608:    `agent_env()` never does; with neither set it changes nothing."""
    tests/test_autopilot.py:1625:        assert name not in factory.agent_env(tmp_path)
    tests/test_autopilot.py:1637:    env = factory.agent_env(root)

### Call 7

Command:
    grep -rnE "factory\.(_park|busy_of|busy_line|park_fields|park_text|read_park|capped_park|park_now|_gate_busy|cmd_park|cmd_ready|ready|_until|_pause|_waits|share_env|agent_env)\b" tests; sed -n 1595,1650p tests/test_autopilot.py
Exit: 0
Output:
        """237 R3: an agent session runs with `SDLC_CPUS` set to the share of the base branch's
        `gate_jobs`, over any value already set, the loops' markers still left out."""
        root = _change(tmp_path)
        _on_main(root, "gate_jobs = 2\n")
        monkeypatch.setattr(factory.os, "process_cpu_count", lambda: 18, raising=False)
        monkeypatch.setenv("SDLC_CPUS", "77")
        monkeypatch.setenv(factory.landing.TRAIN_RUN_ENV, "held")
        env = factory.agent_env(root)
        assert env["SDLC_CPUS"] == "9" and factory.landing.TRAIN_RUN_ENV not in env
        real, seen = factory.subprocess.run, []

        def run(argv, *a, **k):
            if argv[0] != "claude":
                return real(argv, *a, **k)
            seen.append(k.get("env"))
            return subprocess.CompletedProcess(argv, 0, "", "")

        monkeypatch.setattr(factory.subprocess, "run", run)
        factory._claude(["claude"], root)
        assert seen and seen[-1]["SDLC_CPUS"] == "9", seen

### Call 8

Command:
    grep -rnE "setattr\(factory, \"(_park|busy_of|busy_line|park_fields|park_text|read_park|capped_park|park_now|_gate_busy|cmd_park|cmd_ready|ready|_until|_pause|_waits|share_env|agent_env|_clock|_stamp_time)\"" tests; grep -rn "_run_setup\|test_.*setup" tests/*.py | grep -n "def test\|_run_setup" | head -20
Exit: 0
Output:
    1:tests/test_adoption.py:647:def test_a_host_hears_what_an_update_changed_and_can_take_setup_out(tmp_path: Path) -> None:
    2:tests/test_defaults.py:357:def test_this_repos_setup_record_is_current() -> None:
    3:tests/test_evals.py:138:def test_the_setup_case_stops_before_its_drafts() -> None:
    4:tests/test_factory_seed.py:348:def test_seed_with_worktree_setup_runs_nothing(tmp_path, capsys) -> None:
    5:tests/test_factory_seed.py:556:def test_seed_question_names_every_id_and_the_setup() -> None:
    6:tests/test_factory_seed.py:977:def test_open_seed_refuses_a_setup_or_group_changed_since_shown(
    7:tests/test_factory_seed.py:1021:def test_worktree_setup_runs_once_after_new_and_never_before_the_yes(
    8:tests/test_factory_seed.py:1071:def test_a_failed_worktree_setup_is_reported_not_a_stop(tmp_path, capsys, monkeypatch) -> None:
    9:tests/test_factory_seed.py:1277:def test_build_skill_opens_a_group_and_reports_its_setup() -> None:
    10:tests/test_hand_gate.py:231:def test_gate_refuses_and_writes_nothing(repo, capsys, setup, ident) -> None:
    11:tests/test_readiness.py:157:def test_the_defaults_setup_copies_from_exist(tmp_path: Path, capsys) -> None:
    12:tests/test_readiness.py:263:def test_unanswered_attribution_is_a_question_for_setup(tmp_path: Path, capsys) -> None:
    13:tests/test_readiness.py:388:def test_readiness_lists_the_uncommitted_paths_setup_owns(tmp_path: Path, capsys) -> None:
    14:tests/test_sdlc.py:995:def test_new_names_the_main_checkout_for_worktree_setup(tmp_path: Path, capsys) -> None:
    15:tests/test_surface.py:422:def test_footprint_counts_what_setup_left(tmp_path: Path) -> None:
    16:tests/test_setup_lifecycle.py:453:def test_uninstall_leaves_the_pre_setup_tree(bare: Path, plugin: Path) -> None:
    17:tests/test_setup_lifecycle.py:491:def test_record_marks_the_attribution_setup_s_only_when_off_and_matching(bare, plugin) -> None:
    18:tests/test_setup_lifecycle.py:500:def test_uninstall_takes_setup_s_attribution_and_leaves_one_it_didn_t_write(
    19:tests/test_setup_lifecycle.py:527:def test_uninstall_removes_a_settings_file_setup_created_once_empty(repo, plugin) -> None:
    20:tests/test_setup_lifecycle.py:682:def test_a_release_that_changed_a_default_nudges_until_setup_records(

### Call 9

Command:
    grep -nE "^(def |[A-Z_]+ *=|@pytest)|RUN_STATE_PY|EVIDENCE_PY|evidence" tests/test_modules.py | head -150
Exit: 0
Output:
    1053:def test_spec_sessions_is_the_spec_writers_file() -> None:
    1063:def test_look_seen_is_the_decide_skills_answer() -> None:
    1072:def _source_of(path: Path, name: str) -> str:
    1083:def test_preview_cut_is_a_pinned_copy() -> None:
    1090:@pytest.mark.parametrize("script", [SDLC_PY, FACTORY_PY], ids=["sdlc", "factory"])
    1091:def test_preview_cut_keeps_forty_lines(script: Path) -> None:
    1105:def _pattern(path: Path, name: str) -> str:
    1116:def test_the_exit_rule_is_one_rule() -> None:
    1118:    a group, a note after it allowed; the factory's lives in `evidence.py` (292 R7)."""
    1120:    assert _pattern(EVIDENCE_PY, "EXIT_RE") == want
    1124:def _band_states() -> list[dict]:
    1147:@pytest.mark.parametrize("n", range(3))
    1148:def test_the_bands_figures_are_autopilots(tmp_path, n) -> None:
    1180:def test_agents_md_names_every_state_write_and_factory_read() -> None:
    1202:HELD_TEXTS = ["HELD: 288, 290\nSINCE: 2026-12-07T05:00:00Z\n", "HELD: 7\n", "SINCE: x\n", "",
    1206:@pytest.mark.portable
    1207:@pytest.mark.parametrize("text", HELD_TEXTS)
    1208:def test_the_held_record_is_one_name(tmp_path, text) -> None:
    1220:def _wait_repo(tmp_path: Path):
    1255:def test_core_and_factory_agree_on_what_waits(tmp_path) -> None:

### Call 10

Command:
    grep -nE "SCRIPTS|evidence|^def test" tests/test_windows.py | head -40
Exit: 0
Output:
    152:def test_the_lock_is_a_file_in_the_git_dir_that_git_status_never_shows(tmp_path: Path) -> None:
    165:def test_status_prints_utf8_under_a_code_page_without_its_marks(tmp_path: Path) -> None:
    197:@pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: p.name)
    198:def test_every_text_subprocess_names_its_encoding(script: Path) -> None:
    208:@pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: p.name)
    209:def test_no_shell_true_anywhere(script: Path) -> None:
    231:@pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: p.name)
    232:def test_every_file_written_is_lf(script: Path) -> None:
    238:def test_a_write_mode_open_without_newline_is_caught() -> None:
    306:def test_every_portable_test_names_its_encoding(test_file: Path) -> None:
    313:def test_an_unencoded_read_in_a_portable_test_is_caught() -> None:
    335:def test_no_script_imports_a_one_platform_module_at_the_top() -> None:
    337:    for script in SCRIPTS:
    348:def test_the_shell_is_bin_sh_here_and_git_s_sh_on_windows(monkeypatch) -> None:
    360:def test_evidence_with_no_sh_is_a_row_saying_so(tmp_path: Path, monkeypatch) -> None:
    364:    rows = sdlc.retro._evidence(tmp_path, ["echo hi"])
    378:def test_the_command_tracker_s_shell_is_sdlc_s() -> None:
    384:def test_the_factory_s_shell_is_sdlc_s() -> None:
    391:def test_the_factory_s_streams_are_sdlc_s() -> None:
    398:def test_paths_shown_are_posix(tmp_path: Path) -> None:

### Call 11

Command:
    sed -n 120,236p tests/test_modules.py && sed -n 282,560p tests/test_modules.py && sed -n 905,1030p tests/test_modules.py && sed -n 20,40p tests/test_windows.py
Exit: 0
Output:
    REPO = Path(__file__).resolve().parents[1]
    SDLC_PY = REPO / "scripts" / "sdlc.py"
    SCRIPTS = [
        SDLC_PY,
        REPO / "scripts" / "retro.py",
        REPO / "scripts" / "closing.py",
        REPO / "scripts" / "metrics.py",
        REPO / "scripts" / "indicators.py",
        *sorted((REPO / "scripts" / "trackers").glob("*.py")),
        REPO / "plugins" / "factory" / "scripts" / "factory.py",
        REPO / "plugins" / "factory" / "scripts" / "landing.py",
        REPO / "plugins" / "factory" / "scripts" / "evidence.py",
        # This repo's own retro indicator, which the retrospective runs on Windows as anywhere.
        REPO / ".sdlc" / "function-heat.py",
        REPO / ".sdlc" / "comment-health.py",
    ]
    GIT_ID = {
        "GIT_AUTHOR_NAME": "t",
        "GIT_AUTHOR_EMAIL": "t@example.com",

### Call 12

Command:
    grep -rnE "FACTORY_PY|factory\.py\"" tests/*.py | grep -vE "^tests/test_modules.py" | head -40; sed -n 620,645p tests/test_hand_gate.py; grep -n "_stamp_of\|_stamp_time\|_clock()" plugins/factory/scripts/*.py | grep -v "def " | awk -F: '{print $1}' | sort | uniq -c
Exit: 0
Output:
        refuses giving 60, so `needs_of()` cuts a park where `verdicts` does."""
        seen = []
        for text in [None, "[park]\ndeadline = 10\n", "[park]\ndeadline = 0\n",
                     "[park]\ndeadline = 1441\n", '[park]\ndeadline = "5"\n',
                     "[park]\ndeadline = true\n", "[park]\nexit = 75\n", "park = 3\n",
                     "[park\n"]:  # fmt: skip
            (repo / ".sdlc" / "factory.toml").unlink(missing_ok=True)
            _on_main(repo, text)
            _write(repo / ".sdlc" / "factory.toml", "[park]\ndeadline = 900\n")
            ours = sdlc._park_deadline_at(repo, "main")
            assert ours == factory._park(repo)[0]["deadline"], text
            seen.append(ours)
        assert seen == [60, 10, 60, 60, 60, 60, 60, 60, 60]


    def test_a_hand_gate_gives_up_after_its_wait_and_records_nothing(
        repo, capsys, monkeypatch, tmp_path
    ) -> None:
      17 plugins/factory/scripts/factory.py
       4 plugins/factory/scripts/run_state.py

### Call 13

Command:
    sed -n 1850,1875p tests/test_factory_agent.py; sed -n 280,295p tests/test_defaults.py; sed -n 465,475p tests/test_defaults.py; sed -n 985,992p tests/test_board.py; sed -n 90,105p tests/test_factory_depth.py
Exit: 0
Output:
        assert "Seconds: {seconds}" in gate and sdlc.factory_records.SECONDS_RE.match("Seconds: 12.5")
        for out in (
            {"next": "review", "round": 2, "limit": 3, "reviewers": [*FULL, "ui"], "depth": "full"},
            {"next": "decide", "round": None, "limit": 2, "reviewers": ["code"], "depth": "light"},
        light; and ship's `risk_paths()` names the same two modules and not the scripts."""
        import tomllib

        listed = tomllib.loads((ROOT / ".sdlc" / "config.toml").read_text(encoding="utf-8"))
        sensitive = listed["review"]["sensitive"]
        config = "[review]\nsensitive = " + json.dumps(sensitive) + "\n"
        closing, landing = "scripts/closing.py", "plugins/factory/scripts/landing.py"
        scripts = ["scripts/sdlc.py", "plugins/factory/scripts/factory.py"]
        for path in (closing, landing, *scripts):
            assert (ROOT / path).exists(), path
        for n, path in enumerate((closing, landing)):
            root = _change(tmp_path / f"module-{n}", config=config)
            _touch(root, path)
            _build_report(root, 1)
            out = _verdicts(root, capsys)
            assert out["depth"] == "full" and path in out["sensitive"], (path, out)

### Call 14

Command:
    grep -rn "evidence.py\|run_state.py" --include=*.py --include=*.md --include=*.toml --include=*.json . 2>/dev/null | grep -v "^./.sdlc/work/\|^./tests/test_modules.py\|^./.claude/" | head -40
Exit: 0
Output:
    (eval):1: no matches found: --include=*.py

### Call 15

Command:
    git grep -n "evidence\.py\|run_state\.py" -- ':!.sdlc/work' ':!tests/test_modules.py' ':!.sdlc/retros' ':!CHANGELOG.md' | head -40
Exit: 0
Output:
    .sdlc/config.toml:59:evidence = ["uv run --quiet --script .sdlc/evidence.py"]
    AGENTS.md:382:own `exit:` lines, by the rules `plugins/factory/scripts/evidence.py`'s docstring states, loaded
    docs/CONTRIBUTING.md:162:change's work was lost or one number given twice. `.sdlc/evidence.py` counts them per release
    plugins/factory/README.md:359:  `set -o pipefail`, a `! ` citation, a record never written) are `scripts/evidence.py`'s
    plugins/factory/README.md:901:lives in `scripts/evidence.py`, loaded and bound the same way. Its docstring is the evidence
    plugins/factory/scripts/factory.py:135:    """This module's own names, read when evidence.py, landing.py, run_state.py or autopilot.py
    plugins/factory/scripts/factory.py:144:    """`evidence.py`, beside this file: the evidence check (292), its docstring the rules, kept
    plugins/factory/scripts/factory.py:150:        "factory_evidence", Path(__file__).resolve().parent / "evidence.py"
    plugins/factory/scripts/factory.py:5698:# `run_state.py` gives `out["next"]` and holds it to this list and the table.
    plugins/factory/scripts/factory.py:9479:    """`run_state.py`, beside this file: the build loop's one reading (`loop_state()`) and the
    plugins/factory/scripts/factory.py:9483:        "factory_run_state", Path(__file__).resolve().parent / "run_state.py"
    tests/test_evidence.py:12:_spec = importlib.util.spec_from_file_location("sdlc_evidence_test", ROOT / ".sdlc" / "evidence.py")
    tests/test_evidence_record.py:987:    """292 R6: `mend_causes()` reads each evidence refusal's words from `evidence.py` itself, so
    tests/test_factory_park.py:338:    """Every value `run_state.py` assigns to `out["next"]`, alone or in a tuple assignment."""
    tests/test_factory_park.py:363:    run_state = ROOT / "plugins" / "factory" / "scripts" / "run_state.py"
    tests/test_skills.py:2358:    """112 R14: every step `loop_state()` (in `run_state.py`, 171) can name has a bullet in the
    tests/test_skills.py:2361:    source = (FACTORY / "scripts" / "run_state.py").read_text(encoding="utf-8")
    tests/test_windows.py:33:    REPO / "plugins" / "factory" / "scripts" / "evidence.py",

### Call 16

Command:
    grep -n "Parked on a host\|park\b\|parked.md\|SDLC-BUSY" plugins/factory/README.md | head -30; sed -n 890,910p plugins/factory/README.md
Exit: 0
Output:
    on its own, so it reads the register and the `Close` commits' trailers with copies of `sdlc.py`'s
    parsing, pinned by tests. For `fresh`, `upgrade`, landing, the seed path (`config`, `status
    --json`, `new` and `sync`) and autopilot (`new`, `status --json`, `config`) alone it runs the `sdlc.py` of its own version, beside it (`sdlc-path`: the clone's, or
    the cache's), so ship, base, upgrade, new and close have one implementation; another version is
    refused.

    Autopilot's own code (`autopilot`, its state, its loop, its holds and its budgets) lives in
    `scripts/autopilot.py`, loaded and bound the same way, so `[review] sensitive` can name it too.

    The evidence check (the session's calls read from its stream, the record `agent` writes, its
    redaction, a reply's citations, the refusals' words and `evidence_problems()`, the one judge)
    lives in `scripts/evidence.py`, loaded and bound the same way. Its docstring is the evidence
    rules: change a rule there, not here.

    The landing's own code (`land`, `land-check`, `train`, `resolve` and `land-verdicts`, the one place
    the factory commits) lives in `scripts/landing.py` beside it, which `factory.py` loads by path and
    binds to a live view of its own names; its docstring says where the line between the two falls.
    It is apart so a repo's `[review] sensitive` can name it, as this one's does, without naming the
    whole script: a change to the landing is reviewed in depth, a change elsewhere in `factory.py`
    needn't be.

### Call 17

Command:
    sed -n 255,270p plugins/factory/README.md; sed -n 375,395p AGENTS.md; grep -n "ready" plugins/factory/README.md | head
Exit: 0
Output:
    (`uncarried()`), an ESCALATE with no reason the script reads (`NO_REASON`, `unreasoned()`; a `-
    ESCALATED:` line in one pair of backticks is read unwrapped, `unwrapped()`, copied in
    `factory_records.py` and pinned), or a `verified.md` the script can't read, is the one stop a run
    mends, once a round for each role, a landing round counting as its own (`agent --task mend` or
    `--task land-mend`, recorded in `runs/mended`); a reply still unread after its mend is a `reask`
    stop, one fresh session of that role a round, the landing's counted apart, run only behind the
    person's yes (`--task reask` or `--task land-reask`, recorded there too, `reasked()`), and after it
    `hand`, shipped by hand. No agent but the builder runs `checks.md`
    (`test_no_agent_but_the_builder_runs_checks`). Only the current `decision.md` is ever a run's
    decision: an ESCALATE sent back for another build (`restart_state()`, `cmd_restart()`) is kept as
    65:  `/sdlc-factory:land` runs ship's and close's own code for one ready change or a batch, behind
    81:  a person      spec-writer drafts a Tier 2's spec                              a person, when ready:
    87:                approver: READY or ESCALATE → "ready to land"
    99:  the supervisor says it's ready to land. Ask it what's ready, and it lists every such change in
    106:  or what you checked). The approver files no look for a published interface you already approved
    113:- **`/sdlc-factory:land [NNN…]`**, from the main checkout: the ready
    147:  reviewer at its depth reads it before it lands; a builder that finds it already made edits
    322:  to the approver and escalate as above; a `- UNTESTABLE:` line for a requirement already moved
    380:  reviews it. `max_runs` already counts that round.
    449:A question you already answered is never asked again: a raise from the same role, of the same

### Call 18

Command:
    grep -noE "(^|[^A-Za-z0-9_.])(_park|busy_of|busy_line|park_fields|park_text|read_park|capped_park|park_now|_gate_busy|cmd_park|cmd_ready|ready|_until|_pause|_waits)\(\)" AGENTS.md plugins/factory/README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 19

Command:
    sed -n 237,281p tests/test_modules.py; sed -n 1,40p tests/test_factory_park.py; sed -n 440,500p tests/test_factory_park.py
Exit: 0
Output:
        _at(monkeypatch, T0 + timedelta(minutes=60))
        code, out = _run(capsys, factory.cmd_park, root, "008", False, True)
        assert code == 0 and out["cleared"] and not _parked(root).exists(), out
        code, out = _run(capsys, factory.cmd_park, root, "008", False, True)
        assert code == 0 and not out["cleared"], out


    def test_park_clear_removes_an_unvouched_record(tmp_path, capsys, monkeypatch) -> None:
        """229: a record the ledger never vouched for is no park, so `--clear` removes it before its
        deadline rather than refusing with no way out but an `rm`."""
        root = _busy_change(tmp_path)
        _at(monkeypatch, T0)
        _gate(root, capsys)
        path = _parked(root)
        path.write_text(path.read_text(encoding="utf-8").replace("ATTEMPTS: 1", "ATTEMPTS: 9"),
                        encoding="utf-8")  # fmt: skip
        _at(monkeypatch, T0 + timedelta(minutes=1))
        code, out = _run(capsys, factory.cmd_park, root, "008", False, True)
        assert code == 0 and out["cleared"] and not path.exists(), out
        assert out["parked"]["vouched"] is False

### Call 20

Command:
    sed -n 1,40p tests/test_factory_seed.py; sed -n 1071,1100p tests/test_factory_seed.py; grep -n "_run_check\|SDLC_CPUS" tests/test_factory_gate.py | head; sed -n 1,40p tests/test_factory_gate.py
Exit: 0
Output:
        FACTORY_PY,
        FULL,
        INTENT,
        NAME,
        PRESSURE_SAMPLES,
        ROOT,
        _build_report,
        _change,
        _commit_on_main,
        _escalated,
        _files,
        _fixed,
        _from_main,
        _gate,
        _gate_config,
        _git,
        _load,
        _main_moves,
        _on_main,
        _round,

### Call 21

Command:
    sed -n 1020,1060p tests/test_factory_gate.py
Exit: 0
Output:
        monkeypatch.setenv("SDLC_CPUS", "77")
        folder = root / ".sdlc" / "work" / NAME
        if how == "gate":
            _build_report(root, 1)
            code = factory.cmd_gate(root, "008")
        elif how == "check":
            code = factory.cmd_check(root, "008")
        else:
            (folder / "reviews" / "land-1").mkdir(parents=True)
            code = factory.cmd_gate(root, "008", True, build=True)
        assert code == 0, capfd.readouterr()
        assert seen.read_text(encoding="utf-8") == "9"


    @pytest.mark.portable
    @pytest.mark.parametrize(("system", "text", "pressure"), PRESSURE_SAMPLES)
    def test_pressure_is_read_from_each_platforms_text(system, text, pressure) -> None:
        """237 R6: macOS's level of 2 or more, Linux's PSI `some avg10` of 10 or more, else
        `MemAvailable` under a tenth of `MemTotal`, Windows' load of 90 or more; anything that won't
        parse, and any other platform, is no reading."""

### Call 22

Command:
    grep -n "^def _fill" -A 15 plugins/factory/scripts/factory.py
Exit: 0
Output:
    9045:def _fill(command: str, **values: object) -> str:
    9046-    """`command` with each `{key}` named in `values` replaced, and nothing else: a host's shell
    9047-    braces (`${HOME}`) stay as written."""
    9048-    for key, value in values.items():
    9049-        command = command.replace("{" + key + "}", str(value))
    9050-    return command
    9051-
    9052-
    9053-def _page_name(page: str) -> str:
    9054-    return re.sub(r"[^A-Za-z0-9._-]+", "-", page.strip("/")).strip("-") or "index"
    9055-
    9056-
    9057-def _stop(proc: subprocess.Popen) -> None:
    9058-    """Stop the process group `shots` started, and only it: its children with it, whatever they
    9059-    are, and never anything found by name or port."""
    9060-    if os.name == "nt":

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_autopilot.py")
    s = p.read_text(encoding="utf-8")
    old1 = """    `os.environ` into `LOOP_MARKERS`, where `loop_marker()` and `loop_env()` still find it and
        `agent_env()` never does; with neither set it changes nothing.\"\"\""""
    new1 = """    `os.environ` into `LOOP_MARKERS`, where `loop_marker()` and `loop_env()` still find it and
        `child_env()` never does; with neither set it changes nothing.\"\"\""""
    old2 = "        assert name not in factory.agent_env(tmp_path)\n"
    new2 = "        assert name not in factory.child_env() and name not in factory.child_env(2)\n"
    old3 = "    env = factory.agent_env(root)\n"
    new3 = '    env = factory.child_env(factory.load_config(root)[0]["gate_jobs"])\n'
    for o, n in ((old1, new1), (old2, new2), (old3, new3)):
        assert s.count(o) == 1, o
        s = s.replace(o, n)
    anchor = "\n\n@pytest.mark.portable\ndef test_an_agent_session_gets_the_share("
    new_test = '''


    @pytest.mark.portable
    def test_child_env_drops_the_markers_and_sets_the_share(monkeypatch) -> None:
        """293 R8: `child_env()` starts from `os.environ`, drops both loops' markers even while they
        are set there, sets `SDLC_CPUS` to the share of `jobs` over any value already set, and with no
        `jobs` leaves `SDLC_CPUS` as this process has it."""
        for name in MARKERS:
            monkeypatch.setenv(name, f"{name}-value")
        monkeypatch.setenv("SDLC_CPUS", "77")
        monkeypatch.setenv("SDLC_SOMETHING_ELSE", "kept")
        monkeypatch.setattr(factory.os, "process_cpu_count", lambda: 18, raising=False)
        shared, plain = factory.child_env(2), factory.child_env()
        for env in (shared, plain):
            assert not [n for n in MARKERS if n in env], env
            assert env["SDLC_SOMETHING_ELSE"] == "kept"
        assert (shared["SDLC_CPUS"], plain["SDLC_CPUS"]) == ("9", "77")
        assert all(n in factory.os.environ for n in MARKERS), "it never edits this environment"
        monkeypatch.delenv("SDLC_CPUS")
        assert "SDLC_CPUS" not in factory.child_env()'''
    assert s.count(anchor) == 1
    s = s.replace(anchor, new_test + anchor)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 24

Command:
    python3 - <<'EOF'
    import ast
    from pathlib import Path
    for f in ["factory.py","landing.py","autopilot.py","run_state.py","evidence.py"]:
        t = ast.parse(Path("plugins/factory/scripts", f).read_text())
        for top in t.body:
            for n in ast.walk(top):
                if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name) and n.func.value.id=="subprocess":
                    env = [ast.unparse(k.value) for k in n.keywords if k.arg=="env"]
                    print(f, getattr(top,"name","<top>"), n.func.attr, ast.unparse(n.args[0])[:40] if n.args else "", env)
    EOF
Exit: 0
Output:
    factory.py deleted_sides run ['git', '-C', str(root), 'ls-files', '-- []
    factory.py _run_setup run _sh(filled) []
    factory.py _stop run ['taskkill', '/T', '/F', '/PID', str(pro []
    factory.py _serve Popen _sh(record['serve']) []
    factory.py shots run _sh(command) []
    landing.py _land_commit run ['git', '-C', str(root), 'commit', '-q', []
    landing.py _status_entries run ['git', '-C', str(root), 'status', '--po []
    landing.py _z_listing run ['git', '-C', str(root), *args] []
    landing.py cmd_land_close run ['git', '-C', str(root), 'rebase', '-q', ["{**os.environ, 'GIT_EDITOR': 'true'}"]
    landing.py _tree_changed run ['git', '-C', str(root), 'diff', '--quie []
    landing.py _put_back run ['git', '-C', str(tree), 'reset', '-q',  []
    landing.py _run_one run [sys.executable, str(factory.FACTORY_SCR ['_run_env(main)']
    landing.py _run_group Popen [sys.executable, str(factory.FACTORY_SCR ['_run_env(main)']
    landing.py _rebase_settling run ['git', '-C', str(root), 'rebase', '-q', ['env']
    landing.py _rebase_settling run ['git', '-C', str(root), 'rebase', '--co ['env']
    landing.py _replay run ['git', '-C', str(root), 'show', f'{pre} []
    landing.py _replay run ['git', '-C', str(root), 'cat-file', 'bl []
    landing.py cmd_resolve run ['git', '-C', str(root), 'rebase', '--co ['env']
    autopilot.py run_step run [sys.executable, str(factory.FACTORY_SCR ['_env(main)']
    autopilot.py pushed run ['git', '-C', str(main), 'merge-base', ' []

### Call 25

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_every_host_command_gets_child_env tests/test_modules.py::test_one_env_builder tests/test_autopilot.py::test_child_env_drops_the_markers_and_sets_the_share tests/test_autopilot.py::test_take_markers_moves_both_markers_out_of_the_env tests/test_autopilot.py::test_an_agent_session_gets_the_share tests/test_factory_seed.py::test_setup_sees_no_marker_and_no_share tests/test_factory_gate.py::test_check_sees_no_marker 2>&1 | tail -15
Exit: 0
Output:
    E       assert (0, 'held 9') == (0, 'unset 9')
    E
    E         At index 1 diff: 'held 9' != 'unset 9'
    E         Use -v to get more diff

    tests/test_factory_gate.py:1063: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_every_host_command_gets_child_env - Assert...
    FAILED tests/test_modules.py::test_one_env_builder - AssertionError: assert '...
    FAILED tests/test_autopilot.py::test_child_env_drops_the_markers_and_sets_the_share
    FAILED tests/test_autopilot.py::test_take_markers_moves_both_markers_out_of_the_env[both-set]
    FAILED tests/test_autopilot.py::test_an_agent_session_gets_the_share - Attrib...
    FAILED tests/test_factory_seed.py::test_setup_sees_no_marker_and_no_share - A...
    FAILED tests/test_factory_gate.py::test_check_sees_no_marker - AssertionError...
    7 failed, 1 passed in 2.57s

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text(encoding="utf-8")
    edits = [
    ("""# The machine's share each host command and agent session is given (237): `SDLC_CPUS`, the usable
    # cores divided by the base branch's `gate_jobs`, so `gate_jobs` checks at once, each running one
    # worker per core it is given, fill the machine once rather than `gate_jobs` times. A host's check
    # may read it (`pytest -n "${SDLC_CPUS:-auto}"`) or ignore it. Set by the script over any value
    # already in the environment. `sdlc.py`'s hand gate keeps copies, pinned by
    # `tests/test_hand_gate.py`.""",
    """# The machine's share the check, the build and each agent session are given (237), by
    # `child_env()`: `SDLC_CPUS`, the usable cores divided by the base branch's `gate_jobs`, so
    # `gate_jobs` checks at once, each running one worker per core it is given, fill the machine once
    # rather than `gate_jobs` times. A host's check may read it (`pytest -n "${SDLC_CPUS:-auto}"`) or
    # ignore it. Set by the script over any value already in the environment. `sdlc.py`'s hand gate
    # keeps copies, pinned by `tests/test_hand_gate.py`."""),
    ("""def share_env(jobs: int) -> dict[str, str]:
        \"\"\"This environment with `SDLC_CPUS` set to the share of `jobs`.\"\"\"
        return {**os.environ, SDLC_CPUS: str(cpu_share(jobs))}
    """,
    """def child_env(jobs: int | None = None) -> dict[str, str]:
        \"\"\"The environment for every host command and agent session the factory starts (293): the
        check and the build, the worktree setup, the UI server, the screenshot command and `claude`.
        This one without the loops' markers (`AUTOPILOT_RUN_ENV`, `landing.TRAIN_RUN_ENV`), even when
        they are set here, so no host command or agent, nor anything it runs, is ever one of a loop's
        own children (216 R2); with `jobs`, `SDLC_CPUS` set to its share over any value already set
        (237 R3), and without, `SDLC_CPUS` as this process has it. `take_markers()` still guards what
        this doesn't reach: git and its hooks, and `sdlc.py`.\"\"\"
        markers = (AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV)
        env = {k: v for k, v in os.environ.items() if k not in markers}
        if jobs is not None:
            env[SDLC_CPUS] = str(cpu_share(jobs))
        return env
    """),
    ("""    `[commands] build` the same way for `gate --land --build`, once at a landing train's tip.
        Raises what `subprocess.run` raises.\"\"\"
        env = share_env(jobs)
        if capture:
            return subprocess.run(
                _sh(command), cwd=root, capture_output=True, encoding="utf-8", errors="replace",
                stdin=subprocess.DEVNULL, timeout=GATE_TIMEOUT, env=env,
            )  # fmt: skip
        return subprocess.run(
            _sh(command), cwd=root, stdin=subprocess.DEVNULL, timeout=GATE_TIMEOUT, env=env
        )""",
    """    `[commands] build` the same way for `gate --land --build`, once at a landing train's tip.
        Its environment is `child_env(jobs)`. Raises what `subprocess.run` raises.\"\"\"
        if capture:
            return subprocess.run(
                _sh(command), cwd=root, capture_output=True, encoding="utf-8", errors="replace",
                stdin=subprocess.DEVNULL, timeout=GATE_TIMEOUT, env=child_env(jobs),
            )  # fmt: skip
        return subprocess.run(
            _sh(command), cwd=root, stdin=subprocess.DEVNULL, timeout=GATE_TIMEOUT,
            env=child_env(jobs),
        )  # fmt: skip"""),
    ("""def agent_env(root: Path) -> dict[str, str]:
        \"\"\"The environment an agent session in `root` runs in: this one without the loops' markers
        (`AUTOPILOT_RUN_ENV`, `landing.TRAIN_RUN_ENV`), so no agent, and nothing it runs, is ever one
        of a loop's own children: `--by autopilot` and a train's in-loop steps stay the loops' alone
        (216 R2), whatever a session runs with its `Bash`; and with `SDLC_CPUS`, the share of the base
        branch's `gate_jobs` (237 R3), so a builder's own runs leave room for the gates beside it.\"\"\"
        markers = (AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV)
        env = share_env(load_config(root)[0]["gate_jobs"])
        return {k: v for k, v in env.items() if k not in markers}


    """, ""),
    ("""    reply. Text mode in UTF-8 whatever the locale, no shell, nothing read from stdin.\"\"\"
        try:
            done = subprocess.run(
                argv, cwd=cwd, capture_output=True, encoding="utf-8", errors="replace",
                stdin=subprocess.DEVNULL, timeout=AGENT_TIMEOUT, env=agent_env(cwd),
            )  # fmt: skip""",
    """    reply. Text mode in UTF-8 whatever the locale, no shell, nothing read from stdin. Its
        environment is `child_env()` with the share of the base branch's `gate_jobs`, so a builder's
        own runs leave room for the gates beside it, and `--by autopilot` and a train's in-loop steps
        stay the loops' alone, whatever a session runs with its `Bash`.\"\"\"
        try:
            done = subprocess.run(
                argv, cwd=cwd, capture_output=True, encoding="utf-8", errors="replace",
                stdin=subprocess.DEVNULL, timeout=AGENT_TIMEOUT,
                env=child_env(load_config(cwd)[0]["gate_jobs"]),
            )  # fmt: skip"""),
    ("""            _sh(filled), cwd=main, capture_output=True, encoding="utf-8", errors="replace",
                stdin=subprocess.DEVNULL, timeout=SETUP_TIMEOUT,
            )  # fmt: skip""",
    """            _sh(filled), cwd=main, capture_output=True, encoding="utf-8", errors="replace",
                stdin=subprocess.DEVNULL, timeout=SETUP_TIMEOUT, env=child_env(),
            )  # fmt: skip"""),
    ("""                _sh(record["serve"]), cwd=root, stdin=subprocess.DEVNULL, stdout=sink,
                    stderr=subprocess.STDOUT, **group,
                )  # fmt: skip""",
    """                _sh(record["serve"]), cwd=root, stdin=subprocess.DEVNULL, stdout=sink,
                    stderr=subprocess.STDOUT, env=child_env(), **group,
                )  # fmt: skip"""),
    ("""                        _sh(command), cwd=root, capture_output=True, encoding="utf-8",
                            errors="replace", stdin=subprocess.DEVNULL, timeout=SHOT_TIMEOUT,
                        )  # fmt: skip""",
    """                        _sh(command), cwd=root, capture_output=True, encoding="utf-8",
                            errors="replace", stdin=subprocess.DEVNULL, timeout=SHOT_TIMEOUT,
                            env=child_env(),
                        )  # fmt: skip"""),
    ]
    for o, n in edits:
        assert s.count(o) == 1, o[:80]
        s = s.replace(o, n)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    grep -n "share_env\|agent_env" plugins/factory/scripts/*.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 27

Command:
    git grep -n "share_env\|agent_env" -- ':!.sdlc/work' ; uv run --group dev pytest -q tests/test_modules.py::test_every_host_command_gets_child_env tests/test_modules.py::test_one_env_builder tests/test_autopilot.py::test_child_env_drops_the_markers_and_sets_the_share tests/test_autopilot.py::test_take_markers_moves_both_markers_out_of_the_env tests/test_autopilot.py::test_an_agent_session_gets_the_share tests/test_factory_seed.py::test_setup_sees_no_marker_and_no_share tests/test_factory_gate.py::test_check_sees_no_marker tests/test_factory_gate.py::test_the_gate_gives_its_check_the_share 2>&1 | tail -5
Exit: 0
Output:
    tests/test_modules.py:630:    `factory.py` defines it, and neither it nor a bound module defines `share_env` or
    tests/test_modules.py:631:    `agent_env`."""
    tests/test_modules.py:634:        old = {"share_env", "agent_env"} & _defined(_tree(path))
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........                                                              [100%]
    11 passed in 3.98s

### Call 28

Command:
    grep -l "factory.shots\|cmd_shots\|_serve" tests/*.py
Exit: 0
Output:
    tests/test_autopilot.py
    tests/test_board.py
    tests/test_factory_ui.py
    tests/test_modules.py
    tests/test_next_up.py
    tests/test_sdlc.py
    tests/test_skills.py
    tests/test_retro.py

### Call 29

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_ui.py tests/test_factory_seed.py tests/test_factory_agent.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 95%]
    ..........                                                               [100%]
    226 passed in 34.10s

### Call 30

Command:
    grep -n "^def command\|^def arg\|^def exclusive\|^class Command\|^COMMANDS" -A 14 plugins/factory/scripts/factory.py | head -70
Exit: 0
Output:
    186:def exclusive(*args: tuple, required: bool = False) -> tuple:
    187-    """A mutually exclusive group of `arg()`s, recorded for `_parser()` to make."""
    188-    return ("group", required, args)
    189-
    190-
    191:def command(name: str, about: str, *specs: tuple):
    192-    """Register the decorated adapter as command `name`, with its help line and its arguments in
    193-    the order its parser takes them. A name registered twice is refused as the script loads."""
    194-
    195-    def register(run):
    196-        if name in COMMANDS:
    197-            raise ValueError(f"command {name!r} is registered twice")
    198-        COMMANDS[name] = Command(run, about, specs)
    199-        return run
    200-
    201-    return register
    202-
    203-
    204-def _parser(description: str, required: bool) -> argparse.ArgumentParser:
    205-    """The script's parser, one subparser a registered command, in `HELP_ORDER` then the rest: the

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    s = p.read_text(encoding="utf-8")
    edits = [
    ('EVIDENCE_PY = ROOT / "plugins" / "factory" / "scripts" / "evidence.py"\n',
     'EVIDENCE_PY = ROOT / "plugins" / "factory" / "scripts" / "evidence.py"\nPARKING_PY = ROOT / "plugins" / "factory" / "scripts" / "parking.py"\n'),
    ("""}  # fmt: skip

    # 171 R7: `verdicts` and the records it writes""",
    """}  # fmt: skip

    # 293 R1: the park (the host's busy answer, the record and its two moves) and readiness.
    PARKING_NAMES = {
        "_park", "busy_of", "busy_line", "park_fields", "park_text", "read_park", "capped_park",
        "park_now", "_gate_busy", "cmd_park",
        "cmd_ready", "ready",
    }  # fmt: skip

    # 171 R7: `verdicts` and the records it writes"""),
    ("""        [RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY],
            id="landing",""",
    """        [RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY],
            id="landing","""),
    ("""        [LANDING_PY, EVIDENCE_PY],
            id="run_state",""",
    """        [LANDING_PY, EVIDENCE_PY, PARKING_PY],
            id="run_state","""),
    ("""        [LANDING_PY, RUN_STATE_PY, EVIDENCE_PY],
            id="autopilot",""",
    """        [LANDING_PY, RUN_STATE_PY, EVIDENCE_PY, PARKING_PY],
            id="autopilot","""),
    ("""        [LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY],
            id="evidence",
        ),
    ]""",
    """        [LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, PARKING_PY],
            id="evidence",
        ),
        pytest.param(
            FACTORY_PY,
            PARKING_PY,
            "parking",
            "factory",
            PARKING_NAMES,
            [LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY],
            id="parking",
        ),
    ]"""),
    ("""        pytest.param(FACTORY_PY, EVIDENCE_PY, EVIDENCE_NAMES, id="evidence"),
        ],
    )
    def test_the_named_code_lives_in_its_module(""",
    """        pytest.param(FACTORY_PY, EVIDENCE_PY, EVIDENCE_NAMES, id="evidence"),
            pytest.param(FACTORY_PY, PARKING_PY, PARKING_NAMES, id="parking"),
        ],
    )
    def test_the_named_code_lives_in_its_module("""),
    ("""    assert factory.evidence.factory.__dict__ is vars(factory)
    """,
    """    assert factory.evidence.factory.__dict__ is vars(factory)
        assert factory.parking.factory.__dict__ is vars(factory)
    """),
    ("""        pytest.param(EVIDENCE_PY, "factory", id="evidence"),
        ],
    )
    def test_the_modules_read_nothing_while_loading(""",
    """        pytest.param(EVIDENCE_PY, "factory", id="evidence"),
            pytest.param(PARKING_PY, "factory", id="parking"),
        ],
    )
    def test_the_modules_read_nothing_while_loading("""),
    ("""    "path", [FACTORY_PY, LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY], ids=lambda p: p.name
    )""",
    """    "path",
        [FACTORY_PY, LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY],
        ids=lambda p: p.name,
    )"""),
    ("FACTORY_SCRIPTS = [FACTORY_PY, LANDING_PY, AUTOPILOT_PY, RUN_STATE_PY, EVIDENCE_PY]",
     "FACTORY_SCRIPTS = [FACTORY_PY, LANDING_PY, AUTOPILOT_PY, RUN_STATE_PY, EVIDENCE_PY, PARKING_PY]"),
    ("    assert records.read_park(text) == factory.read_park(text)\n",
     "    assert records.read_park(text) == factory.parking.read_park(text)\n"),
    ("    assert records.read_park(factory.park_text(fields, [\"n\"])) == {**fields, \"notes\": [\"n\"]}\n",
     "    assert records.read_park(factory.parking.park_text(fields, [\"n\"])) == {**fields, \"notes\": [\"n\"]}\n"),
    ("""            assert ours == factory.capped_park(given, {"park": {"deadline": minutes}}), given""",
    """            theirs = factory.parking.capped_park(given, {"park": {"deadline": minutes}})
                assert ours == theirs, given"""),
    ("""def test_run_state_defines_no_constant() -> None:""",
    '''def test_the_park_and_readiness_live_in_parking() -> None:
        """293 R1, by its own name: every park and readiness name is `parking.py`'s, and `factory.py`
        keeps none of them."""
        test_the_named_code_lives_in_its_module(FACTORY_PY, PARKING_PY, PARKING_NAMES)


    def test_parking_defines_no_constant() -> None:
        """293 R4: every constant, regex and path the park reads stays in `factory.py`, where
        `test_every_shared_name_is_the_factorys` compares `factory_records.py`'s copies; the module's
        one top-level assignment is its binding."""
        assigned = [
            ast.unparse(node)
            for node in _tree(PARKING_PY).body
            if isinstance(node, ast.Assign | ast.AnnAssign | ast.AugAssign)
        ]
        assert assigned == ["factory = None"], assigned


    def test_park_and_ready_stay_factory_commands() -> None:
        """293 R5: `park` and `ready` stay in `factory.py`'s registry, each adapter defined there with
        its arguments and help line, so the retrospective's `surface` still reads both."""
        assert {"cli_park", "cli_ready"} <= _defined(_tree(FACTORY_PY))
        factory = _load("factory_park_commands", FACTORY_PY)
        park, ready = factory.COMMANDS["park"], factory.COMMANDS["ready"]
        assert (park.run, ready.run) == (factory.cli_park, factory.cli_ready)
        assert park.about == "wait out a parked change's retry, or clear a park past its deadline"
        assert ready.about == "the changes ready to land, in the order to land them"
        assert ready.specs == ()
        (kind, names, _), (group, required, options) = park.specs
        assert (kind, names, group, required) == ("arg", ("id",), "group", True)
        assert [o[1] for o in options] == [("--wait",), ("--clear",)]
        assert [o[2]["help"] for o in options] == [
            "until its retry or deadline; writes nothing",
            "remove an expired runs/parked.md",
        ]


    def test_the_parking_docstring_holds_the_rules() -> None:
        """293 R11: the module's docstring is the park's and `ready`'s contract."""
        doc = " ".join((ast.get_docstring(_tree(PARKING_PY)) or "").split())
        rules = ("[park] exit", "SDLC-BUSY-RESOURCE", "SDLC-BUSY-UNTIL", "runs/parked.md", "deadline",
                 "retry", "park --wait", "park --clear", "stage: test", "depends_on:")  # fmt: skip
        missing = [rule for rule in rules if rule not in doc]
        assert not missing, f"parking.py's docstring lacks {missing}"


    def test_run_state_defines_no_constant() -> None:'''),
    ("""# Decisions as an approver writes them: one with the section, one without, and one where the""",
    '''def test_the_park_records_names_stay_pinned() -> None:
        """293 R4: the park record's names stay among those `test_every_shared_name_is_the_factorys`
        compares, so none of `factory_records.py`'s copies drops out of the pin."""
        records = _load("factory_records_park_pins", RECORDS_PY)
        factory = _load("factory_park_pins_theirs", FACTORY_PY)
        shared = {
            name
            for name in set(vars(records)) & set(vars(factory))
            if not name.startswith("__") and _comparable(getattr(records, name))
        }
        park = {"PARKED", "PARKED_RE", "RESOURCE_RE", "HOLDER_RE", "RETRY_RE", "DEADLINE_RE",
                "ATTEMPTS_RE", "NOTE_RE"}  # fmt: skip
        assert park <= shared, f"no longer pinned: {sorted(park - shared)}"


    # Decisions as an approver writes them: one with the section, one without, and one where the'''),
    ]
    for o, n in edits:
        assert s.count(o) == 1, o[:90]
        s = s.replace(o, n)
    p.write_text(s, encoding="utf-8", newline="\n")

    w = Path("tests/test_windows.py")
    t = w.read_text(encoding="utf-8")
    o = '    REPO / "plugins" / "factory" / "scripts" / "evidence.py",\n'
    assert t.count(o) == 1
    t = t.replace(o, o + '    REPO / "plugins" / "factory" / "scripts" / "parking.py",\n')
    o2 = "\n\ndef test_no_script_imports_a_one_platform_module_at_the_top() -> None:"
    assert t.count(o2) == 1
    t = t.replace(o2, '''


    def test_every_factory_module_is_a_windows_script() -> None:
        """293 R13: the park's module is held to the Windows rules with the rest of the factory."""
        assert REPO / "plugins" / "factory" / "scripts" / "parking.py" in SCRIPTS''' + o2)
    w.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_modules.py tests/test_windows.py -k "parking or park or windows_script or child_env or env_builder" 2>&1 | tail -22
Exit: 0
Output:
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[parking]
    FAILED tests/test_modules.py::test_the_modules_are_loaded_by_path[parking] - ...
    FAILED tests/test_modules.py::test_the_modules_read_nothing_while_loading[parking]
    FAILED tests/test_modules.py::test_the_factory_never_loads_sdlc_py[parking.py]
    FAILED tests/test_modules.py::test_every_host_command_gets_child_env - FileNo...
    FAILED tests/test_modules.py::test_one_env_builder - FileNotFoundError: [Errn...
    FAILED tests/test_modules.py::test_both_park_readers_read_a_record_alike[PARKED: gate\nROUND: 1\nRESOURCE: staging db\nHOLDER: 219-other\nSINCE: 2026-11-21T15:00:00Z\nRETRY: 2026-11-21T15:05:00Z\nDEADLINE: 2026-11-21T16:00:00Z\nATTEMPTS: 2\
    FAILED tests/test_modules.py::test_both_park_readers_read_a_record_alike[PARKED: gate\nROUND: \nRESOURCE: x\nHOLDER: y\nSINCE: 2026-11-21T15:00:00Z\nRETRY: 2026-11-21T15:05:00Z\nDEADLINE: 2026-11-21T16:00:00Z\nATTEMPTS: 1\n]
    FAILED tests/test_modules.py::test_both_park_readers_read_a_record_alike[PARKED: review\nROUND: 1\n]
    FAILED tests/test_modules.py::test_both_park_readers_read_a_record_alike[PARKED: gate\nROUND: 1\nRESOURCE: x\n]
    FAILED tests/test_modules.py::test_both_park_readers_read_a_record_alike[] - ...
    FAILED tests/test_modules.py::test_park_records_read_back_what_the_factory_writes
    FAILED tests/test_modules.py::test_both_park_caps_cut_a_record_alike[1] - Att...
    FAILED tests/test_modules.py::test_both_park_caps_cut_a_record_alike[30] - At...
    FAILED tests/test_modules.py::test_both_park_caps_cut_a_record_alike[60] - At...
    FAILED tests/test_modules.py::test_both_park_caps_cut_a_record_alike[1440] - ...
    FAILED tests/test_windows.py::test_every_text_subprocess_names_its_encoding[parking.py]
    FAILED tests/test_windows.py::test_no_shell_true_anywhere[parking.py] - FileN...
    FAILED tests/test_windows.py::test_every_file_written_is_lf[parking.py] - Fil...
    23 failed, 4 passed, 193 deselected in 1.07s

### Call 32

Command:
    python3 - <<'EOF'
    import re
    from pathlib import Path
    moved = ["_park","busy_of","busy_line","park_fields","park_text","read_park","capped_park","park_now","_gate_busy","cmd_park","cmd_ready","ready","_until","_pause","_waits"]
    rx = re.compile(r"(?<![\w.])factory\.(" + "|".join(moved) + r")\b(?!\.)")
    for f in ["test_factory_park.py","test_factory_gate.py","test_factory_decisions.py","test_autopilot.py","test_train.py","test_board.py","test_hand_gate.py"]:
        p = Path("tests", f)
        s = p.read_text(encoding="utf-8")
        s2, n = rx.subn(r"factory.parking.\1", s)
        s2, m = re.subn(r'setattr\(factory, "_pause"', 'setattr(factory.parking, "_pause"', s2)
        print(f, n, m)
        p.write_text(s2, encoding="utf-8", newline="\n")
    EOF
    git diff --stat tests/
Exit: 0
Output:
    test_factory_park.py 17 1
    test_factory_gate.py 2 0
    test_factory_decisions.py 3 0
    test_autopilot.py 2 0
    test_train.py 1 0
    test_board.py 3 0
    test_hand_gate.py 1 0
     tests/test_autopilot.py         |  30 +++++--
     tests/test_board.py             |   6 +-
     tests/test_factory_decisions.py |   6 +-
     tests/test_factory_gate.py      |  15 +++-
     tests/test_factory_park.py      |  36 ++++----
     tests/test_factory_seed.py      |  11 +++
     tests/test_hand_gate.py         |   2 +-
     tests/test_modules.py           | 177 ++++++++++++++++++++++++++++++++++++++--
     tests/test_train.py             |   2 +-
     tests/test_windows.py           |   6 ++
     10 files changed, 250 insertions(+), 41 deletions(-)

### Call 33

Command:
    mkdir -p /tmp/b293 && cat > /tmp/b293/extract.py <<'EOF'
    import ast, builtins, sys
    from pathlib import Path
    src = Path("plugins/factory/scripts/factory.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    lines = src.splitlines(keepends=True)
    order = ["_park", "busy_of", "_until", "park_fields", "park_text", "read_park", "capped_park",
             "park_now", "busy_line", "_gate_busy", "_pause", "cmd_park", "_waits", "cmd_ready", "ready"]
    moved = set(order)
    imported = set()
    globals_ = set()
    for node in tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            for a in node.names:
                imported.add((a.asname or a.name).split(".")[0])
        elif isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            globals_.add(node.name)
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            for t in (node.targets if isinstance(node, ast.Assign) else [node.target]):
                for n in ast.walk(t):
                    if isinstance(n, ast.Name):
                        globals_.add(n.id)
    funcs = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
    used_imports, out, spans = set(), [], []
    for name in order:
        fn = funcs[name]
        start = (fn.decorator_list[0].lineno if fn.decorator_list else fn.lineno) - 1
        end = fn.end_lineno
        spans.append((start, end, name))
        local = {a.arg for a in ast.walk(fn.args) if isinstance(a, ast.arg)}
        for n in ast.walk(fn):
            if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store):
                local.add(n.id)
            if isinstance(n, (ast.FunctionDef,)) and n is not fn:
                local.add(n.name)
        reps = []
        for n in ast.walk(fn):
            if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load):
                if n.id in moved or n.id in local:
                    continue
                if n.id in imported:
                    used_imports.add(n.id); continue
                if n.id in globals_:
                    reps.append((n.lineno, n.col_offset, n.id))
                elif not hasattr(builtins, n.id):
                    print("UNKNOWN", name, n.id, file=sys.stderr)
        seg = lines[start:end]
        for lineno, col, ident in sorted(reps, reverse=True):
            i = lineno - 1 - start
            seg[i] = seg[i][:col] + "factory." + seg[i][col:]
        out.append("".join(seg))
    print("IMPORTS", sorted(used_imports), file=sys.stderr)
    Path("/tmp/b293/body.py").write_text("\n\n".join(out), encoding="utf-8")
    Path("/tmp/b293/spans.txt").write_text("\n".join(f"{a} {b} {c}" for a, b, c in spans), encoding="utf-8")
    EOF
    python3 /tmp/b293/extract.py && cat /tmp/b293/spans.txt && grep -o "factory\.[A-Za-z_]*" /tmp/b293/body.py | sort | uniq -c
Exit: 0
Output:
       1 factory.frontmatter
       1 factory.HOLDER_RE
       1 factory.load_config
       1 factory.names_change
       1 factory.NOTE_RE
       1 factory.PARK_MINUTES
       1 factory.PARK_POLL
       5 factory.PARKED
       1 factory.PARKED_RE
       1 factory.read_decision
       1 factory.RESOURCE_RE
       1 factory.RETRY_RE
       1 factory.ROUND_RE
       1 factory.run_cost
       1 factory.run_state
       1 factory.SINCE_RE
       1 factory.UNTIL_RE
       2 factory.vouched
       1 factory.work_rel
       1 factory.worktrees

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    lines = p.read_text(encoding="utf-8").splitlines(keepends=True)
    spans = [tuple(l.split()) for l in Path("/tmp/b293/spans.txt").read_text().splitlines()]
    for start, end, name in sorted(((int(a), int(b), c) for a, b, c in spans), reverse=True):
        # drop the function and the two blank lines after it
        j = end
        while j < len(lines) and lines[j].strip() == "" and j < end + 2:
            j += 1
        del lines[start:j]
    p.write_text("".join(lines), encoding="utf-8", newline="\n")
    EOF
    git diff --stat plugins/factory/scripts/factory.py
Exit: 0
Output:
     plugins/factory/scripts/factory.py | 346 ++++---------------------------------
     1 file changed, 33 insertions(+), 313 deletions(-)

### Call 35

Command:
    cat > /tmp/b293/head.py <<'EOF'
    """parking — the factory's park and its readiness list, apart from `factory.py` (293).

    A host whose check needs something one change at a time may use says so with the base branch's
    `[park] exit` (`_park()`, a code from 2 to 255, unset by default, so nothing parks): a check that
    exits with exactly that code is answered busy (`busy_of()`). It may print any of
    `SDLC-BUSY-RESOURCE:`, `SDLC-BUSY-HOLDER:` and `SDLC-BUSY-UNTIL:`, the last line of each kind
    counting; each is made one line, every C0 and C1 control character dropped, its paths marked as
    placeholders, and cut to `BUSY_CUT` characters, marked before the cut. `RESOURCE` and `HOLDER` are
    `unknown` when not given. `UNTIL` is a UTC time (`YYYY-MM-DDTHH:MM:SSZ`) or whole minutes from now,
    and sets only the next retry, never the deadline; one that reads as neither is a note, and the
    retry is `[park] retry`'s.

    A build round's busy gate, with the tree as the check found it, records no attempt and parks the
    change in `runs/parked.md` (`_gate_busy()`), vouched to the records ledger before it is written:
    what is held, by whom, since when, the retry, the deadline and the attempts, then a `- NOTE:` line
    each (`park_text()`, `read_park()`). The retry is the host's `UNTIL`, else `[park] retry` minutes
    on, never under a minute from now nor past the deadline. The deadline is `[park] deadline` minutes
    after the first busy answer of that step and round; a re-park of the same step and round keeps it
    and its start, cut to the base branch's (`park_fields()`), and every reading cuts it again to
    `SINCE` plus the base branch's `[park] deadline`, whatever the file says (`capped_park()`), so a
    change can't give its own park a longer one. A record the ledger never vouched for is no park.

    A park ends at the next attempt that isn't busy, which `gate` removes it on; by `verdicts
    --record` once it is stale; and by `park --clear`, which removes one past its deadline, or one
    never vouched for, and refuses a live one (`cmd_park()`). `park --wait` writes nothing: it reads
    the record every `PARK_POLL` seconds until its retry, its deadline, or `[park] deadline` minutes
    from when it began, whichever comes first, or until the record is gone, then prints the reading
    `verdicts` gives. A gate that waited past `SLOT_WAIT` for a slot parks on `SLOT_BUSY`, and one
    that waited out the machine's memory on `MEMORY_BUSY`, with or without `[park] exit`. A landing's
    busy gate writes nothing and gives a `problem` naming what is held, which stops the train rather
    than ejecting or parking.

    `ready` lists the changes ready to land (`ready()`, `cmd_ready()`): each open worktree's change at
    `stage: test`, or `shipped` with its worktree still open (a landing stopped after its commit), with
    a decision, its `depends_on:`, what its agent runs cost and the other ready changes its diff shares
    a path with (`overlaps`). They are ordered by id, each after what it depends on among them; a cycle
    is broken by id, and the overlaps say why.

    The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
    here when it is one of the park's or readiness's named entries or only code here calls it;
    anything `factory.py` or another of its modules also calls stays there. So `factory.py` keeps every
    constant, regex and path this code reads (`factory_records.py`'s copies of `PARKED` and its regexes
    are pinned against `factory.py`'s globals), the clock (`_clock()`, `_stamp_time()`, `_stamp_of()`),
    and the `park` and `ready` commands' adapters in its registry.

    `factory.py` loads this file by path and binds `factory` here to a live view of its own names right
    after, as it does `landing.py` (the factory never imports `sdlc.py`, and neither does this file).
    Every name this code shares with the rest of the script is read as `factory.<name>` when it runs,
    so a test's stand-in on the loaded `factory` module (its `_clock`) reaches it; `factory.py` calls
    `parking.<name>`, its modules `factory.parking.<name>`, and the tests `factory.parking.<name>`.
    `factory` is unbound while this file loads, so nothing evaluated at load may read it.
    """

    from __future__ import annotations

    import re
    import sys
    import time
    from datetime import datetime, timedelta
    from pathlib import Path

    factory = None  # factory.py's own names, bound by factory.py right after it loads this file


    EOF
    cat /tmp/b293/head.py /tmp/b293/body.py > plugins/factory/scripts/parking.py && echo >> plugins/factory/scripts/parking.py && tail -5 plugins/factory/scripts/parking.py && grep -n "SLOT_WAIT\b" plugins/factory/scripts/factory.py | head -3
Exit: 0
Output:
            pick = free[0] if free else left[0]  # a cycle: by id, and the overlaps say why
            order.append(pick)
            left.remove(pick)
        return order

    384:SLOT_WAIT = 2 * GATE_TIMEOUT
    4551:    """`gate_slot()` waited `SLOT_WAIT` seconds with every slot held: `waited`, the seconds."""
    4559:    """`gate_slot()` found a slot free but the machine still short of memory at `SLOT_WAIT`

### Call 36

Command:
    cd <path-to-clone>/.claude/worktrees/293-park-module-and-child-env/plugins/factory/scripts && grep -nE "(?<![.\w])?\b(_park|busy_of|busy_line|park_fields|park_text|read_park|capped_park|park_now|_gate_busy|cmd_park|cmd_ready|_until|_pause|_waits)\b|[^.\w]ready\(" factory.py | grep -v "^\s*#"; grep -n "factory\.\(read_park\|capped_park\|ready\)\b" run_state.py landing.py
Exit: 0
Output:
    ugrep: error: error at position 6
    (?m)(?<![.\w])?\b(_park|busy_of|busy_line|park_fields|park_text|read_park|cappe
          \___invalid syntax


    run_state.py:423:    (`factory.capped_park()`) and `expired` once `now` reaches it, when it is a problem too."""
    run_state.py:429:        park = factory.read_park(path.read_text(encoding="utf-8"))
    run_state.py:436:    park = factory.capped_park(park, cfg)
    landing.py:950:        for r in factory.ready(root)
    landing.py:2453:        r for r in factory.ready(main) if any(factory.names_change(r["change"], i) for i in idents)

### Call 37

Command:
    grep -nwE "_park|busy_of|busy_line|park_fields|park_text|read_park|capped_park|park_now|_gate_busy|cmd_park|cmd_ready|_until|_pause|_waits|ready" factory.py | grep -E "\b(_park|busy_of|busy_line|park_fields|park_text|read_park|capped_park|park_now|_gate_busy|cmd_park|cmd_ready|_until|_pause|_waits|ready)\(" 
Exit: 0
Output:
    272:    # A host resource the check waits on (222), the base branch's alone (`_park()`): the exit code
    652:    cfg["park"], park_warnings = _park(root)
    1884:    out["parked"] = park_now(root, folder, cfg, _clock()) if purpose == "build" else None
    4771:# `sdlc`'s `factory_records.py` keeps copies of these and of `read_park()`, pinned by tests.
    4847:        busy = busy_of(done.returncode, (done.stdout or "") + (done.stderr or ""), cfg, root)
    4849:            print(f"{folder.name}: {busy_line(busy)}", file=sys.stderr, flush=True)
    4930:        busy = busy_of(code, output, cfg, root)
    4935:        return _gate_busy(root, folder, n, busy, cfg, land)
    5002:    return cmd_park(root, args.id, args.wait, args.clear)
    7068:    return cmd_ready(root)

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("factory.py")
    s = p.read_text(encoding="utf-8")
    edits = [
    ("(`_park()`): the exit code", "(`parking._park()`): the exit code"),
    ("    cfg[\"park\"], park_warnings = _park(root)\n", "    cfg[\"park\"], park_warnings = parking._park(root)\n"),
    ("    out[\"parked\"] = park_now(root, folder, cfg, _clock()) if purpose", "    out[\"parked\"] = parking.park_now(root, folder, cfg, _clock()) if purpose"),
    ("# `sdlc`'s `factory_records.py` keeps copies of these and of `read_park()`, pinned by tests.",
     "# `sdlc`'s `factory_records.py` keeps copies of these and of `parking.read_park()`, pinned by tests.\n# The park's rules are `parking.py`'s docstring."),
    ("        busy = busy_of(done.returncode, (done.stdout or \"\") + (done.stderr or \"\"), cfg, root)",
     "        busy = parking.busy_of(done.returncode, (done.stdout or \"\") + (done.stderr or \"\"), cfg, root)"),
    ("            print(f\"{folder.name}: {busy_line(busy)}\", file=sys.stderr, flush=True)",
     "            print(f\"{folder.name}: {parking.busy_line(busy)}\", file=sys.stderr, flush=True)"),
    ("        busy = busy_of(code, output, cfg, root)", "        busy = parking.busy_of(code, output, cfg, root)"),
    ("        return _gate_busy(root, folder, n, busy, cfg, land)", "        return parking._gate_busy(root, folder, n, busy, cfg, land)"),
    ("    return cmd_park(root, args.id, args.wait, args.clear)", "    return parking.cmd_park(root, args.id, args.wait, args.clear)"),
    ("    return cmd_ready(root)\n", "    return parking.cmd_ready(root)\n"),
    ('''    """This module's own names, read when evidence.py, landing.py, run_state.py or autopilot.py
        uses them''', '''    """This module's own names, read when evidence.py, landing.py, run_state.py, autopilot.py or
        parking.py uses them'''),
    ('''run_state = _load_run_state()
    ''', '''run_state = _load_run_state()


    def _load_parking():
        """`parking.py`, beside this file: the park (the host's busy answer, `runs/parked.md`, `park`)
        and the readiness list (`ready`), its docstring their rules, kept apart so a change to them
        needn't reopen this whole file. Loaded by path, never imported, and bound to a live view of
        this module's globals as `factory`."""
        spec = importlib.util.spec_from_file_location(
            "factory_parking", Path(__file__).resolve().parent / "parking.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.factory = _Names(globals())
        return mod


    parking = _load_parking()
    '''),
    ]
    for o, n in edits:
        assert s.count(o) == 1, o[:80]
        s = s.replace(o, n)
    p.write_text(s, encoding="utf-8", newline="\n")
    r = Path("run_state.py"); t = r.read_text(encoding="utf-8")
    t = t.replace("factory.capped_park", "factory.parking.capped_park").replace("factory.read_park", "factory.parking.read_park")
    t = t.replace("(`_gate_state()`, `read_gate()`) and the park in front of it (`_park_state()`).",
                  "(`_gate_state()`, `read_gate()`) and the park in front of it (`_park_state()`), read with\n`parking.py`'s reader.")
    r.write_text(t, encoding="utf-8", newline="\n")
    l = Path("landing.py"); u = l.read_text(encoding="utf-8")
    assert u.count("factory.ready(") == 2
    u = u.replace("factory.ready(", "factory.parking.ready(")
    l.write_text(u, encoding="utf-8", newline="\n")
    EOF
    sed -n 1,12p run_state.py | tail -5; cd ../../.. && uv run --group dev ruff format plugins/factory/scripts tests && uv run --group dev ruff check plugins/factory/scripts tests
Exit: 1
Output:
    3589 |     out, _ = _status(repo, monkeypatch, capsys)
         |

    SIM300 [*] Yoda condition detected
       --> tests/test_modules.py:693:12
        |
    691 |                 wrong.append(f"{path.name}:{call.lineno} in {function}")
    692 |     assert not wrong, f"these start a child without child_env(): {wrong}"
    693 |     assert HOST_CHILDREN <= given, f"no child_env() in {sorted(HOST_CHILDREN - given)}"
        |            ^^^^^^^^^^^^^^^^^^^^^^
    help: Rewrite as `given >= HOST_CHILDREN`
        |
    692 |     assert not wrong, f"these start a child without child_env(): {wrong}"
        -     assert HOST_CHILDREN <= given, f"no child_env() in {sorted(HOST_CHILDREN - given)}"
    693 +     assert given >= HOST_CHILDREN, f"no child_env() in {sorted(HOST_CHILDREN - given)}"
    694 |
        |

    Found 9 errors.
    [*] 2 fixable with `--fix`.

### Call 39

Command:
    cd <path-to-clone>/.claude/worktrees/293-park-module-and-child-env && python3 - <<'EOF'
    from pathlib import Path
    def ed(path, pairs):
        p = Path(path); s = p.read_text(encoding="utf-8")
        for o, n in pairs:
            assert s.count(o) == 1, (path, o[:70]); s = s.replace(o, n)
        p.write_text(s, encoding="utf-8", newline="\n")
    ed("plugins/factory/scripts/factory.py", [
    ("from datetime import UTC, date, datetime, timedelta\n", "from datetime import UTC, date, datetime\n"),
    ('''    """This module's own names, read when evidence.py, landing.py, run_state.py, autopilot.py or
        parking.py uses them, so a test's stand-in reaches it. The factory's own, as `sdlc.py`'s is its: the
        factory never imports `sdlc.py`."""''',
    '''    """This module's own names, read when evidence.py, landing.py, run_state.py, autopilot.py or
        parking.py uses them, so a test's stand-in reaches it. The factory's own, as `sdlc.py`'s is
        its: the factory never imports `sdlc.py`."""'''),
    ('''    # A host resource the check waits on (222), the base branch's alone (`parking._park()`): the exit code
        # meaning "busy", opt-in with no default; how many minutes a park may last; and how many
        # minutes to wait before asking again when the host names no `SDLC-BUSY-UNTIL`.''',
    '''    # A host resource the check waits on (222), the base branch's alone (`parking._park()`): the
        # exit code meaning "busy", opt-in with no default; how many minutes a park may last; and how
        # many minutes to wait before asking again when the host names no `SDLC-BUSY-UNTIL`.'''),
    ])
    ed("plugins/factory/scripts/parking.py", [
    ('''        "since": factory._stamp_of(since), "retry": factory._stamp_of(retry), "deadline": factory._stamp_of(deadline),''',
    '''        "since": factory._stamp_of(since), "retry": factory._stamp_of(retry),
            "deadline": factory._stamp_of(deadline),'''),
    ('''    keys = {"round": factory.ROUND_RE, "resource": factory.RESOURCE_RE, "holder": factory.HOLDER_RE, "since": factory.SINCE_RE,
                "retry": factory.RETRY_RE, "deadline": factory.DEADLINE_RE, "attempts": factory.ATTEMPTS_RE}  # fmt: skip''',
    '''    keys = {"round": factory.ROUND_RE, "resource": factory.RESOURCE_RE,
                "holder": factory.HOLDER_RE, "since": factory.SINCE_RE, "retry": factory.RETRY_RE,
                "deadline": factory.DEADLINE_RE, "attempts": factory.ATTEMPTS_RE}  # fmt: skip'''),
    ])
    ed("plugins/factory/scripts/run_state.py", [
    ('''    build (`waiting`), stale, passed over; else the park, its deadline cut to the base branch's
        (`factory.parking.capped_park()`) and `expired` once `now` reaches it, when it is a problem too."""''',
    '''    build (`waiting`), stale, passed over; else the park, its deadline cut to the base branch's
        (`factory.parking.capped_park()`) and `expired` once `now` reaches it, when it is a problem
        too."""'''),
    ('''(`_gate_state()`, `read_gate()`) and the park in front of it (`_park_state()`), read with
    `parking.py`'s reader. What a round
    changed (`reworked()`) and a round only answers wrote (`answer_round()`) are `factory.py`'s, since
    it reads them too.''',
    '''(`_gate_state()`, `read_gate()`) and the park in front of it (`_park_state()`), read with
    `parking.py`'s reader. What a round changed (`reworked()`) and a round only answers wrote
    (`answer_round()`) are `factory.py`'s, since it reads them too.'''),
    ])
    ed("tests/test_board.py", [
    ('''    _write(folder / factory.PARKED, factory.parking.park_text({**park, "deadline": "2020-01-01T01:00:00Z"},
                                                          []))  # fmt: skip''',
    '''    _write(folder / factory.PARKED,
               factory.parking.park_text({**park, "deadline": "2020-01-01T01:00:00Z"}, []))  # fmt: skip'''),
    ])
    ed("tests/test_modules.py", [("    assert HOST_CHILDREN <= given, f", "    assert given >= HOST_CHILDREN, f")])
    EOF
    uv run --group dev ruff format plugins/factory/scripts tests 2>/dev/null; uv run --group dev ruff check plugins/factory/scripts tests 2>/dev/null; git diff --stat
Exit: 0
Output:
    12 | …(an agent's edit of `decisions.md` or
    13 | …d/round-<N>.answered.md`) and the vouched
       |

    Found 1 error.
     plugins/factory/scripts/factory.py   | 398 ++++++-----------------------------
     plugins/factory/scripts/landing.py   |   6 +-
     plugins/factory/scripts/run_state.py |  13 +-
     tests/test_autopilot.py              |  30 ++-
     tests/test_board.py                  |   8 +-
     tests/test_factory_decisions.py      |   8 +-
     tests/test_factory_gate.py           |  15 +-
     tests/test_factory_park.py           |  36 ++--
     tests/test_factory_seed.py           |  11 +
     tests/test_hand_gate.py              |   2 +-
     tests/test_modules.py                | 177 +++++++++++++++-
     tests/test_train.py                  |   2 +-
     tests/test_windows.py                |   6 +
     13 files changed, 333 insertions(+), 379 deletions(-)
    [This command modified 3 files you've previously read: tests/test_modules.py, plugins/factory/scripts/factory.py, tests/test_board.py. Call Read before editing.]

### Call 40

Command:
    uv run --group dev ruff check plugins/factory/scripts tests 2>/dev/null && uv run --group dev ruff format --check plugins/factory/scripts tests 2>/dev/null | tail -1 && uv run --group dev pytest -q -n 4 tests/test_modules.py tests/test_windows.py 2>&1 | tail -15
Exit: 0
Output:
    All checks passed!
    145 files already formatted
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 32%]
    ........................................................................ [ 65%]
    ........................................................................ [ 98%]
    ....                                                                     [100%]
    220 passed in 2.78s

### Call 41

Command:
    uv run --group dev pytest -q -n 8 tests/test_factory_park.py tests/test_factory_gate.py tests/test_factory_decisions.py tests/test_autopilot.py tests/test_train.py tests/test_board.py tests/test_land.py tests/test_hand_gate.py 2>&1 | tail -6
Exit: 0
Output:
    E       AttributeError: <module 'factory_under_test' from '<path-to-clone>/.claude/worktrees/293-park-module-and-child-env/plugins/factory/scripts/factory.py'> has no attribute 'ready'

    tests/test_autopilot.py:306: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_every_signal_has_a_kind - AttributeError...
    1 failed, 1166 passed, 30 skipped in 337.60s (0:05:37)

### Call 42

Command:
    grep -rn "\"ready\"\|'ready'" tests/*.py | grep -i setattr
Exit: 0
Output:
    (Bash completed with no output)

### Call 43

Command:
    sed -n 290,315p tests/test_autopilot.py; grep -rnE "setattr\(\s*factory,\s*$" tests/*.py | head; grep -rnE "factory, \"(ready|park_now|busy_of|read_park|_park)\"" tests/*.py
Exit: 0
Output:
        assert set(kinds) <= set(L.SIGNAL_KINDS)
        assert set(kinds) == set(L.SIGNAL_KINDS) - {"unread"}, "every kind reached"
        assert kinds[signals.index("impact: major")] == "impact"
        assert kinds[signals.index(L.LANDING_FIXED)] == "fixed"
        monkeypatch.setattr(L, "_preflight", lambda folder, tree: (None, "boom"))
        kinds = []
        signals, _ = L.land_signals(folder, root, "READY", {"land": {"auto": True}}, kinds=kinds)
        assert kinds == ["unread"] and len(signals) == 1
        # `land-check` prints each change's kinds beside its signals.
        monkeypatch.setattr(L, "_preflight", lambda folder, tree: (pre, ""))
        monkeypatch.setattr(
            factory,
            "ready",
            lambda root: [{"change": NAME, "worktree": str(root), "decision": "READY", "overlaps": []}],
        )
        monkeypatch.setattr(L, "_unreviewed_at_test", lambda root, folder, cfg: [])
        monkeypatch.setattr(L, "unrecovered", lambda paths, recover: [])
        monkeypatch.setattr(L, "land_question", lambda *a, **k: "the question")
        monkeypatch.setattr(L, "land_shown", lambda batch: "shown")
        code, out = _run(capsys, L.cmd_land_check, root, [])

### Call 44

Command:
    grep -rnE -A1 "setattr\($" tests/*.py | grep -E "\"(_park|busy_of|busy_line|park_fields|park_text|read_park|capped_park|park_now|_gate_busy|cmd_park|cmd_ready|ready|_until|_pause|_waits)\"" ; grep -rnE "\"(_park|busy_of|busy_line|park_fields|park_text|read_park|capped_park|park_now|_gate_busy|cmd_park|cmd_ready|ready|_until|_pause|_waits)\"," tests/*.py | head
Exit: 0
Output:
    tests/test_autopilot.py:308:        "ready",
    tests/test_autopilot.py:361:        "012-e": {"place": "ready", "signals": signals},
    tests/test_autopilot.py:374:    {"id": "2026-11-21-1", "title": "Fix the drafts crash", "group": "ready", "rule": "bug",
    tests/test_autopilot.py:376:    {"id": "2026-11-21-2", "title": "Keep tabs", "group": "ready", "rule": "priority",
    tests/test_autopilot.py:380:    {"id": None, "title": "[drafts] 3 open, cost S", "group": "ready", "rule": "nits",
    tests/test_autopilot.py:445:        {"id": S1, "group": "ready", "theme": None, "issues": [12]},
    tests/test_autopilot.py:446:        {"id": S2, "group": "ready", "theme": None, "issues": None},
    tests/test_autopilot.py:447:        {"id": S3, "group": "ready", "theme": None, "issues": []},
    tests/test_autopilot.py:625:    {"id": S1, "title": "Keep drafts", "group": "ready", "label": "idea", "theme": None},
    tests/test_autopilot.py:626:    {"id": S2, "title": "Show kept drafts", "group": "ready", "label": "idea", "theme": None},

### Call 45

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_every_signal_has_a_kind 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 5.39s

### Call 46

Command:
    git grep -nE "factory\.py.{0,40}(read_park|capped_park|park_text|busy_of|_park\(\)|cmd_ready|ready\(\))|(read_park|capped_park|park_text|busy_of|cmd_ready)\(\).{0,40}factory\.py" -- ':!.sdlc/work' ':!CHANGELOG.md' ':!.sdlc/retros'
Exit: 0
Output:
    scripts/factory_records.py:246:    `attempts` and its `notes`. A copy of `factory.py`'s `read_park()`, pinned to it."""
    scripts/factory_records.py:271:    deadline`, and its retry to that deadline (229). A copy of `factory.py`'s `capped_park()`,
    scripts/sdlc.py:3312:# The minutes a park may last, as `factory.py`'s `_park()` takes `[park] deadline`: its default and
    tests/test_modules.py:1155:    """222 R16: core's `read_park()` is a copy of `factory.py`'s, reading every record alike."""
    tests/test_modules.py:1173:    """229: core's `capped_park()` cuts a park's deadline and retry as `factory.py`'s does, given

### Call 47

Command:
    git grep -nE "read_park|capped_park|_park_deadline_at" -- scripts/ | head
Exit: 0
Output:
    scripts/board.py:454:                 lambda: sdlc.factory_records.park(folder, sdlc._park_deadline_at(home, trunk)),
    scripts/factory_records.py:243:def read_park(text: str) -> dict | None:
    scripts/factory_records.py:246:    `attempts` and its `notes`. A copy of `factory.py`'s `read_park()`, pinned to it."""
    scripts/factory_records.py:269:def capped_park(park: dict, minutes: int) -> dict:
    scripts/factory_records.py:271:    deadline`, and its retry to that deadline (229). A copy of `factory.py`'s `capped_park()`,
    scripts/factory_records.py:285:    """The park a factory run left in `folder` (`read_park()`), its deadline cut by the base
    scripts/factory_records.py:286:    branch's `[park] deadline`, `minutes` (`capped_park()`), as `verdicts` reads it, for `status`
    scripts/factory_records.py:293:    found = read_park(text)
    scripts/factory_records.py:294:    return capped_park(found, minutes) if found else None
    scripts/sdlc.py:3318:def _park_deadline_at(home: Path, trunk: str) -> int:

### Call 48

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py"); s = p.read_text(encoding="utf-8")
    for o, n in [
     ("""    \"\"\"222 R16: core's `read_park()` is a copy of `factory.py`'s, reading every record alike.\"\"\"""",
      """    \"\"\"222 R16: core's `read_park()` is a copy of `parking.py`'s, reading every record alike.\"\"\""""),
     ("""    \"\"\"229: core's `capped_park()` cuts a park's deadline and retry as `factory.py`'s does, given""",
      """    \"\"\"229: core's `capped_park()` cuts a park's deadline and retry as `parking.py`'s does, given"""),
    ]:
        assert s.count(o) == 1, o; s = s.replace(o, n)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 49

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_the_docs_point_to_the_parking_module 2>&1 | grep -E "Error|passed|failed" | head -3
Exit: 0
Output:
    E           AssertionError: README.md doesn't name parking.py
    tests/test_modules.py:468: AssertionError
    1 failed in 0.06s

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md"); s = p.read_text(encoding="utf-8")
    old = """  minutes). The gate then records no attempt and **parks** the change in `runs/parked.md`: what is
      held, by whom, since when, the next retry (the host's `UNTIL`, else `[park] retry` minutes on)
      and the deadline, `[park] deadline` minutes after the first busy answer, which no later answer
      moves. `verdicts` names `parked` until the retry, `gate` from it, and a `stop` whose way is
      `parked` from the deadline, naming the holder; the supervisor waits with `factory.py park NNN
      --wait` in the background, and autopilot waits in the loop, the change keeping its place. A run
      that isn't busy ends the park, and a busy answer from a check that changed the tree is a red
      attempt (`Tree: changed`), never a park. A busy landing gate writes nothing and stops the train
      with the holder named, never ejecting. Which resources exist and how they are locked stay the host's:
      the plugin learns only "busy, until". A host that never sets `[park] exit` sees no change."""
    new = """  minutes). The gate then records no attempt and **parks** the change in `runs/parked.md` until
      a retry, with a deadline `[park] deadline` minutes after the first busy answer. `verdicts` names
      `parked` until the retry, `gate` from it, and a `stop` whose way is `parked` from the deadline,
      naming the holder; the supervisor waits with `factory.py park NNN --wait` in the background, and
      autopilot waits in the loop, the change keeping its place. A busy answer from a check that
      changed the tree is a red attempt (`Tree: changed`), never a park. Which resources exist and how
      they are locked stay the host's: the plugin learns only "busy, until". A host that never sets
      `[park] exit` sees no change. The retry, the deadline, what ends a park and a busy landing gate
      are `scripts/parking.py`'s docstring."""
    assert s.count(old) == 1; s = s.replace(old, new)
    old2 = """lives in `scripts/evidence.py`, loaded and bound the same way. Its docstring is the evidence
    rules: change a rule there, not here.
    """
    new2 = old2 + """
    The park (the host's busy answer, `runs/parked.md`, `park --wait` and `park --clear`) and `ready`'s
    list live in `scripts/parking.py`, loaded and bound the same way. Its docstring is the park's
    rules and what `ready` lists: change a rule there, not here.

    Every host command and agent session the factory starts (the check and the build, the worktree
    setup, the UI server, the screenshot command, and `claude`) gets its environment from one helper,
    `child_env()`: this one without the loops' markers, and with `SDLC_CPUS` for the check, the build
    and `claude` alone.
    """
    assert s.count(old2) == 1; s = s.replace(old2, new2)
    p.write_text(s, encoding="utf-8", newline="\n")

    a = Path("AGENTS.md"); t = a.read_text(encoding="utf-8")
    old3 = """`[park] exit` parks the change on the resource it names until a retry,
    with a deadline from the base branch alone, past which it stops; `STEPS` and the factory README's"""
    new3 = """`[park] exit` parks the change on the resource it names until a retry,
    with a deadline from the base branch alone, past which it stops, by the rules
    `plugins/factory/scripts/parking.py`'s docstring states, loaded and bound as `landing.py` is, with
    `ready`'s list; every host command and agent session the factory starts gets its environment
    from `child_env()`, which leaves out the loops' markers; `STEPS` and the factory README's"""
    assert t.count(old3) == 1; t = t.replace(old3, new3)
    a.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_modules.py::test_the_docs_point_to_the_parking_module tests/test_modules.py::test_the_docs_point_to_the_evidence_module tests/test_modules.py::test_agents_md_names_every_state_write_and_factory_read 2>&1 | tail -2
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 0.06s

### Call 51

Command:
    grep -rnE "never ejecting|no later answer|isn't busy ends|the next retry|holder named" tests/ | head
Exit: 0
Output:
    tests/test_autopilot.py:1829:    then gates and lands it. Past the deadline, the stop holds it with the holder named."""

### Call 52

Command:
    grep -n -A3 "^\[git\]" .sdlc/config.toml; ls .sdlc/work/*/checks.md 2>/dev/null | head -2; git log --all --oneline -1 -- '.sdlc/work/*/checks.md'
Exit: 0
Output:
    21:[git]
    22-# Nothing public names the agent (AGENTS.md): .claude/settings.json hides the harness's lines.
    23-attribution = false
    24-
    (eval):1: no matches found: .sdlc/work/*/checks.md
    65a6a712 Close 289-landing-lands-first-time

### Call 53

Command:
    git show 65a6a712^2:.sdlc/work/289-landing-lands-first-time/checks.md 2>/dev/null | head -40 || git show 65a6a712^:.sdlc/work/289-landing-lands-first-time/checks.md | head -40
Exit: 0
Output:
    (Bash completed with no output)

### Call 54

Command:
    git log --all --diff-filter=A --format=%h -1 -- .sdlc/work/289-landing-lands-first-time/checks.md | xargs -I{} git show {}:.sdlc/work/289-landing-lands-first-time/checks.md | sed -n 1,40p
Exit: 0
Output:
    ```sh
    grep -qF 'joins lines first' templates/checks.md && grep -qF 'joins lines first' plugins/factory/agents/builder.md
    ```

    ## The test reviewer asks for a change to a one-line phrase grep (R14)

    Only a revert of the reviewer's bullet would fail it; it joins the file's lines first.

    ```sh
    tr '\n' ' ' < plugins/factory/agents/reviewer-test.md | tr -s ' ' | grep -qF 'a rewrap breaks it while the text is still there'
    ```

    ## The docs name `behind`, a fix for each change, and a kept resolution (R16)

    Only a revert of the README's `[land]` block and prose, REFERENCE.md's `[land]` sentence and `_land()`'s words would fail it.

    ```sh
    grep -qE '^behind = 20 +#' plugins/factory/README.md && tr '\n' ' ' < plugins/factory/README.md | tr -s ' ' | grep -qF '`--fix`, once for each change' && grep -qF 'runs/land-resolution' plugins/factory/README.md && grep -qF '[land] behind'
    ```

### Call 55

Command:
    base=$(git merge-base main HEAD) && d=$(git diff "$base" -- tests/) && for t in $(printf '%s\n' "$d" | sed -nE 's/^-[[:space:]]*def (test_[A-Za-z0-9_]+).*/\1/p'); do printf '%s\n' "$d" | grep -qE "^\+[[:space:]]*def $t\(" || { echo "removed: $t"; exit 1; }; done
Exit: 0
Output:
    (Bash completed with no output)

### Call 56

Command:
    base=$(git merge-base main HEAD) && ! git diff "$base" -- tests/ | grep -E '^\+.*pytest\.mark\.(skip|skipif|xfail)'
Exit: 0
Output:
    (Bash completed with no output)

### Call 57

Command:
    uv run --quiet python -c "
    import importlib.util,pathlib
    s=importlib.util.spec_from_file_location('f','plugins/factory/scripts/factory.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);print(m.NOTES_HEAD)"
Exit: 0
Output:
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

### Call 58

Command:
    uv run --group dev pytest -q -n 4 tests/test_modules.py tests/test_windows.py tests/test_factory_park.py tests/test_autopilot.py::test_child_env_drops_the_markers_and_sets_the_share tests/test_autopilot.py::test_take_markers_moves_both_markers_out_of_the_env tests/test_autopilot.py::test_an_agent_session_gets_the_share tests/test_autopilot.py::test_every_signal_has_a_kind tests/test_factory_seed.py::test_setup_sees_no_marker_and_no_share tests/test_factory_gate.py::test_check_sees_no_marker tests/test_factory_gate.py::test_the_gate_gives_its_check_the_share tests/test_hand_gate.py::test_the_park_deadline_is_read_as_the_factory_does
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 27%]
    ........................................................................ [ 54%]
    ........................................................................ [ 82%]
    ...............................................                          [100%]
    263 passed in 20.65s

### Call 59

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 293
Exit: 1
Output:
        @pytest.mark.portable
        def test_no_test_takes_a_fixture_it_never_uses() -> None:
            found = [
                f"{path.name}: {each}"
                for path in sorted(TESTS.glob("test_*.py"))
                for each in unused_fixtures(path.read_text(encoding="utf-8"))
            ]
    >       assert found == [], "drop the argument:\n" + "\n".join(found)
    E       AssertionError: drop the argument:
    E         test_autopilot.py: test_take_markers_moves_both_markers_out_of_the_env: tmp_path
    E       assert ['test_autopi...nv: tmp_path'] == []
    E
    E         Left contains one more item: 'test_autopilot.py: test_take_markers_moves_both_markers_out_of_the_env: tmp_path'
    E         Use -v to get more diff

    tests/test_suite_shape.py:55: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
    1 failed, 4845 passed, 30 skipped in 384.28s (0:06:24)

### Call 60

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py tests/test_autopilot.py::test_take_markers_moves_both_markers_out_of_the_env
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....                                                                     [100%]
    4 passed in 0.70s

### Call 61

Command:
    base=$(git merge-base main HEAD) && d=$(git diff "$base" -- tests/) && for t in $(printf '%s\n' "$d" | sed -nE 's/^-[[:space:]]*def (test_[A-Za-z0-9_]+).*/\1/p'); do printf '%s\n' "$d" | grep -qE "^\+[[:space:]]*def $t\(" || { echo "removed: $t"; exit 1; }; done
Exit: 0
Output:
    (Bash completed with no output)

### Call 62

Command:
    wc -l plugins/factory/scripts/factory.py plugins/factory/scripts/parking.py && uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
        9389 plugins/factory/scripts/factory.py
         354 plugins/factory/scripts/parking.py
        9743 total
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    381 files already formatted

### Call 63

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_factory_decisions.py
     M tests/test_factory_gate.py
     M tests/test_factory_park.py
     M tests/test_factory_seed.py
     M tests/test_hand_gate.py
     M tests/test_modules.py
     M tests/test_train.py
     M tests/test_windows.py
    ?? .sdlc/work/293-park-module-and-child-env/
    ?? plugins/factory/scripts/parking.py
    d38f0b37 Close 292-evidence-module

## Run 2

Session: 1f777edb-949f-424e-a416-782cfca3ffdb
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_ui.py tests/test_factory_seed.py tests/test_factory_agent.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 31%]
    ........................................................................ [ 63%]
    ........................................................................ [ 95%]
    ..........                                                               [100%]
    226 passed in 31.57s

### Call 2

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_every_signal_has_a_kind
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 16.24s

