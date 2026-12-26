# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c830e8e1-ddab-4b36-bb5f-c8e399499da0
Task: build

### Call 1

Command:
    ls .sdlc/work/600-remote-fallback-says-why && cat .sdlc/work/600-remote-fallback-says-why/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Open questions

    - None.

    ## Approach

    In `cmd_gate()`, on the remote's clean 75, take the last line of `runs[0]["output"]` that starts
    "The remote gate couldn't run: ", keep the text after it up to "The gate to run here", and append it
    to `fallback`; write `Fallback: <why>` into the record beside its `Command:`/`Remote:` lines,
    through `_placeholders()`. In `gate.yml`, add `timeout-minutes: 4` to the playwright install step
    (its normal run is 13–17 s; slow ones that still passed took up to 504 s, so 4 minutes trades those
    rare slow passes for an early fallback). Complete `remote_gate.py`'s docstring. Tests as the
    Outcome says. Because this edits `gate.yml`, this change's own remote gates fall back until the
    mirror's copy matches, and so does every remote gate after it lands until the mirror is updated:
    `- PERSON:` update the mirror's `gate.yml` right after the landing, by the step in
    `docs/CONTRIBUTING.md`, *The round gate off this machine*.
    ?? .sdlc/work/600-remote-fallback-says-why/
    3166bee0 File 2026-12-26-28, 2026-12-26-29
    96132dc0 Close 588-robustness-nits
    5aa5019a Pay down the robustness nits

### Call 2

