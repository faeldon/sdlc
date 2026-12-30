# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4bd62d6d-c78a-42bf-946c-bce2ac82ed2f
Task: build

### Call 1

Command:
    ls .sdlc/work/683-train-begin-syncs-the-base/ && cat .sdlc/work/683-train-begin-syncs-the-base/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    Run, from the change's worktree:

    ```bash
    uv run --group dev pytest tests/test_base_pull.py tests/test_land_pr.py tests/test_pull_request.py tests/test_autopilot.py tests/test_train_lifecycle.py tests/test_retro.py -q -n auto --dist worksteal
    ./check.sh
    ```

    Healthy: every test passes, `./check.sh` ends green, and `sdlc.py drift` reports nothing. Then each section of `checks.md` through `sdlc.py accept`.

    Only a person runs these:
    - The skills' cases for `plugins/factory/skills/land/` (`sdlc.py run-cases`), a paid run, since the land skill's text changes.
    - On a host whose base branch has `land = "pr"`, with a teammate's commit on the remote's base: `/sdlc-factory:land`. Healthy means:
      - the question doesn't refuse, and its preview says the base is behind and begin pulls it;
      - after the yes, begin reports `pulled   <base> to <remote>'s: …` and the train begins;
      - with the main checkout dirty instead, begin refuses on `base branch` with the pull's `left` line beside it.

    ?? .sdlc/work/683-train-begin-syncs-the-base/
    313696ed Close 681-early-stages-start-from-the-remote-base
    cc473775 Opening a change and ship's base start from the remote's base
    8c0c0d9a File 2026-12-30-12

### Call 2

Command:
    grep -n "def pull_base\|def _base_line\|def pull_line\|pull_line\|RUNNING_CODE" scripts/*.py | head -40; grep -n "pull_base\|pull-base" -r scripts plugins tests docs AGENTS.md | grep -v "^scripts/closing.py" | head -60
Exit: 0
Stages: 0 0 0
Output:
    scripts/closing.py:2446:RUNNING_CODE = ("scripts/", "guide/", "templates/", "hooks/", ".claude-plugin/", "plugins/factory/")
    scripts/closing.py:2449:def pull_base(main: Path, cfg: dict) -> dict | None:
    scripts/closing.py:2464:    repo read in place, a range touching `RUNNING_CODE` is left for the person, with the command.
    scripts/closing.py:2515:        if own and sdlc._git(main, "diff", "--name-only", local, tip, "--", *RUNNING_CODE):
    scripts/closing.py:5657:def _base_line(main: Path, trunk: str, remote: str) -> dict:
    scripts/sdlc.py:3457:def pull_line(pull: dict | None) -> str | None:
    scripts/sdlc.py:3525:    if line := pull_line(pull):
    scripts/sdlc.py:3458:    """`new`'s one line for `closing.pull_base()`'s report, or None for none to print."""
    scripts/sdlc.py:3521:        pull = closing.pull_base(home, cfg)
    scripts/sdlc.py:8551:    (`closing.pull_base()`, 681, reported as `pull`): the local base moves only forward, only to
    scripts/sdlc.py:8595:    if (pull := closing.pull_base(main, cfg)) is not None:
    scripts/sdlc.py:8961:    if (pull := closing.pull_base(main, cfg)) is not None:
    tests/test_base_pull.py:3:`closing.pull_base()` fetches the base branch from `[release] remote` and fast-forwards the local
    tests/test_modules.py:110:    "pull_base",
    tests/test_modules.py:3612:def test_pull_base_never_forces() -> None:
    tests/test_modules.py:3614:    `update-ref`, rebase or stash in `pull_base()` or anything it calls in `closing.py`, and no
    tests/test_modules.py:3616:    reached = _reached_from(CLOSING_PY, "pull_base")
    tests/test_modules.py:3617:    assert {"pull_base", "_fetch_base", "_ff_base", "_ask_remote"} <= set(reached), reached
    AGENTS.md:137:(`closing.pull_base()`); ship's `findings.md`, which decides nothing;

### Call 3

Command:
    sed -n 2430,2600p scripts/closing.py; sed -n 5640,5720p scripts/closing.py; sed -n 3450,3540p scripts/sdlc.py
Exit: 0
Output:
            pull = closing.pull_base(home, cfg)
        elif worktree and _git(home, "remote", "get-url", remote) is not None:
            why = f"--base names {base}, not {trunk}: nothing was pulled"
            pull = {"remote": remote, "branch": trunk, "state": "left", "why": why, "command": None}
        if line := pull_line(pull):
            print(line)

        # The number first, then the worktree and branch named after it, then the folder inside: the
        # id is settled before anything in git can claim one, by the change's GitHub issue or by the
        # counter under a lock. Without a worktree, the folder goes in the checkout `new` ran in.
        here = Path(_git(root, "rev-parse", "--show-toplevel") or root)
        mode = ids_mode(home, cfg)
        issue = None
        if mode == "github":
            why = archive_unavailable(home, cfg)
            numbering = None if why else tracker(home, cfg)
            if numbering is None:
                print(
                    f"⚠  changes are numbered by GitHub issues, but {why}. Set archive.target = "
                    '"none" to number them locally',

### Call 4

Command:
    sed -n 8540,8620p scripts/sdlc.py; grep -n "^def trunk_refusal\|^COMMANDS\|^HELP_ORDER\|^READ_ONLY\|^ALLOW_RULES\|^OWN_SCRIPT_CMDS\|def cli_base\|\"base\":\|def cli_survey\|def _parser" scripts/sdlc.py
Exit: 0
Output:
            # overwrite ours. Set it aside, and keep the higher number.
            counter = tree / ".sdlc" / LAST_ID
    95:COMMANDS: dict[str, Command] = {}
    121:def _parser(description: str, required: bool) -> argparse.ArgumentParser:
    139:HELP_ORDER = (
    420:        "base": None,
    906:def trunk_refusal(home: Path, trunk: str | None, source: str = "config") -> str | None:
    4797:                  "base": None}  # fmt: skip
    4857:              "base": sha}  # fmt: skip
    8650:def cli_base(root: Path, home: Path, args) -> int:
    8846:                    "resolved": [], "base": None, "undo": None, "reason": None}  # fmt: skip
    9756:OWN_SCRIPT_CMDS = (
    10150:        "base": cfg["git"]["base"],
    12336:        terms = {**_move_terms(plan, made), "land": land, "base": trunk, "subject": MOVE_SUBJECT}
    12517:def cli_survey(root: Path, home: Path, args) -> int:
    12526:def cli_survey_report(root: Path, home: Path, args) -> int:
    15911:READ_ONLY = (
    15916:ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]
    16806:        "base": "manifest" if manifest else "none",
    17495:    out = {"base": base, "merge_base": mb, "changed": len(rows)}

### Call 5

Command:
    cat tests/test_base_pull.py | head -200; wc -l tests/test_base_pull.py
Exit: 0
Output:
    LEFT = {
        "another branch": _off_the_base,
        "uncommitted": _dirty,
        "diverged": _diverged,
        "fetch fails": _fetch_fails,
        "no base there": _no_base_there,
        "untracked in the way": _untracked_in_the_way,
    }


    @pytest.mark.parametrize("case", LEFT)
    def test_a_pull_that_cant_move_the_base_leaves_it_and_says_why(
        tmp_path: Path, capsys, case: str
    ) -> None:
        """R5: the base unmoved, `left` with why, and `base` exits as it would with no remote."""
        root = _repo(tmp_path)
        tree = _opened(root, capsys)
        LEFT[case](root, tmp_path)
         367 tests/test_base_pull.py

### Call 6

Command:
    sed -n 200,367p tests/test_base_pull.py; sed -n 85,200p scripts/sdlc.py
Exit: 0
Output:
    TIER_ARTIFACTS = {
        1: ["intent.md"],
        2: ["intent.md", "spec.md", "plan.md"],
    }

    # A plan is only owed once building has started; requiring it at stage: plan would make every
    # freshly-created Tier 2 folder fail its own check on day one.
    PLAN_REQUIRED_FROM = run_records.STAGE_LIFECYCLE["owes_plan"]
    SPEC_REQUIRED_FROM = run_records.STAGE_LIFECYCLE["owes_spec"]

    # What a change does to the people who receive the next release, judged against the previous one,
    # not by tier: a Tier 1 change can add a feature, a Tier 2 one can be invisible. The
    # host repo's process doc says what each means; `ship` refuses without one, so every change reaching
    # a release has said it while the diff was in front of someone.
    # `run_records.impact_now()` reads the `major` an older change recorded as `breaking`.
    IMPACTS = ("breaking", "minor", "patch", "none")
    # Where a change's finding came from, on its intent's `origin:` line: `host`, found using what this
    # repo makes in another repo, or `self`, found working on this one (a retrospective, a review
    # finding or a nit included). The line names a class, never a host; a change without it is
    # unknown, never `self`.

### Call 7

Command:
    sed -n 8640,8670p scripts/sdlc.py; grep -n "def cli_pr_check\|@command(\"base\"\|@command(\"pr-check\"\|@command(\"survey\"" scripts/sdlc.py; sed -n 12505,12530p scripts/sdlc.py; sed -n 9750,9770p scripts/sdlc.py; sed -n 15905,15920p scripts/sdlc.py
Exit: 0
Output:
        try:
            if os.environ.get(OWN_SCRIPT_ENV):
                return None
            if not DIR_RE.match(_git(root, "branch", "--show-current") or ""):
    # `preflight` keep the base's CI reading in `CI_CACHE`, and `status` each proposed change's in
    # `pr_reading.PR_CACHE`. One host command runs under them:
    # `preflight` runs a host's `[cases] scope` (313), offline and free by the host's contract, with no
    # prompt, from a fresh checkout of the base branch's tip (`_base_tree()`, 325), the change's
    # checkout passed as `{checkout}`, so the code it runs is the base branch's, never the change's;
    # its paid `run` runs only in `run-cases`, which keeps asking.
    READ_ONLY = (
        "status", "vet", "config", "next", "undone", "checks", "context", "readiness", "unreleased",
        "drift", "next-entry", "bugs", "intake", "closes", "preflight", "nits", "findings", "groups",
        "tune", "groom",
    )  # fmt: skip
    ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]
    # The one Claude Code `ask` rule setup offers (428): `new` opens a change, and a public issue with
    # it on a tracker, so a host that says yes is asked before each, even inside `/sdlc:intent`, whose
    # grant an `ask` rule outlasts. Only on the host's yes, into `permissions.ask`; never an allow rule.
    ASK_RULES = ["Bash(uv run --quiet --script */scripts/sdlc.py new *)"]

### Call 8

