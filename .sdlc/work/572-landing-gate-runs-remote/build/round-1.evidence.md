# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c70e360f-ced7-4aed-9b04-38735f438346
Task: build

### Call 1

Command:
    ls .sdlc/work/572-landing-gate-runs-remote/ && cat .sdlc/work/572-landing-gate-runs-remote/*.md && git log --oneline -3 && git status --short
Exit: 0
Output:
    Every landing train's tip is gated by `gate --land`, which runs the base branch's `[commands] check`
    on this machine at a gate's share of the pool. In this repo that is the full `./check.sh`: 10 of 18
    slots for nine to ten minutes (561's landing gate on 2026-12-25 took 566s), while builders and
    their round gates wait on the cores. `.sdlc/config.toml` says so on purpose: "every landing runs
    `check` in full on this machine", since `round_remote` (565, 567) runs on Linux alone and there is
    no `land_rest`, so no round gate is ever reused at a landing. A red tip's bisect
    (`bisect_check`, `./check.sh --failed`) runs here too.

    The round gate already runs off the machine, on GitHub Actions on the private gate mirror, holding
    one core here while it waits, with exit 75 falling back to the local command. The landing gate,
    the longest run the factory makes, has no remote form at all. The person asked on 2026-12-25 that
    "the test on the tip that runs the full gate as well as the long check should be run through the
    github", and chose, of the shapes shown, the whole landing gate on GitHub's Linux runners.

    ## Outcome

    - A base branch can name a remote form of its landing gate, a `[commands]` key beside `check` (say
      `land_remote`), and this repo names `./check.sh --remote`: the whole of pytest on the mirror's
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/572-landing-gate-runs-remote/intent.md; ls -R .sdlc/work/572-landing-gate-runs-remote/runs; git log --oneline -3; git status --short
Exit: 0
Output:
      `bisect_check` on 75 (spec R1, R3 to R6).
    - ~~What does the landing's gate record say of a remote run, and what `gate=` does it carry?~~
      Resolved: a `Remote: <key>` line on any attempt a remote decided, `Scope:` unchanged, and `gate=`
      stays `full` (spec R4, R7, R8).
    - ~~Is the new key the core's or the factory's alone?~~ Resolved: the core's, both keys, in
      `CONFIG_KEYS["commands"]` beside `round_remote` (spec R1).
    - ~~How many shards, and does the remote budget grow for a full suite?~~ Resolved: four shards and
      `BUDGET` unchanged until a remote run is timed; the person's first manual run decides
      (spec Verification).
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    8d11c8b1 File 2026-12-25-17
    1a26bf2f File 2026-12-25-16
    2dfe62a8 Close 567-remote-gate-holds-one-core
    ?? .sdlc/work/572-landing-gate-runs-remote/

### Call 3

Command:
    cat .sdlc/work/572-landing-gate-runs-remote/spec.md; echo ======; cat .sdlc/work/572-landing-gate-runs-remote/plan.md
Exit: 0
Output:
    ---

    # 572 — A landing gate that runs on GitHub · spec

    > Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
    > list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
    > A requirement names a check that runs with no person present; one only a person runs goes in
    > Verification.

    ## Requirements

    Nits taken in: none.

    1. **R1. Two new keys, the core's.** `[commands] land_remote` and `[commands] bisect_remote` are in `sdlc.py`'s `CONFIG_KEYS["commands"]`, beside `round_remote`. Each is null by default and unset, the string when set, and never a warning. T
       - `test_land_remote_is_a_commands_key` and `test_bisect_remote_is_a_commands_key` (tests/test_config_resolution.py);
       - `test_land_remote_is_read_from_the_base_branch_alone` and `test_bisect_remote_is_read_from_the_base_branch_alone`;
       - `test_this_repos_setup_record_is_current` (tests/test_defaults.py) fails until the record is written.
    2. **R2. The landing's full gate tries `land_remote` first.** This is where `gate <NNN> --land`, without `--build`, would run `check`: the gate is not leak-red, has no `land_rest` remainder, and is no bisected prefix. With `land_remote` set
    ...
    </persisted-output>

### Call 4

Command:
    cat .sdlc/work/572-landing-gate-runs-remote/plan.md; git status --short --ignored .sdlc/work | head; git ls-files .sdlc/work/572-landing-gate-runs-remote | head
Exit: 0
Output:
    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    ?? .sdlc/work/572-landing-gate-runs-remote/

### Call 5

Command:
    grep -n "round_remote\|REMOTE_FALLBACK_EXIT\|def _gate_step\|def _held_run\|def cmd_gate\|bisect_check\|BISECT_ENV\|land_rest" plugins/factory/scripts/factory.py | head -80; wc -l plugins/factory/scripts/factory.py check.sh tests/remote_gate.py tests/failed_gate.py conftest.py tests/conftest.py 2>/dev/null
Exit: 1
Output:
    7013:def _gate_step(root: Path, ident: str, land: bool, build: bool, patch: bool = False) -> int:
    7066:        if ran := train.land_rest_for(root, base, found):
    7068:            (command, extra), scope = ran, "land_rest"
    7074:            # branch's `bisect_check`, told the tip's red record.
    7098:    remote = _base_command(root, base, "round_remote") if scope == "round" else None
    7117:                if runs[0]["code"] == REMOTE_FALLBACK_EXIT and not runs[0]["changed"]:
    7121:                        f"[commands] round_remote couldn't run (exit {REMOTE_FALLBACK_EXIT}), so "
    7211:def cmd_gate(
    7221:    `check`). Where the base branch also names `[commands] round_remote`, the round check run off
    7223:    decides the attempt on any exit but `REMOTE_FALLBACK_EXIT`; on that, with the tree as it found
    7228:    gate a landing may stand on with its remainder (`landing.land_rest_for()`), the base branch's
    7229:    `[commands] land_rest` runs in `check`'s place, its attempt `Scope: land_rest` with a
    7231:    base branch's `[commands] bisect_check` runs in `check`'s place (`train.bisect_for()`), told
    7232:    the tip's red record in `BISECT_ENV`, its attempt `Scope: bisect` with a `Bisects:` line
       14262 plugins/factory/scripts/factory.py
          91 check.sh
         571 tests/remote_gate.py
          87 tests/failed_gate.py
         729 tests/conftest.py
       15740 total

### Call 6

Command:
    grep -n "failed\|_failed_ids\|--round\|--rest\|exitstatus\|left_out" tests/conftest.py | head -60; ls conftest.py 2>/dev/null; cat .github/workflows/gate.yml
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

### Call 7

Command:
    grep -n "SCOPE_RE\|BISECTS_RE\|def read_gate_attempts\|def pipeline_counts\|\"scope\"" scripts/run_records.py | head -30; grep -n "RECORD_NAMES" -A30 tests/test_modules.py | grep -n "SCOPE_RE\|RECORD_NAMES" ; grep -n "def _gated" -A70 scripts/retro.py | head -110
Exit: 0
Output:
    3136-def _secs(value) -> str:
    3137-    """Seconds as the report prints them, `—` for null."""
    3138-    return "—" if value is None else f"{_num(value)}s"
    3139-
    3140-
    3141-def _group_name(group: str) -> str:
    3142-    return "machine unknown" if group == UNKNOWN_MACHINE else f"class {group}"
    3143-
    3144-
    3145-def _classes_text(pipeline: dict) -> list[str]:
    3146-    """The `Machines:` line (372 R13): each class with its facts and changes, then the changes
    3147-    on no known class; none for a report from before classes were counted."""
    3148-    if "classes" not in pipeline:
    3149-        return []
    3150-
    3151-    def changes(k: int) -> str:
    3152-        return f"{k} change" + ("" if k == 1 else "s")
    3153-
    3154-    said = [
    3155-        f"{_group_name(cls)} ({_num(c['cores'])} cores, {_num(c['mem_gb'])} GB, {c['arch']}), "

### Call 8

Command:
    sed -n 2549,2600p scripts/run_records.py; sed -n 2985,3000p scripts/run_records.py; sed -n 3077,3130p scripts/run_records.py
Exit: 0
Output:
            elif attempts and line.startswith("Exit: "):
                attempts[-1]["exit"] = line[len("Exit: ") :].strip()
            elif attempts and (m := SECONDS_RE.match(line)):
                attempts[-1]["seconds"] = float(m.group(1))
            elif attempts and (m := WAITED_RE.match(line)):
                attempts[-1]["waited"] = float(m.group(1))
        return attempts


    def _login() -> str | None:
        """The login name, as pytest names its temp folder by it; None when the platform can't say."""
        try:
            return getpass.getuser() or None
        except (OSError, KeyError, ImportError):
            return None


    def placeholders(text: str, root: Path, main: Path) -> str:
        """`text` with the main checkout's root (`main`, which the caller reads from git), then
        `root` when it lies elsewhere, written as `CLONE_MARK`, then the home directory as `HOME_MARK`

### Call 9

Command:
    grep -n "remote\|^def \|^@pytest" tests/test_factory_gate.py | grep -n -i "remote" | head -60
Exit: 75
Output:
    572-landing-gate-runs-remote: the machine's slots stayed short for 303.4s, so the command didn't run

### Call 10

Command:
    grep -n -i "remote" tests/test_factory_gate.py | head -60
Exit: 0
Output:
    540:    """567 R6: with `[park] exit = 75`, the remote's 75 falls back and never parks; the round
    544:    _remote_config(root, "echo round-ran", busy)
    552:                 f"round_remote = {json.dumps(busy)}\n")  # fmt: skip
    558:def test_a_remote_round_gate_that_edits_the_tree_fails(tmp_path, capsys) -> None:
    559:    """567 R7: a remote that changes the change's files fails the attempt, whatever its exit, and
    563:    _remote_config(root, _marker(ran), "printf more >> README.md; exit 75")
    571:def test_a_remote_fallback_that_waits_past_the_slot_wait_parks(
    577:    remote = tmp_path / "remote-ran"
    578:    _remote_config(root, "echo round-ran", f"{_marker(remote)}; exit 75")
    587:    assert remote.exists(), "the remote ran on its agent slot"
    595:def test_a_remote_round_gate_never_teaches_the_gate_history(tmp_path, capsys, monkeypatch):
    596:    """567 R9: the remote's use and history rows name `step: remote-gate`, never `gate`; a
    600:    _remote_config(root, "echo round-ran", "echo remote-ran")
    612:    assert steps() == (["remote-gate"], ["remote-gate"])
    614:                 'round_remote = "echo remote-ran; exit 75"\n')  # fmt: skip
    616:    assert steps() == (["remote-gate"] * 2 + ["gate"], ["remote-gate"] * 2 + ["gate"])
    620:def test_round_remote_never_runs_outside_a_round_check(tmp_path, capsys, monkeypatch, case):
    621:    """567 R10: `round_remote` runs only where `round_check` would: never at a landing, nor in a
    624:    ran = tmp_path / "remote-ran"
    625:    _remote_config(root, "echo round-ran", _marker(ran))

### Call 11

Command:
    grep -n "bisect\|564" tests/test_train.py | head -60
Exit: 75
Output:
    572-landing-gate-runs-remote: the machine's slots stayed short for 303.3s, so the command didn't run

### Call 12

Command:
    grep -n "bisect\|564" tests/test_train.py | head -60
Exit: 0
Output:
    5574:    _commands["bisect_check"] = "narrow"
    5575:    gates = [_gate_entry("c", "FAIL"), _gate_entry("b", "PASS", **_bisected("c"))]
    5576:    state = _bisect_state(["a", "b", "c"], gates, c={"ejected": True})
    5580:    assert factory.train.bisect_for(tmp_path, state, "b") is None, "a tip runs check"
    5593:def test_a_bisect_pass_bound_to_an_old_red_is_bisected_again(tmp_path, _commands) -> None:
    5594:    """564 R7 (b): change b was ejected by a bisect; the tip, restacked, is red again by `check`.
    5595:    The bisect PASS at prefix 1, told of the tip's first red, is no verdict now: prefix 1 is
    5596:    gated again, by `bisect_check` told the new red, never read green to eject the tip."""
    5597:    _commands["bisect_check"] = "narrow"
    5601:        _gate_entry("a", "PASS", **_bisected("c")),
    5602:        _gate_entry("b", "FAIL", **_bisected("c")),
    5605:    state = _bisect_state(["a", "b", "c"], gates, b={"ejected": True},
    5610:    assert step["bisect"] == "narrow"
    5611:    command, env, said = factory.train.bisect_for(tmp_path, state, "a")
    5617:def test_a_bisect_red_next_to_a_green_ejects_the_change_at_fault(tmp_path, _commands) -> None:
    5618:    """564 R8: a bisect red at prefix 2 above a bisect green at prefix 1 ejects change b, with
    5619:    no full gate at prefix 2 first, its reason naming `bisect_check`; a `check` red says no such
    5621:    _commands["bisect_check"] = "narrow"
    5624:        _gate_entry("a", "PASS", **_bisected("c")),
    5625:        _gate_entry("b", "FAIL", **_bisected("c")),

### Call 13

Command:
    grep -n "round_remote" tests/test_config_resolution.py scripts/sdlc.py tests/test_defaults.py | head; grep -n "^def test\|^@pytest" tests/test_remote_gate.py | head -80
Exit: 0
Output:
    538:def test_the_split_is_deterministic() -> None:
    554:def test_polls_are_spaced(world, capsys, fake_time, monkeypatch) -> None:
    592:@pytest.mark.portable
    593:def test_the_verdict_by_how_the_run_ended() -> None:
    621:@pytest.mark.parametrize("how", ["never found", "never started", "startup failure"])
    622:def test_a_run_that_never_reaches_its_tests_falls_back(world, capsys, fake_time, how) -> None:
    649:def test_a_red_run_ends_with_its_failures(world, capsys, fake_time) -> None:
    685:@pytest.mark.portable
    686:def test_the_summary_keeps_every_failure_it_can() -> None:
    705:@pytest.mark.portable
    706:def test_the_redactor_replaces_every_mention() -> None:
    719:def test_output_never_names_the_mirror(world, capsys, fake_time) -> None:
    756:def test_a_spent_budget_cancels_and_falls_back(world, capsys, fake_time) -> None:
    767:def test_the_budget_fits_the_gate_timeout() -> None:
    777:def test_every_gh_call_names_github_com(world, capsys, fake_time) -> None:
    798:@pytest.mark.parametrize("sig", ["SIGTERM", "SIGINT", "SIGHUP"])
    799:def test_a_signal_cancels_and_removes_the_ref(world, sig) -> None:
    827:def test_stale_own_refs_are_swept_and_no_other(world, capsys, fake_time) -> None:
    854:@pytest.mark.portable
    855:def test_the_gate_workflow_is_read_only_and_dispatch_only() -> None:

### Call 14

Command:
    grep -n "^def \|^@pytest\|^[A-Z_]* = " tests/test_round_gate.py | head -80
Exit: 0
Output:
    342:def test_check_puts_the_suite_temp_files_under_sdlc_scratch(tmp_path: Path) -> None:
    352:def test_check_leaves_the_temp_folder_alone_without_sdlc_scratch(tmp_path: Path) -> None:
    361:def test_check_refuses_an_sdlc_scratch_that_is_no_folder(tmp_path: Path) -> None:
    374:NAMED = ["tests/test_failed_gate.py::test_the_attempt_named_is_the_one_read",
    378:def _red_gate(tmp_path: Path, tail: list[str]) -> dict[str, str]:
    394:def _failed_tail(ids: list[str], failed: int | None = None) -> list[str]:
    401:def test_check_failed_runs_pytest_alone_on_a_nameable_record(tmp_path: Path) -> None:
    410:@pytest.mark.parametrize("case", ["unset", "no-file", "no-attempt", "ruff", "fewer", "an-error"])
    411:def test_check_failed_runs_every_step_otherwise(tmp_path: Path, case: str) -> None:
    431:def _pytest(*args: str, env: dict[str, str] | None = None) -> subprocess.CompletedProcess:
    443:def test_failed_collects_only_the_ids_the_record_names(tmp_path: Path) -> None:
    454:def test_failed_with_none_of_its_ids_here_passes(tmp_path: Path) -> None:
    467:@pytest.mark.parametrize("other", ["--round", "--rest"])
    468:def test_failed_with_round_or_rest_is_a_usage_error(tmp_path: Path, other: str) -> None:
    474:def test_every_trigger_path_exists() -> None:
    487:def _local(name: str, tests: Path) -> Path | None:
    493:def _paths_named(node: ast.AST) -> list[str]:
    503:def loads(path: Path, follow: tuple[str, ...] = (), tests: Path = TESTS) -> set[str]:
    546:def test_every_load_of_a_left_out_file_is_named() -> None:
    564:def test_the_load_scan_can_fail(tmp_path) -> None:

### Call 15

Command:
    grep -n "_attempt_kind" -B3 -A30 tests/test_land.py | head -70; grep -n "def _attempt_kind" -A25 plugins/factory/scripts/landing.py
Exit: 0
Output:
    3452-def gate_kind(root: Path, folder: Path) -> str | None:
    3453-    """How change `folder`'s landing was gated (484 R11), from the passing attempt that covers it:
    3454-    in a train, the newest PASS among the gates it took part in (`_train_took_part()`), `train`
    3455-    when that one is on a later change's commit; outside one, the newest PASS in its own
    3456-    `build/land-<n>.gate.md`. With none, `none` when the base branch names no `[commands] check`
    3457-    (asked only then, 326), else None: no covering attempt to read."""
    3458-    named = factory.train.train_names(root, folder)
    3459-    if named:
    3460-        took = factory.train._train_took_part(root, named[0], folder.name)
    3461-        # A bisect's pass covers nothing (564 R9).
    3462-        tip = next((g for g in reversed(took) if factory.train.covers(g)), None)
    3463-        if tip is not None:
    3464-            mine = tip["change"] == folder.name
    3465-            return _attempt_kind(tip["exit"], tip.get("scope")) if mine else "train"
    3466-    else:
    3467-        path = factory.land_gate_path(folder, factory.land_round(folder) or 1)
    3468-        attempts = (factory.read_gate_file(path) or {"attempts": []})["attempts"]
    3469-        tip = next((a for a in reversed(attempts) if a["verdict"] == "PASS"), None)
    3470-        if tip is not None:
    3471-            return _attempt_kind(tip["exit"], tip["scope"])

### Call 16

Command:
    grep -rn "_attempt_kind\|def test_.*gate_kind" tests/ | head; grep -n "def read_gate_file" -A40 plugins/factory/scripts/*.py | head -60
Exit: 75
Output:
    572-landing-gate-runs-remote: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 17

Command:
    grep -rn "_attempt_kind\|def test_.*gate_kind" tests/ | head; grep -n "def read_gate_file" -A40 plugins/factory/scripts/*.py | head -60
Exit: 75
Output:
    572-landing-gate-runs-remote: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 18

Command:
    grep -rn "_attempt_kind\|def test_.*gate_kind" tests/ | head; grep -n "def read_gate_file" -A40 plugins/factory/scripts/*.py | head -60
Exit: 0
Output:
    plugins/factory/scripts/factory.py-5364-                             "bisects": None, "source": None, "tail": []})  # fmt: skip
    plugins/factory/scripts/factory.py-5365-            in_tail = False
    plugins/factory/scripts/factory.py-5366-        elif in_tail and line.startswith("    "):
    plugins/factory/scripts/factory.py-5367-            attempts[-1]["tail"].append(line[4:])
    plugins/factory/scripts/factory.py-5368-        elif attempts and line.startswith("Command: "):
    plugins/factory/scripts/factory.py-5369-            attempts[-1]["command"] = line[len("Command: ") :].strip()
    plugins/factory/scripts/factory.py-5370-        elif attempts and (m := run_records.SCOPE_RE.match(line)):
    plugins/factory/scripts/factory.py-5371-            attempts[-1]["scope"] = m.group(1)
    plugins/factory/scripts/factory.py-5372-        elif attempts and (m := WORKTREE_RE.match(line)):
    plugins/factory/scripts/factory.py-5373-            attempts[-1]["worktree"] = m.group(1)
    plugins/factory/scripts/factory.py-5374-        elif attempts and (m := CHANGED_RE.match(line)):
    plugins/factory/scripts/factory.py-5375-            attempts[-1]["changed"] = m.group(1)
    plugins/factory/scripts/factory.py-5376-        elif attempts and (m := UNTRACKED_RE.match(line)):
    plugins/factory/scripts/factory.py-5377-            attempts[-1]["untracked"] = int(m.group(1))
    plugins/factory/scripts/factory.py-5378-        elif attempts and (m := REUSED_LINE_RE.match(line)):
    plugins/factory/scripts/factory.py-5379-            attempts[-1]["reused"] = m.group(1)
    plugins/factory/scripts/factory.py-5380-        elif attempts and (m := BISECTS_RE.match(line)):
    plugins/factory/scripts/factory.py-5381-            attempts[-1]["bisects"] = m.group(1)
    plugins/factory/scripts/factory.py-5382-        elif attempts and (m := run_records.TIMED_OUT_RE.match(line)):
    plugins/factory/scripts/factory.py-5383-            attempts[-1]["timed_out"] = m.group(1)

### Call 19

Command:
    grep -n "gate_kind(" tests/test_land.py | head -20; sed -n 7880,7960p tests/test_land.py
Exit: 0
Output:
    def _shown_files(root: Path) -> tuple[Path, Path]:
        """The landing's record of what it last showed, and the text file its preview names (510)."""
        common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
        return common / factory.landing.LAND_SHOWN, common / factory.landing.LAND_SHOWN_TEXT


    def _signalled(root: Path, slug: str) -> Path:
        """A ready change whose `impact: breaking` is a signal, so its batch is never clear."""
        return _ready(root, slug, f"{slug}'s one", impact="breaking")


    def _note(tree: Path, *notes: str) -> None:
        """Add `- SHOWN:` notes to the change's `decision.md`: lines its `shown` gains."""
        decision = _folder(tree) / "decision.md"
        said = "".join(f"- SHOWN: {n}\n" for n in notes)
        decision.write_text(decision.read_text(encoding="utf-8") + said, encoding="utf-8")


    def _asked(capsys, root: Path, idents: list[str] | None = None) -> tuple[int, dict]:
        return _run(capsys, factory.landing.cmd_land_check, root, idents or [], asking=True)

### Call 20

Command:
    grep -n "land_rest median\|_gated\|saved_s" tests/test_retro.py | head -20
Exit: 0
Output:
    6268:def test_the_pipeline_counts_how_landings_were_gated(tmp_path: Path) -> None:
    6272:    adding none (R10); `saved_s`, the estimate; and `ready_wait` split between changes that landed
    6302:    assert gated["saved_s"] == {"estimate": 700.0, "n": 2}, "reused x 400 + rest x (400 - 100)"
    6312:            "4 of 6; landing gates ran check median 400s (2), land_rest median 100s (1); saved "
    6317:def test_gated_leaves_bisect_attempts_out_of_checks_median(tmp_path: Path) -> None:
    6337:def test_landings_gated_is_null_with_nothing_to_count(tmp_path: Path) -> None:
    6345:    assert gated["saved_s"] == {"estimate": None, "n": 0}
    7881:def _gated(root: Path, name: str, seconds: tuple[float, ...], machine: tuple = (), **kw) -> None:
    7895:    _gated(root, "001-before-the-line", (10.0,))
    7896:    _gated(root, "002-reopen-drafts", (10.0,), _on(SMALL))
    7897:    _gated(root, "003-draft-titles", (10.0,), _on(LARGE, cores=16, mem=64))
    7898:    _gated(root, "004-partial", (10.0,), ("Sdlc-Machine: cores=8",))
    7915:    _gated(one, "001-reopen-drafts", (10.0, 30.0), _on(SMALL), files=files)
    7916:    _gated(one, "002-draft-titles", (20.0,), _on(SMALL), files=files)
    7924:    _gated(two, "001-reopen-drafts", (10.0, 30.0), _on(SMALL), files=files)
    7925:    _gated(two, "002-draft-titles", (20.0,), _on(LARGE, cores=16), files=files)
    7926:    _gated(two, "003-before-the-line", (40.0,), files=files)
    7951:    _gated(root, "001-reopen-drafts", (100.0,), _on(SMALL, cores=8),
    7953:    _gated(root, "002-draft-titles", (50.0,), _on(LARGE, cores=16))
    7954:    _gated(root, "003-before-the-line", (70.0,))

### Call 21

Command:
    sed -n 255,300p scripts/sdlc.py; sed -n 325,360p tests/test_config_resolution.py; grep -n "round_remote" -r --include=*.py --include=*.md --include=*.toml --include=*.json --include=*.sh . | grep -v "^./.sdlc/work/" | grep -v "^./tests/test_factory_gate.py" | cut -c1-200
Exit: 0
Output:
    .sdlc/config.toml:10:# (tests/round_gate.py). `round_remote` runs first, on GitHub Actions on the private gate mirror
    .sdlc/config.toml:17:round_remote = "./check.sh --round --remote"
    .sdlc/work/572-landing-gate-runs-remote/intent.md:27:`check` in full on this machine", since `round_remote` (565, 567) runs on Linux alone and there is
    .sdlc/work/572-landing-gate-runs-remote/intent.md:95:  `CONFIG_KEYS["commands"]` beside `round_remote` (spec R1).
    scripts/sdlc.py:280:        "round_remote": None,
    .sdlc/work/inbox.md:284:gate's weight and never `round_remote`, so since 559 a builder's green run takes the place of the
    .sdlc/work/inbox.md:285:round gate that would have gone to GitHub Actions. Try the base branch's `round_remote` first when
    .sdlc/work/572-landing-gate-runs-remote/spec.md:20:1. **R1. Two new keys, the core's.** `[commands] land_remote` and `[commands] bisect_remote` are in `sdlc.py`'s `CONFIG_KEYS["commands"]`, beside `ro
    .sdlc/work/572-landing-gate-runs-remote/spec.md:48:   - `round_remote` still never runs at a landing.
    .sdlc/work/572-landing-gate-runs-remote/spec.md:50:   Checks: `test_land_remote_runs_only_where_a_landing_runs_check` and `test_bisect_remote_runs_only_where_bisect_check_would`, parametrized over tho
    .sdlc/work/572-landing-gate-runs-remote/spec.md:51:7. **R7. One rule for every remote: the attempt it decided says so.** A round attempt decided by `round_remote` also carries `Remote: round_remote`,
    .sdlc/work/572-landing-gate-runs-remote/spec.md:53:   - `run_records.REMOTE_RE` (`^Remote: (round_remote|land_remote|bisect_remote)$`) is read by `read_gate_attempts()` as the attempt's `remote` (None
    .sdlc/work/572-landing-gate-runs-remote/spec.md:101:**The keys and who owns them.** `land_remote` is `check` run elsewhere, and `bisect_remote` is `bisect_check` run elsewhere. They pair with their lo
    .sdlc/work/572-landing-gate-runs-remote/spec.md:108:**The factory: `_gate_step()` alone.** Today a single line picks the remote: `round_remote` when `scope == "round"`, else none. It becomes a choice
    .sdlc/work/572-landing-gate-runs-remote/spec.md:109:- `round_remote` for `scope == "round"`;
    .sdlc/work/572-landing-gate-runs-remote/spec.md:135:A fallback's attempt is the local command's, with the remote's lines first in its tail and no `Remote:`. A `Remote:` line rather than the previous d
    .sdlc/work/572-landing-gate-runs-remote/spec.md:157:**Overlap.** Change 571 (open, at build) edits `cmd_check()` and `take_check()` in `factory.py`, and tests in tests/test_factory_gate.py. This chang
    .sdlc/work/572-landing-gate-runs-remote/spec.md:199:- **Reusing `round_remote` at the landing.** A key named for the round would run at the landing, its 75 would fall back to `round_check`, a host cou
    .sdlc/work/572-landing-gate-runs-remote/runs/spec-questions.md:4:- **What does the record say of a remote run, and what does `gate=` carry?** A `Remote: <key>` line on any attempt a remote decided, wi
    .sdlc/work/572-landing-gate-runs-remote/runs/spec-questions.md:11:- **Overlap with 571.** It is open, at build, and edits `factory.py`'s `check` path and `tests/test_factory_gate.py`. Should this chan

### Call 22

Command:
    grep -n "def _gate_config\|def _on_main\|def _commit_on_main\|def _cores\|def _gate\b\|def _gate(" -A14 tests/factory_helpers.py tests/test_factory_gate.py | head -90
Exit: 0
Output:
    tests/factory_helpers.py-370-
    tests/factory_helpers.py-371-# ---------------------------------------------------------------- gates share the machine (101)
    tests/factory_helpers.py-372-
    tests/factory_helpers.py-373-
    tests/factory_helpers.py-374-FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    tests/test_factory_gate.py:1990:def _cores(monkeypatch, count: int | None) -> None:
    tests/test_factory_gate.py-1991-    """Stand in `count` usable cores, whichever way the running Python would count them."""
    tests/test_factory_gate.py-1992-    monkeypatch.setattr(os, "process_cpu_count", lambda: count, raising=False)
    tests/test_factory_gate.py-1993-    monkeypatch.delattr(os, "sched_getaffinity", raising=False)
    tests/test_factory_gate.py-1994-    monkeypatch.setattr(os, "cpu_count", lambda: count)
    tests/test_factory_gate.py-1995-
    tests/test_factory_gate.py-1996-
    tests/test_factory_gate.py-1997-@pytest.mark.portable
    tests/test_factory_gate.py-1998-@pytest.mark.parametrize(
    tests/test_factory_gate.py-1999-    ("cores", "weight", "slots", "share"),
    tests/test_factory_gate.py-2000-    [(18, 9, 18, 9), (18, 1, 1, 18), (18, 4, 6, 12), (3, 1, 4, 1), (None, 1, 1, 1),
    tests/test_factory_gate.py-2001-     (None, 3, 4, 1)],
    tests/test_factory_gate.py-2002-)  # fmt: skip
    tests/test_factory_gate.py-2003-def test_the_share_divides_the_cores(monkeypatch, cores, weight, slots, share) -> None:
    tests/test_factory_gate.py-2004-    """237 R1, 355 R11: the usable cores times the step's weight over the pool, rounded down,

### Call 23

Command:
    grep -rn "cmd_gate, root, \"008\", False, False, True\|patch=True" tests/*.py | head -5; grep -n "def cmd_check\|def take_check" -A30 plugins/factory/scripts/factory.py | grep -n "_base_command\|round_command\|def " | head; grep -n "def cmd_gate" -A40 scripts/sdlc.py | grep -n "_base\|check" | head
Exit: 0
Output:
    tests/test_autopilot.py:1216:    code, out = _run(capsys, factory.cmd_gate, root, "008", False, False, True)
    tests/test_patch_lifecycle.py:76:    assert _run(capsys, factory.cmd_gate, root, "008", False, False, True)[0] == 0
    tests/test_patch_lifecycle.py:134:    out = run(factory.cmd_gate, root, "008", False, False, True)[1]
    tests/test_patch_round.py:267:    code, out = _run(capsys, factory.cmd_gate, root, "008", False, False, True)
    tests/test_patch_round.py:297:    assert _run(capfd, factory.cmd_gate, root, "008", False, False, True)[0] == 0
    1:5872:def take_check(root: Path, folder: Path, n: int, base: str) -> dict | None:
    33:6879:def cmd_check(root: Path, ident: str) -> int:
    2:5853-    """Run the base branch's `[commands] check` on a change built by hand, from its checkout, and
    5:5856-    check is read from the base branch, never the checkout, so a change can't edit the gate that
    17:5868-    command = cfg["commands"]["check"]
    19:5870-        return _refused(f"the base branch's {HOST_DIR}/config.toml has no [commands] check")
    25:5876-    checkout = checkout_of(folder)
    26:5877-    branch = _git(checkout, "rev-parse", "--abbrev-ref", "HEAD")
    29:5880-            f"{_shown(checkout, home)} is on {branch or '?'!r}, not {folder.name}: the record "
    34:5885-    if path.is_file() and not _hand_vouched(checkout, folder, path):

### Call 24

Command:
    sed -n 1,80p tests/test_hand_gate.py | grep -n "def \|import\|cmd_gate" ; grep -n "cmd_gate(" tests/test_hand_gate.py | head -5; grep -n "def test_.*check\b\|cmd_check," tests/test_factory_gate.py | head -5
Exit: 75
Output:
    572-landing-gate-runs-remote: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 25

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_config_resolution.py -k "land_remote_is or bisect_remote_is" 2>&1 | tail -5
Exit: 0
Output:
    tests/test_config_resolution.py:370: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_config_resolution.py::test_land_remote_is_a_commands_key - ...
    FAILED tests/test_config_resolution.py::test_bisect_remote_is_a_commands_key
    2 failed, 51 deselected in 53.89s

### Call 26

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_config_resolution.py -k "land_remote_is or bisect_remote_is" 2>&1 | tail -2; uv run --quiet --script scripts/sdlc.py drift 2>&1 | head -20
Exit: 0
Output:
    {
      "base": "manifest",
      "version": {
        "manifest": "2.2.0",
        "plugin": "2.2.0"
      },
      "breaking": [],
      "refresh": [],
      "report": [
        {
          "what": "config",
          "where": "commands.land_remote",
          "class": "new",
          "default": null,
          "detail": "new since 2.2.0; docs/REFERENCE.md says what it does"
        },
        {
          "what": "config",
          "where": "commands.bisect_remote",
          "class": "new",

### Call 27

Command:
    uv run --quiet --script scripts/sdlc.py record 2>&1 | tail -5; git diff --stat; uv run --quiet --script scripts/sdlc.py drift 2>&1 | grep -c '"where"'
Exit: 0
Output:
      wrote  .sdlc/setup.json  (plugin 2.2.0, 3 doc(s))
     .sdlc/setup.json                |  2 ++
     scripts/sdlc.py                 |  7 +++++++
     tests/test_config_resolution.py | 25 +++++++++++++++++++++++++
     3 files changed, 34 insertions(+)
    0

### Call 28

Command:
    grep -rln "read_gate_attempts(" tests/ ; sed -n 2008,2020p tests/test_modules.py; grep -n "def test.*read_gate_attempts\|def test.*gate_attempt" tests/*.py | head
Exit: 0
Output:
    tests/test_retro.py
    tests/test_factory_gate.py
    tests/test_modules.py
    tests/fixtures/evidence-561-behaviour.evidence.md

    # R3: every copy of the factory's record parsing, in the module.
    RECORD_NAMES = {
        # regexes
        "VERDICT_RE", "DECISION_RE", "CHANGE_RE", "LEDGER_RE", "REASON_RE", "LOOK_SOURCE_RE",
        "KEPT_RE", "DROPPED_RE", "STOPPED_RE", "NEXT_RE", "PROBLEM_RE", "STEP_RE", "AFTER_RE",
        "ROUND_RE", "UPGRADED_FILE_RE", "LIMIT_RE", "REVIEWERS_RE", "SINCE_RE", "STUCK_RE",
        "UNTESTABLE_RE", "MOVES_RE", "TRAIN_RE", "WAITS_RE", "GATE_FAIL_RE", "ATTEMPT_VERDICT_RE",
        "BUILD_RE", "SECONDS_RE", "WAITED_RE", "DEPTH_RE", "TRAIN_GATE_RE", "SCOPE_RE",
        # constants and paths
        "REASON_KINDS", "DECIDED", "SETTLED", "STOPPED", "STEP", "LAND_STEP", "LAND_STOPS",
        "LAND_STEPS", "AGENT_TIMEOUT", "RECONSIDER", "VERIFIED", "COSTS", "LAND_TIMES", "PAUSES",
        "REVIEWERS", "OPEN_BOX", "NO_DECISION", "GARBLED_LEDGER", "HAND_GATE", "CLONE_MARK",
    tests/test_factory_gate.py:639:def test_every_gate_attempt_records_its_slot_wait(tmp_path, capsys) -> None:

### Call 29

Command:
    grep -n "read_gate_attempts(" tests/test_retro.py tests/test_factory_gate.py | head; grep -n "^def test_.*scope\|def test_.*bisect.*record\|def test_.*attempt.*scope" tests/test_retro.py tests/test_factory_gate.py | head
Exit: 0
Output:
    tests/test_retro.py:6306:    [rest] = sdlc.run_records.read_gate_attempts(_land_gate(100.0, "land_rest"))
    tests/test_retro.py:6308:    [reused] = sdlc.run_records.read_gate_attempts(_land_gate(None))
    tests/test_retro.py:6330:    [bisect] = sdlc.run_records.read_gate_attempts(_land_gate(5.0, "bisect"))
    tests/test_factory_gate.py:269:    read = factory.run_records.read_gate_attempts(BISECT_RECORD)
    tests/test_retro.py:6349:def test_round_check_misses_need_a_scoped_change(tmp_path: Path) -> None:
    tests/test_factory_gate.py:303:def test_a_round_attempt_says_its_scope(tmp_path, capsys) -> None:

### Call 30

Command:
    grep -n "^DECISION_FILE" scripts/run_records.py; uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "remote_line_reads" 2>&1 | tail -4
Exit: 0
Output:
    67:DECISION_FILE = "decision.md"
    FAILED tests/test_factory_gate.py::test_a_remote_line_reads_as_the_attempts_remote[round_remote]
    FAILED tests/test_factory_gate.py::test_a_remote_line_reads_as_the_attempts_remote[land_remote]
    FAILED tests/test_factory_gate.py::test_a_remote_line_reads_as_the_attempts_remote[bisect_remote]
    3 failed, 160 deselected in 0.44s

### Call 31

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "remote_line_reads and land_remote" 2>&1 | grep -E "Error|error" | head -5
Exit: 0
Output:
    E       ValueError: not enough values to unpack (expected 3, got 2)
    tests/test_factory_gate.py:282: ValueError

### Call 32

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "remote_line_reads and land_remote" 2>&1 | grep -E "Error|error|assert" | head -5
Exit: 0
Output:
    >       assert (first["remote"], first["scope"]) == (key, "bisect"), first
    E       KeyError: 'remote'
    tests/test_factory_gate.py:284: KeyError

### Call 33

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "remote_line_reads or bisect_attempt_reads" 2>&1 | tail -2; uv run --group dev pytest -q -p no:randomly tests/test_modules.py -k "record" 2>&1 | tail -2
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed, 159 deselected in 0.08s
    .....................                                                    [100%]
    21 passed, 178 deselected in 3.84s

### Call 34

Command:
    grep -n "\"level\"" plugins/factory/scripts/machine_pool.py | head -5; grep -n "cmd_check, root\|factory.cmd_check(" tests/test_factory_gate.py | head -3; grep -n "sdlc.cmd_gate(\|cmd_gate, " tests/test_hand_gate.py | head -3; grep -n "^def _\w*(" tests/test_hand_gate.py | head -20
Exit: 0
Output:
    29:def _load(name: str, path: Path):
    59:def _git(root: Path, *args: str) -> str:
    66:def _write(path: Path, text: str) -> None:
    71:def _base_check(root: Path, command: str | None) -> None:
    105:def _folder(root: Path) -> Path:
    172:def _gate(root: Path, capsys, ident: str = "008") -> tuple[int, dict | None]:
    178:def _record(root: Path) -> str:
    193:def _no_trunk(root: Path) -> None:
    197:def _no_check(root: Path) -> None:
    201:def _bad_config(root: Path) -> None:
    208:def _ambiguous(root: Path) -> None:
    212:def _factory_run(root: Path) -> None:
    216:def _other_branch(root: Path) -> None:
    248:def _masked(text: str) -> list[str]:
    569:def _status_line(root: Path, capsys, monkeypatch) -> str:
    648:def _no_factory(monkeypatch) -> None:
    654:def _factory_on(monkeypatch) -> None:
    658:def _on_main(root: Path, factory_toml: str | None) -> None:
    671:def _common(root: Path) -> Path:
    675:def _hold(script: str, *args: str) -> subprocess.Popen:

### Call 35

Command:
    grep -n "def _read_gates" -A45 plugins/factory/scripts/train.py | head -70; sed -n 1,60p tests/test_train.py | grep -n "import\|from"
Exit: 0
Output:
    16:import io
    17:import json
    18:import os
    19:import re
    20:import shutil
    21:import signal
    22:import subprocess
    23:import sys
    24:import threading
    25:import time
    26:from datetime import UTC, datetime
    27:from pathlib import Path
    29:import in_process
    30:import intents
    31:import pytest
    32:from factory_helpers import _recorded, git_calls, said_calls
    33:from train_driver import asked, drive_train, fake_claude, verdict, verified
    34:from uv_run import uv_script
    40:    spec = importlib.util.spec_from_file_location(name, path)
    41:    mod = importlib.util.module_from_spec(spec)

### Call 36

Command:
    grep -n "^def _run\b\|^def _run(" -A8 tests/factory_helpers.py; grep -n "^def _land\|^def _landing" tests/test_factory_gate.py
Exit: 0
Output:
    132:def _run(capsys, fn, *args) -> tuple[int, dict]:
    133-    code = fn(*args)
    134-    return code, json.loads(capsys.readouterr().out)
    135-
    136-
    137-def _review(root: Path, n: int, role: str, verdict: str, *changes: str) -> None:
    138-    folder = root / ".sdlc" / "work" / NAME / "reviews" / f"round-{n}"
    139-    folder.mkdir(parents=True, exist_ok=True)
    140-    body = "".join(f"- CHANGE: {c}\n" for c in changes)

### Call 37

Command:
    uv run --group dev pytest -q -p no:randomly -n 4 tests/test_factory_gate.py -k "remote_landing or land_remote" 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed" | head -30
Exit: 0
Output:
    FAILED tests/test_factory_gate.py::test_a_remote_landing_gate_decides_on_its_own_exit[3]
    FAILED tests/test_factory_gate.py::test_a_remote_landing_gate_decides_on_its_own_exit[0]
    FAILED tests/test_factory_gate.py::test_a_remote_landing_gate_that_edits_the_tree_fails
    FAILED tests/test_factory_gate.py::test_a_remote_landing_gate_holds_one_agent_slot
    FAILED tests/test_factory_gate.py::test_a_remote_landing_gate_decides_on_its_own_exit[1]
    FAILED tests/test_factory_gate.py::test_a_remote_landing_75_never_parks - Key...
    FAILED tests/test_factory_gate.py::test_a_remote_landing_fallback_that_waits_past_the_slot_wait_parks
    FAILED tests/test_factory_gate.py::test_a_remote_landing_fallback_is_one_attempt_of_check
    ERROR tests/test_factory_gate.py::test_land_remote_runs_only_where_a_landing_runs_check[round]
    ERROR tests/test_factory_gate.py::test_land_remote_runs_only_where_a_landing_runs_check[full round]
    ERROR tests/test_factory_gate.py::test_land_remote_runs_only_where_a_landing_runs_check[land_rest]
    ERROR tests/test_factory_gate.py::test_land_remote_runs_only_where_a_landing_runs_check[bisect]
    ERROR tests/test_factory_gate.py::test_land_remote_runs_only_where_a_landing_runs_check[leak]
    ERROR tests/test_factory_gate.py::test_land_remote_runs_only_where_a_landing_runs_check[check]
    ERROR tests/test_factory_gate.py::test_land_remote_runs_only_where_a_landing_runs_check[hand]
    ERROR tests/test_factory_gate.py::test_land_remote_runs_only_where_a_landing_runs_check[land build]
    8 failed, 2 passed, 8 errors in 1.82s

### Call 38

Command:
    uv run --group dev pytest -q -p no:randomly -n 4 tests/test_factory_gate.py -k "land_remote_runs_only" 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed|^E " | head -30
Exit: 0
Output:
    8 passed in 1.04s

### Call 39

Command:
    uv run --group dev pytest -q -p no:randomly -n 4 tests/test_factory_gate.py -k "remote or land_remote" 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed|^E " | head -30
Exit: 0
Output:
    E       KeyError: 'level'
    E       KeyError: 'parked'
    FAILED tests/test_factory_gate.py::test_a_remote_landing_gate_holds_one_agent_slot
    FAILED tests/test_factory_gate.py::test_a_remote_landing_fallback_that_waits_past_the_slot_wait_parks
    2 failed, 30 passed in 3.97s

### Call 40

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "remote_landing_fallback_that_waits or remote_landing_gate_holds" 2>&1 | grep -E "^E " | head -12; grep -n "def _gate_busy" -A30 plugins/factory/scripts/parking.py | grep -n "land" 
Exit: 0
Output:
    E       KeyError: 'level'
    E       KeyError: 'parked'
    1:219:def _gate_busy(root: Path, folder: Path, n: int, busy: dict, cfg: dict, land: bool) -> int:
    3:221-    `SLOT_WAIT` for a slot: no attempt is written. A landing's gate gives a `problem` naming what
    8:226-    if land:
    9:227-        out["problem"] = f"the landing's gate was answered {busy_line(busy)}: run it again then"

### Call 41

Command:
    sed -n 520,545p plugins/factory/scripts/machine_pool.py; grep -n "def busy_line" -A8 plugins/factory/scripts/*.py scripts/run_records.py | head -12
Exit: 0
Output:
            "kind": "agent" if kind == "ui-agent" else kind, "level": level,
            "share": machine_share(weight, slots), "weight": need, "nested": held, "pool": slots,
            "admitted": "weight",
        }  # fmt: skip
        # Its mode, decided once as it enters (366 R5): `fit` only with a measure for its step and
        # level and a CPU reading now; else `weight`, today's, with no CPU read past this one.
        # `seen`, the last CPU reading it took, is kept with each memory reading (449), never read
        # for it: a step admitted by weight reads none, and keeps none.
        cores, seen = None, None
        if where is not None and need > 0:
            cores = measured_cores(_history_rows(where), used["step"], level, size)
    plugins/factory/scripts/parking.py:214:def busy_line(busy: dict) -> str:
    plugins/factory/scripts/parking.py-215-    """One line for a busy answer: what is held, by whom, and until when the host said."""
    plugins/factory/scripts/parking.py-216-    return f"busy: {busy['resource']} held by {busy['holder']} until {busy['until'] or 'unknown'}"
    plugins/factory/scripts/parking.py-217-
    plugins/factory/scripts/parking.py-218-
    plugins/factory/scripts/parking.py-219-def _gate_busy(root: Path, folder: Path, n: int, busy: dict, cfg: dict, land: bool) -> int:
    plugins/factory/scripts/parking.py-220-    """A gate the host answered busy with the tree as it found it, or that waited past
    plugins/factory/scripts/parking.py-221-    `SLOT_WAIT` for a slot: no attempt is written. A landing's gate gives a `problem` naming what
    plugins/factory/scripts/parking.py-222-    is held, which stops a train rather than ejecting (R13); a build round's parks the change in

### Call 42

Command:
    grep -n "HOLD_GLOB\|hold = {\|\"weight\": " plugins/factory/scripts/machine_pool.py scripts/run_records.py | head; grep -n "TICKET_GLOB\|ticket = {" plugins/factory/scripts/machine_pool.py scripts/run_records.py | head -5
Exit: 0
Output:
    plugins/factory/scripts/machine_pool.py:146:                  "weight": weight, "turn": turn}  # fmt: skip
    plugins/factory/scripts/machine_pool.py:268:        found = sorted(where.glob(factory.run_records.HOLD_GLOB))
    plugins/factory/scripts/machine_pool.py:536:        "share": machine_share(weight, slots), "weight": need, "nested": held, "pool": slots,
    plugins/factory/scripts/machine_pool.py:700:            "change": change, "kind": kind, "step": step or kind, "weight": need,
    plugins/factory/scripts/machine_pool.py:748:        paths = sorted(where.glob(factory.run_records.HOLD_GLOB))
    plugins/factory/scripts/machine_pool.py:1114:        for path in where.glob(factory.run_records.HOLD_GLOB):
    scripts/run_records.py:3287:    data = {"kind": "gate", "weight": 1, **data}
    scripts/run_records.py:3440:HOLD_GLOB = "sdlc-factory-gate-hold-*.json"
    plugins/factory/scripts/machine_pool.py:144:        ticket = {"change": change, "level": level, "dependents": dependents,
    plugins/factory/scripts/machine_pool.py:403:    for path in sorted(where.glob(factory.run_records.TICKET_GLOB)):
    scripts/run_records.py:3258:TICKET_GLOB = "sdlc-factory-gate-ticket-*.json"

### Call 43

Command:
    uv run --group dev pytest -q -p no:randomly -n 4 tests/test_factory_gate.py -k "remote or land_remote" 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed|^E " | head -30
Exit: 0
Output:
    32 passed in 3.68s

### Call 44

Command:
    uv run --group dev pytest -q -p no:randomly -n 4 tests/test_factory_gate.py -k "remote_round_gate_decides or remote_fallback_is_one" 2>&1 | tail -1
Exit: 0
Output:
    4 passed in 2.68s

### Call 45

Command:
    uv run --group dev pytest -q -p no:randomly -n 4 tests/test_factory_gate.py -k "land_remote_runs_only" 2>&1 | grep -E "^FAILED|passed|failed|AssertionError" | head
Exit: 0
Output:
    E       AssertionError: land_remote ran outside a landing's check
    tests/test_factory_gate.py:871: AssertionError
    E       AssertionError: land_remote ran outside a landing's check
    tests/test_factory_gate.py:871: AssertionError
    E       AssertionError: land_remote ran outside a landing's check
    tests/test_factory_gate.py:871: AssertionError
    FAILED tests/test_factory_gate.py::test_land_remote_runs_only_where_a_landing_runs_check[land build]
    FAILED tests/test_factory_gate.py::test_land_remote_runs_only_where_a_landing_runs_check[bisect]
    FAILED tests/test_factory_gate.py::test_land_remote_runs_only_where_a_landing_runs_check[land_rest]
    3 failed, 5 passed in 1.31s

### Call 46

Command:
    uv run --group dev pytest -q -p no:randomly -n 4 tests/test_factory_gate.py -k "land_remote_runs_only" 2>&1 | grep -E "^FAILED|passed|failed" | head
Exit: 0
Output:
    FAILED tests/test_factory_gate.py::test_land_remote_runs_only_where_a_landing_runs_check[land build]
    FAILED tests/test_factory_gate.py::test_land_remote_runs_only_where_a_landing_runs_check[bisect]
    FAILED tests/test_factory_gate.py::test_land_remote_runs_only_where_a_landing_runs_check[round]
    FAILED tests/test_factory_gate.py::test_land_remote_runs_only_where_a_landing_runs_check[land_rest]
    FAILED tests/test_factory_gate.py::test_land_remote_runs_only_where_a_landing_runs_check[full round]
    5 failed, 3 passed in 1.08s

### Call 47

Command:
    uv run --group dev pytest -q -p no:randomly -n 4 tests/test_factory_gate.py -k "remote_landing" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head -20
Exit: 0
Output:
    E       KeyError: 'why'
    E       AssertionError: assert (0, 'PASS', '0') == (1, 'FAIL', '1')
    E
    E         At index 0 diff: 0 != 1
    E         Use -v to get more diff
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-190/popen-gw0/test_a_remote_landing_gate_hol0/remote.holds'
    E       AssertionError: assert (0, 'PASS', '0') == (1, 'FAIL', '3')
    E
    E         At index 0 diff: 0 != 1
    E         Use -v to get more diff
    E       AssertionError: check ran after a remote that decided
    E       assert not True
    E        +  where True = exists()
    E        +    where exists = PosixPath('<tmp>/pytest-of-<user>/pytest-190/popen-gw0/test_a_remote_landing_gate_dec0/check-ran').exists
    E       AssertionError: the remote ran on its agent slot
    E       assert False
    E        +  where False = exists()
    E        +    where exists = PosixPath('<tmp>/pytest-of-<user>/pytest-190/popen-gw3/test_a_remote_landing_fallback0/remote-ran').exists
    E       KeyError: 'why'
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'attempt': 1, 'verdict': 'PASS', ...}

### Call 48

Command:
    uv run --group dev pytest -q -p no:randomly -n 4 tests/test_factory_gate.py -k "remote_landing_fallback_is_one or remote_landing_75" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head -8
Exit: 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'verdict': 'BUSY', 'busy': {'resource': 'staging db', 'holder': 'unknown', 'until': None}, ...}
    E       assert (1 == 0)
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'attempt': 1, 'verdict': 'FAIL', ...}
    E       assert (1 == 0)
    FAILED tests/test_factory_gate.py::test_a_remote_landing_75_never_parks - Ass...
    FAILED tests/test_factory_gate.py::test_a_remote_landing_fallback_is_one_attempt_of_check
    2 failed in 1.14s

### Call 49

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py -k "remote_landing_gate_that_edits" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head -4
Exit: 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'attempt': 1, 'verdict': 'FAIL', ...}
    E       assert (1 == 1 and 'FAIL' == 'FAIL'
    E
    E           FAIL and '0' == '75'

### Call 50

Command:
    uv run --group dev pytest -q -p no:randomly -n 4 tests/test_factory_gate.py -k "remote_round_gate_decides or remote_landing_gate_decides" 2>&1 | grep -E "^FAILED|passed|failed" | head -8
Exit: 0
Output:
    FAILED tests/test_factory_gate.py::test_a_remote_landing_gate_decides_on_its_own_exit[0]
    FAILED tests/test_factory_gate.py::test_a_remote_round_gate_decides_on_its_own_exit[3]
    FAILED tests/test_factory_gate.py::test_a_remote_round_gate_decides_on_its_own_exit[0]
    FAILED tests/test_factory_gate.py::test_a_remote_round_gate_decides_on_its_own_exit[1]
    FAILED tests/test_factory_gate.py::test_a_remote_landing_gate_decides_on_its_own_exit[3]
    FAILED tests/test_factory_gate.py::test_a_remote_landing_gate_decides_on_its_own_exit[1]
    6 failed in 1.13s

### Call 51

Command:
    uv run --group dev pytest -q -p no:randomly -n 4 tests/test_factory_gate.py -k "remote_line_reads" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head -4
Exit: 0
Output:
    E       AssertionError: {'verdict': 'PASS', 'build': 'abc', 'exit': '0', 'seconds': 4.0, ...}
    E       assert (None, 'bisect') == ('round_remote', 'bisect')
    E
    E         At index 0 diff: None != 'round_remote'

### Call 52

Command:
    uv run --group dev pytest -q -p no:randomly -n 4 tests/test_factory_gate.py -k "remote or land_remote or scope or bisect" 2>&1 | tail -1; git diff --stat
Exit: 0
Output:
    34 passed in 3.63s
     .sdlc/setup.json                   |   2 +
     plugins/factory/scripts/factory.py |  31 ++++-
     scripts/run_records.py             |  20 +++-
     scripts/sdlc.py                    |   7 ++
     tests/test_config_resolution.py    |  25 ++++
     tests/test_factory_gate.py         | 235 +++++++++++++++++++++++++++++++++++++
     tests/test_modules.py              |   1 +
     7 files changed, 310 insertions(+), 11 deletions(-)

### Call 53

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_patch_round.py -k "never_runs_land_remote or patch_gate_runs_round_check" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head -6
Exit: 0
Output:
    E       NameError: name 'attempt' is not defined
    FAILED tests/test_patch_round.py::test_a_patch_gate_never_runs_land_remote - ...
    1 failed, 1 passed, 15 deselected in 0.92s

### Call 54

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_patch_round.py -k "never_runs_land_remote or patch_gate_runs_round_check" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head -6
Exit: 0
Output:
    2 passed, 15 deselected in 1.21s

### Call 55

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_patch_round.py -k "never_runs_land_remote" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head -4
Exit: 0
Output:
    E           AssertionError: {'change': '008-reopen-drafts', 'round': None, 'attempt': 1, 'verdict': 'PASS', ...}
    E           assert (0 == 0 and 'PASS' == 'PASS'
    E
    E               PASS and 'remote' not in {'change': '008-reopen-drafts', 'round': None, 'attempt': 1, 'verdict': 'PASS', ...})

### Call 56

Command:
    sed -n 36,80p tests/test_train.py; grep -n "^factory = \|^from factory_helpers\|factory = _load" tests/factory_helpers.py | head
Exit: 0
Output:
        """349 R6: outside the boundary set this file's fixture puts the stand-ins in place, so a
        loop step and an `sdlc.py` call run in this process, and a script process is refused."""
        assert factory._sdlc.__module__ == "in_process" and hasattr(factory._sdlc, "__wrapped__")
        assert factory.train._run_one.__module__ == "in_process"
        assert factory.train._run_group.__module__ == "in_process"
        with pytest.raises(in_process.InProcessRefused, match="sdlc.py"):
            subprocess.run([sys.executable, str(ROOT / "scripts" / "sdlc.py"), "config"])


    @pytest.fixture(autouse=True)
    def _editor_fails(monkeypatch) -> None:
        """334: an editor that fails, so a rebase that lost its own `GIT_EDITOR=true` fails here
        rather than taking the shell's."""
        monkeypatch.setenv("GIT_EDITOR", "false")


    INBOX = ".sdlc/work/inbox.md"
    REGISTER = "# Inbox\n\n> The register.\n\n## [2026-10-01-1] [idea] Keep drafts\n\nThe first.\n"

    28:factory = _load("factory_under_test", ROOT / "plugins" / "factory" / "scripts" / "factory.py")

### Call 57

Command:
    uv run --group dev pytest -q -p no:randomly -n 4 tests/test_factory_gate.py -k "remote_bisect or bisect_remote" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head -20
Exit: 0
Output:
    13 passed in 2.26s

### Call 58

Command:
    uv run --group dev pytest -q -p no:randomly -n 4 tests/test_factory_gate.py -k "remote_bisect" 2>&1 | grep -E "^FAILED|passed|failed|^E  .*(Error|assert)" | head -12
Exit: 0
Output:
    E       AssertionError: assert (0, 'PASS', '0') == (1, 'FAIL', '3')
    E       AssertionError: assert (0, 'PASS', '0') == (1, 'FAIL', '1')
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'attempt': 1, 'verdict': 'PASS', ...}
    E       assert (not True)
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-215/popen-gw0/test_a_remote_bisect_holds_one0/remote.holds'
    E       KeyError: 'why'
    FAILED tests/test_factory_gate.py::test_a_remote_bisect_decides_on_its_own_exit[3]
    FAILED tests/test_factory_gate.py::test_a_remote_bisect_decides_on_its_own_exit[1]
    FAILED tests/test_factory_gate.py::test_a_remote_bisect_decides_on_its_own_exit[0]
    FAILED tests/test_factory_gate.py::test_a_remote_bisect_holds_one_agent_slot_and_is_told_the_red
    FAILED tests/test_factory_gate.py::test_a_remote_bisect_fallback_runs_bisect_check_here
    5 failed in 1.25s

### Call 59

Command:
    uv run --group dev pytest -q -p no:randomly -n 4 tests/test_factory_gate.py -k "bisect_remote_runs_only" 2>&1 | grep -E "^FAILED|passed|failed" | head -12
Exit: 0
Output:
    FAILED tests/test_factory_gate.py::test_bisect_remote_runs_only_where_bisect_check_would[land_rest]
    FAILED tests/test_factory_gate.py::test_bisect_remote_runs_only_where_bisect_check_would[tip]
    FAILED tests/test_factory_gate.py::test_bisect_remote_runs_only_where_bisect_check_would[round]
    FAILED tests/test_factory_gate.py::test_bisect_remote_runs_only_where_bisect_check_would[land build]
    FAILED tests/test_factory_gate.py::test_bisect_remote_runs_only_where_bisect_check_would[patch]
    FAILED tests/test_factory_gate.py::test_bisect_remote_runs_only_where_bisect_check_would[full round]
    6 failed, 1 passed in 1.17s

### Call 60

Command:
    grep -n "def _named_gate\|def _train_gate\|_read_gates(" plugins/factory/scripts/train.py | head; grep -n "def _repo\|def _ready\|def _begin\|def _landed_gate_text\|def _gate_field\|def _closes\|def _commit\b\|def _commit(" tests/test_train.py
Exit: 0
Output:
    871:def _train_gate(main: Path, cfg: dict, state: dict, trees: dict[str, Path]) -> dict | None:
    907:def _named_gate(main: Path, cfg: dict, state: dict, trees: dict[str, Path]) -> dict | None:
    924:    if forged := _read_gates(main, state, trees):
    1353:    train, recorded once each in the state (`builds`), oldest first, as `_read_gates()` does; and
    1381:def _read_gates(main: Path, state: dict, trees: dict[str, Path]) -> list[str]:
    805:def _repo(tmp_path: Path, check: str | None = None) -> Path:
    823:def _ready(
    947:def _begin(root: Path, capsys, by: str = "auto", *idents: str) -> dict:
    1272:def _closes(root: Path) -> dict[str, str]:
    2741:def _commit(root: Path, paths: dict[str, str], subject: str) -> str:
    5299:def _gate_field(root: Path, name: str) -> str | None:
    5305:def _landed_gate_text(root: Path, name: str) -> str:

### Call 61

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_train.py -k "remote_bisect_red_ejects" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head -10
Exit: 0
Output:
    1 passed, 382 deselected in 0.87s

### Call 62

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_train.py -k "remote_bisect_red_ejects" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head -4
Exit: 0
Output:
    E       AssertionError: ({'next': 'gate', 'change': 'a', 'prefix': 1, 'of': 3, ...}, [{'change': 'a', 'commit': 'aaaa1234', 'attempt': 1, 'ver...', 'attempt': 1, 'verdict': 'FAIL', ...}, {'change': 'c', 'commit': 'cccc1234', 'attempt': 1, '
    E       assert ('gate', 'a') == ('eject', 'b')
    E
    E         At index 0 diff: 'gate' != 'eject'

### Call 63

Command:
    git diff --stat -- plugins/factory/scripts/train.py; timeout 840 uv run --group dev pytest -q -p no:randomly -n 3 tests/test_train.py -k "remote_tip_gate_covers or red_remote_tip_is_bisected or bisect_remote_is_read" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head -20
Exit: 0
Output:
    E       AssertionError: GATE: FAIL
    E
    E         ## Attempt 1
    E
    E         Verdict: FAIL
    E         Command: test ! -f bb.txt
    E         Remote: land_remote
    E         Build: 9e1ad989111db533
    E         Exit: 1
    E         Python: <home>/.local/share/mise/installs/python/latest/bin/python
    E         Seconds: 0.0
    E         Waited: 0.0
    E         Tree: unchanged
    E
    E         Last 80 lines of its output:
    E
    E             (no output)
    E       assert 1 == 2
    E        +  where 1 = <built-in method count of str object at 0x107b6feb0>('Command: test ! -f bb.txt\nRemote: land_remote\n')
    E        +    where <built-in method count of str object at 0x107b6feb0> = 'GATE: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nCommand: test ! -f bb.txt\nRemote: land_remote\nBuild: 9e1ad989111db533\...ython/latest/bin/python\nSeconds: 0.0\nWaite

### Call 64

Command:
    timeout 840 uv run --group dev pytest -q -p no:randomly -n 3 tests/test_train.py -k "remote_tip_gate_covers or red_remote_tip_is_bisected or bisect_remote_is_read" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head -20
Exit: 0
Output:
    3 passed in 7.72s

### Call 65

Command:
    timeout 840 uv run --group dev pytest -q -p no:randomly -n 3 tests/test_train.py tests/test_factory_gate.py -k "bisect_remote_is_read or land_remote_is_read" 2>&1 | grep -E "^FAILED|passed|failed|^E  .*Assert" | head -8
Exit: 0
Output:
                    # 484 R4: what the round check left out, on the tree it passed, told the same paths.
                    # 484 R4: what the round check left out, on the tree it passed, told the same paths.
    FAILED tests/test_factory_gate.py::test_land_remote_is_read_from_the_base_branch_alone
    FAILED tests/test_train.py::test_bisect_remote_is_read_from_the_base_branch_alone
    2 failed in 4.27s

### Call 66

Command:
    timeout 840 uv run --group dev pytest -q -p no:randomly -n 3 tests/test_train.py tests/test_factory_gate.py -k "bisect_remote_is_read or land_remote_is_read" 2>&1 | grep -E "^E  " | grep -v "^E  *$" | head -12
Exit: 0
Output:
    E       KeyError: 'commands'
    E       KeyError: 'commands'

### Call 67

Command:
    timeout 840 uv run --group dev pytest -q -p no:randomly -n 3 tests/test_train.py tests/test_factory_gate.py -k "bisect_remote_is_read or land_remote_is_read" 2>&1 | grep -E "^E  .*(Error|assert)|passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'attempt': 1, 'verdict': 'PASS', ...}
    E       assert (0 == 0 and 'PASS' == 'PASS'
    E       AssertionError: the change's own bisect_remote never ran
    E       assert [['/private/v...ate.md', '1']] == []
    2 failed in 8.50s

### Call 68

Command:
    timeout 840 uv run --group dev pytest -q -p no:randomly -n 3 tests/test_train.py -k "remote_tip_gate_covers or red_remote_tip_is_bisected" 2>&1 | grep -E "^E  .*(Error|assert)|passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: GATE: PASS
    E       assert 'Command: echo remote-said\nRemote: land_remote\nBuild: ' in 'GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nCommand: true\nBuild: 763c35a0754bb6e0\nExit: 0\nPython: <home>/.local/s...ython/latest/bin/python\nSeconds: 0.0\nWait
    E       AssertionError: {'under_way': True, 'next': 'done', 'change': None, 'worktree': None, ...}
    E       assert ('done' == 'done'
    2 failed in 6.74s

### Call 69

Command:
    git diff -- plugins/factory/scripts/factory.py | head -120
Exit: 0
Output:
                 ran_on, unseen = runs[0]["ran_on"], runs[0]["unseen"]
                 seconds = round(sum(r["seconds"] for r in runs), 1)
    @@ -7184,6 +7198,9 @@ def _gate_step(root: Path, ident: str, land: bool, build: bool, patch: bool = Fa
             said += f"Changed: {changed_digest(extra['SDLC_CHANGED'])}\n"
         if rest is not None:
             said += f"Reused: {rest['from']}\n"
    +    # 572 R7: where it ran, apart from what part of the check ran, the last line before `Build:`.
    +    if decided is not None:
    +        said += f"Remote: {decided}\n"
         lines = (
             f"Command: {command}\n{said}Build: {built}\nExit: {exit_text}\nPython: {python}\n"
             f"Seconds: {seconds}\nWaited: {waited}\nTree: {tree}\n"
    @@ -7203,6 +7220,8 @@ def _gate_step(root: Path, ident: str, land: bool, build: bool, patch: bool = Fa
             out["reused"] = rest["from"]
         if fallback:
             out["why"] = fallback
    +    if decided is not None:
    +        out["remote"] = decided
         out["to"] = path.relative_to(root).as_posix()
         return emit(out, 0 if verdict == "PASS" else 1)

### Call 70

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_train.py -k "bisect_remote_alone" 2>&1 | tail -1
Exit: 0
Output:
    1 passed, 383 deselected in 0.59s

### Call 71

Command:
    grep -n '"bisect_check")' plugins/factory/scripts/train.py
Exit: 0
Output:
    1292:    command = factory._base_command(tree, state["base"], "bisect_check")

### Call 72

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_train.py -k "bisect_remote_alone" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert ('remote', {'SDLC_RED_GATE': '<tmp>/pytest-of-<user>/pytest-239/...mote_alone_bisec0/tip/.sdlc/work/c/build/land-1.gate.md', 'SDLC_RED_ATTEMPT': '1'}, 'c/b
    1 failed, 383 deselected in 0.22s

### Call 73

Command:
    git diff --quiet -- plugins/factory/scripts/train.py && echo train-untouched; grep -n "^def _attempt\b\|^def _attempt(" tests/test_land.py
Exit: 0
Output:
    train-untouched
    7832:def _attempt(exit_: str = "0", scope: str | None = None, verdict: str = "PASS") -> str:

### Call 74

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "outside_a_train_records_its_own_gate" 2>&1 | tail -1
Exit: 0
Output:
    6 passed, 329 deselected in 1.48s

### Call 75

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "outside_a_train_records_its_own_gate" 2>&1 | grep -E "^FAILED|^E  .*assert|passed|failed" | head -3
Exit: 75
Output:
    572-landing-gate-runs-remote: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 76

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "outside_a_train_records_its_own_gate" 2>&1 | grep -E "^FAILED|^E  .*assert|passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert 'rest' == 'full'
    FAILED tests/test_land.py::test_a_landing_outside_a_train_records_its_own_gate[land_remote]
    1 failed, 5 passed, 329 deselected in 1.04s

### Call 77

Command:
    uv run --group dev pytest -q -p no:randomly -n 3 tests/test_retro.py -k "landings_were_gated or gated_leaves_bisect or landings_gated_is_null" 2>&1 | grep -E "^FAILED|^E  .*assert|passed|failed" | head -6
Exit: 75
Output:
    572-landing-gate-runs-remote: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 78

Command:
    uv run --group dev pytest -q -p no:randomly -n 3 tests/test_retro.py -k "landings_were_gated or gated_leaves_bisect or landings_gated_is_null" 2>&1 | grep -E "^FAILED|^E  .*assert|passed|failed" | head -6
Exit: 0
Output:
    E       assert {'check': {'m...None, 'n': 0}} == {'check': {'m...None, 'n': 0}}
    E       AssertionError: assert {'check': {'m...00.0, 'n': 1}} == {'check': {'m...00.0, 'n': 1}}
    FAILED tests/test_retro.py::test_gated_leaves_bisect_attempts_out_of_checks_median
    FAILED tests/test_retro.py::test_the_pipeline_counts_how_landings_were_gated
    2 failed, 1 passed in 3.49s

### Call 79

Command:
    uv run --group dev pytest -q -p no:randomly -n 3 tests/test_retro.py -k "landings_were_gated or gated_leaves_bisect or landings_gated_is_null" 2>&1 | grep -E "^FAILED|^E  .*assert|passed|failed" | head -6; uv run --group dev ruff check scripts/retro.py scripts/run_records.py plugins/factory/scripts/factory.py tests/ 2>&1 | tail -5; uv run --group dev ruff format --check scripts plugins tests 2>&1 | tail -3
Exit: 0
Output:
    3 passed in 4.57s
    5646 |         trees[name] = tmp_path / name
    5647 |         build = trees[name] / ".sdlc" / "work" / name / "build"
         |

    Found 6 errors.
        |

    2 files would be reformatted, 280 files already formatted

### Call 80

Command:
    uv run --group dev ruff check --output-format concise . 2>&1 | head -10; uv run --group dev ruff format --check . 2>&1 | head -5
Exit: 0
Output:
    scripts/retro.py:1756:101: E501 Line too long (101 > 100)
    scripts/retro.py:3139:101: E501 Line too long (101 > 100)
    tests/test_config_resolution.py:389:101: E501 Line too long (101 > 100)
    tests/test_factory_gate.py:951:101: E501 Line too long (103 > 100)
    tests/test_train.py:5579:101: E501 Line too long (101 > 100)
    tests/test_train.py:5645:16: F402 Import `verdict` from line 33 shadowed by loop variable
    Found 6 errors.
    unformatted: File would be reformatted
        --> scripts/retro.py:1756:15
         |
    1755 |     rest = [g["seconds"] for g in here if g["scope"] == "land_rest"]
         -     remote = [g["seconds"] for g in ran if g.get("remote") == "land_remote" and g["scope"] == "full"]

### Call 81

Command:
    uv run --group dev ruff check --output-format concise . 2>&1 | head -10; uv run --group dev ruff format --check . 2>&1 | grep -E "^Would|would" | head -5
Exit: 0
Output:
    All checks passed!
    unformatted: File would be reformatted
    unformatted: File would be reformatted
    2 files would be reformatted, 476 files already formatted

### Call 82

Command:
    uv run --group dev ruff format --check . 2>&1 | grep -E "^ *--> " | head; uv run --group dev ruff format --diff . 2>&1 | head -60
Exit: 0
Output:
    +        lambda root, state, name: (bisect, red, said) if bisect else None,
    +    )
         monkeypatch.setattr(factory.train, "train_gating", lambda root, folder, what: None)


    @@ -954,8 +960,10 @@
         assert cpus == "12" and told.read_text(encoding="utf-8") == "/x/land-1.gate.md|1"
         lines = _land_lines(root)
         at = lines.index(f"Command: {check}")
    -    assert lines[at + 1 : at + 3] == ["Scope: bisect",
    -                                      "Bisects: 009-x/build/land-1.gate.md attempt 1"], lines
    +    assert lines[at + 1 : at + 3] == [
    +        "Scope: bisect",
    +        "Bisects: 009-x/build/land-1.gate.md attempt 1",
    +    ], lines
         assert lines[at + 3].startswith("Build: ") and not [x for x in lines if "Remote:" in x], lines
         assert lines.index("    remote-said") < lines.index("    local-said"), lines


    2 files would be reformatted, 476 files already formatted

### Call 83

Command:
    uv run --group dev ruff format scripts/retro.py tests/test_factory_gate.py 2>&1 | tail -1 && uv run --group dev ruff format --check . | tail -1 && uv run --group dev pytest -q -p no:randomly -n 3 tests/test_retro.py -k "landings_were_gated or gated_leaves_bisect" 2>&1 | tail -1
Exit: 0
Output:
    2 files reformatted
    478 files already formatted
    2 passed in 4.79s
    [This command modified 2 files you've previously read: scripts/retro.py, tests/test_factory_gate.py. Call Read before editing.]

### Call 84

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py -k "landings_were_gated" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert {'check': {'m...00.0, 'n': 1}} == {'check': {'m...00.0, 'n': 1}}
    1 failed, 430 deselected in 3.03s

### Call 85

Command:
    grep -rn "round gate to run here" --include=*.py --include=*.md --include=*.sh . | grep -v "^./.sdlc/work" | head; uv run --group dev pytest -q -p no:randomly -n 4 tests/test_remote_gate.py -k "full_run or failed_run or each_mode or main_refuses" 2>&1 | grep -E "^FAILED|^ERROR|passed|failed" | head -14
Exit: 0
Output:
    tests/remote_gate.py:541:        gate.say(f"The remote gate couldn't run: {why}. The round gate to run here: {LOCAL_GATE}.")
    tests/remote_gate.py:548:                 f"The round gate to run here: {LOCAL_GATE}.")  # fmt: skip
    _ test_each_mode_falls_back_naming_its_local_gate[failed-./check.sh --failed] __
    capsys = <_pytest.capture.CaptureFixture object at 0x1076ec6b0>, mode = 'failed'
    local = './check.sh --failed'
            [("round", "./check.sh --round"), ("full", "./check.sh"), ("failed", "./check.sh --failed")],
    _____________ test_a_failed_run_with_no_ids_pushes_nothing[unset] ______________
    world = namespace(repo=PosixPath('<tmp>/pytest-of-<user>/pytest-268/pope.../7hp7dyv131s3j_278136t8cr0000gn/T/pytest-of-<user>/pytest-268/popen-gw0/test_a_failed_run_with_no_ids_0/plan
        def test_a_failed_run_with_no_ids_pushes_nothing(world, capsys, fake_time, record) -> None:
            """572 R11: `run --failed` with no record, or one naming no ids, exits 75 saying why and
            naming `./check.sh --failed`, having pushed nothing and called no `gh`."""
    >       code, out = remote_gate.run(world.repo, env, "failed"), capsys.readouterr().out
            [("round", "./check.sh --round"), ("full", "./check.sh"), ("failed", "./check.sh --failed")],
            """572 R11: `main()` takes `run`, `run --full`, `run --failed` and `shard <i> <n>`, each to
            for args in (["run"], ["run", "--full"], ["run", "--failed"], ["shard", "2", "4"]):
    ______________ test_a_failed_run_s_shards_run_the_named_ids_alone ______________

### Call 86

Command:
    uv run --group dev pytest -q -p no:randomly -n 4 tests/test_remote_gate.py 2>&1 | grep -E "^FAILED|^ERROR|^E  .*(Error|assert)|passed|failed" | head -14
Exit: 75
Output:
    572-landing-gate-runs-remote: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 87

Command:
    uv run --group dev pytest -q -p no:randomly -n 4 tests/test_remote_gate.py 2>&1 | grep -E "^FAILED|^ERROR|^E  .*(Error|assert)|passed|failed" | head -14
Exit: 0
Output:
    47 passed in 50.37s

### Call 88

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_round_gate.py -k "sdlc_failed_ids" 2>&1 | grep -E "^E  .*(Error|assert)|passed|failed" | head -4
Exit: 0
Output:
    ______________ test_failed_ids_come_from_sdlc_failed_ids_when_set ______________
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-277/test_failed_ids_come_from_sdlc0')
        def test_failed_ids_come_from_sdlc_failed_ids_when_set(tmp_path: Path) -> None:
            """572 R12: with `SDLC_FAILED_IDS` set, as a remote bisect's runner sets it, `--failed` keeps

### Call 89

Command:
    uv run --group dev pytest -q -p no:randomly -n 4 tests/test_round_gate.py -k "failed" 2>&1 | grep -E "^E  .*(Error|assert)|passed|failed" | head -4
Exit: 0
Output:
    14 passed in 1.16s

### Call 90

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_remote_gate.py -k "full_run_dispatches" 2>&1 | grep -E "^E  .*(Error|assert)|passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: {'ref': 'a0527b92c8734ca45320ccda05591c6bd57f9528', 'id': '20261225T115039Z-b2a41aeb', 'changed': 'scripts/retro.py', 'changed_set': 'true'}
    E       assert ('scripts/retro.py', 'true') == ('', 'false')
    Remote gate passed: run 4242

### Call 91

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_remote_gate.py -k "failed_run_carries" 2>&1 | grep -E "^E  .*(Error|assert)|passed|failed" | head -3
Exit: 0
Output:
    ___________ test_a_failed_run_carries_the_ids_in_the_scratch_commit ____________
    world = namespace(repo=PosixPath('<tmp>/pytest-of-<user>/pytest-286/test...folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/pytest-of-<user>/pytest-286/test_a_failed_run_carries_the_0/plan
        def test_a_failed_run_carries_the_ids_in_the_scratch_commit(world, capsys, fake_time) -> None:

### Call 92

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_remote_gate.py -k "failed_run_carries" 2>&1 | grep -E "^E  " | head -3
Exit: 0
Output:
    E       AssertionError: gate 20261225T115059Z-ae4d49d5
    E       assert 'gate 2026122...059Z-ae4d49d5' == 'gate 2026122...test_two[x y]'
    E

### Call 93

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_remote_gate.py -k "failed_run_with_no_ids" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -3
Exit: 0
Output:
    _____________ test_a_failed_run_with_no_ids_pushes_nothing[unset] ______________
    world = namespace(repo=PosixPath('<tmp>/pytest-of-<user>/pytest-290/test...folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/pytest-of-<user>/pytest-290/test_a_failed_run_with_no_ids_0/plan
        def test_a_failed_run_with_no_ids_pushes_nothing(world, capsys, fake_time, record) -> None:

### Call 94

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_remote_gate.py -k "failed_run_with_no_ids" 2>&1 | grep -E "^E   |[0-9] (passed|failed)" | head -4
Exit: 0
Output:
    E       AssertionError: Pushed the scratch commit to the gate mirror (20261225T115126Z-6102ae0a)
    E         Remote gate run 4242 dispatched
    E         Remote gate passed: run 4242
    E

### Call 95

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_remote_gate.py -k "each_mode_falls_back" 2>&1 | grep -E "^FAILED|[0-9] (passed|failed)" | head -4
Exit: 0
Output:
    FAILED tests/test_remote_gate.py::test_each_mode_falls_back_naming_its_local_gate[full-./check.sh]
    FAILED tests/test_remote_gate.py::test_each_mode_falls_back_naming_its_local_gate[failed-./check.sh --failed]
    2 failed, 1 passed, 44 deselected in 1.27s

### Call 96

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_remote_gate.py tests/test_round_gate.py -k "main_refuses or failed_run_s_shards or sdlc_failed_ids" 2>&1 | grep -E "^FAILED|^E  +(Assert|assert)|[0-9] (passed|failed)" | head -8
Exit: 0
Output:
    E       AssertionError: assert ['round', 'fu...full', (2, 4)] == ['round', 'fu...iled', (2, 4)]
    E       AssertionError: ['<path-to-clone>/.claude/worktrees/572-landing-gate-runs-remote/.venv/bin/python', '-m', 'pytest', '-q', '-n', 'auto', ...]
    E       assert ('--failed' in ['<path-to-clone>/.claude/worktrees/572-landing-gate-runs-remote/.venv/bin/python', '-m', 'pytest', '-q', '-n', 'auto', ...])
    E       AssertionError:
    E       assert [] == ['tests/test_...ration_reads']
    FAILED tests/test_remote_gate.py::test_main_refuses_any_other_arguments - Ass...
    FAILED tests/test_remote_gate.py::test_a_failed_run_s_shards_run_the_named_ids_alone
    FAILED tests/test_round_gate.py::test_failed_ids_come_from_sdlc_failed_ids_when_set

### Call 97

Command:
    grep -n "return PYTEST" tests/remote_gate.py; uv run --group dev pytest -q -p no:randomly -n 4 tests/test_remote_gate.py tests/test_round_gate.py 2>&1 | tail -1
Exit: 75
Output:
    572-landing-gate-runs-remote: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 98

Command:
    grep -n "return PYTEST" tests/remote_gate.py; uv run --group dev pytest -q -p no:randomly -n 4 tests/test_remote_gate.py tests/test_round_gate.py 2>&1 | tail -1
Exit: 0
Output:
    203:    return PYTEST if not ids else [*PYTEST[:-1], "--failed"]
    100 passed in 60.57s (0:01:00)

### Call 99

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_remote_gate.py -k "full_run_s_shards" 2>&1 | grep -E "^E  +(Assert|assert)|[0-9] (passed|failed)" | head -3
Exit: 0
Output:
    E       AssertionError: assert [['tests/test...ark.py', ...]] == [['tests/test...oop.py', ...]]
    1 failed, 46 deselected in 0.50s

### Call 100

Command:
    uv run --group dev pytest -q -p no:randomly -n 4 tests/test_round_gate.py -k "check_" 2>&1 | grep -E "^FAILED|[0-9] (passed|failed)" | head -30
Exit: 0
Output:
    FAILED tests/test_round_gate.py::test_check_refuses_an_unknown_argument[--round ]
    FAILED tests/test_round_gate.py::test_check_refuses_an_unknown_argument[--round--remote]
    FAILED tests/test_round_gate.py::test_check_refuses_an_unknown_argument[--remote --remote]
    FAILED tests/test_round_gate.py::test_check_refuses_an_unknown_argument[--round --rest]
    FAILED tests/test_round_gate.py::test_check_refuses_an_unknown_argument[--fail]
    FAILED tests/test_round_gate.py::test_check_refuses_an_unknown_argument[--failed --round]
    FAILED tests/test_round_gate.py::test_check_refuses_an_unknown_argument[--rounds]
    FAILED tests/test_round_gate.py::test_check_refuses_an_unknown_argument[--failed tests]
    FAILED tests/test_round_gate.py::test_check_refuses_an_unknown_argument[--remote --round]
    FAILED tests/test_round_gate.py::test_check_full_remote_passes_with_the_validates_alone
    FAILED tests/test_round_gate.py::test_check_full_remote_red_runs_nothing_else[143]
    FAILED tests/test_round_gate.py::test_check_full_remote_hands_75_back - Asser...
    FAILED tests/test_round_gate.py::test_check_failed_remote_with_ids_runs_the_helper_alone[1]
    FAILED tests/test_round_gate.py::test_check_failed_remote_with_ids_runs_the_helper_alone[75]
    FAILED tests/test_round_gate.py::test_check_full_remote_red_runs_nothing_else[1]
    FAILED tests/test_round_gate.py::test_check_failed_remote_without_ids_runs_the_full_remote[0]
    FAILED tests/test_round_gate.py::test_check_full_remote_red_runs_nothing_else[3]
    FAILED tests/test_round_gate.py::test_check_failed_remote_without_ids_runs_the_full_remote[75]
    FAILED tests/test_round_gate.py::test_check_failed_remote_with_ids_runs_the_helper_alone[0]
    24 failed, 24 passed in 1.50s

### Call 101

Command:
    uv run --group dev pytest -q -p no:randomly -n 4 tests/test_round_gate.py 2>&1 | grep -E "^FAILED|[0-9] (passed|failed)" | head -10
Exit: 0
Output:
    66 passed in 3.30s

### Call 102

Command:
    uv run --group dev pytest -q -p no:randomly -n 4 tests/test_round_gate.py -k "full_remote or failed_remote" 2>&1 | grep -E "^FAILED|[0-9] (passed|failed)" | head -14
Exit: 0
Output:
    FAILED tests/test_round_gate.py::test_check_full_remote_hands_75_back - Asser...
    FAILED tests/test_round_gate.py::test_check_full_remote_red_runs_nothing_else[3]
    FAILED tests/test_round_gate.py::test_check_failed_remote_with_ids_runs_the_helper_alone[1]
    FAILED tests/test_round_gate.py::test_check_full_remote_passes_with_the_validates_alone
    FAILED tests/test_round_gate.py::test_check_full_remote_red_runs_nothing_else[143]
    FAILED tests/test_round_gate.py::test_check_failed_remote_with_ids_runs_the_helper_alone[0]
    FAILED tests/test_round_gate.py::test_check_failed_remote_with_ids_runs_the_helper_alone[75]
    FAILED tests/test_round_gate.py::test_check_full_remote_red_runs_nothing_else[1]
    FAILED tests/test_round_gate.py::test_check_failed_remote_without_ids_runs_the_full_remote[75]
    FAILED tests/test_round_gate.py::test_check_failed_remote_without_ids_runs_the_full_remote[0]
    10 failed in 0.65s

### Call 103

Command:
    sed -n 55,95p check.sh; uv run --group dev pytest -q -p no:randomly -n 4 tests/test_round_gate.py 2>&1 | tail -1
Exit: 0
Output:
      # The round's pytest there, or, for a landing or a bisect that named no ids, the whole of it.
      mode=(--full)
      if [ ${#round[@]} -gt 0 ]; then mode=(); fi
      status=0
      uv run --quiet --group dev python tests/remote_gate.py run ${mode[@]+"${mode[@]}"} || status=$?
      case "$status" in
        0) local_tests=false ;;
        # The remote couldn't run: handed back, so the local gate never runs inside the one slot the
        # remote held (567). The factory then runs the local command: `round_check`, `check` or
        # `bisect_check`.
        *) exit "$status" ;;
      esac
    fi

    if [ "$local_tests" = true ]; then
      uv run --quiet --group dev ruff check .
      uv run --quiet --group dev ruff format --check .
      # No tolerance for pytest's exit 5 ("no tests collected"): discovery breaking is a red gate.
      # The tests run across the cores (pytest-xdist), which keeps pytest's exit codes: as many
    3 failed, 63 passed in 2.98s

### Call 104

Command:
    uv run --group dev pytest -q -p no:randomly -n 4 tests/test_round_gate.py 2>&1 | tail -1; bash -n check.sh && echo syntax-ok
Exit: 0
Output:
    66 passed in 3.09s
    syntax-ok

### Call 105

Command:
    sed -n 1,40p .sdlc/config.toml
Exit: 0
Output:
    bisect_check = "./check.sh --failed"

    [docs]
    # The invariants live in AGENTS.md under "Invariants the tests enforce". The root CLAUDE.md only
    # imports it (`@AGENTS.md`), so pinned here: the policy is the file that holds them.
    policy = "AGENTS.md"
    # A diff that changes what sdlc.py reads or does can make any of these false: the README (what a
    # user does), docs/REFERENCE.md (every key and default) and docs/CONTRIBUTING.md (how it's built).
    context = ["AGENTS.md", "README.md", "docs/REFERENCE.md", "docs/CONTRIBUTING.md"]

    [archive]
    # Numbered by GitHub issues on faeldon/sdlc, and archived to them.
    target = "github"

    [git]
    # Nothing public names the agent (AGENTS.md): .claude/settings.json hides the harness's lines.
    attribution = false

    [review]
    # Changes here get the deep review. The manifests decide what installs. The shared settings hold

### Call 106

Command:
    uv run --quiet --script scripts/sdlc.py config 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['commands']['land_remote'], '|', d['commands']['bisect_remote'], '|', d['warnings'])"
Exit: 0
Output:
    ./check.sh --remote | ./check.sh --failed --remote | []

### Call 107

Command:
    sed -n 25,40p docs/REFERENCE.md; echo ----; sed -n 628,640p docs/REFERENCE.md; echo ----; sed -n 740,775p docs/REFERENCE.md
Exit: 0
Output:
    contract that `round_remote` checks what `round_check` does, and never exits 75 having judged the
    build. They are read from the base branch alone, and ship, the hand gate and `factory.py check`
    still run `check`. A green `factory.py check` with nothing edited since stands for the round's gate,
    whichever of the two it would run, its attempt marked `From: check`. A factory landing's gate runs
    `check` too, but for a change alone on the base whose
    round gate passed on the tree that lands, but for the register and its own folder (the base moved
    by the register alone, no conflict resolved while stacking, no `[commands] build` due, and no path
    outside the change folders untracked as the round ran, since a check reading `git ls-files`
    never saw it): that gate is
    reused and nothing runs, or, where the round ran `round_check` (or passed on `round_remote`),
    `commands.land_rest` runs in
    `check`'s place, told the same `SDLC_CHANGED` (checked by digest) and `SDLC_FORK`. `land_rest` is
    your contract that `round_check` and `land_rest` together check what `check` does, on the same tree
    and paths; without it a round check's gate is never reused. So nothing lands unless `check`, or
    `round_check` and `land_rest`, passed on its tree as it lands. Every factory landing gate, a
    reused one included, first scans the change folders it covers for a home path, a change cited by
    its bare number and a term in the main checkout's `.sdlc/terms.local`, and is red on a hit, with
    nothing run (`Exit: leak`). `commands.bisect_check`, when you set it beside `check`, narrows a
    factory landing train's bisect: when the tip's `check` is red, each prefix below it that the reuse
    rules don't settle runs it in `check`'s place, told the absolute path of the tip's red gate record

### Call 108

Command:
    grep -n "gate=full\|gate=\`\|\`full\` for\|LANDED_GATES\|land_rest median\|\"seconds\"\|seconds\`" docs/REFERENCE.md | head -20
Exit: 0
Output:
    792:all of `check`, so the change lands `gate=full`. It is your contract that each checks what its
    2525:counts, the total `seconds`, the `median`, the ten `slowest` with each one's share of the total,
    2666:retrospective before it) give the `round` and `land` gates' attempts, each its `seconds` and
    2671:`seconds` alone, and the hand gate's `build/gate.md` is in neither. The round gates' `from_check`
    2673:which are in neither `seconds` nor `wait`: that run's time is the builder's own. `machine` is those changes'
    2679:only in part), never folded into a class. Each gate kind gains `core_seconds`, its attempts'
    2707:how the landings were gated (484): `kinds`, each `Sdlc-Landed` `gate=` (`full`, `reused`, `rest`,
    2711:`seconds`, the median seconds of the landing gate attempts that ran, `check`'s and `land_rest`'s

### Call 109

Command:
    grep -n "gate=\`\|\`gate=\`" docs/REFERENCE.md | head; grep -n "land_rest median\|Landings gated" docs/*.md README.md plugins/factory/README.md | head
Exit: 0
Output:
    2707:how the landings were gated (484): `kinds`, each `Sdlc-Landed` `gate=` (`full`, a `land_remote`

### Call 110

Command:
    grep -n "gate=" docs/REFERENCE.md | head; grep -n "reused\`, \`rest\`" docs/REFERENCE.md | head
Exit: 0
Output:
    792:all of `check`, so the change lands `gate=full`. It is your contract that each checks what its
    2707:how the landings were gated (484): `kinds`, each `Sdlc-Landed` `gate=` (`full`, a `land_remote`
    3007:says how the landing was gated, `gate=<kind>`, written by `land --close` from the passing gate
    3121:after_gate=<n> revise=<n> asked=<n> unprompted=<n> interrupt=<n> fix=<n> harness=<n> command=<n>`
    2708:pass included, `reused`, `rest`, `train`, `none`) over the factory's landings, and `unknown` for a

### Call 111

Command:
    sed -n 355,395p plugins/factory/README.md; echo ----; sed -n 608,618p plugins/factory/README.md
Exit: 0
Output:
      branch's `[commands] land_rest` runs what it left out, told the same paths (`Scope:
      land_rest`). Without `land_rest`, a round check's gate is never reused. A red tip is bisected
      by prefix; with `[commands] bisect_check` on the base branch, each prefix below the red tip that
      no reuse settles runs it in `check`'s place, told the tip's red gate record by absolute path
      (`SDLC_RED_GATE`) and the red attempt (`SDLC_RED_ATTEMPT`), its attempt `Scope: bisect` with a
      `Bisects:` line naming that red from the change folders. A bisect's red next to a green ejects
      the change at fault, its reason naming `bisect_check`; a bisect's pass only settles the bisect,
      never the tip, a `TIP GATE:` or a `gate=` kind, and the new tip is gated by `check`. The loop
    ----
      (`getrusage(RUSAGE_CHILDREN)`), beside the share it was given (`SDLC_CPUS`), the weight it took
      and the weight its caller held. A landing's build is its own step, `build`. The CPU is a lower
      bound (a process orphaned by a timeout, or left in the background, isn't counted), the peak is
      the largest single process's, never a sum across workers, and an agent session's row covers the
      commands it ran. Per command, each Bash call but a slot-free read adds a `command` row
      and a UI review's screenshots a
      `shots` row, a round gate's `round_remote` a `remote-gate` row (never a `gate` one, so it never
      sizes a gate that runs here), and the session's own `agent` row records weight 0, with the weight its commands
      take as the weight its caller held; its CPU still includes its commands', which their rows count
      again. Where the platform has no such accounting (Windows) no row is written, nor in
      a change with no `runs/` folder: a `check` on a change built by hand leaves it as it was. Close

### Call 112

Command:
    grep -n "\*\*\`gate\`\*\*\|- \*\*gate\|bisect_check\|\`check\`" plugins/factory/skills/land/SKILL.md | head -10
Exit: 0
Output:
    62:`rank` (1 at the top; none for a standing instruction), its how-to-check words (`check`) and the
    299:- **`gate`**: `gate <NNN> --land`, the base branch's `[commands] check`, once at the stack's tip,
    302:  A red tip is bisected by prefix to the change at fault, by `commands.bisect_check` where set
    305:  named for `check`: the train reuses that gate itself (`Exit: reused`, nothing run) and its
    308:  in `check`'s place (`Scope: land_rest`). The change's commit then says how it was gated,

### Call 113

Command:
    grep -n "^##\|^###" docs/CONTRIBUTING.md | sed -n 1,40p; sed -n 75,90p docs/CONTRIBUTING.md; sed -n 125,140p docs/CONTRIBUTING.md
Exit: 0
Output:
    It's offline: GitHub is driven through a fake `gh` on `PATH` (`tests/conftest.py`), and
    `tests/test_adoption.py` runs a change from `new` to `close` in a bare scratch repo through
    `uv run --script`, which is the test that the plugin works in a repo that isn't the one it came
    from. A run that collects no tests is a failure. The tests run in parallel (`pytest-xdist`), so
    kill or a cancel from another process), carries `@pytest.mark.real_processes` and joins
    `REAL_PROCESS_TESTS`; `uv run --group dev pytest -q -m real_processes` runs that set alone. A new
    module-level cache in a script is emptied there too (`RESET`), or the test that reads the scripts
    fails.

    A factory build round in this repo gates on `./check.sh --round --remote`, its `[commands]
    round_remote`, which runs `./check.sh --round` off this machine (565, *The round gate off this
    machine* below), and, when that couldn't run, on `./check.sh --round` here, its `[commands]
    round_check` (567). `./check.sh --round` (445) is the same steps, with pytest told `--round`, under
    which `tests/conftest.py` leaves out the
    `tmp_path` tests of `tests/test_train.py`, `tests/test_land.py` and `tests/test_retro.py`. They
    build scratch repos and run real trains and retrospectives, about 800 tests and 160 s of a 400 s
    gate, for code most rounds never touch. A file's tests come back when the round's changed paths
    (`SDLC_CHANGED`) hold one of its triggers, the file itself and the code its slow tests cover:
    `TRIGGERS` in `tests/round_gate.py`, the one list. With no `SDLC_CHANGED` nothing is left out, and
    `./check.sh` run plainly (CI, the landing's gate, ship, the hand gate, `factory.py check`) leaves

### Call 114

Command:
    cat check.sh; grep -n "FULL_GATE\|FAILED_GATE\|LOCAL_GATES\|def pytest_args\|PYTEST =" -A3 tests/remote_gate.py | head -50
Exit: 0
Output:
    99:FAILED_GATE = "./check.sh --failed"
    100:LOCAL_GATES = {"round": LOCAL_GATE, "full": FULL_GATE, "failed": FAILED_GATE}
    101-# The scratch commit's lines naming a bisect's ids, one each after its `gate <id>` subject, which
    102-# the runner reads from its checkout's `HEAD` (572 R11, R12).
    103-FAILED_LINE = re.compile(r"^Failed: (.+?)\s*$", re.M)
    --
    208:PYTEST = ["-m", "pytest", "-q", "-n", "auto", "--dist", "worksteal", "--round"]
    209-
    210-
    211-def failed_ids(message: str) -> list[str]:
    --
    216:def pytest_args(ids: list[str]) -> list[str]:
    217-    """pytest's arguments on a runner: told `--round`, or, for a bisect's `ids`, `--failed` in
    218-    its place (572 R12)."""
    219-    return PYTEST if not ids else [*PYTEST[:-1], "--failed"]
    --
    607:    local = LOCAL_GATES[mode]
    608-    before = {each: signal.signal(each, _interrupt) for each in SIGNALS}
    609-    try:
    610-        return gate.attempt()

### Call 115

Command:
    git grep -n "round gate off this machine" 
Exit: 0
Output:
    .github/workflows/gate.yml:7:# (docs/CONTRIBUTING.md, *The round gate off this machine*). The lint and the format check run on
    docs/CONTRIBUTING.md:174:### The round gate off this machine
    tests/remote_gate.py:44:docs/CONTRIBUTING.md, *The round gate off this machine*, says how to set it up.
    tests/remote_gate.py:81:UPDATE_STEP = "docs/CONTRIBUTING.md, *The round gate off this machine*"

### Call 116

Command:
    grep -n "" .sdlc/SDLC.md | sed -n '55,120p'
Exit: 0
Output:
    91:
    92:### Stage 5 — Ship → `/sdlc:ship`
    93:
    94:#### The path to users
    95:
    96:A shipped commit reaches users in a release: `/sdlc:release` bumps the version and tags it,
    97:`/sdlc:publish` pushes `main` and the tag to `faeldon/sdlc`, then `claude plugin
    98:marketplace update sdlc` and `claude plugin update sdlc@sdlc` on their side. Their
    99:install is a cached copy pinned to that version, so a push without a bump changes nothing for them. A clone registered as a marketplace from its own path is
    100:read in place instead, so for its owner a change is live in the next session as soon as
    101:`/sdlc:close` fast-forwards `main`. `claude plugin list` shows `Read from:` when that holds, and
    102:without it the owner is running a cached copy too. Ship stops before the push.
    103:
    104:### Stage 6 — Maintain → `/sdlc:health`
    105:
    106:#### What the scans watch
    107:
    108:No scans are configured yet (`commands.scan` is unset), so `/sdlc:health` runs only
    109:`sdlc.py vet`. The gate already pins the skills' shape and the vocabulary; a scan earns its place
    110:when it finds something a test can't, such as a skill whose prose drifted from the script's flags.

### Call 117

Command:
    cd .sdlc/work/572-landing-gate-runs-remote && ls; grep -n "^R1[3-5]\|^- \*\*R1[3-5]\|R13\|R14\|R15" spec.md | head; grep -n "## Verification" -A25 spec.md
Exit: 75
Output:
    572-landing-gate-runs-remote: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 118

Command:
    cd .sdlc/work/572-landing-gate-runs-remote && ls; grep -n "R13\|R14\|R15" spec.md | head; grep -n "## Verification" -A25 spec.md
Exit: 0
Output:
    218-./check.sh                                              # healthy: ruff, format, pytest, both validates pass
    219-uv run --group dev pytest -q tests/test_factory_gate.py tests/test_remote_gate.py tests/test_round_gate.py \
    220-  tests/test_config_resolution.py -k "remote or full or failed"   # healthy: all pass, none skipped
    221-uv run --group dev pytest -q tests/test_train.py tests/test_land.py tests/test_retro.py \
    222-  -k "remote or bisect or gate_kind or gated"
    223-uv run --quiet --script scripts/sdlc.py config          # healthy: land_remote and bisect_remote under commands, no warning
    224-uv run --quiet --script scripts/sdlc.py drift           # healthy: nothing reported
    225-```
    226-
    227-The `checks.md` sections run through ship's and the landing's acceptance step:
    228-- *gate.yml is the base branch's*: `git diff --quiet "$(git merge-base HEAD main)" -- .github/workflows/gate.yml`.
    229-- *This repo's landing gates run remote first*: greps `.sdlc/config.toml` for both key lines, and that "every landing runs `check` in full on this machine" is gone, lines joined first.
    230-- *The docs say where a landing gate runs*: greps each doc R15 names for `land_remote` and `bisect_remote`, CONTRIBUTING.md and SDLC.md for the macOS sentence, and SDLC.md's *Checks only a person runs* for both commands.
    231-
    232-The person's, since each spends the mirror's runner minutes (*Checks only a person runs*):
    233-1. From a clean worktree with `gate.mirror` set, run `./check.sh --remote` once. Healthy output, in order: `Pushed the scratch commit…`, `Remote gate run N dispatched`, `Remote gate passed: run N`, then the two validates, exit 0. It sho
    234-2. Run `SDLC_RED_GATE=<absolute path to a red gate record> SDLC_RED_ATTEMPT=<n> ./check.sh --failed --remote` once, against a record whose tail names failed ids. Healthy output: `failed_gate.py`'s line saying it runs pytest alone on tho
    235-3. Watch the first factory landing after this lands. Its `build/land-<n>.gate.md` attempt should say `Command: ./check.sh --remote` and `Remote: land_remote`, with `Seconds:` under 900 plus the validates. While it runs, the pool should
    236-4. At the next red train tip, its prefixes' attempts should say `Scope: bisect` and `Remote: bisect_remote`. Note the billed minutes of a bisect against its few tests.
    237-

### Call 119

Command:
    cd <path-to-clone>/.claude/worktrees/572-landing-gate-runs-remote && sed -n 89,100p .sdlc/work/572-landing-gate-runs-remote/spec.md; sed -n '/\[commands\]/,/^\[/p' .sdlc/config.toml
Exit: 0
Output:
    # gate mirror the clone's `git config gate.mirror` names: the lint, the format check and pytest
    # there, across four shards, and the validates here, holding one agent slot while it waits. With
    # no mirror set, or a remote that can't run, it exits 75 (tests/remote_gate.py) and the factory
    # runs its local command here, on a gate's share: `round_remote` falls back to `round_check`.
    round_check = "./check.sh --round"
    round_remote = "./check.sh --round --remote"
    # A landing's gate, tried first on the mirror (572): the whole of pytest there, nothing left out;
    # on its 75, `check` here. No `land_rest`: a round attempt may have run most of the suite on Linux
    # alone. With the landing's gate remote too, nothing runs the whole suite on macOS before a change
    # lands, unless a remote can't run.
    land_remote = "./check.sh --remote"
    # A bisected prefix of a landing train whose tip's gate was red: the tests that failed there,
    # when the red record names them, else the whole check (tests/failed_gate.py). Its pass only
    # settles the bisect: the tip, and whatever lands, is still gated by `check` or `land_remote`.
    bisect_check = "./check.sh --failed"
    # The same bisect, tried first on the mirror (572): the failed ids alone there, read from the red
    # record here, else the whole of pytest there; on its 75, `bisect_check` here.
    bisect_remote = "./check.sh --failed --remote"

    [docs]

### Call 120

Command:
    for f in docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/land/SKILL.md docs/CONTRIBUTING.md .sdlc/SDLC.md check.sh tests/remote_gate.py tests/failed_gate.py; do printf '%s: ' $f; for t in land_remote bisect_remote 'Remote:' 75; do grep -qF -- "$t" $f && printf '%s ok, ' "$t" || printf '%s MISSING, ' "$t"; done; echo; done
Exit: 0
Output:
    docs/REFERENCE.md: land_remote ok, bisect_remote ok, Remote: ok, 75 ok,
    plugins/factory/README.md: land_remote ok, bisect_remote ok, Remote: ok, 75 ok,
    plugins/factory/skills/land/SKILL.md: land_remote ok, bisect_remote ok, Remote: ok, 75 ok,
    docs/CONTRIBUTING.md: land_remote ok, bisect_remote ok, Remote: ok, 75 ok,
    .sdlc/SDLC.md: land_remote ok, bisect_remote ok, Remote: MISSING, 75 ok,
    check.sh: land_remote ok, bisect_remote ok, Remote: MISSING, 75 ok,
    tests/remote_gate.py: land_remote ok, bisect_remote ok, Remote: MISSING, 75 ok,
    tests/failed_gate.py: land_remote MISSING, bisect_remote ok, Remote: MISSING, 75 MISSING,

### Call 121

Command:
    sed -n 1,40p tests/failed_gate.py; echo ----; sed -n 1,60p tests/remote_gate.py
Exit: 0
Output:
    ids in `SDLC_FAILED_IDS` (`failed_gate.IDS_ENV`), which `conftest.py` reads as it reads the red
    record here. `gate.yml` is the same for every mode.

    docs/CONTRIBUTING.md, *The round gate off this machine*, says how to set it up.
    """

    from __future__ import annotations

    import datetime as dt
    import json
    import os
    import re
    import secrets
    import shutil
    import signal
    import subprocess
    import sys
    import tempfile
    import time
    import tomllib

### Call 122

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -20
Exit: 0
Output:
    usage: sdlc.py accept [-h] [--shipping] [--base BASE] id

    positional arguments:
      id           the 3-digit id, e.g. 025

    options:
      -h, --help   show this help message and exit
      --shipping   a step of /sdlc:ship: mark the change as being shipped, for the
                   board
      --base BASE  the commit the change's own work sits on, given to the checks
                   as SDLC_BASE; an ancestor of HEAD, else refused (default: the
                   merge base)

### Call 123

Command:
    uv run --quiet --script scripts/sdlc.py accept 572
Exit: 0
Output:
        },
        {
          "name": "The docs say where a landing gate runs",
          "command": "for f in docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/land/SKILL.md \\\n  docs/CONTRIBUTING.md .sdlc/SDLC.md check.sh tests/remote_gate.py tests/failed_gate.py; do\n  for t in land_remote bisect_remot
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "8d11c8b1f9e740b3e36c535d351a1f4fa785b9a8",
      "problems": [],
      "warnings": []
    }

### Call 124

Command:
    b=$(git merge-base HEAD main); git show $b:.sdlc/config.toml | grep -qxF 'land_remote = "./check.sh --remote"' && echo config-holds || echo config-red; git show $b:.sdlc/SDLC.md | tr -s '[:space:]' ' ' | grep -qF 'nothing runs the whole suite on macOS before a change lands' && echo sdlc-holds || echo sdlc-red; git show $b:docs/CONTRIBUTING.md | tr -s '[:space:]' ' ' | grep -qF "every landing's \`./check.sh\` and a bisect's" && echo contrib-old-text-present
Exit: 0
Output:
    config-red
    sdlc-red
    contrib-old-text-present

### Call 125

Command:
    git grep -n "round_remote" -- README.md docs plugins .sdlc/SDLC.md scripts tests/*.py | grep -v "land_remote\|bisect_remote" | grep -v "^tests/test_" 
Exit: 0
Output:
    docs/REFERENCE.md:753:`commands.round_remote`, when you set it beside `round_check`, is that round check run somewhere
    docs/REFERENCE.md:759:contract that `round_remote` checks what `round_check` does, and never exits 75 having judged the
    docs/REFERENCE.md:768:reused and nothing runs, or, where the round ran `round_check` (or passed on `round_remote`),
    docs/REFERENCE.md:784:somewhere else, as `round_remote` is `round_check`: where a landing's gate would run `check` in
    docs/REFERENCE.md:787:anywhere else, nor `round_remote` at a landing. Each holds one agent slot at the landing's place
    docs/REFERENCE.md:790:`Bisects:` lines and right before `Build:`, in a line of its own, `Remote: round_remote`,
    docs/REFERENCE.md:2669:`commands.round_check`, or `commands.round_remote` (their `Scope: round` line; where it ran is
    docs/REFERENCE.md:3189:build round, `round_check` when set, `round_remote` first when set too) from the base branch's
    docs/REFERENCE.md:3296:`[commands] round_remote` a `remote-gate` row, never a `gate` one, so no gate's fit reads its
    plugins/factory/README.md:365:  round_remote` beside `round_check`, that round check run elsewhere runs first, told the same,
    plugins/factory/README.md:389:  on `round_remote`), the base
    plugins/factory/scripts/factory.py:6973:    "round": ("round_remote", "round_check"),
    plugins/factory/scripts/factory.py:7241:    `check`). Where the base branch also names `[commands] round_remote`, the round check run off
    plugins/factory/scripts/factory.py:7255:    `round_remote` (`REMOTE_PAIRS`, 572), the 75 falling back to the local key's command; an
    plugins/factory/scripts/train.py:1173:    branch's current `check` (scope `full`) or `round_check` or `round_remote` (scope `round`,
    plugins/factory/scripts/train.py:1194:    # 567 R11: a round attempt may have run the round check off this machine, `round_remote`.
    plugins/factory/scripts/train.py:1195:    keys = ("check",) if found["scope"] == "full" else ("round_check", "round_remote")
    plugins/factory/skills/build/SKILL.md:358:   - **`gate`**: the base branch's `commands.round_check` (`commands.round_remote` first), else
    scripts/sdlc.py:280:        "round_remote": None,
    tests/remote_gate.py:5:- `run`, the round gate: `./check.sh --round --remote`, `[commands] round_remote` (567), whose

### Call 126

Command:
    sed -n 1160,1215p plugins/factory/scripts/train.py
Exit: 0
Output:
        commands = {factory._base_command(tree, base, key) for key in keys} - {None}
        if found["command"] is None or found["command"] not in commands:
            return None
        for other in train_live(state):
            there = state["changes"][other].get("worktree")
            if not there or build_due(Path(there), base):
                return None
        return {k: found[k] for k in ("from", "attempt", "tree", "scope", "command", "changed")}


    def _matching_attempt(tree: Path, folder: Path, name: str, stacked: str) -> dict | None:
        """The newest attempt of change `name`'s vouched round and patch gate records whose
        `Worktree:` tree git still holds and differs from commit `stacked` only in the register and the
        change's own folder, with its `from` and `attempt` and its tree as `tree`; None with none.
        The newest on the tree that lands decides: an older PASS never overrules it (484 R2 d)."""
        register, own = factory.INBOX.as_posix(), f"{factory.work_rel(tree)}/{name}/"
        for origin, path in _round_sources(folder):
            attempts = (factory.read_gate_file(path) or {"attempts": []})["attempts"]
            if not any(a["worktree"] for a in attempts) or not factory.vouched(tree, folder, path):
                continue

### Call 127

Command:
    sed -n 2664,2674p docs/REFERENCE.md; echo ----; sed -n 3185,3193p docs/REFERENCE.md; echo ----; sed -n 3292,3300p docs/REFERENCE.md; echo ----; sed -n 360,395p plugins/factory/README.md; echo ---; sed -n 355,362p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
      register and its own folder (the base moved by the register alone, no conflict resolved, no
      `[commands] build` due, and no path outside the change folders untracked as the round ran,
      `Untracked:`, which a check reading `git ls-files` couldn't see): its gate is reused, a PASS with `Exit: reused` and a `Reused:` line
      naming the round attempt, and nothing runs, or, where that round ran `round_check` (or passed
      on `round_remote`), the base
      branch's `[commands] land_rest` runs what it left out, told the same paths (`Scope:
      land_rest`). Without `land_rest`, a round check's gate is never reused. With `[commands]
      land_remote` on the base branch, a landing gate that would run `check` in full (no reuse, no
      remainder, no bisect, no leak) runs that remote first, holding one agent slot at the landing's
      place in line, its exit deciding but for 75, on which `check` runs here in the same attempt on a
      gate's share; a `land_remote` pass covers the train as a `check` pass does, and lands
    ---

       - **`build`**: the round has no builder report yet, a restart's or an upgrade's included: go back
         to step 1.
       - **`gate`**: the base branch's `commands.round_check` (`commands.round_remote` first), else
         its `commands.check`, runs on the build. Start no reviewer until `verdicts` says `review`.

         ```bash
         uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py gate <NNN>

### Call 128

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("docs/REFERENCE.md"); t=p.read_text()
    a="before its review, and `check` on every change a landing gates, absent"
    b="before its review, and `check` on every change a landing gates (`land_remote` first when set),\nabsent"
    assert t.count(a)==1; t=t.replace(a,b)
    a="a round gate's\n`[commands] round_remote` a `remote-gate` row, never a `gate` one"
    b="a round gate's\n`[commands] round_remote`, a landing's `land_remote` and a bisect's `bisect_remote` a\n`remote-gate` row, never a `gate` one"
    assert t.count(a)==1; t=t.replace(a,b)
    p.write_text(t, newline="\n") if False else open(p,"w",newline="\n").write(t)
    EOF
    sed -n 3186,3192p docs/REFERENCE.md
Exit: 0
Output:
    reviewer: its `CHANGES` verdicts, its requests and, from a run with an arbiter, how many of them
    the arbiter `dropped`; a run from before that has no `dropped`, read as unknown; and
    `gate_fail`, the red attempts of the factory's script gate, which runs `[commands] check` (on a
    build round, `round_check` when set, `round_remote` first when set too) from the base branch's
    `.sdlc/config.toml` on each build
    before its review, and `check` on every change a landing gates (`land_remote` first when set),
    absent for a run with no gate

### Call 129

Command:
    git grep -n "round gate to run here\|check.sh \[--round\|--round \[--remote\] |" ; echo ---; git grep -n "Bisects:\` lines\|\`Reused:\`, \|Reused:.*Build:" -- docs plugins/factory/README.md scripts plugins/factory/scripts | head; echo ---; git grep -n "gate=full" -- docs plugins/factory/README.md plugins/factory/skills | head
Exit: 0
Output:
    check.sh:47:  *) echo "usage: ./check.sh [--round [--remote] | --remote | --rest | --failed [--remote]]" >&2
    ---
    docs/REFERENCE.md:790:`Bisects:` lines and right before `Build:`, in a line of its own, `Remote: round_remote`,
    ---
    docs/REFERENCE.md:792:all of `check`, so the change lands `gate=full`. It is your contract that each checks what its
    plugins/factory/README.md:396:  `gate=full`. A red tip is bisected
    plugins/factory/README.md:408:  `gate=full|reused|rest|train|none`, for the retrospective's `gated` figures. Every landing

### Call 130

Command:
    git grep -n "Build:" -- docs plugins/factory/README.md plugins/factory/scripts/*.py scripts/run_records.py | grep -v "^.*test" | head -20
Exit: 0
Output:
    docs/REFERENCE.md:790:`Bisects:` lines and right before `Build:`, in a line of its own, `Remote: round_remote`,
    docs/REFERENCE.md:1672:`## Attempt <k>` section each with its `Verdict:`, `Command:`, `Build:`, `Exit:`, `Python:`,
    docs/REFERENCE.md:1677:the build covers as it was. `Build:` is a hash of where the branch left the base branch and the
    plugins/factory/README.md:370:  decided ends its lines before `Build:` with `Remote: round_remote` (`Remote: land_remote` and
    plugins/factory/scripts/factory.py:5891:        f"Build: {build_hash(folder, n)}\nExit: {row['exit']}\nPython: {row['python']}\n"
    plugins/factory/scripts/factory.py:7202:    # 572 R7: where it ran, apart from what part of the check ran, the last line before `Build:`.
    plugins/factory/scripts/factory.py:7206:        f"Command: {command}\n{said}Build: {built}\nExit: {exit_text}\nPython: {python}\n"
    plugins/factory/scripts/factory.py:7256:    attempt a remote decided ends its lines before `Build:` with `Remote: <key>`, and the output
    plugins/factory/scripts/factory.py:11809:    takes for a verdict), its `Build:`, `by` (`PRECHECK_BY`, `TRAIN_BY` or `AUTOPILOT_BY`) when
    plugins/factory/scripts/factory.py:11816:    section = f"## Attempt {attempt}\n\n{mark}\nBuild: {build}\n{by_line}{late}\n" + (
    plugins/factory/scripts/train.py:1125:        f"Build: {stacked[:16]}\n"
    plugins/factory/scripts/train.py:1327:        f"Build: {stacked[:16]}\nExit: reused\nTree: unchanged\n\n"
    scripts/run_records.py:2986:BUILD_RE = re.compile(r"^Build: ([0-9a-f]+)\s*$")
    scripts/run_records.py:2996:# Where an attempt ran when a remote decided it (572 R7): the last line before `Build:`. `Scope:`

### Call 131

Command:
    sed -n 1668,1680p docs/REFERENCE.md
Exit: 0
Output:
    **The gate, run by hand.** `sdlc.py gate NNN` runs the base branch's `[commands] check` (never the
    checkout's, so a change can't edit the gate that judges it) from the change's checkout, for up to
    30 minutes, and adds the attempt to `.sdlc/work/NNN-slug/build/gate.md` in the factory's gate
    record's shape: a first line `GATE: PASS` or `GATE: FAIL` for the latest attempt, then one
    `## Attempt <k>` section each with its `Verdict:`, `Command:`, `Build:`, `Exit:`, `Python:`,
    `Seconds:`, `Waited:` and `Tree:` lines and the last 80 lines of its output, the main checkout and the change's checkout
    written `<path-to-clone>`, the home directory `<home>` and the temp directory `<tmp>`, and the login
    name `<user>` inside any such path (pytest's `<tmp>/pytest-of-<user>/…`), never in prose. PASS only
    on exit 0, in time, with every path
    the build covers as it was. `Build:` is a hash of where the branch left the base branch and the
    content of every path it changed since (committed, uncommitted or untracked, outside `.sdlc/work/`),
    as git would store it, so committing the same work, or a checkout that only rewrites line endings
    (`core.autocrlf`), keeps a record current, and any other edit, or a rebase onto a moved base, makes

### Call 132

Command:
    git grep -ln "CONFIG_KEYS" tests | tr '\n' ' '
Exit: 0
Output:
    tests/fixtures/evidence-561-behaviour.evidence.md tests/test_config_resolution.py tests/test_deprecations.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_modules.py tests/test_setup_lifecycle.py tests/test_surface.py

### Call 133

Command:
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check . && bash -n check.sh && uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_config_resolution.py tests/test_deprecations.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_setup_lifecycle.py tests/test_surface.py tests/test_nothing_local.py tests/test_defaults.py tests/test_skills.py tests/test_modules.py tests/test_windows.py 2>&1 | tail -5
Exit: 1
Output:
    937 |     assert modes == ["round", "full", "failed", (2, 4)]
    938 |     for args in ([], ["run", "--round"], ["run", "--full", "--failed"], ["run", "--remote"],
    939 |                  ["--full"], ["shard", "1"], ["shard", "5", "4"], ["run", "--full", "x"]):  # fmt: skip
        |                                                                                                     ^^^
    940 |         assert remote_gate.main(args) == 2, args
    941 |     assert modes == ["round", "full", "failed", (2, 4)], "nothing ran on a refusal"
        |

    E501 Line too long (108 > 100)
       --> tests/test_remote_gate.py:952:101
        |
    950 |     every = sorted(path for path, _ in remote_gate.suite_files(ROOT))
    951 |     runs = [remote_gate.shard_command(i, 4, ROOT, {"CHANGED": "", "CHANGED_SET": "false",
    952 |                                                    "SDLC_CHANGED": "x"}) for i in (1, 2, 3, 4)]  # fmt: skip
        |                                                                                                     ^^^^^^^^
    953 |     assert sorted(p for files, _ in runs for p in files) == every
    954 |     assert all("SDLC_CHANGED" not in env and remote_gate.IDS_ENV not in env for _, env in runs)
        |

    Found 3 errors.

### Call 134

Command:
    sed -n 880,990p tests/test_remote_gate.py
Exit: 0
Output:
        _git(repo, "add", "-A")
        message = "gate x\n\n" + "\n".join(f"Failed: {i}" for i in IDS)
        _git(repo, "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "-m", message)
        seen, real = {}, subprocess.run

        def ran(argv, **kwargs):
            if argv[0] == "git":
                return real(argv, **kwargs)
            seen.update(argv=argv, env=kwargs["env"])
            return SimpleNamespace(returncode=5)

        monkeypatch.setattr(remote_gate.subprocess, "run", ran)
        env = {"CHANGED": "", "CHANGED_SET": "false", "SDLC_CHANGED": "x"}
        assert remote_gate.shard(1, 1, repo, env) == 5, "pytest's own exit, which --failed reads"
        assert "--failed" in seen["argv"] and "--round" not in seen["argv"], seen["argv"]
        assert seen["argv"][-1] == "tests/test_a.py"
        assert seen["env"][remote_gate.IDS_ENV] == "\n".join(IDS) and "SDLC_CHANGED" not in seen["env"]


    # R16

### Call 135

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_remote_gate.py"); t=p.read_text()
    reps=[
    ("""    assert _git(world.bare, "log", "-1", "--format=%B", created[1]).strip() == f"gate {fields['id']}"
    ""","""    message = _git(world.bare, "log", "-1", "--format=%B", created[1]).strip()
        assert message == f"gate {fields['id']}", message
    """),
    ("""    for args in ([], ["run", "--round"], ["run", "--full", "--failed"], ["run", "--remote"],
                     ["--full"], ["shard", "1"], ["shard", "5", "4"], ["run", "--full", "x"]):  # fmt: skip
            assert""","""    refused = [[], ["run", "--round"], ["run", "--full", "--failed"], ["run", "--remote"]]
        refused += [["--full"], ["shard", "1"], ["shard", "5", "4"], ["run", "--full", "x"]]
        for args in refused:
            assert"""),
    ("""    runs = [remote_gate.shard_command(i, 4, ROOT, {"CHANGED": "", "CHANGED_SET": "false",
                                                       "SDLC_CHANGED": "x"}) for i in (1, 2, 3, 4)]  # fmt: skip
    ""","""    told = {"CHANGED": "", "CHANGED_SET": "false", "SDLC_CHANGED": "x"}
        runs = [remote_gate.shard_command(i, 4, ROOT, told) for i in (1, 2, 3, 4)]
    """),
    ]
    for a,b in reps:
        assert t.count(a)==1,a; t=t.replace(a,b)
    open(p,"w",newline="\n").write(t)
    EOF
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check . && bash -n check.sh && echo LINT-OK
Exit: 0
Output:
    All checks passed!
    479 files already formatted
    LINT-OK
    [This command modified 1 file you've previously read: tests/test_remote_gate.py. Call Read before editing.]

### Call 136

Command:
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_config_resolution.py tests/test_deprecations.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_setup_lifecycle.py tests/test_surface.py tests/test_nothing_local.py tests/test_defaults.py tests/test_skills.py tests/test_modules.py tests/test_windows.py tests/test_remote_gate.py tests/test_round_gate.py 2>&1 | tail -5; echo "SDLC_CPUS=$SDLC_CPUS"
Exit: 0
Output:
    tests/test_skills.py:1758: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    1 failed, 1704 passed in 116.01s (0:01:56)
    SDLC_CPUS=1

### Call 137

Command:
    uv run --quiet --group dev pytest -q tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets 2>&1 | grep -E "assert|Error|budget|words|lines" | head -20; git diff --stat plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    _______ test_the_factory_build_and_land_skills_stay_under_their_budgets ________
        def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
    >           assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"
    E           AssertionError: sdlc-factory:land's SKILL.md is 33306 bytes, past its 33000
    E           assert 33306 <= 33000
    tests/test_skills.py:1758: AssertionError
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
     plugins/factory/skills/land/SKILL.md | 10 +++++++---
     1 file changed, 7 insertions(+), 3 deletions(-)

### Call 138

Command:
    git diff plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    index e6ae4d6d..ea7f00c4 100644
    --- a/plugins/factory/skills/land/SKILL.md
    +++ b/plugins/factory/skills/land/SKILL.md
    @@ -298,9 +298,13 @@ commands, and only one loop runs at a time (the run lock). The steps:
       passes**.
     - **`gate`**: `gate <NNN> --land`, the base branch's `[commands] check`, once at the stack's tip,
       a train of one included, on the commit that lands, before any reviewer reads any change,
    -  recorded in `.sdlc/work/NNN-slug/build/land-<n>.gate.md`.
    -  A red tip is bisected by prefix to the change at fault, by `commands.bisect_check` where set
    -  (step `bisect`, `Scope: bisect`), whose pass lands nothing. A change alone on the base whose
    +  recorded in `.sdlc/work/NNN-slug/build/land-<n>.gate.md`; where the base branch names
    +  `commands.land_remote`, that remote runs first, holding one agent slot, and on its exit 75
    +  `check` runs here, in the same attempt (an attempt the remote decided says
    +  `Remote: land_remote`). A red tip is bisected by prefix to the change at fault, by
    +  `commands.bisect_check` where set (step `bisect`, `Scope: bisect`), `commands.bisect_remote`
    +  first where set too, falling back to `bisect_check` on 75 (`Remote: bisect_remote` when it
    +  decided), whose pass lands nothing. A change alone on the base whose
       round gate passed on the tree that lands, but for the register and its own folder, is never
       named for `check`: the train reuses that gate itself (`Exit: reused`, nothing run) and its
       reading says `gate_reused`, or, where the round ran `round_check`, names `gate` with `rest`,

### Call 139

Command:
    wc -c plugins/factory/skills/land/SKILL.md; git grep -n "step \`bisect\`" tests | head -3; uv run --quiet --group dev pytest -q -n 1 tests/test_skills.py tests/test_factory_docs.py 2>&1 | tail -2
Exit: 0
Output:
       33059 plugins/factory/skills/land/SKILL.md
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    1 failed, 682 passed in 15.87s

### Call 140

Command:
    git show "$(git merge-base HEAD main)":plugins/factory/skills/land/SKILL.md | wc -c; sed -n 299,304p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
       32954
    - **`gate`**: `gate <NNN> --land`, the base branch's `[commands] check`, once at the stack's tip,
      a train of one included, on the commit that lands, before any reviewer reads any change,
      recorded in `.sdlc/work/NNN-slug/build/land-<n>.gate.md`; `land_remote` first where set,
      `check` here on its 75 (`Remote: land_remote` when it decided). A red tip is bisected by prefix
      to the change at fault, by `bisect_check` where set (`Scope: bisect`), `bisect_remote` first
      likewise, whose pass lands nothing. A change alone on the base whose

### Call 141

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("plugins/factory/skills/land/SKILL.md"); t=p.read_text()
    a="""  recorded in `.sdlc/work/NNN-slug/build/land-<n>.gate.md`; `land_remote` first where set,
      `check` here on its 75 (`Remote: land_remote` when it decided). A red tip is bisected by prefix
      to the change at fault, by `bisect_check` where set (`Scope: bisect`), `bisect_remote` first
      likewise, whose pass lands nothing. A change alone on the base whose"""
    b="""  recorded in `.sdlc/work/NNN-slug/build/land-<n>.gate.md`, `land_remote` first (75: `check`; a
      `Remote:` line). A red tip is bisected by prefix to the change at fault, by `bisect_check`
      (`bisect_remote` first) where set (`Scope: bisect`), whose pass lands nothing. A change alone
      on the base whose"""
    assert t.count(a)==1; t=t.replace(a,b); open(p,"w",newline="\n").write(t)
    EOF
    wc -c plugins/factory/skills/land/SKILL.md; sed -n 299,308p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
       33009 plugins/factory/skills/land/SKILL.md
    - **`gate`**: `gate <NNN> --land`, the base branch's `[commands] check`, once at the stack's tip,
      a train of one included, on the commit that lands, before any reviewer reads any change,
      recorded in `.sdlc/work/NNN-slug/build/land-<n>.gate.md`, `land_remote` first (75: `check`; a
      `Remote:` line). A red tip is bisected by prefix to the change at fault, by `bisect_check`
      (`bisect_remote` first) where set (`Scope: bisect`), whose pass lands nothing. A change alone
      on the base whose
      round gate passed on the tree that lands, but for the register and its own folder, is never
      named for `check`: the train reuses that gate itself (`Exit: reused`, nothing run) and its
      reading says `gate_reused`, or, where the round ran `round_check`, names `gate` with `rest`,
      and `gate <NNN> --land` runs the base branch's `commands.land_rest`, what the round left out,

### Call 142

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("plugins/factory/skills/land/SKILL.md"); t=p.read_text()
    a="""  recorded in `.sdlc/work/NNN-slug/build/land-<n>.gate.md`, `land_remote` first (75: `check`; a
      `Remote:` line). A red tip is bisected by prefix to the change at fault, by `bisect_check`
      (`bisect_remote` first) where set (`Scope: bisect`), whose pass lands nothing. A change alone
      on the base whose
      round gate passed"""
    b="""  recorded in `.sdlc/work/NNN-slug/build/land-<n>.gate.md`, `land_remote` first (75: `check`; a
      `Remote:` line). A red tip is bisected by prefix to the change at fault, by `bisect_check` where
      set (`bisect_remote` first, `Scope: bisect`), whose pass lands nothing. A change alone on the
      base whose round gate passed"""
    assert t.count(a)==1; t=t.replace(a,b); open(p,"w",newline="\n").write(t)
    EOF
    wc -c plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
       33006 plugins/factory/skills/land/SKILL.md

### Call 143

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("plugins/factory/skills/land/SKILL.md"); t=p.read_text()
    a="""  `Remote:` line). A red tip is bisected by prefix to the change at fault, by `bisect_check` where
      set (`bisect_remote` first, `Scope: bisect`), whose pass lands nothing. A change alone on the
      base whose round gate passed"""
    b="""  `Remote:` line). A red tip is bisected to the change at fault, by `bisect_check` where set
      (`bisect_remote` first, `Scope: bisect`), whose pass lands nothing. A change alone on the base
      whose round gate passed"""
    assert t.count(a)==1; t=t.replace(a,b); open(p,"w",newline="\n").write(t)
    EOF
    wc -c plugins/factory/skills/land/SKILL.md; awk 'NR>=299 && NR<=310 {print length($0) ": " $0}' plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
       32996 plugins/factory/skills/land/SKILL.md
    97: - **`gate`**: `gate <NNN> --land`, the base branch's `[commands] check`, once at the stack's tip,
    90:   a train of one included, on the commit that lands, before any reviewer reads any change,
    95:   recorded in `.sdlc/work/NNN-slug/build/land-<n>.gate.md`, `land_remote` first (75: `check`; a
    92:   `Remote:` line). A red tip is bisected to the change at fault, by `bisect_check` where set
    96:   (`bisect_remote` first, `Scope: bisect`), whose pass lands nothing. A change alone on the base
    99:   whose round gate passed on the tree that lands, but for the register and its own folder, is never
    92:   named for `check`: the train reuses that gate itself (`Exit: reused`, nothing run) and its
    94:   reading says `gate_reused`, or, where the round ran `round_check`, names `gate` with `rest`,
    95:   and `gate <NNN> --land` runs the base branch's `commands.land_rest`, what the round left out,
    90:   in `check`'s place (`Scope: land_rest`). The change's commit then says how it was gated,
    95:   `gate=` on its `Sdlc-Landed:` line. Every landing gate, a reused one too, is red with nothing
    92:   run (`Exit: leak`) while a change folder it covers holds a line the leak scan refuses: the

### Call 144

Command:
    uv run --quiet --group dev pytest -q -n 1 tests/test_skills.py tests/test_factory_docs.py 2>&1 | tail -2 && uv run --quiet --script scripts/sdlc.py accept 572 | grep -E '"passed"|lacks'
Exit: 0
Output:
    ...................................                                      [100%]
    683 passed in 17.12s
          "passed": true,
          "passed": true,
          "command": "for f in docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/land/SKILL.md \\\n  docs/CONTRIBUTING.md .sdlc/SDLC.md check.sh tests/remote_gate.py tests/failed_gate.py; do\n  for t in land_remote bisect_remot
          "passed": true,
      "passed": true,

### Call 145

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path(".sdlc/work/572-landing-gate-runs-remote/plan.md"); t=p.read_text()
    reps=[
    ("""4. **The bisect's remote.** `bisect_remote` at a bisected prefix, told `BISECT_ENV`; train tests
       for R3, R5's bisect fallback, R6's bisect cases, R8's train readers (cover, red tip bisected
       remotely, eject naming `bisect_check`), and `_attempt_kind()`'s case in test_land.""",
    """4. **The bisect's remote.** `bisect_remote` at a bisected prefix, told `BISECT_ENV`; factory gate
       tests for R3, R5's bisect fallback and R6's bisect cases (in test_factory_gate.py, not
       test_train.py, as built: test_train.py loads a factory copy of its own, and the gate step is
       `factory.py`'s), train tests for R8's readers (cover, red tip bisected remotely, eject naming
       `bisect_check`), and `_attempt_kind()`'s case in test_land."""),
    ("""- R3: `test_a_remote_bisect_holds_one_agent_slot_and_is_told_the_red` (test_train.py, the gate
      run on a prefix through `bisect_for()` stood in).""",
    """- R3: `test_a_remote_bisect_holds_one_agent_slot_and_is_told_the_red` (test_factory_gate.py, the
      gate run on a prefix through `bisect_for()` stood in)."""),
    ("""  `test_a_remote_bisect_fallback_runs_bisect_check_here`.""",
    """  `test_a_remote_bisect_fallback_runs_bisect_check_here` (test_factory_gate.py)."""),
    ("""  case in test_patch_round.py, `test_bisect_remote_runs_only_where_bisect_check_would`, and
      `test_round_remote_never_runs_outside_a_round_check` as it is.""",
    """  case in test_patch_round.py (`test_a_patch_gate_never_runs_land_remote`),
      `test_bisect_remote_runs_only_where_bisect_check_would` (test_factory_gate.py, a patch case
      included), and `test_round_remote_never_runs_outside_a_round_check` as it is."""),
    ("""  (test_train.py); the `remote` case""",
    """  and `test_bisect_remote_alone_bisects_nothing` (test_train.py: `bisect_for()` still reads
      `bisect_check` alone); the `remote` case"""),
    ]
    for a,b in reps:
        assert t.count(a)==1,a; t=t.replace(a,b)
    open(p,"w",newline="\n").write(t)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 146

Command:
    git grep -n "def test_this_repos_setup_record_is_current" tests | head -2; uv run --quiet --script scripts/sdlc.py drift; uv run --quiet --script scripts/sdlc.py config | grep -E '"(land|bisect)_remote"|warn'
Exit: 0
Output:
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets",
              "## Horizon"
            ],
            "own": [
              "## Principles",
              "## Principles > - **The saddle, not the steering.**",
              "## Principles > - **Facts and tools over instructions.**",
              "## Principles > - **Claude Code's own first.**",
              "## Principles > - **Delete before adding.**"
            ]
          }
        }
      }
    }
        "land_remote": "./check.sh --remote",
        "bisect_remote": "./check.sh --failed --remote",
      "warnings": []

### Call 147

Command:
    uv run --quiet --group dev pytest -q -n 1 tests/test_factory_gate.py tests/test_patch_round.py tests/test_land.py tests/test_retro.py tests/test_modules.py -k "remote or land_remote or bisect or scope or gated or gate_kind or record or patch_gate or own_gate" 2>&1 | tail -2
Exit: 0
Output:
    ...                                                                      [100%]
    147 passed in 61.44s (0:01:01)

### Call 148

Command:
    uv run --quiet --group dev pytest -q -n 1 tests/test_train.py -k "remote or bisect" 2>&1 | tail -2
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed in 27.50s

### Call 149

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 572 2>&1 | tail -25
Exit: 0
Output:
    E         + ]

    tests/test_surface.py:417: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_surface.py::test_every_key_has_a_reader - AssertionError: assert ['commands.bi....land_remote'] == []

      Left contains 3 more items, first extra item: 'commands.bisect_check'

      Full diff:
      - []
      + [
      +     'commands.bisect_check',
      +     'commands.bisect_remote',
      +     'commands.land_remote',
      + ]
    1 failed, 2689 passed, 1 skipped in 317.29s (0:05:17)
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_surface.py::test_every_key_has_a_reader - AssertionError: assert ['commands.bi....land_remote'] == []
    Remote gate red (red at gate (2): pytest): run 51785361384

### Call 150

Command:
    sed -n 370,420p tests/test_surface.py
Exit: 0
Output:
    def test_git_base_and_push_are_read_by_the_commands_that_load_the_config() -> None:
        """Seed 2026-11-20-39: every command that loads the config reads `git.base` and `git.push`,
        which `load_config()` resolves; a skill reads each key its files name."""
        readers = sdlc.retro._key_readers(True)
        for key in ("git.base", "git.push"):
            assert {("command", "sdlc.py:ship"), ("command", "sdlc.py:status")} <= readers[key], key
        assert ("command", "sdlc.py:close") in readers["metrics.idle_minutes"], "a section handed on"
        assert ("skill", "sdlc:ship") in readers["commands.build"]
        assert ("skill", "sdlc:close") in readers["commands.close_list"]


    def test_every_key_has_a_reader() -> None:
        """Each key the config holds is read by some command or skill: one the scan can't find would
        read as unused, a retire candidate, while the code still reads it."""
        readers = sdlc.retro._key_readers(True)
        keys = {f"{s}.{k}" for s, ks in sdlc.CONFIG_KEYS.items() for k in ks} - set(sdlc.RETIRED_KEYS)
        assert sorted(k for k in keys if not readers.get(k)) == []


    def test_a_key_is_used_when_a_reader_of_it_ran(tmp_path: Path) -> None:

### Call 151

Command:
    grep -n "def _key_readers" -A45 scripts/retro.py
Exit: 0
Output:
    4397-            found.setdefault(key, set()).add(("command", f"sdlc.py:{cmd}"))
    4398-            if read_on.get(key) != "every run":
    4399-                read_on[key] = label
    4400-    names = [f"{s}.{k}" for s, keys in sdlc.CONFIG_KEYS.items() for k in keys]
    4401-    named = re.compile(r"(?<![\w.])(" + "|".join(map(re.escape, names)) + r")(?![\w])")
    4402-    for skill, folder in _skill_dirs(factory):
    4403-        for path in sorted(folder.glob("*.md")):
    4404-            for key in named.findall(path.read_text(encoding="utf-8")):
    4405-                found.setdefault(key, set()).add(("skill", skill))
    4406-    _READERS[cache] = found, read_on
    4407-    return _READERS[cache]
    4408-
    4409-
    4410-def _keys_set(home: Path, ref: str | None) -> set[str] | None:
    4411-    """The `section.key`s the config at `ref` sets itself, read raw, never merged over the
    4412-    defaults; None with no ref to read."""
    4413-    if not ref:
    4414-        return None
    4415-    text = sdlc._git(home, "show", f"{ref}:{sdlc.HOST_DIR}/config.toml")
    4416-    try:

### Call 152

Command:
    ls plugins/factory/skills/land/; grep -n "commands\.\(check\|land_rest\|round_check\)" plugins/factory/skills/land/*.md | head; grep -n "ceiling\|33000\|budget" tests/test_skills.py | sed -n 1,20p
Exit: 0
Output:
    cases.md
    resume.md
    SKILL.md
    plugins/factory/skills/land/SKILL.md:307:  and `gate <NNN> --land` runs the base branch's `commands.land_rest`, what the round left out,
    252:    # Each is a budget or a gate, and letting the model trigger one on its own defeats the point
    1583:def test_setup_s_skill_stays_under_its_budget() -> None:
    1737:def test_ship_s_skill_stays_under_its_budget() -> None:
    1739:    210's preview clause and `--preview` call bind every run, so they stay: the budget rose by 5.
    1746:# 508 R8: each ceiling in bytes, the size the split left rounded up to the next 500.
    1751:def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
    1756:    for name, ceiling in FACTORY_BUDGETS.items():
    1758:        assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"
    1766:def test_the_supervisor_s_prose_stays_under_its_budgets() -> None:

### Call 153

Command:
    grep -n "gate\|bisect" plugins/factory/skills/land/resume.md plugins/factory/skills/land/cases.md | head -20; sed -n 1744,1765p tests/test_skills.py
Exit: 0
Output:
    # 508 R8: each ceiling in bytes, the size the split left rounded up to the next 500.
    # 552 R3: build's came down from 51,000 when its prose was cut to 31,466 bytes.
    FACTORY_BUDGETS = {"sdlc-factory:build": 31_500, "sdlc-factory:land": 33_000}


    def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
        """508 R8: every run of the factory's build and land skills reads `SKILL.md` whole, and the
        supervisor runs them many times a session, so what only some runs need goes in a side file
        and `SKILL.md` can't regrow unseen. At the fork point build's was 90,474 bytes and land's
        38,696; the split left 50,565 and 32,892."""
        for name, ceiling in FACTORY_BUDGETS.items():
            size = BY_ID[name].stat().st_size
            assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"


    # 552 R1, R2: the most bytes `orienting.md`, and the build skill's eight files together, may take.
    ORIENTING_BUDGET = 6_000
    BUILD_SKILL_BUDGET = 62_500

### Call 154

Command:
    sed -n 299,320p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
      recorded in `.sdlc/work/NNN-slug/build/land-<n>.gate.md`, `land_remote` first (75: `check`; a
      `Remote:` line). A red tip is bisected to the change at fault, by `bisect_check` where set
      (`bisect_remote` first, `Scope: bisect`), whose pass lands nothing. A change alone on the base
      whose round gate passed on the tree that lands, but for the register and its own folder, is never
      named for `check`: the train reuses that gate itself (`Exit: reused`, nothing run) and its
      reading says `gate_reused`, or, where the round ran `round_check`, names `gate` with `rest`,
      and `gate <NNN> --land` runs the base branch's `commands.land_rest`, what the round left out,
      in `check`'s place (`Scope: land_rest`). The change's commit then says how it was gated,
      `gate=` on its `Sdlc-Landed:` line. Every landing gate, a reused one too, is red with nothing
      run (`Exit: leak`) while a change folder it covers holds a line the leak scan refuses: the
      record names each file and line, and `factory.py defuse NNN` rewrites them.
    - **`build`**: `gate <NNN> --land --build`, the base branch's `[commands] build`, once at the
      stack's tip after its gate is green, when the base branch sets it and a change calls for it (a
      path matching its `build_when`, `build_when` unset or not a valid regex, or a `[review]
      sensitive` path), as `/sdlc:ship` runs it for a change built by hand; recorded in
      `.sdlc/work/NNN-slug/build/land-<n>.build.md`. Never bisected: a red build stops the train.
    - Each of these records, `build/land-accept.md` too, is vouched for by the script in its records
      ledger in the git common dir as it is written; one the script didn't write is never read as a
      verdict: `land` refuses the change and the train stops, naming the file. Remove it and run its
      gate or checks again. The ledger protects against an agent's Edit and Write tools, not

### Call 155

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("plugins/factory/skills/land/SKILL.md"); t=p.read_text()
    a="""  recorded in `.sdlc/work/NNN-slug/build/land-<n>.gate.md`, `land_remote` first (75: `check`; a
      `Remote:` line). A red tip is bisected to the change at fault, by `bisect_check` where set
      (`bisect_remote` first, `Scope: bisect`), whose pass lands nothing. A change alone on the base
      whose round gate passed"""
    b="""  recorded in `.sdlc/work/NNN-slug/build/land-<n>.gate.md`; `commands.land_remote` first, 75 runs
      `check` (a `Remote:` line). A red tip is bisected to the change at fault, by
      `commands.bisect_check` where set (`commands.bisect_remote` first, `Scope: bisect`), whose pass
      lands nothing. A change alone on the base whose round gate passed"""
    assert t.count(a)==1; t=t.replace(a,b); open(p,"w",newline="\n").write(t)
    EOF
    wc -c plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
       33027 plugins/factory/skills/land/SKILL.md

### Call 156

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("plugins/factory/skills/land/SKILL.md"); t=p.read_text()
    start=t.index("- **`gate`**: `gate <NNN> --land`")
    end=t.index("- **`build`**: `gate <NNN> --land --build`")
    old=t[start:end]
    words=" ".join(old.split()).replace(
     "before any reviewer reads any change, recorded in `.sdlc/work/NNN-slug/build/land-<n>.gate.md`;",
     "before any review, recorded in the change's `build/land-<n>.gate.md`;").replace(
     "to the change at fault, by", "to the change at fault by")
    assert "before any review," in words and "fault by" in words
    lines=[]; cur="-"
    for w in words[2:].split(" "):
        if len(cur)+1+len(w) > 100:
            lines.append(cur); cur="  "+w
        else:
            cur=cur+" "+w
    lines.append(cur)
    t=t[:start]+"\n".join(lines)+"\n"+t[end:]
    open(p,"w",newline="\n").write(t)
    EOF
    wc -c plugins/factory/skills/land/SKILL.md; sed -n 299,312p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
       33000 plugins/factory/skills/land/SKILL.md
    - **`gate`**: `gate <NNN> --land`, the base branch's `[commands] check`, once at the stack's tip, a
      train of one included, on the commit that lands, before any review, recorded in the change's
      `build/land-<n>.gate.md`; `commands.land_remote` first, 75 runs `check` (a `Remote:` line). A red
      tip is bisected to the change at fault by `commands.bisect_check` where set
      (`commands.bisect_remote` first, `Scope: bisect`), whose pass lands nothing. A change alone on the
      base whose round gate passed on the tree that lands, but for the register and its own folder, is
      never named for `check`: the train reuses that gate itself (`Exit: reused`, nothing run) and its
      reading says `gate_reused`, or, where the round ran `round_check`, names `gate` with `rest`, and
      `gate <NNN> --land` runs the base branch's `commands.land_rest`, what the round left out, in
      `check`'s place (`Scope: land_rest`). The change's commit then says how it was gated, `gate=` on
      its `Sdlc-Landed:` line. Every landing gate, a reused one too, is red with nothing run (`Exit:
      leak`) while a change folder it covers holds a line the leak scan refuses: the record names each
      file and line, and `factory.py defuse NNN` rewrites them.
    - **`build`**: `gate <NNN> --land --build`, the base branch's `[commands] build`, once at the

### Call 157

Command:
    git grep -n "before any reviewer reads any change\|NNN-slug/build/land-<n>.gate.md" -- tests evals | head; uv run --quiet --group dev pytest -q -n 1 tests/test_skills.py tests/test_factory_docs.py tests/test_surface.py tests/test_feature_map.py 2>&1 | tail -2
Exit: 0
Output:
    tests/test_train.py:1285:    once, at the tip, in change 3's worktree, before any reviewer reads any change.
    ..............                                                           [100%]
    734 passed in 26.12s

### Call 158

Command:
    uv run --quiet --script scripts/sdlc.py accept 572 | grep -c '"passed": true'
Exit: 0
Output:
    4

### Call 159

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 572 2>&1 | tail -12
Exit: 0
Output:
    Plugin directory checks for <path-to-clone>/.claude/worktrees/572-landing-gate-runs-remote/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 160

Command:
    uv run --quiet --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 161

Command:
    uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    480 files already formatted

### Call 162

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets",
              "## Horizon"
            ],
            "own": [
              "## Principles",
              "## Principles > - **The saddle, not the steering.**",
              "## Principles > - **Facts and tools over instructions.**",
              "## Principles > - **Claude Code's own first.**",
              "## Principles > - **Delete before adding.**"
            ]
          }
        }
      }
    }

### Call 163

Command:
    uv run --quiet --script scripts/sdlc.py accept 572
Exit: 0
Output:
        },
        {
          "name": "The docs say where a landing gate runs",
          "command": "for f in docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/land/SKILL.md \\\n  docs/CONTRIBUTING.md .sdlc/SDLC.md check.sh tests/remote_gate.py tests/failed_gate.py; do\n  for t in land_remote bisect_remot
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "8d11c8b1f9e740b3e36c535d351a1f4fa785b9a8",
      "problems": [],
      "warnings": []
    }

### Call 164

Command:
    git diff --quiet "$(git merge-base HEAD main)" -- plugins/factory/scripts/train.py .github/workflows/gate.yml
Exit: 0
Output:
    (Bash completed with no output)

### Call 165

Command:
    uv run --quiet --group dev pytest -q -n 1 tests/test_skills.py tests/test_surface.py tests/test_factory_docs.py tests/test_config_resolution.py tests/test_remote_gate.py tests/test_round_gate.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  8%]
    ........................................................................ [ 16%]
    ........................................................................ [ 24%]
    ........................................................................ [ 32%]
    ........................................................................ [ 40%]
    ........................................................................ [ 48%]
    ........................................................................ [ 56%]
    ........................................................................ [ 65%]
    ........................................................................ [ 73%]
    ........................................................................ [ 81%]
    ........................................................................ [ 89%]
    ........................................................................ [ 97%]
    .....................                                                    [100%]
    885 passed in 63.23s (0:01:03)

### Call 166

Command:
    cat .sdlc/work/572-landing-gate-runs-remote/decisions.md; git status --short
Exit: 0
Output:
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/land/SKILL.md
     M scripts/retro.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/conftest.py
     M tests/failed_gate.py
     M tests/remote_gate.py
     M tests/test_config_resolution.py
     M tests/test_factory_gate.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_patch_round.py
     M tests/test_remote_gate.py
     M tests/test_retro.py
     M tests/test_round_gate.py
     M tests/test_train.py
    ?? .sdlc/work/572-landing-gate-runs-remote/

## Run 2

Session: c70e360f-ced7-4aed-9b04-38735f438346
Task: mend
Replaced: a8c92f649ad94a76

### Call 1

Command:
    wc -c plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
       33000 plugins/factory/skills/land/SKILL.md

### Call 2

Command:
    git grep -n "round_remote" -- README.md docs plugins .sdlc/SDLC.md scripts tests/*.py
Exit: 0
Output:
    tests/test_config_resolution.py:337:    assert "round_remote" in sdlc.CONFIG_KEYS["commands"]
    tests/test_config_resolution.py:338:    assert sdlc.CONFIG_KEYS["commands"]["round_remote"] is None
    tests/test_config_resolution.py:340:    assert out["commands"]["round_remote"] is None
    tests/test_config_resolution.py:344:        'round_remote = "make quick-remote"\n',
    tests/test_config_resolution.py:348:    assert code == 0 and out["commands"]["round_remote"] == "make quick-remote"
    tests/test_config_resolution.py:349:    assert not [w for w in out["warnings"] if "round_remote" in w], out["warnings"]
    tests/test_factory_gate.py:274:@pytest.mark.parametrize("key", ["round_remote", "land_remote", "bisect_remote"])
    tests/test_factory_gate.py:422:    """The base branch's `check`, `round_check` and `round_remote`, in a pool of 6 slots: a gate
    tests/test_factory_gate.py:424:    extra = f"round_check = {json.dumps(fast)}\nround_remote = {json.dumps(remote)}\n"
    tests/test_factory_gate.py:450:    `round_remote`, the remote runs first, holding one agent slot (`step: remote-gate`, weight 1)
    tests/test_factory_gate.py:467:    """567 R3: any exit of `round_remote` but 75 decides the attempt, `round_check` never running:
    tests/test_factory_gate.py:487:    assert lines[build - 1] == "Remote: round_remote", lines
    tests/test_factory_gate.py:488:    assert lines.count("Remote: round_remote") == 1 and out["remote"] == "round_remote", out
    tests/test_factory_gate.py:538:    assert "round_remote" in out["why"] and "75" in out["why"] and "round_check" in out["why"]
    tests/test_factory_gate.py:577:                 f"round_remote = {json.dumps(busy)}\n")  # fmt: skip
    tests/test_factory_gate.py:639:                 'round_remote = "echo remote-ran; exit 75"\n')  # fmt: skip
    tests/test_factory_gate.py:645:def test_round_remote_never_runs_outside_a_round_check(tmp_path, capsys, monkeypatch, case):
    tests/test_factory_gate.py:646:    """567 R10: `round_remote` runs only where `round_check` would: never at a landing, nor in a
    tests/test_train.py:5342:    """567 R11: a round attempt that passed on the base branch's `round_remote` stands for the
    tests/test_train.py:5349:        f'round_remote = "echo remote-ran"\nland_rest = {json.dumps(rest)}\n'

### Call 3

Command:
    git grep -n "round gate to run here\|check.sh \[--round\|--round \[--remote\] |"
Exit: 0
Output:
    check.sh:47:  *) echo "usage: ./check.sh [--round [--remote] | --remote | --rest | --failed [--remote]]" >&2

### Call 4

Command:
    git grep -n "gate=full" -- docs plugins/factory/README.md plugins/factory/skills
Exit: 0
Output:
    docs/REFERENCE.md:792:all of `check`, so the change lands `gate=full`. It is your contract that each checks what its
    plugins/factory/README.md:396:  `gate=full`. A red tip is bisected
    plugins/factory/README.md:408:  `gate=full|reused|rest|train|none`, for the retrospective's `gated` figures. Every landing

### Call 5

Command:
    git grep -n "Build:" -- docs plugins/factory/README.md plugins/factory/scripts/*.py scripts/run_records.py
Exit: 0
Output:
    docs/REFERENCE.md:790:`Bisects:` lines and right before `Build:`, in a line of its own, `Remote: round_remote`,
    docs/REFERENCE.md:1672:`## Attempt <k>` section each with its `Verdict:`, `Command:`, `Build:`, `Exit:`, `Python:`,
    docs/REFERENCE.md:1677:the build covers as it was. `Build:` is a hash of where the branch left the base branch and the
    plugins/factory/README.md:370:  decided ends its lines before `Build:` with `Remote: round_remote` (`Remote: land_remote` and
    plugins/factory/scripts/factory.py:5891:        f"Build: {build_hash(folder, n)}\nExit: {row['exit']}\nPython: {row['python']}\n"
    plugins/factory/scripts/factory.py:7202:    # 572 R7: where it ran, apart from what part of the check ran, the last line before `Build:`.
    plugins/factory/scripts/factory.py:7206:        f"Command: {command}\n{said}Build: {built}\nExit: {exit_text}\nPython: {python}\n"
    plugins/factory/scripts/factory.py:7256:    attempt a remote decided ends its lines before `Build:` with `Remote: <key>`, and the output
    plugins/factory/scripts/factory.py:11809:    takes for a verdict), its `Build:`, `by` (`PRECHECK_BY`, `TRAIN_BY` or `AUTOPILOT_BY`) when
    plugins/factory/scripts/factory.py:11816:    section = f"## Attempt {attempt}\n\n{mark}\nBuild: {build}\n{by_line}{late}\n" + (
    plugins/factory/scripts/train.py:1125:        f"Build: {stacked[:16]}\n"
    plugins/factory/scripts/train.py:1327:        f"Build: {stacked[:16]}\nExit: reused\nTree: unchanged\n\n"
    scripts/run_records.py:2986:BUILD_RE = re.compile(r"^Build: ([0-9a-f]+)\s*$")
    scripts/run_records.py:2996:# Where an attempt ran when a remote decided it (572 R7): the last line before `Build:`. `Scope:`

### Call 6

Command:
    git grep -ln "CONFIG_KEYS" tests
Exit: 0
Output:
    tests/fixtures/evidence-561-behaviour.evidence.md
    tests/test_config_resolution.py
    tests/test_deprecations.py
    tests/test_factory_docs.py
    tests/test_feature_map.py
    tests/test_modules.py
    tests/test_setup_lifecycle.py
    tests/test_surface.py

### Call 7

Command:
    uv run --quiet --group dev pytest -q -n 1 tests/test_factory_gate.py tests/test_patch_round.py tests/test_land.py tests/test_retro.py tests/test_modules.py -k "remote or land_remote or bisect or scope or gated or gate_kind or record or patch_gate or own_gate"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 48%]
    ........................................................................ [ 97%]
    ...                                                                      [100%]
    147 passed in 61.27s (0:01:01)

### Call 8

Command:
    uv run --quiet --group dev pytest -q -n 1 tests/test_train.py -k "remote or bisect"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...............                                                          [100%]
    15 passed in 28.07s

### Call 9

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 572
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/572-landing-gate-runs-remote/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