Command:
    grep -n "REMOTE_FALLBACK_EXIT\|def cmd_gate\|GATE_TAIL\|def _placeholders\|couldn't run\|The gate to run here" plugins/factory/scripts/*.py tests/remote_gate.py | head -40; cat .github/workflows/gate.yml
Exit: 0
Output:
        steps:
          - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262 # v4.4.0
            with:
              ref: ${{ env.REF }}
              persist-credentials: <redacted>
          - uses: astral-sh/setup-uv@d0cc045d04ccac9d8b7881df0226f9e82c39688e # v6.8.0
            with:
              enable-cache: true
          - run: git config --global user.name ci && git config --global user.email ci@example.com
          - run: uv sync --group dev
          - run: uv run --group dev playwright install --with-deps --only-shell chromium
          # Named as `remote_gate.GATE_STEPS` reads them: a failure here is a red build, one anywhere
          # else the remote's. They run on every shard, so each step of each job concludes `success`
          # on a green run, and do their work on shard 1 alone.
          - name: ruff check
            run: if [ "$SHARD" = 1 ]; then uv run --group dev ruff check --output-format concise .; fi
          - name: ruff format --check
            run: if [ "$SHARD" = 1 ]; then uv run --group dev ruff format --check .; fi
          - name: pytest
            run: uv run --group dev python tests/remote_gate.py shard "$SHARD" 4

### Call 3

Command:
    sed -n 7500,7720p plugins/factory/scripts/factory.py; sed -n 6440,6470p plugins/factory/scripts/factory.py; sed -n 1,60p tests/remote_gate.py
Exit: 0
Output:
    the gate record's tail is committed with the change, which reaches the public repo at close.
    Every `gh` call goes to github.com, the host the push always reaches: `--hostname github.com` on
    each `gh api`, and `GH_HOST=github.com` over the caller's for the `--repo` calls.

    `shard <i> <n>` is the runner's side, which `gate.yml` calls: pytest, told `--round`, on shard
    `i`'s test files, with `SDLC_CHANGED` set from the dispatch's `changed` and `changed_set` inputs
    (the `CHANGED` and `CHANGED_SET` variables) or left unset, so `round_gate.left_out()` leaves out
    what it would here: nothing, for `--full` and `--failed`, which dispatch it unset. A scratch
    commit whose message holds `Failed:` lines runs pytest told `--failed` in `--round`'s place, the
    ids in `SDLC_FAILED_IDS` (`failed_gate.IDS_ENV`), which `conftest.py` reads as it reads the red
    record here. `gate.yml` is the same for every mode.

    The shards split by measured time (576). Each shard prints a `TIME_TAG` line per file it ran with
    its tests' seconds; after a run that reached its tests, `run` reads them from `gh run view --log`
    into `TIMES_FILE` in the git common dir, and the next scratch commit carries that file at
    `TIMES_PATH`, added to the temp index alone, which `split()` reads. With no times kept, the commit
    and the split are as before 576. Measuring never changes an exit and prints nothing.

    docs/CONTRIBUTING.md, *The round gate off this machine*, says how to set it up.
    """

### Call 4

Command:
    sed -n 7720,7800p plugins/factory/scripts/factory.py; grep -rn "exit 75\|round_remote\|REMOTE_FALLBACK" tests/*.py plugins/factory/tests/*.py 2>/dev/null | head -30; ls plugins/factory/tests 2>/dev/null | head
Exit: 0
Output:
    @command(
        "stage",
        "set the intent's stage: line, in place; at test, also note the handback's time",
        arg("id"),
        arg("stage"),
    )
    def cli_stage(root: Path, args) -> int:
        return cmd_stage(root, args.id, args.stage)


    @command(
        "hold",
        "hold a change until what it waits on lands: its depends_on:, and no agent until then",
        arg("id"),
        arg("--on", help="the changes it waits on, by number: 288,290"),
        arg("--approves", choices=("build", "spec"),
            help="the hold's answer approved this run: it starts once what it waits on lands"),
    (eval):1: no matches found: plugins/factory/tests/*.py

### Call 5

Command:
    grep -rln "round_remote" tests/ | head; grep -n "def test.*fall\|def test.*75\|def test_the_budget_fits" tests/*.py | head -30
Exit: 0
Output:
    tests/test_factory_gate.py:943:def test_a_remote_bisect_fallback_runs_bisect_check_here(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_gate.py:2373:def test_a_check_whose_remote_says_75_runs_the_check_here(tmp_path, capfd) -> None:
    tests/test_factory_gate.py:2393:def test_a_checks_fallback_holds_the_gates_cores(tmp_path, capfd, monkeypatch) -> None:
    tests/test_factory_gate.py:2526:def test_the_share_falls_back_to_the_affinity_then_the_count(monkeypatch) -> None:
    tests/test_factory_gate.py:2845:def test_no_overhead_from_a_75_a_timeout_or_a_bad_line(tmp_path, capsys, monkeypatch, how):
    tests/test_hand_gate.py:1054:def test_a_failed_hash_object_falls_back_to_the_bytes(tmp_path: Path, monkeypatch, mod) -> None:
    tests/test_machine.py:2533:def test_command_slots_fall_back_to_the_whole_session_hold(
    tests/test_machine.py:2619:def test_a_rule_in_the_main_checkouts_settings_falls_back(
    tests/test_machine.py:2763:def test_rules_matching_the_wrapper_fall_back_only_where_they_could_change(
    tests/test_machine.py:2822:def test_a_settings_env_prefix_falls_back(tmp_path, monkeypatch, slots_on, source) -> None:
    tests/test_machine.py:2992:def test_a_fallback_session_has_no_prefix(tmp_path, monkeypatch) -> None:
    tests/test_machine.py:3098:def test_a_fallback_session_has_no_timeout_hook(tmp_path, monkeypatch) -> None:
    tests/test_machine.py:3892:def test_a_reading_that_fails_mid_wait_falls_back_to_the_fixed_weight(
    tests/test_machine.py:3920:def test_a_fallback_mid_wait_is_announced_once(tmp_path, monkeypatch, capsys) -> None:
    tests/test_machine.py:4287:def test_a_fit_gate_that_falls_back_needs_a_turn_again(tmp_path, monkeypatch, capsys) -> None:
    tests/test_readiness.py:116:def test_the_review_falling_back_to_the_plugins_counts_as_missing(tmp_path: Path, capsys) -> None:
    tests/test_remote_gate.py:335:def test_no_mirror_falls_back_before_anything_runs(world, capsys, value) -> None:
    tests/test_remote_gate.py:355:def test_a_mirror_that_isnt_private_falls_back_before_anything_is_pushed(
    tests/test_remote_gate.py:458:def test_a_stale_mirror_workflow_falls_back(world, capsys, fake_time, answer, says) -> None:
    tests/test_remote_gate.py:830:def test_a_run_that_never_reaches_its_tests_falls_back(world, capsys, fake_time, how) -> None:

### Call 6

Command:
    sed -n 440,600p tests/test_factory_gate.py; grep -n "def test_the_budget_fits_the_gate_timeout" -A30 tests/*.py
Exit: 0
Output:
    tests/test_remote_gate.py-982-    """567 R14 (nit 2026-12-25-14): with the caller's `GH_HOST` another host, every `gh api` call
    tests/test_remote_gate.py-983-    ends `--hostname github.com`, and every call, the `--repo` ones included, is given
    tests/test_remote_gate.py-984-    `GH_HOST=github.com`: the host the push always reaches."""
    tests/test_remote_gate.py-985-    _plan(world, view=[{"out": RED_RUN}])
    tests/test_remote_gate.py-986-    code, out = _gate(world, capsys, GH_HOST="ghe.example.invalid")
    tests/test_remote_gate.py-987-    assert code == 1, out
    tests/test_remote_gate.py-988-    calls = _gh_calls(world)
    tests/test_remote_gate.py-989-    api = [c for c in calls if c[:1] == ["api"]]
    tests/test_remote_gate.py-990-    assert len(api) == 3 and all(c[-2:] == ["--hostname", "github.com"] for c in api), api
    tests/test_remote_gate.py-991-    hosts = Path(f"{world.gh_log}.host").read_text(encoding="utf-8").splitlines()
    tests/test_remote_gate.py-992-    assert len(hosts) == len(calls) and set(hosts) == {"github.com"}, hosts
    tests/test_remote_gate.py-993-
    tests/test_remote_gate.py-994-
    tests/test_remote_gate.py-995-# R15
    tests/test_remote_gate.py-996-
    tests/test_remote_gate.py-997-
    tests/test_remote_gate.py-998-def _pushed_refs(bare: Path) -> set[str]:
    tests/test_remote_gate.py-999-    return set(_git(bare, "for-each-ref", "--format=%(refname)", "refs/gates/").split())
    tests/test_remote_gate.py-1000-
    tests/test_remote_gate.py-1001-

### Call 7

Command:
    sed -n 7440,7500p plugins/factory/scripts/factory.py; sed -n 785,810p tests/remote_gate.py; grep -n "GATE_YML\b =" -A2 tests/test_remote_gate.py; grep -n "playwright" tests/*.py | head
Exit: 0
Output:
        except Interrupted as caught:
            gate.say(f"The remote gate was stopped by signal {caught.signum}")
            return 128 + caught.signum
        except Exception as error:  # noqa: BLE001 - a fault of the helper's reads as the remote's
            gate.say(f"The remote gate couldn't run: {type(error).__name__}: {error}. "
                     f"The gate to run here: {local}.")  # fmt: skip
            return FALLBACK
        finally:
            try:
                gate.cleanup()
            finally:
    29:GATE_YML = ROOT / ".github" / "workflows" / "gate.yml"
    30-MIRROR = "gate-owner/gate-mirror"
    31-URL = f"https://github.com/{MIRROR}.git"
    tests/test_board_browser.py:23:INSTALL = "uv run --group dev playwright install --only-shell chromium"
    tests/test_board_browser.py:33:def test_no_plugin_script_names_playwright() -> None:
    tests/test_board_browser.py:37:    named = [p for p in scripts if re.search("playwright", p.read_text("utf-8"), re.IGNORECASE)]
    tests/test_board_browser.py:66:        "playwright.sync_api", reason="playwright isn't installed: uv sync --group dev"
    tests/test_board_browser.py:68:    with sync_api.sync_playwright() as p:
    tests/test_remote_gate.py:127:    "Run uv run --group dev playwright install --with-deps --only-shell chromium",

### Call 8

Command:
    grep -rn '"Remote: \|"Weighed: \|Weighed:' scripts plugins/factory/scripts --include=*.py | grep -v "said +=" | head; grep -rn "Weighed:" docs plugins/factory/README.md README.md | head
Exit: 0
Output:
    plugins/factory/scripts/factory.py:7365:    """The `Weighed:` line's text (575 R8), figures to one decimal."""
    plugins/factory/scripts/factory.py:7686:    `Weighed:` line before where `Remote:` stands (the output's `weighed`), with a `why` when kept
    docs/CONTRIBUTING.md:224:command runs here instead, the attempt saying `Weighed: … so here`; with fewer than five of either
    docs/CONTRIBUTING.md:226:so they stay remote, each attempt saying `Weighed: … so remote` once the figures exist.
    docs/REFERENCE.md:844:attempt says `Weighed: <local key> <seconds>s here, <remote key> <seconds>s overhead, so here`,
    plugins/factory/README.md:449:  gate's share (`remote_pays()`), the attempt saying `Weighed: … so here` where `Remote:` would
    plugins/factory/README.md:450:  stand, with a `why`; a remote the rule chose says `Weighed: … so remote` right before its
    plugins/factory/README.md:452:  the rule, and no `Weighed:` line is written. A bisect's red next to a green ejects

### Call 9

Command:
    sed -n 830,850p docs/REFERENCE.md; sed -n 435,455p plugins/factory/README.md; sed -n 200,240p docs/CONTRIBUTING.md
Exit: 0
Output:
    prints `SDLC-REMOTE-CHECK: <seconds>`, the longest job's span over its gate steps, and the factory
    keeps the remote's overhead, its whole time less that, beside each local gate's own time in the
    machine history. Where a step's local time is under twice its remote's overhead, the local
    command runs here instead, the attempt saying `Weighed: … so here`; with fewer than five of either
    figure, the remote runs first. This repo's gates run minutes against a minute or so of overhead,
    so they stay remote, each attempt saying `Weighed: … so remote` once the figures exist.

    While the remote runs, the factory's gate holds one agent slot of the machine's pool, not a
    gate's share, so other changes' gates and agents start beside it, and its rows of the machine's
    use (`step: remote-gate`) never size a gate that runs here.

    What still runs here: the validates, a gate whose remote couldn't run, the builder's and
    reviewers' own commands, acceptance checks and ship by hand. CI's `check.yml` is unchanged.
    Nothing the helper prints names the mirror, since a gate record's tail is committed with the
    change and reaches the public repo at close.

    To set it up, once per clone (the setting is shared by every worktree and never committed):

    1. **Give the mirror this tree's `gate.yml`.** A dispatch runs the workflow file on the mirror's
       `main`, never the scratch commit's, so the helper falls back while the two differ, saying so;

### Call 10

Command:
    sed -n 815,832p docs/REFERENCE.md; sed -n 420,436p plugins/factory/README.md; sed -n 185,200p docs/CONTRIBUTING.md
Exit: 0
Output:
      land_rest`). Without `land_rest`, a round check's gate is never reused. With `[commands]
      land_remote` on the base branch, a landing gate that would run `check` in full (no reuse, no
      remainder, no bisect, no leak) runs that remote first when it pays, holding one agent slot at the landing's
      place in line, its exit deciding but for 75, on which `check` runs here in the same attempt on a
    --check`. The split is greedy by each file's measured time, a file not yet measured weighing its
    size at the measured files' seconds per byte, and by size alone before any time is kept (576):
    each shard prints how long its files' tests took, the helper reads those lines from the run's log
    into `remote-gate-times.json` in the git common dir, each file's newest time, a file the tree's
    suite no longer has dropped (588), and the next scratch commit carries that file as
    `tests/remote_gate_times.json`, so the times never reach a branch and `gate.yml` needs no input for
    them. Measuring never changes a gate's exit. The helper polls the run every 30 s, prints a red
    run's failing lines and a summary ending on the run's number, cancels a run still going and deletes
    its ref; a run killed past catching leaves a ref the next gate of the same login sweeps once it is
    two hours old. Then:

    - **Passed:** only the two `claude plugin validate --strict` steps run here, which no runner has
      the CLI for.
    - **Red:** the gate fails, and nothing more runs.
    - **The remote couldn't run** (no mirror set, a mirror GitHub doesn't say is private, `gh` not
      signed in, the push refused twice, the

### Call 11

Command:
    uv run --group dev pytest -q -n 2 tests/test_factory_gate.py -k "fallback_says_why or fallback_is_one_attempt or decides_on_its_own_exit" 2>&1 | tail -15
Exit: 0
Output:
            _build_report(root, 1)
            code, out = _gate(root, capsys)
            assert code == 0 and out["verdict"] == "PASS", out
    >       assert out["why"].endswith(f": {why}"), out
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'attempt': 1, 'verdict': 'PASS', ...}
    E       assert False
    E        +  where False = <built-in method endswith of str object at 0x108e10a30>(': no reason printed')
    E        +    where <built-in method endswith of str object at 0x108e10a30> = "[commands] round_remote couldn't run (exit 75), so [commands] round_check ran here".endswith

    tests/test_factory_gate.py:584: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_gate.py::test_a_remote_fallback_says_why[said0-the run was cancelled]
    FAILED tests/test_factory_gate.py::test_a_remote_fallback_is_one_attempt - As...
    FAILED tests/test_factory_gate.py::test_a_remote_fallback_says_why[said1-no reason printed]
    3 failed, 10 passed in 3.32s

### Call 12

Command:
    sed -n 7262,7272p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def cli_check(root: Path, args) -> int:
        return cmd_check(root, args.id)


    # What a remote gate exits when it couldn't run (567, 572): its local command then runs here.
    # Fixed, as a host's busy code is not: no key sets it.
    REMOTE_FALLBACK_EXIT = 75
    # Each gate a remote form may stand in for, by where it runs (an attempt's scope, or `land` for a
    # landing's full `check`): the remote's `[commands]` key, and the local key its 75 falls back to.
    REMOTE_PAIRS = {
        "round": ("round_remote", "round_check"),

### Call 13

Command:
    uv run --group dev pytest -q -n 2 tests/test_factory_gate.py -k "fallback_says_why or fallback_is_one_attempt or decides_on_its_own_exit" 2>&1 | tail -3; sed -n 7110,7160p plugins/factory/scripts/factory.py
Exit: 0
Output:
            if busy:
                print(f"{folder.name}: {parking.busy_line(busy)}", file=sys.stderr, flush=True)
        passed = code == 0 and not ran["changed"]
        _record_check(root, folder, {
            "check": "PASS" if passed else "FAIL", "exit": ran["exit_text"], "command": remote,
            "scope": "round", "changed": changed_digest(extra["SDLC_CHANGED"]),
            "tree": ran["ran_on"], "untracked": ran["unseen"], "seconds": ran["seconds"],
        })  # fmt: skip
        return 1 if code is None else code


    @memo_call
    def cmd_check(root: Path, ident: str) -> int:
        """Run the base branch's `[commands] check` in the change's worktree, as `gate` does, holding
        a gate's weight in the machine's pool while it runs, less what the agent session that runs it
        already holds (`MACHINE_HELD`, 355 R7), its output straight through and its exit code
        the command's: an agent's full run of the suite, waiting its turn with the gates. Writes
        the machine's own records (its wait's and use's rows, 359, 360, into a factory run's
        `runs/`) and, once the command ends, one row in the records ledger: its verdict by the gate's
        own rule, and the tree it ran on (`_record_check()`, 559). No gate record: `snapshot` takes a

### Call 14

Command:
    uv run --group dev pytest -q -n 2 tests/test_factory_gate.py -k "landing_fallback_is_one_attempt" 2>&1 | grep -E "^E" | head; sed -n 760,810p tests/test_factory_gate.py
Exit: 0
Output:
        text = (root / ".sdlc" / "work" / NAME / "build" / "land-1.gate.md").read_text("utf-8")
        assert text.count("## Attempt ") == 1, text
        lines = text.splitlines()
        assert f"Command: {check}" in lines and "Exit: 0" in lines and "Waited: 3.5" in lines, lines
        assert not [x for x in lines if x.startswith("Remote:")], lines
        assert lines.index("    remote-said") < lines.index("    check-said"), lines


    def test_a_remote_landing_gate_that_edits_the_tree_fails(tmp_path, capsys) -> None:
        """572 R5: a remote that changes the change's files and exits 75 fails the attempt, and
        `check` doesn't run."""
        root = _change(tmp_path)
        ran = tmp_path / "check-ran"
        _land_remote_config(root, "printf more >> README.md; exit 75", _marker(ran))
        code, out = _gate_landing(root, capsys)
        assert code == 1 and out["verdict"] == "FAIL" and out["exit"] == "75", out
        assert out["tree"] == "changed: README.md" and not ran.exists(), out


    def test_a_remote_landing_75_never_parks(tmp_path, capsys) -> None:

### Call 15

Command:
    grep -n "def read_gate_attempts" -A40 scripts/run_records.py | head -60; grep -rn '"Remote"\|Remote: ' scripts/*.py plugins/factory/scripts/*.py | grep -v "^plugins/factory/scripts/factory.py:76" | head
Exit: 0
Output:
    3197-            attempts[-1]["tail"].append(line[4:])
    3198-        elif attempts and line.startswith("Command: "):
    3199-            attempts[-1]["command"] = line[len("Command: ") :].strip()
    3200-        elif attempts and (m := SCOPE_RE.match(line)):
    3201-            attempts[-1]["scope"] = m.group(1)
    3202-        elif attempts and (m := REMOTE_RE.match(line)):
    3203-            attempts[-1]["remote"] = m.group(1)
    3204-        elif attempts and (m := TIMED_OUT_RE.match(line)):
    3205-            attempts[-1]["timed_out"] = m.group(1)
    3206-        elif attempts and (m := FROM_CHECK_RE.match(line)):
    3207-            attempts[-1]["source"] = m.group(1)
    3208-        elif attempts and TAIL_RE.match(line):
    3209-            in_tail = True
    3210-        elif attempts and (m := ATTEMPT_VERDICT_RE.match(line)):
    3211-            attempts[-1]["verdict"] = m.group(1)
    3212-        elif attempts and (m := BUILD_RE.match(line)):
    3213-            attempts[-1]["build"] = m.group(1)
    3214-        elif attempts and line.startswith("Exit: "):
    3215-            attempts[-1]["exit"] = line[len("Exit: ") :].strip()
    scripts/run_records.py:3092:REMOTE_RE = re.compile(r"^Remote: (round_remote|land_remote|bisect_remote)\s*$")

### Call 16

Command:
    uv run --group dev pytest -q -n 2 tests/test_factory_gate.py -k "remote" 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_factory_gate.py::test_a_long_step_still_runs_remote_first[120.0-60.0]
    FAILED tests/test_factory_gate.py::test_a_long_step_still_runs_remote_first[200.0-60.0]
    3 failed, 66 passed in 8.91s

### Call 17

Command:
    uv run --group dev pytest -q -n 2 tests/test_factory_gate.py -k "remote" 2>&1 | grep -E "^(E|FAILED)" | head -20
Exit: 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'attempt': 1, 'verdict': 'PASS', ...}
    E       assert ('[commands] b...eason printed' == '[commands] b...heck ran here'
    E
    E         Skipping 73 identical leading characters in diff, use -v to show
    E         - ck ran here
    E         + ck ran here: no reason printed)
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'attempt': 1, 'verdict': 'PASS', ...}
    E       assert '[commands] r...eason printed' == '[commands] r...heck ran here'
    E
    E         Skipping 71 identical leading characters in diff, use -v to show
    E         - ck ran here
    E         + ck ran here: no reason printed
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'attempt': 1, 'verdict': 'PASS', ...}
    E       assert '[commands] r...eason printed' == '[commands] r...heck ran here'
    E
    E         Skipping 71 identical leading characters in diff, use -v to show
    E         - ck ran here
    E         + ck ran here: no reason printed
    FAILED tests/test_factory_gate.py::test_a_remote_bisect_fallback_runs_bisect_check_here
    FAILED tests/test_factory_gate.py::test_a_long_step_still_runs_remote_first[120.0-60.0]

### Call 18

Command:
    grep -rn "ran here\"" tests/*.py | head
Exit: 0
Output:
    tests/test_factory_gate.py:991:    why = "[commands] bisect_remote couldn't run (exit 75), so [commands] bisect_check ran here"
    tests/test_factory_gate.py:2995:                          "round_check ran here"), out  # fmt: skip

### Call 19

Command:
    sed -n 985,995p tests/test_factory_gate.py; sed -n 2985,2998p tests/test_factory_gate.py
Exit: 0
Output:
        assert code == 0 and (out["verdict"], out["scope"]) == ("PASS", "bisect"), out
        why = "[commands] bisect_remote couldn't run (exit 75), so [commands] bisect_check ran here"
        assert out["why"] == why and "remote" not in out, out
        holds, cpus = _read_holds(local)
        assert [(h["kind"], h["step"], h["weight"]) for h in holds] == [("gate", "gate", 4)], holds
        assert cpus == "12" and told.read_text(encoding="utf-8") == "/x/land-1.gate.md|1"
        order = tmp_path / "order"
        remote = f"echo remote >> {shlex.quote(str(order))}; exit 75"
        here = f"echo local >> {shlex.quote(str(order))}"
        _, code, out, lines = _pair_gate(tmp_path, capfd, monkeypatch, "round", remote, here,
                                         (local, overhead))  # fmt: skip
        assert code == 0 and out["verdict"] == "PASS", out
        assert order.read_text(encoding="utf-8").split() == ["remote", "local"]
        text = f"round_check {local:.1f}s here, round_remote {overhead:.1f}s overhead, so remote"
        assert f"Weighed: {text}" in lines and out["weighed"] == text, lines
        assert out["why"] == ("[commands] round_remote couldn't run (exit 75), so [commands] "
                              "round_check ran here"), out  # fmt: skip


    def _unusable(root: Path, at: str, remote_key: str) -> None:

### Call 20

Command:
    python3 - <<'EOF'
    p='tests/test_factory_gate.py'
    s=open(p).read()
    s=s.replace('''so [commands] bisect_check ran here"
    ''','''so [commands] bisect_check ran here: "
        why += "no reason printed"
    ''',1)
    s=s.replace('''                          "round_check ran here"), out  # fmt: skip''','''                          "round_check ran here: no reason printed"), out  # fmt: skip''',1)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q -n 2 tests/test_factory_gate.py -k "remote" 2>&1 | tail -2
Exit: 0
Output:
    FAILED tests/test_factory_gate.py::test_a_remote_bisect_fallback_runs_bisect_check_here
    1 failed, 68 passed in 8.96s

### Call 21

Command:
    sed -n 989,994p tests/test_factory_gate.py; uv run --group dev pytest -q tests/test_factory_gate.py -k "bisect_fallback_runs" 2>&1 | grep -E "^E" | head
Exit: 0
Output:
        code, out = _gate_landing(root, capsys)
        assert code == 0 and (out["verdict"], out["scope"]) == ("PASS", "bisect"), out
        why = "[commands] bisect_remote couldn't run (exit 75), so [commands] bisect_check ran here: "
        why += "no reason printed"
        assert out["why"] == why and "remote" not in out, out
        holds, cpus = _read_holds(local)
    E       AssertionError: ['GATE: PASS', '', '## Attempt 1', '', 'Verdict: PASS', 'Command: for f in /private/var/folders/77/7hp7dyv131s3j_27813...yv131s3j_278136t8cr0000gn/T/pytest-of-<term>/pytest-630/test_a_remote_bisect_fallback_0/told
    E       assert (False)
    E        +  where False = <built-in method startswith of str object at 0x107f3b460>('Build: ')
    E        +    where <built-in method startswith of str object at 0x107f3b460> = 'Fallback: no reason printed'.startswith

### Call 22

Command:
    sed -n 995,1010p tests/test_factory_gate.py
Exit: 0
Output:
        assert [(h["kind"], h["step"], h["weight"]) for h in holds] == [("gate", "gate", 4)], holds
        assert cpus == "12" and told.read_text(encoding="utf-8") == "/x/land-1.gate.md|1"
        lines = _land_lines(root)
        at = lines.index(f"Command: {check}")
        assert lines[at + 1 : at + 3] == [
            "Scope: bisect",
            "Bisects: 009-x/build/land-1.gate.md attempt 1",
        ], lines
        assert lines[at + 3].startswith("Build: ") and not [x for x in lines if "Remote:" in x], lines
        assert lines.index("    remote-said") < lines.index("    local-said"), lines


    @pytest.mark.parametrize(
        "case", ["tip", "land_rest", "leak", "round", "full round", "land build", "patch"]
    )
    def test_bisect_remote_runs_only_where_bisect_check_would(tmp_path, capfd, monkeypatch, case):

### Call 23

Command:
    uv run --group dev pytest -q -n 2 tests/test_factory_gate.py -k "remote" 2>&1 | tail -2
Exit: 0
Output:
    FAILED tests/test_factory_gate.py::test_a_remote_bisect_fallback_runs_bisect_check_here
    1 failed, 68 passed in 8.80s

### Call 24

Command:
    uv run --group dev pytest -q -n 2 tests/test_factory_gate.py tests/test_train.py tests/test_machine.py -k "remote or fallback" 2>&1 | tail -2
Exit: 0
Output:
    .....................                                                    [100%]
    93 passed in 24.80s

### Call 25

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_a_remote_fallback_says_why 2>&1 | grep -E "^E|passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: ['GATE: PASS', '', '## Attempt 1', '', 'Verdict: PASS', 'Command: echo round-said', ...]
    E       assert 'Changed: e3b...5991b7852b855' == 'Fallback: th...was cancelled'
    E
    E         - Fallback: the run was cancelled
    E         + Changed: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855

### Call 26

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_a_remote_fallback_says_why 2>&1 | grep -E "^E|passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'attempt': 1, 'verdict': 'PASS', ...}
    E       assert False
    E        +  where False = <built-in method endswith of str object at 0x107d5bd80>(': the run was cancelled')
    E        +    where <built-in method endswith of str object at 0x107d5bd80> = "[commands] round_remote couldn't run (exit 75), so [commands] round_check ran here: an older try".endswith

### Call 27

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_a_remote_fallback_says_why 2>&1 | tail -1
Exit: 0
Output:
    2 passed in 0.59s

### Call 28

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_a_fallbacks_reason_names_no_path_here 2>&1 | grep -E "^E|passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: Fallback: no <tmp>/pytest-of-<user>/pytest-637/test_a_fallbacks_reason_names_0/repo/x
    E       assert ('/private/va...names_0/repo' not in 'Fallback: n...mes_0/repo/x'
    E

### Call 29

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_a_fallbacks_reason_names_no_path_here 2>&1 | grep -E "^E|passed|failed" | head -3
Exit: 0
Output:
    1 passed in 0.39s

### Call 30

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py::test_the_install_step_times_out_before_the_job 2>&1 | grep -E "^E|passed|failed" | head -3
Exit: 0
Output:
    E           AssertionError: gate
    E           assert 0 < 0
    E            +  where 0 = <built-in method get of dict object at 0x10b72ebc0>('timeout-minutes', 0)

### Call 31

Command:
    uv run --group dev pytest -q -n 2 tests/test_remote_gate.py tests/test_ci.py 2>&1 | tail -2
Exit: 0
Output:
    ....                                                                     [100%]
    76 passed in 19.33s

### Call 32

Command:
    grep -n "def verdict" -A40 tests/remote_gate.py
Exit: 0
Output:
    377-        return FALLBACK, "the run had no jobs"
    378-    for job in jobs:
    379-        steps = job.get("steps") or []
    380-        if not steps:
    381-            return FALLBACK, f"{job.get('name')} ran no steps (the minutes may have run out)"
    382-        for step in steps:
    383-            if step.get("conclusion") != "success":
    384-                return FALLBACK, f"{job.get('name')}: {step.get('name')} {step.get('conclusion')}"
    385-        if job.get("conclusion") != "success":
    386-            return FALLBACK, f"{job.get('name')} {job.get('conclusion')}"
    387-        if not any(step.get("name") == "pytest" for step in steps):
    388-            return FALLBACK, f"{job.get('name')} ran no pytest step"
    389-    if conclusion != "success":
    390-        return FALLBACK, f"the run concluded {conclusion}"
    391-    return PASSED, "every job and step passed"
    392-
    393-
    394-def check_seconds(run: dict) -> float | None:
    395-    """The seconds a finished run's check took on its runners, which only the remote knows (575
    396-    R7): the longest job's span from its first gate step's (`GATE_STEPS`) `startedAt` to its last

### Call 33

Command:
    git grep -n "a fallback's says none\|Remote: <key>\|no \`Remote:\` line\|15 minutes spent\|timeout-minutes" -- docs README.md plugins/factory/README.md tests/remote_gate.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    docs/CONTRIBUTING.md:202:  steps, as when the minutes run out, or 15 minutes spent): it says why, names `./check.sh
    docs/REFERENCE.md:831:`Remote: land_remote` or `Remote: bisect_remote`; a fallback's says none. A `land_remote` pass is
    plugins/factory/scripts/factory.py:7701:    attempt a remote decided ends its lines before `Build:` with `Remote: <key>`, and the output
    tests/remote_gate.py:25:The factory's gate record names the remote that decided an attempt on its `Remote: <key>` line
    tests/remote_gate.py:41:cancelled rather than failed, by a job's `timeout-minutes` or otherwise, even mid-pytest, and one

### Call 34

Command:
    python3 - <<'EOF'
    import re
    def rep(p, a, b):
        s=open(p).read()
        assert s.count(a)==1, (p,a)
        open(p,'w',newline="\n").write(s.replace(a,b))
    rep('docs/REFERENCE.md', "`Remote: land_remote` or `Remote: bisect_remote`; a fallback's says none. A `land_remote` pass is",
     "`Remote: land_remote` or `Remote: bisect_remote`; a fallback's says none, and in its place\n`Fallback: <why>`, the text after `The remote gate couldn't run: ` on the last such line your\nremote printed (up to ` The gate to run here`), or `no reason printed`. A `land_remote` pass is")
    rep('tests/remote_gate.py', "(`round_remote`, `land_remote` or `bisect_remote`), and none where the local command did.",
     "(`round_remote`, `land_remote` or `bisect_remote`), and none where the local command did: a\nfallback's says why the remote couldn't run instead, on its `Fallback: <why>` line (600).")
    rep('plugins/factory/scripts/factory.py', "attempt a remote decided ends its lines before `Build:` with `Remote: <key>`, and the output\n    names it as `remote`.",
     "attempt a remote decided ends its lines before `Build:` with `Remote: <key>`, and the output\n    names it as `remote`; a fallback's ends them with `Fallback: <why>`, the remote's own reason\n    (`remote_reason()`, 600), which its `why` ends with too.")
    EOF
    sed -n 25,30p tests/remote_gate.py; sed -n 196,206p docs/CONTRIBUTING.md
Exit: 0
Output:
    The factory's gate record names the remote that decided an attempt on its `Remote: <key>` line
    (`round_remote`, `land_remote` or `bisect_remote`), and none where the local command did: a
    fallback's says why the remote couldn't run instead, on its `Fallback: <why>` line (600).

    After a verdict of 0 or 1 it prints `SDLC-REMOTE-CHECK: <seconds>` once, before the verdict's own
    lines (`check_seconds()`): the longest job's span over its gate steps, which only the run's jobs
    - **Passed:** only the two `claude plugin validate --strict` steps run here, which no runner has
      the CLI for.
    - **Red:** the gate fails, and nothing more runs.
    - **The remote couldn't run** (no mirror set, a mirror GitHub doesn't say is private, `gh` not
      signed in, the push refused twice, the
      dispatch refused, the mirror's `gate.yml` not this tree's, a run that never reached its gate
      steps, as when the minutes run out, or 15 minutes spent): it says why, names `./check.sh
      --round` as the gate to run here, and exits 75 with nothing else run, so a fault of the
      remote's never reads as a red build. The factory, reading `round_remote` beside `round_check`
      (567), then runs `./check.sh --round` itself in the same attempt, on a gate's share, waiting its
      turn as any gate does; run by hand, run `./check.sh --round` yourself.

### Call 35

Command:
    git grep -n "Remote:\`\|on which .* runs here in the same attempt\|a fallback" -- plugins/factory/README.md README.md docs | head; git diff --stat
Exit: 0
Output:
    docs/CONTRIBUTING.md:219:record says which remote decided an attempt on its `Remote:` line, and nothing runs the whole suite
    docs/REFERENCE.md:655:Those weights are a ceiling and a fallback. A step whose kind has history is admitted by
    docs/REFERENCE.md:831:`Remote: land_remote` or `Remote: bisect_remote`; a fallback's says none, and in its place
    docs/REFERENCE.md:847:after its other lines and where `Remote:` would stand, with a `why`; one the rule sent to the
    docs/REFERENCE.md:848:remote says `…, so remote` before its `Remote:` line. With fewer than 5 of either figure, the
    docs/REFERENCE.md:2828:the `Remote:` line's, since 572); an attempt from before `Waited:` counts in
    plugins/factory/README.md:408:  `Remote: bisect_remote` at a landing, below); a fallback's has none. Each round attempt
    plugins/factory/README.md:436:  place in line, its exit deciding but for 75, on which `check` runs here in the same attempt on a
    plugins/factory/README.md:449:  gate's share (`remote_pays()`), the attempt saying `Weighed: … so here` where `Remote:` would
    plugins/factory/README.md:451:  `Remote:` line. With fewer than 5 of either figure, the remote runs first as it would without
     .github/workflows/gate.yml         |  3 ++
     docs/CONTRIBUTING.md               | 12 ++++---
     docs/REFERENCE.md                  |  4 ++-
     plugins/factory/scripts/factory.py | 28 ++++++++++++++---
     tests/remote_gate.py               |  9 ++++--
     tests/test_factory_gate.py         | 64 +++++++++++++++++++++++++++++++++-----
     tests/test_remote_gate.py          |  9 ++++++
     7 files changed, 110 insertions(+), 19 deletions(-)

### Call 36

Command:
    sed -n 402,412p plugins/factory/README.md; sed -n 214,221p docs/CONTRIBUTING.md
Exit: 0
Output:
      round_remote` beside `round_check`, that round check run elsewhere runs first when it pays (below),
      told the same, holding one agent slot (`step: remote-gate`) while it pushes and waits, and its exit decides the
      attempt but for exit 75, it couldn't run: then `round_check` runs here in the same attempt, on a
      gate's share, admitted as any gate is, its `Command:` and `Exit:` the attempt's and both
      outputs in its tail; its rows never teach the gates' measured history. An attempt a remote
      decided ends its lines before `Build:` with `Remote: round_remote` (`Remote: land_remote` and
      `Remote: bisect_remote` at a landing, below); a fallback's has none. Each round attempt
      records the tree it ran on (`Worktree:`) and a round check's the digest of its changed paths
      (`Changed:`). A green `factory.py check` stands for the round's gate when nothing has changed
      since: `factory.py snapshot`, run after every builder report, takes it as the attempt, vouched as
      any is, with a `From: check, <seconds>s, ended <UTC time>` line where a gate's `Seconds:` and
    bisect_remote`, asks `tests/failed_gate.py` first, as `--failed` does: with ids it runs
    `remote_gate.py run --failed`, whose scratch commit carries them one a `Failed:` line under its
    subject, and each runner reads them from its checkout's `HEAD` and runs those ids alone, told
    `--failed` (`SDLC_FAILED_IDS`, which `tests/conftest.py` takes in place of the record); with none
    it runs as `./check.sh --remote` does. Its 75 names `./check.sh --failed`, `bisect_check`. The gate
    record says which remote decided an attempt on its `Remote:` line, and nothing runs the whole suite
    on macOS before a change lands unless a remote can't run.

### Call 37

Command:
    uv run --group dev ruff format --check . && uv run --group dev ruff check . | tail -2; uv run --group dev pytest -q -n 2 tests/test_factory_gate.py tests/test_remote_gate.py tests/test_feature_map.py tests/test_nothing_local.py 2>&1 | tail -2
Exit: 0
Output:
    492 files already formatted

    Found 2 errors.
    ...........................................                              [100%]
    331 passed in 47.70s

### Call 38

Command:
    uv run --group dev ruff check --output-format concise .
Exit: 1
Output:
    plugins/factory/scripts/factory.py:7703:101: E501 Line too long (132 > 100)
    tests/remote_gate.py:45:101: E501 Line too long (112 > 100)
    Found 2 errors.

### Call 39

Command:
    sed -n 7700,7706p plugins/factory/scripts/factory.py; sed -n 36,48p tests/remote_gate.py
Exit: 0
Output:
        `round_remote` (`REMOTE_PAIRS`, 572), the 75 falling back to the local key's command; an
        attempt a remote decided ends its lines before `Build:` with `Remote: <key>`, and the output
        names it as `remote`; a fallback's ends them with `Fallback: <why>`, the remote's own reason
        (`remote_reason()`, 600), which its `why` ends with too. Each remote runs first only when it pays (575, `remote_pays()`): a step
        whose local figure is under `REMOTE_PAYS` times its remote's overhead runs its local command
        here at once on a gate's share, and an attempt weighed with both figures says how in a
        `Weighed:` line before where `Remote:` stands (the output's `weighed`), with a `why` when kept
    add -A`, `write-tree`, `commit-tree`: no branch, index or `HEAD` moves), pushes it to the mirror
    the clone's `git config gate.mirror` names, only once GitHub says that repo is private, since the
    commit carries the change's uncommitted folder, under `refs/gates/<login>/` alone, dispatches
    `.github/workflows/gate.yml` on the mirror's `main`, polls the run, prints what a red run found,
    cancels a run still going and deletes the ref. Anything short of a run that reached its gate steps
    is 75, so an infrastructure fault never reads as a red build; so is a run whose gate step was
    cancelled rather than failed, by a job's `timeout-minutes` or otherwise, even mid-pytest, and one
    whose setup step timed out, as `gate.yml`'s playwright install does past its own 4 minutes. The
    line a 75 prints, "The remote gate couldn't run: <why>. The gate to run here: <command>.", is
    where the factory reads the `Fallback: <why>` line of its gate record (600). Nothing it prints names the mirror:
    the gate record's tail is committed with the change, which reaches the public repo at close.
    Every `gh` call goes to github.com, the host the push always reaches: `--hostname github.com` on
    each `gh api`, and `GH_HOST=github.com` over the caller's for the `--repo` calls.

### Call 40

Command:
    python3 - <<'EOF'
    def rep(p, a, b):
        s=open(p).read(); assert s.count(a)==1,(p,a); open(p,'w',newline="\n").write(s.replace(a,b))
    rep('plugins/factory/scripts/factory.py',
    """    (`remote_reason()`, 600), which its `why` ends with too. Each remote runs first only when it pays (575, `remote_pays()`): a step
        whose local figure""",
    """    (`remote_reason()`, 600), which its `why` ends with too. Each remote runs first only when it
        pays (575, `remote_pays()`): a step whose local figure""")
    rep('tests/remote_gate.py',
    """where the factory reads the `Fallback: <why>` line of its gate record (600). Nothing it prints names the mirror:
    the gate record's tail""",
    """where the factory reads the `Fallback: <why>` line of its gate record (600). Nothing it prints
    names the mirror: the gate record's tail""")
    EOF
    uv run --group dev ruff check --output-format concise . && uv run --group dev ruff format --check . | tail -1; sed -n 7700,7708p plugins/factory/scripts/factory.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:7704:101: E501 Line too long (132 > 100)
    tests/remote_gate.py:46:101: E501 Line too long (110 > 100)
    Found 2 errors.
        `round_remote` (`REMOTE_PAIRS`, 572), the 75 falling back to the local key's command; an
        attempt a remote decided ends its lines before `Build:` with `Remote: <key>`, and the output
        names it as `remote`; a fallback's ends them with `Fallback: <why>`, the remote's own reason
        (`remote_reason()`, 600), which its `why` ends with too. Each remote runs first only when it
        pays (575, `remote_pays()`): a step whose local figure is under `REMOTE_PAYS` times its remote's overhead runs its local command
        here at once on a gate's share, and an attempt weighed with both figures says how in a
        `Weighed:` line before where `Remote:` stands (the output's `weighed`), with a `why` when kept
        here. PASS only on exit 0, within `GATE_TIMEOUT`, with
        the tree as it found it. Writes only that file, its copy of the output holding no path of
    [This command modified 2 files you've previously read: tests/remote_gate.py, plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 41

Command:
    python3 - <<'EOF'
    def rep(p, a, b):
        s=open(p).read(); assert s.count(a)==1,(p,a); open(p,'w',newline="\n").write(s.replace(a,b))
    rep('plugins/factory/scripts/factory.py',
    """    pays (575, `remote_pays()`): a step whose local figure is under `REMOTE_PAYS` times its remote's overhead runs its local command
        here at once on a gate's share, and an attempt""",
    """    pays (575, `remote_pays()`): a step whose local figure is under `REMOTE_PAYS` times its
        remote's overhead runs its local command here at once on a gate's share, and an attempt""")
    EOF
    sed -n 40,50p tests/remote_gate.py
Exit: 0
Output:
    cancels a run still going and deletes the ref. Anything short of a run that reached its gate steps
    is 75, so an infrastructure fault never reads as a red build; so is a run whose gate step was
    cancelled rather than failed, by a job's `timeout-minutes` or otherwise, even mid-pytest, and one
    whose setup step timed out, as `gate.yml`'s playwright install does past its own 4 minutes. The
    line a 75 prints, "The remote gate couldn't run: <why>. The gate to run here: <command>.", is
    where the factory reads the `Fallback: <why>` line of its gate record (600). Nothing it prints
    names the mirror: the gate record's tail is committed with the change, which reaches the public repo at close.
    Every `gh` call goes to github.com, the host the push always reaches: `--hostname github.com` on
    each `gh api`, and `GH_HOST=github.com` over the caller's for the `--repo` calls.

    `shard <i> <n>` is the runner's side, which `gate.yml` calls: pytest, told `--round`, on shard

### Call 42

Command:
    python3 - <<'EOF'
    def rep(p, a, b):
        s=open(p).read(); assert s.count(a)==1,(p,a); open(p,'w',newline="\n").write(s.replace(a,b))
    rep('tests/remote_gate.py',
    """names the mirror: the gate record's tail is committed with the change, which reaches the public repo at close.
    Every `gh` call goes to github.com, the host the push always reaches: `--hostname github.com` on
    each `gh api`, and""",
    """names the mirror: the gate record's tail is committed with the change, which reaches the public
    repo at close. Every `gh` call goes to github.com, the host the push always reaches: `--hostname
    github.com` on each `gh api`, and""")
    EOF
    uv run --group dev ruff check --output-format concise . && uv run --group dev ruff format --check . | tail -1
Exit: 1
Output:
    plugins/factory/scripts/factory.py:7705:101: E501 Line too long (131 > 100)
    Found 1 error.

### Call 43

Command:
    uv run --group dev ruff check --output-format concise . && uv run --group dev ruff format --check . | tail -1 && git diff plugins/factory/scripts/factory.py | head -80
Exit: 0
Output:
    @@ -7680,12 +7699,13 @@ def cmd_gate(
         branch's `[commands] land_remote` and `bisect_remote` first, as a round's `round_check` tries
         `round_remote` (`REMOTE_PAIRS`, 572), the 75 falling back to the local key's command; an
         attempt a remote decided ends its lines before `Build:` with `Remote: <key>`, and the output
    -    names it as `remote`. Each remote runs first only when it pays (575, `remote_pays()`): a step
    -    whose local figure is under `REMOTE_PAYS` times its remote's overhead runs its local command
    -    here at once on a gate's share, and an attempt weighed with both figures says how in a
    -    `Weighed:` line before where `Remote:` stands (the output's `weighed`), with a `why` when kept
    -    here. PASS only on exit 0, within `GATE_TIMEOUT`, with
    -    the tree as it found it. Writes only that file, its copy of the output holding no path of
    +    names it as `remote`; a fallback's ends them with `Fallback: <why>`, the remote's own reason
    +    (`remote_reason()`, 600), which its `why` ends with too. Each remote runs first only when it
    +    pays (575, `remote_pays()`): a step whose local figure is under `REMOTE_PAYS` times its
    +    remote's overhead runs its local command here at once on a gate's share, and an attempt
    +    weighed with both figures says how in a `Weighed:` line before where `Remote:` stands (the
    +    output's `weighed`), with a `why` when kept here. PASS only on exit 0, within `GATE_TIMEOUT`,
    +    with the tree as it found it. Writes only that file, its copy of the output holding no path of
         this machine's (`_placeholders()`): the record is committed with the change. git's answers
         are kept for this call alone (`memo_call`, 326, 388 R8), emptied once its slot is taken. With
         `patch`, on the running patch round's build, into `build/patch-<k>.gate.md` (456 R12)."""

### Call 44

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 600 2>&1 | tail -15
Exit: 0
Output:
    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/600-remote-fallback-says-why/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 45

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 600 > /tmp/600-check.log 2>&1; echo "exit $?"; grep -E "passed|failed|round_remote|couldn't run" /tmp/600-check.log | tail -5
Exit: 0
Output:
    exit 0
    600-remote-fallback-says-why: [commands] round_remote couldn't run (exit 75), so [commands] check runs here
    All checks passed!
    10298 passed, 89 skipped in 409.67s (0:06:49)
    ✔ Validation passed
    ✔ Validation passed

### Call 46

Command:
    uv run --group dev pytest -q -n 2 tests/test_factory_gate.py tests/test_remote_gate.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 46%]
    ........................................................................ [ 70%]
    ........................................................................ [ 93%]
    ....................                                                     [100%]
    308 passed in 49.10s

### Call 47

Command:
    uv run --group dev ruff check --output-format concise .
Exit: 0
Output:
    All checks passed!