Command:
    grep -n "def _train_begin\|def _bring_up_behind\|pr_refusals\|\"pull\"" plugins/factory/scripts/train.py | head; grep -n "def pr_refusals\|def through_pr\|def cmd_land_check\|pr_refusals(" plugins/factory/scripts/*.py
Exit: 0
Output:
    842:def _train_begin(
    852:    if refused := factory.landing.pr_refusals(main):
    944:        out["pull"] = pulls
    1015:def _bring_up_behind(
    plugins/factory/scripts/autopilot.py:2247:    if refused := factory.landing.pr_refusals(main):
    plugins/factory/scripts/autopilot.py:2325:    refusals = list(factory.landing.pr_refusals(main))
    plugins/factory/scripts/landing.py:52:`train --begin` refuse first by `sdlc.py pr-check` (`pr_refusals()`), and `land --close` proposes
    plugins/factory/scripts/landing.py:1343:def through_pr(root: Path) -> bool:
    plugins/factory/scripts/landing.py:1346:    config that won't parse is False here and a refusal in `pr_refusals()` (679), as close refuses
    plugins/factory/scripts/landing.py:1356:def pr_refusals(root: Path) -> list[str]:
    plugins/factory/scripts/landing.py:2192:def cmd_land_check(root: Path, idents: list[str], asking: bool = False) -> int:
    plugins/factory/scripts/landing.py:2215:    if refused := pr_refusals(root):
    plugins/factory/scripts/landing.py:3791:    if refused := pr_refusals(root):
    plugins/factory/scripts/train.py:852:    if refused := factory.landing.pr_refusals(main):

### Call 9

Command:
    sed -n 835,1080p plugins/factory/scripts/train.py; sed -n 1335,1400p plugins/factory/scripts/landing.py
Exit: 0
Output:
    # The Unicode categories a close key's value shows escaped: format characters, line and paragraph
    # separators, and controls, of which `json.dumps` escapes only those below U+0020 (456 R25).
    CLOSE_HIDDEN = ("Cc", "Cf", "Zl", "Zp")


    def _close_value(data: dict, section: str, key: str) -> str:
        """A close key's raw value in a parsed config, rendered as JSON, or `unset` when absent: never
        resolved through `sdlc.py`'s defaults, so only what a file says is compared. A Unicode control
        (DEL and the C1 controls, 456 R25), format, line or paragraph separator character
        (`CLOSE_HIDDEN`), which `json.dumps` lets through, is
        shown as its `\\uXXXX` escape (`\\UXXXXXXXX` past the BMP), so the question names what close
        runs (453); a value holding none renders as `json.dumps` writes it."""
        table = data.get(section)
        if not isinstance(table, dict) or key not in table:
            return CLOSE_UNSET
        text = json.dumps(table[key], ensure_ascii=False, default=str)
        return "".join(
            (f"\\u{ord(c):04x}" if ord(c) <= 0xFFFF else f"\\U{ord(c):08x}")
            if unicodedata.category(c) in CLOSE_HIDDEN

### Call 10

Command:
    grep -n "def _found" -A12 scripts/closing.py; grep -n "_base_line(" scripts/*.py; sed -n 2185,2300p plugins/factory/scripts/landing.py
Exit: 0
Output:
                found.append(m.group(1))
        return found


    def retire_nits(folder: Path, ids: list[str]) -> None:
        """A `Retire <id>: taken in by <change>` line in the change's `entries.md` for each nit `ids`
        names that it doesn't retire yet, after its title and any earlier ones, before its first
        entry: close deletes each from the register in the `Close` commit, as it does for
        `/sdlc:ship`. The branch's register is never edited."""
        new = [i for i in dict.fromkeys(ids) if i not in retired_ids(folder)]
        if not new:
            return
        lines = held_text(folder).splitlines()
        at = next((n for n, line in enumerate(lines) if line.startswith("## ")), len(lines))
        while at > 1 and not lines[at - 1].strip():
            at -= 1
        retire = [f"Retire {i}: taken in by {folder.name}" for i in new]
        gap = [""] if at > 0 and not RETIRE_RE.match(lines[at - 1].strip()) else []
        rest = lines[at:]
        while rest and not rest[0].strip():

### Call 11

Command:
    grep -n "_behind_theirs\|def test_an_unmet_prerequisite_refuses_before_the_question\|def test_a_local_train_runs_close_alone\|^def _\|^def test" tests/test_land_pr.py | head -120; wc -l tests/test_land_pr.py
Exit: 0
Output:
    615:def _reads(calls: list[list[str]], num: str = "001") -> int:
    619:def _proposed(root: Path, capsys, *slugs: str) -> list[Path]:
    628:def _run_train(root: Path, capsys) -> tuple[int, dict]:
    632:def _on_remote(bare: Path, branch: str) -> str:
    636:def test_the_loop_waits_then_stops_at_wait(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    677:def test_a_stale_proposal_is_never_pushed_again(
    686:    _behind_theirs(root, fake)
    699:def test_a_closed_pull_request_stops_the_train(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    719:def test_stop_leaves_a_proposed_change_proposed(tmp_path, fake, remote, capsys) -> None:
    745:def _kill_after_close(monkeypatch) -> None:
    759:def _kill_before_close_records(monkeypatch) -> None:
    772:def _kill_in_the_finish(monkeypatch) -> None:
    788:def test_a_killed_train_proposes_once(tmp_path, fake, remote, capsys, monkeypatch, kill) -> None:
    818:def test_a_resumed_stale_proposal_goes_on_only_for_close_s_own_push(
    861:def test_a_merge_onto_a_moved_base_gates_the_next_again(tmp_path, fake, remote, capsys) -> None:
    868:    _behind_theirs(root, fake)
    892:def test_autopilot_builds_on_while_a_proposal_waits(tmp_path, monkeypatch) -> None:
    957:def _a_close(root: Path, name: str, trailer: str | None, *parents: str) -> str:
    969:def test_a_close_subject_alone_never_finishes_a_proposed_change(tmp_path, capsys) -> None:
         997 tests/test_land_pr.py

### Call 12

Command:
    sed -n 1,270p tests/test_land_pr.py; sed -n 351,445p tests/test_land_pr.py; sed -n 677,700p tests/test_land_pr.py; sed -n 861,895p tests/test_land_pr.py
Exit: 0
Output:
        def watch(reading: dict) -> bool:
            now = factory.read_train(root)
            seen.append((reading.get("next"), len(now["gates"]) if now else None, len(fake()["prs"])))
            return reading.get("next") in ("close", "wait", "stop")

        reading = drive_train(factory, root, capsys, until=watch)[-1]
        assert (reading["next"], reading["change"]) == ("close", b.name), (reading, seen)
        assert ("stack", gates, 1) in seen and seen[-1][1] > gates, seen
        code, out = _close(reading, capsys)
        assert code == 0 and out["state"] == "proposed", out
        assert "theirs.txt" in _git(b, "ls-tree", "-r", "--name-only", "HEAD"), "on the moved base"


    # ---------------------------------------------------------------- R20: autopilot


    def test_autopilot_builds_on_while_a_proposal_waits(tmp_path, monkeypatch) -> None:
        """R20: a train stopped at `wait` is no stop to autopilot: no `train --stop`, the change
        placed `proposed` with its pull request; the run builds on, reads the train again at most
        once in `MERGE_EVERY` and begins no other train meanwhile; its summary names the pull request

### Call 13

Command:
    sed -n 1,80p tests/in_process.py; grep -n "^def _sdlc" -A30 plugins/factory/scripts/factory.py
Exit: 0
Output:
    13137-    if path is None:
    13138-        return 1, None, why or ""
    13139-    _git_forget()  # what it runs may move a ref the open memo kept (310)
    13140-    uv = shutil.which("uv")
    13141-    argv = [uv, "run", "--quiet", "--script"] if uv else [sys.executable]
    13142-    env = {k: v for k, v in host_env().items() if k not in UNSET_FOR_SDLC}
    13143-    if pinned:
    13144-        env[OWN_SCRIPT_ENV] = "factory"
    13145-    if cpus is not None:
    13146-        env[SDLC_CPUS] = str(cpus)
    13147-    try:
    13148-        done = subprocess.run(
    13149-            [*argv, str(path), *args], cwd=cwd, capture_output=True, encoding="utf-8",
    13150-            errors="replace", stdin=subprocess.DEVNULL, env=env, timeout=timeout or SDLC_TIMEOUT,
    13151-        )  # fmt: skip
    13152-    except (OSError, subprocess.TimeoutExpired) as e:
    13153-        return 1, None, f"sdlc.py {args[0]} couldn't run: {e}"
    13154-    try:
    13155-        data = json.loads(done.stdout)
    13156-    except ValueError:

### Call 14

Command:
    grep -n "def land_batch" -A80 plugins/factory/scripts/autopilot.py | head -120; sed -n 2240,2255p plugins/factory/scripts/autopilot.py; sed -n 2318,2330p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        items, direction, why = status_read(main)
        proposed, alts = propose_goal(direction, items, bounds)
        if (goal_arg or "").strip():
            goal, refused = resolve_goal(goal_arg, direction, items)
            if refused:
                return {"refusals": [refused], "warnings": warnings + ([why] if why else [])}
            pool = [*([{**proposed, "count": len(candidates(items, bounds, None, proposed))}]
        return {"goal": shown_goal, "alternatives": alts, "bounds": bounds, "config": cfg,
                "candidates": found, "ranking": ranking, "question": question,
                "shown": "\n".join(shown),
                "warnings": warnings + ([why] if why else []), "land_auto": land["auto"]}  # fmt: skip


    def begin_refusals(main: Path, bounds: dict, cfg: dict) -> list[str]:
        refusals = list(factory.landing.pr_refusals(main))
        if not cfg["enabled"]:
            refusals.append("the base branch's .sdlc/factory.toml has no [autopilot] enabled = true")
        if not factory.load_config(main)[0]["land"]["auto"]:
            refusals.append(
                "land.auto is off on the base branch: autopilot never lands by another door"

### Call 15

Command:
    sed -n 900,945p scripts/sdlc.py; grep -n "def main_root" -A5 scripts/sdlc.py | head; grep -n "\"base\", \"resolve\"\|HELP_ORDER" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
            found = {"path": rel, "exists": True, "source": "host"}
            if guide:
                found.update(layout="answers", guide=guide)
            return found
        if key == "review":
            return {
                "path": guide,
                "exists": True,
    1508:def main_root(root: Path) -> Path:
    1509-    """The main checkout, whichever worktree `root` is. Its git dir is the common one, so the
    1510-    parent of the common dir (`git_common_dir()`) is the same answer from the main checkout and
    1511-    from every worktree. Falls back to `root` outside git, uncached, since `git init` can still
    1512-    make it one."""
    1513-    common = git_common_dir(root)
    tests/test_registry.py:168:    """R11: `HELP_ORDER` names each command at most once and only registered ones; a command it
    tests/test_registry.py:171:    order = list(mod.HELP_ORDER)
    tests/test_registry.py:172:    assert len(order) == len(set(order)), "HELP_ORDER names a command twice"
    tests/test_registry.py:174:    assert not unknown, f"HELP_ORDER names unregistered commands: {unknown}"
    tests/test_sdlc.py:3562:    assert "check" not in sdlc.HELP_ORDER and "vet" in sdlc.HELP_ORDER
    tests/test_skills.py:3688:    assert named == {"base", "resolve", "preflight", "accept", "findings"}, named

### Call 16

Command:
    sed -n 3665,3695p tests/test_skills.py; grep -n "help=\|main(" scripts/sdlc.py | grep -n "def main" ; grep -n "^def main" -A40 scripts/sdlc.py | grep -n "COMMANDS\|run(" | head
Exit: 0
Stages: 0 0 0
Output:
        passes `--shipping`, so the board sees each step; a fix answer marks the gate again before
        anything is edited."""
        found = []
        for path in sorted((ROOT / "skills" / "ship").glob("*.md")):
            text = path.read_text(encoding="utf-8")
            for m in SHIP_STEP_RE.finditer(text):
                found.append((path.name, m.group(1)))
                assert "--shipping" in m.group(0), f"{path.name}: {m.group(0)}"
        named = {cmd for _, cmd in found}
        assert named == {"base", "resolve", "preflight", "accept", "findings"}, named
        assert ("conflict.md", "resolve") in found
        skill = (ROOT / "skills" / "ship" / "SKILL.md").read_text(encoding="utf-8")
        plain = [m.group(0) for m in SHIP_STEP_RE.finditer(skill) if m.group(1) == "preflight"]
        assert sum(c.split("--shipping")[0].strip().endswith("<NNN>") for c in plain) >= 2, plain


    def test_the_build_report_names_land_before_ship() -> None:
    123:18290:def main() -> int:
    60:18307-    run = COMMANDS[args.cmd].run if args.cmd else cli_status
    62:18309-        return run(root, home, args)

### Call 17

Command:
    cat >> tests/test_base_pull.py <<'EOF'


    # ---------------------------------------------------------------- 683: `sdlc.py pull-base`


    def _pull_base(root: Path, capsys) -> tuple[int, dict]:
        capsys.readouterr()
        code = sdlc.main_with(["pull-base"], root) if hasattr(sdlc, "main_with") else None
        if code is None:
            code = sdlc.COMMANDS["pull-base"].run(root, root, sdlc._parser("", True).parse_args(
                ["pull-base"]))  # fmt: skip
        return code, json.loads(capsys.readouterr().out)


    def _behind(root: Path, tmp_path: Path) -> None:
        _remote_moves(tmp_path)


    def _current(root: Path, tmp_path: Path) -> None:
        pass


    PULL_BASE_CASES = {
        "behind": (_behind, "pulled"),
        "current": (_current, "current"),
        "ahead": (_ahead, "ahead"),
        "diverged": (_diverged, "left"),
        "dirty main": (_dirty, "left"),
    }


    @pytest.mark.parametrize("case", PULL_BASE_CASES)
    def test_pull_base_reports_the_pull_and_exits_0(tmp_path: Path, capsys, case: str) -> None:
        """683 R1: `pull-base` prints `{pull, line}`, the report and its `pull_line()`, and exits 0
        whatever the pull's state; only a base that is only behind moves, to the remote's tip."""
        root = _repo(tmp_path)
        make, state = PULL_BASE_CASES[case]
        make(root, tmp_path)
        before = _git(root, "rev-parse", "main")
        remote_tip = _git(tmp_path / "origin.git", "rev-parse", "main")
        code, out = _pull_base(root, capsys)
        assert code == 0 and set(out) == {"pull", "line"}, out
        assert out["pull"]["state"] == state and set(out["pull"]) == PULL_KEYS, out
        assert out["line"] == sdlc.pull_line(out["pull"]), out
        after = _git(root, "rev-parse", "main")
        assert after == (remote_tip if state == "pulled" else before), out


    def test_pull_base_with_no_remote_prints_null(tmp_path: Path, capsys, monkeypatch) -> None:
        """683 R1: where `[release] remote` isn't a remote here, `pull` and `line` are null, and
        nothing is fetched."""
        root = _repo(tmp_path, remote=False)
        seen = _fetches(monkeypatch)
        code, out = _pull_base(root, capsys)
        assert (code, out, seen) == (0, {"pull": None, "line": None}, []), out


    def test_pull_base_from_a_worktree_pulls_the_main_checkout(tmp_path: Path, capsys) -> None:
        """683 R1: run from a change's worktree, it pulls the main checkout's base, and the change's
        branch stays where it was."""
        root = _repo(tmp_path)
        tree = _opened(root, capsys)
        head = _git(tree, "rev-parse", "HEAD")
        tip = _remote_moves(tmp_path)
        code, out = _pull_base(tree, capsys)
        assert code == 0 and out["pull"]["state"] == "pulled", out
        assert _git(root, "rev-parse", "main") == tip and _git(tree, "rev-parse", "HEAD") == head


    def test_pull_base_refuses_only_a_missing_base(tmp_path: Path, capsys) -> None:
        """683 R1: a trunk refusal exits 1 with `why`, and nothing is pulled."""
        root = _repo(tmp_path, extra={".sdlc/config.toml": '[git]\nbase = "trunk"\n'})
        code, out = _pull_base(root, capsys)
        assert code == 1 and "trunk" in out["why"] and out["pull"] is None, out


    def test_pull_base_is_pull_base_s_report_and_writes(tmp_path: Path, capsys, monkeypatch) -> None:
        """683 R2: the command's `pull` is `closing.pull_base()`'s report unchanged, and it is a
        registered command in none of `READ_ONLY`, `ALLOW_RULES` or `OWN_SCRIPT_CMDS`."""
        root = _repo(tmp_path)
        said = {"remote": "origin", "branch": "main", "state": "ahead", "from": "a" * 40,
                "to": "a" * 40, "commits": 3, "why": "stand-in", "command": "x"}  # fmt: skip
        calls = []
        monkeypatch.setattr(closing, "pull_base", lambda main, cfg: calls.append(main) or dict(said))
        code, out = _pull_base(root, capsys)
        assert code == 0 and out["pull"] == said and calls == [root.resolve()] or calls == [root], out
        assert out["line"] == sdlc.pull_line(said)
        assert "pull-base" in sdlc.COMMANDS
        assert "pull-base" not in sdlc.READ_ONLY and "pull-base" not in sdlc.OWN_SCRIPT_CMDS
        assert not any(" pull-base " in rule for rule in sdlc.ALLOW_RULES)
    EOF
    grep -n "def main_with\|def _run_cli\|parse_args(\[" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_deploy_lifecycle.py:205:    assert sdlc.cli_status(root, root, sdlc._parser("", True).parse_args(["status"])) == 0
    tests/test_factory_tune.py:673:    args = factory._parser("x", True).parse_args(["tune", "--check"])
    tests/test_patch_lifecycle.py:137:        args = factory._parser("", True).parse_args([name, "008", *flags])
    tests/test_retro_hosts.py:750:        sdlc._parser("sdlc", True).parse_args(["hosts", "--help"])
    tests/test_stage_lifecycle.py:568:    assert sdlc.cli_status(root, root, sdlc._parser("", True).parse_args(["status"])) == 0

### Call 18

Command:
    python3 - <<'EOF'
    p='tests/test_base_pull.py'
    s=open(p).read()
    s=s.replace('''    code = sdlc.main_with(["pull-base"], root) if hasattr(sdlc, "main_with") else None
        if code is None:
            code = sdlc.COMMANDS["pull-base"].run(root, root, sdlc._parser("", True).parse_args(
                ["pull-base"]))  # fmt: skip
    ''','''    args = sdlc._parser("", True).parse_args(["pull-base"])
        code = sdlc.COMMANDS["pull-base"].run(root, sdlc.main_root(root), args)
    ''')
    s=s.replace('''    assert code == 0 and out["pull"] == said and calls == [root.resolve()] or calls == [root], out''','''    assert code == 0 and out["pull"] == said, out
        assert [p.resolve() for p in calls] == [root.resolve()], calls''')
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_base_pull.py -k "pull_base" -p no:randomly 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    usage: pytest [-h]
                  {status,new,checkout,vet,ship,next,undone,bugs,entries,inbox-commit,intake,closes,preflight,mark-triaged,needs-info,next-entry,nits,groups,checks,findings,accept,gate,cases,run-cases,drop,upgrade,base,resolve,close,deployed,pr
                  ...
    pytest: error: argument cmd: invalid choice: 'pull-base' (choose from status, new, checkout, vet, ship, next, undone, bugs, entries, inbox-commit, intake, closes, preflight, mark-triaged, needs-info, next-entry, nits, groups, checks, findin
    =========================== short test summary info ============================
    FAILED tests/test_base_pull.py::test_pull_base_reports_the_pull_and_exits_0[behind]
    FAILED tests/test_base_pull.py::test_pull_base_reports_the_pull_and_exits_0[current]
    FAILED tests/test_base_pull.py::test_pull_base_reports_the_pull_and_exits_0[ahead]
    FAILED tests/test_base_pull.py::test_pull_base_reports_the_pull_and_exits_0[diverged]
    FAILED tests/test_base_pull.py::test_pull_base_reports_the_pull_and_exits_0[dirty main]
    FAILED tests/test_base_pull.py::test_pull_base_with_no_remote_prints_null - S...
    FAILED tests/test_base_pull.py::test_pull_base_from_a_worktree_pulls_the_main_checkout
    FAILED tests/test_base_pull.py::test_pull_base_refuses_only_a_missing_base - ...
    FAILED tests/test_base_pull.py::test_pull_base_is_pull_base_s_report_and_writes
    9 failed, 26 deselected in 2.52s

### Call 19

Command:
    uv run --group dev pytest -q tests/test_base_pull.py -k "pull_base" -p no:randomly 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    .........                                                                [100%]
    9 passed, 26 deselected in 1.73s

### Call 20

Command:
    uv run --group dev pytest -q tests/test_base_pull.py -k "pull_base" -p no:randomly 2>&1 | grep -E "FAILED|assert|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
            assert code == 0 and set(out) == {"pull", "line"}, out
    >       assert out["pull"]["state"] == state and set(out["pull"]) == PULL_KEYS, out
    E       assert ('pulled' == 'pulled'
            assert code == 0 and set(out) == {"pull", "line"}, out
    >       assert out["pull"]["state"] == state and set(out["pull"]) == PULL_KEYS, out
    E       assert ('current' == 'current'
            assert code == 0 and set(out) == {"pull", "line"}, out
    >       assert out["pull"]["state"] == state and set(out["pull"]) == PULL_KEYS, out
    E       assert ('ahead' == 'ahead'
            assert code == 0 and set(out) == {"pull", "line"}, out
    >       assert out["pull"]["state"] == state and set(out["pull"]) == PULL_KEYS, out
    E       assert ('left' == 'left'
            assert code == 0 and set(out) == {"pull", "line"}, out
    >       assert out["pull"]["state"] == state and set(out["pull"]) == PULL_KEYS, out
    E       assert ('left' == 'left'
    >       assert code == 0 and out["pull"]["state"] == "pulled", out
    E       assert (0 == 0 and 'left' == 'pulled'
    >       assert code == 0 and out["pull"] == said, out
    E       assert (0 == 0 and {'remote': 'o...aaaaaaa', ...} == {'remote': 'o...aaaaaaa', ...}
    FAILED tests/test_base_pull.py::test_pull_base_reports_the_pull_and_exits_0[behind]

### Call 21

Command:
    uv run --group dev pytest -q tests/test_base_pull.py -k "pull_base" -p no:randomly 2>&1 | tail -1; grep -n "def test.*base_line\|behind\|_base_line\|base branch" tests/test_pull_request.py | head -30
Exit: 0
Stages: 0 0
Output:
    192:    """679: no config on the base branch is the defaults, `land = "local"`, as before."""
    205:    """R3: `land` is the base branch's from before the merge, whatever the change or the main
    683:    register edited, the base branch where it was, one PR with auto-merge, and the record."""
    1023:    """R12: the base branch and a name that isn't a change's are refused before git runs, and a
    1477:    """R18, R19: merged onto the same base, or cleanly onto one that moved: the base branch here is
    1730:    with no commit on the base branch, keeping the change's artifacts at its ref."""
    2136:    with the base branch under the merged change, and even when something else fetched it between
    2196:    that deletes it asks nothing, and in any later one; a base branch not fetched yet is said."""
    2908:    behind with its own next step."""
    2948:            "rebase merging", "git", "base branch", "closes", "deploys"]  # fmt: skip
    2992:def _behind_theirs(root: Path) -> None:
    3005:        ("base branch", lambda r, f, m: _git(r, "commit", "-q", "--allow-empty", "-m", "mine"),
    3007:        ("base branch", lambda r, f, m: _behind_theirs(r), "git pull --ff-only"),
    3032:    """History has used numbers up to `used`, by `.sdlc/last-id` on the base branch; GitHub's
    3049:    # Uncommitted: one committed on the base branch is a close stopped part way, `closes`.
    3116:    # 532 R13: the branch it leaves behind, by the setting's own name.
    3374:    """603 R6: a remote with no base branch yet is said so, with the push it needs first, never
    3375:    as behind or with a pull."""
    3382:    line = by_name["base branch"]
    3385:    assert "behind" not in line["do"] and "git pull" not in line["do"], line

### Call 22

Command:
    sed -n 2900,3030p tests/test_pull_request.py; sed -n 3365,3395p tests/test_pull_request.py
Exit: 0
Output:
        assert code == (1 if register else 0) and out["facts"]["base"] == "main"
        assert _untouched(root, remote, fake) == before
        assert not (root / ".sdlc" / "config.toml").exists()
        code, out, by_name = _pr_check(root, capsys)
        assert code == 1 and by_name["tracker"]["state"] == "unmet", "without --setup, as it is"


    def test_pr_check_s_base_branch_the_remote_lacks(tmp_path, fake, capsys) -> None:
        """603 R6: a remote with no base branch yet is said so, with the push it needs first, never
        as behind or with a pull."""
        root = _repo(tmp_path, READY, remote=False)
        bare = _bare(tmp_path)
        bare.parent.mkdir(parents=True)
        _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))
        _git(root, "remote", "add", "origin", str(bare))
        code, _, by_name = _pr_check(root, capsys)
        line = by_name["base branch"]
        assert code == 1 and line["state"] == "unmet", line
        assert "origin has no main yet" in line["do"] and "push" in line["do"], line
        assert "behind" not in line["do"] and "git pull" not in line["do"], line

### Call 23

Command:
    python3 - <<'EOF'
    p='tests/test_pull_request.py'
    s=open(p).read()
    anchor='''def _set_config(root: Path, text: str) -> None:
        (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
    '''
    new='''def _no_base_on_the_remote(root: Path) -> None:
        _git(_bare(root.parent), "update-ref", "-d", "refs/heads/main")


    def _unreadable_remote(root: Path) -> None:
        _git(root, "remote", "set-url", "origin", str(root.parent / "github.com" / "o" / "gone.git"))


    @pytest.mark.parametrize(
        "broken, behind",
        [
            (_behind_theirs, True),
            (lambda r: _git(r, "commit", "-q", "--allow-empty", "-m", "mine"), False),
            (_no_base_on_the_remote, False),
            (_unreadable_remote, False),
            (lambda r: None, False),
        ],
        ids=["behind", "ahead", "no branch there", "unreadable", "met"],
    )
    def test_only_a_base_that_is_behind_is_marked_behind(
        tmp_path, fake, remote, capsys, broken, behind
    ) -> None:
        """683 R9: a local base only behind the remote's carries `"behind": true`, its `do` naming
        `sdlc.py pull-base` first and `git pull --ff-only` as the plain-git way; no other base line
        carries the key."""
        root = _repo(tmp_path, READY)
        broken(root)
        line = _pr_check(root, capsys)[2]["base branch"]
        assert ("behind" in line) is behind, line
        if behind:
            assert line["behind"] is True and line["state"] == "unmet", line
            do = line["do"]
            assert "sdlc.py pull-base" in do and "git pull --ff-only" in do, line
            assert do.index("sdlc.py pull-base") < do.index("git pull --ff-only"), line


    '''
    assert anchor in s
    s=s.replace(anchor, new+anchor,1)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_pull_request.py -k "only_a_base_that_is_behind" -p no:randomly 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    >       assert ("behind" in line) is behind, line
    E       AssertionError: {'name': 'base branch', 'state': 'unmet', 'do': "main is behind origin's: run `git pull --ff-only` on it"}
    E       assert ('behind' in {'name': 'base branch', 'state': 'unmet', 'do': "main is behind origin's: run `git pull --ff-only` on it"}) is True

    tests/test_pull_request.py:3055: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_pull_request.py::test_only_a_base_that_is_behind_is_marked_behind[behind]
    1 failed, 4 passed, 542 deselected in 1.04s

### Call 24

Command:
    sed -n 5655,5665p scripts/closing.py
Exit: 0
Output:
    def _base_line(main: Path, trunk: str, remote: str) -> dict:
        """Whether the local base branch is where the remote's is, by `ls-remote`: nothing is
        fetched. A remote with no such branch yet says to push it there first (603 R6)."""
        name = "base branch"
        made = _ask_remote(main, "ls-remote", remote, f"refs/heads/{trunk}")
        if made.returncode != 0:
            return _found(name, None, f"{remote} couldn't be read: {made.stderr.strip()}")
        if not made.stdout.strip():
            first = f"`git push -u {remote} {trunk}`, so a pull request has a base to go into"

### Call 25

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "only_a_base_that_is_behind or names_each_prerequisite_unmet or base_branch_the_remote_lacks" -p no:randomly 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ..................                                                       [100%]
    18 passed, 529 deselected in 2.70s

### Call 26

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "only_a_base_that_is_behind" -p no:randomly 2>&1 | grep -E "^E  |FAILED|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'name': 'base branch', 'state': 'unmet', 'do': 'main has commits origin lacks (3b61e5f mine): push them with /sdlc:publish, or set them aside on a branch', 'behind': True}
    E       assert ('behind' in {'name': 'base branch', 'state': 'unmet', 'do': 'main has commits origin lacks (3b61e5f mine): push them with /sdlc:publish, or set them aside on a branch', 'behind': True}) is False
    FAILED tests/test_pull_request.py::test_only_a_base_that_is_behind_is_marked_behind[ahead]
    1 failed, 4 passed, 542 deselected in 0.91s

### Call 27

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "only_a_base_that_is_behind" -p no:randomly 2>&1 | tail -1; grep -rn "git pull --ff-only" --include=*.py --include=*.md . | grep -v "^./.sdlc/work\|\.claude/worktrees" | head -20
Exit: 0
Output:
    plugins/factory/README.md:267:  `git pull --ff-only`, and the next run restacks and gates again, as for any move. A proposed
    plugins/factory/skills/land/pr.md:10:base branch brought to the remote's with `git pull --ff-only`, `gh` signed in). Say each, and stop.
    plugins/factory/skills/land/pr.md:31:  is never pushed. A remote base that moved since the gate stops it, with `git pull --ff-only` as
    plugins/factory/skills/tune/pr.md:13:`behind`, give the `git pull --ff-only` it names before asking: an edit drafted on an old file may
    tests/test_land_pr.py:467:    first and proposes nothing, its way on `git pull --ff-only`. After the pull, the new tip is a
    tests/test_land_pr.py:477:    assert "git pull --ff-only" in out["refusals"][0], out
    tests/test_release_pull_request.py:534:    "behind": (_behind, ["git pull --ff-only origin main"]),
    tests/test_pull_request.py:3007:        ("base branch", lambda r, f, m: _behind_theirs(r), "git pull --ff-only"),
    tests/test_pull_request.py:3050:    `sdlc.py pull-base` first and `git pull --ff-only` as the plain-git way; no other base line
    tests/test_pull_request.py:3059:        assert "sdlc.py pull-base" in do and "git pull --ff-only" in do, line
    tests/test_pull_request.py:3060:        assert do.index("sdlc.py pull-base") < do.index("git pull --ff-only"), line
    docs/REFERENCE.md:500:  with `git pull --ff-only`. The next run then treats the new tip as a move: it stacks and gates
    docs/REFERENCE.md:2572:   base branch must be where the remote's is: behind, release names the `git pull --ff-only`; with
    .sdlc/work/683-train-begin-syncs-the-base/intent.md:26:train refuses with `<base> is behind <remote>'s: run git pull --ff-only on it`. The person has to
    .sdlc/work/683-train-begin-syncs-the-base/intent.md:57:It adds one core command and one call to it, and removes a hand step: the `git pull --ff-only`
    .sdlc/work/inbox.md:28:`git pull --ff-only`; an autopilot run stops there. Give the shared sync a command of its own and
    .sdlc/work/683-train-begin-syncs-the-base/spec.md:37:9. R9. When the local base is only behind, `pr-check`'s `base branch` line carries `"behind": true`. Its `do` names `sdlc.py pull-base` as the way on, with `git pull --ff-only` as the pla
    .sdlc/work/683-train-begin-syncs-the-base/runs/spec-draft.md:37:9. R9. When the local base is only behind, `pr-check`'s `base branch` line carries `"behind": true`. Its `do` names `sdlc.py pull-base` as the way on, with `git pull --ff-only`
    scripts/closing.py:4180:            f"{r.trunk} is behind {r.remote}'s: `git pull --ff-only {r.remote} {r.trunk}`, and "
    scripts/closing.py:5224:        report["behind"] = (f"{r.trunk} is behind {r.remote}'s: `git pull --ff-only {r.remote} "

### Call 28

Command:
    grep -n "release.*remote\|def _remote\|\"remote\"\]" plugins/factory/scripts/*.py | head; grep -n "pr_refusals" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:7703:def _remote_check(
    plugins/factory/scripts/factory.py:8105:                _keep_remote_warning(root, row["remote"], warning, exit_text == "timeout")
    plugins/factory/scripts/factory.py:8353:        out["remote"] = decided
    plugins/factory/scripts/landing.py:1314:# the remote it pushes to (read from the main checkout as it starts; `release.remote`, D2), or how
    plugins/factory/scripts/landing.py:1323:    ("release", "remote"),
    tests/test_train_lifecycle.py:269:    patched.setattr(factory.landing, "pr_refusals", lambda root: [])

### Call 29

Command:
    sed -n 1300,1342p plugins/factory/scripts/landing.py
Exit: 0
Output:
        ("commands", "close_cleanup"), ("commands", "close_cleanup_runs"),
        ("archive", "target"), ("archive", "command"), ("git", "push"), ("git", "land"),
        ("release", "remote"),
    )  # fmt: skip


    def _base_land(root: Path) -> tuple[str | None, str | None]:
        """The base branch's committed `[git] land`, or None, and why it can't be read: its config is
        there and won't parse (679), a copy of `sdlc._land_unread()`'s words. None for both with no
        base branch or no config, which read as `local`."""
        base = factory._base(root)
        text = factory._git(root, "show", f"{base}:{factory.SDLC_CONFIG.as_posix()}") if base else None
        try:
            git = tomllib.loads(text or "").get("git")
        except tomllib.TOMLDecodeError as e:
            return None, (
                f"{factory.SDLC_CONFIG.as_posix()} on {base} won't parse ({e}), so where a change "
                f"lands can't be read: fix it, commit it on {base}, and run again"
            )
        return (git.get("land") if isinstance(git, dict) else None), None

### Call 30

Command:
    sed -n 5740,5800p scripts/closing.py; grep -n "def cmd_pr_check" -A40 scripts/closing.py | grep -n "print\|emit\|json" 
Exit: 0
Output:
            base = _found("base branch", None, f"there is no remote {remote!r} to compare it with")
        required = [
            _found("tracker", opens and not away,
                   away or f'set [archive] target = "github": {target!r} opens no pull requests'),
            _found("numbers", sdlc.ids_mode(main, cfg) == "github",
                   'number changes by GitHub\'s issues: set [archive] target = "github"'),
            _numbers_line(main, found, None if opens and not away else unread),
            _found("register", cfg["register"]["backend"] == "issues" and not stands,
                   stands or "move the register to GitHub's issues: /sdlc:setup register"),
            _found("remote", here, f"add a remote named {remote!r}, or set release.remote"),
            _found("gh signed in", signed, "run `gh auth login`" if signed is False else unread),
            _found("rebase merging", allows.get("rebase"),
                   'turn on "Allow rebase merging" in the repo\'s settings on GitHub'
                   if allows.get("rebase") is False else unread),
            _found("git", bool(ours) and tuple(map(int, ours.groups())) >= GIT_NEEDED,
                   f"update git to {needed} or later"),
            base,
            _found("closes", not part, "finish each change part way through a close: "
                   + ", ".join(f"/sdlc:close {n.split('-')[0]}" for n in part)),
            _found("deploys", not open_, "; ".join(open_)),

### Call 31

Command:
    grep -n "^def _base\b\|^def _base(" -A25 plugins/factory/scripts/factory.py | head -40
Exit: 0
Stages: 0 0
Output:
    1588-
    1589-def _base_tip(root: Path) -> tuple[str | None, str | None]:
    1590-    """`_base()`'s branch and its tip's commit id, which the same `rev-parse --verify` prints
    1591-    (388 R5); `(None, None)` when there is no base branch."""
    1592-    try:
    1593-        data = tomllib.loads((main_checkout(root) / SDLC_CONFIG).read_text(encoding="utf-8"))
    1594-    except (OSError, tomllib.TOMLDecodeError):
    1595-        data = {}
    1596-    git = data.get("git")
    1597-    named = git.get("base") if isinstance(git, dict) else None
    1598-    for ref in (named, "main"):
    1599-        if isinstance(ref, str) and ref and (tip := _git(root, "rev-parse", "--verify", "-q", ref)):
    1600-            return ref, tip
    1601-    return None, None
    1602-
    1603-
    1604-def _review_list(root: Path, base: str, key: str) -> list[str]:
    1605-    """`[review] <key>` as the base branch holds it, never this checkout's: a change can't lighten
    1606-    its own review by editing the list."""
    1607-    try:

### Call 32

Command:
    sed -n 1,60p tests/train_driver.py | grep -n "def _run" -A15; grep -n "by_refusal" -A15 plugins/factory/scripts/factory.py | head -25
Exit: 0
Stages: 0 0
Output:
    4936-    if refusal:
    4937-        return emit({"refusals": [refusal]}, 1)
    4938-    entry = next((d for d in read_ledger(folder) if d["id"] == decision), None)
    4939-    if entry is None or not entry["open"]:
    4940-        return emit(
    4941-            {"change": folder.name, "refusals": [f"{decision} isn't open in decisions.md"]}, 1
    4942-        )
    4943-    answer, why = autopilot_answer(entry)
    4944-    if why:
    4945-        return emit({"change": folder.name, "refusals": [why]}, 1)
    4946-    path = folder / "decisions.md"
    --
    7432:def by_refusal(root: Path, by: str | None) -> str | None:
    7433-    """`BY_AUTOPILOT_REFUSED` for `--by autopilot` outside a live run's children, else None."""
    7434-    return BY_AUTOPILOT_REFUSED if by == "autopilot" and not autopilot_running(root) else None
    7435-
    7436-
    7437-class SlotWaitExpired(Exception):
    7438-    """`machine_slots()` waited `SLOT_WAIT` seconds without its weight free: `waited`, the
    7439-    seconds, and `what`, the slots it waited for (`_slots_text()`)."""

### Call 33

Command:
    python3 - <<'EOF'
    p='tests/test_land_pr.py'
    s=open(p).read()

    old='''        (_rebase_off, "rebase merging"),
            (_behind_theirs, "base branch"),
            (_file_register, "register"),'''
    new='''        (_rebase_off, "rebase merging"),
            (_file_register, "register"),'''
    assert old in s
    s=s.replace(old,new,1)

    anchor='''# ---------------------------------------------------------------- R3, R4: the question
    '''
    block='''# ---------------------------------------------------------------- 683: begin pulls the base


    def _tip(root: Path) -> str:
        return _git(root, "rev-parse", "main")


    def _remote_tip(root: Path) -> str:
        return _git(_bare(root.parent), "rev-parse", "main")


    def test_a_base_only_behind_is_pulled_and_the_train_begins(tmp_path, fake, remote, capsys) -> None:
        """683 R3, R6: under `land = "pr"`, begin runs `pull-base` before pr-check, so a base only
        behind begins with no refusal, on the remote's tip, no move counted; its JSON's `pull` starts
        with begin's own entry, `change` null, and the pull's line."""
        root = _repo(tmp_path)
        _ready(root, "aa")
        _behind_theirs(root, fake)
        old = _tip(root)
        code, out = _begin(root, capsys)
        assert code == 0 and out["state"] == "begun", out
        assert _tip(root) == _remote_tip(root) != old
        state = factory.read_train(root)
        assert state["base_tip"] == state["expected"] == _remote_tip(root), state
        assert state["moves"] == 0, state
        first = out["pull"][0]
        assert first["change"] is None and first["state"] == "pulled", out
        assert first["line"].split()[0] == "pulled" and first["to"] == _remote_tip(root), first


    def test_a_current_base_adds_no_pull_entry(tmp_path, fake, remote, capsys) -> None:
        """683 R6: a `current` pull adds nothing to begin's `pull`."""
        root = _repo(tmp_path)
        _ready(root, "aa")
        code, out = _begin(root, capsys)
        assert code == 0 and not [p for p in out.get("pull") or [] if p["change"] is None], out


    def _a_live_train(root: Path, capsys) -> None:
        _ready(root, "aa")
        assert _begin(root, capsys)[0] == 0
        _ready(root, "bb")


    @pytest.mark.parametrize("by", ["person", None])
    def test_begin_pulls_nothing_while_a_train_is_live_or_by_is_refused(
        tmp_path, fake, remote, capsys, by
    ) -> None:
        """683 R4: the under-way check and `--by`'s come before the pull: a refused begin leaves the
        local base where it was, the remote moved."""
        root = _repo(tmp_path)
        if by:
            _a_live_train(root, capsys)
        else:
            _ready(root, "aa")
        _behind_theirs(root, fake)
        old = _tip(root)
        names = [r["change"] for r in factory.parking.ready(root)]
        code, out = _run(capsys, factory.train.cmd_train, root, begin=names, by=by)
        assert code == 1 and out["refusals"], out
        assert _tip(root) == old != _remote_tip(root)


    def test_a_local_begin_runs_no_pull(tmp_path, capsys, monkeypatch) -> None:
        """683 R5: where the base lands locally, begin runs no `pull-base`."""
        root = _repo(tmp_path, config="")
        _ready(root, "aa")
        calls = _spy(monkeypatch)
        assert _begin(root, capsys)[0] == 0
        assert not [c for c in calls if c[0] == "pull-base"], calls


    def _diverged_main(root: Path, fake) -> None:
        _behind_theirs(root, fake)
        _git(root, "commit", "-q", "--allow-empty", "-m", "mine, unpushed")


    def _dirty_main(root: Path, fake) -> None:
        _behind_theirs(root, fake)
        (root / "README.md").write_text("edited, uncommitted\\n", encoding="utf-8", newline="\\n")


    @pytest.mark.parametrize(
        "broken, why",
        [(_diverged_main, "have diverged"), (_dirty_main, "uncommitted changes")],
        ids=["diverged", "dirty main"],
    )
    def test_a_base_the_pull_leaves_is_refused_with_its_why(
        tmp_path, fake, remote, capsys, broken, why
    ) -> None:
        """683 R7: pr-check's `base branch` line refuses as before, followed by the pull's line and
        its why; the base unmoved and no train state written."""
        root = _repo(tmp_path)
        _ready(root, "aa")
        broken(root, fake)
        old = _tip(root)
        code, out = _begin(root, capsys)
        assert code == 1, out
        (said,) = [r for r in out["refusals"] if "base branch" in r]
        assert why in said and "left" in said, out
        assert out["pull"] and out["pull"][0]["state"] == "left", out
        assert _tip(root) == old and factory.read_train(root) is None


    def _pull_base_fails(monkeypatch) -> None:
        real = factory._sdlc

        def broken(args, cwd, **more):
            if list(args)[:1] == ["pull-base"]:
                return 1, None, "boom: couldn't run"
            return real(args, cwd, **more)

        monkeypatch.setattr(factory, "_sdlc", broken)


    @pytest.mark.parametrize("behind", [False, True], ids=["current", "behind"])
    def test_a_pull_that_cant_run_refuses_nothing_alone(
        tmp_path, fake, remote, capsys, monkeypatch, behind
    ) -> None:
        """683 R8: `pull-base` failing is a `left` entry with why, and pr-check decides: a current
        base begins, a base still behind refuses."""
        root = _repo(tmp_path)
        _ready(root, "aa")
        if behind:
            _behind_theirs(root, fake)
        _pull_base_fails(monkeypatch)
        code, out = _begin(root, capsys)
        first = out["pull"][0]
        assert first["change"] is None and first["state"] == "left" and "boom" in first["why"], out
        assert code == (1 if behind else 0), out
        assert (factory.read_train(root) is None) is behind


    def test_land_check_lets_a_base_only_behind_through(tmp_path, fake, remote, capsys) -> None:
        """683 R10: land-check gives its batch and question on a base only behind, its `shown` saying
        so and that `train --begin` pulls it first, and changes nothing; the begin that follows
        pulls and begins."""
        root = _repo(tmp_path)
        _ready(root, "aa")
        _behind_theirs(root, fake)
        before = _git(root, "status", "--porcelain"), _git(root, "for-each-ref")
        code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert code == 0 and out["batch"] and out["question"], out
        said = [ln for ln in out["shown"].splitlines() if "train --begin pulls it first" in ln]
        assert len(said) == 1 and "main is behind origin's" in said[0], out["shown"]
        assert (_git(root, "status", "--porcelain"), _git(root, "for-each-ref")) == before
        code, out = _begin(root, capsys)
        assert code == 0 and _tip(root) == _remote_tip(root), out


    '''
    assert anchor in s
    s=s.replace(anchor, block+anchor,1)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land_pr.py -k "683 or behind or pull or begin_pulls or local_begin or lets_a_base or unmet_prerequisite" -p no:randomly -n 4 2>&1 | tail -20
Exit: 0
Stages: 1 0
Output:
            so and that `train --begin` pulls it first, and changes nothing; the begin that follows
            pulls and begins."""
            root = _repo(tmp_path)
            _ready(root, "aa")
            _behind_theirs(root, fake)
            before = _git(root, "status", "--porcelain"), _git(root, "for-each-ref")
            code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    >       assert code == 0 and out["batch"] and out["question"], out
    E       AssertionError: {'refusals': ["pr-check: base branch is unmet: main is behind origin's: run `sdlc.py pull-base`, or `git pull --ff-only` on main"]}
    E       assert (1 == 0)

    tests/test_land_pr.py:409: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land_pr.py::test_a_base_only_behind_is_pulled_and_the_train_begins
    FAILED tests/test_land_pr.py::test_a_base_the_pull_leaves_is_refused_with_its_why[dirty main]
    FAILED tests/test_land_pr.py::test_a_pull_that_cant_run_refuses_nothing_alone[current]
    FAILED tests/test_land_pr.py::test_a_base_the_pull_leaves_is_refused_with_its_why[diverged]
    FAILED tests/test_land_pr.py::test_a_pull_that_cant_run_refuses_nothing_alone[behind]
    FAILED tests/test_land_pr.py::test_land_check_lets_a_base_only_behind_through
    6 failed, 10 passed in 5.50s

### Call 34

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "683 or behind or pull or begin_pulls or local_begin or lets_a_base or unmet_prerequisite or local_train" -p no:randomly -n 4 2>&1 | tail -20
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    .................                                                        [100%]
    17 passed in 5.74s

### Call 35

Command:
    grep -n 'refusals = \[f"{n}: {why}: {ways.get(n)' -A2 plugins/factory/scripts/train.py
Exit: 0
Output:
    929:        refusals = [f"{n}: {why}: {ways.get(n) or _bring_up_way(n)}" for n, why in left.items()]
    930-        return factory.emit({"refusals": refusals}, 1)
    931-    # A far-behind change whose move `fresh` refused other than on a conflict is left out from

### Call 36

Command:
    grep -n '"pull"' tests/*.py | grep -v test_base_pull | head -20; sed -n 255,285p tests/test_train_lifecycle.py
Exit: 0
Output:
        """The base branch landing through pull requests (555), close's answers stood in for: `pr`
        proposes, `waits` finds the pull request open, `merged` finds it merged and finishes it, the
        base's line then holding its `Close` commit."""
        patched.setattr(factory.landing, "through_pr", lambda root: True)
        patched.setattr(factory.landing, "pr_refusals", lambda root: [])
        stand = {"pr": None, "waits": "proposed", "merged": "merged"}[way]
        pr = {k: v for k, v in ENTRY["proposed"]["proposed"].items() if k != "commits"}

        def close(args: list[str], cwd: Path, **more) -> tuple[int, dict, str]:
            if "--check" in args:
                return 0, {"land": "pr", "state": stand, "asks": False, "refusals": [], "pr": pr}, ""
            if stand is None:
                return 0, {"state": "proposed", "pr": pr, "done": ["pull request"]}, ""
            tree = _git(root, "rev-parse", "main^{tree}")
            # As close writes it (580 R10): the train finds it by its trailer, not its subject alone.
            commits = ENTRY["proposed"]["proposed"]["commits"]
            body = f"Close {MINE}\n\nSdlc-LandedVia: way=pr commits={commits}"
            made = _git(root, "commit-tree", tree, "-p", "main", "-m", body)
            _git(root, "update-ref", "refs/heads/main", made)
            return 0, {"state": "merged", "done": ["merge"]}, ""

### Call 37

Command:
    python3 - <<'EOF'
    p='tests/test_train_lifecycle.py'
    s=open(p).read()
    s=s.replace('patched.setattr(factory.landing, "pr_refusals", lambda root: [])','patched.setattr(factory.landing, "pr_refusals", lambda root, **_: [])')
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train_lifecycle.py tests/test_land_pr.py tests/test_base_pull.py -n 8 --dist worksteal 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...

    ........................................................................ [ 62%]
    ............................................                             [100%]
    116 passed in 23.40s

### Call 38

Command:
    sed -n 842,868p plugins/factory/scripts/train.py
Exit: 0
Output:
        if why := factory.by_refusal(main, by):
            return factory.emit({"refusals": [why]}, 1)
        state, records = factory.read_train(main), factory.run_records
        at = records.train_state(state, train_running(main))
        if at not in records.TRAIN_LIFECYCLE["begins"]:
            live = ", ".join(train_live(state)) or "nothing left"
            why = (f"a train is under way ({live}): run train to resume it, or train --stop to put "
                   "its changes back")  # fmt: skip
            return factory.emit({"refusals": [why]}, 1)
        if by not in factory.BY_VALUES:
            return factory.emit({"refusals": ["train --begin needs --by auto|person|autopilot"]}, 1)
        # Where the base branch lands through pull requests, the base pulled (683), then what it
        # needs first (555 R2); the tip below is read after the pull, so it is never a move.
        pull = _begin_pull(main) if factory.landing.through_pr(main) else None
        pulls = [pull] if pull and (pull.get("state") == "pulled" or pull.get("why")) else []
        if refused := factory.landing.pr_refusals(main, pull=pull):
            return factory.emit({"refusals": refused, "pull": pulls}, 1)
        base = factory._base(main)
        if base is None:
            return factory.emit(

### Call 39

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "begin_pulls_nothing or pull_leaves or lets_a_base" -p no:randomly -n 4 2>&1 | grep -E "^E  +(assert|Assert)|FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert '6323a8a0ea3e...cb456f68f0a52' == '07ef5c37ce4d...34e722461fbdf'
    E       AssertionError: {'refusals': ['pr-check: base branch is unmet: main has commits origin lacks (ad0eced mine, unpushed): push them with ...r set them aside on a branch'], 'pull': [{'change': None, 'remote': 'origin', 'branch': 'main',
    E       assert ('have diverged' in 'pr-check: base branch is unmet: main has commits origin lacks (ad0eced mine, unpushed): push them with /sdlc:publish, or set them aside on a branch')
    E       AssertionError: {'refusals': ["pr-check: base branch is unmet: main is behind origin's: run `sdlc.py pull-base`, or `git pull --ff-only` on main"], 'pull': [{'change': None, 'remote': 'origin', 'branch': 'main', 'state': 'left', ...
    E       assert ('uncommitted changes' in "pr-check: base branch is unmet: main is behind origin's: run `sdlc.py pull-base`, or `git pull --ff-only` on main")
    E       AssertionError: assert '6323a8a0ea3e...cb456f68f0a52' == '07ef5c37ce4d...34e722461fbdf'
    E       AssertionError: 001-aa — aa
    E           Review: behaviour at landing only after a resolved conflict or a red gate (a full-depth behaviour review passed round 1)
    E       assert (0 == 1)
    FAILED tests/test_land_pr.py::test_begin_pulls_nothing_while_a_train_is_live_or_by_is_refused[None]
    FAILED tests/test_land_pr.py::test_a_base_the_pull_leaves_is_refused_with_its_why[diverged]
    FAILED tests/test_land_pr.py::test_a_base_the_pull_leaves_is_refused_with_its_why[dirty main]
    FAILED tests/test_land_pr.py::test_begin_pulls_nothing_while_a_train_is_live_or_by_is_refused[person]
    FAILED tests/test_land_pr.py::test_land_check_lets_a_base_only_behind_through
    5 failed in 1.92s

### Call 40

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "local_begin or current_base_adds" -p no:randomly -n 2 2>&1 | grep -E "^E  +(assert|Assert)|FAILED|passed|failed" | head -10
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [['pull-base']]
    E       assert not [['pull-base']]
    E       AssertionError: {'state': 'begun', 'order': ['001-aa'], 'by': 'person', 'base': 'main', ...}
    E       assert (0 == 0 and not [{'change': None, 'remote': 'origin', 'branch': 'main', 'state': 'current', ...}])
    FAILED tests/test_land_pr.py::test_a_local_begin_runs_no_pull - AssertionErro...
    FAILED tests/test_land_pr.py::test_a_current_base_adds_no_pull_entry - Assert...
    2 failed in 0.87s

### Call 41

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "only_behind_is_pulled" -p no:randomly 2>&1 | grep -E "^E  +(assert|Assert)|FAILED|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'refusals': ["pr-check: base branch is unmet: main is behind origin's: run `sdlc.py pull-base`, or `git pull --ff-only` on main"], 'pull': []}
    E       assert (1 == 0)
    FAILED tests/test_land_pr.py::test_a_base_only_behind_is_pulled_and_the_train_begins
    1 failed, 37 deselected in 2.74s

### Call 42

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "cant_run or lets_a_base" -p no:randomly -n 3 2>&1 | grep -E "^E  +(assert|Assert)|FAILED|passed|failed" | head -10
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'refusals': ['x'], 'pull': [{'change': None, 'state': 'left', 'why': "sdlc.py pull-base couldn't be read: boom: couldn't run", 'line': "  left     the base: sdlc.py pull-base couldn't be read: boom: couldn't run"}]}
    E       assert 1 == 0
    E       AssertionError: {'refusals': ["pr-check: base branch is unmet: main is behind origin's: run `sdlc.py pull-base`, or `git pull --ff-only` on main"]}
    E       assert (1 == 0)
    FAILED tests/test_land_pr.py::test_a_pull_that_cant_run_refuses_nothing_alone[current]
    FAILED tests/test_land_pr.py::test_land_check_lets_a_base_only_behind_through
    2 failed, 1 passed in 0.77s

### Call 43

Command:
    uv run --group dev pytest -q tests/test_land_pr.py tests/test_train_lifecycle.py -n 8 --dist worksteal 2>&1 | tail -2; grep -n "_behind_theirs\|land_batch\|def _host\|def _repo\|land = \"pr\"\|def test_.*land" tests/test_autopilot.py | head -30
Exit: 0
Stages: 0 0
Output:
    561:def test_land_batch_stops_the_train_when_an_eject_is_refused(tmp_path, monkeypatch) -> None:
    576:    got = ap.land_batch(tmp_path, state, [broke, fine])
    585:def test_land_batch_skips_a_current_pass(tmp_path, monkeypatch) -> None:
    596:    got = ap.land_batch(tmp_path, state, [passed, plain])
    626:    got = ap.land_batch(tmp_path, state, names)
    1279:    assert state["config"]["land_batch"] == 5, "land.batch fixed at --begin"
    1462:def _repo(tmp_path: Path, toml: str = ENABLED) -> Path:
    2016:def test_landing_waits_for_a_nearly_ready_change() -> None:
    2030:def test_landing_does_not_wait_past_the_wait() -> None:
    2199:def test_a_reviewer_s_default_a_later_build_made_lands(tmp_path, capsys, monkeypatch) -> None:
    2328:def test_held_change_and_its_dependents_never_land(tmp_path, capsys, monkeypatch, cause) -> None:
    2552:def test_a_spent_budget_starts_nothing_and_lands_nothing_more(
    3071:def test_autopilot_run_lands_a_seed_through_real_subprocesses(tmp_path, monkeypatch) -> None:
    3903:def test_a_run_never_lands_the_code_it_runs(tmp_path, capsys, monkeypatch) -> None:
    3982:def test_preview_names_the_code_the_run_never_lands(
    4189:def test_autopilot_lands_shown_notes_as_its_own(tmp_path) -> None:
    4311:def test_land_batch_reads_a_deploy_stop(tmp_path, monkeypatch) -> None:
    4329:    got = ap.land_batch(tmp_path, state, [name])
    4338:    assert ap.land_batch(tmp_path, state, [name])["deploy_stop"] == (
    4343:    assert ap.land_batch(tmp_path, state, [name])["deploy_stop"] == (

### Call 44

Command:
    sed -n 340,380p tests/test_autopilot.py; sed -n 480,500p tests/test_autopilot.py; grep -n "def test_autopilot_builds_on_while_a_proposal_waits" -A65 tests/test_land_pr.py | head -70; grep -n "^def run_step" -A30 plugins/factory/scripts/autopilot.py | head -40
Exit: 0
Stages: 0 0
Output:
    849-    except ValueError:
    850-        data = None
    851-    out = data if isinstance(data, dict) else None
    852-    return {"argv": list(argv), "code": done.returncode, "out": out,
    853-            "said": (done.stderr or done.stdout or "")[-500:]}  # fmt: skip
    854-
    855-
    856-def commands(step: str, **fill: object) -> list[list[str]]:
    857-    """`AUTOPILOT_STEPS[step]` filled, one argv a template; a `{role}` template once a role."""
    858-    out = []
    859-    for template in AUTOPILOT_STEPS[step]:
    860-        roles = fill.get("roles") or [] if "{role}" in template else [None]
    861-        for role in roles:
    862-            out.append([str(part).format(**fill, role=role) for part in template])
    863-    return out
    864-
    865-
    866-def _failed(result: dict) -> str | None:
    867-    """Why a step's command failed, or None: a gate or a check that ran red is the next reading's
    868-    to read, as the train's loop reads them."""

### Call 45

Command:
    grep -n "^from test_\|^import test_" tests/*.py | head; sed -n 1,60p tests/test_autopilot.py | grep -n "import\|^factory\|^ap\b\|^ap =" ; grep -n "def as_the_person\|def gh\b\|def gh(" -A12 tests/conftest.py | head -40
Exit: 0
Stages: 0 0
Output:
    370-
    371-def _factory_scripts() -> list[ModuleType]:
    372-    """Every copy of `factory.py` the test modules loaded by path: those with a
    373-    `COMMAND_SLOTS_FROM`, found as `_scripts_that_read_memory()` finds them."""
    374-    return [s for s in _scripts_that_read_memory() if hasattr(s, "COMMAND_SLOTS_FROM")]
    375-
    --
    465:def gh(tmp_path: Path, monkeypatch, request):
    466-    """The fake gh on PATH, answered in this process behind `Tracker._gh` on every loaded copy of
    467-    `sdlc.py` unless the test is marked `real_gh` (669); returns a reader for its state. Its
    468-    teardown fails a test whose in-process call refused to wait (`fake_gh.check_refusals()`)."""
    469-    bin_dir = tmp_path / "bin"
    470-    bin_dir.mkdir()
    471-    (bin_dir / "gh").write_text(FAKE_GH, encoding="utf-8", newline="\n")
    472-    (bin_dir / "gh").chmod(0o755)
    473-    state = tmp_path / "gh.json"
    474-    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    475-    monkeypatch.setenv("FAKE_GH_STATE", str(state))
    476-    monkeypatch.delenv("FAKE_GH_FAIL", raising=False)
    477-    monkeypatch.delenv("FAKE_GH_FAIL_FLAG", raising=False)

### Call 46

Command:
    grep -n "^def train_ran" -A40 plugins/factory/scripts/autopilot.py | head -50; grep -n "def cmd_train" -A8 plugins/factory/scripts/train.py | head -12
Exit: 0
Stages: 0 0
Output:
    1643-                                    f"stopped: {left['way_on']} finishes it")  # fmt: skip
    1644-        for name in batch:
    1645-            if name not in landed and name not in held:
    1646-                held[name] = f"the train stopped at {stopped.get('next')}: {stopped.get('reason')}"
    1647-    got = {"held": held, "landed": landed, "results": results, "kinds": kinds,
    1648-           "stacked": len(batch) > 1, "proposed": proposed,
    1649-           "cancelled": (stopped or {}).get("next") == "cancel"}  # fmt: skip
    1650-    # A landed change's deploy that stopped (448 R14, 488 R14) ends the run: `sdlc.py close`
    1651-    # refuses every later close until the person says `deployed`, so no train after it could land.
    1652-    if stopped and (why := deploy_stop(run_out.get("deploys") or [], landed)):
    1653-        got["deploy_stop"] = why
    748:def cmd_train(
    749-    root: Path,
    750-    begin: list[str] | None = None,
    751-    by: str | None = None,
    752-    eject: str | None = None,
    753-    stop: bool = False,
    754-    run: bool = False,
    755-    cancel: bool = False,
    756-    impacts: list[str] | None = None,

### Call 47

Command:
    cat >> tests/test_autopilot.py <<'EOF'


    # ---------------------------------------------------------------- 683 R11: a base only behind


    def test_an_autopilot_landing_pulls_a_base_only_behind(
        tmp_path, gh, monkeypatch, capsys, as_the_person
    ) -> None:
        """683 R11: under `land = "pr"`, with the local base only behind the remote's, `land_batch()`
        runs its real `land-check` and `train --begin --by autopilot`, which pulls the base and begins
        rather than holding the batch; the loop after begin is stood in for."""
        import test_land_pr as lp

        fac = lp.factory
        monkeypatch.setenv("FAKE_GH_REMOTE", str(lp._bare(tmp_path)))
        in_process.in_process(monkeypatch, fac, lp.sdlc)
        root = lp._repo(tmp_path)
        tree = lp._ready(root, "aa")
        lp._behind_theirs(root, None)
        theirs = lp._git(lp._bare(tmp_path), "rev-parse", "main")
        monkeypatch.setattr(fac, "by_refusal", lambda root, by: None)
        ran: list[list[str]] = []

        def step(main, argv, cwd):
            ran.append(list(argv))
            if argv[0] == "land-check":
                code, out = lp._run(capsys, fac.landing.cmd_land_check, cwd, argv[1:])
            elif argv[:2] == ["train", "--begin"]:
                ids = argv[2 : argv.index("--by")]
                code, out = lp._run(capsys, fac.train.cmd_train, cwd, begin=ids, by="autopilot")
            else:
                code, out = 0, {"landed": [tree.name]}
            return {"argv": list(argv), "code": code, "out": out, "said": ""}

        monkeypatch.setattr(fac.autopilot, "run_step", step)
        state = {"changes": {tree.name: {"worktree": str(tree)}}}
        got = fac.autopilot.land_batch(root, state, [tree.name])
        assert not got["held"], (got["held"], ran)
        assert ["train", "--begin", "001", "--by", "autopilot"] in ran, ran
        assert lp._git(root, "rev-parse", "main") == theirs
        assert fac.read_train(root)["base_tip"] == theirs
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "pulls_a_base_only_behind" -p no:randomly 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed, 195 deselected in 1.70s

### Call 48

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "pulls_a_base_only_behind" -p no:randomly 2>&1 | grep -E "^E  +(assert|Assert)|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ({'001-aa': "train --begin: pr-check: base branch is unmet: main is behind origin's: run `sdlc.py pull-base`, or `git pull --ff-only` on main"}, [['land-check', '001'], ['train', '--begin', '001', '--by', 'autopilot'
    E       assert not {'001-aa': "train --begin: pr-check: base branch is unmet: main is behind origin's: run `sdlc.py pull-base`, or `git pull --ff-only` on main"}
    1 failed, 195 deselected in 1.15s

### Call 49

Command:
    uv run --group dev pytest -q tests/test_autopilot.py tests/test_land_pr.py -k "pulls_a_base_only_behind or 683 or behind or pull" -p no:randomly -n 4 2>&1 | tail -1; grep -n "survey" tests/test_retro.py | grep "def test\|_parser\|cmd_survey" | head; grep -n "argument-hint" skills/survey/SKILL.md
Exit: 0
Output:
    15 passed in 7.33s
    9982:def test_survey_reads_the_last_committed_report_and_its_age(tmp_path: Path) -> None:
    9999:def test_survey_ranks_test_files_by_the_reports_seconds(tmp_path: Path) -> None:
    10018:def test_survey_falls_back_to_drifted_tests_with_cost_unmeasured(tmp_path: Path) -> None:
    10034:def test_survey_ranks_code_units_only_by_a_named_unit(tmp_path: Path) -> None:
    10064:def test_survey_keeps_rows_naming_no_unit_apart(tmp_path: Path) -> None:
    10078:def test_survey_lists_a_gone_unit_as_unread(tmp_path: Path) -> None:
    10091:def test_survey_narrows_by_paths_and_counts_its_runs(tmp_path: Path) -> None:
    10111:def test_survey_words_its_question_and_preview(tmp_path: Path) -> None:
    10136:def test_survey_with_nothing_to_read_asks_nothing(tmp_path: Path) -> None:
    10148:def test_survey_refuses_a_config_that_wont_parse(tmp_path: Path, capsys) -> None:
    4:argument-hint: "[--unit <unit>] [--tests N] [--code N] [--paths <path>…]"

### Call 50

Command:
    sed -n 10091,10111p tests/test_retro.py; sed -n 1,60p tests/test_retro.py | grep -n "^sdlc\|^retro\|import"
Exit: 0
Stages: 0 0
Output:
        assert (out["tests"], out["harness"], out["runs"]) == ([], False, 2)


    def test_survey_words_its_question_and_preview(tmp_path: Path) -> None:
    9:from __future__ import annotations
    11:import contextlib
    12:import importlib.util
    13:import json
    14:import os
    15:import re
    16:import shutil
    17:import subprocess
    18:import sys
    19:from collections import Counter
    20:from datetime import date
    21:from pathlib import Path
    23:import pytest
    29:    spec = importlib.util.spec_from_file_location("sdlc_retro", ROOT / "scripts" / "sdlc.py")
    30:    mod = importlib.util.module_from_spec(spec)
    35:sdlc = _load()

### Call 51

Command:
    python3 - <<'EOF'
    p='tests/test_retro.py'
    s=open(p).read()
    anchor='''def test_survey_words_its_question_and_preview(tmp_path: Path) -> None:'''
    new='''def test_survey_takes_bare_paths_as_paths(tmp_path: Path, monkeypatch) -> None:
        """683 R13 (nit 2026-12-30-12): `survey <path>…` gives what `survey --paths <path>…` does,
        and bare paths beside `--paths` are joined to them."""
        seen: list = []
        monkeypatch.setattr(sdlc.retro, "cmd_survey", lambda root, *a: seen.append(a) or 0)

        def ran(*argv: str) -> tuple:
            args = sdlc._parser("", True).parse_args(["survey", *argv])
            assert sdlc.COMMANDS["survey"].run(tmp_path, tmp_path, args) == 0
            return seen.pop()

        bare, flagged = ran("tests/test_train.py"), ran("--paths", "tests/test_train.py")
        assert bare == flagged and bare[-1] == ["tests/test_train.py"], (bare, flagged)
        assert ran("lib/", "--paths", "tests/")[-1] == ["tests/", "lib/"]
        assert ran()[-1] is None


    '''
    assert anchor in s
    s=s.replace(anchor,new+anchor,1)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "bare_paths" -p no:randomly 2>&1 | grep -E "error|^E |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
        self.error(msg)
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/argparse.py:2650: in error
        self.exit(2, _('%(prog)s: error: %(message)s\n') % args)
    self = ArgumentParser(prog='pytest', usage=None, description='', formatter_class=<class 'argparse.HelpFormatter'>, conflict_handler='error', add_help=True)
    message = 'pytest: error: unrecognized arguments: tests/test_train.py\n'

### Call 52

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    old='''    arg("--paths", nargs="+", metavar="PATH", help="only what is under these, as [review] lists"),
    )
    def cli_survey(root: Path, home: Path, args) -> int:
        return retro.cmd_survey(root, args.tests, args.code, args.unit, args.paths)'''
    new='''    arg("--paths", nargs="+", metavar="PATH", help="only what is under these, as [review] lists"),
        arg("path", nargs="*", help="as --paths, joined to any it names"),
    )
    def cli_survey(root: Path, home: Path, args) -> int:
        paths = [*(args.paths or []), *args.path] or None
        return retro.cmd_survey(root, args.tests, args.code, args.unit, paths)'''
    assert old in s
    s=s.replace(old,new,1)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "bare_paths or survey" -p no:randomly 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .............                                                            [100%]
    13 passed, 473 deselected in 3.73s

### Call 53

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "bare_paths" -p no:randomly 2>&1 | grep -E "^E  +(assert|Assert)|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ((3, 3, None, None), (3, 3, None, ['tests/test_train.py']))
    E       assert ((3, 3, None, None) == (3, 3, None, ...st_train.py'])
    1 failed, 485 deselected in 0.48s

### Call 54

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "bare_paths" -p no:randomly 2>&1 | tail -1; sed -n 1,12p skills/survey/SKILL.md; grep -n "survey" skills/survey/SKILL.md | grep -n "paths\|\$ARGUMENTS\|Bash(" | head
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 485 deselected in 0.23s
    ---
    name: survey
    description: Survey the costliest tests and the code they pay for — from the last committed retrospective report and git, Explore agents read the test files, the test harness and the code units you rank by, a second one tries to refute each
    argument-hint: "[--unit <unit>] [--tests N] [--code N] [--paths <path>…]"
    allowed-tools:
      - AskUserQuestion
      - Read
      - Write
      - Agent(Explore)
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py survey *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py survey-report *)'
    2:11:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py survey *)'
    3:12:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py survey-report *)'
    8:60:`change the scope`: ask which paths, counts or unit, run `survey` with them, and ask again.

### Call 55

Command:
    git grep -n "survey.*--paths\|--paths <path>" -- docs README.md skills plugins AGENTS.md | head; grep -n "Starting from the remote's base\|### A factory landing\|## A factory landing" docs/REFERENCE.md
Exit: 0
Output:
    docs/REFERENCE.md:3395:`--paths <path>…` keeps the test files and units under those paths, matched as `[review]` lists
    skills/survey/SKILL.md:4:argument-hint: "[--unit <unit>] [--tests N] [--code N] [--paths <path>…] [<path>…]"
    337:**Starting from the remote's base.** Before `new --worktree` branches a change, and before `base`

### Call 56

Command:
    sed -n 3390,3398p docs/REFERENCE.md; sed -n 330,365p docs/REFERENCE.md; grep -n "factory landing\|land = \"pr\"\|train --begin" docs/REFERENCE.md | head -30
Exit: 0
Stages: 0 0
Output:
    492:**A factory landing.** With the factory installed, `/sdlc-factory:land` and autopilot land through
    494:`land-check` and `train --begin` run `sdlc.py pr-check` first and refuse while a prerequisite isn't
    519:Each change closes the way close decides, so the change that sets `land = "pr"` lands locally and
    592:Setup's own commit then sets `land = "pr"`, landing here as every commit before the switch did, and
    598:  to merge, so a batch takes as many merges on GitHub as it has changes (*A factory landing*,
    853:round's gate already passed runs nothing. A factory landing's gate runs
    864:`round_check` and `land_rest`, passed on its tree as it lands. Every factory landing gate, a
    870:`commands.bisect_check`, when you set it beside `check`, narrows a factory landing train's
    914:gate, run when a changed path matches `build_when`. A factory landing reuses its own earlier green
    1653:train's gate, and a factory landing in flight on its change's line. A shipped change with a pull
    1676:branch pushed since shows after a `git fetch`. Where `[git] land = "pr"`, a branch whose pull request
    1741:decision, a default or a look; `landing stopped at <step>` for a factory landing that stopped
    1834:`refs/sdlc/end/<branch>`; a factory landing whose agent is resolving the conflict says so, its
    1901:`/sdlc:close` after; a change `train --begin` left out, whose branch is behind, names instead the
    2242:- **With `[git] land = "pr"`, close refuses a branch pushed by hand and never proposed,** wherever it
    2535:unit's release (with `[git] land = "pr"`, landed work may follow it too: *Through a pull request*,
    2565:**Through a pull request: `[git] land = "pr"`.** Where changes land that way, so does a release, and
    3101:failed attempt (`red`), and `rate`. `landing` is over the factory changes a factory landing made
    3428:may be behind the base branch before `land-check` signals it and `train --begin` brings it up to
    3629:person's review; a factory landing writes no `Sdlc-Findings` at all. A

### Call 57

Command:
    sed -n 490,505p docs/REFERENCE.md; sed -n 260,272p plugins/factory/README.md; grep -n "fresh.*pull\|pull.*fresh" plugins/factory/README.md | head; sed -n 1,45p plugins/factory/skills/land/pr.md
Exit: 0
Output:
    - **`close`**: `land <NNN> --close`, as `SKILL.md` says, up to the close: the change's own commits
      rebased past the ones before it and its records amended in. Then it runs `sdlc.py pr-check`
      again, `sdlc.py close <NNN> --check`, and `sdlc.py close <NNN>`, which pushes the change's own
      branch with its `Close` commit and opens its pull request. Nothing is merged, and the base branch
      is never pushed. A remote base that moved since the gate stops it, with `git pull --ff-only` as
      the way on; the next run restacks and gates again, as for any move. A close that would ask about
      another deploy or cleanup than the yes named, or about a teammate's commits to fold, stops it for
      `/sdlc:close <NNN>`, which asks.
    - **`wait`**: `land <NNN> --close` again, for the change waiting on its pull request. It reads the
      pull request once through `close --check` and writes nothing in the change's worktree. Once
      GitHub has merged it, `sdlc.py close <NNN>` finishes it (the base branch fast-forwarded to the
      remote's, archived, worktree and branch removed, deploy and cleanup run), and the next change is
      proposed. The loop reads it every 60 seconds for up to an hour, then stops at `wait` with exit 0
      (`resume.md` says how to report it).

    ## The loop's exit

    Its JSON also has `proposed`: each change waiting on its pull request, with its `number` and `url`.
    Report each as waiting on GitHub, with its link, and that `/sdlc-factory:land` again finishes it

### Call 58

Command:
    grep -n "pull" plugins/factory/README.md | head -20; grep -n "pull" plugins/factory/skills/land/SKILL.md | head -20
Exit: 0
Stages: 0 0
Output:
    260:  `.sdlc/config.toml` says `[git] land = "pr"` (REFERENCE.md, *Landing through a pull request*),
    264:  time, in order, each through `sdlc.py close`'s own pull request into the base branch. Each one
    267:  `git pull --ff-only`, and the next run restacks and gates again, as for any move. A proposed
    268:  change makes the train's next step `wait`. The loop reads its pull request through `close
    273:  counted against `[land] moves`. A pull request closed unmerged stops the train with close's two
    278:  never merges, approves or reviews a pull request, and the base branch is never pushed. When the
    633:  seconds (a command that never started, an instant failure) adds none, so it can't pull its
    1862:subject, or through its pull request where `[git] land` is `"pr"`: the base branch's file is the
    1902:Where the base branch lands through pull requests, its question says it proposes the rest as pull
    1904:with its pull request, the run builds on, reads the train again at most once in `MERGE_EVERY` and
    1906:names each proposed change with its pull request and `/sdlc-factory:land` as the way on.
    2077:`resolve`, which first pull the local base from the remote's, 681: the factory makes no network
    243:`/sdlc-factory:land <NNN>`): say each in a line, with why. Its `pull` lists each bring-up's
    244:pull of the base from the remote's that moved it or couldn't: say each in a line, its `why` with it;
    245:the train begins on the base as pulled.

### Call 59

Command:
    sed -n 2070,2082p plugins/factory/README.md; sed -n 225,250p plugins/factory/skills/land/SKILL.md; sed -n 130,140p AGENTS.md
Exit: 0
Output:
    skills' cases gave a result the question never showed among them, its way on
    `/sdlc-factory:land <NNN>`): say each in a line, with why. Its `pull` lists each bring-up's
    pull of the base from the remote's that moved it or couldn't: say each in a line, its `why` with it;
    the train begins on the base as pulled.

    Its `accept` names each change whose acceptance checks are still to run before its commit, read on
    its tree as it now stands, after the bring-up: for each, in order, its acceptance checks through
    `sdlc.py accept`, the attempt recorded in `.sdlc/work/NNN-slug/build/land-accept.md`:
    `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py accept <NNN>`. A change it

    **Writes before a WAIT.** Eleven, each a named exception to confirm-before-writing whose docstring
    says why it decides nothing the yes hasn't seen: ship's `base` and `resolve`, which move only the
    change's own branch and print the undo (`cmd_base()`, `cmd_resolve()`), and the factory's `fresh`,
    those two before a run (`cmd_fresh()`); the pull of the local base branch that `new --worktree`,
    `base` and `resolve`'s start make first, only forward, only to what the remote already holds,
    only from a clean main checkout that has it out, by `merge --ff-only` under the main lock
    (`closing.pull_base()`); ship's `findings.md`, which decides nothing;
    `/sdlc:bug`'s `UPSTREAM_INPUT` (`scripts/upstream.py`); `/sdlc:review-pr`'s workspace,
    `REVIEW_DIR` (`scripts/pull_review.py`); the factory's seed path,
    `/sdlc-factory:build <register id> …`, whose drafts wait in `.sdlc/reports/seeds/<lead>/` until

### Call 60

Command:
    python3 - <<'EOF'
    import re
    def rep(p, old, new):
        s=open(p).read()
        assert s.count(old)==1, (p, old[:60], s.count(old))
        s=s.replace(old,new)
        open(p,'w',newline='\n').write(s)

    rep('AGENTS.md',
    """those two before a run (`cmd_fresh()`); the pull of the local base branch that `new --worktree`,
    `base` and `resolve`'s start make first, only forward,""",
    """those two before a run (`cmd_fresh()`); the pull of the local base branch that `new --worktree`,
    `base` and `resolve`'s start make first, and `pull-base` alone, which a factory train's begin runs
    after the landing's yes under `land = "pr"` (683), only forward,""")

    rep('docs/REFERENCE.md',
    """teammate's landing left it. The factory gets the pull through these commands (`fresh`,
    `open-seed` and a train's bring-up report it), and makes no network call of its own.""",
    """teammate's landing left it. `sdlc.py pull-base` makes the same pull alone, from any checkout,
    and prints `{pull, line}`, the report and `new`'s line for it; it exits 0 whatever the pull did,
    and 1 only when there is no base branch. The factory gets the pull through these commands
    (`fresh`, `open-seed` and a train's bring-up report it, and a train's begin runs `pull-base` where
    the base lands through pull requests), and makes no network call of its own.""")

    rep('docs/REFERENCE.md',
    """`land-check` and `train --begin` run `sdlc.py pr-check` first and refuse while a prerequisite isn't
    `met`. The train commits,""",
    """`land-check` and `train --begin` run `sdlc.py pr-check` first and refuse while a prerequisite isn't
    `met`, but for a local base branch only behind the remote's: `land-check` lets that through, its
    question saying `train --begin` pulls it first, and `train --begin` runs `sdlc.py pull-base`
    before pr-check, so the train begins on the pulled tip and the pull is never a counted move. A
    base the pull leaves as it is (ahead, diverged, a dirty main checkout) is refused by pr-check, the
    pull's why beside it. The train commits,""")

    rep('plugins/factory/README.md',
    """  `land-check` and `train --begin` first run `sdlc.py pr-check` and refuse while a prerequisite
      isn't `met`, naming it and its way on.""",
    """  `land-check` and `train --begin` first run `sdlc.py pr-check` and refuse while a prerequisite
      isn't `met`, naming it and its way on, but for a local base only behind the remote's:
      `land-check` lets it through and says so, and `train --begin` pulls it first through
      `sdlc.py pull-base` (683), then runs pr-check, whose refusal of a base the pull left carries the
      pull's line.""")

    rep('plugins/factory/README.md',
    """`resolve`, which first pull the local base from the remote's, 681: the factory makes no network
    call of its own);""",
    """`resolve`, which first pull the local base from the remote's, 681, as `sdlc`'s `pull-base` does
    alone at a train's begin under `land = "pr"`, 683: the factory makes no network call of its own);""")

    rep('plugins/factory/skills/land/pr.md',
    """`land-check` runs `sdlc.py pr-check` first, and answers only `refusals` while any prerequisite
    isn't `met`: each names the prerequisite and pr-check's way on (rebase merging turned on, the local
    base branch brought to the remote's with `git pull --ff-only`, `gh` signed in). Say each, and stop.
    `train --begin` refuses the same way.""",
    """`land-check` runs `sdlc.py pr-check` first, and answers only `refusals` while any prerequisite
    isn't `met`: each names the prerequisite and pr-check's way on (rebase merging turned on, `gh`
    signed in). Say each, and stop. A local base branch only behind the remote's is no refusal: the
    question goes on, its preview saying `train --begin` pulls the base first. `train --begin` runs
    `sdlc.py pull-base`, then pr-check, and refuses the same way on what is still unmet; a base the
    pull left as it is (ahead, diverged, a dirty main checkout) is refused with the pull's line beside
    it.""")

    rep('plugins/factory/skills/land/SKILL.md',
    """`/sdlc-factory:land <NNN>`): say each in a line, with why. Its `pull` lists each bring-up's
    pull of the base from the remote's that moved it or couldn't: say each in a line, its `why` with it;
    the train begins on the base as pulled.""",
    """`/sdlc-factory:land <NNN>`): say each in a line, with why. Its `pull` lists each pull of the base
    from the remote's that moved it or couldn't, begin's own first (`change` null, where the base lands
    through pull requests), then each bring-up's: say each `line` as it is given, its `why` with it;
    the train begins on the base as pulled. A refusal carries `pull` too: say its lines after the
    refusals.""")
    EOF
    git diff --stat
Exit: 0
Output:
     AGENTS.md                            |   3 +-
     docs/REFERENCE.md                    |  13 ++-
     plugins/factory/README.md            |   9 ++-
     plugins/factory/scripts/landing.py   |  52 +++++++++---
     plugins/factory/scripts/train.py     |  27 +++++--
     plugins/factory/skills/land/SKILL.md |   8 +-
     plugins/factory/skills/land/pr.md    |   9 ++-
     scripts/closing.py                   |   8 +-
     scripts/sdlc.py                      |  32 +++++++-
     skills/survey/SKILL.md               |   2 +-
     tests/test_autopilot.py              |  41 ++++++++++
     tests/test_base_pull.py              |  89 +++++++++++++++++++++
     tests/test_land_pr.py                | 151 ++++++++++++++++++++++++++++++++++-
     tests/test_pull_request.py           |  36 +++++++++
     tests/test_retro.py                  |  17 ++++
     tests/test_train_lifecycle.py        |   2 +-
     16 files changed, 461 insertions(+), 38 deletions(-)

### Call 61

Command:
    sed -n 48,56p plugins/factory/scripts/landing.py; grep -n "begin" plugins/factory/scripts/train.py | sed -n 1,15p; grep -n "pr-check\|refusals" plugins/factory/skills/land/SKILL.md | head
Exit: 0
Stages: 0 0
Output:
    reads it once a step and finishes it with the same close once GitHub has merged it
    (`_pr_waiting()`, `finished()`). Once proposed, nothing here writes in its worktree or moves its
    4:(`cmd_train()`, its `--begin`, `--eject`, `--stop`, `--run` and `--cancel`) and `resolve`
    132:    earlier train's (`rounds_before`, from `train --begin`): a change brought up to date by hand
    417:    """A change's branch back at its pre-train commit (`_back_to()`: before `train --begin` moved
    750:    begin: list[str] | None = None,
    760:    """The landing train. `--begin <NNN…> --by auto|person` starts one over the named ready
    781:    before its commit (`landing.accept_due()`) as its fault, cause `refusal`, recorded as begin
    792:    `--begin`, `--eject` and `--stop` refuse and the plain reading says `running`, writing
    796:    return _train_command(root, begin, by, eject, stop, run, cancel, impacts, patch, aside)
    801:    begin: list[str] | None = None,
    819:        if begin or eject or stop or run or patch or aside:
    824:    if begin:
    825:        return _train_begin(main, cfg, begin, by, impacts)
    829:            return factory.emit({"refusals": ["no train is under way: run train --begin first"]}, 1)
    842:def _train_begin(
    853:    if at not in records.TRAIN_LIFECYCLE["begins"]:
    80:`refusals` is a stop too: say each; with `[git] land = "pr"`, read `pr.md` too. Otherwise it lists the changes `ready` would, in its order (a change after what it
    195:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when
    247:refusals.

### Call 62

Command:
    python3 - <<'EOF'
    def rep(p, old, new):
        s=open(p).read()
        assert s.count(old)==1, (p, old[:60], s.count(old))
        s=s.replace(old,new)
        open(p,'w',newline='\n').write(s)
    rep('plugins/factory/scripts/landing.py',
    """Where the base branch's committed `[git] land` is `"pr"` (`through_pr()`, 555), `land-check` and
    `train --begin` refuse first by `sdlc.py pr-check` (`pr_refusals()`), and""",
    """Where the base branch's committed `[git] land` is `"pr"` (`through_pr()`, 555), `land-check` and
    `train --begin` refuse first by `sdlc.py pr-check` (`pr_refusals()`), but for a base only behind,
    which land-check lets through and begin pulls first by `sdlc.py pull-base` (683), and""")
    rep('plugins/factory/scripts/landing.py',
    """    batch it asks about, and its preview names the second; refused in an agent's session and
        under autopilot (`asking_refusal()`, R7).""",
    """    batch it asks about, and its preview names the second; refused in an agent's session and
        under autopilot (`asking_refusal()`, R7). A base only behind the remote's refuses nothing
        here: `shown` opens with `BEHIND_SHOWN`, since `train --begin` pulls it first (683 R10).""")
    rep('docs/REFERENCE.md',
    """`--paths <path>…` keeps the test files and units under those paths, matched as `[review]` lists
    are.""",
    """`--paths <path>…` keeps the test files and units under those paths, matched as `[review]` lists
    are; a bare path is taken the same way, joined to any `--paths` names.""")
    EOF
    sed -n 755,795p plugins/factory/scripts/train.py
Exit: 0
Output:
        `stop` (`train --stop`, with its `reason`) or `done`. A patch round's steps (581) are
        `patch` (`train --patch <NNN>`, with `with` the change above when a pair opens, 614 R3), each
        running round's, the upper's of a pair under `with`, and `patch-aside` (`train --aside <NNN>`,
        614 R8).
        `--eject` takes, where the train names no fault, a change's acceptance checks still due
        before its commit (`landing.accept_due()`) as its fault, cause `refusal`, recorded as begin
        records a change it leaves out (635 R5).
        It puts the change at fault back at its pre-train commit, its records and the reason
        amended in (its kept resolution with them on a gate's fault, removed on any other, and an
        unmade fix a state from before 456 stored carried, `runs/land-fix-carried`, 400 R2, 456 R21),
        and the rest re-stack; `--stop` puts every change not landed back, each such fix carried the
        same way, and ends the train (R11). Each says, as `edits`, what became of the edits left
        uncommitted outside a change's folder: carried uncommitted onto its pre-train commit (their
        tree and paths), or None for none (634 R8).
        `--run` takes the steps itself until `done` or a stop (`_run_loop()`), holding the run lock;
        `--cancel` asks a running loop to stop after the step in flight. While a loop runs, `--run`,
        `--begin`, `--eject` and `--stop` refuse and the plain reading says `running`, writing
        nothing, but in the loop's own children (`TRAIN_RUN_ENV`). Each call keeps git's answers for
        itself alone (`factory.memo_call`, 310, 388 R1): each fact asked once, nothing kept past its
        return, and `--run`'s loop none at all (`factory.git_memo_off()`)."""

### Call 63

Command:
    uv run --quiet --script scripts/sdlc.py accept 683 2>&1 | tail -20
Exit: 0
Stages: 0 0
Output:
          "command": "grep -qF 'argument-hint: \"[--unit <unit>] [--tests N] [--code N] [--paths <path>…] [<path>…]\"' skills/survey/SKILL.md",
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "313696ed9b6a07e4e39388cdf0ee0cc05408e5c5",
      "problems": [],
      "warnings": [
        "checks.md: ## The docs name the train's pull: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>",
        "checks.md: ## Survey's hint shows a bare path: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"
      ]
    }

### Call 64

Command:
    python3 - <<'EOF'
    p='.sdlc/work/683-train-begin-syncs-the-base/checks.md'
    s=open(p).read()
    start=s.index('## The docs name the train')
    s=s[:start]+'''## The docs name the train's pull

    R12: each place that says what a factory landing does with a base only behind names the pull, and
    no claim is left that land-check or the train refuses it for a hand pull; only an edit of the docs
    could undo it.

    ```sh
    grep -F 'pull-base' docs/REFERENCE.md plugins/factory/README.md AGENTS.md plugins/factory/skills/land/SKILL.md plugins/factory/skills/land/pr.md
    grep -qzE 'sdlc\\.py[[:space:]]+pull-base`[[:space:]]+makes[[:space:]]+the[[:space:]]+same[[:space:]]+pull[[:space:]]+alone' docs/REFERENCE.md
    grep -qzE '`train[[:space:]]+--begin`[[:space:]]+runs[[:space:]]+`sdlc\\.py[[:space:]]+pull-base`[[:space:]]+before[[:space:]]+pr-check' docs/REFERENCE.md
    grep -qzE 'pulls[[:space:]]+it[[:space:]]+first[[:space:]]+through[[:space:]]+`sdlc\\.py[[:space:]]+pull-base`' plugins/factory/README.md
    grep -qzE 'alone[[:space:]]+at[[:space:]]+a[[:space:]]+train.s[[:space:]]+begin' plugins/factory/README.md
    grep -qzE '`pull-base`[[:space:]]+alone,[[:space:]]+which[[:space:]]+a[[:space:]]+factory[[:space:]]+train.s[[:space:]]+begin[[:space:]]+runs' AGENTS.md
    grep -qzE 'begin.s[[:space:]]+own[[:space:]]+first' plugins/factory/skills/land/SKILL.md
    grep -qzE 'A[[:space:]]+refusal[[:space:]]+carries[[:space:]]+`pull`[[:space:]]+too' plugins/factory/skills/land/SKILL.md
    grep -qzE 'only[[:space:]]+behind[[:space:]]+the[[:space:]]+remote.s[[:space:]]+is[[:space:]]+no[[:space:]]+refusal' plugins/factory/skills/land/pr.md
    grep -czE 'brought[[:space:]]+to[[:space:]]+the[[:space:]]+remote.s[[:space:]]+with' plugins/factory/skills/land/pr.md | grep -qx 0
    grep -czE 'met`\\.[[:space:]]+The[[:space:]]+train[[:space:]]+commits' docs/REFERENCE.md | grep -qx 0
    grep -czE 'way[[:space:]]+on\\.[[:space:]]+The[[:space:]]+question[[:space:]]+says[[:space:]]+the[[:space:]]+batch' plugins/factory/README.md | grep -qx 0
    ```

    ## Survey's hint shows a bare path

    R13: the survey skill's `argument-hint` shows a bare path beside `--paths`; only an edit of the
    skill's frontmatter could undo it.

    ```sh
    grep -F 'argument-hint:' skills/survey/SKILL.md | grep -qF '[--paths <path>…] [<path>…]'
    ```
    '''
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --quiet --script scripts/sdlc.py accept 683 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], d['warnings'], [ (c.get('name'), c['passed'], c['output'][-300:]) for c in d['checks']])"
Exit: 0
Stages: 0 0
Output:
    True ["checks.md: ## Survey's hint shows a bare path: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"] [("The do

### Call 65

Command:
    uv run --quiet --script scripts/sdlc.py accept 683 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], d['warnings'], [ (c.get('name'), c['passed']) for c in d['checks']])"; uv run --quiet --script scripts/sdlc.py checks 683 2>&1 | head -30
Exit: 0
Stages: 0 0
Output:
      "change": "683-train-begin-syncs-the-base",
      "path": "checks.md",
      "exists": true,
      "checks": [
        {
          "name": "The docs name the train's pull",
          "command": "grep -F 'pull-base' docs/REFERENCE.md plugins/factory/README.md AGENTS.md plugins/factory/skills/land/SKILL.md plugins/factory/skills/land/pr.md\ngrep -qzE 'sdlc\\.py[[:space:]]+pull-base`[[:space:]]+makes[[:space:]]+the[[
          "timeout": 300,
          "timeout_set": false
        },
        {
          "name": "Survey's hint shows a bare path",
          "command": "grep -qzE 'argument-hint:[[:space:]]+\"[^\"]*--paths[[:space:]]+<path>…\\][[:space:]]+\\[<path>…\\]\"' skills/survey/SKILL.md",
          "timeout": 300,
          "timeout_set": false
        }
      ],
      "problems": [],
      "warnings": []
    }

### Call 66

Command:
    uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests | tail -3; git grep -n "\"pr-check\"\|pr-check" docs/FEATURES.md docs/PROCESS.md | head -5
Exit: 0
Stages: 0 0
Output:
    E501 Line too long (109 > 100)
      --> plugins/factory/scripts/landing.py:53:101
       |
    51 | Where the base branch's committed `[git] land` is `"pr"` (`through_pr()`, 555), `land-check` and
    52 | `train --begin` refuse first by `sdlc.py pr-check` (`pr_refusals()`), but for a base only behind,
    53 | which land-check lets through and begin pulls first by `sdlc.py pull-base` (683), and `land --close` proposes
       |                                                                                                     ^^^^^^^^^
    54 | the train's next change through `sdlc.py close`, read with its `--check` first and run with
    55 | `--approved` only for the deploy and cleanup the yes named (`_pr_propose()`, `_approved()`), then
       |

    Found 1 error.
    docs/FEATURES.md:59:- **`proposed change`**: a shipped change waiting on its pull request, where `[git] land = "pr"`: `sdlc.py close` pushed its branch with its `Close` commit and opened the pull request, GitHub merges it by rebase under th
    docs/PROCESS.md:22:  setup["/sdlc:setup, once a repo<br/>calls: config, readiness, drift, update --installed, pr-check --setup, record, setup-commit, reset, vet, tune, next-entry, inbox-commit, register<br/>writes: .sdlc/config.toml, the pr

### Call 67

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old="""`train --begin` refuse first by `sdlc.py pr-check` (`pr_refusals()`), but for a base only behind,
    which land-check lets through and begin pulls first by `sdlc.py pull-base` (683), and `land --close` proposes
    the train's next change through `sdlc.py close`, read with its `--check` first and run with"""
    new="""`train --begin` refuse first by `sdlc.py pr-check` (`pr_refusals()`), but for a base only behind,
    which land-check lets through and begin pulls first by `sdlc.py pull-base` (683), and `land
    --close` proposes the train's next change through `sdlc.py close`, read with its `--check` first
    and run with"""
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    sed -n 50,58p plugins/factory/scripts/landing.py; uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests | tail -3; grep -n "survey\b\|\`base\`\|calls:.*base" docs/PROCESS.md | head -5
Exit: 0
Stages: 0 0
Output:
    Where the base branch's committed `[git] land` is `"pr"` (`through_pr()`, 555), `land-check` and
    `train --begin` refuse first by `sdlc.py pr-check` (`pr_refusals()`), but for a base only behind,
    which land-check lets through and begin pulls first by `sdlc.py pull-base` (683), and `land
    --close` proposes the train's next change through `sdlc.py close`, read with its `--check` first
    and run with
    `--approved` only for the deploy and cleanup the yes named (`_pr_propose()`, `_approved()`), then
    reads it once a step and finishes it with the same close once GitHub has merged it
    (`_pr_waiting()`, `finished()`). Once proposed, nothing here writes in its worktree or moves its
    All checks passed!
    309 files already formatted
    26:  seeds -.->|before its spec| fspike["/sdlc-factory:spike, in a session of its own<br/>calls: config, spike<br/>tries it in a throwaway checkout of the base branch"]
    47:  test --> ship["/sdlc:ship, stage: ship<br/>calls: config, preflight, vet, findings, base, resolve, ship, next-entry, sync<br/>checks: the gate, acceptance checks, review passes"]
    98:  retro --> survey["/sdlc:survey<br/>calls: config, survey, survey-report<br/>when tests are due: Explore agents read the costliest tests and the code they pay for, a second one tries to refute each finding"]
    99:  survey --> wsurvey["WAIT: /sdlc:survey"]
    100:  wsurvey --> idea
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 68

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old="""--close` proposes the train's next change through `sdlc.py close`, read with its `--check` first
    and run with
    `--approved` only for the deploy and cleanup the yes named (`_pr_propose()`, `_approved()`), then
    reads it once a step"""
    new="""--close` proposes the train's next change through `sdlc.py close`, read with its `--check` first
    and run with `--approved` only for the deploy and cleanup the yes named (`_pr_propose()`,
    `_approved()`), then reads it once a step"""
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/landing.py && uv run --group dev pytest -q -n 8 --dist worksteal tests/test_base_pull.py tests/test_land_pr.py tests/test_pull_request.py tests/test_autopilot.py tests/test_train_lifecycle.py tests/test_retro.py tests/test_skills.py tests/test_registry.py tests/test_modules.py tests/test_feature_map.py tests/test_windows.py 2>&1 | tail -15
Exit: 1
Stages: 1
Output:
    E501 Line too long (103 > 100)
      --> plugins/factory/scripts/landing.py:56:101
       |
    54 | --close` proposes the train's next change through `sdlc.py close`, read with its `--check` first
    55 | and run with `--approved` only for the deploy and cleanup the yes named (`_pr_propose()`,
    56 | `_approved()`), then reads it once a step and finishes it with the same close once GitHub has merged it
       |                                                                                                     ^^^
    57 | (`_pr_waiting()`, `finished()`). Once proposed, nothing here writes in its worktree or moves its
    58 | branch; it pushes nothing, and never merges, approves or reviews a pull request.
       |

    Found 1 error.

### Call 69

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old="""`_approved()`), then reads it once a step and finishes it with the same close once GitHub has merged it
    (`_pr_waiting()`, `finished()`). Once proposed,"""
    new="""`_approved()`), then reads it once a step and finishes it with the same close once GitHub has
    merged it (`_pr_waiting()`, `finished()`). Once proposed,"""
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/landing.py && uv run --group dev pytest -q -n 8 --dist worksteal tests/test_base_pull.py tests/test_land_pr.py tests/test_pull_request.py tests/test_autopilot.py tests/test_train_lifecycle.py tests/test_retro.py tests/test_skills.py tests/test_registry.py tests/test_modules.py tests/test_feature_map.py tests/test_windows.py 2>&1 | tail -15
Exit: 1
Stages: 1
Output:
    E501 Line too long (106 > 100)
      --> plugins/factory/scripts/landing.py:57:101
       |
    55 | and run with `--approved` only for the deploy and cleanup the yes named (`_pr_propose()`,
    56 | `_approved()`), then reads it once a step and finishes it with the same close once GitHub has
    57 | merged it (`_pr_waiting()`, `finished()`). Once proposed, nothing here writes in its worktree or moves its
       |                                                                                                     ^^^^^^
    58 | branch; it pushes nothing, and never merges, approves or reviews a pull request.
    59 | """
       |

    Found 1 error.

### Call 70

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old="""merged it (`_pr_waiting()`, `finished()`). Once proposed, nothing here writes in its worktree or moves its
    branch; it pushes nothing, and never merges, approves or reviews a pull request.
    """
    new="""merged it (`_pr_waiting()`, `finished()`). Once proposed, nothing here writes in its worktree or
    moves its branch; it pushes nothing, and never merges, approves or reviews a pull request.
    """
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    sed -n 50,59p plugins/factory/scripts/landing.py; uv run --group dev ruff check scripts plugins tests && uv run --group dev pytest -q -n 8 --dist worksteal tests/test_base_pull.py tests/test_land_pr.py tests/test_pull_request.py tests/test_autopilot.py tests/test_train_lifecycle.py tests/test_retro.py tests/test_skills.py tests/test_registry.py tests/test_modules.py tests/test_feature_map.py tests/test_windows.py 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    `_approved()`), then reads it once a step and finishes it with the same close once GitHub has
    merged it (`_pr_waiting()`, `finished()`). Once proposed, nothing here writes in its worktree or
    moves its branch; it pushes nothing, and never merges, approves or reviews a pull request.
    """
    All checks passed!
    [gw6] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/683-train-begin-syncs-the-base/.venv/bin/python

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [136] == []
    E
    E         Left contains one more item: 136
    E         Use -v to get more diff

    tests/test_feature_map.py:368: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [1...
    1 failed, 2728 passed, 1 skipped in 94.05s (0:01:34)

### Call 71

Command:
    sed -n 133,140p AGENTS.md
Exit: 0
Output:
    change's own branch and print the undo (`cmd_base()`, `cmd_resolve()`), and the factory's `fresh`,
    those two before a run (`cmd_fresh()`); the pull of the local base branch that `new --worktree`,
    `base` and `resolve`'s start make first, and `pull-base` alone, which a factory train's begin runs
    after the landing's yes under `land = "pr"` (683), only forward, only to what the remote already holds,
    only from a clean main checkout that has it out, by `merge --ff-only` under the main lock
    (`closing.pull_base()`); ship's `findings.md`, which decides nothing;
    `/sdlc:bug`'s `UPSTREAM_INPUT` (`scripts/upstream.py`); `/sdlc:review-pr`'s workspace,
    `REVIEW_DIR` (`scripts/pull_review.py`); the factory's seed path,

### Call 72

Command:
    uv run --group dev pytest -q tests/test_feature_map.py -n 4 2>&1 | tail -1; uv run --quiet --script scripts/sdlc.py accept 683 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], d['warnings'])"
Exit: 0
Stages: 0 0
Output:
    15 passed in 8.62s
    True []

### Call 73

Command:
    git grep -n "\`base\`, \`resolve\`\|base, resolve\|\"base\", \"resolve\"" -- docs README.md plugins/factory/README.md AGENTS.md scripts/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    docs/CONTRIBUTING.md:65:`scripts/`, `ship`, `drop`, `base`, `resolve`, `sync`, `preflight`, `findings`, `run-cases` and
    docs/PROCESS.md:47:  test --> ship["/sdlc:ship, stage: ship<br/>calls: config, preflight, vet, findings, base, resolve, ship, next-entry, sync<br/>checks: the gate, acceptance checks, review passes"]
    scripts/sdlc.py:9781:    "ship", "drop", "base", "resolve", "sync", "preflight", "findings", "run-cases", "gate",

### Call 74

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 683 2>&1 | tail -30
Exit: 0
Stages: 0 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/683-train-begin-syncs-the-base/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    683-train-begin-syncs-the-base: the remote gate warns: the gate mirror's Actions budget runs out in about 1.9 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $1 would carry it there

### Call 75

Command:
    ls .sdlc/work/683-train-begin-syncs-the-base/build/ 2>/dev/null; ls -t .sdlc/work/683-train-begin-syncs-the-base/runs/ | head; git status --short
Exit: 0
Output:
    spec-questions.md
    costs.jsonl
    spec-writer.sessions
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/land/SKILL.md
     M plugins/factory/skills/land/pr.md
     M scripts/closing.py
     M scripts/sdlc.py
     M skills/survey/SKILL.md
     M tests/test_autopilot.py
     M tests/test_base_pull.py
     M tests/test_land_pr.py
     M tests/test_pull_request.py
     M tests/test_retro.py
     M tests/test_train_lifecycle.py
    ?? .sdlc/work/683-train-begin-syncs-the-base/

### Call 76

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 683 2>&1 | tail -5; echo "exit $?"
Exit: 0
Output:
    683-train-begin-syncs-the-base: this code already passed an earlier check (2026-12-30T02:02:58Z), which the round's snapshot takes as its gate; nothing ran
    exit 0

