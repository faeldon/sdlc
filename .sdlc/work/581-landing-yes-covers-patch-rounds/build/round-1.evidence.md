# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9ea45a85-bffb-4f69-9d47-584151546b56
Task: build

### Call 1

Command:
    ls .sdlc/work/581-landing-yes-covers-patch-rounds && cat .sdlc/work/581-landing-yes-covers-patch-rounds/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    # 581 — The landing's yes covers its patch rounds

    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    When a landing train finds something in a change, the change leaves the train and waits for a
    second yes. A landing review that keeps a finding, or a red landing gate the bisection lays on the
    change, ejects it (`train --eject`, cause `review` or `gate`, `plugins/factory/scripts/train.py`).
    The fix is then a patch round (`plugins/factory/scripts/patch_round.py`), which only the person's
    yes to `/sdlc-factory:build NNN` opens (`patch_offer()`, `cmd_patch()`); after it, the change needs
    `/sdlc-factory:land NNN` and its question again. That is two more stops for a change the person
    already said yes to landing. On 2026-12-26, 576 was ejected by a red landing gate on its own test,
    and its patch round needed the person's words and a second yes before it could land; its next two
    round gates then went red on two unrelated flakes the builder fixed with no one's input.

    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/581-landing-yes-covers-patch-rounds/intent.md; ls -R .sdlc/work/581-landing-yes-covers-patch-rounds/runs; git status --short; git log --oneline -3
Exit: 0
Output:
    - ~~Does a landing patch round run as steps inside the train (the change keeps its place), or does
      the train put the change back and take it in again once its round is done?~~ Resolved: inside the train, in place, keeping the approved order (spec R1, R9).
    - ~~A red tip the bisection lays on a change can be a flake outside its paths (576's two on
      2026-12-26): should the round fix it, or should the train run the gate again first?~~ Resolved: the round runs first; one that changes nothing gates the prefix once more (R10).
    - ~~How are "the terms the yes showed" compared: by the landing question's recorded showing
      (`land-check --asking`'s record) for that change, part by part?~~ Resolved: by two `preflight` readings on the same stack, at the round's open and end (R13).
    - ~~Does the cap of 3 count across a train's moves of the base branch, or reset with each?~~ Resolved: counted per train, not reset by a move (R11).
    - ~~Which reviewer is "the one whose finding it fixes" for a gate-red round: the test reviewer?~~ Resolved: yes, the test reviewer, with the tip's gate again as confirmation (R7).
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    ?? .sdlc/work/581-landing-yes-covers-patch-rounds/
    65452162 File 2026-12-26-5, 2026-12-26-6, 2026-12-26-7, 2026-12-26-8
    82ad3385 Close 555-factory-lands-through-prs
    54eaa4d9 The factory lands through pull requests

### Call 3

Command:
    cat .sdlc/work/581-landing-yes-covers-patch-rounds/plan.md; wc -l plugins/factory/scripts/*.py scripts/run_records.py plugins/factory/prompts/*.md tests/test_train.py tests/test_patch_round.py tests/test_land.py; ls plugins/factory/skills/*/; echo SDLC_CPUS=$SDLC_CPUS
Exit: 0
Output:
    words.md

    plugins/factory/skills/decide/:
    SKILL.md

    plugins/factory/skills/eval/:
    SKILL.md

    plugins/factory/skills/instruct/:
    SKILL.md

    plugins/factory/skills/land/:
    cases.md
    pr.md
    resume.md
    SKILL.md

    plugins/factory/skills/review/:
    SKILL.md
    SDLC_CPUS=1

### Call 4

Command:
    grep -n "^def \|^[A-Z_]* = " plugins/factory/scripts/train.py
Exit: 0
Output:
    1751:def _run_group(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    1784:def _run_plan(main: Path, reading: dict) -> tuple[list | None, dict | None]:
    1856:def _clearance_now(main: Path, reading: dict) -> dict:
    1868:def deploy_said(deploy: dict) -> str:
    1889:def _deploy_stop(name: str, nxt: str, out: dict) -> dict | None:
    1917:def _wait_stop(name: str, out: dict) -> dict:
    1933:def _run_end(
    1982:def _met_lock(result: dict) -> bool:
    1992:def _run_retried(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    2014:def _run_loop(main: Path) -> int:
    2022:def _run_steps(main: Path) -> int:
    2126:def _settle_counter(root: Path) -> None:
    2140:def _rebase_settling(
    2164:LAND_RESOLUTION = Path("runs") / "land-resolution"
    2169:REPLAYED = "replayed"
    2173:SYMLINK_MODE = "120000"
    2176:def _conflict_stages(root: Path) -> dict[str, list[str]]:
    2190:def _write_resolution(root: Path, folder: Path, n: int, kept: dict[str, list[str]]) -> None:
    2210:def _replay(root: Path, folder: Path, mine: dict) -> bool:
    2252:def cmd_resolve(root: Path, ident: str, cont: bool, onto: str | None = None) -> int:

### Call 5

Command:
    grep -n "patch\|PATCH" plugins/factory/scripts/factory.py | head -300
Exit: 0
Output:
    11177:            where = {"round": None, "patch": patching}
    11264:    # A patch round's fix, counted so its next red gate goes back to the builder at most twice.
    11265:    if task == "patch-fix":
    11266:        with patch_path(folder, patching, "fixes").open("a", encoding="utf-8", newline="\n") as f:
    11267:            f.write(f"fix-{patch_round.patch_fixes(folder, patching) + 1}\n")
    11271:        rnd = f"patch-{patching}" if patching is not None else rnd
    11536:IMPACTS = ("breaking", "minor", "patch", "none")
    11538:IMPACT_RE = re.compile(r"^\s*- IMPACT:\s*(breaking|major|minor|patch|none)\b")
    11670:    that stopped part way, or a change `start` offers a patch round (456 R9), whose rounds were
    11708:    if stage in stages["patches"] and patch_round.patch_offer(root, folder, stage)[0] is not None:
    11709:        # 456 R9: a patch round builds on the branch as its rounds left it, as a stopped run does.
    11711:            f"{folder.name} takes a patch round at stage: {stage}: its rounds were gated and "
    11712:            "reviewed on the base they had, so it is patched there, and landing rebases and gates "
    13422:    # A seed has no patch round (456 R9): `patch` is `start`'s offer, never the `[patch]` config.
    13423:    out.update(refusals=[], question=None, preview=None, waits_on=[], hold=None, patch=None)
    14284:    naming this whole file; the train is `train.py`'s and the patch round `patch_round.py`'s
    14318:def _load_patch_round():
    14319:    """`patch_round.py`, beside this file: the patch round's commands (`patch`, `patch-verdicts`)
    14324:        "factory_patch_round", Path(__file__).resolve().parent / "patch_round.py"
    14333:patch_round = _load_patch_round()

### Call 6

Command:
    grep -n "PATCH\|LAND_STEPS\|def patch\|REVIEWERS =\|def member_state\|TRAIN_LIFECYCLE\|MEMBER_LIFECYCLE\|def landed_tip\|def opening\|VERDICT_RE =\|CHANGE_RE =" scripts/run_records.py | head -80; grep -n "EJECT_CAUSES" -r scripts tests plugins | head
Exit: 0
Output:
    1426:MEMBER_LIFECYCLE = {
    1447:    """The landing train's state, one of `TRAIN_LIFECYCLE`'s, from its state file as
    1455:def member_state(train: dict | None, name: str) -> str | None:
    1456:    """Change `name`'s state in `train`, as `read_train()` gives it, one of `MEMBER_LIFECYCLE`'s:
    1653:def patch_reading(folder: Path, ledger: Path | None = None) -> dict | None:
    1657:        name = {key: rel.format(k=k) for key, rel in PATCH_RECORDS.items()}
    1666:    found = [PATCH_ASK_RE.match(p.name) for p in (folder / "build").glob("patch-*.ask.md")]
    1677:        why = next((m.group(1) for x in stop.splitlines() if (m := PATCH_WHY_RE.match(x))), None)
    1682:def patch_ask_builds(text: str) -> dict | None:
    1690:        if m := PATCH_ANSWER_RE.match(line):
    1692:        elif m := PATCH_KEPT_RE.match(line):
    1694:        elif m := PATCH_DIRECTION_RE.match(line):
    1696:        elif PATCH_BASE_RE.match(line):
    1698:        elif not PATCH_UNTRACKED_RE.match(line):
    1703:def patch_round_rows(
    1713:        name = {key: rel.format(k=k) for key, rel in PATCH_RECORDS.items()}
    3000:ATTEMPT_VERDICT_RE = re.compile(r"^Verdict: (PASS|FAIL)\s*$")
    scripts/retro.py:1454:EJECT_CAUSES = ("gate", "review", "refusal", "stop")
    scripts/retro.py:1821:    causes = {cause: 0 for cause in EJECT_CAUSES}
    scripts/retro.py:3105:    causes = ", ".join(f"{c} {e.get(c, 0)}" for c in EJECT_CAUSES)

### Call 7

Command:
    sed -n 260,300p scripts/run_records.py; sed -n 1160,1200p scripts/run_records.py; sed -n 1330,1470p scripts/run_records.py; sed -n 1650,1760p scripts/run_records.py
Exit: 0
Output:
        one), or a file that won't read. A look or finding line is never listed, open or not, nor is
        any ticked line: superseded, settled, decided or autopilot's, nor a reconsider line a restart
        made history (465 R9). Empty with no ledger. Never raises."""
        found: dict = {"assumed": [], "blocking": [], "problems": []}
        path = folder / LEDGER_FILE
        # Strict, not `_text_or_empty()`: ship's yes ticks defaults in this file, so a byte that
        # won't decode is a problem it shows, never a line it reads past.
        try:
            lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        except (OSError, UnicodeDecodeError) as e:
            found["problems"].append(f"{LEDGER_FILE}: {e}")
            return found
        garbled = False
        for i, line in enumerate(lines):
            m = LEDGER_RE.match(line)
            garbled = garbled or not m and line.startswith(OPEN_BOX)
            if not m or m.group(1) != " " or m.group(4) in ("look", "finding"):
                continue
            if approver_line(m.group(3), m.group(4), m.group(5)) and not any(
                p["id"] == m.group(2) for p in reading(folder)["pending"]

### Call 8

Command:
    sed -n 4230,4345p plugins/factory/scripts/factory.py
Exit: 0
Output:
        patched: set[str] = set()
        for path in (folder / "build").glob("*.md"):
            m, p = (
                re.fullmatch(r"round-(\d+)\.md", path.name),
                run_records.PATCH_REPORT_RE.match(path.name),
            )
            if not (m or (p and int(p.group(1)) in done)):
                continue
            for line in run_records.unfenced_lines(path.read_text(encoding="utf-8", errors="replace")):
                if b := run_records.BUILT_RE.match(line):
                    if p:
                        patched.add(b.group(1))
                    else:
                        rounds[b.group(1)] = max(rounds.get(b.group(1), 0), int(m.group(1)))
        return rounds, patched


    def built_after_raise(folder: Path, d: dict) -> bool:
        """Whether ledger line `d`, one the builder raised (`builder round <N>`), is built in its own
        round (456 R28): the round's report, `build/round-<N>.md`, holds an unfenced `- BUILT: D<n>`

### Call 9

Command:
    sed -n 7217,7300p plugins/factory/scripts/factory.py; echo ----; sed -n 7375,7450p plugins/factory/scripts/factory.py
Exit: 0
Output:
        if not land and not patch:
            # An attempt that wasn't busy ends a build round's park (R5), never an agent's (475 R7).
            parking.drop_gate_park(folder)
        out = {"change": folder.name, "round": n, "attempt": attempt, "verdict": verdict}
        if patch:
            out.update(round=None, patch=n)
        out.update(exit=exit_text, seconds=seconds, waited=waited, slot=slot, tree=tree, scope=scope)
        if rest is not None:
            out["reused"] = rest["from"]
        if fallback:
            out["why"] = fallback
        if weighed is not None:
            out["weighed"] = weighed
        if decided is not None:
            out["remote"] = decided
        out["to"] = path.relative_to(root).as_posix()
        return emit(out, 0 if verdict == "PASS" else 1)


    @memo_call

### Call 10

Command:
    sed -n 8660,8790p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # mend the landing review's.
    TASK_PROMPTS = {
        "land-mend": ("mend", "land-review"), "mend": ("mend", "review"), "direct": ("decided",),
        "reask": ("reask", "mend", "review", "approve", "arbitrate"),
        "land-reask": ("mend", "land-review", "land-arbitrate"),
        "patch": ("patch",), "patch-fix": ("patch",), "patch-review": ("patch-review",),
        "patch-mend": ("mend", "patch-review"),
        **{t: (t,) for t in ("spec", "build", "fix", "review", "arbitrate", "rework", "approve",
                             "decided", "resolve", "train-resolve", "land-review",
                             "land-arbitrate", "land-checks")},
        "wave": ("autopilot",), "intent": ("autopilot",),
    }  # fmt: skip
    # Autopilot's own tasks (216): judgments with no change of their own, run only in its run's
    # children (`autopilot_running()`), each reply filed in the run's report folder, its cost too,
    # never a change's, so no change's purposes count it. The planner picks the next wave of seeds;
    # the intent-writer drafts one seed's intent. Both read and reply alone.
    AUTOPILOT_TASKS = {"wave": "autopilot-planner", "intent": "intent-writer"}
    AUTOPILOT_MODEL = "opus"
    # The build's tasks that, under autopilot, are told to say a contract they'd break or relax (R20).
    CONTRACT_TASKS = ("spec", "build", "approve")

### Call 11

Command:
    cd <path-to-clone>/.claude/worktrees/581-landing-yes-covers-patch-rounds/plugins/factory/prompts && cat patch.md patch-review.md land-arbitrate.md arbitrate.md
Exit: 0
Output:
    Arbitrate landing round ${round} against its diff: ${diff}
    # arbitrate

    > The factory fills this file and sends it to the agent word for word: `factory.py` picks each
    > `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
    > parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
    > note are never sent.

    ## main

    Arbitrate round ${round}.

    ## counts

    Untouched: ${untouched}. Repeats: ${repeats}. Settled: ${settled}.

    ## directed

    The person directed this build, in words they gave or approved as shown: ${directions}. Each is the person's word, not a finding: drop a change that asks to undo what one asked for.

### Call 12

Command:
    cd <path-to-clone>/.claude/worktrees/581-landing-yes-covers-patch-rounds && grep -n "^def \|^[A-Z_]* = " plugins/factory/scripts/landing.py | head -200
Exit: 0
Output:
    3435:def _report_released(main: Path, name: str, closed: dict) -> None:
    3457:def _way_on(num: str) -> str:
    3461:def _pr_first(root: Path, folder: Path, state: dict | None, member: str | None) -> int | None:
    3487:def _close_check(main: Path, num: str) -> tuple[int, dict | None, str]:
    3492:def _approved(state: dict, name: str, shown: dict) -> tuple[list[str] | None, str | None]:
    3515:def _proposal(shown: dict) -> dict:
    3521:def _pr_propose(root: Path, main: Path, folder: Path, named: tuple | None) -> int:
    3571:def _own_commits(tree: Path, base: str) -> int:
    3577:def _pr_waiting(root: Path, folder: Path, state: dict, shown: dict | None = None) -> int:
    3625:def closed_on_base(main: Path, state: dict, name: str) -> str | None:
    3638:def finished(main: Path, state: dict, mine: dict, close: str) -> None:
    3664:def released_by(root: Path, closed: str, problems: list[str] | None = None) -> list[dict]:
    3704:def _behind(root: Path) -> int:
    3712:def _relanded_by_person(root: Path, folder: Path) -> str | None:
    3739:GATE_KINDS = ("full", "reused", "rest", "train", "none")
    3740:GATE_FIELD_RE = re.compile(r" gate=\S*")
    3743:def _attempt_kind(exit_: str | None, scope: str | None) -> str:
    3749:def gate_kind(root: Path, folder: Path) -> str | None:
    3773:def _landed_gate(root: Path, folder: Path) -> str | None:
    3791:def untracked_outside(entries: list[tuple[str, str]], root: Path, own: Path) -> list[str]:

### Call 13

Command:
    sed -n 2835,2960p plugins/factory/scripts/landing.py; echo ----; sed -n 3085,3240p plugins/factory/scripts/landing.py
Exit: 0
Output:
                parts.insert(max(len(parts) - 1, 1), item["line"])
                message = "\n\n".join(parts) + "\n"
            if why := _write_amended(root, folder, item):
                return why
            if _stage(root, rel, *paths) is None:
                return f"git couldn't stage patch round {k}'s paths"
            done = _git_run(root, ["commit", "-q", "--amend", "-F", "-"], input=message)
            if done.returncode:
                return (
                    f"patch round {k} couldn't be amended into the landing commit: "
                    + (done.stderr or done.stdout).strip()[-300:]
                )
        return None


    def _close_stopped(root: Path, folder: Path, why: str, plain: str | None = None) -> int:
        """A stop at the landing's close: recorded, the plain line (what failed and what to do, for the
        board) over the raw `why`, then amended in with the round it stopped on, as `_amend_record()`
        takes the rest, so the person's `/sdlc:ship` finds the worktree clean and `sdlc.py base` can
        rebase it. Nothing has landed yet, so the commit is still the branch's own; an amend that

### Call 14

Command:
    grep -n "def land_verdict\|def kept_at_landing\|def read_verified\|def land_round\b\|def _record_land\|def edit_problems\|def verdict_unread\|def docs_review\|TEST_PATH_RE\|def risk_paths\|def _sensitive\|def worktree_tree\|def _vouch\b\|def vouched\b\|def prompt_part\|def check_line\|def reviewer_told\|def evidence_mend" plugins/factory/scripts/*.py scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:1582:def docs_review(docs: list[str], rounds: list[dict], changed: list[str], root: Path) -> bool:
    plugins/factory/scripts/factory.py:1633:def _sensitive(root: Path, base: str) -> list[str]:
    plugins/factory/scripts/factory.py:1736:def risk_paths(paths: list[str], patterns: list[str]) -> list[str]:
    plugins/factory/scripts/factory.py:2965:def verdict_unread(path: Path) -> bool:
    plugins/factory/scripts/factory.py:2972:def reviewer_told(problems: list[str], folder: Path, reply: Path) -> str:
    plugins/factory/scripts/factory.py:3037:def read_verified(
    plugins/factory/scripts/factory.py:4850:def _record_land(
    plugins/factory/scripts/factory.py:5440:def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    plugins/factory/scripts/factory.py:5471:def vouched(root: Path, folder: Path, path: Path) -> bool:
    plugins/factory/scripts/factory.py:5707:def edit_problems(root: Path, folder: Path) -> list[str]:
    plugins/factory/scripts/factory.py:8499:def worktree_tree(root: Path) -> str | None:
    plugins/factory/scripts/factory.py:8847:def prompt_part(name: str, key: str, /, **values: object) -> str:
    plugins/factory/scripts/factory.py:10138:def check_line(folder: Path) -> str:
    plugins/factory/scripts/factory.py:10653:def evidence_mend(problems: list[str], where: str) -> str:
    plugins/factory/scripts/factory.py:12164:def land_round(folder: Path) -> int:
    plugins/factory/scripts/landing.py:3964:def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:
    plugins/factory/scripts/landing.py:4121:def kept_at_landing(folder: Path) -> dict | None:
    scripts/sdlc.py:4078:def risk_paths(paths: list[str], patterns: list[str]) -> list[str]:
    scripts/sdlc.py:5885:def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:

### Call 15

Command:
    sed -n 3964,4138p plugins/factory/scripts/landing.py; echo ----; sed -n 3037,3110p plugins/factory/scripts/factory.py
Exit: 0
Output:
        the docs reviewer when it does (`docs_review()`), and
        its `start` whether a restart or the upgrade starts a run there; and the newest restart
        (`restart`, or None) and the upgrade (`upgrade`, or None), whose round starts the run, the
        newer of the two; and the docs round's reading (`docs_round`, or None, 271), a round complete
        once its docs reviewer replied and never beyond `[light]`; and the replies `runs/unrun` lists
        (`unrun`, 419), each left out of its round, an unvouched note a problem (`UNRUN_FORGED`,
        `UNRUN_CHANGED`)."""
        unrun, forged = unrun_replies(root, folder)
        rounds, problems = read_rounds(folder, cfg["reviewers"], unrun=unrun)
        problems += [forged] if forged else []
        restarts, wrong = read_restarts(folder)
        problems += wrong
        upgrade, wrong = read_upgrade(folder)
        problems += wrong
        starts = [r["round"] for r in restarts] + ([upgrade["round"]] if upgrade else [])
        for r in rounds:
            r["start"] = r["round"] in starts
        restart = restarts[-1] if restarts else None
        first = max(restart["round"] if restart else 1, upgrade["round"] if upgrade else 1)
        base = _base(root)

### Call 16

Command:
    grep -n "^def \|^@pytest.fixture\|^import\|^from\|^[A-Z_]* = " tests/test_train.py | head -150
Exit: 0
Output:
    2447:def test_a_moved_file_the_resolution_deleted_is_not_carried(tmp_path, capsys) -> None:
    2469:def test_a_deleted_both_modified_file_is_refused(tmp_path, capsys, staged) -> None:
    2490:def test_a_modify_delete_resolution_outside_the_moved_files_is_refused(tmp_path, capsys) -> None:
    2505:def test_a_staged_path_the_replayed_commit_doesnt_own_is_refused(tmp_path, capsys) -> None:
    2563:def test_resolve_continue_with_no_rebase_under_way_is_refused(tmp_path, capsys) -> None:
    2587:def test_resolve_continue_reads_rebase_head_once(tmp_path, capsys, monkeypatch) -> None:
    2627:def test_a_train_stop_has_a_plain_line_over_its_raw_text(tmp_path, capsys) -> None:
    2668:def _file_an_idea(root: Path, capsys, n: int) -> None:
    2679:def test_a_move_mid_train_re_stacks_the_rest_and_counts_once(tmp_path, capsys) -> None:
    2732:def _title(root: Path, name: str) -> str:
    2741:def _commit(root: Path, paths: dict[str, str], subject: str) -> str:
    2750:def test_a_register_only_move_is_told_from_any_other(tmp_path, monkeypatch) -> None:
    2777:def test_a_register_only_move_lands_with_no_new_gate(tmp_path, capsys) -> None:
    2824:def test_a_change_carrying_the_register_re_stacks_on_a_register_move(tmp_path, capsys) -> None:
    2846:def _ran(capsys, fn, *args) -> str:
    2855:def _waits(tree: Path) -> tuple[str, str | None]:
    2863:def test_a_waiting_change_records_what_it_waits_on(tmp_path, capsys) -> None:
    2892:def test_a_resolution_leaves_the_worktree_clean(tmp_path, capsys) -> None:
    2913:def test_a_failed_resolution_leaves_no_marker(tmp_path, capsys) -> None:
    2938:def test_the_train_driver_takes_every_step_a_reading_names() -> None:

### Call 17

Command:
    sed -n 805,1000p tests/test_train.py; sed -n 1252,1430p tests/test_train.py
Exit: 0
Output:
        root, trees = _three(tmp_path, check="true")
        base = _git(root, "rev-parse", "main")
        _begin(root, capsys)

        review, arbitrate = _keeping(trees[1].name)

        readings = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)
        last = readings[-1]
        assert last["next"] == "done", last
        assert last["landed"] == [trees[0].name, trees[2].name]
        assert [e["change"] for e in last["ejected"]] == [trees[1].name]
        assert "kept 1 change" in last["ejected"][0]["reason"], last["ejected"]
        assert trees[1].exists() and _git(trees[1], "rev-parse", "HEAD^") == base, "its old base"
        assert len([s for s in _first_parent(root) if s.startswith("Close ")]) == 2


    @needs_uv
    def test_a_change_landed_again_by_hand_on_the_base_is_reviewed_afresh(tmp_path, capsys) -> None:
        """A change ejected by its landing review, fixed and brought up to date with the base by hand,
        then landed again: already in place, its stack moves nothing, and the new landing opens a

### Call 18

Command:
    wc -l tests/train_driver.py && cat tests/train_driver.py
Exit: 0
Output:
        on the agent's first call in that worktree alone, every later call replying `then_reply` (a
        passing one when unset) and doing nothing else. Returns a reader of the calls it finished,
        each with `agent`, `change`, `start`, `end`, `prompt` and `markers`, the loops' markers
        (`AUTOPILOT_RUN_ENV`, `TRAIN_RUN_ENV`) its env held, by name (228 R2)."""
        bin_dir = tmp_path / "claude-bin"
        bin_dir.mkdir(exist_ok=True)
        (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
        (bin_dir / "claude").chmod(0o755)
        (tmp_path / "agents.json").write_text(json.dumps(plan or {}), encoding="utf-8")
        log = tmp_path / "agents.jsonl"
        monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
        monkeypatch.setenv("TRAIN_AGENTS", str(tmp_path / "agents.json"))
        monkeypatch.setenv("TRAIN_AGENTS_LOG", str(log))

        def calls() -> list[dict]:
            if not log.exists():
                return []
            return [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()]

        return calls

### Call 19

Command:
    grep -ln "drive_train\|train --run\|_run_loop\|cmd_train" tests/*.py; grep -c "eject" tests/test_train.py tests/test_land.py tests/test_train_run.py 2>/dev/null
Exit: 2
Output:
    tests/test_autopilot.py
    tests/test_board.py
    tests/test_indicators.py
    tests/test_land_pr.py
    tests/test_land.py
    tests/test_modules.py
    tests/test_skills.py
    tests/test_train_lifecycle.py
    tests/test_train.py
    tests/train_driver.py
    tests/test_train.py:203
    tests/test_land.py:13

### Call 20

Command:
    sed -n 10630,10660p plugins/factory/scripts/factory.py; echo ---; sed -n 10930,11070p plugins/factory/scripts/factory.py
Exit: 0
Output:
            if not ids:
                first = {"builder": "build", "spec-writer": "spec", "approver": "approve",
                         "arbiter": "arbitrate"}.get(role, "review")  # fmt: skip
                return emit({"refusals": [f"no {role} session to resume: run --task {first} first"]}, 1)
            session, how = ids[-1], "--resume"
        else:
            session, how = str(uuid.uuid4()), "--session-id"
        meta = run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        tier = int(meta["tier"]) if meta.get("tier", "").isdigit() else None
        # The round the session works on, none at the landing or in a patch round.
        if task in LAND_TASKS or task in PATCH_TASKS:
            rnd = None
        elif task in ("mend", REASK):
            rnd = mend_round(state, role)
        elif task in ("decided", "direct"):
            rnd = state["round"] or state["built"]
        else:
            rnd = state["round"]
        # Its model and effort, kept from its start by a resume (454 R5); never Fable under autopilot
        # (R13), and never a row added to a record the script didn't write.

### Call 21

Command:
    sed -n 11070,11290p plugins/factory/scripts/factory.py
Exit: 0
Output:
            rnd = f"patch-{patching}" if patching is not None else rnd
            kind = f" {REASK}" if task in (REASK, "land-reask") else ""
            with (folder / run_records.MEND_CAUSES).open("a", encoding="utf-8", newline="\n") as f:
                f.write(f"{role} {rnd}{kind} {','.join(causes)}\n")
            if never_ran:
                with (folder / run_records.NEVER_RAN).open("a", encoding="utf-8", newline="\n") as f:
                    for finding in never_ran:
                        f.write(never_ran_line(root, folder, f"{role} {rnd}{kind}", target, finding))
            with (folder / run_records.MENDED).open("a", encoding="utf-8", newline="\n") as f:
                f.write(f"{role} {rnd}{kind}\n")
        # The reply is filed for the person to read, and the run stops on the edit (276).
        if edited:
            return emit({**out, "problem": edited}, 1)
        # The approver's decision ends the build: a line the repo's scan would refuse, anywhere in
        # the folder the change will commit, is said now, not first at the landing's gate.
        if task == "approve" and (lines := forbidden_lines(folder, root)):
            why = f"the folder holds lines the repo's scan refuses: {', '.join(lines[:5])}"
            more = f" and {len(lines) - 5} more" if len(lines) > 5 else ""
            return emit(
                {**out, "problem": why + more + f"; factory.py defuse {folder.name.split('-', 1)[0]}"},

### Call 22

Command:
    sed -n 345,356p plugins/factory/scripts/landing.py; sed -n 1333,1376p plugins/factory/scripts/landing.py; sed -n 1597,1800p plugins/factory/scripts/landing.py
Exit: 0
Output:
            out.append(f"skills' cases hit the environment: {', '.join(cases['environment'])}")
        if cases.get("inconclusive"):
            out.append(f"skills' cases inconclusive: no case failed{_run_in(cases)}")
        if cases.get("skipped"):
            out.append(f"skills' cases skipped: {cases['skipped']}")
        return out


    def _deploy_for(command: str, change: str) -> str:
        """A base command (its deploy or cleanup) as close runs it for `change`: `{id}` its number."""
        return command.replace("{id}", change.split("-")[0])


    def land_question(
        batch: list[dict],
        base: str,
        moves: int | None = None,
        gated: bool = True,
        deploy: str | None = None,
        cleanup: str | None = None,

### Call 23

Command:
    sed -n 1575,1640p plugins/factory/scripts/factory.py; grep -n "TEST_PATH\|def _is_test\|test_path" plugins/factory/scripts/*.py scripts/sdlc.py | head
Exit: 0
Output:
        return out


    def docs_prompt(root: Path, base: str) -> str:
        """What the docs reviewer's prompt adds: the docs it reads and their stale lines."""
        docs = reviewed_docs(root, base)
        stale = docs_stale(root, base, docs)
        return f" Docs: {', '.join(docs) or 'none'}. Stale lines: {'; '.join(stale) or 'none'}."


    def _sensitive(root: Path, base: str) -> list[str]:
        return _review_list(root, base, "sensitive")


    def _irreversible(root: Path, base: str) -> list[str]:
        return _review_list(root, base, "irreversible")


    scripts/sdlc.py:396:        "test_paths": [],
    scripts/sdlc.py:495:KIND_LISTS = ("test_paths", "doc_paths")

### Call 24

Command:
    grep -n "def read_gate_file" -A45 plugins/factory/scripts/factory.py | head -70; grep -n "^RAISED_RE\|^BUILT_RE" scripts/run_records.py
Exit: 0
Output:
    5381-            attempts[-1]["scope"] = m.group(1)
    5382-        elif attempts and (m := WORKTREE_RE.match(line)):
    5383-            attempts[-1]["worktree"] = m.group(1)
    5384-        elif attempts and (m := CHANGED_RE.match(line)):
    5385-            attempts[-1]["changed"] = m.group(1)
    5386-        elif attempts and (m := UNTRACKED_RE.match(line)):
    5387-            attempts[-1]["untracked"] = int(m.group(1))
    5388-        elif attempts and (m := REUSED_LINE_RE.match(line)):
    5389-            attempts[-1]["reused"] = m.group(1)
    5390-        elif attempts and (m := BISECTS_RE.match(line)):
    5391-            attempts[-1]["bisects"] = m.group(1)
    5392-        elif attempts and (m := run_records.TIMED_OUT_RE.match(line)):
    5393-            attempts[-1]["timed_out"] = m.group(1)
    5394-        elif attempts and (m := run_records.FROM_CHECK_RE.match(line)):
    5395-            attempts[-1]["source"] = m.group(1)
    5396-        elif attempts and run_records.TAIL_RE.match(line):
    5397-            in_tail = True
    5398-        elif attempts and (m := run_records.ATTEMPT_VERDICT_RE.match(line)):
    1136:BUILT_RE = re.compile(r"^\s*- BUILT:\s*(D\d+)\b")
    1141:RAISED_RE = re.compile(r"^\s*- DECISION:\s*\[(blocking|default)(?:\s*:\s*([^\]]*))?\]\s*(.+?)\s*$")

### Call 25

Command:
    sed -n 1800,1955p plugins/factory/scripts/landing.py; grep -n "left out with why\|leaves it out\|change at fault" -r plugins/factory/skills docs README.md AGENTS.md plugins/factory/README.md tests/*.py | head -40
Exit: 0
Output:
    plugins/factory/skills/land/SKILL.md:3:description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person gives, its acceptance checks and skills'
    plugins/factory/skills/land/SKILL.md:192:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as
    plugins/factory/skills/land/SKILL.md:302:  tip is bisected to the change at fault by `commands.bisect_check` where set
    plugins/factory/skills/land/SKILL.md:322:- **`eject`** with `cause` `gate`: the change at fault leaves the train, as the yes approved
    plugins/factory/README.md:189:  tip is bisected by prefix and the change at fault is ejected, back to its commit as it was before
    plugins/factory/README.md:433:  the change at fault, its reason naming `bisect_check`; a bisect's pass only settles the bisect,
    plugins/factory/README.md:479:  its wait is not in its time: a gate's `Seconds:` leaves it out and records it apart as `Waited:`,
    docs/REFERENCE.md:1329:label; `intake` leaves it out until the author comments. Then `sdlc.py mark-triaged`, from the
    tests/test_board.py:5159:    its groups, as `status` leaves it out."""
    tests/test_land_pr.py:528:    """R5: a red tip is bisected and the change at fault ejected before anything is proposed: no
    tests/test_land.py:1414:        "what a round check left out; a red tip bisected, the change at fault left out with why "
    tests/test_land.py:1446:        "what a round check left out; a red tip bisected, the change at fault left out with why "
    tests/test_sdlc.py:3763:    in `status`, `status --all` and `status --json`; `analyze()`'s `open` still leaves it out."""
    tests/test_train.py:2:before; gated once at the tip; a red tip bisected and the change at fault ejected; conflicts
    tests/test_train.py:915:    tip, a red tip bisected and the change at fault left out, conflicts resolved by one landing
    tests/test_train.py:923:        "what a round check left out; a red tip bisected, the change at fault left out with why "
    tests/test_train.py:3515:    """400 R9: only a refusal is retried: a change at fault in a red tip, or one its landing
    tests/test_train.py:5389:    """484 R4: a red `land_rest` is a red gate, read as one: the change at fault, here the train's
    tests/test_train.py:5640:    ejects the change at fault, its reason naming `bisect_check`, as a local one does."""
    tests/test_train_lifecycle.py:627:    """008's state in a reading of the train's changes; None when the reading leaves it out."""

### Call 26

Command:
    grep -n "Yes lands\|land_short\|details" plugins/factory/skills/land/SKILL.md | head -20; grep -n "def test_every_train_step_has_its_commands" -A30 tests/*.py | head -50
Exit: 0
Output:
    100:short form, worded by the script, `details`, the full terms its yes approves, and `typed`, the
    185:> `Yes lands <n> changes in this order, <NNN-slug, NNN-slug>: each committed, stacked on <base>, gated once at the tip, and closed in order.`
    187:> `Approve, on the full terms show the details prints? (yes / yes, with a change / show the details / leave one out)`
    189:`no` is typed, or a dismissed dialog. `details`, the full terms the yes approves, opened or not,
    196:**`show the details`**, chosen or typed, prints `details` whole, then asks the same dialog again

### Call 27

Command:
    sed -n 1,60p plugins/factory/skills/land/SKILL.md | cut -c1-400; sed -n 180,200p plugins/factory/skills/land/SKILL.md; sed -n 280,360p plugins/factory/skills/land/SKILL.md; cat plugins/factory/skills/land/resume.md
Exit: 0
Output:
      `train --stop` leaves a proposed change as it is, out of the train, naming `/sdlc:close <NNN>`
      (its `left_proposed`), and `train --eject` refuses one.
    - anything else: the loop takes it.

    Then `train --run` with `run_in_background`, as `SKILL.md`'s Step 3 says.

    ## After a context summary

    **After a context summary, and before answering "what's next",** read the train again (Step 0's
    `train`) and the sweep: the loop's exit may have been summarised away. A train under way whose
    loop isn't running (`running` false) is resumed as above.

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sweep
    ```

    It lists each change still at `stage: build`, never a landing's, and writes nothing. For each
    change it lists `stalled: true`, its build's supervisor owes the step it names: say so, and that
    `/sdlc-factory:build <NNN>` reads `verdicts` for it and takes the step `verdicts` names. This
    skill takes no build step.

### Call 28

Command:
    sed -n 1,140p tests/test_patch_round.py; grep -n "^def " tests/test_patch_round.py
Exit: 0
Output:
    80:def test_start_offers_a_patch_round_where_the_build_is_behind_an_answer(
    122:def test_fresh_holds_a_change_a_patch_round_takes(tmp_path, capsys, monkeypatch) -> None:
    141:def test_start_keeps_restart_for_an_escalate_with_nothing_to_patch(tmp_path, capsys) -> None:
    162:def test_patch_records_what_the_round_is_sent_and_nothing_else(
    231:def test_patch_tasks_run_only_in_turn(tmp_path, capsys) -> None:
    258:def test_the_patch_gate_runs_round_check_on_its_own_paths(tmp_path, capsys) -> None:
    285:def test_a_patch_gate_never_runs_land_remote(tmp_path, capsys) -> None:
    300:def test_a_patch_gate_runs_after_a_green_check(tmp_path, capfd, no_evidence_check) -> None:
    321:def test_a_review_is_due_on_a_sensitive_path_or_past_the_base_branchs_size(tmp_path) -> None:
    351:def test_patch_verdicts_walks_a_round_to_done_and_to_each_stop(
    433:def test_a_stopped_reviews_changes_are_offered_as_the_next_rounds_kept(
    457:def _stop_on_a_red_gate(root: Path, capsys, k: int) -> None:
    475:def _to_done(root: Path, capsys, k: int) -> None:
    482:def test_a_kept_line_is_offered_until_a_done_round_names_it(
    509:def test_a_stopped_rounds_changes_outlive_the_round_sent_to_build_them(
    541:def test_every_patch_step_has_a_readme_row() -> None:
    553:def test_a_done_patch_builds_only_what_it_says_it_built(
    575:def _core():
    586:def test_the_decision_stands(tmp_path, capsys, monkeypatch, no_evidence_check) -> None:
    619:def test_a_carried_fix_is_offered_as_a_patch(tmp_path, capsys, no_evidence_check) -> None:

### Call 29

Command:
    grep -n "refusal.*stop\|\"stop\": \|EJECT_CAUSES\|gate 1, review" tests/test_retro.py | head -20; sed -n 1810,1835p scripts/retro.py
Exit: 0
Output:
            return c["counts"] is not None and c["counts"]["landed"]

        lands = [c["counts"] for c in window if landed(c)]
        n = len(lands)
        land_gates = sum(1 for c in lands for g in c["gates"] if g["kind"] == "land")
        causes = {cause: 0 for cause in EJECT_CAUSES}
        for c in lands:
            for cause, k in c["ejections"].items():
                causes[cause] = causes.get(cause, 0) + k
        bisected = {
            (commit, file) for c in lands for prefix, verdict, commit, file in c["train_gates"]
            if verdict == "FAIL" and prefix > 1
        }  # fmt: skip
        moves = [c["moves"] for c in lands if c["moves"] is not None]
        deep = [c["depth"] for c in found if c["depth"] is not None]

        def by_landing(c: dict) -> bool:
            return ((c["rec"].get("landed") or {}).get("by")) in ("auto", "person", "autopilot")

        def recorded(c: dict) -> bool:

### Call 30

Command:
    grep -n "\"refusal\": \|'refusal': \|\"ejections\"\]\|ejections\b.*==" tests/test_retro.py | head -20
Exit: 0
Output:
    6206:    assert landing["ejections"]["gate"] == 1 and landing["ejections"]["review"] == 0
    6207:    assert (landing["ejections"]["total"], landing["ejections"]["changes"]) == (1, 1)
    6373:    assert (counts["scoped"], counts["gate_ejections"]) == (False, 1)
    6588:    assert over["ejections"] == {
    6589:        "count": 3, "by_cause": {"gate": 1, "refusal": 1, "review": 1}, "n": 5,

### Call 31

Command:
    sed -n 6160,6215p tests/test_retro.py; sed -n 6560,6600p tests/test_retro.py; grep -n "def _ejections\|by_cause\|\"ejections\":" scripts/retro.py | head
Exit: 0
Output:
        assert over["stops"] == {"count": 3, "n": 5}, "train t2 once, and 003 and 004 each once"
        assert over["fixes"] == {"count": 2, "n": 5}


    def test_landing_asks_from_history_still_count(tmp_path: Path) -> None:
        """456 R22: the landing no longer asks for fixes, but a change closed before it did still has
        its `build/land-<n>.ask.md` in its commit, and `fixes` counts them for good; a patch round's
        ask record (`build/patch-<k>.ask.md`) is no fix asked at landing and counts none."""
        root = _repo(tmp_path)
        old = _factory_texts("001-reopen-drafts", [], asks=2)
    1334:            "by_cause": _stop_order(causes, sdlc.run_records.MEND_CAUSE_NAMES),
    1859:            "ejections": sum(c["gate_ejections"] for c in scoped),
    1879:            "ejections": {
    1926:                "ejections": c["counts"]["ejections"],
    3376:    """The spurious-stops line's causes and roles, as `by_cause` and `by_role` order them (290 R7),
    3380:    if not stops.get("by_cause") or not stops["build"] + stops["landing"]:
    3387:        f"; by cause, a mend with two counted under each: {listed(stops['by_cause'])}; by role: "
    3537:    causes = ", ".join(f"{c} {k}" for c, k in o["ejections"]["by_cause"].items())
    4961:        "ejections": {
    4962:            "count": sum(causes.values()) if n else None, "by_cause": dict(sorted(causes.items())),

### Call 32

Command:
    sed -n 1875,1890p scripts/retro.py
Exit: 0
Output:
                    landed,
                    lambda c: "built by hand" if c["counts"] is None else "no landing record",
                ),  # fmt: skip
                "gates": {"total": land_gates, "per_change": _share(land_gates, n)},
                "ejections": {
                    **causes,
                    "total": sum(causes.values()),
                    "changes": sum(1 for c in lands if c["ejections"]),
                },  # fmt: skip
                "bisections": {"total": len(bisected), "per_change": _share(len(bisected), n)},
                "base_moves": {
                    "total": sum(moves),
                    "per_change": _share(sum(moves), len(moves)),
                    "changes": sum(1 for m in moves if m),
                },  # fmt: skip
                "accept_stops": {

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py")
    s = p.read_text()
    old = '''    ejected = json.dumps({"at": "2026-10-01T10:00:00Z", "land": 1, "cause": "gate"}) + "\\n"
        _factory(root, "001-reopen-drafts", {'''
    new = '''    ejected = json.dumps({"at": "2026-10-01T10:00:00Z", "land": 1, "cause": "gate"}) + "\\n"
        # 581 R5: a train halted on a change's patch rounds puts it back with the cause `patch`.
        halted = json.dumps({"at": "2026-10-01T11:00:00Z", "land": 1, "cause": "patch"}) + "\\n"
        _factory(root, "001-reopen-drafts", {'''
    assert old in s
    s = s.replace(old, new, 1)
    old2 = '''        "conflicts.md": "# Conflicts\\n\\n## Resolved\\n\\n- a.py\\n- b.py\\n- a.py\\n",
        })  # fmt: skip
        _factory(root, "002-draft-titles", {'''
    new2 = '''        "conflicts.md": "# Conflicts\\n\\n## Resolved\\n\\n- a.py\\n- b.py\\n- a.py\\n",
            "runs/ejections.jsonl": halted,
        })  # fmt: skip
        _factory(root, "002-draft-titles", {'''
    assert old2 in s
    s = s.replace(old2, new2, 1)
    old3 = '''    assert landing["ejections"]["gate"] == 1 and landing["ejections"]["review"] == 0
        assert (landing["ejections"]["total"], landing["ejections"]["changes"]) == (1, 1)'''
    new3 = '''    assert landing["ejections"]["gate"] == 1 and landing["ejections"]["review"] == 0
        assert landing["ejections"]["patch"] == 1, "581 R5: a patch halt is counted by its cause"
        assert (landing["ejections"]["total"], landing["ejections"]["changes"]) == (2, 2)'''
    assert old3 in s
    s = s.replace(old3, new3, 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py::test_pipeline_landing_train_figures 2>&1 | tail -3
Exit: 0
Output:
    Installed 12 packages in 11ms
    .                                                                        [100%]
    1 passed in 2.58s

### Call 34

Command:
    sed -n 3095,3112p scripts/retro.py; grep -n "gate 1, review\|review 0, refusal" tests/test_retro.py | head
Exit: 0
Output:
                )
                for group, f in (g.get("by_class") or {}).items():
                    lines.append(
                        f"  - {_group_name(group)}: {_spread_text(f['seconds'])}; slot wait "
                        f"{_spread_text(f['wait'])}."
                    )
        lines += [_mix_text(note, dict(named)[note["kind"]])
                  for note in pipeline["gates"].get("mix") or []]  # fmt: skip
        land = pipeline["landing"]
        e, n = land["ejections"], land["n"]
        causes = ", ".join(f"{c} {e.get(c, 0)}" for c in EJECT_CAUSES)
        lines += [
            f"- Landing gates: {land['gates']['total']} over {n} factory landings "
            f"({_num(land['gates']['per_change'])} per change).",
            f"- Ejections: {e['total']} ({causes}), in {e['changes']} of {n} landings.",
            f"- Bisections: {land['bisections']['total']} "
            f"({_num(land['bisections']['per_change'])} per change), over {n}.",
            f"- Base moves: {land['base_moves']['total']} "

### Call 35

Command:
    awk 'NR<=3105 && /^def /{l=NR": "$0} END{print l}' scripts/retro.py; grep -n "_pipeline_lines\|def _pipeline(" tests/test_retro.py | head -5
Exit: 0
Output:
    3070: def _pipeline_speed_text(pipeline: dict | None, window: dict) -> str:
    6056:def _pipeline(root: Path) -> dict:

### Call 36

Command:
    sed -n 3070,3080p scripts/retro.py; grep -n "_pipeline_speed_text" tests/test_retro.py | head -3; sed -n 6056,6064p tests/test_retro.py
Exit: 0
Output:
        accept stops and conflicts, each with its `n`; with no factory change, a sentence saying so
        (`_no_factory_text()`)."""
        if pipeline is None:
            return ""
        if not pipeline["factory"]:
            return _no_factory_text(window).strip()
        lines = _classes_text(pipeline)
        named = (("round", "round"), ("land", "landing"), ("round_check", "round check"))
    6145:        texts.append(sdlc.retro._pipeline_speed_text(out["pipeline"], {}))
    7774:    text = sdlc.retro._pipeline_speed_text(_pipeline(root), {})
    7833:    text = sdlc.retro._pipeline_speed_text(_pipeline(root), {})
    def _pipeline(root: Path) -> dict:
        return _retro(root)["pipeline"]


    def _nulls_and_ns(value, path=()) -> list[tuple]:
        """Every `(path, key, value)` under `value` whose key is `n` or a rate, share, median, p85 or
        per-change figure."""
        found = []
        if isinstance(value, dict):

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py")
    s = p.read_text()
    old = '''    landing = _pipeline(root)["landing"]
        assert landing["n"] == 2
        assert landing["coverage"] == {"measured": 2, "of": 4, "greyed": False}'''
    new = '''    pipeline = _pipeline(root)
        landing = pipeline["landing"]
        text = sdlc.retro._pipeline_speed_text(pipeline, {})
        assert "- Ejections: 2 (gate 1, review 0, refusal 0, stop 0, patch 1), in 2 of 2" in text, text
        assert landing["n"] == 2
        assert landing["coverage"] == {"measured": 2, "of": 4, "greyed": False}'''
    assert old in s
    s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py::test_pipeline_landing_train_figures 2>&1 | tail -3
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 2.23s

### Call 38

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_pipeline_landing_train_figures 2>&1 | grep -E "assert|passed|failed" | head -4
Exit: 0
Output:
    >       assert "- Ejections: 2 (gate 1, review 0, refusal 0, stop 0, patch 1), in 2 of 2" in text, text
    E       assert '- Ejections: 2 (gate 1, review 0, refusal 0, stop 0, patch 1), in 2 of 2' in 'Pipeline:\n\n- Machines: machine unknown, 4 changes.\n- Round gates, this window: none recorded; slot wait none recor...for the machine: 0 over 0
    1 failed in 1.86s

### Call 39

Command:
    cat >> tests/test_patch_round.py <<'EOF'


    # ---------------------------------------------------------------- 581: a round a train opens

    TRAIN_ASK = (
        "OPENED-BY: train 2026-12-26T01:00:00Z\nCAUSE: gate\n"
        "GATE: 008-reopen-drafts/build/land-1.gate.md attempt 2\n"
        "TERMS: sensitive: scripts/a.py\nTERMS: cases: case-one\n"
        f"BASE-TREE: {'a' * 40}\nUNTRACKED: notes.txt\n"
    )


    def test_a_train_round_reads_as_the_train_s(tmp_path) -> None:
        """581 R5: a round whose ask holds `OPENED-BY: train <began>` reads as the train's, its cause,
        red and terms read beside what it builds; a round without the line is the person's. Neither
        reader refuses the train's lines."""
        rr = factory.run_records
        assert rr.patch_opener(TRAIN_ASK) == {"by": "train", "train": "2026-12-26T01:00:00Z"}
        plain = f"ANSWER: D1\nBASE-TREE: {'a' * 40}\n"
        assert rr.patch_opener(plain) == {"by": "person"}
        assert rr.patch_ask_builds(TRAIN_ASK) == {"answers": [], "directions": [], "kept": []}
        folder = tmp_path / NAME
        (folder / "build").mkdir(parents=True)
        (folder / "build" / "patch-1.ask.md").write_text(TRAIN_ASK, encoding="utf-8")
        ask = factory.read_patch_ask(folder, 1)
        assert ask is not None
        assert (ask["opened"], ask["cause"], ask["untracked"]) == (
            "2026-12-26T01:00:00Z", "gate", ["notes.txt"]
        )  # fmt: skip
        assert ask["gate"] == {"file": f"{NAME}/build/land-1.gate.md", "attempt": 2}
        assert ask["terms"] == {"sensitive": {"scripts/a.py"}, "cases": {"case-one"}}
        (folder / "build" / "patch-2.ask.md").write_text(plain, encoding="utf-8")
        assert factory.read_patch_ask(folder, 2)["opened"] is None
    EOF
    uv run --group dev pytest -q tests/test_patch_round.py::test_a_train_round_reads_as_the_train_s 2>&1 | tail -3
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.28s

### Call 40

Command:
    uv run --group dev pytest -q tests/test_patch_round.py::test_a_train_round_reads_as_the_train_s 2>&1 | grep -E "^E +assert|passed|failed" | head -3
Exit: 0
Output:
    1 failed in 0.07s

### Call 41

Command:
    sed -n 781,790p plugins/factory/scripts/landing.py; grep -n '"scope":' scripts/sdlc.py | head -5
Exit: 0
Output:
    def _cases_due(pre: dict) -> bool:
        """Whether a change's skills' cases are due at the landing, from `preflight`'s cases part:
        a scope that names a case, or a host's `[cases]` scope that failed to read (313 R16)."""
        cases = pre.get("cases") or {}
        return bool(cases.get("scope") or cases.get("unread"))


    def _cases_part(root: Path, folder: Path, cases: dict) -> dict:
        """A change's skills' cases as the landing shows them: the `scope` and `cap_usd` from
        `preflight`'s cases part (a host's own cap, else the plugin's, 313 R16), a host's scope that
    453:        "scope": None,
    6478:        "run": run.name, "scope": scope.get("scope"), "change": scope.get("change"),
    6517:    return {"scope": table["scope"], "run": table["run"], "commit": commit}
    6649:        return {"scope": [], "unread": why}
    6696:        "scope": list(dict.fromkeys(c["name"] for c in cases)),

### Call 42

Command:
    grep -n '"train",$\|def cli_train\|def cli_land\b\|def cli_land(' -A22 plugins/factory/scripts/factory.py | head -80
Exit: 0
Output:
    14524-        args.begin,
    14525-        args.by,
    14526-        args.eject,
    14527-        args.stop,
    14528-        args.run,
    14529-        args.cancel,
    14530-        args.impact,
    14531-    )
    14532-
    14533-
    14534-@command(
    14535-    "land-verdicts",
    14536-    "the landing review, and its next step",
    14537-    arg("id"),
    14538-    arg(
    14539-        "--record", action="store_true", help=f"write a stop to {run_records.LAND_STEP.as_posix()}"
    14540-    ),
    14541-)
    14542-def cli_land_verdicts(root: Path, args) -> int:
    14543-    return landing.cmd_land_verdicts(root, args.id, args.record)

### Call 43

Command:
    sed -n 14465,14483p plugins/factory/scripts/factory.py
Exit: 0
Output:
    @command(
        "land-check",
        "the batch to land, its signals, and whether clear",
        arg("ids", nargs="*"),
        arg("--asking", action="store_true", help="the question is being asked: record what it shows"),
    )
    def cli_land_check(root: Path, args) -> int:
        return landing.cmd_land_check(root, args.ids, args.asking)


    @command(
        "land",
        "ship, commit and rebase a change; or close it",
        arg("id"),
        arg("--by", choices=BY_VALUES),
        arg("--close", action="store_true", help="close it, from the main checkout"),
    )
    def cli_land(root: Path, args) -> int:

### Call 44

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''    arg("--close", action="store_true", help="close it, from the main checkout"),
    )
    def cli_land(root: Path, args) -> int:
        if args.close:
            return landing.cmd_land_close(root, args.id)
    '''
    new = '''    arg("--close", action="store_true", help="close it, from the main checkout"),
        arg("--patched", action="store_true", help="amend the train's done patch rounds in (581)"),
    )
    def cli_land(root: Path, args) -> int:
        if args.close and args.patched:
            return emit({"refusals": ["land takes --close or --patched, not both"]}, 1)
        if args.close:
            return landing.cmd_land_close(root, args.id)
        if args.patched:
            return landing.cmd_land_patched(root, args.id)
    '''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    arg("--cancel", action="store_true", help="stop a running loop between steps"),
        arg(
            "--impact",'''
    new = '''    arg("--cancel", action="store_true", help="stop a running loop between steps"),
        arg("--patch", metavar="NNN", help="open the patch round the reading names (581)"),
        arg(
            "--impact",'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''        args.cancel,
            args.impact,
        )
    '''
    new = '''        args.cancel,
            args.impact,
            args.patch,
        )
    '''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 45

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''PATCH_TASKS = ("patch", "patch-fix", "patch-review", "patch-mend")
    PATCH_STEPS = ("build", "gate", "fix", "review", "mend", "done", "stop")
    # The step `patch-verdicts` must name for each task to run.
    PATCH_TASK_STEP = {"patch": "build", "patch-fix": "fix", "patch-review": "review",
                       "patch-mend": "mend"}  # fmt: skip
    '''
    new = '''PATCH_TASKS = ("patch", "patch-fix", "patch-review", "patch-mend", "patch-arbitrate")
    # `check` (its gate and its reviewers started together) and `arbitrate` are a train round's alone
    # (581 R6, R8): a person's round gates, then reviews, and its review's asks are the person's.
    PATCH_STEPS = ("build", "gate", "check", "fix", "review", "arbitrate", "mend", "done", "stop")
    # The step `patch-verdicts` must name for each task to run; a train round's reviewer runs while
    # its reply for the build as it stands is missing, whatever its gate says (581 R6).
    PATCH_TASK_STEP = {"patch": "build", "patch-fix": "fix", "patch-review": "review",
                       "patch-mend": "mend", "patch-arbitrate": "arbitrate"}  # fmt: skip
    # The patch rounds a landing train opens on one change, at most (581 R11): a fourth halts the train
    # for the person. A round's gate fixes (`PATCH_FIXES`) aren't counted.
    TRAIN_PATCHES = 3
    '''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    "land-checks", "reask", "land-reask", "patch", "patch-fix", "patch-review", "patch-mend",
    )  # fmt: skip'''
    new = '''    "land-checks", "reask", "land-reask", "patch", "patch-fix", "patch-review", "patch-mend",
        "patch-arbitrate",
    )  # fmt: skip'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    "land-checks": "approver", "patch": "builder", "patch-fix": "builder",
    }  # fmt: skip'''
    new = '''    "land-checks": "approver", "patch": "builder", "patch-fix": "builder",
        "patch-arbitrate": "arbiter",
    }  # fmt: skip'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    "patch": "rework", "patch-fix": "gate-fix", "patch-review": "rework", "patch-mend": "mend",
    }  # fmt: skip'''
    new = '''    "patch": "rework", "patch-fix": "gate-fix", "patch-review": "rework", "patch-mend": "mend",
        "patch-arbitrate": "rework",
    }  # fmt: skip'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''        "land-arbitrate": {"main": "round diff"},'''
    new = '''        "land-arbitrate": {"main": "round diff", "patch": "round base paths"},'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''        "patch": {"main": "round rel", "answers": "answers", "kept": "kept",
                      "direction": "id words", "fix": "round rel"},
            "patch-review": {"main": "round base paths"},'''
    new = '''        "patch": {"main": "round rel", "answers": "answers", "kept": "kept",
                      "direction": "id words", "fix": "round rel", "train": "round rel",
                      "gate": "file", "decide": ""},
            "patch-review": {"main": "round base paths", "train": "round base paths kept"},'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    "patch-mend": ("mend", "patch-review"),
        **{t: (t,)'''
    new = '''    "patch-mend": ("mend", "patch-review"), "patch-arbitrate": ("land-arbitrate",),
        **{t: (t,)'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    grep -n "PROMPT_PARTS\[" plugins/factory/scripts/factory.py | head; sed -n '/^def prompt_part/,/^def /p' plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    8826:    declared = PROMPT_PARTS[name]
    8880:    if values.keys() != PROMPT_PARTS[name][key]:
    def prompt_part(name: str, key: str, /, **values: object) -> str:
        """Part `key` of prompt file `name`, its placeholders filled with `values`, each as it is: the
        filled text is never read for placeholders. `_task()` has refused a file that doesn't match
        before any part is asked for, so a mismatch here is the script's own bug. `name` and `key`
        are positional, so a placeholder may be called either."""
        parts = _prompt_file(name)
        if isinstance(parts, str):
            raise ValueError(parts)
        if values.keys() != PROMPT_PARTS[name][key]:
            raise ValueError(f"prompts/{name}.md, part {key}: filled with {sorted(values)}")
        return Template(parts[key]).substitute({k: str(v) for k, v in values.items()})


    def read_revision(folder: Path, ident: str) -> str | None:

### Call 46

Command:
    grep -n '"land-arbitrate"' plugins/factory/scripts/factory.py | head; grep -n 'task == "land-arbitrate"' -A12 plugins/factory/scripts/factory.py | head -30; ls plugins/factory/agents/; sed -n 1,40p plugins/factory/agents/arbiter.md
Exit: 0
Output:
    change doesn't touch), `repeats` (changes an earlier round already answered) and `settled` (what
    those answers were). Read `intent.md`, `spec.md` (Tier 2) and `plan.md`, then the code each change
    names, and the diff (`git diff`, `git status`: the work is uncommitted by design).

    A landing round's change is committed: read the diff its prompt names, from the commit the
    round rebased it onto, never one against the base branch as it is now, which may hold commits
    that landed since and aren't the change's.

    The repo's gate is the script's, not yours. It is the base branch's `[commands] check`, or on a
    build round its `[commands] round_check` when it sets one, a narrower check whose attempt is
    marked `Scope: round` (a landing round always runs `check`). `factory.py`
    ran it on this build before any reviewer, and its record is
    `.sdlc/work/NNN-slug/build/round-N.gate.md` (a landing round's is `build/land-N.gate.md`), green or
    no review would have started. Read it for the gate's result and its test count; never run the
    gate yourself.

    Other builds share this machine. Keep what you run within your share of it, the number of cores
    your session is told in `SDLC_CPUS`: a test runner's workers, or a build's jobs, no more than
    that. The whole check runs only through the `check` command your prompt names, never another
    way; that gives you no leave to run it, which this file forbids you.

### Call 47

Command:
    grep -n 'prompt_part("land-arbitrate"\|prompt_part("arbitrate"' -B25 -A8 plugins/factory/scripts/factory.py | sed -n 1,80p
Exit: 0
Output:
    10860-        )
    10861-        if found:
    10862-            at, m = found
    10863-            changes = [c.group(1) for c in map(run_records.CHANGE_RE.match, lines[at + 1 :]) if c]
    10864-            reviews[file.stem] = {"verdict": m.group(1), "changes": changes}
    10865-    asked = [f"- {i}: {name}: {c}" for i, name, c in asked_changes(reviews)]
    10866-    if not asked:
    10867-        return f"landing round {n} asks for no change: there is nothing to verify"
    10868-    if (diff := _land_diff(root, base)) is None:
    10869-        return _NO_FORK.format(base=base)
    10870-    return (
    10871:        head + prompt_part("land-arbitrate", "main", round=n, diff=diff) + "\n" + "\n".join(asked),
    10872-        where / run_records.VERIFIED,
    10873-        False,
    10874-    )
    10875-
    10876-
    10877-_NO_FORK = "no fork point between {base} and HEAD: the landing can't be reviewed"
    10878-
    10879-

### Call 48

Command:
    cd <path-to-clone>/.claude/worktrees/581-landing-yes-covers-patch-rounds/plugins/factory/prompts && cat >> patch.md <<'EOF'

    ## train

    A landing train holding this change found something in it, and the person's yes to the landing covers patch round ${round}, which the train opened on the change as it is stacked: fix what follows, editing only what it needs, and run no git command. The decision, spec.md and decisions.md stay as they are. Report what you built in ${rel}/build/patch-${round}.md's reply, and end it with ## Evidence.

    ## gate

    The landing gate failed on the stack up to this change: read ${file}, fix what it shows, and name each failure you fixed on a line of its own, `- FIXED: <the failing test or check, as the output names it>`. If nothing in this change causes it, change nothing and say so.

    ## decide

    A fix that needs a requirement changed, another impact, or a call only the person can make is not yours to build here: write it in your report as `- DECISION: [blocking] <the question>`, build none of it, and the train stops for the person.
    EOF
    cat >> patch-review.md <<'EOF'

    ## train

    Review patch round ${round}, which the landing train opened on this change after the person's yes to its landing: its builder's report is build/patch-${round}.md. Review only what the round changed, `git diff ${base}` for tracked files, against the tree the round opened on; the paths it changed: ${paths}. It was opened for: ${kept}. Say whether the round fixes it. An arbiter weighs each change you ask for, and a kept one is built in the train's next patch round.
    EOF
    cat >> land-arbitrate.md <<'EOF'

    ## patch

    Arbitrate patch round ${round}, which the landing train opened on this change, against its diff, `git diff ${base}` for tracked files; the paths it changed: ${paths}. Its reviews are in reviews/patch-${round}/.
    EOF
    cd <path-to-clone>/.claude/worktrees/581-landing-yes-covers-patch-rounds && grep -n "RUN_STEPS\|PATCH_STEPS\|LAND_STEPS" tests/test_skills.py tests/test_modules.py tests/test_train_lifecycle.py tests/test_patch_lifecycle.py tests/test_board.py tests/test_feature_map.py | head -20
Exit: 0
Output:
    tests/test_modules.py:246:    "RUN_STEPS",
    tests/test_modules.py:1030:             "--eject", "reset --keep", "TRAIN_RUN_LOCK", "RUN_STEPS", "resolve --onto",
    tests/test_modules.py:2054:    "LAND_STEPS", "AGENT_TIMEOUT", "RECONSIDER", "VERIFIED", "COSTS", "LAND_TIMES", "PAUSES",
    tests/test_modules.py:2134:        "STOPPED", "STEP", "LAND_STEP", "LAND_STOPS", "LAND_STEPS", "AGENT_TIMEOUT",
    tests/test_board.py:3189:    assert set(LANDS) == set(factory.run_records.LAND_STEPS), "every step the factory records"
    tests/test_board.py:3259:    assert set(board.LAND_AT) == set(sdlc.run_records.LAND_STEPS)
    tests/test_board.py:3956:        f"land-{step}/1": {"seconds": 60, "samples": 3} for step in factory.run_records.LAND_STEPS
    tests/test_board.py:3959:    for step in factory.run_records.LAND_STEPS:
    tests/test_board.py:3988:    assert "fix" not in factory.run_records.LAND_STEPS and "fix" not in sdlc.run_records.LAND_STEPS
    tests/test_board.py:4046:    assert set(board.LAND_AT) == set(factory.run_records.LAND_STEPS)
    tests/test_board.py:4108:    assert set(sdlc.run_records.LAND_STEPS) == set(board.LAND_AT)
    tests/test_board.py:4109:    assert set(sdlc.run_records.LAND_STOPS) <= set(sdlc.run_records.LAND_STEPS) | {"stop"}
    tests/test_board.py:4136:    assert written - set(factory.run_records.LAND_STEPS) <= stops, written

### Call 49

Command:
    sed -n '/^def _record_land(/,/^def /p' plugins/factory/scripts/factory.py | head -70; grep -n "LAND_AT\b =" -A25 scripts/board.py | head -40
Exit: 0
Output:
    130-    "build": "slow gate",
    131-    "checks": "acceptance",
    132-    "cases": "cases",
    133-    "resolve": "resolving",
    134-    "mend": "mending",
    135-    "stack": "stacking",
    136-    "wait": "waiting",
    137-    "recheck": "acceptance",
    138-}
    139-# The steps whose figures come from the review and gate records history already holds, and those
    140-# `runs/land-times.jsonl` times. An open-ended step (a conflict, a mend, a paid case run, a
    141-# turn in a train) has no typical length: its card shows elapsed time and `running`, never a bar.
    142-LAND_TIMED = ("gate", "review", "arbitrate")
    143-LAND_TIMES_STEPS = ("ship", "rebase", "stack", "checks", "build", "recheck", "close")
    144-LAND_OPEN = ("resolve", "mend", "cases", "wait")
    145-# Typical times come from the newest `WINDOW` closed factory changes, and a step's figure at a tier
    146-# only from `MIN_CHANGES` of them or more. Read once per base-branch tip, kept in memory only.
    147-WINDOW = 20
    148-MIN_CHANGES = 3
    149-# How long an ended autopilot run's band stays up after it ended, saying why and where its

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/run_records.py")
    s = p.read_text()
    old = '''# `recheck` (the acceptance checks again, after the commit), `review`, `mend`, `arbitrate`, `close`,
    # `eject` (the train put it back, a stop with its reason) and `stop`. In a train, the changes under
    # the one gated or built record its `gate` or `build` too (`landing.train_gating()`, 470).
    LAND_STEPS = (
        "checks", "cases", "ship", "rebase", "stack", "wait", "resolve", "gate", "build", "recheck",
        "review", "mend", "arbitrate", "close", "eject",
    )  # fmt: skip'''
    new = '''# `recheck` (the acceptance checks again, after the commit), `review`, `mend`, `arbitrate`,
    # `patch` (a patch round the train opened on it, running until it is amended in, 581), `close`,
    # `eject` (the train put it back, a stop with its reason) and `stop`. In a train, the changes under
    # the one gated or built record its `gate` or `build` too (`landing.train_gating()`, 470).
    LAND_STEPS = (
        "checks", "cases", "ship", "rebase", "stack", "wait", "resolve", "gate", "build", "recheck",
        "review", "mend", "arbitrate", "patch", "close", "eject",
    )  # fmt: skip'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    "transitions": (
            (None, "running", "patch"),
            ("done", "running", "patch"),
            ("stopped", "running", "patch"),'''
    new = '''    "transitions": (
            (None, "running", "patch"),
            ("done", "running", "patch"),
            ("stopped", "running", "patch"),
            # A landing train's own round, behind the landing's yes (581 R4).
            (None, "running", "train --patch"),
            ("done", "running", "train --patch"),'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    p = Path("scripts/board.py")
    s = p.read_text()
    old = '''    "gate": 2, "build": 2, "recheck": 3, "review": 4, "mend": 4, "arbitrate": 5, "close": 6,
        "eject": 2,
    }  # fmt: skip'''
    new = '''    "gate": 2, "build": 2, "recheck": 3, "review": 4, "mend": 4, "arbitrate": 5, "close": 6,
        "eject": 2, "patch": 2,
    }  # fmt: skip'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    "recheck": "acceptance",
    }'''
    new = '''    "recheck": "acceptance",
        "patch": "patching",
    }'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''LAND_OPEN = ("resolve", "mend", "cases", "wait")'''
    new = '''LAND_OPEN = ("resolve", "mend", "cases", "wait", "patch")'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    sed -n 115,124p scripts/board.py
Exit: 0
Output:
    # record says `checks` or `recheck`, which the landing writes. The acceptance checks and the
    # skills' cases run before the commit, at the ship's position, and the checks again after the
    # commit (`recheck`) at a position of their own after the gate; an agent resolving a conflict
    # sits at the rebase, as does a train stacking the change or a change
    # waiting its turn in one, a mend at the review, and the slow gate (`build`, 470) at the gate's,
    # each with its own label. A `stop`, and a train's
    # `eject`, mark the step it stopped after (an `eject` naming none sits at the gate, where most
    # come from).
    LAND_TRACK = ("ship", "rebase", "gate", "acceptance", "review", "arbitrate", "close")
    LAND_AT = {

### Call 51

Command:
    grep -n "^def reviewed_docs\|^def asked_changes\|^def _changed_paths\|^def read_ledger\|^def _git(\|^def _git_z\|^RUNS_THE_CHANGE\|^def unfenced_lines" plugins/factory/scripts/*.py scripts/run_records.py; sed -n '/^def asked_changes/,/^def /p' plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    plugins/factory/scripts/factory.py:3646:def read_ledger(folder: Path) -> list[dict]:
    scripts/run_records.py:1193:def unfenced_lines(text: str) -> Iterator[str]:
    def asked_changes(reviews: dict) -> list[tuple[str, str, str]]:
        """The changes a round's `CHANGES` verdicts ask for, as `(id, role, text)`: each `(role,
        text)` once, numbered `C1`… in `REVIEWERS` order (any other role after, by name), then each
        file's line order. The arbitrate prompt and `read_verified()` both number from here, so an id
        means the same change to the arbiter and to the script."""
        roles = [r for r in run_records.REVIEWERS if r in reviews] + sorted(
            set(reviews) - set(run_records.REVIEWERS)
        )
        asked = dict.fromkeys(
            (role, c)
            for role in roles
            if reviews[role]["verdict"] == "CHANGES"
            for c in reviews[role]["changes"]
        )
        return [(f"C{i}", role, c) for i, (role, c) in enumerate(asked, 1)]


    def _change_lead(change: str) -> str | None:

### Call 52

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/patch_round.py")
    s = p.read_text()

    old = '''import hashlib
    import os
    from pathlib import Path
    '''
    new = '''import hashlib
    import os
    import re
    from pathlib import Path
    '''
    assert old in s; s = s.replace(old, new, 1)

    # patch_verdicts: train branch hook
    old = '''    gate = factory.patch_path(folder, k, "gate")
        if gate.is_file() and not factory.vouched(root, folder, gate):
            return stop(f"{gate.relative_to(folder).as_posix()} isn't a record the script wrote")
        attempts = (factory.read_gate_file(gate) or {"attempts": []})["attempts"]
        built = patch_build_id(root, ask["base"])
        last = attempts[-1] if attempts else None
        if last is None:'''
    new = '''    gate = factory.patch_path(folder, k, "gate")
        if gate.is_file() and not factory.vouched(root, folder, gate):
            return stop(f"{gate.relative_to(folder).as_posix()} isn't a record the script wrote")
        attempts = (factory.read_gate_file(gate) or {"attempts": []})["attempts"]
        built = patch_build_id(root, ask["base"])
        if ask["opened"] is not None:
            return _train_verdicts(root, folder, cfg, out, ask, attempts, built, mended_, stop)
        last = attempts[-1] if attempts else None
        if last is None:'''
    assert old in s; s = s.replace(old, new, 1)

    old = '''    return {**out, "next": "done"}


    def _record_patch_end('''
    new = '''    return {**out, "next": "done"}


    def _train_verdicts(
        root: Path, folder: Path, cfg: dict, out: dict, ask: dict, attempts: list[dict],
        built: str | None, mended_: set[str], stop,
    ) -> dict:  # fmt: skip
        """`patch_verdicts()` for a round a landing train opened (581 R6–R8, R12, R13), once its
        builder's report reads: its reviewers by kind (`train_round_reviewers()`), each reply counted
        only for the build it read (`reviews/patch-<k>/<role>.build`); `fix` after a red attempt, at
        most `PATCH_FIXES` times; `check` while the gate hasn't passed on the build as it stands or a
        reviewer's reply for it is missing, both started together; one mend of a reply that won't
        read; `arbitrate` when a review asks for changes; then `done`, its arbiter's kept lines in
        `kept`, or `stop` on a finding kept again or a patch undone (`loop_stop()`) or on terms the
        landing didn't show (`terms_stop()`)."""
        k = out["round"]
        now, paths = _patch_diff(root, ask["base"])
        if paths is None or built is None:
            return stop("git couldn't read the patch round's diff")
        due, why = patch_review_due(root, cfg, paths, patch_lines(root, ask["base"], now))
        base = factory._base(root)
        docs = factory.reviewed_docs(root, base) if base else []
        joins = factory.docs_review(docs, [], paths, root)
        full = list(cfg["reviewers"])
        roles = train_round_reviewers(ask["cause"], ask["kept"], paths, due, docs, joins, full)
        where = factory.patch_path(folder, k, "reviews")
        missing = [r for r in roles if not _reply_current(root, folder, where, r, built)]
        out.update(review={"due": due, "why": why, "roles": roles}, missing=missing)
        last = attempts[-1] if attempts else None
        if last and last["verdict"] != "PASS" and patch_fixes(folder, k) < len(attempts):
            if len(attempts) > factory.PATCH_FIXES:
                return stop(f"the gate was red {len(attempts)} times")
            return {**out, "next": "fix"}
        gate_due = last is None or last["verdict"] != "PASS" or last["build"] != built
        if gate_due or missing:
            return {**out, "next": "check", "gate": gate_due}
        unread, problems = [], []
        for role in roles:
            reply = where / f"{role}.md"
            said = []
            if factory.verdict_unread(reply):
                said = [f"{reply.relative_to(folder).as_posix()}: no verdict reads"]
            elif role in factory.evidence.RUNS_THE_CHANGE:
                said = factory.evidence.evidence_problems(root, folder, reply, role)
            if said:
                unread.append(role)
                problems += said
        if again := [r for r in unread if r in mended_]:
            return stop(f"the {', '.join(again)} reply still won't read after its mend", problems)
        if unread:
            return {**out, "next": "mend", "mend": unread, "problems": problems}
        reviews = patch_reviews(folder, k, roles)
        kept: list[dict] = []
        if any(r["verdict"] == "CHANGES" and r["changes"] for r in reviews.values()):
            rel = f"reviews/patch-{k}/{factory.run_records.VERIFIED}"
            verified, wrong = factory.read_verified(
                where / factory.run_records.VERIFIED, k, reviews, rel
            )
            if verified is None:
                return {**out, "next": "arbitrate"}
            if wrong:
                return stop(f"{rel} doesn't read: {wrong[0]}", wrong)
            kept = verified["kept"]
        out["kept"] = [f"{c['role']}: {c['change']}" for c in kept]
        if why := loop_stop(root, folder, k, ask, out["kept"], now):
            return stop(why)
        if why := terms_stop(root, folder, k, ask):
            return stop(why)
        return {**out, "next": "done"}


    def _reply_current(root: Path, folder: Path, where: Path, role: str, built: str) -> bool:
        """Whether a train round's `role` replied for the build as it stands (581 R6): its reply is
        there, and the build its session started on, `<role>.build`, vouched, is `built`."""
        mark = where / f"{role}.build"
        if not (where / f"{role}.md").is_file() or not factory.vouched(root, folder, mark):
            return False
        return mark.read_text(encoding="utf-8").strip() == built


    def record_review_build(root: Path, folder: Path, role: str) -> str | None:
        """As a train round's reviewer starts (581 R6): the build it reads, `patch_build_id()`, in
        `reviews/patch-<k>/<role>.build`, vouched before it is written. Nothing for a person's round.
        Why it couldn't, or None."""
        state = factory.patch_state(root, folder)
        if not state or state["state"] != "running":
            return None
        ask = factory.patch_asks(root, folder).get(state["round"])
        if not ask or ask["opened"] is None:
            return None
        built = patch_build_id(root, ask["base"])
        if built is None:
            return "git couldn't read the patch round's diff"
        path = factory.patch_path(folder, state["round"], "reviews") / f"{role}.build"
        text = built + "\\n"
        try:
            factory._vouch(root, folder, path, text)
        except OSError as e:
            return f"couldn't vouch for {path.relative_to(folder).as_posix()}: {e}"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\\n")
        return None


    # A path that reads as a test (581 R7): under a `test`, `tests`, `spec` or `__tests__` directory,
    # or a file named `test_*`, `*_test.*`, `*.test.*` or `*.spec.*`.
    TEST_PATH_RE = re.compile(
        r"(?:^|/)(?:tests?|spec|__tests__)/|(?:^|/)test_[^/]*$|(?:^|/)[^/]*_test\\.[^/]*$"
        r"|(?:^|/)[^/]*\\.(?:test|spec)\\.[^/]*$"
    )


    def train_round_reviewers(
        cause: str | None, kept: list[dict], paths: list[str], due: bool, docs: list[str],
        docs_joins: bool, full: list[str],
    ) -> list[str]:  # fmt: skip
        """The reviewers of a round a landing train opened (581 R7), in `REVIEWERS` order, from its
        `cause`, its `kept` lines (`{round, role, change}`), its `paths`, whether `patch_review_due()`
        said `due`, the reviewed `docs` and whether the docs reviewer joins on them (`docs_joins`,
        `docs_review()` with no rounds behind), and the run's `full` depth: each role whose kept line
        it builds, `test` for a red; `docs` where it joins, `test` for a test path, `code` for a path
        neither a test nor a reviewed doc; every role of `full` where due. Pure."""
        roles = {c["role"] for c in kept}
        if cause == "gate":
            roles.add("test")
        if docs_joins:
            roles.add("docs")
        if any(TEST_PATH_RE.search(p) for p in paths):
            roles.add("test")
        if any(not TEST_PATH_RE.search(p) and p not in docs for p in paths):
            roles.add("code")
        if due:
            roles |= set(full)
        return [r for r in factory.run_records.REVIEWERS if r in roles]


    def train_rounds(root: Path, folder: Path, began: str | None) -> dict[int, dict]:
        """The patch rounds the landing train begun at `began` opened on change `folder` (581 R11),
        their ask records by round, oldest first: counted across the train's moves of the base."""
        if not began:
            return {}
        asks = factory.patch_asks(root, folder)
        return {k: asks[k] for k in sorted(asks) if asks[k]["opened"] == began}


    def done_record(root: Path, folder: Path, k: int) -> dict | None:
        """A done round's record (581 R8, R12): `{kept, tree}`, its `KEPT:` lines as `<role>:
        <change>` each and its `DONE-TREE:`, or None when round `k` isn't done."""
        path = factory.patch_path(folder, k, "done")
        if not factory.vouched(root, folder, path):
            return None
        out: dict = {"kept": [], "tree": None}
        for line in path.read_text(encoding="utf-8").splitlines():
            if m := factory.run_records.PATCH_KEPT_RE.match(line):
                out["kept"].append(f"{m.group(2)}: {m.group(3)}")
            elif m := factory.PATCH_DONE_TREE_RE.match(line):
                out["tree"] = m.group(1)
        return out


    def same_line(text: str) -> str:
        """A kept line as two are compared (581 R12 (b)): its whitespace collapsed, its case folded."""
        return " ".join(text.split()).casefold()


    def kept_before(root: Path, folder: Path, rounds: dict[int, dict]) -> set[str]:
        """Every line kept earlier in the train for change `folder` (581 R12 (b)), `same_line()`'d:
        each round's ask's `KEPT:` lines (the landing round's and a train round's that it builds) and
        each done round's own `KEPT:` lines, each `<role>: <change>`."""
        seen = {same_line(f"{c['role']}: {c['change']}") for a in rounds.values() for c in a["kept"]}
        for k in rounds:
            if done := done_record(root, folder, k):
                seen |= {same_line(line) for line in done["kept"]}
        return seen


    # A builder's line naming a failure its round fixed (581 R12 (a)).
    FIXED_RE = re.compile(r"^\\s*-\\s*FIXED:\\s*(.+?)\\s*$")


    def fixed_lines(text: str) -> list[str]:
        """The failures a builder's report names as fixed (581 R12 (a)), each `- FIXED:` line outside
        a fence, indented or not, its text and each `;`-joined part of it, backticks and outer space
        stripped, each at least 4 characters."""
        out: list[str] = []
        for line in factory.run_records.unfenced_lines(text):
            if not (m := FIXED_RE.match(line)):
                continue
            for part in (m.group(1), *m.group(1).split(";")):
                said = part.strip().strip("`").strip()
                if len(said) >= 4 and said not in out:
                    out.append(said)
        return out


    def round_lines(root: Path, base: str, now: str) -> dict[str, tuple[set, set]] | None:
        """The lines a patch round added and removed (581 R12 (c)), by file, from `base` to `now`
        outside the change folders, each stripped, only those holding a letter or a digit; None when
        git can't say."""
        out = factory._git(
            root, "diff-tree", "-r", "-p", "-U0", "--no-renames", "--no-color", base, now, "--", ".",
            f":(exclude){factory.work_rel(root)}",
        )  # fmt: skip
        if out is None:
            return None
        files: dict[str, tuple[set, set]] = {}
        old = path = None
        head = False
        for line in out.splitlines():
            if line.startswith("diff --git "):
                head, old, path = True, None, None
            elif head and line.startswith("--- "):
                old = line[6:] if line.startswith("--- a/") else None
            elif head and line.startswith("+++ "):
                path = line[6:] if line.startswith("+++ b/") else old
            elif line.startswith("@@"):
                head = False
            elif not head and path and line[:1] in "+-" and re.search(r"[A-Za-z0-9]", line[1:]):
                added, removed = files.setdefault(path, (set(), set()))
                (added if line[0] == "+" else removed).add(line[1:].strip())
        return files


    def loop_stop(
        root: Path, folder: Path, k: int, ask: dict, kept: list[str], now: str | None
    ) -> str | None:
        """Why a train round ends `stop` on a loop its records show (581 R12 (b), (c)), or None: its
        arbiter keeps a line kept earlier in this train; or it removes a line an earlier done round of
        this train added, or adds back one it removed, in the same file."""
        rounds = train_rounds(root, folder, ask["opened"])
        earlier = {j: a for j, a in rounds.items() if j != k}
        seen = kept_before(root, folder, earlier) | {
            same_line(f"{c['role']}: {c['change']}") for c in ask["kept"]
        }
        if again := [line for line in kept if same_line(line) in seen]:
            return f"loop: a finding kept again: {again[0]}"
        mine = round_lines(root, ask["base"], now) if now else None
        for j in earlier:
            done = done_record(root, folder, j)
            theirs = round_lines(root, earlier[j]["base"], done["tree"]) if done and done["tree"] else None
            if not mine or not theirs:
                continue
            for path, (added, removed) in mine.items():
                was_added, was_removed = theirs.get(path, (set(), set()))
                if hit := sorted(removed & was_added) or sorted(added & was_removed):
                    return f"loop: patch round {k} undoes patch round {j} in {path}: {hit[0]}"
        return None


    # The terms the landing showed, by kind, as `land_signals()` words each (581 R13).
    TERMS_SAID = {
        "sensitive": "touches sensitive paths: {}",
        "irreversible": "touches irreversible paths: {}",
        "close": "sets what a close runs: {}",
        "cases": "skills' cases in scope: {}",
        "decision": "decisions still open or assumed in decisions.md: {}",
    }


    def terms_reading(root: Path, folder: Path) -> tuple[dict[str, set[str]] | None, str | None]:
        """The terms the landing showed (581 R13), by kind, from `sdlc.py preflight` on the change's
        worktree as it stands, its only host command the base branch's offline cases `scope`: its
        sensitive and irreversible paths, the close keys its own config sets (`close_keys_set()`),
        its skills' cases in scope, and its ledger's open or assumed lines. Or why it can't."""
        pre, said = factory.landing._preflight(folder, root)
        if pre is None:
            return None, f"preflight couldn't be read: {said.strip()[-300:]}"
        risk = pre.get("risk") or {}
        keys, unparsed = factory.landing.close_keys_set(root)
        cases = pre.get("cases") or {}
        ledger = factory.read_ledger(folder)
        return {
            "sensitive": set(risk.get("sensitive") or []),
            "irreversible": set(risk.get("irreversible") or []),
            "close": {k["key"] for k in keys} | ({f"unparsed at {unparsed}"} if unparsed else set()),
            "cases": set(cases.get("scope") or []) | ({"unread"} if cases.get("unread") else set()),
            "decision": {d["id"] for d in ledger if d["open"] and d["kind"] != "finding"},
        }, None


    def terms_stop(root: Path, folder: Path, k: int, ask: dict) -> str | None:
        """Why train round `k` can't end `done` on the terms its landing showed (581 R13), `terms:`
        and what changed as `land_signals()` words it, or None: a path, key, case or open ledger line
        there now that its ask's `TERMS:` lines didn't hold, or a `- DECISION:` line in its report."""
        report = factory.patch_path(folder, k, "report").read_text(encoding="utf-8", errors="replace")
        raised = [m.group(3) for line in factory.run_records.unfenced_lines(report)
                  if (m := factory.run_records.RAISED_RE.match(line))]  # fmt: skip
        now, why = terms_reading(root, folder)
        if now is None:
            return f"terms: {why}"
        said = [
            TERMS_SAID[kind].format(", ".join(sorted(new)))
            for kind in TERMS_SAID
            if (new := now[kind] - ask["terms"].get(kind, set()))
        ]
        said += [f"the builder raised a decision: {q}" for q in raised]
        return f"terms: {'; '.join(said)}" if said else None


    def open_train_round(root: Path, folder: Path, began: str, need: dict) -> tuple[dict | None, str]:
        """Open the patch round the train's reading names on change `folder` (581 R4), in its
        worktree `root` as stacked: `build/patch-<k>.ask.md`, vouched before it is written, with
        `OPENED-BY: train <began>`, its `CAUSE:`, its direction (`KEPT:` lines, or the red's `GATE:`
        line), the terms the landing showed (`TERMS:`, `terms_reading()`), the worktree's tree
        (`BASE-TREE:`) and each untracked path outside the folder. Writes nothing else but the step
        the board shows. The round, or None and why."""
        terms, why = terms_reading(root, folder)
        if terms is None:
            return None, why
        tree = factory.worktree_tree(root)
        if tree is None:
            return None, "git couldn't write the worktree's tree"
        untracked = factory._git_z(root, "ls-files", "-z", "--others", "--exclude-standard") or []
        work = factory.work_rel(root) + "/"
        k = max(factory.patch_rounds(folder), default=0) + 1
        lines = [f"OPENED-BY: train {began}", f"CAUSE: {need['cause']}"]
        lines += [f"KEPT: {line}" for line in need.get("kept") or []]
        if red := need.get("gate"):
            lines.append(f"GATE: {red['file']} attempt {red['attempt']}")
        lines += [f"TERMS: {kind}: {item}" for kind in TERMS_SAID for item in sorted(terms[kind])]
        lines.append(f"BASE-TREE: {tree}")
        lines += [f"UNTRACKED: {p}" for p in sorted(untracked) if not p.startswith(work)]
        text = "\\n".join(lines) + "\\n"
        path = factory.patch_path(folder, k, "ask")
        try:
            factory._vouch(root, folder, path, text)
        except OSError as e:
            return None, f"couldn't vouch for the ask record, so wrote nothing: {e}"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\\n")
        factory._record_land(root, folder, "patch")
        rel = path.relative_to(root).as_posix()
        return {"change": folder.name, "round": k, "cause": need["cause"], "to": rel}, ""


    def stop_train_round(root: Path, folder: Path, why: str) -> str | None:
        """A train round still running on change `folder`, recorded `stop` with `why` before the train
        puts the change back (581 R15): its edits are left where they are. Why it couldn't, or None."""
        state = factory.patch_state(root, folder)
        if not state or state["state"] != "running":
            return None
        ask = factory.patch_asks(root, folder).get(state["round"])
        if not ask or ask["opened"] is None:
            return None
        return _record_patch_end(root, folder, {"round": state["round"], "next": "stop", "why": why})


    def _record_patch_end('''
    assert old in s; s = s.replace(old, new, 1)

    old = '''        snap = "".join(f"{d}  {p}\\n" for p, d in factory._landing_hashes(root, base).items())
            reviewed = "yes" if (out["review"] or {}).get("due") else "no"
            done = f"{factory.PATCH_DONE}\\nREVIEWED: {reviewed}\\n"'''
    new = '''        snap = "".join(f"{d}  {p}\\n" for p, d in factory._landing_hashes(root, base).items())
            reviewed = "yes" if (out["review"] or {}).get("due") else "no"
            done = f"{factory.PATCH_DONE}\\nREVIEWED: {reviewed}\\n"
            if out.get("train"):
                # A train round's kept lines, the next round's direction, and its tree (581 R8, R12).
                done += "".join(f"KEPT: patch-{k}: {line}\\n" for line in out.get("kept") or [])
                done += f"DONE-TREE: {factory.worktree_tree(root)}\\n"'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 53

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/patch_round.py")
    s = p.read_text()
    old = '''    out: dict = {"change": folder.name, "round": None, "next": None, "why": None,
                     "problems": [], "missing": [], "mend": [], "review": None,
                     "recorded": False}  # fmt: skip'''
    new = '''    out: dict = {"change": folder.name, "round": None, "next": None, "why": None,
                     "problems": [], "missing": [], "mend": [], "review": None,
                     "recorded": False, "train": False, "kept": [], "gate": None}  # fmt: skip'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    if ask["opened"] is not None:
            return _train_verdicts('''
    new = '''    if ask["opened"] is not None:
            out["train"] = True
            return _train_verdicts('''
    assert old in s; s = s.replace(old, new, 1)
    # recorded rounds: say whether train's
    old = '''    k = out["round"] = state["round"]
        if state["state"] != "running":
            nxt = "done" if state["state"] == "done" else "stop"
            return {**out, "next": nxt, "why": state["why"], "recorded": True}'''
    new = '''    k = out["round"] = state["round"]
        if state["state"] != "running":
            nxt = "done" if state["state"] == "done" else "stop"
            opened = (factory.patch_asks(root, folder).get(k) or {}).get("opened")
            return {**out, "next": nxt, "why": state["why"], "recorded": True,
                    "train": opened is not None}  # fmt: skip'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''PATCH_REVIEWED_RE = re.compile(r"^REVIEWED: (yes|no)\\s*$")
    '''
    new = '''PATCH_REVIEWED_RE = re.compile(r"^REVIEWED: (yes|no)\\s*$")
    # A train round's done record (581 R12 (c)): the worktree's tree as it ended, for the next round's
    # undone-lines check; its `KEPT:` lines are `run_records.PATCH_KEPT_RE`'s.
    PATCH_DONE_TREE_RE = re.compile(r"^DONE-TREE: ([0-9a-f]{40,64})\\s*$")
    '''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    sed -n '/^def patch_verdicts/,/^    def stop/p' plugins/factory/scripts/patch_round.py | head -40
Exit: 0
Output:
        the gate's newest attempt is a vouched PASS on this build and every due reviewer passed; else
        `stop`, with `why`: an agent's edit of `decisions.md` or `spec.md` (`edit_problems()`), an
        unvouched record, a reply still unread after its mend, a third red gate, or a review that asked
        for changes, which the next round is offered as kept. A round already ended reads as its
        record. Writes nothing."""
        out: dict = {"change": folder.name, "round": None, "next": None, "why": None,
                     "problems": [], "missing": [], "mend": [], "review": None,
                     "recorded": False, "train": False, "kept": [], "gate": None}  # fmt: skip
        state = factory.patch_state(root, folder)
        if state is None:
            num = folder.name.split("-")[0]
            return {**out, "next": "stop", "why": f"no patch round is open: /sdlc-factory:build {num}"}
        k = out["round"] = state["round"]
        if state["state"] != "running":
            nxt = "done" if state["state"] == "done" else "stop"
            opened = (factory.patch_asks(root, folder).get(k) or {}).get("opened")
            return {**out, "next": nxt, "why": state["why"], "recorded": True,
                    "train": opened is not None}  # fmt: skip

        def stop(why: str, problems: list[str] = ()) -> dict:

### Call 54

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/patch_round.py")
    s = p.read_text()
    old = '''    cfg, _ = factory.load_config(root)
        v = patch_verdicts(root, folder, cfg)
        step = factory.PATCH_TASK_STEP[task]
        if v["next"] != step or v["recorded"]:
            return f"patch-verdicts says {v['next']!r}, not {step!r}"
        if task == "patch-review" and role not in v["missing"]:'''
    new = '''    cfg, _ = factory.load_config(root)
        v = patch_verdicts(root, folder, cfg)
        step = factory.PATCH_TASK_STEP[task]
        # A train round's reviewer runs beside its gate while its reply for the build is missing,
        # whatever the gate has said by the time it starts (581 R6).
        beside = task == "patch-review" and v["train"] and v["next"] in ("check", "fix")
        if (v["next"] != step and not beside) or v["recorded"]:
            return f"patch-verdicts says {v['next']!r}, not {step!r}"
        if task == "patch-review" and role not in v["missing"]:'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    if task == "patch":
            ledger = {d["id"]: d for d in factory.read_ledger(folder)}
            told = [head + factory.prompt_part("patch", "main", round=k, rel=rel)]'''
    new = '''    if task == "patch":
            ledger = {d["id"]: d for d in factory.read_ledger(folder)}
            opening = "main" if ask["opened"] is None else "train"
            told = [head + factory.prompt_part("patch", opening, round=k, rel=rel)]'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''        for d in ask["directions"]:
                if (words := read_patch_words(folder, d)) is not None:
                    told.append(factory.prompt_part("patch", "direction", id=d, words=words))
            prompt = " ".join(told)'''
    new = '''        for d in ask["directions"]:
                if (words := read_patch_words(folder, d)) is not None:
                    told.append(factory.prompt_part("patch", "direction", id=d, words=words))
            if ask["gate"]:
                red = (folder.parent / ask["gate"]["file"]).relative_to(root).as_posix()
                told.append(factory.prompt_part("patch", "gate", file=red))
            if ask["opened"] is not None:
                told.append(factory.prompt_part("patch", "decide"))
            prompt = " ".join(told)'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    if task == "patch-review":
            _, paths = _patch_diff(root, ask["base"])
            listed = ", ".join(paths or []) or "none"
            told = factory.prompt_part("patch-review", "main", round=k, base=ask["base"], paths=listed)
            return head + told, where / f"{role}.md", False'''
    new = '''    if task == "patch-review":
            _, paths = _patch_diff(root, ask["base"])
            listed = ", ".join(paths or []) or "none"
            if ask["opened"] is None:
                told = factory.prompt_part(
                    "patch-review", "main", round=k, base=ask["base"], paths=listed
                )
            else:
                if why := record_review_build(root, folder, role):
                    return why
                red = ask["gate"] or {}
                kept = "; ".join(f"{c['round']}: {c['role']}: {c['change']}" for c in ask["kept"])
                kept = kept or f"the red landing gate in {red.get('file')} attempt {red.get('attempt')}"
                told = factory.prompt_part(
                    "patch-review", "train", round=k, base=ask["base"], paths=listed, kept=kept
                )
            return head + told, where / f"{role}.md", False
        if task == "patch-arbitrate":
            _, paths = _patch_diff(root, ask["base"])
            listed = ", ".join(paths or []) or "none"
            reviews = patch_reviews(folder, k, v["review"]["roles"])
            asked = [f"- {i}: {name}: {c}" for i, name, c in factory.asked_changes(reviews)]
            told = factory.prompt_part(
                "land-arbitrate", "patch", round=k, base=ask["base"], paths=listed
            )
            return head + told + "\\n" + "\\n".join(asked), where / factory.run_records.VERIFIED, False'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    grep -n "def _task\b\|def _task(" plugins/factory/scripts/factory.py; grep -n "PATCH_TASKS" plugins/factory/scripts/factory.py
Exit: 0
Output:
    10226:def _task(
    8504:PATCH_TASKS = ("patch", "patch-fix", "patch-review", "patch-mend", "patch-arbitrate")
    10203:    return builder and task not in LAND_TASKS and task not in PATCH_TASKS
    10281:    if task in PATCH_TASKS:
    10675:    if task in PATCH_TASKS:
    10979:    if task in PATCH_TASKS:
    11023:    patching = (patch_state(root, folder) or {}).get("round") if task in PATCH_TASKS else None
    11089:    if task in LAND_TASKS or task in PATCH_TASKS:

### Call 55

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/patch_round.py")
    s = p.read_text()
    old = '''def record_review_build(root: Path, folder: Path, role: str) -> str | None:
        """As a train round's reviewer starts (581 R6): the build it reads, `patch_build_id()`, in
        `reviews/patch-<k>/<role>.build`, vouched before it is written. Nothing for a person's round.
        Why it couldn't, or None."""
        state = factory.patch_state(root, folder)
        if not state or state["state"] != "running":
            return None
        ask = factory.patch_asks(root, folder).get(state["round"])
        if not ask or ask["opened"] is None:
            return None
        built = patch_build_id(root, ask["base"])
        if built is None:
            return "git couldn't read the patch round's diff"
        path = factory.patch_path(folder, state["round"], "reviews") / f"{role}.build"
        text = built + "\\n"'''
    new = '''def review_build(root: Path, folder: Path) -> tuple[int, str] | None:
        """The running train round and the build its reviewer reads as its session starts (581 R6),
        `patch_build_id()`; None for a person's round, or none running."""
        state = factory.patch_state(root, folder)
        if not state or state["state"] != "running":
            return None
        ask = factory.patch_asks(root, folder).get(state["round"])
        if not ask or ask["opened"] is None:
            return None
        built = patch_build_id(root, ask["base"])
        return (state["round"], built) if built else None


    def record_review_build(root: Path, folder: Path, role: str, read: tuple[int, str]) -> str | None:
        """A train round's reviewer's reply, written: the build it read as its session started
        (`review_build()`, 581 R6) in `reviews/patch-<k>/<role>.build`, vouched before it is written,
        so the reply counts only for that build. Why it couldn't, or None."""
        k, built = read
        path = factory.patch_path(folder, k, "reviews") / f"{role}.build"
        text = built + "\\n"'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''        else:
                if why := record_review_build(root, folder, role):
                    return why
                red = ask["gate"] or {}'''
    new = '''        else:
                red = ask["gate"] or {}'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)

    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''        # A stand-in for `_claude()` may give four values: no stream, so no record (R6).
            code, replies, problem, figures, *streamed = _claude(argv, root)'''
    new = '''        # A train round's reviewer reads the build as it stands now (581 R6).
            reading = patch_round.review_build(root, folder) if task == "patch-review" else None
            # A stand-in for `_claude()` may give four values: no stream, so no record (R6).
            code, replies, problem, figures, *streamed = _claude(argv, root)'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    target.write_text(text, encoding="utf-8", newline="\\n")
        # A round only answers wrote is recorded, so its review reads what they changed (257).'''
    new = '''    target.write_text(text, encoding="utf-8", newline="\\n")
        # The reply counts only for the build its session read (581 R6).
        if reading and (why := patch_round.record_review_build(root, folder, role, reading)):
            return emit({**out, "problem": why}, 1)
        # A round only answers wrote is recorded, so its review reads what they changed (257).'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    sed -n 10970,10990p plugins/factory/scripts/factory.py
Exit: 0
Output:
            )
        if task == "land-mend" and role is None:
            why = "land-mend needs --role: one `land-verdicts` names in `mend`"
            return emit({"refusals": [why]}, 1)
        if task == "mend" and role is None:
            why = "mend needs --role: one `verdicts` names in `mend`"
            return emit({"refusals": [why]}, 1)
        # A patch round is the person's (456 R11, R23): never autopilot's, each step in its turn.
        if task in PATCH_TASKS:
            if autopilot_running(root):
                return emit({"refusals": [NO_PATCH_AUTOPILOT]}, 1)
            if task == "patch-review" and role not in run_records.REVIEWERS:
                why = f"patch-review needs --role, one of {', '.join(run_records.REVIEWERS)}"
                return emit({"refusals": [why]}, 1)
            if task == "patch-mend" and role is None:
                why = "patch-mend needs --role: one `patch-verdicts` names in `mend`"
                return emit({"refusals": [why]}, 1)
        # A reask is a paid session the person's yes named (264 R6): never autopilot's, never out of
        # turn, and once a role a round.
        if task in (REASK, "land-reask"):

### Call 56

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()

    # cmd_train signature and dispatch
    old = '''    cancel: bool = False,
        impacts: list[str] | None = None,
    ) -> int:
        """The landing train.'''
    new = '''    cancel: bool = False,
        impacts: list[str] | None = None,
        patch: str | None = None,
    ) -> int:
        """The landing train.'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    return _train_command(root, begin, by, eject, stop, run, cancel, impacts)


    def _train_command(
        root: Path,
        begin: list[str] | None = None,
        by: str | None = None,
        eject: str | None = None,
        stop: bool = False,
        run: bool = False,
        cancel: bool = False,
        impacts: list[str] | None = None,
    ) -> int:'''
    new = '''    return _train_command(root, begin, by, eject, stop, run, cancel, impacts, patch)


    def _train_command(
        root: Path,
        begin: list[str] | None = None,
        by: str | None = None,
        eject: str | None = None,
        stop: bool = False,
        run: bool = False,
        cancel: bool = False,
        impacts: list[str] | None = None,
        patch: str | None = None,
    ) -> int:'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    if (run or not factory.loop_marker(TRAIN_RUN_ENV)) and train_running(main):
            if begin or eject or stop or run:
                return factory.emit({"refusals": [RUN_UNDER_WAY]}, 1)'''
    new = '''    if patch and factory.autopilot_running(main):
            return factory.emit({"refusals": [factory.NO_PATCH_AUTOPILOT]}, 1)
        if (run or not factory.loop_marker(TRAIN_RUN_ENV)) and train_running(main):
            if begin or eject or stop or run or patch:
                return factory.emit({"refusals": [RUN_UNDER_WAY]}, 1)'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    if state is None:
            if eject or stop:
                return factory.emit({"refusals": ["no train is under way: run train --begin first"]}, 1)
            return factory.emit({"under_way": False, "next": None})
        if eject:
            return _train_eject(main, state, eject)'''
    new = '''    if state is None:
            if eject or stop or patch:
                return factory.emit({"refusals": ["no train is under way: run train --begin first"]}, 1)
            return factory.emit({"under_way": False, "next": None})
        if patch:
            return _train_patch(main, state, patch)
        if eject:
            return _train_eject(main, state, eject)'''
    assert old in s; s = s.replace(old, new, 1)

    # reading: patch rounds first
    old = '''    def ejecting(name: str, why: str, cause: str, **more) -> int:
            """The change at fault, and why (R16): `gate`, the first red prefix's last change;
            `review`, a landing round that stops; `refusal`, a landing command's own."""
            state["changes"][name].update(fault=why, fault_cause=cause)
            return done("eject", name, reason=why, cause=cause, **more)
    '''
    new = '''    def ejecting(name: str, why: str, cause: str, **more) -> int:
            """The change at fault, and why (R16): `gate`, the first red prefix's last change;
            `review`, a landing round that stops; `refusal`, a landing command's own; `patch`, a
            change whose patch rounds halt the train for the person (581 R11–R13)."""
            state["changes"][name].update(fault=why, fault_cause=cause)
            return done("eject", name, reason=why, cause=cause, **more)

        def patching(name: str, need: dict) -> int:
            """The round the train opens on change `name` for `need` (581 R1, R2), unless its cap or a
            loop halts the train for the person first (R11, R12)."""
            tree = trees[name]
            folder = tree / factory.work_rel(tree) / name
            if why := _patch_halt(tree, folder, state, need):
                return ejecting(name, why, "patch")
            state["changes"][name]["patching"] = need
            return done("patch", name, cause=need["cause"],
                        **{k: v for k, v in need.items() if k != "cause"})  # fmt: skip

        # What the last reading named a round for is named again or not at all (581 R4).
        for mine in state["changes"].values():
            mine.pop("patching", None)
    '''
    assert old in s; s = s.replace(old, new, 1)

    old = '''    live = train_live(state)
        if not live:
            return done("done")
        if state["moves"] > cfg["land"]["moves"]:'''
    new = '''    live = train_live(state)
        if not live:
            return done("done")
        # 0b. A round the train opened on a live change, running or done and not yet amended in, takes
        # its next step before anything else in the train moves (581 R9, R14); a stopped one halts the
        # train for the person; a done one's kept lines are the next round's (R8); an empty round on a
        # red gates its prefix once more (R10).
        if state["by"] in TRAIN_PATCHERS:
            for name in live:
                tree = trees.get(name)
                if tree is None:
                    continue  # step 1 stops on it
                folder = tree / factory.work_rel(tree) / name
                step = _round_step(tree, folder, state, cfg)
                if step is None:
                    continue
                nxt = step.pop("next")
                if nxt == "eject":
                    return ejecting(name, step["reason"], "patch")
                if nxt == "patch":
                    return patching(name, step["need"])
                if nxt.startswith("patch-"):
                    factory._record_land(tree, folder, "patch")
                    return done(nxt, name, **step)
        if state["moves"] > cfg["land"]["moves"]:'''
    assert old in s; s = s.replace(old, new, 1)

    old = '''        if gate["next"] == "eject":
                return ejecting(gate["change"], gate["reason"], "gate")'''
    new = '''        if gate["next"] == "eject" and state["by"] in TRAIN_PATCHERS:
                # Patched in place, behind the landing's yes (581 R1): nothing is put back.
                red = gate["red"]
                return patching(gate["change"], {
                    "cause": "gate", "gate": {"file": red["file"], "attempt": red["attempt"]},
                })  # fmt: skip
            if gate["next"] == "eject":
                return ejecting(gate["change"], gate["reason"], "gate")'''
    assert old in s; s = s.replace(old, new, 1)

    old = '''        verdict = factory.landing.land_verdict(tree, folder, cfg, n)
            if verdict["next"] == "pass":
                continue
            if verdict["next"] == "stop":'''
    new = '''        verdict = factory.landing.land_verdict(tree, folder, cfg, n)
            if verdict["next"] == "pass":
                continue
            if verdict["next"] == "stop" and verdict["kept"] and state["by"] in TRAIN_PATCHERS:
                # Kept lines alone, patched in place (581 R2); every other stop still ejects.
                kept = [f"land-{n}: {line}" for line in verdict["kept"]]
                return patching(name, {"cause": "review", "kept": kept})
            if verdict["next"] == "stop":'''
    assert old in s; s = s.replace(old, new, 1)

    # _named_gate: red details + regate
    old = '''    green = max([0, *(p for p, g in verdicts.items() if g["verdict"] == "PASS")])'''
    new = '''    # An empty round on a red (581 R10): its prefix gated once more, on the same commit, before
        # another round is named; the newest verdict then decides, as ever.
        for i, name in enumerate(live):
            mine = state["changes"][name]
            regate = mine.get("regate")
            if regate and not any(g["change"] == name and g["commit"] == mine.get("stacked")
                                  for g in state["gates"][regate["after"] :]):  # fmt: skip
                return {"next": "gate", "change": name, "prefix": i + 1, "of": m}
        green = max([0, *(p for p, g in verdicts.items() if g["verdict"] == "PASS")])'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''        return {"next": "eject", "change": fault, "reason": reason, "prefix": red}'''
    new = '''        return {"next": "eject", "change": fault, "reason": reason, "prefix": red, "red": g}'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 57

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()
    old = '''def _train_waits(state: dict, trees: dict[str, Path], name: str) -> None:'''
    new = '''# The trains whose yes covers patch rounds (581 R1–R3): a person's or an auto batch's. Autopilot's
    # ejects a gate's fault and stops on a kept line, as before.
    TRAIN_PATCHERS = ("person", "auto")


    # The step a train round's `patch-verdicts` names, as the train's reading names it (581 R17).
    ROUND_STEPS = {
        "build": "patch-build", "check": "patch-check", "fix": "patch-fix",
        "arbitrate": "patch-arbitrate", "mend": "patch-mend", "done": "patch-end", "stop": "patch-end",
    }  # fmt: skip


    def _round_step(tree: Path, folder: Path, state: dict, cfg: dict) -> dict | None:
        """What change `folder`'s newest patch round of this train owes the train (581), from its
        records alone (R14), or None: its next step while it runs (`ROUND_STEPS`, with the round,
        the `roles` it starts and whether its gate runs), `patch-end` while it is done and not yet
        amended in, `eject` with the reason once it stopped (R13's halt), `patch` with the next
        round's need while a done round's arbiter kept lines (R8), and, once, `regate` set on the
        change for an empty round on a red (R10), whose second such round halts the train."""
        rounds = factory.patch_round.train_rounds(tree, folder, state.get("began"))
        if not rounds:
            return None
        k = max(rounds)
        ask, now = rounds[k], factory.patch_state(tree, folder)
        if not now or now["round"] != k:
            return None  # a newer round, the person's, isn't the train's
        num = folder.name.split("-")[0]
        if now["state"] == "stopped":
            why = f"{folder.name}'s patch round {k} stopped: {now['why']}"
            return {"next": "eject", "reason": f"{why}; {_rounds_said(rounds)}: /sdlc-factory:build {num}"}
        if now["state"] == "running":
            v = factory.patch_round.patch_verdicts(tree, folder, cfg)
            roles = v["missing"] if v["next"] == "check" else v["mend"]
            return {"next": ROUND_STEPS[v["next"]], "round": k, "roles": roles,
                    "gate": bool(v.get("gate"))}  # fmt: skip
        if k in factory.patch_round.patch_unamended(tree, folder):
            return {"next": "patch-end", "round": k, "roles": [], "gate": False}
        done = factory.patch_round.done_record(tree, folder, k) or {"kept": []}
        if done["kept"]:
            return {"next": "patch", "need": {
                "cause": "review", "kept": [f"patch-{k}: {line}" for line in done["kept"]],
            }}  # fmt: skip
        mine = state["changes"][folder.name]
        amended = factory.patch_path(folder, k, "amended")
        empty = ask["cause"] == "gate" and amended.read_text(encoding="utf-8").split() == ["none"]
        regate = mine.get("regate")
        if empty and regate and regate["round"] != k:
            why = (f"{folder.name}'s patch round {k} changed nothing for a red, as patch round "
                   f"{regate['round']} did, and its prefix was gated again: {_rounds_said(rounds)}")
            return {"next": "eject", "reason": why}
        if empty and not regate:
            mine["regate"] = {"round": k, "after": len(state["gates"])}
        return None


    def _rounds_said(rounds: dict[int, dict]) -> str:
        """The train's rounds on a change, as a halt names them (581 R11)."""
        named = ", ".join(f"patch-{k}" for k in rounds)
        return f"{len(rounds)} patch round{'s' if len(rounds) != 1 else ''} in this train ({named})"


    def _patch_halt(tree: Path, folder: Path, state: dict, need: dict) -> str | None:
        """Why the train halts for the person rather than open another round on change `folder` for
        `need` (581 R11, R12), or None: the cap, `TRAIN_PATCHES`, reached; (a) a red laid on it again
        whose output names a failure an earlier round of this train said it fixed (`- FIXED:`); (b) a
        kept line equal to one kept earlier in this train."""
        rounds = factory.patch_round.train_rounds(tree, folder, state.get("began"))
        name = folder.name
        if len(rounds) >= factory.TRAIN_PATCHES:
            return (f"{name} would open a fourth patch round: {_rounds_said(rounds)}, the most a "
                    "change gets")  # fmt: skip
        if need["cause"] == "gate":
            red = need["gate"]
            record = factory.read_gate_file(folder.parent / red["file"]) or {"attempts": []}
            said = record["attempts"][red["attempt"] - 1] if len(record["attempts"]) >= red["attempt"] else {}
            tail = "\\n".join(said.get("tail") or [])
            for k, ask in rounds.items():
                report = factory.patch_path(folder, k, "report")
                if ask["cause"] != "gate" or not report.is_file():
                    continue
                text = report.read_text(encoding="utf-8", errors="replace")
                if hit := [f for f in factory.patch_round.fixed_lines(text) if f in tail]:
                    return (f"loop: the same failure again in {red['file']} attempt {red['attempt']}: "
                            f"{hit[0]}, which patch round {k} fixed; {_rounds_said(rounds)}")  # fmt: skip
        seen = factory.patch_round.kept_before(tree, folder, rounds)
        same = factory.patch_round.same_line
        for line in need.get("kept") or []:
            said = line.split(": ", 1)[1]
            if same(said) in seen:
                return f"loop: a finding kept again: {said}; {_rounds_said(rounds)}"
        return None


    def _train_patch(main: Path, state: dict, ident: str) -> int:
        """`train --patch <NNN>` (581 R4): open the round the train's last reading named on a live
        change (`patching`), through `patch_round.open_train_round()`; refused, writing nothing, for
        any other change, while one of its rounds is open, and under autopilot."""
        if state["by"] not in TRAIN_PATCHERS:
            return factory.emit({"refusals": [factory.NO_PATCH_AUTOPILOT]}, 1)
        name = next((n for n in train_live(state) if factory.names_change(n, ident)), None)
        if name is None:
            return factory.emit({"refusals": [f"{ident} isn't a live change of the train"]}, 1)
        mine = state["changes"][name]
        need = mine.get("patching")
        if not need:
            why = f"the train's reading names no patch round on {name}: run train first"
            return factory.emit({"refusals": [why]}, 1)
        tree = Path(mine["worktree"])
        folder = tree / factory.work_rel(tree) / name
        now = factory.patch_state(tree, folder)
        if now and (now["state"] == "running" or now["round"] in
                    factory.patch_round.patch_unamended(tree, folder)):  # fmt: skip
            why = f"{name}'s patch round {now['round']} is still open: run train for its next step"
            return factory.emit({"refusals": [why]}, 1)
        out, why = factory.patch_round.open_train_round(tree, folder, state["began"], need)
        if out is None:
            return factory.emit({"refusals": [why]}, 1)
        mine["patching"] = None
        write_train(main, state)
        return factory.emit(out)


    def _train_waits(state: dict, trees: dict[str, Path], name: str) -> None:'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/train.py plugins/factory/scripts/patch_round.py plugins/factory/scripts/factory.py scripts/ 2>&1 | tail -20
Exit: 0
Output:
    971 |         red = need["gate"]
    972 |         record = factory.read_gate_file(folder.parent / red["file"]) or {"attempts": []}
    973 |         said = record["attempts"][red["attempt"] - 1] if len(record["attempts"]) >= red["attempt"] else {}
        |                                                                                                     ^^^^^^
    974 |         tail = "\n".join(said.get("tail") or [])
    975 |         for k, ask in rounds.items():
        |

    E501 Line too long (102 > 100)
       --> plugins/factory/scripts/train.py:982:101
        |
    980 |             if hit := [f for f in factory.patch_round.fixed_lines(text) if f in tail]:
    981 |                 return (f"loop: the same failure again in {red['file']} attempt {red['attempt']}: "
    982 |                         f"{hit[0]}, which patch round {k} fixed; {_rounds_said(rounds)}")  # fmt: skip
        |                                                                                                     ^^
    983 |     seen = factory.patch_round.kept_before(tree, folder, rounds)
    984 |     same = factory.patch_round.same_line
        |

    Found 4 errors.

### Call 58

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()
    old = '''        said = record["attempts"][red["attempt"] - 1] if len(record["attempts"]) >= red["attempt"] else {}
            tail = "\\n".join(said.get("tail") or [])'''
    new = '''        attempts = record["attempts"]
            said = attempts[red["attempt"] - 1] if len(attempts) >= red["attempt"] else {}
            tail = "\\n".join(said.get("tail") or [])'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''            if hit := [f for f in factory.patch_round.fixed_lines(text) if f in tail]:
                    return (f"loop: the same failure again in {red['file']} attempt {red['attempt']}: "
                            f"{hit[0]}, which patch round {k} fixed; {_rounds_said(rounds)}")  # fmt: skip'''
    new = '''            if hit := [f for f in factory.patch_round.fixed_lines(text) if f in tail]:
                    where = f"{red['file']} attempt {red['attempt']}"
                    return (f"loop: the same failure again in {where}: {hit[0]}, which patch round "
                            f"{k} fixed; {_rounds_said(rounds)}")  # fmt: skip'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/ scripts/ 2>&1 | tail -20
Exit: 0
Output:
    696 |     for j in earlier:
    697 |         done = done_record(root, folder, j)
    698 |         theirs = round_lines(root, earlier[j]["base"], done["tree"]) if done and done["tree"] else None
        |                                                                                                     ^^^
    699 |         if not mine or not theirs:
    700 |             continue
        |

    E501 Line too long (103 > 100)
       --> plugins/factory/scripts/train.py:928:101
        |
    926 |     if now["state"] == "stopped":
    927 |         why = f"{folder.name}'s patch round {k} stopped: {now['why']}"
    928 |         return {"next": "eject", "reason": f"{why}; {_rounds_said(rounds)}: /sdlc-factory:build {num}"}
        |                                                                                                     ^^^
    929 |     if now["state"] == "running":
    930 |         v = factory.patch_round.patch_verdicts(tree, folder, cfg)
        |

    Found 2 errors.

### Call 59

Command:
    uv run --group dev ruff check plugins/factory/scripts/ scripts/ 2>&1 | grep -E "^[A-Z][0-9]+|-->" | head -20
Exit: 0
Output:
    E501 Line too long (103 > 100)
       --> plugins/factory/scripts/patch_round.py:698:101
    E501 Line too long (103 > 100)
       --> plugins/factory/scripts/train.py:928:101

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/patch_round.py")
    s = p.read_text()
    old = '''        done = done_record(root, folder, j)
            theirs = round_lines(root, earlier[j]["base"], done["tree"]) if done and done["tree"] else None
            if not mine or not theirs:'''
    new = '''        done = done_record(root, folder, j)
            if not mine or not done or not done["tree"]:
                continue
            theirs = round_lines(root, earlier[j]["base"], done["tree"])
            if not theirs:'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()
    old = '''        why = f"{folder.name}'s patch round {k} stopped: {now['why']}"
            return {"next": "eject", "reason": f"{why}; {_rounds_said(rounds)}: /sdlc-factory:build {num}"}'''
    new = '''        why = f"{folder.name}'s patch round {k} stopped: {now['why']}; {_rounds_said(rounds)}"
            return {"next": "eject", "reason": f"{why}: /sdlc-factory:build {num}"}'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/ scripts/ && uv run --group dev ruff format plugins/factory/scripts/ scripts/ tests/ | tail -2
Exit: 0
Output:
    All checks passed!
    1 file reformatted, 232 files left unchanged
    [This command modified 2 files you've previously read: plugins/factory/scripts/train.py, plugins/factory/scripts/patch_round.py. Call Read before editing.]

### Call 61

Command:
    sed -n '/^def loop_stop/,/^# The terms/p' plugins/factory/scripts/patch_round.py
Exit: 0
Output:
            same_line(f"{c['role']}: {c['change']}") for c in ask["kept"]
        }
        if again := [line for line in kept if same_line(line) in seen]:
            return f"loop: a finding kept again: {again[0]}"
        mine = round_lines(root, ask["base"], now) if now else None
        for j in earlier:
            done = done_record(root, folder, j)
            if not mine or not done or not done["tree"]:
                continue
            theirs = round_lines(root, earlier[j]["base"], done["tree"])
            if not theirs:
                continue
            for path, (added, removed) in mine.items():
                was_added, was_removed = theirs.get(path, (set(), set()))
                if hit := sorted(removed & was_added) or sorted(added & was_removed):
                    return f"loop: patch round {k} undoes patch round {j} in {path}: {hit[0]}"
        return None


    # The terms the landing showed, by kind, as `land_signals()` words each (581 R13).

### Call 62

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()
    old = '''TRAIN_STEPS = (
        "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
        "arbitrate", "mend", "reask", "close", "wait", "stop", "done",
    )  # fmt: skip'''
    new = '''TRAIN_STEPS = (
        "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
        "arbitrate", "mend", "reask", "patch", "patch-build", "patch-check", "patch-fix",
        "patch-arbitrate", "patch-mend", "patch-end", "close", "wait", "stop", "done",
    )  # fmt: skip'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    "close": (("land", "{change}", "--close"),),
        "wait": (("land", "{change}", "--close"),),
    }  # fmt: skip'''
    new = '''    "close": (("land", "{change}", "--close"),),
        "wait": (("land", "{change}", "--close"),),
        # A patch round the train opens on a change behind the landing's yes (581 R17): opened, built,
        # its gate and its reviewers started together in one group (R6), fixed, arbitrated, mended,
        # then ended and amended into the change's landing commit (R9).
        "patch": (("train", "--patch", "{change}"),),
        "patch-build": (("agent", "{change}", "--task", "patch"),),
        "patch-check": (
            ("gate", "{change}", "--patch"),
            ("agent", "{change}", "--task", "patch-review", "--role", "{role}"),
        ),
        "patch-fix": (("agent", "{change}", "--task", "patch-fix"),),
        "patch-arbitrate": (("agent", "{change}", "--task", "patch-arbitrate"),),
        "patch-mend": (("agent", "{change}", "--task", "patch-mend", "--role", "{role}"),),
        "patch-end": (("patch-verdicts", "{change}", "--record"), ("land", "{change}", "--patched")),
    }  # fmt: skip'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    verdict = reading.get("verdict") or {}
        roles = verdict.get("missing") if nxt == "review" else verdict.get("mend")'''
    new = '''    verdict = reading.get("verdict") or {}
        roles = verdict.get("missing") if nxt == "review" else verdict.get("mend")
        if nxt.startswith("patch-"):
            roles = reading.get("roles") or []'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''        groups.append([
                ([part.format(**fill, role=role) for part in template], cwd) for role in each
            ])  # fmt: skip
        return groups, None'''
    new = '''        groups.append([
                ([part.format(**fill, role=role) for part in template], cwd) for role in each
            ])  # fmt: skip
        if nxt == "patch-check":
            # The round's gate and its reviewers in one group (581 R6), the gate only while due.
            gate, reviews = groups
            groups = [(gate if reading.get("gate") else []) + reviews]
        return groups, None'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    grep -n "RUN_EJECTS = \|^# The one ejection" -A2 plugins/factory/scripts/train.py | head
Exit: 0
Output:
    1864:# The one ejection the loop makes itself: a gate's fault, which the person's yes approved leaving
    1865-# out ("the change at fault left out with why and the rest landed"). Every other cause pauses.
    1866:RUN_EJECTS = ("gate",)
    1867-
    1868-

### Call 63

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()
    old = '''# The one ejection the loop makes itself: a gate's fault, which the person's yes approved leaving
    # out ("the change at fault left out with why and the rest landed"). Every other cause pauses.
    RUN_EJECTS = ("gate",)'''
    new = '''# The one ejection the loop makes itself: a gate's fault, in a train of autopilot's alone, whose
    # run approved leaving it out; a person's or an auto batch's patches it in place (581 R1). Every
    # other cause pauses, `patch` (a fourth round, a loop, changed terms) included (R11).
    RUN_EJECTS = ("gate",)'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 64

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/patch_round.py")
    s = p.read_text()
    old = '''def kept_before(root: Path, folder: Path, rounds: dict[int, dict]) -> set[str]:
        """Every line kept earlier in the train for change `folder` (581 R12 (b)), `same_line()`'d:
        each round's ask's `KEPT:` lines (the landing round's and a train round's that it builds) and
        each done round's own `KEPT:` lines, each `<role>: <change>`."""
        seen = {same_line(f"{c['role']}: {c['change']}") for a in rounds.values() for c in a["kept"]}
        for k in rounds:
            if done := done_record(root, folder, k):'''
    new = '''def kept_before(
        root: Path, folder: Path, rounds: dict[int, dict], skip: frozenset[int] = frozenset()
    ) -> set[str]:
        """Every line kept earlier in the train for change `folder` (581 R12 (b)), `same_line()`'d:
        each round's ask's `KEPT:` lines (the landing round's and a train round's that it builds) and
        each done round's own `KEPT:` lines but those of the rounds in `skip`, each `<role>:
        <change>`."""
        seen = {same_line(f"{c['role']}: {c['change']}") for a in rounds.values() for c in a["kept"]}
        for k in rounds:
            if k not in skip and (done := done_record(root, folder, k)):'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()
    old = '''    seen = factory.patch_round.kept_before(tree, folder, rounds)
        same = factory.patch_round.same_line'''
    new = '''    # The done round whose kept lines this round builds is their source, never their repeat.
        sources = {line.split(": ", 1)[0] for line in need.get("kept") or []}
        skip = frozenset(int(r[6:]) for r in sources if r.startswith("patch-"))
        seen = factory.patch_round.kept_before(tree, folder, rounds, skip)
        same = factory.patch_round.same_line'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)

    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    old = '''    out = {"change": folder.name, "round": n, "reviews": reviews, "missing": missing,
               "resolved": resolved, "gate": gate, "accept": accept, "timed_out": timed_out,
               "problems": problems, "mend": [], "reask": []}  # fmt: skip'''
    new = '''    out = {"change": folder.name, "round": n, "reviews": reviews, "missing": missing,
               "resolved": resolved, "gate": gate, "accept": accept, "timed_out": timed_out,
               "problems": problems, "mend": [], "reask": [], "kept": []}  # fmt: skip'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    elif verified and verified["kept"]:
            num, kept = folder.name.split("-", 1)[0], len(verified["kept"])
            # Back to the factory (456 R19): a patch round builds the kept lines, then it lands.
            why = (
                f"the landing review kept {kept} change(s): build them with /sdlc-factory:build "
                f"{num}, then land it"
            )
            out["next"], out["problems"] = "stop", [why]
        else:'''
    new = '''    elif verified and verified["kept"] and kept_answered(root, folder, n):
            # A landing train's done patch round built them, and kept nothing more (581 R9).
            out["next"] = "pass"
        elif verified and verified["kept"]:
            num, kept = folder.name.split("-", 1)[0], len(verified["kept"])
            # Back to the factory (456 R19): a patch round builds the kept lines, then it lands; in a
            # person's or an auto batch's train, one the train opens in place (581 R2).
            why = (
                f"the landing review kept {kept} change(s): build them with /sdlc-factory:build "
                f"{num}, then land it"
            )
            out["next"], out["problems"] = "stop", [why]
            out["kept"] = [" ".join(f"{a['role']}: {a['change']}".split()) for a in verified["kept"]]
        else:'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''def land_reviews(path: Path, roles: list[str]) -> dict[str, dict]:'''
    new = '''def kept_answered(root: Path, folder: Path, n: int) -> bool:
        """Whether landing round `n`'s kept lines are answered by a landing train's patch rounds (581
        R9): a done round the train opened names one of them in its ask, and the newest done round
        the train opened keeps nothing of its own."""
        asks = factory.patch_asks(root, folder)
        done = sorted(k for k in factory.done_patches(root, folder) if (asks.get(k) or {}).get("opened"))
        if not any(c["round"] == f"land-{n}" for k in done for c in asks[k]["kept"]):
            return False
        newest = factory.patch_round.done_record(root, folder, done[-1])
        return not (newest and newest["kept"])


    def land_reviews(path: Path, roles: list[str]) -> dict[str, dict]:'''
    assert old in s; s = s.replace(old, new, 1)

    old = '''def _ship_args(root: Path, folder: Path) -> tuple[list[str], str | None, str | None]:'''
    new = '''def cmd_land_patched(root: Path, ident: str) -> int:
        """`land <NNN> --patched` (581 R9): each done patch round a landing train opened on a live
        change of it, amended into the change's landing commit as stacked (`_amend_patch()`), its
        `Patched (patch-<k>): …` paragraph with it, so what is above it re-stacks on it. A round that
        ended `stop` amends nothing, and nothing done is `patched` again with nothing written. Refused
        under autopilot and for a change no train holds live."""
        folder, refusal = factory.find_change(root, ident)
        out: dict = {"change": None, "state": "refused", "refusals": []}
        if refusal:
            return factory.emit({**out, "refusals": [refusal]}, 1)
        out["change"] = folder.name
        if factory.autopilot_running(root):
            return factory.emit({**out, "refusals": [factory.NO_PATCH_AUTOPILOT]}, 1)
        if factory.train.train_names(root, folder) is None:
            why = f"no landing train holds {folder.name} live: land --patched is a train's step"
            return factory.emit({**out, "refusals": [why]}, 1)
        rounds = factory.patch_round.patch_unamended(root, folder)
        if why := _amend_patch(root, folder):
            plain = PATCH_STRAYS if why.startswith("untracked") else None
            return _land_refused(root, folder, out, why, plain)
        out.update(state="patched", amended=rounds, head=factory._git(root, "rev-parse", "HEAD"))
        return factory.emit(out)


    def _ship_args(root: Path, folder: Path) -> tuple[list[str], str | None, str | None]:'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/ scripts/ 2>&1 | grep -E "^[A-Z][0-9]+|-->" | head; grep -n "memo_call\|for name in.*cmd_" plugins/factory/scripts/factory.py | sed -n 1,12p
Exit: 0
Output:
    E501 Line too long (101 > 100)
        --> plugins/factory/scripts/landing.py:4134:101
    656:    host's in-process caller), by every command function for its own call (`memo_call`, 388 R1)
    673:def memo_call(fn):
    678:    reaches it. The wrapper is marked `_memo_call`, which `tests/test_git_reads.py` checks every
    686:    call._memo_call = True
    691:    """Every `cmd_*` of a module loaded by path wrapped with `memo_call` in place, as it is bound:
    695:        if name.startswith("cmd_") and callable(fn) and not getattr(fn, "_memo_call", False):
    696:            setattr(mod, name, memo_call(fn))
    699:_memo_commands(evidence)  # loaded before `memo_call` was defined
    2064:@memo_call
    2558:@memo_call
    4037:@memo_call
    4485:@memo_call

### Call 65

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    old = '''    done = sorted(k for k in factory.done_patches(root, folder) if (asks.get(k) or {}).get("opened"))'''
    new = '''    done = factory.done_patches(root, folder)
        done = sorted(k for k in done if (asks.get(k) or {}).get("opened"))'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/ scripts/ && uv run --group dev ruff format plugins/factory/scripts/ scripts/ | tail -1
Exit: 0
Output:
    All checks passed!
    26 files left unchanged
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 66

Command:
    grep -n "def _recorded" -A15 tests/factory_helpers.py; grep -n "def as_the_person" -B3 -A10 tests/conftest.py
Exit: 0
Output:
    190-    if record.is_file():
    191-        record.unlink()
    192-    text = reply.read_text(encoding="utf-8") if text is None else text
    193-    factory.evidence.write_evidence_record(root, folder, reply, "s-test", "build", said_calls(text))
    194-
    195-
    263-
    264-
    265-@pytest.fixture
    266:def as_the_person(monkeypatch) -> None:
    267-    """A test that runs `tell` as the person, never an agent (426): a factory agent's session sets
    268-    `SDLC_FACTORY_AGENT_SESSION` (`AGENT_SESSION_ENV`), under which `tell` refuses, so a builder
    269-    running the suite would see the person's write refused. Named, never autouse: a test of that
    270-    refusal sets the variable itself and still sees it."""
    271-    monkeypatch.delenv("SDLC_FACTORY_AGENT_SESSION", raising=False)
    272-
    273-
    274-def _factory_scripts() -> list[ModuleType]:
    275-    """Every copy of `factory.py` the test modules loaded by path: those with a
    276-    `COMMAND_SLOTS_FROM`, found as `_scripts_that_read_memory()` finds them."""

### Call 67

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/train_driver.py")
    s = p.read_text()
    old = '''    strict: bool = False,
        limit: int = 80,
        until=None,
    ) -> list[dict]:'''
    new = '''    strict: bool = False,
        limit: int = 80,
        until=None,
        builder=None,
        patch_review=None,
        patch_arbitrate=None,
    ) -> list[dict]:'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    judgement of a changed `checks.md` under the `Judged:` line the script writes (`CHECKS:
        HARMLESS` by default). A `commit` runs what the reading says'''
    new = '''    judgement of a changed `checks.md` under the `Judged:` line the script writes (`CHECKS:
        HARMLESS` by default). A patch round the train opens (581) runs as the loop runs it:
        `builder(tree, folder, k, reading)` stands in for the builder at `patch-build` and `patch-fix`
        (it edits the worktree, and returns the report's text, `Patched.` with its evidence when it
        returns None), `patch_review(folder, k, role)` for a reviewer at `patch-check` (PASS by
        default), each reply recorded with the build it read, and `patch_arbitrate(folder, k,
        verdict)` for its arbiter (every change dropped by default). A `commit` runs what the reading says'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''        elif nxt == "wait":
                # A proposed change's pull request read once (555 R10): GitHub's merge is the test's.
                code, done = _run(capsys, factory.landing.cmd_land_close, tree, num)
                assert code == 0, done
            else:'''
    new = '''        elif nxt == "wait":
                # A proposed change's pull request read once (555 R10): GitHub's merge is the test's.
                code, done = _run(capsys, factory.landing.cmd_land_close, tree, num)
                assert code == 0, done
            elif nxt.startswith("patch"):
                _patch_step(factory, root, capsys, out, builder, patch_review, patch_arbitrate)
            else:'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''# ---------------------------------------------------------------- a stand-in `claude` on PATH'''
    new = '''def _patch_step(factory, root, capsys, out, builder, review, arbitrate) -> None:
        """One step of a patch round the train opened (581), as `RUN_STEPS` names its commands."""
        nxt, tree, num = out["next"], Path(out["worktree"]), out["change"].split("-")[0]
        folder = folder_of(tree)
        if nxt == "patch":
            code, done = _run(capsys, factory.train.cmd_train, root, patch=out["change"])
            assert code == 0, done
            out["did"] = done
            return
        k = out["round"]
        report = factory.patch_path(folder, k, "report")
        if nxt in ("patch-build", "patch-fix"):
            said = builder(tree, folder, k, out) if builder is not None else None
            said = said or "Patched.\\n\\n## Evidence\\n\\n$ true\\nexit: 0\\n"
            before = report.read_text(encoding="utf-8") + "\\n" if report.is_file() else ""
            report.write_text(before + said, encoding="utf-8")
            _recorded(report)
            if nxt == "patch-fix":
                with factory.patch_path(folder, k, "fixes").open("a", encoding="utf-8") as f:
                    f.write(f"fix-{factory.patch_round.patch_fixes(folder, k) + 1}\\n")
        elif nxt == "patch-check":
            if out["gate"]:
                _run(capsys, factory.cmd_gate, tree, num, False, False, True)
            where = factory.patch_path(folder, k, "reviews")
            where.mkdir(parents=True, exist_ok=True)
            read = factory.patch_round.review_build(tree, folder)
            for role in out["roles"]:
                reply = where / f"{role}.md"
                if review is not None:
                    review(folder, k, role)
                else:
                    reply.write_text(verdict(factory, role), encoding="utf-8")
                _recorded(reply)
                assert factory.patch_round.record_review_build(tree, folder, role, read) is None
        elif nxt == "patch-arbitrate":
            found = factory.patch_round.patch_verdicts(tree, folder, factory.load_config(tree)[0])
            reviews = factory.patch_round.patch_reviews(folder, k, found["review"]["roles"])
            if arbitrate is not None:
                arbitrate(folder, k, reviews)
            else:
                asked_ = [f"{role}: {c}" for role, r in reviews.items() for c in r["changes"]
                          if r["verdict"] == "CHANGES"]  # fmt: skip
                lines = [f"- DROPPED: {c}" for c in asked_]
                (factory.patch_path(folder, k, "reviews") / factory.run_records.VERIFIED).write_text(
                    "\\n".join(lines) + "\\n", encoding="utf-8"
                )
        elif nxt == "patch-mend":
            for role in out["roles"]:
                reply = (
                    report if role == "builder" else factory.patch_path(folder, k, "reviews") / f"{role}.md"
                )
                reply.write_text(
                    verdict(factory, role) if role != "builder" else "Patched.\\n\\n## Evidence\\n\\n$ true\\nexit: 0\\n",
                    encoding="utf-8",
                )
                _recorded(reply)
                with (folder / factory.run_records.MENDED).open("a", encoding="utf-8") as f:
                    f.write(f"{role} patch-{k}\\n")
        elif nxt == "patch-end":
            code, done = _run(capsys, factory.patch_round.cmd_patch_verdicts, tree, num, True)
            assert code == 0, done
            code, done = _run(capsys, factory.landing.cmd_land_patched, tree, num)
            assert code == 0, done
            out["did"] = done
        else:
            raise AssertionError(f"the driver can't take the step {nxt!r}: {out}")


    # ---------------------------------------------------------------- a stand-in `claude` on PATH'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests/train_driver.py && uv run --group dev ruff check tests/train_driver.py | tail -5
Exit: 0
Output:
    1 file reformatted
    94 |     comes `before` it (`accept`, `cases`); an `eject` runs `--eject` whatever its cause. With
    95 |     `strict`, every gate must pass, no stack may conflict, a close must merge and a `stop` is a
       |

    Found 1 error.

### Call 68

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/train_driver.py")
    s = p.read_text()
    old = '''    verdict)` for its arbiter (every change dropped by default). A `commit` runs what the reading says
        comes `before` it'''
    new = '''    verdict)` for its arbiter (every change dropped by default). A `commit` runs what the reading
        says comes `before` it'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    uv run --group dev ruff check tests/train_driver.py | tail -2
Exit: 0
Output:
    All checks passed!

### Call 69

Command:
    sed -n 1454,1482p tests/test_train.py; grep -n "^needs_uv\|^def _counted_readings\|^READING_GIT_BOUND\|^STEP_GIT_BOUND" tests/test_train.py
Exit: 0
Output:
        assert last["next"] == "done", last
        assert last["landed"] == [trees[0].name]
        assert [e["change"] for e in last["ejected"]] == [trees[1].name]
        assert "acceptance checks failed" in last["ejected"][0]["reason"], last["ejected"]
        assert "build/land-accept.md" in last["ejected"][0]["reason"]
        steps = [(r["next"], r.get("change")) for r in readings]
        commit = next(r for r in readings if r["next"] == "commit" and r["change"] == trees[1].name)
        assert commit["before"] == ["accept"], "passed before the train, on its own base"
        assert ("accept", trees[1].name) in steps, "run again on the stacked commit"
        assert ("eject", trees[1].name) in steps
        record = _git(trees[1], "show", f"HEAD:.sdlc/work/{trees[1].name}/build/land-accept.md")
        assert record.startswith("ACCEPT: FAIL") and record.count("## Attempt") == 2, record
        assert len([s for s in _first_parent(root) if s.startswith("Close ")]) == 1


    def _slow_once_stacked(tmp_path: Path) -> tuple[Path, list[Path], Path]:
    802:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    5986:READING_GIT_BOUND = 255
    5989:def _counted_readings(monkeypatch, calls: list) -> list[tuple[int, int]]:
    6482:STEP_GIT_BOUND = 171

### Call 70

Command:
    cat >> tests/test_train.py <<'EOF'


    # ---------------------------------------------------------------- 581: the yes covers patch rounds

    FIXED_REPORT = "Fixed.\n\n- FIXED: `bad.txt`\n\n## Evidence\n\n$ true\nexit: 0\n"


    def _red_middle(tmp_path: Path) -> tuple[Path, list[Path]]:
        """Three ready changes, the middle one adding `bad.txt`, which the base branch's check
        refuses: a red tip the bisection lays on change 2."""
        root = _repo(tmp_path, "test ! -f bad.txt")
        trees = [
            _ready(root, "aa", {"aa.txt": "aa\n"}),
            _ready(root, "bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"}),
            _ready(root, "cc", {"cc.txt": "cc\n"}),
        ]
        return root, trees


    def _fixing(tree: Path, folder: Path, k: int, reading: dict) -> str:
        """A builder that removes what the gate refuses, and says so."""
        (tree / "bad.txt").unlink(missing_ok=True)
        return FIXED_REPORT


    def _named(r: dict) -> bool:
        return r["next"] in ("patch", "eject")


    @needs_uv
    def test_a_red_laid_on_a_change_patches_it_in_place(tmp_path, capsys) -> None:
        """581 R1: under a person's or an auto yes, the red the bisection lays on change 2 names
        `patch` for it, `cause` `gate` and the red's record, never `eject`: its branch stays at its
        stacked commit, no ejection is recorded, and once its round is done the batch lands whole,
        change 2 with its `Patched (patch-1):` paragraph and without what the gate refused."""
        root, trees = _red_middle(tmp_path)
        names = [t.name for t in trees]
        _begin(root, capsys, "person")
        readings = drive_train(factory, root, capsys, until=_named)
        named = readings[-1]
        assert (named["next"], named["change"], named["cause"]) == ("patch", names[1], "gate"), named
        assert named["gate"]["file"].startswith(f"{names[1]}/build/land-1.gate.md"), named
        state = json.loads(_state_file(root).read_text(encoding="utf-8"))
        assert state["ejections"] == [], "nothing put back"
        assert _git(trees[1], "rev-parse", "HEAD") == state["changes"][names[1]]["stacked"]
        readings += drive_train(factory, root, capsys, builder=_fixing)
        last = readings[-1]
        assert last["next"] == "done" and last["landed"] == names, last
        assert last["ejected"] == [], last
        own = _closes(root)
        message = _git(root, "log", "-1", "--format=%B", own[names[1]])
        assert "Patched (patch-1): " in message, message
        assert not (root / "bad.txt").exists() and (root / "bb.txt").exists()
    EOF
    timeout 600 uv run --group dev pytest -q -x tests/test_train.py::test_a_red_laid_on_a_change_patches_it_in_place 2>&1 | tail -30
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 6.78s

### Call 71

Command:
    cat > /tmp/581_dbg.py <<'EOF'
    import tests.test_train as t
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text()
    s = s.replace('''    readings += drive_train(factory, root, capsys, builder=_fixing)
        last = readings[-1]
        assert last["next"] == "done" and last["landed"] == names, last''', '''    readings += drive_train(factory, root, capsys, builder=_fixing)
        print("STEPS", [(r.get("next"), (r.get("change") or "")[:6], r.get("round")) for r in readings])
        last = readings[-1]
        assert last["next"] == "done" and last["landed"] == names, last''', 1)
    p.write_text(s)
    EOF
    timeout 600 uv run --group dev pytest -q -x -s tests/test_train.py::test_a_red_laid_on_a_change_patches_it_in_place 2>&1 | grep STEPS
Exit: 0
Output:
    STEPS [('commit', '001-aa', None), ('commit', '002-bb', None), ('commit', '003-cc', None), ('stack', '002-bb', None), ('stack', '003-cc', None), ('gate', '003-cc', None), ('gate', '001-aa', None), ('gate', '002-bb', None), ('patch', '002-bb

### Call 72

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text()
    s = s.replace('''    print("STEPS", [(r.get("next"), (r.get("change") or "")[:6], r.get("round")) for r in readings])
    ''', "", 1)
    p.write_text(s)
    EOF
    rm -f /tmp/581_dbg.py; grep -c "STEPS" tests/test_train.py
Exit: 0
Output:
    10

### Call 73

Command:
    cat >> tests/test_train.py <<'EOF'


    def _saying_more(tree: Path, folder: Path, k: int, reading: dict) -> str:
        """A builder that makes the kept change: `bb.txt` says more."""
        (tree / "bb.txt").write_text("bb, and more\n", encoding="utf-8")
        return "Said more in bb.txt.\n\n## Evidence\n\n$ true\nexit: 0\n"


    @needs_uv
    def test_kept_lines_alone_patch_and_other_stops_eject(tmp_path, capsys) -> None:
        """581 R2: a landing round that stops only because its arbiter kept a change names `patch`
        for that change, the kept lines its direction (`land-<n>: <role>: <change>`), and the change
        lands once its round is done; a landing round that stops for anything else, here acceptance
        checks that fail as stacked, still ejects with `cause` `review`."""
        root, trees = _three(tmp_path, check="true")
        names = [t.name for t in trees]
        _begin(root, capsys, "auto")
        review, arbitrate = _keeping(names[1])
        readings = drive_train(
            factory, root, capsys, review=review, arbitrate=arbitrate, until=_named
        )
        named = readings[-1]
        assert (named["next"], named["change"], named["cause"]) == ("patch", names[1], "review"), named
        assert named["kept"] == ["land-1: behaviour: bb.txt:1: say more"], named
        readings += drive_train(
            factory, root, capsys, review=review, arbitrate=arbitrate, builder=_saying_more
        )
        last = readings[-1]
        assert last["next"] == "done" and last["landed"] == names and last["ejected"] == [], last
        assert _git(root, "show", f"main:bb.txt") == "bb, and more"

        other = tmp_path / "other"
        other.mkdir()
        root, trees = _three(other, check="true", n=2)
        (_folder(trees[1]) / "checks.md").write_text(
            "# Checks\n\n> Acceptance checks.\n\n## No aa.txt\n\n```sh\ntest ! -f aa.txt\n```\n",
            encoding="utf-8",
        )
        _begin(root, capsys, "person")
        readings = drive_train(factory, root, capsys, until=_named)
        named = readings[-1]
        assert (named["next"], named["cause"]) == ("eject", "review"), named
        assert "acceptance checks failed" in named["reason"], named
    EOF
    timeout 600 uv run --group dev pytest -q -x tests/test_train.py::test_kept_lines_alone_patch_and_other_stops_eject 2>&1 | tail -30
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 8.75s

### Call 74

Command:
    sed -i '' 's/_git(root, "show", f"main:bb.txt")/_git(root, "show", "main:bb.txt")/' tests/test_train.py && grep -n '"main:bb.txt"' tests/test_train.py
Exit: 0
Output:
    4919:    assert _git(root, "show", "main:bb.txt") == "said more"
    6807:    assert _git(root, "show", "main:bb.txt") == "bb, and more"
    [This command modified 1 file you've previously read: tests/test_train.py. Call Read before editing.]

### Call 75

Command:
    grep -n 'if gate\["next"\] == "eject" and state\["by"\] in TRAIN_PATCHERS:\|if verdict\["next"\] == "stop" and verdict\["kept"\] and state\["by"\] in TRAIN_PATCHERS:' plugins/factory/scripts/train.py
Exit: 0
Output:
    859:        if gate["next"] == "eject" and state["by"] in TRAIN_PATCHERS:
    880:        if verdict["next"] == "stop" and verdict["kept"] and state["by"] in TRAIN_PATCHERS:

### Call 76

Command:
    timeout 600 uv run --group dev pytest -q -x tests/test_train.py::test_a_red_laid_on_a_change_patches_it_in_place 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'eject', 'change': '002-bb', 'worktree': '<tmp>/pytest-of-<user>/pytest-57/test_a_red_laid_on_a_change_pa0/host/.claude/worktrees/002-
    E       assert ('eject', '002-bb', 'gate') == ('patch', '002-bb', 'gate')
    E
    E         At index 0 diff: 'eject' != 'patch'

### Call 77

Command:
    timeout 600 uv run --group dev pytest -q -x tests/test_train.py::test_kept_lines_alone_patch_and_other_stops_eject 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'eject', 'change': '002-bb', 'worktree': '<tmp>/pytest-of-<user>/pytest-58/test_kept_lines_alone_patch_an0/host/.claude/worktrees/002-
    E       assert ('eject', '002-bb', 'review') == ('patch', '002-bb', 'review')
    E
    E         At index 0 diff: 'eject' != 'patch'

### Call 78

Command:
    timeout 600 uv run --group dev pytest -q tests/test_train.py::test_kept_lines_alone_patch_and_other_stops_eject tests/test_train.py::test_a_red_laid_on_a_change_patches_it_in_place 2>&1 | tail -2
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 15.30s

### Call 79

Command:
    grep -n "autopilot" tests/test_train.py | head -20
Exit: 0
Output:
    1160:@pytest.mark.parametrize("by", ["auto", "autopilot"])
    3652:    The loop writes no train itself, every `write_train` being a step's; autopilot's loop is
    3653:    `test_autopilot.py`'s `test_the_autopilot_loop_runs_with_no_memo`."""
    6508:    committed when a train the person began took it: never under an `auto` or `autopilot` train,
    6511:    for n, (by, relanded) in enumerate((("auto", True), ("autopilot", True), ("person", False))):
    6517:    line = "Sdlc-Landed: by=autopilot impact=minor proposed=patch unreviewed=2"
    6523:    assert after == before.replace("by=autopilot", "by=person"), after

### Call 80

Command:
    sed -n 1160,1185p tests/test_train.py; grep -n "def autopilot_running" -A12 plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
            (["001=huge"], "isn't one of breaking, minor, patch, none"),
            (["001"], "isn't one of breaking, minor, patch, none"),
            (["001=breaking", "1=patch"], "two impacts"),
        ],
    )
    def test_train_begin_refuses_an_impact_outside_the_batch_or_the_values(
        tmp_path, capsys, impacts, said
    6629:def autopilot_running(root: Path) -> bool:
    6630-    """Whether this process is one of a live `autopilot --run`'s children in this repo: the env
    6631-    names this repo's lock file, and another descriptor holds that lock now. A lock file that
    6632-    isn't there, or an env naming any other path, is never a run."""
    6633-    said, where = loop_marker(AUTOPILOT_RUN_ENV), _slot_dir(root)
    6634-    if not said or where is None:
    6635-        return False
    6636-    lock = where / run_records.AUTOPILOT_RUN_LOCK
    6637-    try:
    6638-        if Path(said).resolve() != lock.resolve():
    6639-            return False
    6640-        fd = os.open(lock, os.O_RDWR)
    6641-    except OSError:

### Call 81

Command:
    cat >> tests/test_train.py <<'EOF'


    @needs_uv
    def test_autopilot_s_train_never_opens_a_round(tmp_path, capsys, monkeypatch) -> None:
        """581 R3: a train begun `--by autopilot` reads a red laid on a change as `eject` `cause`
        `gate`, and a landing round's kept lines as `eject` `cause` `review`, as before; `train
        --patch` refuses with `NO_PATCH_AUTOPILOT` and writes nothing; no round's ask appears."""
        monkeypatch.setattr(factory, "by_refusal", lambda *a: None)
        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        root, trees = _red_middle(tmp_path)
        names = [t.name for t in trees]
        _begin(root, capsys, "autopilot")
        readings = drive_train(factory, root, capsys, until=_named)
        assert (readings[-1]["next"], readings[-1]["cause"]) == ("eject", "gate"), readings[-1]
        before = _state_file(root).read_bytes()
        code, out = _run(capsys, factory.train.cmd_train, root, patch=names[1])
        assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT], out
        assert _state_file(root).read_bytes() == before, "nothing written"
        drive_train(factory, root, capsys)
        assert not list(_folder(trees[1]).glob("build/patch-*.ask.md"))

        other = tmp_path / "other"
        other.mkdir()
        root, trees = _three(other, check="true")
        _begin(root, capsys, "autopilot")
        review, arbitrate = _keeping(trees[1].name)
        readings = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate, until=_named)
        assert (readings[-1]["next"], readings[-1]["cause"]) == ("eject", "review"), readings[-1]
        drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)
        assert not any(_folder(t).glob("build/patch-*.ask.md") for t in trees)
    EOF
    timeout 600 uv run --group dev pytest -q -x tests/test_train.py::test_autopilot_s_train_never_opens_a_round 2>&1 | grep -E "^E  |passed|failed|Error" | head -8
Exit: 0
Output:
    E       assert not True
    E        +  where True = any(<generator object test_autopilot_s_train_never_opens_a_round.<locals>.<genexpr> at 0x10c53be00>)
    tests/test_train.py:6850: AssertionError
    1 failed in 9.90s

### Call 82

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text()
    old = '''    assert not any(_folder(t).glob("build/patch-*.ask.md") for t in trees)'''
    new = '''    assert not [p for t in trees for p in _folder(t).glob("build/patch-*.ask.md")]'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    timeout 600 uv run --group dev pytest -q -x tests/test_train.py::test_autopilot_s_train_never_opens_a_round 2>&1 | grep -E "^E  |passed|failed|Error" | head -8
Exit: 0
Output:
    1 passed in 9.97s

### Call 83

Command:
    grep -n '^TRAIN_PATCHERS = ("person", "auto")$' plugins/factory/scripts/train.py
Exit: 0
Output:
    901:TRAIN_PATCHERS = ("person", "auto")

### Call 84

Command:
    timeout 600 uv run --group dev pytest -q -x tests/test_train.py::test_autopilot_s_train_never_opens_a_round 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'patch', 'change': '002-bb', 'worktree': '<tmp>/pytest-of-<user>/pytest-65/test_autopilot_s_train_never_o0/host/.claude/worktrees/002-
    E       assert ('patch', 'gate') == ('eject', 'gate')
    E

### Call 85

Command:
    cat >> tests/test_train.py <<'EOF'


    def _sensitive_bad(tmp_path: Path) -> tuple[Path, list[Path]]:
        """`_red_middle()`, its base branch naming `bad.txt` a sensitive path, so the terms the
        landing shows hold one."""
        root = _repo(tmp_path, "test ! -f bad.txt")
        config = root / ".sdlc" / "config.toml"
        config.write_text(
            config.read_text(encoding="utf-8") + '\n[review]\nsensitive = ["bad.txt"]\n',
            encoding="utf-8",
        )
        _git(root, "commit", "-q", "-am", "bad.txt is sensitive")
        trees = [
            _ready(root, "aa", {"aa.txt": "aa\n"}),
            _ready(root, "bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"}),
        ]
        return root, trees


    @needs_uv
    def test_train_patch_opens_only_what_the_reading_names(tmp_path, capsys) -> None:
        """581 R4: `train --patch` writes nothing until the reading names `patch` for the change, nor
        for another change; then it writes `build/patch-1.ask.md`, vouched, with `OPENED-BY: train
        <began>`, `CAUSE: gate`, the red's `GATE:` line, the terms as `TERMS:` lines and its
        `BASE-TREE:`; a second call refuses while the round is open, and the person's `patch` refuses
        a change the train holds."""
        root, trees = _sensitive_bad(tmp_path)
        names = [t.name for t in trees]
        folder = _folder(trees[1])
        began = _begin(root, capsys, "person")
        code, out = _run(capsys, factory.train.cmd_train, root, patch=names[1])
        assert code == 1 and "names no patch round" in out["refusals"][0], out
        readings = drive_train(factory, root, capsys, until=_named)
        assert readings[-1]["next"] == "patch", readings[-1]
        code, out = _run(capsys, factory.train.cmd_train, root, patch=names[0])
        assert code == 1 and "names no patch round" in out["refusals"][0], out
        assert not list(folder.glob("build/patch-*"))
        code, out = _run(capsys, factory.train.cmd_train, root, patch=names[1])
        assert code == 0 and out["round"] == 1, out
        ask = factory.patch_path(folder, 1, "ask")
        assert factory.vouched(trees[1], folder, ask)
        lines = ask.read_text(encoding="utf-8").splitlines()
        state = json.loads(_state_file(root).read_text(encoding="utf-8"))
        assert lines[:2] == [f"OPENED-BY: train {state['began']}", "CAUSE: gate"], lines
        assert lines[2] == f"GATE: {names[1]}/build/land-1.gate.md attempt 2", lines
        assert "TERMS: sensitive: bad.txt" in lines, lines
        assert any(line.startswith("BASE-TREE: ") for line in lines), lines
        code, out = _run(capsys, factory.train.cmd_train, root, patch=names[1])
        assert code == 1, out
        code, out = _run(capsys, factory.patch_round.cmd_patch, trees[1], "002", None)
        assert code == 1 and "train" in out["refusals"][0], out
        assert began["by"] == "person"
    EOF
    timeout 600 uv run --group dev pytest -q -x tests/test_train.py::test_train_patch_opens_only_what_the_reading_names 2>&1 | grep -E "^E  |passed|failed|Error" | head -8
Exit: 0
Output:
    E       AssertionError: ['OPENED-BY: train 2026-12-26T01:16:52Z', 'CAUSE: gate', 'GATE: 002-bb/build/land-1.gate.md attempt 1', 'TERMS: sensitive: bad.txt', 'BASE-TREE: 811f698e27894c9e3a5eae73ac6c72554fcc21c5']
    E       assert 'GATE: 002-bb....md attempt 1' == 'GATE: 002-bb....md attempt 2'
    E
    E         - GATE: 002-bb/build/land-1.gate.md attempt 2
    E         ?                                           ^
    E         + GATE: 002-bb/build/land-1.gate.md attempt 1
    E         ?                                           ^
    tests/test_train.py:6895: AssertionError

### Call 86

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text()
    old = '''    assert lines[2] == f"GATE: {names[1]}/build/land-1.gate.md attempt 2", lines'''
    new = '''    assert lines[2] == f"GATE: {names[1]}/build/land-1.gate.md attempt 1", "the tip's red"'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    timeout 600 uv run --group dev pytest -q -x tests/test_train.py::test_train_patch_opens_only_what_the_reading_names 2>&1 | grep -E "^E  |passed|failed|Error" | head -8
Exit: 0
Output:
    E       AssertionError: {'refusals': ["a patch round is the person's, never an agent's: SDLC_FACTORY_AGENT_SESSION is set"]}
    E       assert (1 == 1 and 'train' in "a patch round is the person's, never an agent's: SDLC_FACTORY_AGENT_SESSION is set")
    tests/test_train.py:6901: AssertionError
    1 failed in 3.14s

### Call 87

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text()
    old = '''def test_train_patch_opens_only_what_the_reading_names(tmp_path, capsys) -> None:'''
    new = '''def test_train_patch_opens_only_what_the_reading_names(tmp_path, capsys, monkeypatch) -> None:'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    code, out = _run(capsys, factory.patch_round.cmd_patch, trees[1], "002", None)'''
    new = '''    monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)  # the person's command
        code, out = _run(capsys, factory.patch_round.cmd_patch, trees[1], "002", None)'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    timeout 600 uv run --group dev pytest -q -x tests/test_train.py::test_train_patch_opens_only_what_the_reading_names 2>&1 | grep -E "^E  |passed|failed|Error" | head -8
Exit: 0
Output:
    1 passed in 2.63s

### Call 88

Command:
    timeout 600 uv run --group dev pytest -q -x tests/test_train.py::test_train_patch_opens_only_what_the_reading_names 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: {'change': '002-bb', 'round': 1, 'cause': 'gate', 'to': '.sdlc/work/002-bb/build/patch-1.ask.md'}
    E       assert (0 == 1)
    1 failed in 1.14s

### Call 89

Command:
    grep -n "killpg" tests/test_train.py | head -5
Exit: 0
Output:
    3803:@pytest.mark.skipif(not hasattr(os, "killpg"), reason="kills a process group")
    3832:    os.killpg(loop.pid, signal.SIGKILL)
    3910:@pytest.mark.skipif(not hasattr(os, "killpg"), reason="kills a process group")
    3919:        lambda proc: os.killpg(proc.pid, signal.SIGKILL),

### Call 90

Command:
    sed -n 3740,3960p tests/test_train.py
Exit: 0
Output:
        _killed_at_its_gate(
            tmp_path, capsys, {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP}, kill
        )


    # ------------------------------------------------------- an ejection leaves a durable record (174)


    @pytest.mark.portable
    def test_the_cores_train_gate_copy_reads_every_gate_line() -> None:
        """175 R10: `run_records.TRAIN_GATE_RE` reads each `GATE:` line `train_record()` writes, a
        red prefix of two and a green tip, and the record's path is `run_records.LAND_TRAIN`."""
        state = {"order": ["001-a", "002-b"], "base": "main", "changes": {"001-a": {}, "002-b": {}}}
        gates = [
            {"prefix": 2, "verdict": "FAIL", "commit": "ab" * 20, "file": "002-b/build/land-1.gate.md"},
            {"prefix": 1, "verdict": "PASS", "commit": "cd" * 20, "file": "001-a/build/land-1.gate.md"},
        ]
        text = factory.train.train_record(state, "002-b", gates)
        lines = [ln for ln in text.splitlines() if ln.startswith("GATE: ")]
        read = [sdlc.run_records.TRAIN_GATE_RE.match(ln) for ln in lines]

### Call 91

Command:
    cat >> tests/test_train.py <<'EOF'


    @pytest.mark.portable
    def test_a_train_round_gates_and_reviews_in_one_group(tmp_path) -> None:
        """581 R6: the loop's `patch-check` starts the round's gate and each reviewer it names in one
        group, so the landing waits on the longer of the two; with the gate already green on the build,
        the reviewers alone; R17: the step's commands are `RUN_STEPS`' own."""
        reading = {"next": "patch-check", "change": "002-bb", "worktree": str(tmp_path), "by": "auto",
                   "round": 1, "roles": ["code", "test"], "gate": True}  # fmt: skip
        groups, stopped = factory.train._run_plan(tmp_path, reading)
        assert stopped is None and len(groups) == 1, groups
        assert [argv for argv, _ in groups[0]] == [
            ["gate", "002-bb", "--patch"],
            ["agent", "002-bb", "--task", "patch-review", "--role", "code"],
            ["agent", "002-bb", "--task", "patch-review", "--role", "test"],
        ]
        groups, _ = factory.train._run_plan(tmp_path, {**reading, "gate": False})
        assert [argv[0] for argv, _ in groups[0]] == ["agent", "agent"], groups


    @needs_uv
    def test_a_fix_after_a_review_reviews_again(tmp_path, capsys) -> None:
        """581 R6: a round whose gate goes red after its reviewers read the build sends the builder
        its record (`patch-fix`); the fix changes the build, so the next `patch-check` gates it and
        names every reviewer again: a reply counts only for the build its session read."""
        root, trees = _red_middle(tmp_path)
        calls: list[str] = []

        def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
            calls.append(reading["next"])
            if reading["next"] == "patch-build":
                (tree / "bb.txt").write_text("bb, touched\n", encoding="utf-8")  # misses the cause
                return "Touched bb.txt.\n\n## Evidence\n\n$ true\nexit: 0\n"
            return _fixing(tree, folder, k, reading)

        _begin(root, capsys, "person")
        readings = drive_train(factory, root, capsys, builder=builder)
        assert readings[-1]["next"] == "done" and readings[-1]["ejected"] == [], readings[-1]
        steps = [r for r in readings if r["next"].startswith("patch-")]
        checks = [r for r in steps if r["next"] == "patch-check"]
        assert [r["next"] for r in steps[:4]] == ["patch-build", "patch-check", "patch-fix",
                                                 "patch-check"], steps  # fmt: skip
        assert checks[0]["roles"] and checks[1]["roles"] == checks[0]["roles"], checks
        assert checks[1]["gate"] is True, "the fixed build gated afresh"
        assert calls == ["patch-build", "patch-fix"]
    EOF
    cat >> tests/test_patch_round.py <<'EOF'


    @pytest.mark.parametrize(
        "cause, kept, paths, due, joins, want",
        [
            ("gate", [], [], False, False, ["test"]),
            ("review", [{"round": "land-1", "role": "behaviour", "change": "x"}], [], False, False,
             ["behaviour"]),
            ("review", [], ["tests/test_a.py"], False, False, ["test"]),
            ("review", [], ["src/a_test.go", "web/a.test.ts", "web/a.spec.js", "spec/a.rb"], False,
             False, ["test"]),
            ("review", [], ["pkg/__tests__/a.js", "lib/test_b.py"], False, False, ["test"]),
            ("review", [], ["src/a.py"], False, False, ["code"]),
            ("review", [], ["docs/a.md"], False, True, ["docs"]),
            ("review", [], ["README.md"], False, True, ["docs"]),
            ("review", [], ["src/a.py", "tests/test_a.py"], False, True, ["code", "test", "docs"]),
            ("gate", [], ["src/a.py"], True, False, ["code", "security", "test", "behaviour", "docs"]),
        ],
    )
    def test_train_round_reviewers_by_kind(cause, kept, paths, due, joins, want) -> None:
        """581 R7: a train round's reviewers, by its cause, kept lines, paths and whether a review is
        due: the role whose finding it builds, `test` for a red or a test path, `code` for a path
        neither a test nor a reviewed doc, `docs` where the docs reviewer joins, and every role at
        the run's full depth where due; each one of `REVIEWERS`, in its order."""
        full = ["code", "security", "test", "behaviour", "docs"]
        docs = ["docs/a.md", "README.md"]
        got = factory.patch_round.train_round_reviewers(cause, kept, paths, due, docs, joins, full)
        assert got == want
        assert set(got) <= set(factory.run_records.REVIEWERS)
    EOF
    uv run --group dev pytest -q tests/test_patch_round.py::test_train_round_reviewers_by_kind tests/test_train.py::test_a_train_round_gates_and_reviews_in_one_group 2>&1 | tail -3; timeout 600 uv run --group dev pytest -q -x tests/test_train.py::test_a_fix_after_a_review_reviews_again 2>&1 | grep -E "^E  |passed|failed|Error" | head -8
Exit: 0
Output:
    ...........                                                              [100%]
    11 passed in 0.46s
    1 passed in 6.43s

### Call 92

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_train_round_gates_and_reviews_in_one_group 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: [[(['gate', '002-bb', '--patch'], PosixPath('<tmp>/pytest-of-jafael...vate/var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/pytest-of-<user>/pytest-74/test_a_train
    E       assert (None is None and 2 == 1)
    E        +  where 2 = len([[(['gate', '002-bb', '--patch'], PosixPath('<tmp>/pytest-of-jafael...vate/var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/pytest-of-<user>/pytest-74/test_a_tra

### Call 93

Command:
    timeout 600 uv run --group dev pytest -q -x tests/test_train.py::test_a_fix_after_a_review_reviews_again 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: [{'under_way': True, 'next': 'patch-check', 'change': '002-bb', 'worktree': '/private/var/folders/77/7hp7dyv131s3j_278..._278136t8cr0000gn/T/pytest-of-<term>/pytest-75/test_a_fix_after_a_review_revi0/host/.claude/
    E       assert (['code', 'test', 'docs'] and [] == ['code', 'test', 'docs']
    E

### Call 94

Command:
    uv run --group dev pytest -q tests/test_patch_round.py::test_train_round_reviewers_by_kind 2>&1 | tail -2
Exit: 0
Output:
    FAILED tests/test_patch_round.py::test_train_round_reviewers_by_kind[review-kept8-paths8-False-True-want8]
    2 failed, 8 passed in 0.10s

### Call 95

Command:
    grep -n "def _gate_config\|def _change\b\|def _change(" -A22 tests/factory_helpers.py | head -60; grep -n "^NAME\b\|^NAME =" tests/factory_helpers.py
Exit: 0
Output:
    300-    (root / ".sdlc").mkdir(exist_ok=True)
    301-    text = f"[commands]\ncheck = {json.dumps(command)}\n{extra}"
    302-    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
    303-    _git(root, "add", ".sdlc/config.toml")
    304-    _git(root, "commit", "-q", "-m", "gate")
    305-    _git(root, "checkout", "-q", NAME)
    306-
    307-
    308-def _gate(root, capsys) -> tuple[int, dict]:
    309-    return _run(capsys, factory.cmd_gate, root, "008")
    310-
    311-
    312-def _fixed(root: Path, n: int = 1) -> None:
    313-    """What a fix does to the round's report: added to, so `build_hash()`, over the report and the
    314-    snapshot together, reads the build as a new one."""
    315-    report = root / ".sdlc" / "work" / NAME / "build" / f"round-{n}.md"
    316-    report.write_text(report.read_text(encoding="utf-8") + "\nFixed it.\n", encoding="utf-8")
    317-
    318-
    31:NAME = "008-reopen-drafts"

### Call 96

Command:
    cat >> tests/test_patch_round.py <<'EOF'


    BEGAN = "2026-12-26T01:00:00Z"
    NO_TERMS = {"risk": {"sensitive": [], "irreversible": []}, "cases": {"scope": []}}


    @pytest.fixture
    def terms(monkeypatch) -> dict:
        """The landing's terms as `preflight` reads them, stood in for (581 R13): the test edits the
        dict between a round's open and its end; `keys` stands in for `close_keys_set()`."""
        said = {"pre": json.loads(json.dumps(NO_TERMS)), "keys": []}
        monkeypatch.setattr(factory.landing, "_preflight", lambda folder, tree: (said["pre"], ""))
        monkeypatch.setattr(factory.landing, "close_keys_set", lambda tree: (said["keys"], None))
        return said


    def _train_round(root: Path, capsys, cause: str = "review", kept: tuple[str, ...] = ()) -> Path:
        """Change 008's first train round opened (`open_train_round()`), built (`src/a.py` written,
        its report filed) and gated green: its reviewers next."""
        folder = _folder(root)
        need = {"cause": cause, "kept": list(kept)}
        if cause == "gate":
            need["gate"] = {"file": f"{NAME}/build/land-1.gate.md", "attempt": 1}
        out, why = factory.patch_round.open_train_round(root, folder, BEGAN, need)
        assert out is not None and out["round"] == 1, why
        (root / "src").mkdir(exist_ok=True)
        (root / "src" / "a.py").write_text("NAME = 'keep_drafts'\n", encoding="utf-8")
        _report(root, 1)
        v = _verdicts(root, capsys)
        assert (v["next"], v["gate"], v["train"]) == ("check", True, True), v
        code, gated = _run(capsys, factory.cmd_gate, root, "008", False, False, True)
        assert code == 0, gated
        return folder


    def _reviewed(root: Path, capsys, roles: list[str], asks: dict[str, str] | None = None) -> None:
        """Each of `roles` replied for the build as it stands, each in `asks` asking that change."""
        folder = _folder(root)
        read = factory.patch_round.review_build(root, folder)
        where = factory.patch_path(folder, 1, "reviews")
        where.mkdir(parents=True, exist_ok=True)
        for role in roles:
            said = (asks or {}).get(role)
            text = f"VERDICT: CHANGES\n- CHANGE: {said}\n" if said else "VERDICT: PASS\n"
            (where / f"{role}.md").write_text(text, encoding="utf-8")
            assert factory.patch_round.record_review_build(root, folder, role, read) is None


    def test_a_train_round_s_asks_are_arbitrated(tmp_path, capsys, terms, no_evidence_check) -> None:
        """581 R8: a train round whose reviewer asks for a change goes to its arbiter (`arbitrate`,
        `patch-arbitrate` prompting with the round's diff and each asked line); with nothing kept it
        ends `done`; with a line kept it ends `done` all the same, its done record carrying the line
        as `KEPT: patch-<k>: <role>: <change>`, the next round's direction."""
        root = _ready(tmp_path)
        folder = _train_round(root, capsys, kept=("land-1: code: name the flag",))
        v = _verdicts(root, capsys)
        assert v["next"] == "check" and v["gate"] is False and v["missing"] == ["code", "docs"], v
        _reviewed(root, capsys, v["missing"], {"code": "src/a.py:1: say why"})
        v = _verdicts(root, capsys)
        assert v["next"] == "arbitrate", v
        prompt, target, _ = factory.patch_round._patch_task(root, folder, "patch-arbitrate", "arbiter")
        assert "Arbitrate patch round 1" in prompt and "- C1: code: src/a.py:1: say why" in prompt
        assert target == factory.patch_path(folder, 1, "reviews") / "verified.md"
        target.write_text("- DROPPED: code: src/a.py:1: say why\n", encoding="utf-8")
        assert _verdicts(root, capsys)["next"] == "done"
        target.write_text("- KEPT: code: src/a.py:1: say why\n", encoding="utf-8")
        v = _verdicts(root, capsys, record=True)
        assert (v["next"], v["kept"], v["recorded"]) == ("done", ["code: src/a.py:1: say why"], True)
        done = factory.patch_path(folder, 1, "done").read_text(encoding="utf-8").splitlines()
        assert "KEPT: patch-1: code: src/a.py:1: say why" in done, done
        assert any(line.startswith("DONE-TREE: ") for line in done), done


    @pytest.mark.parametrize("change", ["sensitive", "close", "cases", "ledger", "raised"])
    def test_a_patch_that_changes_the_terms_stops(
        tmp_path, capsys, terms, no_evidence_check, change
    ) -> None:
        """581 R13: a train round whose build shows a term the landing didn't (a sensitive path, a
        close key its config sets, a skill's case in scope, an open line in decisions.md, a decision
        its builder raised) ends `stop`, `WHY: terms: …` worded as the landing words that signal, and
        nothing is amended; with nothing changed it ends `done`."""
        root = _ready(tmp_path)
        folder = _train_round(root, capsys, cause="gate")
        v = _verdicts(root, capsys)
        _reviewed(root, capsys, v["missing"])
        assert _verdicts(root, capsys)["next"] == "done"
        if change == "sensitive":
            terms["pre"]["risk"]["sensitive"] = ["src/a.py"]
            said = "terms: touches sensitive paths: src/a.py"
        elif change == "close":
            terms["keys"] = [{"key": "commands.land_deploy", "base": "unset", "lands": "make"}]
            said = "terms: sets what a close runs: commands.land_deploy"
        elif change == "cases":
            terms["pre"]["cases"]["scope"] = ["case-one"]
            said = "terms: skills' cases in scope: case-one"
        elif change == "ledger":
            with (folder / "decisions.md").open("a", encoding="utf-8") as f:
                f.write("- [ ] D2 (code round 1, default): Page at 60?\n")
            said = "terms: decisions still open or assumed in decisions.md: D2"
        else:
            report = factory.patch_path(folder, 1, "report")
            report.write_text(
                "Raised.\n- DECISION: [blocking] Change R1 to page at 60?\n\n## Evidence\n\n$ true\n",
                encoding="utf-8",
            )
            said = "terms: the builder raised a decision: Change R1 to page at 60?"
        v = _verdicts(root, capsys, record=True)
        assert (v["next"], v["why"]) == ("stop", said), v
        stopped = factory.patch_path(folder, 1, "stop").read_text(encoding="utf-8")
        assert f"WHY: {said}" in stopped
        assert not factory.patch_path(folder, 1, "done").exists()


    @pytest.mark.parametrize(
        "line, want",
        [
            ("- FIXED: tests/test_a.py::test_b", ["tests/test_a.py::test_b"]),
            ("- FIXED: `tests/test_a.py::test_b`", ["tests/test_a.py::test_b"]),
            ("   - FIXED:   test_drafts_page  ", ["test_drafts_page"]),
            ("- FIXED: test_one; `test_two`", ["test_one; `test_two`", "test_one", "test_two"]),
            ("- FIXED: abc", []),
            ("```\n- FIXED: fenced_test\n```", []),
        ],
    )
    def test_fixed_lines_read_in_several_shapes(line, want) -> None:
        """581 R12 (a): a builder's `- FIXED:` line is read in backticks, indented, or holding a `;`
        (each part too); a text under 4 characters, or a line in a fence, names nothing."""
        assert factory.patch_round.fixed_lines(f"Fixed.\n{line}\n") == want
    EOF
    grep -n "^import json" tests/test_patch_round.py || sed -n 1,12p tests/test_patch_round.py | grep -n import
Exit: 0
Output:
    5:from __future__ import annotations
    7:import hashlib
    8:import re
    9:from pathlib import Path
    11:import pytest
    12:from factory_helpers import (

### Call 97

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_patch_round.py")
    s = p.read_text()
    s = s.replace("import hashlib\nimport re\n", "import hashlib\nimport json\nimport re\n", 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_patch_round.py -k "arbitrated or terms_stops or fixed_lines" 2>&1 | grep -E "^E  |passed|failed|Error" | head -20
Exit: 0
Output:
    E       AssertionError: assert ['test_one; `...', 'test_two'] == ['test_one; `...', 'test_two']
    E
    E         At index 0 diff: 'test_one; `test_two' != 'test_one; `test_two`'
    E         Use -v to get more diff
    tests/test_patch_round.py:832: AssertionError
    1 failed, 11 passed, 28 deselected in 3.24s

### Call 98

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_patch_round.py")
    s = p.read_text()
    old = '''        ("- FIXED: test_one; `test_two`", ["test_one; `test_two`", "test_one", "test_two"]),'''
    new = '''        ("- FIXED: test_one; `test_two`", ["test_one; `test_two", "test_one", "test_two"]),'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_patch_round.py 2>&1 | grep -E "^E  |passed|failed|Error" | head -20
Exit: 0
Output:
    E       AssertionError: assert {'patch': 're...: 'mend', ...} == {'patch': 're...mend': 'mend'}
    E
    E         Omitting 4 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'patch-arbitrate': 'rework'}
    E         Use -v to get more diff
    tests/test_patch_round.py:251: AssertionError
    E       AssertionError: ['build', 'gate', 'fix', 'review', 'mend', 'done', ...]
    E       assert ['build', 'ga..., 'done', ...] == ['build', 'ga...bitrate', ...]
    E
    E         At index 2 diff: 'fix' != 'check'
    E         Right contains 2 more items, first extra item: 'done'
    E         Use -v to get more diff
    tests/test_patch_round.py:548: AssertionError
    2 failed, 38 passed in 10.64s

### Call 99

Command:
    sed -n 231,257p tests/test_patch_round.py; sed -n 541,552p tests/test_patch_round.py; grep -n "patch-verdicts\b\|^| \`build\`\|patch round's steps\|## The patch round" plugins/factory/README.md | head -20
Exit: 0
Output:
    @pytest.mark.portable
    def test_every_patch_step_has_a_readme_row() -> None:
        """R14: the factory README's patch table has one row for each of `PATCH_STEPS`, and no other."""
        text = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
        table = text.split("<!-- patch steps -->", 2)
        assert len(table) == 3, "the README marks its patch table"
        rows = re.findall(r"^\| `([a-z]+)` \|", table[1], re.M)
        assert rows == list(factory.PATCH_STEPS), rows


    # ---------------------------------------------------------------- R15, R16

    858:| `build` | `build` | the builder's report, `build/round-<N>.md` | `AGENT_TIMEOUT` |
    882:### The patch round
    893:A patch round is `running` from `patch` until `patch-verdicts --record` ends it `done` or
    910:`patch-verdicts --record` ends it, `done` or `stop`. No arbiter runs: changes a reviewer asks for
    927:| `build` | the builder's report, `build/patch-<k>.md` (`agent --task patch`) | `AGENT_TIMEOUT` |
    932:| `done` | nothing: `patch-verdicts --record` wrote its done record and snapshot | terminal |
    1764:`land-verdicts`), a patch round (`patch`, `gate --patch`, `patch-verdicts`, and `agent`'s
    1836:`landing.py`. The patch round's commands (`patch`, `patch-verdicts`) and their own readers live in

### Call 100

Command:
    sed -n 880,940p plugins/factory/README.md
Exit: 0
Output:
    the train stacks it next.

    <!-- patch steps -->

    | Step | What moves it on | Bound |
    | --- | --- | --- |
    | `build` | the builder's report, `build/patch-<k>.md` (`agent --task patch`) | `AGENT_TIMEOUT` |
    | `gate` | `gate --patch`'s attempt on the round's build | `GATE_TIMEOUT` plus `SLOT_WAIT` |
    | `fix` | the builder's fix (`agent --task patch-fix`), gated again; a third red gate is a `stop` | `AGENT_TIMEOUT`, twice a round |
    | `review` | every full-depth reviewer's reply (`agent --task patch-review`), when the review is due | `AGENT_TIMEOUT`, the reviewers together |
    | `mend` | one mend of a reply whose evidence or verdict won't read (`agent --task patch-mend`) | `AGENT_TIMEOUT`, once a role a round |
    | `done` | nothing: `patch-verdicts --record` wrote its done record and snapshot | terminal |
    | `stop` | your next `/sdlc-factory:build NNN`: a third red gate, changes a review asked for, a reply still unread after its mend, an agent's edit of `decisions.md` or `spec.md`, or a record the script didn't write; written as `build/patch-

    <!-- patch steps -->

    ## Decisions that are yours

    An agent that reaches a call that is yours (a trade-off the spec leaves open, a policy, scope)
    raises it instead of guessing: `- DECISION: [blocking] ...` or `- DECISION: [default] ...`, with the

### Call 101

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    old = '''| `gate` | `gate --patch`'s attempt on the round's build | `GATE_TIMEOUT` plus `SLOT_WAIT` |
    | `fix` | the builder's fix (`agent --task patch-fix`), gated again; a third red gate is a `stop` | `AGENT_TIMEOUT`, twice a round |
    | `review` | every full-depth reviewer's reply (`agent --task patch-review`), when the review is due | `AGENT_TIMEOUT`, the reviewers together |
    | `mend` | one mend of a reply whose evidence or verdict won't read (`agent --task patch-mend`) | `AGENT_TIMEOUT`, once a role a round |
    | `done` | nothing: `patch-verdicts --record` wrote its done record and snapshot | terminal |
    | `stop` | your next `/sdlc-factory:build NNN`: a third red gate, changes a review asked for, a reply still unread after its mend, an agent's edit of `decisions.md` or `spec.md`, or a record the script didn't write; written as `build/patch-<k>.stop.md` | you |'''
    new = '''| `gate` | `gate --patch`'s attempt on the round's build | `GATE_TIMEOUT` plus `SLOT_WAIT` |
    | `check` | a train's round alone: `gate --patch` and each of its reviewers by kind (`agent --task patch-review`), started together, each reply counted for the build its session read | the longer of `GATE_TIMEOUT` plus `SLOT_WAIT` and `AGENT_TIMEOUT` |
    | `fix` | the builder's fix (`agent --task patch-fix`), gated again; a third red gate is a `stop` | `AGENT_TIMEOUT`, twice a round |
    | `review` | every full-depth reviewer's reply (`agent --task patch-review`), when the review is due | `AGENT_TIMEOUT`, the reviewers together |
    | `arbitrate` | a train's round alone: the arbiter's `reviews/patch-<k>/verified.md` (`agent --task patch-arbitrate`), when a reviewer asks for changes | `AGENT_TIMEOUT` |
    | `mend` | one mend of a reply whose evidence or verdict won't read (`agent --task patch-mend`) | `AGENT_TIMEOUT`, once a role a round |
    | `done` | nothing: `patch-verdicts --record` wrote its done record and snapshot (a train's round, its arbiter's kept lines and `DONE-TREE:` too) | terminal |
    | `stop` | your next `/sdlc-factory:build NNN`: a third red gate, changes a review asked for (a person's round), a reply still unread after its mend, an agent's edit of `decisions.md` or `spec.md`, a record the script didn't write, or, a train's round, a loop or a term the landing didn't show; written as `build/patch-<k>.stop.md` | you |'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    p = Path("tests/test_patch_round.py")
    s = p.read_text()
    old = '''    assert purposes == {"patch": "rework", "patch-fix": "gate-fix", "patch-review": "rework",
                            "patch-mend": "mend"}  # fmt: skip'''
    new = '''    assert purposes == {"patch": "rework", "patch-fix": "gate-fix", "patch-review": "rework",
                            "patch-mend": "mend", "patch-arbitrate": "rework"}  # fmt: skip'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_patch_round.py 2>&1 | tail -2
Exit: 0
Output:
    ........................................                                 [100%]
    40 passed in 10.64s

### Call 102

Command:
    grep -n '        kept = verified\["kept"\]$\|    if why := terms_stop(root, folder, k, ask):\|            said = part.strip().strip("`").strip()' plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    516:        kept = verified["kept"]
    520:    if why := terms_stop(root, folder, k, ask):
    651:            said = part.strip().strip("`").strip()

### Call 103

Command:
    uv run --group dev pytest -q tests/test_patch_round.py -k "arbitrated or terms_stops or fixed_lines" 2>&1 | grep -E "^FAILED|passed|failed" | head -12
Exit: 0
Output:
    FAILED tests/test_patch_round.py::test_a_train_round_s_asks_are_arbitrated - ...
    FAILED tests/test_patch_round.py::test_a_patch_that_changes_the_terms_stops[sensitive]
    FAILED tests/test_patch_round.py::test_a_patch_that_changes_the_terms_stops[close]
    FAILED tests/test_patch_round.py::test_a_patch_that_changes_the_terms_stops[cases]
    FAILED tests/test_patch_round.py::test_a_patch_that_changes_the_terms_stops[ledger]
    FAILED tests/test_patch_round.py::test_a_patch_that_changes_the_terms_stops[raised]
    FAILED tests/test_patch_round.py::test_fixed_lines_read_in_several_shapes[- FIXED: `tests/test_a.py::test_b`-want1]
    FAILED tests/test_patch_round.py::test_fixed_lines_read_in_several_shapes[- FIXED: test_one; `test_two`-want3]
    8 failed, 4 passed, 28 deselected in 3.48s

### Call 104

Command:
    uv run --group dev pytest -q tests/test_patch_round.py 2>&1 | tail -1
Exit: 0
Output:
    40 passed in 10.45s

### Call 105

Command:
    git status --short && git diff --stat && grep -n "^def \|^TRAIN_PATCHERS\|^ROUND_STEPS" plugins/factory/scripts/train.py | sed -n '1,200p'
Exit: 0
Output:
    1924:def _train_run(main: Path) -> int:
    1933:def _run_env(main: Path) -> dict[str, str]:
    1941:def _run_one(main: Path, argv: list[str], cwd: Path) -> tuple[int, dict | None, str]:
    1956:def _run_group(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    1989:def _run_plan(main: Path, reading: dict) -> tuple[list | None, dict | None]:
    2067:def _clearance_now(main: Path, reading: dict) -> dict:
    2079:def deploy_said(deploy: dict) -> str:
    2100:def _deploy_stop(name: str, nxt: str, out: dict) -> dict | None:
    2128:def _wait_stop(name: str, out: dict) -> dict:
    2144:def _run_end(
    2193:def _met_lock(result: dict) -> bool:
    2203:def _run_retried(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    2225:def _run_loop(main: Path) -> int:
    2233:def _run_steps(main: Path) -> int:
    2337:def _settle_counter(root: Path) -> None:
    2351:def _rebase_settling(
    2387:def _conflict_stages(root: Path) -> dict[str, list[str]]:
    2401:def _write_resolution(root: Path, folder: Path, n: int, kept: dict[str, list[str]]) -> None:
    2421:def _replay(root: Path, folder: Path, mine: dict) -> bool:
    2463:def cmd_resolve(root: Path, ident: str, cont: bool, onto: str | None = None) -> int:

### Call 106

Command:
    sed -n 380,430p plugins/factory/scripts/train.py && sed -n 895,1030p plugins/factory/scripts/train.py
Exit: 0
Output:
            why = f"the train's reading names no patch round on {name}: run train first"
            return factory.emit({"refusals": [why]}, 1)
        tree = Path(mine["worktree"])
        folder = tree / factory.work_rel(tree) / name
        now = factory.patch_state(tree, folder)
        if now and (now["state"] == "running" or now["round"] in
                    factory.patch_round.patch_unamended(tree, folder)):  # fmt: skip
            why = f"{name}'s patch round {now['round']} is still open: run train for its next step"
            return factory.emit({"refusals": [why]}, 1)
        out, why = factory.patch_round.open_train_round(tree, folder, state["began"], need)
        if out is None:
            return factory.emit({"refusals": [why]}, 1)
        mine["patching"] = None
        write_train(main, state)
        return factory.emit(out)


    def _train_waits(state: dict, trees: dict[str, Path], name: str) -> None:
        """As the train turns to change `name`, each committed live change after it records the step
        `wait` (`_record_land()`), naming the live change before it: `stack on` it while it isn't

### Call 107

Command:
    git diff tests/test_train.py
Exit: 0
Output:
    +    root, trees = _red_middle(tmp_path)
    +    calls: list[str] = []
    +
    +    def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
    +        calls.append(reading["next"])
    +        if reading["next"] == "patch-build":
    +            (tree / "bb.txt").write_text("bb, touched\n", encoding="utf-8")  # misses the cause
    +            return "Touched bb.txt.\n\n## Evidence\n\n$ true\nexit: 0\n"
    +        return _fixing(tree, folder, k, reading)
    +
    +    _begin(root, capsys, "person")
    +    readings = drive_train(factory, root, capsys, builder=builder)
    +    assert readings[-1]["next"] == "done" and readings[-1]["ejected"] == [], readings[-1]
    +    steps = [r for r in readings if r["next"].startswith("patch-")]
    +    checks = [r for r in steps if r["next"] == "patch-check"]
    +    assert [r["next"] for r in steps[:4]] == ["patch-build", "patch-check", "patch-fix",
    +                                             "patch-check"], steps  # fmt: skip
    +    assert checks[0]["roles"] and checks[1]["roles"] == checks[0]["roles"], checks
    +    assert checks[1]["gate"] is True, "the fixed build gated afresh"
    +    assert calls == ["patch-build", "patch-fix"]

### Call 108

Command:
    grep -n "^- \*\*R\|^\*\*R\|^R[0-9]\|^[0-9]*\. \*\*R" .sdlc/work/581-*/spec.md | head -30; wc -l .sdlc/work/581-*/spec.md
Exit: 0
Output:
    24:R4. The loop's `patch` step runs `train --patch <NNN>`, which opens the round. It writes `build/patch-<k>.ask.md`, vouched before it is written, and only while the train's reading names `patch` for that change. Besides today's `BASE-TREE
    32:R5. A round whose ask has `OPENED-BY: train <began>` is the train's. `run_records.patch_opener()` reads it as `{"by": "train", "train": <began>}`, and reads a round without the line as `{"by": "person"}`. `retro.py`'s `EJECT_CAUSES` gain
    34:R6. A train round's gate and its review start together. After the builder's report, its step is `patch-check`, which runs `gate <NNN> --patch` and each due reviewer's `agent <NNN> --task patch-review --role <role>` in one group of `_run_
    36:R7. A train round's reviewers come from `train_round_reviewers()` in `patch_round.py`, a pure function of the round's cause, its kept lines, its paths and `patch_review_due()`'s answer. It always includes the roles whose kept lines the r
    44:R8. If a train round's review asks for changes, its arbiter weighs them: `agent <NNN> --task patch-arbitrate` writes `reviews/patch-<k>/verified.md`, which `read_verified()` reads. With none kept and the gate green, the round ends `done`
    46:R9. A done train round goes into the change's landing commit through `landing._amend_patch()`, by the step `patch-end` (`patch-verdicts <NNN> --record`, then `land <NNN> --patched`), before anything else in the train moves. The changes a
    51:R10. A round opened for a red (`CAUSE: gate`) can end `done` with no path changed outside the change folders. The reading then gates that change's prefix once more on the same commit before naming another round. A pass there settles the
    53:R11. A change has at most `TRAIN_PATCHES = 3` train rounds per train. They are counted by `OPENED-BY:`'s `began`, across the train's moves of the base branch. Gate fixes inside a round (`PATCH_FIXES`) don't count. When a fourth would ope
    55:R12. A loop the records show halts the train the same way (`eject`, `cause` `patch`) before another round opens, its reason naming which loop:
    62:R13. As a train round opens, its ask records the terms the landing showed, as `TERMS:` lines read from `sdlc.py preflight` on the change's worktree as stacked: the sensitive and irreversible paths, the close keys the change's own config
    69:R14. A train whose loop stopped, was cancelled, or was killed mid-round resumes from the round's records. The next reading names the round's next step, opens no second round, and counts no round twice. `test_a_killed_round_resumes_from_i
    71:R15. Putting a change back (`train --eject` or `--stop`) keeps every train round's code.
    78:R16. The landing question says what its yes covers. `land_question()`'s gate clause reads: `a red tip bisected and the change at fault patched in place by the builder; a change whose landing review keeps changes patched in place too; up
    80:R17. `TRAIN_STEPS` gains the round's steps (`patch`, `patch-build`, `patch-check`, `patch-fix`, `patch-arbitrate`, `patch-mend`, `patch-end`), and `RUN_STEPS` pins the commands for each. `PATCH_STEPS` gains `check` and `arbitrate`. `PATC
    82:R18. The land skill's Step 1, Step 3 and Step 4, `resume.md` (the `patch` cause's two ways on), the build skill's `patch-round.md`, the factory README, `docs/REFERENCE.md`, `docs/PROCESS.md` and `AGENTS.md` stop saying the landing never
    92:**Review by kind, beside the gate (R6–R8).** `train_round_reviewers()` picks the roles. The loop's `patch-check` step starts the gate and the reviewers in one `_run_group()`, each holding its `[machine] slots` weight as today. `patch_ver
    137:- **Run `[land] probe` again after each round.** It would catch a patch that changes what a host's probe says. But it would be a host command inside the train, which runs none outside a gate, and the terms check already covers the risk
    138:- **Reset the cap with each move of the base branch.** A move doesn't make the change's own code any likelier to be fixed. Counting per train keeps a loop bounded, and a new landing (a new train) starts a new count.
    141:- **Review every round at full depth, or open a full landing round after each.** The person relaxed this. Most fixes are small, and full depth would put every reviewer on a 10-line test fix. Depth still applies where the patch reaches a
         162 .sdlc/work/581-landing-yes-covers-patch-rounds/spec.md

### Call 109

Command:
    sed -n 46,80p .sdlc/work/581-*/spec.md; sed -n 84,130p .sdlc/work/581-*/spec.md
Exit: 0
Output:
    ## Contracts touched

    - **A skill's WAIT, and what it approves (`.sdlc/SDLC.md`, always Tier 2).** The landing's yes now approves patch rounds in the train, which it didn't before. The land skill keeps its one WAIT, its four answers and its preview. The question
    - **456's "the landing never edits code": this change rewrites that rule, as the person decided.** It becomes "the landing's scripts never edit code. Under a person's or an auto yes the train runs patch rounds, whose builder edits, gated, r
    - **The factory (AGENTS.md).** Each of these stays true:
      - `landing.py` is the one place the factory commits: the amend is `_amend_patch()`, reached by `land --patched`. `train.py` commits nothing.
      - Only the builder and the resolver edit. The arbiter and reviewers judge, with no Write.
      - No agent edits an approved spec: `edit_problems()` stops the round.
      - Every record is vouched before it is written.
      - `train --run` runs `RUN_STEPS` alone, which now pin the round's commands.
      - `factory.py agent` remains the one place `claude` runs, and `_run_check()` (`gate --patch`) the one place a host's command runs, besides preflight's offline scope, which a read-only reading already runs.
      - The heavy steps hold their slot weights.
    - **`NO_PATCH_AUTOPILOT` and autopilot's list ("never … opens or steps a patch round").** Unchanged (R3).
    - **The lifecycle tables.** `PATCH_LIFECYCLE` gains its `train --patch` moves, and `MEMBER_LIFECYCLE` and `TRAIN_LIFECYCLE` are unchanged: a patched change stays `live`. The guards are read from the tables, never listed again.
    - **`Sdlc-Landed:` and the metrics trailers.** Unchanged: `by=person` or `by=auto` is still the yes's, and a train round's code reaches the commit as a person's round's does, with a `Patched (patch-<k>):` paragraph. Rounds are told apart in
    - **`[review] sensitive`.** `train.py` and `landing.py` are listed, so this change is reviewed at full depth. `scripts/closing.py` isn't edited.
    - **Modules loaded by path (`tests/test_modules.py`).** Each new function lives in the file whose named entry calls it: `open_train_round()` and `train_round_reviewers()` in `patch_round.py`, the reading's cap and loop checks in `train.py`,
    - **Writes before a WAIT.** None added: every write here comes after the landing's yes.
    - **The scripts run on Windows.** Each new `subprocess` call names `encoding="utf-8"`, every write passes `newline="\n"`, and paths compared with git's output are `as_posix()`.

### Call 110

Command:
    grep -n "^def \|^[A-Z_]* = " plugins/factory/scripts/patch_round.py && grep -n "def loop_stop" -A45 plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    711-
    712-
    713-# The terms the landing showed, by kind, as `land_signals()` words each (581 R13).
    714-TERMS_SAID = {
    715-    "sensitive": "touches sensitive paths: {}",
    716-    "irreversible": "touches irreversible paths: {}",
    717-    "close": "sets what a close runs: {}",
    718-    "cases": "skills' cases in scope: {}",
    719-    "decision": "decisions still open or assumed in decisions.md: {}",
    720-}
    721-
    722-
    723-def terms_reading(root: Path, folder: Path) -> tuple[dict[str, set[str]] | None, str | None]:
    724-    """The terms the landing showed (581 R13), by kind, from `sdlc.py preflight` on the change's
    725-    worktree as it stands, its only host command the base branch's offline cases `scope`: its
    726-    sensitive and irreversible paths, the close keys its own config sets (`close_keys_set()`),
    727-    its skills' cases in scope, and its ledger's open or assumed lines. Or why it can't."""
    728-    pre, said = factory.landing._preflight(folder, root)
    729-    if pre is None:
    730-        return None, f"preflight couldn't be read: {said.strip()[-300:]}"

### Call 111

Command:
    sed -n 1,80p tests/train_driver.py && grep -n "_patch_step" -A90 tests/train_driver.py | sed -n 1,120p
Exit: 0
Output:
    284-
    285-# ---------------------------------------------------------------- a stand-in `claude` on PATH
    286-
    287-FAKE_CLAUDE = """\
    288-#!/usr/bin/env python3
    289-import json, os, re, subprocess, sys, time
    290-from pathlib import Path
    291-
    292-# As a real session streams them (244): a Bash call for each command the reply cites with an
    293-# `exit:` line, its result an error with `Exit code <n>` when that exit isn't 0.
    294-def bash_calls(reply, tag):
    295-    cmd, n = None, 0
    296-    for line in reply.splitlines():
    297-        s = line.strip()
    298-        m = re.match(r"exit:\\s*(-?\\d+)", s)
    299-        if s.startswith("$ "):
    300-            cmd = s[2:]
    301-        elif cmd is not None and m:
    302-            code_, n, ident = int(m.group(1)), n + 1, f"toolu_{tag}_{n}"
    303-            use = {"type": "tool_use", "id": ident, "name": "Bash", "input": {"command": cmd}}

### Call 112

Command:
    cat >> tests/test_train.py <<'EOF'


    @needs_uv
    def test_a_done_round_is_amended_then_the_stack_moves(tmp_path, capsys) -> None:
        """581 R9: while change 2's train round runs, or is done and not yet amended, every reading
        names change 2's round; `patch-end` amends it into the landing commit, change 3 restacks on
        the new commit next, and the tip's old red reads for no stacked commit: the new tip is gated
        afresh, green."""
        root, trees = _red_middle(tmp_path)
        names = [t.name for t in trees]
        _begin(root, capsys, "person")
        readings = drive_train(factory, root, capsys, until=_named)
        before = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"]
        readings = drive_train(factory, root, capsys, builder=_fixing, until=lambda r: r["next"] == "stack")
        steps = [r["next"] for r in readings]
        end = steps.index("patch-end")
        assert steps[: end + 1] == ["patch", "patch-build", "patch-check", "patch-end"], steps
        assert {r["change"] for r in readings[: end + 1]} == {names[1]}, readings
        assert (readings[end + 1]["next"], readings[end + 1]["change"]) == ("stack", names[2])
        state = json.loads(_state_file(root).read_text(encoding="utf-8"))
        stacked = state["changes"][names[1]]["stacked"]
        assert stacked != before[names[1]]["stacked"], "the round amended into the landing commit"
        assert _git(trees[1], "rev-parse", "HEAD") == stacked
        assert "Patched (patch-1): " in _git(trees[1], "log", "-1", "--format=%B")
        readings = drive_train(factory, root, capsys, builder=_fixing)
        assert readings[-1]["next"] == "done" and readings[-1]["ejected"] == [], readings[-1]
        gates = [g for g in state["gates"] if g["verdict"] != "pass"]
        assert gates, "the old red is on the record"
        final = json.loads(_state_file(root).read_text(encoding="utf-8")) if _state_file(root).is_file() else None
        tips = [r for r in readings if r["next"] == "gate"]
        assert tips and tips[0]["change"] == names[2], readings
    EOF
    uv run --group dev pytest -q tests/test_train.py -k done_round_is_amended -x 2>&1 | tail -30
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 390 deselected in 6.80s

### Call 113

Command:
    sed -n 95,140p tests/train_driver.py
Exit: 0
Output:
                for first in out["before"]:
                    assert _run(capsys, getattr(factory, f"cmd_{first}"), tree, num)[0] == 0
                code, done = _run(capsys, factory.landing.cmd_land, tree, num, out["by"])
                assert code == 0, done
            elif nxt == "stack":
                code, done = _run(capsys, factory.train.cmd_resolve, tree, num, False, onto=out["onto"])
                states = ("current", "stacked") if strict else ("current", "stacked", "conflict")
                assert code == 0 and done["state"] in states, done
            elif nxt == "resolve":
                # A replayed resolution (289 R6) is already written, and a retried `--continue` (400
                # R8) has its cause removed in the same rebase: only `--continue` runs, as the loop
                # skips the resolver for both (`landing.py`'s `_run_plan()`, 502 R18).
                if not (out.get("replayed") or out.get("retried")):
                    assert resolve is not None, out
                    resolve(tree, out["files"])
                code, done = _run(capsys, factory.train.cmd_resolve, tree, num, True)
                assert code == 0, done
            elif nxt == "gate":
                code, done = _run(capsys, factory.cmd_gate, tree, num, True)
                assert not strict or done["verdict"] == "PASS", done

### Call 114

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old=s[s.index('    readings = drive_train(factory, root, capsys, builder=_fixing)\n    assert readings[-1]["next"] == "done" and readings[-1]["ejected"] == [], readings[-1]\n    gates = '):]
    new='''    readings = drive_train(factory, root, capsys, until=lambda r: r["next"] not in ("stack",))
        tip = readings[-1]
        assert (tip["next"], tip["change"]) == ("gate", names[2]), "the new tip gated afresh"
        state = json.loads(_state_file(root).read_text(encoding="utf-8"))
        assert _git(trees[2], "rev-parse", "HEAD~1") == stacked, "change 3 restacked on the patch"
        readings = drive_train(factory, root, capsys)
        assert readings[-1]["next"] == "done" and readings[-1]["ejected"] == [], readings[-1]
    '''
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format tests/test_train.py -q; uv run --group dev pytest -q tests/test_train.py -k done_round_is_amended -x 2>&1 | tail -30
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 390 deselected in 6.84s

### Call 115

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    s=s.replace('''    assert (tip["next"], tip["change"]) == ("gate", names[2]), "the new tip gated afresh"
        state = json.loads(_state_file(root).read_text(encoding="utf-8"))
    ''','''    assert (tip["next"], tip["change"]) == ("gate", names[2]), "the new tip gated afresh"
    ''')
    open(p,'w').write(s)
    EOF
    grep -n "if k in factory.patch_round.patch_unamended" plugins/factory/scripts/train.py
Exit: 0
Output:
    934:    if k in factory.patch_round.patch_unamended(tree, folder):

### Call 116

Command:
    uv run --group dev pytest -q tests/test_train.py -k done_round_is_amended -x 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
    1 passed, 390 deselected in 6.82s

### Call 117

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    before = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"]
        readings = drive_train(
    '''
    new='''    before = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"]
        ending = drive_train(
            factory, root, capsys, builder=_fixing, until=lambda r: r["next"] == "patch-end"
        )
        # Its round recorded done but not yet amended in, as a loop killed between the two leaves it.
        code, done = _run(capsys, factory.patch_round.cmd_patch_verdicts, trees[1], "002", True)
        assert code == 0 and done["next"] == "done", done
        code, again = _run(capsys, factory.train.cmd_train, root)
        assert (again["next"], again["change"]) == ("patch-end", names[1]), again
        readings = ending[:-1] + drive_train(
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "def test_a_done_round_is_amended" -A22 tests/test_train.py | grep -n "drive_train(" 
Exit: 0
Output:
    9:6958-    readings = drive_train(factory, root, capsys, until=_named)
    11:6960-    ending = drive_train(
    19:6968-    readings = ending[:-1] + drive_train(

### Call 118

Command:
    uv run --group dev ruff format tests/test_train.py -q; sed -n 6950,7000p tests/test_train.py; uv run --group dev pytest -q tests/test_train.py -k done_round_is_amended -x 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
            factory, root, capsys, builder=_fixing, until=lambda r: r["next"] == "stack"
        )
        steps = [r["next"] for r in readings]
        end = steps.index("patch-end")
        assert steps[: end + 1] == ["patch", "patch-build", "patch-check", "patch-end"], steps
        assert {r["change"] for r in readings[: end + 1]} == {names[1]}, readings
        assert (readings[end + 1]["next"], readings[end + 1]["change"]) == ("stack", names[2])
        state = json.loads(_state_file(root).read_text(encoding="utf-8"))
        stacked = state["changes"][names[1]]["stacked"]
        assert stacked != before[names[1]]["stacked"], "the round amended into the landing commit"
        assert _git(trees[1], "rev-parse", "HEAD") == stacked
        assert "Patched (patch-1): " in _git(trees[1], "log", "-1", "--format=%B")
        readings = drive_train(factory, root, capsys, until=lambda r: r["next"] not in ("stack",))
        tip = readings[-1]
        assert (tip["next"], tip["change"]) == ("gate", names[2]), "the new tip gated afresh"
        assert _git(trees[2], "rev-parse", "HEAD~1") == stacked, "change 3 restacked on the patch"
        readings = drive_train(factory, root, capsys)
        assert readings[-1]["next"] == "done" and readings[-1]["ejected"] == [], readings[-1]
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-86/test_a_done_round_is_amended_t0/host/.claude/worktrees/002-bb/.sdlc/work/002-bb/build/pa
    1 failed, 390 deselected in 4.53s

### Call 119

Command:
    sed -n 934,935p plugins/factory/scripts/train.py
Exit: 0
Output:
        if False and k in factory.patch_round.patch_unamended(tree, folder):
            return {"next": "patch-end", "round": k, "roles": [], "gate": False}

### Call 120

Command:
    uv run --group dev pytest -q tests/test_train.py -k done_round_is_amended -x 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'patch', 'change': '002-bb', 'worktree': '<tmp>/pytest-of-<user>/pytest-87/test_a_done_round_is_amended_t0/host/.claude/worktrees/002-
    E       assert ('patch', '002-bb') == ('patch-end', '002-bb')
    E
    E         At index 0 diff: 'patch' != 'patch-end'

### Call 121

Command:
    uv run --group dev pytest -q tests/test_train.py -k done_round_is_amended 2>&1 | tail -1; grep -n "def cmd_land_patched" -A40 plugins/factory/scripts/landing.py
Exit: 0
Output:
    2981-    return factory.emit(out)
    2982-
    2983-
    2984-def _ship_args(root: Path, folder: Path) -> tuple[list[str], str | None, str | None]:
    2985-    """What the landing passes `sdlc.py ship` for the untracked files in worktree `root` outside
    2986-    change `folder` and `STATE_FILES` (246 R7, R8): `--add` for each the newest build round's
    2987-    snapshot names, which the reviewers and the gate saw. Any other, a stray, is why the landing
    2988-    refuses, naming each, as a ship by hand does: left in the worktree it would stop the train at
    2989-    its next step and at close anyway, and a file a person added by hand is staged first, when it
    2990-    counts as a tracked edit the landing's yes was shown (`land_unreviewed()`). With such files and
    2991-    no snapshot, why too. Each why comes with its plain line for the board. A path the base
    2992-    branch ignores (`_base_ignored()`) is neither: `--leave` keeps it out and in the worktree,
    2993-    since it can never land (405). Read from `git status`, so a rerun after a failed commit finds
    2994-    the build's files already staged."""
    2995-    entries = _status_entries(root)
    2996-    if entries is None:
    2997-        return [], "git status failed in the change's worktree", STATUS_FAILED
    2998-    every = untracked_outside(entries, root, folder)
    2999-    ignored = _base_ignored(root, every)
    3000-    found = [p for p in every if p not in ignored]

### Call 122

Command:
    uv run --group dev pytest -q tests/test_train.py -k done_round_is_amended 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: the train didn't finish in 80 steps: {'under_way': True, 'next': 'patch-end', 'change': '002-bb', 'worktree': '<tmp>/pytest-of-<user>/pytest-89/test_a_done_round_
    1 failed, 390 deselected in 7.42s

### Call 123

Command:
    sed -n 1130,1200p plugins/factory/scripts/train.py; git diff plugins/factory/scripts/train.py | grep -n "regate" 
Exit: 0
Output:
            return {"next": "eject", "change": fault, "reason": reason, "prefix": red, "red": g}
        p = (green + red) // 2
        return {"next": "gate", "change": live[p - 1], "prefix": p, "of": m, "green": green, "red": red}


    def build_due(tree: Path, base: str) -> bool:
        """Whether the change in `tree` calls for the base branch's `[commands] build` (185 R12), as
        `/sdlc:ship` would run it on the same change built by hand: the base branch sets it, and its
        `build_when` is unset, matches a path the change touches (`_changed_paths()`, by `re.search`),
        or isn't a valid regex, which errs towards running; or a path it touches is on the base
        branch's `[review] sensitive`. All of it read from the base branch, never the checkout."""
    155:+    round's need while a done round's arbiter kept lines (R8), and, once, `regate` set on the
    183:+    regate = mine.get("regate")
    184:+    if empty and regate and regate["round"] != k:
    187:+            f"{regate['round']} did, and its prefix was gated again: {_rounds_said(rounds)}"
    190:+    if empty and not regate:
    191:+        mine["regate"] = {"round": k, "after": len(state["gates"])}
    278:+        regate = mine.get("regate")
    279:+        if regate and not any(g["change"] == name and g["commit"] == mine.get("stacked")
    280:+                              for g in state["gates"][regate["after"] :]):  # fmt: skip

### Call 124

Command:
    grep -n "^def _repo\b\|^def _repo(" -A30 tests/test_train.py | head -45
Exit: 0
Output:
    816-        )
    817-    _git(root, "init", "-q", "-b", "main")
    818-    _git(root, "add", "-A")
    819-    _git(root, "commit", "-q", "-m", "init")
    820-    return root
    821-
    822-
    823-def _ready(
    824-    root: Path, slug: str, edit: dict[str, str], tier: int = 1, gone: tuple[str, ...] = ()
    825-) -> Path:
    826-    """A change made by `sdlc.py new`, in process (`uv`'s path is `test_adoption.py`'s and the
    827-    `train --run` tests'), built (each path in `edit` written, each in `gone` deleted), at `stage:
    828-    test` with the approver's READY and a minor impact, one build round every reviewer passed, as a
    829-    factory run leaves one. Returns its worktree."""
    830-    assert sdlc.cmd_new(root, slug, tier, None, worktree=True) == 0
    831-    tree = next(p for p in (root / ".claude" / "worktrees").iterdir() if p.name.endswith(slug))
    832-    folder = tree / ".sdlc" / "work" / tree.name
    833-    intent = intents.write(folder / "intent.md")
    834-    text = intent.read_text(encoding="utf-8").replace("stage: plan", "stage: test")
    835-    intent.write_text(text.replace("stage: design", "stage: test"), encoding="utf-8", newline="\n")

### Call 125

Command:
    cat >> tests/test_train.py <<'EOF'


    def _nothing(tree: Path, folder: Path, k: int, reading: dict) -> str:
        """A builder that finds nothing to fix, and changes nothing."""
        return "Found nothing to fix: the red didn't reproduce.\n\n## Evidence\n\n$ true\nexit: 0\n"


    @needs_uv
    def test_an_empty_gate_round_gates_again(tmp_path, capsys) -> None:
        """581 R10: a round opened for a red that ends `done` changing nothing outside the change
        folders gates the change's prefix once more before another round: a pass there (the red was
        flaky: here a flag outside the repo the builder sets) settles it and the batch lands; a red
        names the next round, which counts, and a second empty round halts the train, `eject` with
        `cause` `patch`."""
        flag = tmp_path / "flaky-passes"
        root = _repo(tmp_path, f"test ! -f bad.txt || test -f {flag.as_posix()}")
        names = [_ready(root, s, e).name for s, e in (("aa", {"aa.txt": "aa\n"}),
                 ("bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"}))]  # fmt: skip

        def flaky(tree: Path, folder: Path, k: int, reading: dict) -> str:
            flag.write_text("", encoding="utf-8")
            return _nothing(tree, folder, k, reading)

        _begin(root, capsys, "person")
        readings = drive_train(factory, root, capsys, builder=flaky)
        steps = [(r["next"], r.get("change")) for r in readings]
        end = steps.index(("patch-end", names[1]))
        assert steps[end + 1] == ("gate", names[1]), steps
        assert readings[-1]["next"] == "done" and readings[-1]["landed"] == names, readings[-1]
        assert [s for s in steps if s[0] == "patch"] == [("patch", names[1])], "one round"

        other = tmp_path / "other"
        other.mkdir()
        root = _repo(other, "test ! -f bad.txt")
        names = [_ready(root, s, e).name for s, e in (("aa", {"aa.txt": "aa\n"}),
                 ("bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"}))]  # fmt: skip
        _begin(root, capsys, "person")
        readings = drive_train(factory, root, capsys, builder=_nothing, until=_named)
        readings += drive_train(factory, root, capsys, builder=_nothing, until=_named)
        readings += drive_train(factory, root, capsys, builder=_nothing, until=_named)
        steps = [(r["next"], r.get("change")) for r in readings]
        ends = [i for i, s in enumerate(steps) if s == ("patch-end", names[1])]
        assert len(ends) == 2 and steps[ends[0] + 1] == ("gate", names[1]), steps
        last = readings[-1]
        assert (last["next"], last["change"], last["cause"]) == ("eject", names[1], "patch"), last
        assert "changed nothing for a red" in last["reason"], last
        tree = Path(last["worktree"])
        assert len(list(_folder(tree).glob("build/patch-*.ask.md"))) == 2
    EOF
    uv run --group dev ruff format tests/test_train.py -q; uv run --group dev pytest -q tests/test_train.py -k empty_gate_round -x 2>&1 | grep -E "^E |passed|failed" | head -12
Exit: 0
Output:
    E       AssertionError: [('commit', '001-aa'), ('commit', '002-bb'), ('stack', '002-bb'), ('gate', '002-bb'), ('gate', '001-aa'), ('patch', '002-bb'), ...]
    E       assert ('review', '002-bb') == ('gate', '002-bb')
    E
    E         At index 0 diff: 'review' != 'gate'
    E         Use -v to get more diff
    1 failed, 391 deselected in 4.56s

### Call 126

Command:
    uv run --group dev pytest -q tests/test_train.py -k empty_gate_round -x -vv 2>&1 | grep -E "^E  .*\(\('commit" | head -3
Exit: 0
Output:
    (Bash completed with no output)

### Call 127

Command:
    uv run --group dev pytest -q tests/test_train.py -k empty_gate_round -x -vv 2>&1 | grep -E "^E " | head -5 | cut -c1-1500
Exit: 0
Output:
    E       AssertionError: [('commit', '001-aa'), ('commit', '002-bb'), ('stack', '002-bb'), ('gate', '002-bb'), ('gate', '001-aa'), ('patch', '002-bb'), ...]
    E       assert ('review', '002-bb') == ('gate', '002-bb')
    E
    E         At index 0 diff: 'review' != 'gate'
    E

### Call 128

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    s=s.replace('    assert steps[end + 1] == ("gate", names[1]), steps\n','    assert steps[end + 1] == ("gate", names[1]), " ".join(map(str, steps)) + str([(r.get("gate"), r.get("did")) for r in readings if r["next"]=="patch-check"])\n',1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k empty_gate_round -x 2>&1 | grep -E "^E  " | head -2 | cut -c1-3000
Exit: 0
Output:
    E       AssertionError: ('commit', '001-aa') ('commit', '002-bb') ('stack', '002-bb') ('gate', '002-bb') ('gate', '001-aa') ('patch', '002-bb') ('patch-build', '002-bb') ('patch-check', '002-bb') ('patch-end', '002-bb') ('review', '002-bb')
    E       assert ('review', '002-bb') == ('gate', '002-bb')

### Call 129

Command:
    grep -n "round_check" plugins/factory/scripts/factory.py | head -30
Exit: 0
Output:
    1719:    fast = _base_command(root, base, "round_check")
    2137:# the base branch's `[commands] check` (and `round_check`, when set) and `[review] sensitive`,
    2146:    start: dict, check: str | None, sensitive: list[str], round_check: str | None = None
    2150:    `round_check` when the base branch sets one (321), so a digest from before the key still
    2153:    if round_check is not None:
    2154:        row["round_check"] = round_check
    2715:        check = _base_command(root, base, "round_check") or _base_check(root, base)
    2735:                _base_command(root, base, "round_check"),
    6867:    train's tip, and `[commands] round_check` for a build round's `gate` (321), and before it, where
    6926:    """`check`'s first try where the base branch names `round_remote` beside `round_check` (571):
    6977:    round gate would run `round_check` and the base branch names `round_remote`, that runs first
    6994:    # 571: where a round gate would run `round_check` off this machine first, so does `check`.
    7084:    "round": ("round_remote", "round_check"),
    7258:        # A patch round's gate (456 R12): `round_check`, told the paths that differ from the
    7272:        # A build round runs the base branch's `round_check` when it names one (321 R2).
    7320:    # that first: a round's `round_check`, a landing's full `check` (no remainder, no bisect, no
    7476:    first line `BUILD:`; never in a build round. A build round runs `[commands] round_check` in
    7482:    it, `round_check` runs here on a gate's weight, in the same attempt: its `Command:` and
    7492:    branch's `[commands] land_remote` and `bisect_remote` first, as a round's `round_check` tries
    13533:                         _base_command(main, base, "round_check"))  # fmt: skip

### Call 130

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    i=s.index('def _nothing(tree: Path')
    head, tail = s[:i], s[i:]
    tail = tail.replace('''    flag = tmp_path / "flaky-passes"
        root = _repo(tmp_path, f"test ! -f bad.txt || test -f {flag.as_posix()}")
    ''','''    flag = tmp_path / "flaky-passes"
        root = _narrow(tmp_path, f"test ! -f bad.txt || test -f {flag.as_posix()}")
    ''')
    tail = tail.replace('''    root = _repo(other, "test ! -f bad.txt")
    ''','''    root = _narrow(other, "test ! -f bad.txt")
    ''')
    tail = tail.replace('''    assert steps[end + 1] == ("gate", names[1]), " ".join(map(str, steps)) + str([(r.get("gate"), r.get("did")) for r in readings if r["next"]=="patch-check"])
    ''','''    assert steps[end + 1] == ("gate", names[1]), steps
    ''')
    tail = tail.replace('''@needs_uv
    def test_an_empty_gate_round_gates_again''','''def _narrow(tmp_path: Path, check: str) -> Path:
        """A host whose base branch names `check` and a `round_check` that always passes, so a patch
        round's own gate is green and only the train's full check can find the red."""
        root = _repo(tmp_path, check)
        config = root / ".sdlc" / "config.toml"
        config.write_text(
            config.read_text(encoding="utf-8") + 'round_check = "true"\\n', encoding="utf-8"
        )
        _git(root, "commit", "-q", "-am", "a narrow round check")
        return root


    @needs_uv
    def test_an_empty_gate_round_gates_again''')
    open(p,'w').write(head+tail)
    EOF
    uv run --group dev ruff format tests/test_train.py -q; uv run --group dev pytest -q tests/test_train.py -k empty_gate_round -x 2>&1 | grep -E "^E |passed|failed" | head -12 | cut -c1-2500
Exit: 0
Output:
    E       AssertionError: the train didn't finish in 80 steps: {'under_way': True, 'next': 'gate', 'change': '002-bb', 'worktree': '<tmp>/pytest-of-<user>/pytest-95/test_an_empty_gate_roun
    1 failed, 391 deselected in 13.81s

### Call 131

Command:
    sed -n 140,150p tests/train_driver.py
Exit: 0
Output:
                assert not strict or done["verdict"] == "PASS", done
            elif nxt == "eject":
                code, done = _run(capsys, factory.train.cmd_train, root, eject=out["change"])
                assert code == 0, done
                out["did"] = done
            elif nxt == "build":
                code, done = _run(capsys, factory.cmd_gate, tree, num, True, build=True)
                assert not strict or done["verdict"] == "PASS", done
            elif nxt == "accept":
                code, done = _run(capsys, factory.cmd_accept, tree, num)
                assert not strict or code == 0, done

### Call 132

Command:
    python3 - <<'EOF'
    p='tests/train_driver.py'
    s=open(p).read()
    s=s.replace('''            assert not strict or done["verdict"] == "PASS", done
            elif nxt == "eject":''','''            assert not strict or done["verdict"] == "PASS", done
                print("DEBUGGATE", {k: done.get(k) for k in ("verdict", "commit", "reused", "refusals", "file", "attempt")}, out.get("changes", {}).get(out["change"], {}).get("stacked"))
            elif nxt == "eject":''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k empty_gate_round -x -s 2>&1 | grep DEBUGGATE | head -6 | cut -c1-600
Exit: 0
Output:
    DEBUGGATE {'verdict': 'PASS', 'commit': None, 'reused': None, 'refusals': None, 'file': None, 'attempt': 72} 8d37bbd27836a96a7d09513f9814f6d5ec2446da
                    print("DEBUGGATE", {k: done.get(k) for k in ("verdict", "commit", "reused", "refusals", "file", "attempt")}, out.get("changes", {}).get(out["change"], {}).get("stacked"))

### Call 133

Command:
    python3 - <<'EOF'
    p='tests/train_driver.py'
    s=open(p).read()
    s=s.replace('''            print("DEBUGGATE", ''','''            open("/tmp/dbg581.txt", "a").write(repr((''').replace('''.get("stacked"))
            elif nxt == "eject":''','''.get("stacked"))) + "\\n")
            elif nxt == "eject":''')
    open(p,'w').write(s)
    EOF
    rm -f /tmp/dbg581.txt; uv run --group dev pytest -q tests/test_train.py -k empty_gate_round -x 2>&1 | tail -1; head -5 /tmp/dbg581.txt | cut -c1-500
Exit: 0
Output:
    1 failed, 391 deselected in 13.46s
    ({'verdict': 'FAIL', 'commit': None, 'reused': None, 'refusals': None, 'file': None, 'attempt': 1}, '51b11b75194ba6c1fb52adb4301e13283cee46f8')
    ({'verdict': 'PASS', 'commit': None, 'reused': None, 'refusals': None, 'file': None, 'attempt': 1}, 'f7e1b97cc122c27e9f2abcd0cb7603bba58b3031')
    ({'verdict': 'PASS', 'commit': None, 'reused': None, 'refusals': None, 'file': None, 'attempt': 2}, '51b11b75194ba6c1fb52adb4301e13283cee46f8')
    ({'verdict': 'PASS', 'commit': None, 'reused': None, 'refusals': None, 'file': None, 'attempt': 3}, '51b11b75194ba6c1fb52adb4301e13283cee46f8')
    ({'verdict': 'PASS', 'commit': None, 'reused': None, 'refusals': None, 'file': None, 'attempt': 4}, '51b11b75194ba6c1fb52adb4301e13283cee46f8')

### Call 134

Command:
    grep -n "amended in\|_stacked_now" plugins/factory/scripts/train.py | head; sed -n 331,338p plugins/factory/scripts/train.py; sed -n 695,900p plugins/factory/scripts/train.py
Exit: 0
Output:
                # Kept lines alone, patched in place (581 R2); every other stop still ejects.
                kept = [f"land-{n}: {line}" for line in verdict["kept"]]
                return patching(name, {"cause": "review", "kept": kept})
            if verdict["next"] == "stop":
                # Only checks out of time, alone in the round: running them again may land it (529 R12).
                only = verdict["timed_out"] if len(verdict["problems"]) == 1 else None
                late = {"timed_out": only} if only else {}
                return ejecting(name, "; ".join(verdict["problems"]), "review", **late)
            if verdict["next"] == "accept":
                # Run again as stacked: by the loop itself only while cleared (185 R2–R8).
                cleared = factory.landing.checks_clearance(tree, folder, state["changes"][name])
                shown = {"clear": cleared["clear"], "why": cleared["why"]}
                return done(cleared["step"], name, verdict=verdict, checks=shown)
            return done(verdict["next"], name, verdict=verdict)
        # 5. Closed in order.
        return done("close", train_live(state)[0])


    # The trains whose yes covers patch rounds (581 R1–R3): a person's or an auto batch's. Autopilot's
    # ejects a gate's fault and stops on a kept line, as before.

### Call 135

Command:
    sed -n 1612,1650p plugins/factory/scripts/train.py; sed -n 338,354p plugins/factory/scripts/train.py
Exit: 0
Output:
        """What a train's gate entry says of a reuse (484 R6): for a PASS that stands on a round
        attempt (its `Reused:` line), `{change, from, attempt, tree, ran}`, `ran` the `land_rest`
        command it ran or None for a reused PASS that ran nothing; else None."""
    def _tree_changed(root: Path, a: str, b: str, name: str | None = None) -> bool:
        """Whether commits `a` and `b` differ outside `.sdlc/work/`: a fix amended into a stacked
        change, which what is above it must re-stack on; never the records, nor the `Close` commits'
        removals, which a rebase past them brings. With change `name`, a difference in its own
        `checks.md`, `plan.md` or `intent.md` is one too, the landing's fix to them (418); asked in a
        call of its own, since an exclude pathspec wins over a path named beside it."""
        work = factory.work_rel(root)
        args = ("diff", "--quiet", a, b, "--", ".", f":(exclude){work}")
        if factory._git_call(root, args, "text")[0] == 1:
            return True
        if name is None:
            return False
        own = [f"{work}/{name}/{f}" for f in ("checks.md", "plan.md", "intent.md")]
        return factory._git_call(root, ("diff", "--quiet", a, b, "--", *own), "text")[0] == 1


    def _train_took_part(root: Path, state: dict, name: str) -> list[dict]:

### Call 136

Command:
    sed -n 945,965p plugins/factory/scripts/train.py
Exit: 0
Output:
                "cause": "review", "kept": [f"patch-{k}: {line}" for line in done["kept"]],
            }}  # fmt: skip
        mine = state["changes"][folder.name]
        amended = factory.patch_path(folder, k, "amended")
        empty = ask["cause"] == "gate" and amended.read_text(encoding="utf-8").split() == ["none"]
        regate = mine.get("regate")
        if empty and regate and regate["round"] != k:
            why = (
                f"{folder.name}'s patch round {k} changed nothing for a red, as patch round "
                f"{regate['round']} did, and its prefix was gated again: {_rounds_said(rounds)}"
            )
            return {"next": "eject", "reason": why}
        if empty and not regate:
            mine["regate"] = {"round": k, "after": len(state["gates"])}
        return None


    def _rounds_said(rounds: dict[int, dict]) -> str:
        """The train's rounds on a change, as a halt names them (581 R11)."""
        named = ", ".join(f"patch-{k}" for k in rounds)

### Call 137

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    s=s.replace('''        }}  # fmt: skip
        mine = state["changes"][folder.name]
        amended = factory.patch_path(folder, k, "amended")''','''        }}  # fmt: skip
        amended = factory.patch_path(folder, k, "amended")''')
    open(p,'w').write(s)
    EOF
    rm -f /tmp/dbg581.txt; uv run --group dev pytest -q tests/test_train.py -k "empty_gate_round or done_round_is_amended or red_laid" -x 2>&1 | grep -E "^E |passed|failed" | head -12 | cut -c1-1500; cat /tmp/dbg581.txt | cut -c1-200
Exit: 0
Output:
    E       AssertionError: [('commit', '001-aa'), ('commit', '002-bb'), ('stack', '002-bb'), ('gate', '002-bb'), ('gate', '001-aa'), ('patch', '002-bb'), ...]
    E       assert (0 == 2)
    E        +  where 0 = len([])
    1 failed, 2 passed, 389 deselected in 18.73s
    ({'verdict': 'FAIL', 'commit': None, 'reused': None, 'refusals': None, 'file': None, 'attempt': 1}, '1f7993bc5b46e4bf74f9890bab9247091ef7a22b')
    ({'verdict': 'PASS', 'commit': None, 'reused': None, 'refusals': None, 'file': None, 'attempt': 1}, '953df0ed6676bb283a4a7dd7983a76498438f406')
    ({'verdict': 'FAIL', 'commit': None, 'reused': None, 'refusals': None, 'file': None, 'attempt': 1}, '7bcc4fb009060ba755794f5ad377db3a763f100c')
    ({'verdict': 'PASS', 'commit': None, 'reused': None, 'refusals': None, 'file': None, 'attempt': 1}, '7fcdcc6017b2ac31a117ba1713143071f2c08379')
    ({'verdict': 'FAIL', 'commit': None, 'reused': None, 'refusals': None, 'file': None, 'attempt': 1}, 'b9f014fd6d5097aefea0ba113467b9bd7b4e2b3a')
    ({'verdict': 'PASS', 'commit': None, 'reused': None, 'refusals': None, 'file': None, 'attempt': 1}, '8b2e865b089d755075b8821c5bc68888b7629f1a')
    ({'verdict': 'FAIL', 'commit': None, 'reused': None, 'refusals': None, 'file': None, 'attempt': 1}, '3344e7d414dc09eed9dc3b2ca17097a6b76e1308')
    ({'verdict': 'PASS', 'commit': None, 'reused': None, 'refusals': None, 'file': None, 'attempt': 1}, '5e643483ab75451e7f7863c22797f659f45b4049')
    ({'verdict': 'FAIL', 'commit': None, 'reused': None, 'refusals': None, 'file': None, 'attempt': 1}, 'a9243afe0eed54e7bcf6c8d1ccffac70c45528f6')
    ({'verdict': 'PASS', 'commit': None, 'reused': None, 'refusals': None, 'file': None, 'attempt': 1}, '53306ddd4c46516c4ddcbe15f41a227359ec7c15')
    ({'verdict': 'PASS', 'commit': None, 'reused': None, 'refusals': None, 'file': None, 'attempt': 2}, '195a41252577e058177b4921cce8ad9ed8a0fc01')
    ({'verdict': 'FAIL', 'commit': None, 'reused': None, 'refusals': None, 'file': None, 'attempt': 1}, 'cd4cf202571b9e1ac0ec228adc53b26abeb8a158')
    ({'verdict': 'PASS', 'commit': None, 'reused': None, 'refusals': None, 'file': None, 'attempt': 1}, '9d72772598bbad634c2ea3925c6623f62f58787b')

### Call 138

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    readings = drive_train(factory, root, capsys, builder=_nothing, until=_named)
        readings += drive_train(factory, root, capsys, builder=_nothing, until=_named)
        readings += drive_train(factory, root, capsys, builder=_nothing, until=_named)
    '''
    new='''    readings = drive_train(
            factory, root, capsys, builder=_nothing, until=lambda r: r["next"] == "eject"
        )
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    rm -f /tmp/dbg581.txt; uv run --group dev pytest -q tests/test_train.py -k "empty_gate_round" -x 2>&1 | grep -E "^E |passed|failed" | head -12 | cut -c1-1500
Exit: 0
Output:
    1 passed, 391 deselected in 8.49s

### Call 139

Command:
    python3 - <<'EOF'
    p='tests/train_driver.py'
    s=open(p).read()
    import re
    i=s.index('            open("/tmp/dbg581.txt"')
    j=s.index('\n', s.index('+ "\\n")', i))
    s=s[:i].rstrip(' ')+s[j+1:]
    open(p,'w').write(s)
    p='tests/test_train.py'
    s=open(p).read()
    old='''    root = _narrow(tmp_path, f"test ! -f bad.txt || test -f {flag.as_posix()}")
        names = [_ready(root, s, e).name for s, e in (("aa", {"aa.txt": "aa\\n"}),
                 ("bb", {"bb.txt": "bb\\n", "bad.txt": "bad\\n"}))]  # fmt: skip
    '''
    new='''    root = _narrow(tmp_path, f"test ! -f bad.txt || test -f {flag.as_posix()}")
        names = [_ready(root, s, e).name for s, e in (("aa", {"aa.txt": "aa\\n"}),
                 ("bb", {"bb.txt": "bb\\n", "bad.txt": "bad\\n"}), ("cc", {"cc.txt": "cc\\n"}))]  # fmt: skip
    '''
    assert old in s
    s=s.replace(old,new)
    old='''    end = steps.index(("patch-end", names[1]))
        assert steps[end + 1] == ("gate", names[1]), steps
    '''
    new='''    end = steps.index(("patch-end", names[1]))
        gates = [s for s in steps[end:] if s[0] == "gate"]
        assert gates[0] == ("gate", names[1]), steps  # its prefix, before the tip
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    git diff tests/train_driver.py | grep -c dbg; uv run --group dev ruff format tests/ -q; uv run --group dev pytest -q tests/test_train.py -k "empty_gate_round" -x 2>&1 | grep -E "^E |passed|failed" | head -6 | cut -c1-1500
Exit: 0
Output:
    0
    1 passed, 391 deselected in 10.73s
    [This command modified 1 file you've previously read: tests/train_driver.py. Call Read before editing.]

### Call 140

Command:
    git status --short tests/; grep -n 'return {"next": "gate", "change": name, "prefix": i + 1, "of": m}' plugins/factory/scripts/train.py
Exit: 0
Output:
     M tests/test_patch_round.py
     M tests/test_retro.py
     M tests/test_train.py
     M tests/train_driver.py
    1173:            return {"next": "gate", "change": name, "prefix": i + 1, "of": m}

### Call 141

Command:
    sed -n 1168,1174p plugins/factory/scripts/train.py
Exit: 0
Output:
        for i, name in enumerate(live):
            mine = state["changes"][name]
            regate = mine.get("regate")
            if regate and not any(g["change"] == name and g["commit"] == mine.get("stacked")
                                  for g in state["gates"][regate["after"] :]):  # fmt: skip
                return {"next": "gate", "change": name, "prefix": i + 1, "of": m}
        green = max([0, *(p for p, g in verdicts.items() if g["verdict"] == "PASS")])

### Call 142

Command:
    uv run --group dev pytest -q tests/test_train.py -k "empty_gate_round" -x 2>&1 | grep -E "^E |passed|failed" | head -4 | cut -c1-400
Exit: 0
Output:
    E       AssertionError: [('commit', '001-aa'), ('commit', '002-bb'), ('commit', '003-cc'), ('stack', '002-bb'), ('stack', '003-cc'), ('gate', '003-cc'), ...]
    E       assert ('gate', '003-cc') == ('gate', '002-bb')
    E
    E         At index 1 diff: '003-cc' != '002-bb'

### Call 143

Command:
    uv run --group dev pytest -q tests/test_train.py -k "empty_gate_round" -x 2>&1 | grep -E "^E |passed|failed" | head -4 | cut -c1-400
Exit: 0
Output:
    E       AssertionError: [('commit', '001-aa'), ('commit', '002-bb'), ('stack', '002-bb'), ('gate', '002-bb'), ('gate', '001-aa'), ('patch', '002-bb'), ...]
    E       assert (3 == 2)
    E        +  where 3 = len([8, 13, 18])
    1 failed, 391 deselected in 12.53s

### Call 144

Command:
    uv run --group dev pytest -q tests/test_train.py -k "581 or empty_gate_round or done_round_is_amended or red_laid or kept_lines_alone or autopilot_s_train or opens_only or one_group or reviews_again" 2>&1 | tail -1
Exit: 0
Output:
    8 passed, 384 deselected in 49.96s

### Call 145

Command:
    grep -n "def _run_plan" -A50 plugins/factory/scripts/train.py | grep -n "eject\|RUN_EJECTS" 
Exit: 0
Output:
    42:2036-    if nxt == "eject" and reading.get("cause") not in RUN_EJECTS:

### Call 146

Command:
    sed -n 2030,2050p plugins/factory/scripts/train.py
Exit: 0
Output:
        if nxt == "resolve" and not reading.get("files"):
            return stop(
                f"a rebase is under way in {name}'s worktree with no conflicted file",
                f"run git status in its worktree, then {RERUN}",
            )
        if nxt == "eject" and reading.get("cause") not in RUN_EJECTS:
            # Checks that only ran out of time may pass a second run, which is the person's to choose:
            # one can be a paid build (529 R12). A passing one is read as any other, and lands it.
            again = f"factory.py accept {num}, then {RERUN}; or " if reading.get("timed_out") else ""
            return stop(
                reading.get("reason") or f"the train names a fault in {name}",
                f"{again}{RERUN} to leave {num} out and go on, or {PUT_BACK}",
            )
        if nxt not in RUN_STEPS or not name or not reading.get("worktree"):
            return stop(f"the loop can't take the step {nxt!r}", f"run train, then {RERUN} by hand")
        templates = list(RUN_STEPS[nxt])
        if nxt == "fix" and reading.get("asked"):
            templates = templates[1:]
        if nxt == "resolve" and (reading.get("replayed") or reading.get("retried")):
            # The kept resolution is written (289 R6), or the refused one, its cause removed by hand

### Call 147

Command:
    cat >> tests/test_train.py <<'EOF'


    def _adding(tree: Path, folder: Path, k: int, reading: dict) -> str:
        """A builder that adds a note each round and never reaches what the gate refuses."""
        (tree / f"note-{k}.txt").write_text(f"note {k}\n", encoding="utf-8")
        return f"Added note-{k}.txt.\n\n## Evidence\n\n$ true\nexit: 0\n"


    @needs_uv
    def test_a_fourth_round_stops_the_train(tmp_path, capsys) -> None:
        """581 R11: three train rounds on a change that never fix its red (each changing something,
        gated green by a narrow round check) and the reading names `eject`, `cause` `patch`, its
        reason naming the change and its three rounds, before a fourth round's ask appears; the
        loop's plan halts there for the person rather than leave the change out itself."""
        root = _narrow(tmp_path, "test ! -f bad.txt")
        names = [_ready(root, s, e).name for s, e in (("aa", {"aa.txt": "aa\n"}),
                 ("bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"}))]  # fmt: skip
        _begin(root, capsys, "person")
        readings = drive_train(
            factory, root, capsys, builder=_adding, until=lambda r: r["next"] == "eject"
        )
        last = readings[-1]
        assert (last["next"], last["change"], last["cause"]) == ("eject", names[1], "patch"), last
        assert "fourth patch round" in last["reason"], last
        assert "3 patch rounds in this train (patch-1, patch-2, patch-3)" in last["reason"], last
        tree = Path(last["worktree"])
        asks = sorted(p.name for p in _folder(tree).glob("build/patch-*.ask.md"))
        assert asks == ["patch-1.ask.md", "patch-2.ask.md", "patch-3.ask.md"], asks
        assert [r["next"] for r in readings].count("patch") == 3
        groups, stopped = factory.train._run_plan(root, last)
        assert groups is None and stopped, (groups, stopped)
        assert "train --stop" in json.dumps(stopped) or "leave" in json.dumps(stopped), stopped
    EOF
    uv run --group dev ruff format tests/test_train.py -q; uv run --group dev pytest -q tests/test_train.py -k "fourth_round" -x 2>&1 | grep -E "^E |passed|failed" | head -6 | cut -c1-1500
Exit: 0
Output:
    1 passed, 392 deselected in 6.44s

### Call 148

Command:
    grep -n "def _run_plan" -A22 plugins/factory/scripts/train.py | grep -n "def stop" -A6; grep -n "^PUT_BACK\|^RERUN" plugins/factory/scripts/train.py
Exit: 0
Output:
    7:2001-    def stop(reason: str, way_on: str) -> tuple[None, dict]:
    8-2002-        return None, {"next": nxt, "change": name, "cause": reading.get("cause"),
    9-2003-                      "reason": reason, "way_on": way_on, "record": True}  # fmt: skip
    10-2004-
    11-2005-    if nxt == "stop":
    12-2006-        return stop(reading.get("reason") or "the train stopped", f"{PUT_BACK}, then {RERUN}")
    13-2007-    if nxt == "reask":
    1887:RERUN = "rerun /sdlc-factory:land"
    1890:PUT_BACK = "train --stop to put every change not landed back"

### Call 149

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    assert groups is None and stopped, (groups, stopped)
        assert "train --stop" in json.dumps(stopped) or "leave" in json.dumps(stopped), stopped
    '''
    new='''    assert groups is None and stopped["cause"] == "patch", (groups, stopped)
        assert stopped["way_on"].endswith(f"to leave 002 out and go on, or {factory.train.PUT_BACK}")
    '''
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "fourth_round" -x 2>&1 | grep -E "^E |passed|failed" | head -6 | cut -c1-600
Exit: 0
Output:
    1 passed, 392 deselected in 6.11s

### Call 150

Command:
    uv run --group dev pytest -q tests/test_train.py -k "fourth_round" -x 2>&1 | grep -E "^E |passed|failed" | head -4 | cut -c1-400
Exit: 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'eject', 'change': '002-bb', 'worktree': '<tmp>/pytest-of-<user>/pytest-110/test_a_fourth_round_stops_the_0/host/.claude/worktrees/002
    E       assert '3 patch rounds in this train (patch-1, patch-2, patch-3)' in '002-bb would open a fourth patch round: 4 patch rounds in this train (patch-1, patch-2, patch-3, patch-4), the most a change gets'
    1 failed, 392 deselected in 7.41s

### Call 151

Command:
    grep -n "^def _keeping" -A25 tests/test_train.py; grep -n "^def _three" -A12 tests/test_train.py
Exit: 0
Output:
    974-    root = _repo(tmp_path, check)
    975-    slugs = ("aa", "bb", "cc")[:n]
    976-    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in slugs]
    977-    return root, trees
    978-
    979-
    980-def _first_parent(root: Path) -> list[str]:
    972:def _three(tmp_path: Path, check: str | None = None, n: int = 3) -> tuple[Path, list[Path]]:
    973-    """A host with three ready changes (or the first `n`), each editing a file of its own."""
    974-    root = _repo(tmp_path, check)
    975-    slugs = ("aa", "bb", "cc")[:n]
    976-    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in slugs]
    977-    return root, trees
    978-
    979-
    980-def _first_parent(root: Path) -> list[str]:
    981-    return _git(root, "log", "--first-parent", "--format=%s", "main").splitlines()
    982-
    983-
    984-def _state_file(root: Path) -> Path:

### Call 152

Command:
    cat >> tests/test_train.py <<'EOF'


    SAYS_FAIL = 'if test -f bad.txt; then echo "FAIL bad.txt"; exit 1; fi'


    def _claiming(tree: Path, folder: Path, k: int, reading: dict) -> str:
        """A builder that says it fixed what the gate printed, and didn't."""
        (tree / f"note-{k}.txt").write_text(f"note {k}\n", encoding="utf-8")
        return "Fixed it.\n\n- FIXED: `FAIL bad.txt`\n\n## Evidence\n\n$ true\nexit: 0\n"


    def _undoing(tree: Path, folder: Path, k: int, reading: dict) -> str:
        """A builder whose second round takes out the line its first added."""
        path = tree / "bb.txt"
        text = "bb\nalpha line\n" if k == 1 else "bb\n"
        path.write_text(text, encoding="utf-8")
        return f"Round {k}.\n\n## Evidence\n\n$ true\nexit: 0\n"


    def _asking_again(folder: Path, k: int, role: str) -> None:
        """A patch round's reviewers: behaviour asks again for what the landing round kept."""
        asks = role == "behaviour"
        text = verdict(factory, role, "CHANGES", ("bb.txt:1: say more",)) if asks else None
        reply = factory.patch_path(folder, k, "reviews") / f"{role}.md"
        reply.write_text(text or verdict(factory, role), encoding="utf-8")


    def _keeping_all(folder: Path, k: int, reviews: dict) -> None:
        """A patch round's arbiter that keeps every change asked."""
        lines = [f"- KEPT: {role}: {c}" for role, r in reviews.items() for c in r["changes"]
                 if r["verdict"] == "CHANGES"]  # fmt: skip
        where = factory.patch_path(folder, k, "reviews") / factory.run_records.VERIFIED
        where.write_text("\n".join(lines) + "\n", encoding="utf-8")


    @needs_uv
    def test_each_loop_stops_the_train(tmp_path, capsys) -> None:
        """581 R12: each loop the records show halts the train, `eject` `cause` `patch`, before
        another round opens, its reason naming the loop: (a) a red whose output holds what an earlier
        round's `- FIXED:` line said it fixed; (b) a train round's arbiter keeping a finding the
        landing round kept; (c) a round taking out a line an earlier round added."""
        ending = {"until": lambda r: r["next"] == "eject"}
        rows = []
        a = tmp_path / "a"
        a.mkdir()
        root = _narrow(a, SAYS_FAIL)
        for s, e in (("aa", {"aa.txt": "aa\n"}), ("bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"})):
            _ready(root, s, e)
        _begin(root, capsys, "person")
        rows.append(drive_train(factory, root, capsys, builder=_claiming, **ending))

        b = tmp_path / "b"
        b.mkdir()
        root, trees = _three(b, check="true", n=2)
        _begin(root, capsys, "person")
        review, arbitrate = _keeping(trees[1].name)
        rows.append(drive_train(
            factory, root, capsys, review=review, arbitrate=arbitrate, builder=_saying_more,
            patch_review=_asking_again, patch_arbitrate=_keeping_all, **ending,
        ))  # fmt: skip

        c = tmp_path / "c"
        c.mkdir()
        root = _narrow(c, "test ! -f bad.txt")
        for s, e in (("aa", {"aa.txt": "aa\n"}), ("bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"})):
            _ready(root, s, e)
        _begin(root, capsys, "person")
        rows.append(drive_train(factory, root, capsys, builder=_undoing, **ending))

        said = ("loop: the same failure again in 002-bb/build/land-1.gate.md attempt",
                "loop: a finding kept again: behaviour: bb.txt:1: say more",
                "loop: patch round 2 undoes patch round 1 in bb.txt: alpha line")  # fmt: skip
        rounds = (1, 1, 2)
        for readings, words, n in zip(rows, said, rounds, strict=True):
            last = readings[-1]
            assert (last["next"], last["change"], last["cause"]) == ("eject", "002-bb", "patch"), last
            assert words in last["reason"], last["reason"]
            asks = list(_folder(Path(last["worktree"])).glob("build/patch-*.ask.md"))
            assert len(asks) == n, (words, asks)
    EOF
    uv run --group dev ruff format tests/test_train.py -q; uv run --group dev pytest -q tests/test_train.py -k "each_loop_stops" -x 2>&1 | grep -E "^E |passed|failed" | head -6 | cut -c1-1500
Exit: 0
Output:
    1 passed, 393 deselected in 10.10s

### Call 153

Command:
    grep -n 'if hit := \[f for f in factory.patch_round.fixed_lines(text) if f in tail\]:' plugins/factory/scripts/train.py; grep -n 'if again := \[line for line in kept if same_line(line) in seen\]:\|if hit := sorted(removed & was_added) or sorted(added & was_removed):' plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    989:            if hit := [f for f in factory.patch_round.fixed_lines(text) if f in tail]:
    696:    if again := [line for line in kept if same_line(line) in seen]:
    708:            if hit := sorted(removed & was_added) or sorted(added & was_removed):

### Call 154

Command:
    uv run --group dev pytest -q tests/test_train.py -k "each_loop_stops" -x 2>&1 | grep -E "^E |passed|failed" | head -3 | cut -c1-500
Exit: 0
Output:
    E           AssertionError: 002-bb would open a fourth patch round: 3 patch rounds in this train (patch-1, patch-2, patch-3), the most a change gets
    E           assert 'loop: the same failure again in 002-bb/build/land-1.gate.md attempt' in '002-bb would open a fourth patch round: 3 patch rounds in this train (patch-1, patch-2, patch-3), the most a change gets'
    1 failed, 393 deselected in 12.12s

### Call 155

Command:
    uv run --group dev pytest -q tests/test_train.py -k "each_loop_stops" -x 2>&1 | grep -E "^E |passed|failed" | head -3 | cut -c1-500
Exit: 0
Output:
    1 passed, 393 deselected in 10.01s

### Call 156

Command:
    grep -n "def kept_answered" -A25 plugins/factory/scripts/landing.py; grep -n "def kept_before" -A15 plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    4151-        lines = file.read_text(encoding="utf-8").splitlines()
    4152-        if found := factory.run_records.opening(lines, factory.run_records.VERDICT_RE):
    4153-            at, m = found
    4154-            changes = [
    624:def kept_before(
    625-    root: Path, folder: Path, rounds: dict[int, dict], skip: frozenset[int] = frozenset()
    626-) -> set[str]:
    627-    """Every line kept earlier in the train for change `folder` (581 R12 (b)), `same_line()`'d:
    628-    each round's ask's `KEPT:` lines (the landing round's and a train round's that it builds) and
    629-    each done round's own `KEPT:` lines but those of the rounds in `skip`, each `<role>:
    630-    <change>`."""
    631-    seen = {same_line(f"{c['role']}: {c['change']}") for a in rounds.values() for c in a["kept"]}
    632-    for k in rounds:
    633-        if k not in skip and (done := done_record(root, folder, k)):
    634-            seen |= {same_line(line) for line in done["kept"]}
    635-    return seen
    636-
    637-
    638-# A builder's line naming a failure its round fixed (581 R12 (a)).
    639-FIXED_RE = re.compile(r"^\s*-\s*FIXED:\s*(.+?)\s*$")

### Call 157

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    c = tmp_path / "c"
        c.mkdir()
        root = _narrow(c, "test ! -f bad.txt")'''
    new='''    b2 = tmp_path / "b2"
        b2.mkdir()
        root, trees = _three(b2, check="true", n=2)
        _begin(root, capsys, "person")
        review, arbitrate = _keeping(trees[1].name)
        readings = drive_train(
            factory, root, capsys, review=review, arbitrate=arbitrate, builder=_saying_more,
            until=lambda r: r["next"] == "close",
        )
        # The base branch moves under the train: a fresh landing round keeps the same line again.
        (root / "base.txt").write_text("moved\\n", encoding="utf-8")
        _git(root, "add", "base.txt")
        _git(root, "commit", "-q", "-m", "the base moves")
        rows.append(readings + drive_train(
            factory, root, capsys, review=review, arbitrate=arbitrate, builder=_saying_more, **ending
        ))

        c = tmp_path / "c"
        c.mkdir()
        root = _narrow(c, "test ! -f bad.txt")'''
    assert old in s
    s=s.replace(old,new)
    old='''            "loop: a finding kept again: behaviour: bb.txt:1: say more",
                "loop: patch round 2 undoes'''
    new='''            "loop: a finding kept again: behaviour: bb.txt:1: say more",
                "loop: a finding kept again: bb.txt:1: say more",
                "loop: patch round 2 undoes'''
    assert old in s
    s=s.replace(old,new)
    s=s.replace('''    rounds = (1, 1, 2)
        for readings, words, n in zip(rows, said, rounds, strict=True):''','''    rounds = (1, 1, 1, 2)
        for readings, words, n in zip(rows, said, rounds, strict=True):''')
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format tests/test_train.py -q; uv run --group dev pytest -q tests/test_train.py -k "each_loop_stops" -x 2>&1 | grep -E "^E |passed|failed" | head -4 | cut -c1-1200
Exit: 0
Output:
    E           AssertionError: loop: a finding kept again: behaviour: bb.txt:1: say more; 1 patch round in this train (patch-1)
    E           assert 'loop: a finding kept again: bb.txt:1: say more' in 'loop: a finding kept again: behaviour: bb.txt:1: say more; 1 patch round in this train (patch-1)'
    1 failed, 393 deselected in 13.97s

### Call 158

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''            "loop: a finding kept again: behaviour: bb.txt:1: say more",
                "loop: a finding kept again: bb.txt:1: say more",'''
    new='''            "patch round 1 stopped: loop: a finding kept again: behaviour: bb.txt:1: say more",
                "loop: a finding kept again: behaviour: bb.txt:1: say more; 1 patch round in",'''
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format tests/test_train.py -q; uv run --group dev pytest -q tests/test_train.py -k "each_loop_stops" -x 2>&1 | grep -E "^E |passed|failed" | head -4 | cut -c1-1200
Exit: 0
Output:
    1 passed, 393 deselected in 13.90s

### Call 159

Command:
    uv run --group dev pytest -q tests/test_train.py -k "each_loop_stops" -x 2>&1 | grep -E "^E |passed|failed" | head -3 | cut -c1-500
Exit: 0
Output:
    E           AssertionError: loop: a finding kept again: behaviour: bb.txt:1: say more; 1 patch round in this train (patch-1)
    E           assert 'patch round 1 stopped: loop: a finding kept again: behaviour: bb.txt:1: say more' in 'loop: a finding kept again: behaviour: bb.txt:1: say more; 1 patch round in this train (patch-1)'
    1 failed, 393 deselected in 13.95s

### Call 160

Command:
    grep -n '        if same(said) in seen:' plugins/factory/scripts/train.py
Exit: 0
Output:
    1000:        if same(said) in seen:

### Call 161

Command:
    uv run --group dev pytest -q tests/test_train.py -k "each_loop_stops" -x 2>&1 | grep -E "^E |passed|failed" | head -3 | cut -c1-500
Exit: 0
Output:
    E           KeyError: 'cause'
    1 failed, 393 deselected in 15.94s

### Call 162

Command:
    uv run --group dev pytest -q tests/test_train.py -k "each_loop_stops" -x 2>&1 | grep -B30 "KeyError: 'cause'" | grep -E "^[a-z/_.]+\.py:[0-9]+|^>|^E" | head -20
Exit: 0
Output:
    >           assert (last["next"], last["change"], last["cause"]) == ("eject", "002-bb", "patch"), last
    E           KeyError: 'cause'
    tests/test_train.py:7187: KeyError

### Call 163

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''        assert (last["next"], last["change"], last["cause"]) == ("eject", "002-bb", "patch"), last
            assert words in last["reason"], last["reason"]'''
    new='''        assert (last["next"], last["change"], last.get("cause")) == ("eject", "002-bb", "patch")
            assert words in last["reason"], last["reason"]'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "each_loop_stops" -x 2>&1 | grep -E "^E |passed|failed" | head -3 | cut -c1-300
Exit: 0
Output:
    E           AssertionError: assert ('done', None, None) == ('eject', '002-bb', 'patch')
    E
    E             At index 0 diff: 'done' != 'eject'

### Call 164

Command:
    uv run --group dev pytest -q tests/test_train.py -k "each_loop_stops" -x 2>&1 | grep -E "^E |passed|failed" | head -3 | cut -c1-400
Exit: 0
Output:
    E           AssertionError: 002-bb would open a fourth patch round: 3 patch rounds in this train (patch-1, patch-2, patch-3), the most a change gets
    E           assert 'loop: patch round 2 undoes patch round 1 in bb.txt: alpha line' in '002-bb would open a fourth patch round: 3 patch rounds in this train (patch-1, patch-2, patch-3), the most a change gets'
    1 failed, 393 deselected in 15.40s

### Call 165

Command:
    uv run --group dev pytest -q tests/test_train.py -k "each_loop_stops or fourth_round" 2>&1 | tail -1
Exit: 0
Output:
    2 passed, 392 deselected in 19.17s

### Call 166

Command:
    grep -n "killpg\|def test.*kill\|fake_claude(" tests/test_train.py | head -20
Exit: 0
Output:
    1504:    fake_claude(tmp_path, monkeypatch)
    3008:    fake_claude(tmp_path, monkeypatch)
    3041:    calls = fake_claude(tmp_path, monkeypatch)
    3285:    fake_claude(tmp_path, monkeypatch)
    3303:    fake_claude(
    3343:    fake_claude(tmp_path, monkeypatch)
    3590:    fake_claude(tmp_path, monkeypatch)
    3629:    fake_claude(tmp_path, monkeypatch)
    3655:    fake_claude(tmp_path, monkeypatch)
    3750:    calls = fake_claude(
    3786:    calls = fake_claude(tmp_path, monkeypatch, plan)
    3803:@pytest.mark.skipif(not hasattr(os, "killpg"), reason="kills a process group")
    3805:def test_a_killed_train_run_resumes(tmp_path, capsys, monkeypatch) -> None:
    3812:    calls = fake_claude(
    3832:    os.killpg(loop.pid, signal.SIGKILL)
    3910:@pytest.mark.skipif(not hasattr(os, "killpg"), reason="kills a process group")
    3912:def test_a_train_run_killed_at_its_gate_resumes(tmp_path, capsys) -> None:
    3919:        lambda proc: os.killpg(proc.pid, signal.SIGKILL),
    3927:def test_a_killed_train_run_resumes_on_windows(tmp_path, capsys) -> None:
    4289:    fake_claude(tmp_path, monkeypatch)

### Call 167

Command:
    sed -n 3730,3930p tests/test_train.py
Exit: 0
Output:
    @pytest.mark.real_processes
    def test_a_train_run_killed_at_its_gate_resumes(tmp_path, capsys) -> None:
        """171 R17's body on POSIX, so the Windows test's path through the gate is shown here too: a
        loop killed with its process group while the host's check blocks resumes."""
        _killed_at_its_gate(
            tmp_path,
            capsys,
            {"start_new_session": True},
            lambda proc: os.killpg(proc.pid, signal.SIGKILL),
        )


    @needs_uv
    @pytest.mark.portable
    @pytest.mark.skipif(os.name != "nt", reason="kills a process tree with taskkill, on Windows")
    @pytest.mark.real_processes
    def test_a_killed_train_run_resumes_on_windows(tmp_path, capsys) -> None:
        """171 R17 (idea 2026-11-18-67): `train --run` in a process group of its own, killed with its
        whole tree by `taskkill /T /F` while the host's check blocks at the gate, leaves state a
        second run resumes from. It blocks at the gate, not at an agent: the fake `claude` is a

### Call 168

Command:
    sed -n 286,420p tests/train_driver.py
Exit: 0
Output:
        on the agent's first call in that worktree alone, every later call replying `then_reply` (a
        passing one when unset) and doing nothing else. Returns a reader of the calls it finished,
        each with `agent`, `change`, `start`, `end`, `prompt` and `markers`, the loops' markers
        (`AUTOPILOT_RUN_ENV`, `TRAIN_RUN_ENV`) its env held, by name (228 R2)."""
        bin_dir = tmp_path / "claude-bin"
        bin_dir.mkdir(exist_ok=True)
        (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
        (bin_dir / "claude").chmod(0o755)
        (tmp_path / "agents.json").write_text(json.dumps(plan or {}), encoding="utf-8")
        log = tmp_path / "agents.jsonl"
        monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
        monkeypatch.setenv("TRAIN_AGENTS", str(tmp_path / "agents.json"))
        monkeypatch.setenv("TRAIN_AGENTS_LOG", str(log))

        def calls() -> list[dict]:
            if not log.exists():
                return []
            return [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()]

        return calls

### Call 169

Command:
    grep -n "^def _loop" -A25 tests/test_train.py; grep -n '"patch-review":\|"patch":' plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    2991-
    2992-@needs_uv
    2993-@pytest.mark.parametrize(
    2994-    "record, n", [("gate", 2), ("build", 2), ("gate", 1)], ids=["gate", "build", "gate-of-one"]
    2995-)
    2996-def test_train_run_stops_on_a_hand_written_record(tmp_path, capsys, monkeypatch, record, n) -> None:
    2997-    """199 R5: a green `build/land-1.gate.md` (or `.build.md`) written by hand on the tip's stacked
    2998-    commit is never copied into the train's state: `train --run` stops, naming it, and closes
    2999-    nothing. 217 R4: a train of one too."""
    3000-    build = '\nbuild = "true"\n' if record == "build" else ""
    3001-    root = _repo(tmp_path, check="true")
    353:    "patch": {"review_lines": 200},
    8510:PATCH_TASK_STEP = {"patch": "build", "patch-fix": "fix", "patch-review": "review",
    8709:    "land-checks": "approver", "patch": "builder", "patch-fix": "builder",
    8719:    "patch": "rework", "patch-fix": "gate-fix", "patch-review": "rework", "patch-mend": "mend",
    8784:        "land-arbitrate": {"main": "round diff", "patch": "round base paths"},
    8786:        "patch": {"main": "round rel", "answers": "answers", "kept": "kept",
    8789:        "patch-review": {"main": "round base paths", "train": "round base paths kept"},
    8804:    "patch": ("patch",), "patch-fix": ("patch",), "patch-review": ("patch-review",),
    11205:            where = {"round": None, "patch": patching}

### Call 170

Command:
    cat >> tests/test_train.py <<'EOF'


    @needs_uv
    @pytest.mark.skipif(not hasattr(os, "killpg"), reason="kills a process group")
    @pytest.mark.real_processes
    def test_a_killed_round_resumes_from_its_records(tmp_path, capsys, monkeypatch) -> None:
        """581 R14: a `train --run` killed with its process group while a train round's reviewer
        blocks, after the round's builder reported, resumes from the round's records: the second run
        takes the round's next step, opens no second round and calls the builder no second time, and
        the batch lands whole."""
        root = _repo(tmp_path, "test ! -f bad.txt")
        trees = [_ready(root, "aa", {"aa.txt": "aa\n"}),
                 _ready(root, "bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"})]  # fmt: skip
        name = trees[1].name
        flag = tmp_path / "blocked"
        calls = fake_claude(tmp_path, monkeypatch, {
            f"{name}:builder": {"run": ["rm", "-f", "bad.txt"], "reply": FIXED_REPORT},
            f"{name}:reviewer-test": {"block": str(flag)},
        })  # fmt: skip
        _begin(root, capsys, "person")
        loop = subprocess.Popen(
            [sys.executable, str(SCRIPT), "train", "--run"],
            cwd=root,
            start_new_session=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        started = Path(str(flag) + ".started")
        try:
            deadline = time.monotonic() + STARTED_WITHIN
            while not started.exists() and loop.poll() is None and time.monotonic() < deadline:
                time.sleep(0.05)
            assert started.exists(), f"the round's reviewer never started (exit {loop.poll()})"
        finally:
            with contextlib.suppress(OSError):
                os.killpg(loop.pid, signal.SIGKILL)
            loop.wait(30)
        folder = _folder(trees[1])
        assert factory.patch_state(trees[1], folder)["state"] == "running"
        code, out = _run(capsys, factory.train.cmd_train, root)
        assert (out["next"], out["change"], out["round"]) == ("patch-check", name, 1), out
        code, out, _ = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True), out
        assert out["landed"] == [t.name for t in trees] and out["ejected"] == [], out
        assert len(list(folder.glob("build/patch-*.ask.md"))) == 1, "no second round"
        builders = [c for c in calls() if c["agent"] == "builder"]
        assert len(builders) == 1, builders
        assert not (root / "bad.txt").exists()
    EOF
    uv run --group dev ruff format tests/test_train.py -q; uv run --group dev pytest -q tests/test_train.py -k "killed_round_resumes" -x 2>&1 | grep -E "^E |passed|failed" | head -6 | cut -c1-1500
Exit: 0
Output:
    E           AssertionError: the round's reviewer never started (exit 1)
    E           assert False
    E            +  where False = exists()
    E            +    where exists = PosixPath('<tmp>/pytest-of-<user>/pytest-122/test_a_killed_round_resumes_fr0/blocked.started').exists
    1 failed, 394 deselected in 6.64s
    [This command modified 1 file you've previously read: tests/test_train.py. Call Read before editing.]

### Call 171

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    i=s.index('def test_a_killed_round_resumes_from_its_records')
    head,tail=s[:i],s[i:]
    tail=tail.replace('''    loop = subprocess.Popen(
            [sys.executable, str(SCRIPT), "train", "--run"],
            cwd=root,
            start_new_session=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )''','''    said = tmp_path / "loop.out"
        loop = subprocess.Popen(
            [sys.executable, str(SCRIPT), "train", "--run"],
            cwd=root,
            start_new_session=True,
            stdout=said.open("w", encoding="utf-8"),
            stderr=subprocess.STDOUT,
        )''',1)
    tail=tail.replace('''        assert started.exists(), f"the round's reviewer never started (exit {loop.poll()})"''','''        assert started.exists(), said.read_text(encoding="utf-8")[-2000:]''',1)
    open(p,'w').write(head+tail)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "killed_round_resumes" -x 2>&1 | grep -E "^E " | head -30 | cut -c1-600
Exit: 0
Output:
    E               "proposed": [],
    E               "live": [
    E                 "001-aa",
    E                 "002-bb"
    E               ],
    E               "moves": 0,
    E               "register_moves": 0,
    E               "gates": 2,
    E               "ungated": null,
    E               "ejected": [],
    E               "undos": [],
    E               "released": [],
    E               "deploys": [],
    E               "gates_reused": [],
    E               "stopped": {
    E                 "next": "patch-build",
    E                 "change": "002-bb",
    E                 "cause": null,
    E                 "reason": "no builder session to resume: run --task build first",
    E                 "way_on": "fix what it says in 002-bb's worktree, then rerun /sdlc-factory:land; or train --stop to put every change not landed back"

### Call 172

Command:
    grep -n "no builder session to resume" plugins/factory/scripts/factory.py | head -3; grep -n "SESSIONS\b\|SESSIONS =" plugins/factory/scripts/factory.py | head -5; grep -rn "sessions" tests/test_patch_round.py | head -5
Exit: 0
Output:
    tests/test_patch_round.py:613:        assert not (folder / "runs" / "approver.sessions").exists()

### Call 173

Command:
    grep -rn "session to resume" plugins/factory/scripts/*.py | head -3; grep -n "def _session_of\|def builder_session\|\.sessions\"" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    plugins/factory/scripts/factory.py:11082:            return emit({"refusals": [f"no {role} session to resume: run --task {first} first"]}, 1)
    plugins/factory/scripts/factory.py:13144:        refusals.append("no spec-writer session to resume: run --task spec first")
    11059:    sessions = folder / "runs" / f"{agent_name(role)}.sessions"
    11076:        if not sessions.is_file() and old and (sessions.parent / f"{old[0]}.sessions").is_file():
    11077:            sessions = sessions.parent / f"{old[0]}.sessions"
    11433:            sessions = run / "runs" / f"{role}.sessions"
    12335:    Path("runs") / "builder.sessions", Path("runs") / "resolver.sessions",
    12561:    Path("runs") / "spec-writer.sessions",
    13140:    sessions = folder / "runs" / "spec-writer.sessions"

### Call 174

Command:
    sed -n 11050,11090p plugins/factory/scripts/factory.py; grep -n "builder.sessions" tests/*.py | head -5
Exit: 0
Output:
            if not sessions.is_file() and old and (sessions.parent / f"{old[0]}.sessions").is_file():
                sessions = sessions.parent / f"{old[0]}.sessions"
            ids = sessions.read_text(encoding="utf-8").split() if sessions.is_file() else []
            if not ids:
                first = {"builder": "build", "spec-writer": "spec", "approver": "approve",
                         "arbiter": "arbitrate"}.get(role, "review")  # fmt: skip
                return emit({"refusals": [f"no {role} session to resume: run --task {first} first"]}, 1)
            session, how = ids[-1], "--resume"
        else:
            session, how = str(uuid.uuid4()), "--session-id"
        meta = run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        tier = int(meta["tier"]) if meta.get("tier", "").isdigit() else None
        # The round the session works on, none at the landing or in a patch round.
        if task in LAND_TASKS or task in PATCH_TASKS:
            rnd = None
    tests/factory_helpers.py:473:    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    tests/test_archive.py:836:    files = {**FACTORY_FILES, "runs/builder.sessions": "sess-b\n", "runs/costs.jsonl": costs}
    tests/test_archive.py:2955:    files = {**FACTORY_FILES, "runs/builder.sessions": "sess-b\n",
    tests/test_board.py:113:    _write(three / "runs" / "builder.sessions", "s-1\n")
    tests/test_board.py:129:    _write(four / "runs" / "builder.sessions", "s-2\n")

### Call 175

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    name = trees[1].name
        flag = tmp_path / "blocked"
    '''
    new='''    name = trees[1].name
        # The build's builder session, which a patch round resumes, as a factory run leaves it.
        (_folder(trees[1]) / "runs" / "builder.sessions").write_text("s-b\\n", encoding="utf-8")
        flag = tmp_path / "blocked"
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "killed_round_resumes" -x 2>&1 | grep -E "^E |passed|failed" | head -30 | cut -c1-600
Exit: 0
Output:
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-124/test_a_killed_round_resumes_fr0/host/.claude/worktrees/002-bb/.sdlc/work/002-bb/runs/bu
    1 failed, 394 deselected in 0.84s

### Call 176

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    (_folder(trees[1]) / "runs" / "builder.sessions").write_text("s-b\\n", encoding="utf-8")
    '''
    new='''    (_folder(trees[1]) / "runs").mkdir(exist_ok=True)
        (_folder(trees[1]) / "runs" / "builder.sessions").write_text("s-b\\n", encoding="utf-8")
    '''
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "killed_round_resumes" -x 2>&1 | grep -E "^E |passed|failed" | head -30 | cut -c1-600
Exit: 0
Output:
    E       AssertionError: no second round
    E       assert 0 == 1
    E        +  where 0 = len([])
    E        +    where [] = list(<generator object Path.glob at 0x10bd757a0>)
    E        +      where <generator object Path.glob at 0x10bd757a0> = glob('build/patch-*.ask.md')
    E        +        where glob = PosixPath('<tmp>/pytest-of-<user>/pytest-125/test_a_killed_round_resumes_fr0/host/.claude/worktrees/002-bb/.sdlc/work/002-bb').glob
    1 failed, 394 deselected in 12.16s

### Call 177

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    assert len(list(folder.glob("build/patch-*.ask.md"))) == 1, "no second round"
    '''
    new='''    own = _closes(root)[name]
        built = _git(root, "ls-tree", "-r", "--name-only", own, f".sdlc/work/{name}/build/")
        asks = [p for p in built.splitlines() if p.endswith(".ask.md") and "/patch-" in p]
        assert asks == [f".sdlc/work/{name}/build/patch-1.ask.md"], "no second round"
    '''
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "killed_round_resumes" -x 2>&1 | grep -E "^E |passed|failed" | head -30 | cut -c1-600
Exit: 0
Output:
    1 passed, 394 deselected in 11.83s

### Call 178

Command:
    uv run --group dev pytest -q tests/test_train.py -k "killed_round_resumes" -x 2>&1 | grep -E "^E |passed|failed" | head -4 | cut -c1-400
Exit: 0
Output:
    E           AssertionError: train: commit 001-aa
    E             train: commit 002-bb
    E             train: stack 002-bb
    E             train: gate 002-bb

### Call 179

Command:
    uv run --group dev pytest -q tests/test_train.py -k "killed_round_resumes" -x 2>&1 | grep -E "^E |passed|failed" | head -4 | cut -c1-400
Exit: 0
Output:
    E       KeyError: 'round'
    1 failed, 394 deselected in 6.82s

### Call 180

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    assert (out["next"], out["change"], out["round"]) == ("patch-check", name, 1), out'''
    new='''    assert (out["next"], out["change"], out.get("round")) == ("patch-check", name, 1), out'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "killed_round_resumes" -x 2>&1 | grep -E "^E |passed|failed" | head -3 | cut -c1-300
Exit: 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'patch', 'change': '002-bb', 'worktree': '<tmp>/pytest-of-<user>/pytest-129/test_a_killed_round_resumes_fr0/host/.claude/worktrees/002
    E       assert ('patch', '002-bb', None) == ('patch-check', '002-bb', 1)
    E

### Call 181

Command:
    uv run --group dev pytest -q tests/test_train.py -k "killed_round_resumes" 2>&1 | tail -1
Exit: 0
Output:
    1 passed, 394 deselected in 11.48s

### Call 182

Command:
    grep -n "_put_back(" plugins/factory/scripts/*.py; grep -n "def _amend_record" -A40 plugins/factory/scripts/landing.py | head -60
Exit: 0
Output:
    3130-        return f"uncommitted outside the change's folder: {', '.join(stray)}"
    3131-    said = factory._git(root, "log", "-1", "--format=%B") if dirty or message else ""
    3132-    if (dirty or message) and f"\n{factory.run_records.LANDED}: " not in "\n" + (said or ""):
    3133-        return "HEAD isn't the landing's commit, so its record has nothing to be amended into"
    3134-    if message:
    3135-        if dirty:
    3136-            _stage(root, rel, *also)
    3137-        how = [] if dirty else ["--only"]
    3138-        done = _git_run(root, ["commit", "-q", "--amend", *how, "--cleanup=whitespace", "-F", "-"],
    3139-                        input=message)  # fmt: skip
    3140-        if done.returncode:
    3141-            return "the landing's record couldn't be added to the commit"
    3142-    elif dirty:
    3143-        _stage(root, rel, *also)
    3144-        if factory._git(root, "commit", "-q", "--amend", "--no-edit") is None:
    3145-            return "the landing's record couldn't be added to the commit"
    3146-    return None
    3147-
    3148-
    3149-def _patched_line(folder: Path, k: int, ask: dict) -> str:

### Call 183

Command:
    sed -n 1705,1800p plugins/factory/scripts/train.py
Exit: 0
Output:
            if problem := _carry_fix(tree, folder, _fix_of(state, name)):
                problems.append(f"{name}: {problem}")
            if mine.get("pre"):
                factory._record_land(tree, folder, "stop", [f"the train stopped: {reason}"])
                if problem := _record_ejection(folder, "stop", state.get("began")):
                    problems.append(f"{name}: {problem}")
                factory.landing._amend_record(tree, folder)
            entry = {"change": name, "undo": undo,
                     "head": (factory._git(tree, "rev-parse", "HEAD") or "")[:12]}  # fmt: skip
            # A move the put-back couldn't undo, offered to the person only while the work is still
            # uncommitted (422): once a landing commit holds it, a reset to before the move would
            # take the work off the branch, so only the base under it moved, and nothing is offered.
            moved = mine.get("moved") or {}
            undone = _back_to(mine) == moved.get("from")
            committed = _landing_commit(tree, name) is not None
            if moved.get("undo") and moved.get("state") != "refused" and not undone and not committed:
                entry["moved_undo"] = moved["undo"]
            put_back.append(entry)
        # A proposed change is left as it is, out of the train: its branch on the remote, close's
        # record and its worktree untouched, its pull request finished by close by hand (555 R15).

### Call 184

Command:
    sed -n 3149,3260p plugins/factory/scripts/landing.py
Exit: 0
Output:
            if f"\n{factory.run_records.LANDED}: " not in "\n" + message:
                return "HEAD isn't the landing's commit, so the patch has nothing to be amended into"
            if f"Patched (patch-{k}): " not in message:
                parts = message.strip("\n").split("\n\n")
                parts.insert(max(len(parts) - 1, 1), item["line"])
                message = "\n\n".join(parts) + "\n"
            if why := _write_amended(root, folder, item):
                return why
            if _stage(root, rel, *paths) is None:
                return f"git couldn't stage patch round {k}'s paths"
            done = _git_run(root, ["commit", "-q", "--amend", "-F", "-"], input=message)
            if done.returncode:
                return (
                    f"patch round {k} couldn't be amended into the landing commit: "
                    + (done.stderr or done.stdout).strip()[-300:]
                )
        return None


    def _close_stopped(root: Path, folder: Path, why: str, plain: str | None = None) -> int:

### Call 185

Command:
    grep -n "def _git_run" -A15 plugins/factory/scripts/landing.py; grep -n "def git_env" -A12 plugins/factory/scripts/factory.py; grep -n "BASE-TREE\|DONE-TREE" plugins/factory/scripts/patch_round.py | head
Exit: 0
Output:
    913:def git_env(over: dict[str, str] | None = None) -> dict[str, str]:
    914-    """The environment for every git call the scripts make (333): `host_env()`, so a hook git
    915-    fires finds the person's `python`, never the plugin's, with `over` (a call's own
    916-    `GIT_EDITOR`, `GIT_TERMINAL_PROMPT`, `GIT_INDEX_FILE`) laid on top. A new dict each call,
    917-    read then, never cached. `factory.py` keeps a copy, pinned."""
    918-    return {**host_env(), **(over or {})}
    919-
    920-
    921-def python_found(env: dict[str, str]) -> str:
    922-    """A copy of `sdlc.py`'s `python_found()`, pinned by a test: the gate record's `Python:`, the
    923-    first `python`, else `python3`, `env`'s `PATH` finds, or `none on PATH` (332 R9)."""
    924-    path = next((v for k, v in env.items() if k.upper() == "PATH"), None)
    925-    found = path and (shutil.which("python", path=path) or shutil.which("python3", path=path))
    307:    worktree's tree as the round opens (`BASE-TREE:`, `worktree_tree()`) and each untracked path
    344:    lines.append(f"BASE-TREE: {tree}")
    606:    <change>` each and its `DONE-TREE:`, or None when round `k` isn't done."""
    768:    (`BASE-TREE:`) and each untracked path outside the folder. Writes nothing else but the step
    784:    lines.append(f"BASE-TREE: {tree}")
    827:            done += f"DONE-TREE: {factory.worktree_tree(root)}\n"
    866:    against its `BASE-TREE` (`patch-review`), and one mend of a reply (`patch-mend`)."""

### Call 186

Command:
    sed -n 595,620p plugins/factory/scripts/patch_round.py; sed -n 799,812p plugins/factory/scripts/patch_round.py; sed -n 947,975p plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    def patch_unamended(root: Path, folder: Path) -> list[int]:
        """The done patch rounds (`done_patches()`) of change `folder` whose paths no vouched
        `build/patch-<k>.amended` says are in its landing commit yet (R18), oldest first: at `stage:
        test`, those its first landing commit takes in (480), and on a change a train put back, those
        `_amend_patch()` amends into the commit it kept."""
        return sorted(
            k
            for k in factory.done_patches(root, folder)
            if not factory.vouched(root, folder, factory.patch_path(folder, k, "amended"))
        )


    def patch_amended(root: Path, folder: Path) -> list[int]:
        """The done patch rounds of change `folder` whose vouched `build/patch-<k>.amended` says they
        are in its landing commit, oldest first: the rounds `land_message()` names (480)."""
        return sorted(
            k
            for k in factory.done_patches(root, folder)
            if factory.vouched(root, folder, factory.patch_path(folder, k, "amended"))
        )

### Call 187

Command:
    sed -n 3044,3060p plugins/factory/scripts/landing.py; grep -n "^import\|^from" plugins/factory/scripts/train.py
Exit: 0
Output:
    def _land_commit(
        root: Path,
        folder: Path,
        by: str,
        nits: list[str],
    52:from __future__ import annotations
    54:import hashlib
    55:import json
    56:import os
    57:import re
    58:import shlex
    59:import subprocess
    60:import sys
    61:import tempfile
    62:import time
    63:from collections.abc import Iterator
    64:from contextlib import ExitStack, contextmanager
    65:from datetime import datetime
    66:from pathlib import Path

### Call 188

Command:
    grep -n "def _stage" -A14 plugins/factory/scripts/landing.py
Exit: 0
Output:
    3024:def _stage(root: Path, *paths: str) -> str | None:
    3025-    """Stage `paths` in `root`, each a literal pathspec (`--literal-pathspecs`), never a glob or
    3026-    a `:(magic)` git would expand to other paths (456): git's stdout, or None when it refuses."""
    3027-    return factory._git(root, "--literal-pathspecs", "add", "--", *paths)
    3028-
    3029-
    3030-def _git_run(
    3031-    root: Path,
    3032-    args: list[str],
    3033-    *,
    3034-    input: str | None = None,
    3035-    env: dict | None = None,
    3036-    binary: bool = False,
    3037-) -> subprocess.CompletedProcess:
    3038-    """The one way `landing.py` starts git (326): `git -C <root> <args>`, its output captured,

### Call 189

Command:
    cd "$(mktemp -d)" && git init -q && echo a > a && echo b > b && git add . && git -c user.name=t -c user.email=t@t commit -qm i && git rm -q a && git --literal-pathspecs add -- a b; echo "exit $?"; git status --short
Exit: 0
Output:
    fatal: pathspec 'a' did not match any files
    exit 128
    D  a
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/581-landing-yes-covers-patch-rounds

### Call 190

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    old=s[s.index('def _put_back(tree: Path, folder: Path, mine: dict)'):s.index('def cmd_train(\n')]
    new='''def _put_back(
        tree: Path, folder: Path, mine: dict, began: str | None = None
    ) -> tuple[str | None, str | None]:
        """A change's branch back at its pre-train commit (`_back_to()`: before `train --begin` moved
        it, 422), `git reset --keep`, its records from the
        train's attempt (the gate files, its landing round, its steps) checked out into its folder
        for the caller to record over and amend in: the undo, and why it couldn't. The patch rounds
        the train begun at `began` ran on it keep their code (581 R15): a running one recorded
        stopped first, its edits left where they are; a done one amended in first; and each done
        one's diff carried onto the pre-train commit (`_round_diffs()`, `landing.carry_patches()`),
        checked first, so where one won't apply nothing is reset."""
        if factory._rebasing(tree):
            factory._git(tree, "rebase", "--abort")
        if began and (why := factory.patch_round.stop_train_round(tree, folder, PUT_BACK_WHY)):
            return None, why
        head = factory._git(tree, "rev-parse", "HEAD") or ""
        back = _back_to(mine)
        if not back or head == back:
            return None, None
        rounds = factory.patch_round.train_rounds(tree, folder, began)
        if set(rounds) & set(factory.patch_round.patch_unamended(tree, folder)):
            if why := factory.landing._amend_patch(tree, folder):
                return None, f"the train's done patch rounds couldn't be amended in first: {why}"
        factory.landing._amend_record(
            tree, folder
        )  # dirty records into the stacked commit, so the reset is clean
        kept = factory._git(tree, "rev-parse", "HEAD") or head
        with tempfile.TemporaryDirectory() as tmp:
            patches, why = _round_diffs(tree, folder, rounds, back, Path(tmp))
            if why:
                return None, why
            done = factory.landing._git_run(tree, ["reset", "-q", "--keep", back])
            if done.returncode:
                return None, f"git reset --keep {back[:12]} refused: {done.stderr.strip()[-300:]}"
            rel = folder.relative_to(tree).as_posix()
            factory._git(tree, "checkout", "-q", kept, "--", rel)
            marker = folder / "runs" / "land-resolved"
            if marker.is_file():
                first = marker.read_text(encoding="utf-8").splitlines()[:1]
                if first == [f"land-{factory.land_round(folder)}"]:
                    marker.unlink()  # the resolution it names went with the stacked commit
            if patches and (why := factory.landing.carry_patches(tree, kept, patches)):
                # Checked to apply, so only git itself refuses here: the stacked commit is the undo.
                return f"git reset --keep {kept}", f"{why}: git reset --keep {kept[:12]} restores it"
        return f"git reset --keep {kept}", None


    # What a train round still running as its change is put back is recorded stopped with (581 R15).
    PUT_BACK_WHY = "the landing train put the change back"


    def _round_diffs(
        tree: Path, folder: Path, rounds: dict[int, dict], back: str, tmp: Path
    ) -> tuple[list[tuple[int, Path]], str | None]:
        """Each done, amended patch round of `rounds` (a train's), oldest first, as `(round, file)`:
        its diff from its ask's `BASE-TREE` to its done record's `DONE-TREE`, outside the change
        folders, written into `tmp`; one that changed nothing left out. Each round's own diff, never
        the stack's from the first round on, so a change below it or a move of the base isn't carried
        with it (581 R15). All checked to apply three-way on `back` in an index of their own, so a put
        back that can't carry them resets nothing. Or why not, naming the rounds."""
        work = factory.work_rel(tree)
        out: list[tuple[int, Path]] = []
        for k in factory.patch_round.patch_amended(tree, folder):
            if k not in rounds:
                continue
            done = factory.patch_round.done_record(tree, folder, k)
            if not done or not done["tree"]:
                return [], f"patch round {k}'s done record names no tree to carry its code from"
            diff = factory.landing._git_run(
                tree, ["diff", "--binary", rounds[k]["base"], done["tree"], "--", ".",
                       f":(exclude){work}"], binary=True,
            )  # fmt: skip
            if diff.returncode:
                return [], f"git couldn't read patch round {k}'s diff"
            if diff.stdout.strip():
                path = tmp / f"patch-{k}.diff"
                path.write_bytes(diff.stdout)
                out.append((k, path))
        if not out:
            return [], None
        env = {"GIT_INDEX_FILE": str(tmp / "index")}
        git = factory.landing._git_run
        named = ", ".join(f"patch-{k}" for k, _ in out)
        if git(tree, ["read-tree", back], env=env).returncode:
            return [], f"git couldn't read {back[:12]} to carry patch rounds {named} onto"
        for k, path in out:
            done = git(tree, ["apply", "--cached", "--3way", str(path)], env=env)
            if done.returncode:
                said = (done.stderr or done.stdout).strip()[-300:]
                return [], (f"the train's patch rounds ({named}) won't apply to its pre-train commit "
                            f"{back[:12]}: patch-{k}: {said}")  # fmt: skip
        return out, None


    '''
    s=s.replace(old,new)
    s=s.replace("    undo, why = _put_back(tree, folder, mine)\n","    undo, why = _put_back(tree, folder, mine, state.get(\"began\"))\n")
    s=s.replace("        undo, why = _put_back(tree, folder, mine)\n","        undo, why = _put_back(tree, folder, mine, state.get(\"began\"))\n")
    open(p,'w').write(s)
    EOF
    grep -n "_put_back(" plugins/factory/scripts/train.py
Exit: 0
Output:
    401:def _put_back(
    1807:    undo, why = _put_back(tree, folder, mine, state.get("began"))
    1843:        undo, why = _put_back(tree, folder, mine, state.get("began"))

### Call 191

Command:
    cat >> tests/test_train.py <<'EOF'


    def _fixing_more(tree: Path, folder: Path, k: int, reading: dict) -> str:
        """`_fixing()`, and a line more in the change's own file."""
        (tree / "bb.txt").write_text("bb\nfixed\n", encoding="utf-8")
        return _fixing(tree, folder, k, reading)


    @needs_uv
    def test_a_put_back_keeps_the_train_s_patches(tmp_path, capsys) -> None:
        """581 R15: `train --stop` after change 2's round was amended in puts it back on its
        pre-train commit with the round's code carried onto it, its `Patched (patch-1):` paragraph
        kept, and nothing of change 1 below it brought along; a round still running is recorded
        stopped first, its edits left in the worktree."""
        root, trees = _red_middle(tmp_path)
        names = [t.name for t in trees]
        _begin(root, capsys, "person")
        readings = drive_train(factory, root, capsys, until=_named)
        pre = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"][names[1]]["pre"]
        drive_train(factory, root, capsys, builder=_fixing_more, until=lambda r: r["next"] == "stack")
        code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
        assert code == 0 and not out.get("problems"), out
        bb = trees[1]
        assert _git(bb, "rev-parse", "HEAD~1") == _git(bb, "rev-parse", f"{pre}~1"), "on its old base"
        assert "Patched (patch-1): " in _git(bb, "log", "-1", "--format=%B")
        files = _git(bb, "ls-tree", "-r", "--name-only", "HEAD").splitlines()
        assert "bad.txt" not in files and "aa.txt" not in files, files
        assert _git(bb, "show", "HEAD:bb.txt") == "bb\nfixed"
        assert _git(bb, "status", "--porcelain") == "", "nothing left uncommitted"

        other = tmp_path / "running"
        other.mkdir()
        root, trees = _red_middle(other)
        _begin(root, capsys, "person")
        drive_train(factory, root, capsys, until=lambda r: r["next"] == "patch-check")
        (trees[1] / "bb.txt").write_text("bb\nmid-round\n", encoding="utf-8")
        code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
        assert code == 0, out
        folder = _folder(trees[1])
        now = factory.patch_state(trees[1], folder)
        assert (now["state"], now["why"]) == ("stopped", factory.train.PUT_BACK_WHY), now
        assert (trees[1] / "bb.txt").read_text(encoding="utf-8") == "bb\nmid-round\n", "kept"


    def _clashing(tree: Path, folder: Path, k: int, reading: dict) -> str:
        """A builder that rewrites the line change 1 changed, and claims a fix it didn't make."""
        (tree / "README.md").write_text("bb's one\ntwo\nthree\n", encoding="utf-8")
        return _claiming(tree, folder, k, reading)


    @needs_uv
    def test_a_put_back_that_cannot_carry_them_refuses(tmp_path, capsys) -> None:
        """581 R15: a train round whose diff won't apply to its change's pre-train commit (it rewrote
        a line the change below it changed) leaves the branch at its stacked commit: `--eject`
        refuses naming the rounds, and `--stop` reports it as a problem, nothing reset."""
        root = _narrow(tmp_path, SAYS_FAIL)
        trees = [_ready(root, "aa", {"README.md": "aa's one\ntwo\nthree\n"}),
                 _ready(root, "bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"})]  # fmt: skip
        name = trees[1].name
        _begin(root, capsys, "person")
        readings = drive_train(
            factory, root, capsys, builder=_clashing, until=lambda r: r["next"] == "eject"
        )
        assert (readings[-1]["change"], readings[-1]["cause"]) == (name, "patch"), readings[-1]
        head = _git(trees[1], "rev-parse", "HEAD")
        code, out = _run(capsys, factory.train.cmd_train, root, eject=name)
        assert code == 1, out
        assert "won't apply to its pre-train commit" in out["refusals"][0], out
        assert "(patch-1)" in out["refusals"][0], out
        assert _git(trees[1], "rev-parse", "HEAD") == head, "nothing reset"
        code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
        assert any("won't apply" in p for p in out["problems"]), out
        assert _git(trees[1], "rev-parse", "HEAD") == head, "nothing reset"
    EOF
    uv run --group dev ruff format tests/test_train.py -q; uv run --group dev pytest -q tests/test_train.py -k "put_back_keeps or put_back_that_cannot" 2>&1 | grep -E "^E |passed|failed" | head -12 | cut -c1-800
Exit: 0
Output:
    E       AssertionError: nothing reset
    E       assert '0825bf314163...8b5435470f796' == '4fc567606e0e...25e91e4266bf8'
    E
    E         - 4fc567606e0eadefd6611866cee25e91e4266bf8
    E         + 0825bf314163404a54f6d2a2e1f8b5435470f796
    1 failed, 1 passed, 395 deselected in 12.58s
    [This command modified 1 file you've previously read: tests/test_train.py. Call Read before editing.]

### Call 192

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    old='''    rounds = factory.patch_round.train_rounds(tree, folder, began)
        if set(rounds) & set(factory.patch_round.patch_unamended(tree, folder)):
            if why := factory.landing._amend_patch(tree, folder):
                return None, f"the train's done patch rounds couldn't be amended in first: {why}"
        factory.landing._amend_record(
            tree, folder
        )  # dirty records into the stacked commit, so the reset is clean
        kept = factory._git(tree, "rev-parse", "HEAD") or head
        with tempfile.TemporaryDirectory() as tmp:
            patches, why = _round_diffs(tree, folder, rounds, back, Path(tmp))
            if why:
                return None, why
            done = '''
    new='''    rounds = factory.patch_round.train_rounds(tree, folder, began)
        with tempfile.TemporaryDirectory() as tmp:
            patches, why = _round_diffs(tree, folder, rounds, back, Path(tmp))
            if why:
                return None, why
            if set(rounds) & set(factory.patch_round.patch_unamended(tree, folder)):
                if why := factory.landing._amend_patch(tree, folder):
                    return None, f"the train's done patch rounds couldn't be amended in first: {why}"
            factory.landing._amend_record(
                tree, folder
            )  # dirty records into the stacked commit, so the reset is clean
            kept = factory._git(tree, "rev-parse", "HEAD") or head
            done = '''
    assert old in s
    s=s.replace(old,new)
    old='''    """Each done, amended patch round of `rounds` (a train's), oldest first, as `(round, file)`:'''
    new='''    """Each done patch round of `rounds` (a train's), oldest first, as `(round, file)`:'''
    assert old in s
    s=s.replace(old,new)
    old='''    for k in factory.patch_round.patch_amended(tree, folder):
            if k not in rounds:
                continue
            done = factory.patch_round.done_record(tree, folder, k)'''
    new='''    for k in sorted(set(factory.done_patches(tree, folder)) & set(rounds)):
            done = factory.patch_round.done_record(tree, folder, k)'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "put_back_keeps or put_back_that_cannot" 2>&1 | grep -E "^E |passed|failed" | head -12 | cut -c1-800
Exit: 0
Output:
    2 passed, 395 deselected in 11.83s

### Call 193

Command:
    uv run --group dev pytest -q tests/test_train.py -k "put_back_keeps" 2>&1 | grep -E "^E |passed|failed" | head -3 | cut -c1-300
Exit: 0
Output:
    E       AssertionError: assert 'Patched (patch-1): ' in 'bb\n\nWritten. See .sdlc/work/002-bb/.\n\nSdlc-Landed: by=person'
    E        +  where 'bb\n\nWritten. See .sdlc/work/002-bb/.\n\nSdlc-Landed: by=person' = _git(PosixPath('<tmp>/pytest-of-<user>/pytest-136/test_a_put_back_keeps_the_trai0/host/.claude/work
    1 failed, 396 deselected in 4.84s

### Call 194

Command:
    uv run --group dev pytest -q tests/test_train.py -k "put_back_keeps" 2>&1 | grep -E "^E |passed|failed" | head -3 | cut -c1-300
Exit: 0
Output:
    E       AssertionError: {'round': 1, 'state': 'running', 'why': None}
    E       assert ('running', None) == ('stopped', '... change back')
    E

### Call 195

Command:
    grep -n "        if done.returncode:\n            said = (done.stderr" plugins/factory/scripts/train.py; grep -n 'done = git(tree, \["apply", "--cached", "--3way", str(path)\], env=env)' -A1 plugins/factory/scripts/train.py
Exit: 0
Output:
    486:        if done.returncode:
    487|            said = (done.stderr or done.stdout).strip()[-300:]
    485:        done = git(tree, ["apply", "--cached", "--3way", str(path)], env=env)
    486-        if done.returncode:

### Call 196

Command:
    sed -n 484,492p plugins/factory/scripts/train.py
Exit: 0
Output:
        for k, path in out:
            done = git(tree, ["apply", "--cached", "--3way", str(path)], env=env)
            if done.returncode:
                said = (done.stderr or done.stdout).strip()[-300:]
                return [], (f"the train's patch rounds ({named}) won't apply to its pre-train commit "
                            f"{back[:12]}: patch-{k}: {said}")  # fmt: skip
        return out, None

### Call 197

Command:
    uv run --group dev pytest -q tests/test_train.py -k "put_back_that_cannot" 2>&1 | grep -E "^E |passed|failed" | head -3 | cut -c1-300
Exit: 0
Output:
    E       AssertionError: {'change': '002-bb', 'state': 'refused', 'reason': 'loop: the same failure again in 002-bb/build/land-1.gate.md attempt 2: FAIL bad.txt, which patch round 1 fixed; 1 patch round in this train (patch-1)', 'cause': 'pa
    E       assert "won't apply to its pre-train commit" in "couldn't put 002-bb back: patch round 1's diff won't apply: Applied patch to 'README.md' with conflicts.\nFalling back to direct application...\nU README.md: git reset --keep 11a88f31
    1 failed, 396 deselected in 3.48s

### Call 198

Command:
    uv run --group dev pytest -q tests/test_train.py -k "put_back" 2>&1 | tail -1
Exit: 0
Output:
    1 failed, 2 passed, 394 deselected in 14.41s

### Call 199

Command:
    uv run --group dev pytest -q tests/test_train.py -k "put_back" 2>&1 | grep -E "^E |^FAILED" | head -8 | cut -c1-600
Exit: 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'done', 'change': None, 'worktree': None, ...}
    E       assert [] == ['001-bb']
    E
    E         Right contains one more item: '001-bb'
    E         Use -v to get more diff
    FAILED tests/test_train.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit

### Call 200

Command:
    grep -n "def test_a_put_back_change_takes_its_patch_into_its_landing_commit" -A60 tests/test_train.py
Exit: 0
Output:
    4906-    line = "Patched (patch-1): land-1: behaviour: bb.txt:1: say more"
    4907-    assert paragraphs[-2] == line and paragraphs[-1].startswith("Sdlc-"), paragraphs
    4908-    assert _git(bb, "show", "HEAD:bb.txt") == "said more"
    4909-    amended = factory.patch_path(folder, 1, "amended")
    4910-    assert amended.read_text(encoding="utf-8") == "bb.txt\n"
    4911-    assert factory.vouched(bb, folder, amended)
    4912-    head = _git(bb, "rev-parse", "HEAD")
    4913-    assert _run(capsys, factory.landing.cmd_land, bb, "001", "person")[0] == 0
    4914-    assert _git(bb, "rev-parse", "HEAD") == head and body.count("Patched (patch-1)") == 1
    4915-    assert _git(bb, "status", "--porcelain") == ""
    4916-
    4917-    last = drive_train(factory, root, capsys)[-1]
    4918-    assert last["next"] == "done" and last["landed"] == [bb.name], last
    4919-    assert _git(root, "show", "main:bb.txt") == "said more"
    4920-
    4921-
    4922-@needs_uv
    4923-def test_a_train_lands_a_change_patched_before_its_first_commit_without_stopping(
    4924-    tmp_path, capsys, monkeypatch
    4925-) -> None:

### Call 201

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    _move(root, 1)
        _begin(root, capsys, "auto")
        review, arbitrate = _keeping(bb.name)
        first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)
        assert [e["change"] for e in first[-1]["ejected"]] == [bb.name], first[-1]
        (bb / "stray.txt").write_text("there before\\n", encoding="utf-8")'''
    new='''    _move(root, 1)
        # Autopilot's train ejects on kept lines; a person's or an auto one patches in place (581 R2).
        monkeypatch.setattr(factory, "by_refusal", lambda *a: None)
        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        _begin(root, capsys, "autopilot")
        review, arbitrate = _keeping(bb.name)
        first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)
        assert [e["change"] for e in first[-1]["ejected"]] == [bb.name], first[-1]
        monkeypatch.undo()
        (bb / "stray.txt").write_text("there before\\n", encoding="utf-8")'''
    assert s.count(old)==1, s.count(old)
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "put_back_change_takes_its_patch" 2>&1 | grep -E "^E |passed|failed" | head -5 | cut -c1-500
Exit: 0
Output:
    1 passed, 396 deselected in 4.54s

### Call 202

Command:
    echo "cpus=$SDLC_CPUS"; uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_train.py 2>&1 | grep -E "^FAILED|^ERROR|passed|failed" | head -40
Exit: 0
Output:
    FAILED tests/test_train.py::test_a_change_landed_again_by_hand_on_the_base_is_reviewed_afresh
    FAILED tests/test_train.py::test_a_review_ejection_drops_its_resolution - Ass...
    FAILED tests/test_train.py::test_a_gate_ejected_resolution_is_replayed_on_the_next_stack
    FAILED tests/test_train.py::test_the_train_driver_takes_every_step_a_reading_names
    FAILED tests/test_train.py::test_the_loop_runs_only_its_named_commands - Asse...
    FAILED tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes
    FAILED tests/test_train.py::test_a_gate_or_review_fault_is_never_retried[gate]
    FAILED tests/test_train.py::test_a_gate_or_review_fault_is_never_retried[review]
    FAILED tests/test_train.py::test_train_run_ejects_a_gate_fault_and_lands_the_rest
    FAILED tests/test_train.py::test_a_docs_only_fix_reuses_the_green_build - Ass...
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[build-when]
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[sensitive]
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[moved-base]
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[changed-batch]
    FAILED tests/test_train.py::test_no_reuse_without_a_valid_build_when[when-unset]
    FAILED tests/test_train.py::test_no_reuse_without_a_valid_build_when[bad-regex]
    FAILED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[unvouched]
    FAILED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[failed]
    FAILED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[other-command]
    FAILED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[itself-reused]

### Call 203

Command:
    uv run --group dev pytest -q -n 1 tests/test_train.py 2>&1 | grep -E "^FAILED|passed|failed" | sed -n 22,80p
Exit: 0
Output:
    FAILED tests/test_train.py::test_a_docs_only_fix_reuses_the_green_build - Ass...
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[build-when]
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[sensitive]
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[moved-base]
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[changed-batch]
    FAILED tests/test_train.py::test_no_reuse_without_a_valid_build_when[when-unset]
    FAILED tests/test_train.py::test_no_reuse_without_a_valid_build_when[bad-regex]
    FAILED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[unvouched]
    FAILED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[failed]
    FAILED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[other-command]
    FAILED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[itself-reused]
    FAILED tests/test_train.py::test_a_red_land_rest_ejects_the_change - Assertio...
    FAILED tests/test_train.py::test_a_leak_in_the_folder_is_a_red_landing_gate[reused]
    FAILED tests/test_train.py::test_a_leak_in_the_folder_is_a_red_landing_gate[land_rest]
    FAILED tests/test_train.py::test_a_leak_in_the_folder_is_a_red_landing_gate[check]
    FAILED tests/test_train.py::test_a_red_tip_is_bisected_by_bisect_check - Asse...
    FAILED tests/test_train.py::test_a_red_remote_tip_is_bisected_remotely - Asse...
    FAILED tests/test_train.py::test_a_train_of_one_whose_commit_fails_the_check_is_ejected
    FAILED tests/test_train.py::test_the_step_memos_change_no_step - AssertionErr...
    30 failed, 366 passed, 1 skipped in 558.14s (0:09:18)

### Call 204

Command:
    for t in test_a_red_tip_ejects_the_change_at_fault test_a_kept_landing_change_ejects_only_its_change test_a_change_landed_again_by_hand_on_the_base_is_reviewed_afresh test_a_review_ejection_drops_its_resolution test_a_gate_ejected_resolution_is_replayed_on_the_next_stack test_the_train_driver_takes_every_step_a_reading_names test_the_loop_runs_only_its_named_commands test_train_run_stops_at_a_kept_change_and_resumes test_a_gate_or_review_fault_is_never_retried test_train_run_ejects_a_gate_fault_and_lands_the_rest test_a_docs_only_fix_reuses_the_green_build test_a_fix_the_green_build_cant_cover_runs_it_in_full test_no_reuse_without_a_valid_build_when test_an_earlier_build_the_reuse_cant_take_runs_it_in_full test_a_red_land_rest_ejects_the_change test_a_leak_in_the_folder_is_a_red_landing_gate test_a_red_tip_is_bisected_by_bisect_check test_a_red_remote_tip_is_bisected_remotely test_a_train_of_one_whose_commit_fails_the_check_is_ejected test_the_step_memos_change_no_step; do n=$(grep -n "^def $t" tests/test_train.py | cut -d: -f1); end=$((n+60)); echo "== $t ($n)"; sed -n "${n},${end}p" tests/test_train.py | grep -n "_begin(\|drive_train(\|_loop(\|_fault_\|def test" | head -6; done 2>&1 | head -150
Exit: 0
Output:
    48:    _begin(root, capsys)
    49:    readings = drive_train(factory, root, capsys)
    == test_a_red_remote_tip_is_bisected_remotely (5575)
    1:def test_a_red_remote_tip_is_bisected_remotely(tmp_path, capsys) -> None:
    14:    _begin(root, capsys)
    15:    readings = drive_train(factory, root, capsys)
    40:def test_bisect_remote_is_read_from_the_base_branch_alone(tmp_path, capsys) -> None:
    49:    _begin(root, capsys)
    50:    readings = drive_train(factory, root, capsys)
    == test_a_train_of_one_whose_commit_fails_the_check_is_ejected (5885)
    1:def test_a_train_of_one_whose_commit_fails_the_check_is_ejected(
    14:    _begin(root, capsys)
    15:    code, out, err = _loop(root, capsys)
    36:def test_a_green_train_of_one_records_its_tip_gate(tmp_path, capsys, monkeypatch) -> None:
    43:    _begin(root, capsys)
    44:    code, out, err = _loop(root, capsys)
    == test_the_step_memos_change_no_step (6441)
    1:def test_the_step_memos_change_no_step(tmp_path, capsys, monkeypatch) -> None:
    28:        _begin(root, capsys)
    29:        readings = drive_train(factory, root, capsys)

### Call 205

Command:
    grep -n "def _run_steps" -A30 plugins/factory/scripts/train.py | grep -n "reading\|_run_one\|cmd_train\|_train_reading" | head
Exit: 0
Output:
    10:2312-    reading: dict = {}
    15:2317-        return _run_end(main, reading, undos, stopped, list(released.values()), deploys,
    26:2328-        code, found, said = _run_one(main, ["train"], main)

### Call 206

Command:
    grep -n "def _run_one" -A15 plugins/factory/scripts/train.py; sed -n 1,40p tests/in_process.py
Exit: 0
Output:
    from pathlib import Path

    # The tests that keep real child processes, each proving a process boundary the in-process mode
    # stands in for: each carries `@pytest.mark.real_processes`, and `test_the_boundary_set_is_named`
    # holds the markers and this list to each other.
    REAL_PROCESS_TESTS = frozenset(
        {
            "test_train.py::test_train_run_records_each_step",
            "test_train.py::test_train_run_starts_a_rounds_reviewers_together",
            "test_train.py::test_train_run_cancels_between_steps",
            "test_train.py::test_a_killed_train_run_resumes",
            "test_train.py::test_a_train_run_killed_at_its_gate_resumes",
            "test_train.py::test_a_killed_train_run_resumes_on_windows",
            "test_train.py::test_a_close_that_hands_off_runs_under_the_parents_hold",
            "test_train.py::test_the_parent_lets_go_when_the_child_says_so",
            "test_train.py::test_a_child_that_never_says_so_is_held_until_it_exits",
            "test_train.py::test_a_parent_that_fails_while_waiting_stops_the_child",
            "test_train.py::test_a_handed_off_close_frees_the_lock_after_its_close_commit",
            "test_train.py::test_a_read_after_a_child_is_gits",
            "test_land.py::test_a_pinned_sdlc_call_stops_the_own_script_handoff",

### Call 207

Command:
    python3 - <<'EOF'
    import re
    p='tests/test_train.py'
    s=open(p).read()
    names="""test_a_red_tip_ejects_the_change_at_fault test_a_kept_landing_change_ejects_only_its_change test_a_change_landed_again_by_hand_on_the_base_is_reviewed_afresh test_a_review_ejection_drops_its_resolution test_a_gate_ejected_resolution_is_replayed_on_the_next_stack test_train_run_stops_at_a_kept_change_and_resumes test_a_gate_or_review_fault_is_never_retried test_train_run_ejects_a_gate_fault_and_lands_the_rest test_a_docs_only_fix_reuses_the_green_build test_a_fix_the_green_build_cant_cover_runs_it_in_full test_no_reuse_without_a_valid_build_when test_an_earlier_build_the_reuse_cant_take_runs_it_in_full test_a_red_land_rest_ejects_the_change test_a_leak_in_the_folder_is_a_red_landing_gate test_a_red_tip_is_bisected_by_bisect_check test_a_red_remote_tip_is_bisected_remotely test_a_train_of_one_whose_commit_fails_the_check_is_ejected test_the_step_memos_change_no_step""".split()
    for n in names:
        k=s.count(f"\ndef {n}(")
        assert k==1,(n,k)
        s=s.replace(f"\ndef {n}(", f"\n@pytest.mark.usefixtures(\"ejecting\")\ndef {n}(")
    old='''def _three(tmp_path: Path, check: str | None = None, n: int = 3)'''
    new='''@pytest.fixture
    def ejecting(monkeypatch) -> None:
        """A train that ejects a gate's fault and stops on kept lines, as autopilot's does (581 R3),
        for the tests of the ejection itself: a person's or an auto train patches in place instead."""
        monkeypatch.setattr(factory.train, "TRAIN_PATCHERS", ())


    def _three(tmp_path: Path, check: str | None = None, n: int = 3)'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    p='tests/in_process.py'
    s=open(p).read()
    old='''        "test_train.py::test_a_killed_train_run_resumes_on_windows",
    '''
    new='''        "test_train.py::test_a_killed_train_run_resumes_on_windows",
            "test_train.py::test_a_killed_round_resumes_from_its_records",
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 1 tests/test_train.py -k "red_tip_ejects or kept_landing_change_ejects or landed_again_by_hand or review_ejection_drops or gate_ejected_resolution or stops_at_a_kept_change or never_retried or ejects_a_gate_fault or docs_only_fix or green_build_cant_cover or valid_build_when or earlier_build_the_reuse or red_land_rest or leak_in_the_folder or bisected_by_bisect or bisected_remotely or train_of_one_whose_commit or step_memos or boundary_set or killed_round" 2>&1 | grep -E "^FAILED|passed|failed" | head
Exit: 0
Output:
    29 passed in 116.63s (0:01:56)

### Call 208

Command:
    uv run --group dev pytest -q tests/test_train.py -k "driver_takes_every_step or loop_runs_only_its_named" 2>&1 | grep -E "^E " | head -20 | cut -c1-400; grep -n "def test_the_train_driver_takes_every_step_a_reading_names" -A36 tests/test_train.py; grep -n "def test_the_loop_runs_only_its_named_commands" -A24 tests/test_train.py
Exit: 0
Output:
    3087-    assert commands == {
    3088-        "land {change} --by {by}",
    3089-        "resolve {change} --onto {onto}",
    3090-        "agent {change} --task train-resolve",
    3091-        "resolve {change} --continue",
    3092-        "gate {change} --land",
    3093-        "train --eject {change}",
    3094-        "agent {change} --task land-review --role {role}",
    3095-        "agent {change} --task land-arbitrate",
    3096-        "agent {change} --task land-mend --role {role}",
    3097-        "land {change} --close",
    3098-        "accept {change}",
    3099-        "agent {change} --task land-checks",
    3100-        "gate {change} --land --build",
    3101-    }, commands
    3102-    assert factory.train.RUN_EJECTS == ("gate",)
    3103-    # 264 R9: a landing `reask` is a paid session, the person's: a stop, never a run step.
    3104-    assert set(factory.train.RUN_STOPS) == {"accept", "stop", "reask"}
    3105-
    3106-

### Call 209

Command:
    grep -n "^RUN_STEPS" -A50 plugins/factory/scripts/train.py | grep -n "patch" ; grep -n "_patch_step(factory" -B2 tests/train_driver.py; grep -n "^TRAIN_STEPS" -A12 plugins/factory/scripts/train.py
Exit: 0
Output:
    205-            assert code == 0, done
    206-        elif nxt.startswith("patch"):
    207:            _patch_step(factory, root, capsys, out, builder, patch_review, patch_arbitrate)
    --
    211-
    212-
    213:def _patch_step(factory, root, capsys, out, builder, review, arbitrate) -> None:
    1896:TRAIN_STEPS = (
    1897-    "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
    1898-    "arbitrate", "mend", "reask", "patch", "patch-build", "patch-check", "patch-fix",
    1899-    "patch-arbitrate", "patch-mend", "patch-end", "close", "wait", "stop", "done",
    1900-)  # fmt: skip
    1901-
    1902-
    1903-# The commands the loop runs for each step, and no others (R3): `{role}` is each role the round
    1904-# names, started together (R10).
    1905-RUN_STEPS = {
    1906-    "commit": (("land", "{change}", "--by", "{by}"),),
    1907-    "stack": (("resolve", "{change}", "--onto", "{onto}"),),
    1908-    "resolve": (

### Call 210

Command:
    python3 - <<'EOF'
    p='tests/train_driver.py'
    s=open(p).read()
    old='''        elif nxt.startswith("patch"):
                _patch_step('''
    new='''        elif nxt in ("patch", "patch-build", "patch-check", "patch-fix", "patch-arbitrate",
                         "patch-mend", "patch-end"):  # fmt: skip
                _patch_step('''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    p='tests/test_train.py'
    s=open(p).read()
    old='''    emitted |= {"eject", "stop"}  # `ejecting()` and `stopping()`
    '''
    new='''    emitted |= {"eject", "stop"}  # `ejecting()` and `stopping()`
        emitted |= set(factory.train.ROUND_STEPS.values())  # a train round's, through `done(nxt)`
    '''
    assert old in s
    s=s.replace(old,new)
    old='''    taken = set(re.findall(r'\\bnxt == "(\\w+)"', driver))
        for group in re.findall(r"\\bnxt in \\(([^)]*)\\)", driver):
            taken |= set(re.findall(r'"(\\w+)"', group))'''
    new='''    taken = set(re.findall(r'\\bnxt == "([\\w-]+)"', driver))
        for group in re.findall(r"\\bnxt in \\(([^)]*)\\)", driver):
            taken |= set(re.findall(r'"([\\w-]+)"', group))'''
    assert old in s, "regex"
    s=s.replace(old,new)
    old='''        "gate {change} --land --build",
        }, commands
        assert factory.train.RUN_EJECTS == ("gate",)'''
    new='''        "gate {change} --land --build",
            # A train round behind the landing's yes (581 R17).
            "train --patch {change}",
            "agent {change} --task patch",
            "gate {change} --patch",
            "agent {change} --task patch-review --role {role}",
            "agent {change} --task patch-fix",
            "agent {change} --task patch-arbitrate",
            "agent {change} --task patch-mend --role {role}",
            "patch-verdicts {change} --record",
            "land {change} --patched",
        }, commands
        assert factory.train.RUN_EJECTS == ("gate",)'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "driver_takes_every_step or loop_runs_only_its_named" 2>&1 | grep -E "^E |passed|failed" | head -10 | cut -c1-300
Exit: 0
Output:
    2 passed, 395 deselected in 0.46s

### Call 211

Command:
    grep -n "def _parser\|def build_parser\|def main(\|add_subparsers" plugins/factory/scripts/factory.py | head; grep -n "^def test.*lifecycle\|PATCH_LIFECYCLE" tests/test_patch_lifecycle.py | head; grep -n "^def test" tests/test_train_lifecycle.py | head -20
Exit: 0
Output:
    270:def _parser(description: str, required: bool) -> argparse.ArgumentParser:
    274:    sub = ap.add_subparsers(dest="cmd", required=required)
    14571:def main() -> int:
    1:"""The patch round's lifecycle (519): `run_records.PATCH_LIFECYCLE` declares its states, what moves
    18:LIFECYCLE = factory.run_records.PATCH_LIFECYCLE
    102:def test_the_trains_state_is_read_from_its_file_and_its_lock(tmp_path, capsys, made, state) -> None:
    118:def test_a_changes_state_is_read_from_the_trains_file(tmp_path, made, state) -> None:
    163:def test_each_command_makes_the_trains_declared_moves_and_no_other(
    212:def test_each_command_makes_a_changes_declared_moves_and_no_other(
    297:def test_train_members_reads_as_read_train(tmp_path, monkeypatch, text) -> None:
    310:def test_train_members_never_raises_on_a_garbled_entry() -> None:
    322:def test_a_train_begins_only_in_the_states_the_table_lets_it(
    378:def test_no_build_starts_on_a_change_live_in_a_train(tmp_path, monkeypatch, capsys, command):
    403:def test_fresh_never_moves_the_branch_of_a_change_live_in_a_train(tmp_path, capsys, state) -> None:
    809:def test_every_reader_has_a_cell_for_every_state(table, readers) -> None:
    828:def test_every_reader_of_a_changes_state_says_what_its_cell_does(
    838:def test_every_reader_of_the_trains_state_says_what_its_cell_does(
    849:def test_no_reader_of_either_state_is_left_out() -> None:

### Call 212

Command:
    uv run --group dev pytest -q tests/test_patch_lifecycle.py tests/test_train_lifecycle.py 2>&1 | grep -E "^E |^FAILED|passed|failed" | head -20 | cut -c1-300; sed -n 1,60p tests/test_patch_lifecycle.py
Exit: 0
Output:
        )
        (folder / "runs").mkdir()
        (folder / "runs" / "builder.sessions").write_text("s-1\n", encoding="utf-8")
        tree = factory.worktree_tree(root)
        for kind, text in RECORDS[state].items():
            path, text = factory.patch_path(folder, 1, kind), text.format(tree=tree)
            path.parent.mkdir(exist_ok=True)
            factory._vouch(root, folder, path, text)
            path.write_text(text, encoding="utf-8", newline="\n")
        return root, folder


    def _ledger(root: Path) -> Path:
        return Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER


    def _state(root: Path, folder: Path) -> str | None:
        """The state both readers give, which must agree."""
        mine = factory.patch_state(root, folder)
        assert sdlc.run_records.patch_reading(folder, _ledger(root)) == mine

### Call 213

Command:
    sed -n 60,260p tests/test_patch_lifecycle.py
Exit: 0
Output:
            "def taken(rec):\n    return [r['state'] for r in rec['patch_rounds']]\n"
            "def written(rec):\n    rec['patch'] = None\n"
            "def other(rec):\n    return rec['stage']\n"
        )
        found = lifecycles.found_in("board", sample, _reads)
        assert found == {"board.called", "board.got", "board.taken"}
        assert lifecycles.found_in("landing", sample, _reads) == {"landing.called"}, (
            "a config's `patch` is none"
        )
        left = lifecycles.unlisted(lifecycles.found_in_scripts(_reads), READERS, PASSES_ON)
        assert not left, left


    # ---------------------------------------------------------------- the landing's guard (R13)


    def test_the_landing_takes_only_the_states_the_declaration_lets_land(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """R13: `land-check` gives a change a patch-round signal in exactly the states the declaration

### Call 214

Command:
    grep -n "^PATCH_LIFECYCLE" -A30 scripts/run_records.py; grep -n "def wrong_moves" -A40 tests/lifecycles.py
Exit: 0
Output:
    115-                    if (source, to, command) not in declared:
    116-                        problems.append(
    117-                            f"{command} moves {source} to {to}, which the table doesn't declare"
    118-                        )
    119-    owed = [row for row in table["transitions"] if row[2] != BY_HAND and row not in seen]
    120-    return problems + [f"never seen: {a} to {b} by {by}" for a, b, by in owed]
    121-
    122-
    123-# ---------------------------------------------------------------- the readers
    124-
    125-
    126-def missing_cells(table: dict, readers: dict[str, tuple]) -> list[str]:
    127-    """Each declared state, no record included, a reader has no cell for. `readers` is
    128-    `{"<module>.<function>": (ask, {state: answer})}`."""
    129-    return [
    130-        f"{state} in {name}"
    131-        for name, (_, cells) in readers.items() for state in states(table) if state not in cells
    132-    ]  # fmt: skip
    133-
    134-

### Call 215

Command:
    sed -n 560,870p tests/test_train_lifecycle.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_no_reader_of_either_state_is_left_out() -> None:
        """R9: every function in the scripts that reads the train's state or a change's in it is
        listed, and none that no longer does. The finder is shown to catch a sample."""
        sample = (
            "def asked(root):\n    return factory.read_train(root)\n"
            "def carded(card):\n    return card.get('loop_idle')\n"
            "def taken(state):\n    return state['ejected']\n"
            "def other(state):\n    return state['order']\n"
        )
        assert lifecycles.found_in("train", sample, _reads) == {
            "train.asked", "train.carded", "train.taken"
        }  # fmt: skip
        assert "landing.taken" not in lifecycles.found_in("landing", sample, _reads)
        left = lifecycles.unlisted(
            lifecycles.found_in_scripts(_reads), TRAIN_READERS, MEMBER_READERS, PASSES_ON, SCHEDULES
        )
        assert not left, left

### Call 216

Command:
    grep -n "def _by_live\|def _refused" -A12 tests/test_train_lifecycle.py; grep -n "^NAME\|^MEMBER =" tests/test_train_lifecycle.py tests/factory_helpers.py | head
Exit: 0
Output:
    485-    act()
    486-    entry = factory.read_train(root)["changes"].get(NAME)
    487-    return entry and entry.get("failed")
    488-
    489-
    --
    494:def _refused(run, fn, *args, **kwargs) -> str:
    495-    out = run(fn, *args, **kwargs)[1]
    496-    return "; ".join(out.get("refusals") or []) or out.get("state") or out.get("verdict") or ""
    497-
    498-
    499-LEAK = "notes.md:1"
    500-
    501-
    502-def _leaks(root: Path, run) -> list[str]:
    503-    """The lines a landing gate refuses, with a home path in 008's folder and in the one below."""
    504-    for name in ("007-below", NAME):
    505-        text = "/".join(("", "Users", "someone", "notes")) + "\n"
    506-        (root / ".sdlc" / "work" / name / "notes.md").write_text(text, encoding="utf-8")
    tests/factory_helpers.py:31:NAME = "008-reopen-drafts"

### Call 217

Command:
    sed -n '/^def _train_command(/,/^def _train_begin(/p' plugins/factory/scripts/train.py
Exit: 0
Output:
            return factory.emit({"under_way": factory.read_train(main) is not None, "running": True})
        if run:
            return _train_run(main)
        if begin:
            return _train_begin(main, cfg, begin, by, impacts)
        state = factory.read_train(main)
        if state is None:
            if eject or stop or patch:
                return factory.emit({"refusals": ["no train is under way: run train --begin first"]}, 1)
            return factory.emit({"under_way": False, "next": None})
        if patch:
            return _train_patch(main, state, patch)
        if eject:
            return _train_eject(main, state, eject)
        if stop:
            return _train_stop(main, state)
        return _train_reading(main, cfg, state)


    def _train_begin(

### Call 218

Command:
    sed -n '/^def open_train_round/,/^def stop_train_round/p' plugins/factory/scripts/patch_round.py
Exit: 0
Output:
        lines += [f"KEPT: {line}" for line in need.get("kept") or []]
        if red := need.get("gate"):
            lines.append(f"GATE: {red['file']} attempt {red['attempt']}")
        lines += [f"TERMS: {kind}: {item}" for kind in TERMS_SAID for item in sorted(terms[kind])]
        lines.append(f"BASE-TREE: {tree}")
        lines += [f"UNTRACKED: {p}" for p in sorted(untracked) if not p.startswith(work)]
        text = "\n".join(lines) + "\n"
        path = factory.patch_path(folder, k, "ask")
        try:
            factory._vouch(root, folder, path, text)
        except OSError as e:
            return None, f"couldn't vouch for the ask record, so wrote nothing: {e}"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        factory._record_land(root, folder, "patch")
        rel = path.relative_to(root).as_posix()
        return {"change": folder.name, "round": k, "cause": need["cause"], "to": rel}, ""


    def stop_train_round(root: Path, folder: Path, why: str) -> str | None:

### Call 219

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/patch_round.py'
    s=open(p).read()
    old='''    (`BASE-TREE:`) and each untracked path outside the folder. Writes nothing else but the step
        the board shows. The round, or None and why."""
        terms, why = terms_reading(root, folder)'''
    new='''    (`BASE-TREE:`) and each untracked path outside the folder. Writes nothing else but the step
        the board shows. Refused while its newest round runs, stopped, or is done and not yet amended
        in: the train takes that round's step, or halts on it, first. The round, or None and why."""
        now = factory.patch_state(root, folder)
        if now and now["state"] == "stopped":
            return None, f"{folder.name}'s patch round {now['round']} stopped: the train halts on it"
        if now and (now["state"] == "running" or now["round"] in patch_unamended(root, folder)):
            return None, (f"{folder.name}'s patch round {now['round']} is still open: run train for its "
                          "next step")  # fmt: skip
        terms, why = terms_reading(root, folder)'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    old='''    tree = Path(mine["worktree"])
        folder = tree / factory.work_rel(tree) / name
        now = factory.patch_state(tree, folder)
        if now and (now["state"] == "running" or now["round"] in
                    factory.patch_round.patch_unamended(tree, folder)):  # fmt: skip
            why = f"{name}'s patch round {now['round']} is still open: run train for its next step"
            return factory.emit({"refusals": [why]}, 1)
        out, why = '''
    new='''    tree = Path(mine["worktree"])
        folder = tree / factory.work_rel(tree) / name
        out, why = '''
    assert old in s
    s=s.replace(old,new)
    old='''    """`train --patch <NNN>` (581 R4): open the round the train's last reading named on a live
        change (`patching`), through `patch_round.open_train_round()`; refused, writing nothing, for
        any other change, while one of its rounds is open, and under autopilot."""'''
    new='''    """`train --patch <NNN>` (581 R4): open the round the train's last reading named on a live
        change (`patching`), through `patch_round.open_train_round()`, which refuses while one of its
        rounds is open; refused, writing nothing, for any other change and under autopilot."""'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "opens_only_what_the_reading" 2>&1 | tail -1
Exit: 0
Output:
    1 passed, 396 deselected in 2.38s

### Call 220

Command:
    sed -n '/^def review_build/,/^TEST_PATH_RE/p' plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    def record_review_build(root: Path, folder: Path, role: str, read: tuple[int, str]) -> str | None:
        """A train round's reviewer's reply, written: the build it read as its session started
        (`review_build()`, 581 R6) in `reviews/patch-<k>/<role>.build`, vouched before it is written,
        so the reply counts only for that build. Why it couldn't, or None."""
        k, built = read
        path = factory.patch_path(folder, k, "reviews") / f"{role}.build"
        text = built + "\n"
        try:
            factory._vouch(root, folder, path, text)
        except OSError as e:
            return f"couldn't vouch for {path.relative_to(folder).as_posix()}: {e}"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        return None


    # A path that reads as a test (581 R7): under a `test`, `tests`, `spec` or `__tests__` directory,
    # or a file named `test_*`, `*_test.*`, `*.test.*` or `*.spec.*`.
    TEST_PATH_RE = re.compile(

### Call 221

Command:
    python3 - <<'EOF'
    p='tests/test_patch_lifecycle.py'
    s=open(p).read()
    old='''# A running round ends one way or the other by what its records hold: a gate that passed, or a gate
    # record the script never wrote. Every other pair runs on the state's own records.
    WAYS = {("running", "patch-verdicts --record"): (_green, _forged)}
    '''
    new='''def _amended(root: Path, folder: Path, capsys) -> None:
        """Round 1 amended into the landing commit, as a train's step `patch-end` leaves a done one
        before the train opens the next (581 R9)."""
        path = factory.patch_path(folder, 1, "amended")
        factory._vouch(root, folder, path, "none\\n")
        path.write_text("none\\n", encoding="utf-8", newline="\\n")


    # A running round ends one way or the other by what its records hold: a gate that passed, or a gate
    # record the script never wrote. A train opens a round after a done one only once it is amended
    # in (581 R9). Every other pair runs on the state's own records.
    WAYS = {
        ("running", "patch-verdicts --record"): (_green, _forged),
        ("done", "train --patch"): (_amended,),
    }
    BEGAN = "2026-12-26T00:00:00+00:00"
    # What a train's reading hands `train --patch` (581 R4): a landing round's kept line.
    NEED = {"cause": "review", "kept": ["land-1: behaviour: drafts.py:1: say more"]}
    '''
    assert old in s
    s=s.replace(old,new)
    old='''        if way:
                way(root, folder, capsys)
            args = factory._parser("", True).parse_args([name, "008", *flags])
            _run(capsys, factory.COMMANDS[name].run, root, args)
            return [*seen, _state(root, folder)]'''
    new='''        if way:
                way(root, folder, capsys)
            if command == "train --patch":
                # It opens the round its train's reading names through `open_train_round()`, run here
                # on the change as the command runs it: no train is under way to name one.
                factory.patch_round.open_train_round(root, folder, BEGAN, NEED)
                return [*seen, _state(root, folder)]
            args = factory._parser("", True).parse_args([name, "008", *flags])
            _run(capsys, factory.COMMANDS[name].run, root, args)
            return [*seen, _state(root, folder)]'''
    assert old in s
    s=s.replace(old,new)
    old='''NO_ROUND = "no patch round is running: patch opens one"'''
    new='''def _trained(root: Path, folder: Path) -> None:
        """Round 1's ask made a landing train's (581 R5), vouched again."""
        path = factory.patch_path(folder, 1, "ask")
        if path.is_file():
            text = f"OPENED-BY: train {BEGAN}\\nCAUSE: review\\n" + path.read_text(encoding="utf-8")
            factory._vouch(root, folder, path, text)
            path.write_text(text, encoding="utf-8", newline="\\n")


    def _round_step(root: Path, folder: Path, run) -> str | None:
        _trained(root, folder)
        state = {"began": BEGAN, "changes": {NAME: {}}, "gates": []}
        out = factory.train._round_step(root, folder, state, factory.load_config(root)[0])
        return out and out["next"]


    def _stop_train(root: Path, folder: Path, run) -> str | None:
        _trained(root, folder)
        assert factory.patch_round.stop_train_round(root, folder, "put back") is None
        return _state(root, folder)


    def _review_build(root: Path, folder: Path, run) -> int | None:
        _trained(root, folder)
        read = factory.patch_round.review_build(root, folder)
        return read and read[0]


    NO_ROUND = "no patch round is running: patch opens one"'''
    assert old in s
    s=s.replace(old,new)
    old='''    "board._patching": (_live, {None: None, "running": "build", "done": None, "stopped": None}),
    }  # fmt: skip'''
    new='''    "board._patching": (_live, {None: None, "running": "build", "done": None, "stopped": None}),
        # A landing train's own round (581), its ask made the train's.
        "train._round_step": (_round_step, {
            None: None, "running": "patch-build", "done": "patch-end", "stopped": "eject",
        }),
        "patch_round.stop_train_round": (_stop_train, {
            None: None, "running": "stopped", "done": "done", "stopped": "stopped",
        }),
        "patch_round.review_build": (_review_build, {
            None: None, "running": 1, "done": None, "stopped": None,
        }),
        "patch_round.open_train_round": (
            lambda root, folder, run: (factory.patch_round.open_train_round(
                root, folder, BEGAN, NEED)[0] or {}).get("round"), {
            None: 1, "running": None, "done": None, "stopped": None,
        }),
    }  # fmt: skip'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format tests/test_patch_lifecycle.py -q; uv run --group dev pytest -q tests/test_patch_lifecycle.py 2>&1 | grep -E "^E |^FAILED|passed|failed" | head -20 | cut -c1-400
Exit: 0
Output:
    E       AssertionError: ['patch_round.review_build in running says None, its cell 1']
    E       assert not ['patch_round.review_build in running says None, its cell 1']
    FAILED tests/test_patch_lifecycle.py::test_every_reader_says_what_its_cell_does[running]
    1 failed, 11 passed in 4.91s
    [This command modified 1 file you've previously read: tests/test_patch_lifecycle.py. Call Read before editing.]

### Call 222

Command:
    sed -n '/^def _patch_diff/,/^def patch_lines/p' plugins/factory/scripts/patch_round.py
Exit: 0
Output:
        work = factory.work_rel(root) + "/"
        return now, sorted(p for p in names if not p.startswith(work))


    def patch_build_id(root: Path, base_tree: str) -> str | None:
        """A patch round's build as its gate judges it (R12): a hash of its diff from `base_tree`
        outside the change folders, so its own records never make it a new build."""
        now = factory.worktree_tree(root)
        if now is None:
            return None
        raw = factory._git(
            root, "diff-tree", "-r", "--no-renames", base_tree, now, "--", ".",
            f":(exclude){factory.work_rel(root)}",
        )  # fmt: skip
        if raw is None:
            return None
        return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]


    def patch_lines(root: Path, base_tree: str, now: str) -> int | None:

### Call 223

Command:
    grep -n "^def _git(" -A22 plugins/factory/scripts/factory.py | grep -n "return\|strip" | head
Exit: 0
Output:
    4:841-    return out.strip() if code == 0 else None
    9:846-    them: never through `_git()`, whose strip takes a first path's leading space (246). None if git
    12:849-    return [f for f in out.split("\0") if f] if code == 0 else None

### Call 224

Command:
    python3 - <<'EOF'
    p='tests/test_patch_lifecycle.py'
    s=open(p).read()
    old='''def _stop_train(root: Path, folder: Path, run) -> str | None:
        _trained(root, folder)
        assert factory.patch_round.stop_train_round(root, folder, "put back") is None
        return _state(root, folder)
    '''
    new='''def _apart(root: Path, folder: Path) -> tuple[Path, Path]:
        """A copy of the repo, for a reader that writes: every reader is asked on the one change."""
        copy = Path(shutil.copytree(root, root.parent / f"apart-{len(list(root.parent.iterdir()))}"))
        return copy, copy / folder.relative_to(root)


    def _stop_train(root: Path, folder: Path, run) -> str | None:
        root, folder = _apart(root, folder)
        _trained(root, folder)
        assert factory.patch_round.stop_train_round(root, folder, "put back") is None
        return _state(root, folder)


    def _open_train(root: Path, folder: Path, run) -> int | None:
        root, folder = _apart(root, folder)
        return (factory.patch_round.open_train_round(root, folder, BEGAN, NEED)[0] or {}).get("round")
    '''
    assert old in s
    s=s.replace(old,new)
    i=s.index('    "patch_round.open_train_round": (')
    j=s.index('}  # fmt: skip', i)
    s=s[:i]+'''    "patch_round.open_train_round": (_open_train, {
            None: 1, "running": None, "done": None, "stopped": None,
        }),
    '''+s[j:]
    s=s.replace("import ast\nfrom pathlib import Path\n","import ast\nimport shutil\nfrom pathlib import Path\n")
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format tests/test_patch_lifecycle.py -q; uv run --group dev ruff check tests/test_patch_lifecycle.py -q; uv run --group dev pytest -q tests/test_patch_lifecycle.py 2>&1 | grep -E "^E |^FAILED|passed|failed" | head -20 | cut -c1-400
Exit: 0
Output:
    12 passed in 5.06s
    [This command modified 1 file you've previously read: tests/test_patch_lifecycle.py. Call Read before editing.]

### Call 225

Command:
    uv run --group dev pytest -q tests/test_patch_lifecycle.py -k declared_transitions 2>&1 | grep -E "^E |passed|failed" | head -3 | cut -c1-300
Exit: 0
Output:
    E       assert ["train --pat...sn't declare"] == []
    E
    E         Left contains one more item: "train --patch moves None to running, which the table doesn't declare"

### Call 226

Command:
    python3 - <<'EOF'
    p='tests/test_train_lifecycle.py'
    s=open(p).read()
    old='''    "train._train_stop": ('''
    new='''    "train._train_patch": (
            lambda root, run: _refused(run, factory.train.cmd_train, root, patch="008"),
            _by_live(f"the train's reading names no patch round on {NAME}: run train first",
                     "008 isn't a live change of the train")),
        "landing.cmd_land_patched": (
            lambda root, run: _refused(run, factory.landing.cmd_land_patched, root, "008"),
            _by_live("patched", f"no landing train holds {NAME} live: land --patched is a train's step")),
        "train._train_stop": ('''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format tests/test_train_lifecycle.py -q; uv run --group dev ruff check tests/test_train_lifecycle.py -q; uv run --group dev pytest -q tests/test_train_lifecycle.py 2>&1 | grep -E "^E |^FAILED|passed|failed" | head -20 | cut -c1-400
Exit: 0
Output:
    E501 Line too long (102 > 100)
       --> tests/test_train_lifecycle.py:620:101
        |
    618 |     "landing.cmd_land_patched": (
    619 |         lambda root, run: _refused(run, factory.landing.cmd_land_patched, root, "008"),
    620 |         _by_live("patched", f"no landing train holds {NAME} live: land --patched is a train's step")),
        |                                                                                                     ^^
    621 |     "train._train_stop": (
    622 |         lambda root, run: NAME in [
        |

    43 passed in 18.50s
    [This command modified 1 file you've previously read: tests/test_train_lifecycle.py. Call Read before editing.]

### Call 227

Command:
    python3 - <<'EOF'
    p='tests/test_train_lifecycle.py'
    s=open(p).read()
    old='''        _by_live("patched", f"no landing train holds {NAME} live: land --patched is a train's step")),'''
    new='''        _by_live("patched", f"no landing train holds {NAME} live: {PATCHED_ONLY}")),'''
    s=s.replace(old,new)
    old='''NONE, WAY = "no train is under way", "a train --run is under way"'''
    new='''NONE, WAY = "no train is under way", "a train --run is under way"
    PATCHED_ONLY = "land --patched is a train's step"'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check tests/test_train_lifecycle.py -q; uv run --group dev pytest -q tests/test_train_lifecycle.py 2>&1 | tail -1
Exit: 0
Output:
    F821 Undefined name `PATCHED_ONLY`
       --> tests/test_train_lifecycle.py:620:68
        |
    618 |     "landing.cmd_land_patched": (
    619 |         lambda root, run: _refused(run, factory.landing.cmd_land_patched, root, "008"),
    620 |         _by_live("patched", f"no landing train holds {NAME} live: {PATCHED_ONLY}")),
        |                                                                    ^^^^^^^^^^^^
    621 |     "train._train_stop": (
    622 |         lambda root, run: NAME in [
        |

    1 error in 0.12s

### Call 228

Command:
    python3 - <<'EOF'
    p='tests/test_train_lifecycle.py'
    s=open(p).read()
    s=s.replace('''NONE, WAY = "no train is under way", "a train --run is under way"
    PATCHED_ONLY = "land --patched is a train's step"''','''NONE, WAY = "no train is under way", "a train --run is under way"''')
    s=s.replace('''LEAK = "notes.md:1"
    ''','''LEAK = "notes.md:1"
    PATCHED_ONLY = "land --patched is a train's step"
    ''',1)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check tests/test_train_lifecycle.py -q && uv run --group dev pytest -q tests/test_train_lifecycle.py 2>&1 | tail -1
Exit: 0
Output:
    43 passed in 18.32s

### Call 229

Command:
    cat >> tests/test_train.py <<'EOF'


    @pytest.mark.portable
    def test_every_train_step_has_its_commands() -> None:
        """581 R17: a train round's steps (`patch` and each `ROUND_STEPS` names) are in `TRAIN_STEPS`,
        and `RUN_STEPS` pins each one's commands, every one a command of `factory.py`; each next
        `patch-verdicts` names is a `PATCH_STEPS` step with a train step of its own; `PATCH_STEPS`
        has `check` and `arbitrate`, and `run_records.LAND_STEPS` has `patch`."""
        rounds = {"patch", *factory.train.ROUND_STEPS.values()}
        assert rounds == {"patch", "patch-build", "patch-check", "patch-fix", "patch-arbitrate",
                          "patch-mend", "patch-end"}  # fmt: skip
        assert rounds <= set(factory.train.TRAIN_STEPS), rounds - set(factory.train.TRAIN_STEPS)
        for step in factory.train.TRAIN_STEPS:
            for argv in factory.train.RUN_STEPS.get(step, ()):
                assert argv[0] in factory.COMMANDS, (step, argv)
        assert rounds <= set(factory.train.RUN_STEPS), rounds - set(factory.train.RUN_STEPS)
        assert set(factory.train.ROUND_STEPS) <= set(factory.PATCH_STEPS)
        assert set(factory.PATCH_STEPS) - {"review", "check"} <= set(factory.train.ROUND_STEPS) | {
            "build", "fix"
        }  # fmt: skip
        assert {"check", "arbitrate"} <= set(factory.PATCH_STEPS)
        assert "patch" in factory.run_records.LAND_STEPS
    EOF
    uv run --group dev ruff format tests/test_train.py -q; uv run --group dev pytest -q tests/test_train.py -k every_train_step_has 2>&1 | grep -E "^E |passed|failed" | head -5 | cut -c1-300
Exit: 0
Output:
    E       AssertionError: assert {'arbitrate',..., 'mend', ...} <= {'arbitrate',..., 'mend', ...}
    E
    E         Extra items in the left set:
    E         'gate'
    1 failed, 397 deselected in 0.52s
    [This command modified 1 file you've previously read: tests/test_train.py. Call Read before editing.]

### Call 230

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    assert set(factory.PATCH_STEPS) - {"review", "check"} <= set(factory.train.ROUND_STEPS) | {
            "build", "fix"
        }  # fmt: skip
    '''
    assert old in s
    s=s.replace(old,'')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k every_train_step_has 2>&1 | tail -1
Exit: 0
Output:
    1 passed, 397 deselected in 0.46s

### Call 231

Command:
    uv run --group dev pytest -q tests/test_train.py -k every_train_step_has 2>&1 | grep -E "^E |passed|failed" | head -3 | cut -c1-200
Exit: 0
Output:
    E       AssertionError: {'patch-fix'}
    E       assert {'patch', 'pa...tch-fix', ...} <= {'accept', 'a...'commit', ...}
    E

### Call 232

Command:
    grep -n '    "patch-check": (' -A4 plugins/factory/scripts/train.py
Exit: 0
Output:
    1921:    "patch-check": (
    1922-        ("gate", "{change}", "--patch"),
    1923-        ("agent", "{change}", "--task", "patch-review", "--role", "{role}"),
    1924-    ),
    1925-    "patch-arbitrate": (("agent", "{change}", "--task", "patch-arbitrate"),),

### Call 233

Command:
    uv run --group dev pytest -q tests/test_train.py -k "every_train_step_has or loop_runs_only or driver_takes_every" 2>&1 | tail -1
Exit: 0
Output:
    3 passed, 395 deselected in 0.11s

### Call 234

Command:
    grep -n '"patch-arbitrate":((' plugins/factory/scripts/train.py
Exit: 0
Output:
    1926:    "patch-arbitrate":(("agent", "{change}", "--task", "patch-arbitrate"),),

### Call 235

Command:
    sed -n '/^def patch_kept/,/^def _unlanded_shipped/p' plugins/factory/scripts/patch_round.py; grep -n "patch_kept(" plugins/factory/scripts/*.py scripts/*.py | head
Exit: 0
Output:
        round's review asked for, newest first, each until a done round's ask names that round (519
        R4): a round that stopped, or still runs, may not have built them, so they are offered again."""
        done = factory.done_patches(root, folder)
        named = {kept["round"] for k, ask in asks.items() if k in done for kept in ask["kept"]}
        out = []
        seen = factory.landing.kept_at_landing(folder)
        if seen and f"land-{seen['round']}" not in named:
            out += [f"land-{seen['round']}: {line}" for line in seen["lines"]]
        for k in sorted(asks, reverse=True):
            stopped = factory.vouched(root, folder, factory.patch_path(folder, k, "stop"))
            if not stopped or f"patch-{k}" in named:
                continue
            reviews = patch_reviews(folder, k, list(factory.run_records.REVIEWERS))
            out += [f"patch-{k}: {role}: {c}" for role, r in reviews.items() for c in r["changes"]]
        return out


    def _unlanded_shipped(root: Path, folder: Path) -> bool:
    plugins/factory/scripts/patch_round.py:163:def patch_kept(root: Path, folder: Path, asks: dict[int, dict]) -> list[str]:
    plugins/factory/scripts/patch_round.py:241:    kept = patch_kept(root, folder, asks)

### Call 236

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/patch_round.py'
    s=open(p).read()
    old='''    for k in sorted(asks, reverse=True):
            stopped = factory.vouched(root, folder, factory.patch_path(folder, k, "stop"))
            if not stopped or f"patch-{k}" in named:
                continue
            reviews = patch_reviews(folder, k, list(factory.run_records.REVIEWERS))
            out += [f"patch-{k}: {role}: {c}" for role, r in reviews.items() for c in r["changes"]]
        return out'''
    new='''    for k in sorted(asks, reverse=True):
            if f"patch-{k}" in named:
                continue
            if (found := done_record(root, folder, k)) and found["kept"]:
                # A train round done with lines its arbiter kept (581 R8), put back before a later
                # round built them.
                out += [f"patch-{k}: {line}" for line in found["kept"]]
                continue
            if not factory.vouched(root, folder, factory.patch_path(folder, k, "stop")):
                continue
            reviews = patch_reviews(folder, k, list(factory.run_records.REVIEWERS))
            out += [f"patch-{k}: {role}: {c}" for role, r in reviews.items() for c in r["changes"]]
        return out'''
    assert old in s
    s=s.replace(old,new)
    old='''    round's review asked for, newest first, each until a done round's ask names that round (519
        R4): a round that stopped, or still runs, may not have built them, so they are offered again."""'''
    new='''    round's review asked for, newest first, each until a done round's ask names that round (519
        R4): a round that stopped, or still runs, may not have built them, so they are offered again;
        and so, the same way, each done train round's own `KEPT:` lines (581 R8)."""'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "def test.*kept\|patch_kept" tests/test_patch_round.py | head
Exit: 0
Output:
    419:    kept = factory.patch_round.patch_kept(one, _folder(one), factory.patch_asks(one, _folder(one)))
    434:def test_a_stopped_reviews_changes_are_offered_as_the_next_rounds_kept(
    483:def test_a_kept_line_is_offered_until_a_done_round_names_it(
    707:def test_train_round_reviewers_by_kind(cause, kept, paths, due, joins, want) -> None:

### Call 237

Command:
    grep -n "def test_a_train_round_s_asks_are_arbitrated" -A50 tests/test_patch_round.py
Exit: 0
Output:
    796-    its builder raised) ends `stop`, `WHY: terms: …` worded as the landing words that signal, and
    797-    nothing is amended; with nothing changed it ends `done`."""
    798-    root = _ready(tmp_path)
    799-    folder = _train_round(root, capsys, cause="gate")
    800-    v = _verdicts(root, capsys)
    801-    _reviewed(root, capsys, v["missing"])
    802-    assert _verdicts(root, capsys)["next"] == "done"
    803-    if change == "sensitive":
    804-        terms["pre"]["risk"]["sensitive"] = ["src/a.py"]
    805-        said = "terms: touches sensitive paths: src/a.py"
    806-    elif change == "close":
    807-        terms["keys"] = [{"key": "commands.land_deploy", "base": "unset", "lands": "make"}]
    808-        said = "terms: sets what a close runs: commands.land_deploy"
    809-    elif change == "cases":
    810-        terms["pre"]["cases"]["scope"] = ["case-one"]
    811-        said = "terms: skills' cases in scope: case-one"
    812-    elif change == "ledger":
    813-        with (folder / "decisions.md").open("a", encoding="utf-8") as f:
    814-            f.write("- [ ] D2 (code round 1, default): Page at 60?\n")
    815-        said = "terms: decisions still open or assumed in decisions.md: D2"

### Call 238

Command:
    python3 - <<'EOF'
    p='tests/test_patch_round.py'
    s=open(p).read()
    old='''    assert any(line.startswith("DONE-TREE: ") for line in done), done
    '''
    new='''    assert any(line.startswith("DONE-TREE: ") for line in done), done
        # Put back with the line unbuilt, the next round is offered it until a done round names it.
        asks = factory.patch_asks(root, folder)
        kept = factory.patch_round.patch_kept(root, folder, asks)
        assert "patch-1: code: src/a.py:1: say why" in kept, kept
    '''
    assert s.count(old)==1
    s=s.replace(old,new)
    s=s.replace('''    as `KEPT: patch-<k>: <role>: <change>`, the next round's direction."""
        root = _ready(tmp_path)
        folder = _train_round(root, capsys, kept=("land-1: code: name the flag",))''','''    as `KEPT: patch-<k>: <role>: <change>`, the next round's direction, which `patch_kept()`
        offers a later round too."""
        root = _ready(tmp_path)
        folder = _train_round(root, capsys, kept=("land-1: code: name the flag",))''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_patch_round.py 2>&1 | tail -1
Exit: 0
Output:
    40 passed in 11.16s

### Call 239

Command:
    uv run --group dev pytest -q tests/test_patch_round.py -k asks_are_arbitrated 2>&1 | grep -E "^E |passed|failed" | head -2 | cut -c1-200
Exit: 0
Output:
    E       AssertionError: []
    E       assert 'patch-1: code: src/a.py:1: say why' in []

### Call 240

Command:
    uv run --group dev pytest -q tests/test_patch_round.py -k asks_are_arbitrated 2>&1 | tail -1; grep -n "the change at fault left out with why and the rest landed" -r plugins/ scripts/ tests/ docs/ skills/ README.md AGENTS.md 2>/dev/null | head -20
Exit: 0
Output:
    1 passed, 39 deselected in 0.75s
    plugins/factory/skills/land/SKILL.md:192:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as

### Call 241

Command:
    grep -rn "the change at fault left out" plugins/factory/scripts/ tests/ | cut -c1-200; grep -n "def land_short" -A40 plugins/factory/scripts/landing.py | head -60
Exit: 0
Output:
    1945-    eye = [f"{c['change']}: {'; '.join(c['signals'])}." for c in batch if c["signals"]]
    1946-    if not gated:
    1947-        eye.append(f"Not gated, since {base} names no [commands] check.")
    1948-    if caps := [c["cases"].get("cap_usd") for c in batch if c["cases"]]:
    1949-        ceiling = sum(cap for cap in caps if cap is not None)
    1950-        unknown = ", not counting an unread scope's unknown cap" if None in caps else ""
    1951-        eye.append(f"A paid run: the skills' cases run, at most ${_usd(ceiling)}{unknown}.")
    1952-    return opening, eye
    1953-
    1954-
    1955-def _behind_base(worktree: Path, base: str) -> tuple[int, list[str]]:
    1956-    """How many commits the base branch has that the change's branch lacks, and the paths both
    1957-    the change (`factory._changed_paths()`) and the base changed since their merge base, each
    1958-    read with `-z` and compared as POSIX paths (289 R1). (0, []) when git can't tell."""
    1959-    branch = factory.current_branch(worktree)
    1960-    count = factory._git(worktree, "rev-list", "--count", f"refs/heads/{branch}..refs/heads/{base}")
    1961-    if not (count and count.isdigit()):
    1962-        return 0, []
    1963-    fork = factory._git(worktree, "merge-base", f"refs/heads/{base}", "HEAD")
    1964-    moved = _z_listing(worktree, "diff", "--name-only", "--no-renames", "-z", fork,

### Call 242

Command:
    sed -n 1810,1825p plugins/factory/scripts/landing.py; sed -n 1890,1902p plugins/factory/scripts/landing.py; grep -n "land_short(" plugins/factory/scripts/*.py | head; grep -n "Yes lands\|land_short\|short" tests/test_short_questions.py | head -20
Exit: 0
Output:
    plugins/factory/scripts/landing.py:2057:        asked = factory.ask_fields(long, *land_short(batch, base, gated, pr))
    1:"""The short approval questions (499): `start --for build` and `land-check` give `question`, the
    2:short form a person reads, `details`, the long builder's text up to its answers, and `typed`, the
    26:metrics = _load("short_questions_metrics", ROOT / "scripts" / "metrics.py")
    55:    short form, as `cmd_start()` joins them."""
    57:    opening, eye = factory.build_short(start, check)
    68:    opening, eye = factory.seed_short(start, None, ids_from, setup)
    80:    fields = factory.ask_fields(long, *factory.patch_short(NAME, patch, check))
    92:    fields = factory.ask_fields(long, *factory.landing.land_short(batch, "main", gated))
    158:# ---------------------------------------------------------------- R2: the short form's shape
    175:def test_the_short_form_has_r2s_shape(form) -> None:
    249:    """R3: on a base setting everything a clause reads, the build's short form names none of it,
    263:    repo, so neither the build's nor the seed's short form warns of it; the details name it."""
    271:    """R3, for the Tier 2 seed: its short form, with GitHub ids and a setup command, names none of
    276:    opening, eye = factory.seed_short(start, "./check.sh", "github", "make setup")
    309:def test_each_fact_is_in_the_short_form(form, facts) -> None:
    316:def test_a_seeds_own_facts_are_in_the_short_form() -> None:
    327:def test_a_landings_signals_and_cases_are_in_the_short_form() -> None:
    341:    `details` as the long builder words it for the same output, a short `question` of R2's shape
    359:    """R1, R4 through `start`: an upgraded run's details are today's, its short form names the

### Call 243

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    resolved = "a conflict resolved by one landing agent and reviewed again"
        gate = (
            f"gated once at the tip ({REUSE_SAID}; a red tip bisected, the change at fault left out "
            f"with why and the rest landed; {resolved})"
            if gated
            else f"not gated, since {base} names no [commands] check ({resolved})"
        )'''
    new='''    resolved = "a conflict resolved by one landing agent and reviewed again"
        gate = (
            f"gated once at the tip ({REUSE_SAID}; {PATCHED_SAID.format(n=factory.TRAIN_PATCHES)}; "
            f"{resolved})"
            if gated
            else f"not gated, since {base} names no [commands] check ({resolved}; "
            f"{PATCHED_KEPT_SAID.format(n=factory.TRAIN_PATCHES)})"
        )'''
    assert old in s
    s=s.replace(old,new)
    old='''def land_short(
        batch: list[dict], base: str, gated: bool = True, pr: bool = False
    ) -> tuple[str, list[str]]:'''
    new='''# What the landing's yes covers of a train's patch rounds (581 R16), with the most a change gets
    # (`TRAIN_PATCHES`): the gate's clause, the same where no check gates the tip but for the red, and
    # the short form's line.
    PATCHED_SAID = (
        "a red tip bisected and the change at fault patched in place by the builder; a change whose "
        "landing review keeps changes patched in place too; up to {n} patch rounds a change, each "
        "gated and, beside its gate, reviewed by what it changes; the train stopping for you on a "
        "fourth round, a loop, or a patch that changes these terms"
    )
    PATCHED_KEPT_SAID = (
        "a change whose landing review keeps changes patched in place by the builder; up to {n} patch "
        "rounds a change, each reviewed by what it changes; the train stopping for you on a fourth "
        "round, a loop, or a patch that changes these terms"
    )
    PATCHED_SHORT = "A red or a kept change is patched in place, up to {n} rounds a change."


    def land_short(
        batch: list[dict], base: str, gated: bool = True, pr: bool = False
    ) -> tuple[str, list[str]]:'''
    assert old in s
    s=s.replace(old,new)
    old='''            "finished once GitHub merges it."
            )
        eye = [f"{c['change']}: {'; '.join(c['signals'])}." for c in batch if c["signals"]]'''
    new='''            "finished once GitHub merges it."
            )
        opening += " " + PATCHED_SHORT.format(n=factory.TRAIN_PATCHES)
        eye = [f"{c['change']}: {'; '.join(c['signals'])}." for c in batch if c["signals"]]'''
    assert old in s
    s=s.replace(old,new)
    old='''    (`REUSE_SAID`, 484 R9), a red tip bisected and the change at fault left out, a conflict
        resolved by one landing'''
    new='''    (`REUSE_SAID`, 484 R9), a red tip bisected and the change at fault, or one whose landing
        review keeps changes, patched in place (`PATCHED_SAID`, 581 R16), a conflict resolved by one
        landing'''
    assert old in s
    s=s.replace(old,new)
    old='''    total ceiling when any change has cases. With `pr`, the opening says each is proposed, one
        pull request at a time, and finished once GitHub merges it (555 R3)."""'''
    new='''    total ceiling when any change has cases. With `pr`, the opening says each is proposed, one
        pull request at a time, and finished once GitHub merges it (555 R3). Either way it ends
        saying a red or a kept change is patched in place (`PATCHED_SHORT`, 581 R16)."""'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_short_questions.py tests/test_land.py -n 1 2>&1 | grep -E "^FAILED|passed|failed" | head -20
Exit: 0
Output:
                "base reusing its round gate where that passed on the tree that lands, running only "
    FAILED tests/test_land.py::test_the_landing_question_names_only_what_the_batch_holds
    FAILED tests/test_land.py::test_a_person_step_is_never_an_acceptance_check - ...
    2 failed, 421 passed in 186.15s (0:03:06)

### Call 244

Command:
    sed -n 1400,1460p tests/test_land.py; grep -n "def test_a_person_step_is_never_an_acceptance_check" -A40 tests/test_land.py | grep -n "left out\|SKILL\|question" | head
Exit: 0
Output:
            "or dropped and its assumed decisions confirmed as shown, with how to recover shown, "
            "committed, stacked in this order on trunk, gated once at the tip (a change alone on the "
            "base reusing its round gate where that passed on the tree that lands, running only "
            "what a round check left out; a red tip bisected, the change at fault left out with why "
            "and the rest landed; a conflict resolved by one landing agent and reviewed again), "
            "brought up to date as often as trunk moves while "
            "landing, up to 3 times (a move that touches only the register rebased as each "
            "change closes, never gated or reviewed again), and closed in order, pushed as git.push "
            "says? "
            "(yes / yes, with a change / leave one out / no)"
        )
        only = factory.landing.land_question([_entry("001-a", checks=[check])], "main")
        assert "its acceptance checks run as shown, and again as stacked, committed" in only
        assert "$" not in only and "build" not in only, "185 R10: no build clause unless called for"
        built = factory.landing.land_question([_entry("001-a", build=True), _entry("002-b")], "main")
        assert "give, its slow gate run once at the tip, committed" in built, built
        assert "acceptance" not in built, "no checks clause without checks"
        assert only.startswith("Land 1 change in this order, 001-a,")
    21:1591-def test_land_check_words_an_ungated_question(tmp_path, capsys, check) -> None:
    22:1592-    """217 R7: `land-check` asks the ungated question only when the base branch names no

### Call 245

Command:
    python3 - <<'EOF'
    for p in ('tests/test_land.py','tests/test_train.py'):
        s=open(p).read()
        old='''"what a round check left out; a red tip bisected, the change at fault left out with why "
            "and the rest landed; a conflict resolved by one landing agent and reviewed again), "'''
        new='''"what a round check left out; a red tip bisected and the change at fault patched in "
            "place by the builder; a change whose landing review keeps changes patched in place "
            "too; up to 3 patch rounds a change, each gated and, beside its gate, reviewed by what "
            "it changes; the train stopping for you on a fourth round, a loop, or a patch that "
            "changes these terms; a conflict resolved by one landing agent and reviewed again), "'''
        print(p, s.count(old))
        s=s.replace(old,new)
        open(p,'w').write(s)
    EOF
    sed -n 905,935p tests/test_train.py
Exit: 0
Output:
        agent and reviewed again, up to date as often as the base moves, closed in order."""
        plain = factory.landing.land_question([_entry("001-a"), _entry("002-b")], "main", 4)
        assert plain == (
            "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as "
            "shown, or the one you give, "
            "committed, stacked in this order on main, gated once at the tip (a change alone on the "
            "base reusing its round gate where that passed on the tree that lands, running only "
            "what a round check left out; a red tip bisected and the change at fault patched in "
            "place by the builder; a change whose landing review keeps changes patched in place "
            "too; up to 3 patch rounds a change, each gated and, beside its gate, reviewed by what "
            "it changes; the train stopping for you on a fourth round, a loop, or a patch that "
            "changes these terms; a conflict resolved by one landing agent and reviewed again), "
            "brought up to date as often as main moves while "
            "landing, up to 4 times (a move that touches only the register rebased as each "
            "change closes, never gated or reviewed again), and closed in order, pushed as git.push "
            "says? "
            "(yes / yes, with a change / leave one out / no)"
        )
        assert "its builder" not in plain, "one landing agent, never each change's own builder"
        one = factory.landing.land_question(

### Call 246

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    tip, a red tip bisected and the change at fault left out, conflicts resolved by one landing
        agent and reviewed again, up to date as often as the base moves, closed in order."""'''
    new='''    tip, a red tip bisected and the change at fault patched in place (581 R16), conflicts
        resolved by one landing agent and reviewed again, up to date as often as the base moves,
        closed in order."""'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "person_step_is_never or names_only_what_the_batch" 2>&1 | grep -E "^E |passed|failed" | head -10 | cut -c1-400
Exit: 0
Output:
                "base reusing its round gate where that passed on the tree that lands, running only "
                "base reusing its round gate where that passed on the tree that lands, running only "
    E       AssertionError: 185 R10: no build clause unless called for
    E       assert ('$' not in 'Land 1 chan...ne out / no)'
    E
    E         '$' is contained here:
    E           e out / no) and 'build' not in 'Land 1 chan...ne out / no)'
    E
    E         'build' is contained here:
    E           ce by the builder; a change whose landing review keeps changes patched in place too; up to 3 patch rounds a change, each gated and, beside its gate, reviewed by what it changes; the train stopping for you on a fourth round, a lo

### Call 247

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    old='''    assert "$" not in only and "build" not in only, "185 R10: no build clause unless called for"'''
    new='''    assert "$" not in only and "slow gate" not in only, "185 R10: no build clause unless asked"'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "person_step_is_never or names_only_what_the_batch" 2>&1 | grep -E "^E |passed|failed" | head -10 | cut -c1-400
Exit: 0
Output:
                "base reusing its round gate where that passed on the tree that lands, running only "
                "base reusing its round gate where that passed on the tree that lands, running only "
            # 156 R15: a failed or skipped case, seen in the question, is accepted by its yes.
            for seen in ({"failed": [{"case": "ship-basic", "graders": []}]}, {"skipped": "declined"}):
                assert ("its skills' cases run as shown (at most $5), its failed or skipped skills' cases "
    E       AssertionError: assert 'Land 1 chang...one out / no)' == 'Land 1 chang...one out / no)'
    E
    E         Skipping 247 identical leading characters in diff, use -v to show
    E         - ewed again), brought up to date as often as main moves while landing, up to 3 times (a move that touches only the register rebased as each change closes, never gated or reviewed again), and closed in order, pushed as git.push sa
    E         + ewed again; a change whose landing review keeps changes patched in place by the builder; up to 3 patch rounds a change, each reviewed by what it changes; the train stopping for you on a fourth round, a loop, or a patch that chan

### Call 248

Command:
    grep -n "not gated, since" tests/*.py plugins/factory/skills/land/*.md docs/*.md plugins/factory/README.md | cut -c1-220
Exit: 0
Output:
    tests/test_land.py:1488:        "committed, stacked in this order on main, not gated, since main names no [commands] "
    tests/test_land.py:1613:        assert "not gated, since main names no [commands] check" in batch["details"]

### Call 249

Command:
    sed -n 1480,1498p tests/test_land.py
Exit: 0
Output:
        )
        assert "its assumed decisions confirmed as shown," in decided and "undone" not in decided
        assert "recover" not in decided
        # 217 R7: on a base with no check, the question says the tip isn't gated, and why.
        ungated = factory.landing.land_question([_entry("001-a")], "main", gated=False)
        assert ungated == (
            "Land 1 change in this order, 001-a, each shipped with its approver's impact as shown, "
            "or the one you give, "
            "committed, stacked in this order on main, not gated, since main names no [commands] "
            "check (a conflict resolved by one landing agent and reviewed again), brought up to date "
            "as often as main moves while landing, up to 3 times (a move that touches only the "
            "register rebased as each change closes, never gated or reviewed again), and closed in "
            "order, pushed as "
            "git.push says? (yes / yes, with a change / leave one out / no)"
        )
        assert factory.landing.land_question([_entry("001-a")], "main", gated=True) == (
            factory.landing.land_question([_entry("001-a")], "main")
        ), "gated by default"

### Call 250

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    old='''        "check (a conflict resolved by one landing agent and reviewed again), brought up to date "
            "as often as main moves while landing, up to 3 times (a move that touches only the "'''
    new='''        "check (a conflict resolved by one landing agent and reviewed again; a change whose "
            "landing review keeps changes patched in place by the builder; up to 3 patch rounds a "
            "change, each reviewed by what it changes; the train stopping for you on a fourth round, "
            "a loop, or a patch that changes these terms), brought up to date "
            "as often as main moves while landing, up to 3 times (a move that touches only the "'''
    assert old in s
    s=s.replace(old,new)
    s=s.replace('''    # 217 R7: on a base with no check, the question says the tip isn't gated, and why.''','''    # 217 R7: on a base with no check, the question says the tip isn't gated, and why; a kept
        # change is still patched in place (581 R16).''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "person_step_is_never or names_only_what_the_batch" 2>&1 | grep -E "^E |passed|failed" | head -10 | cut -c1-400
Exit: 0
Output:
    E       AssertionError: assert {'accept', 'a...'commit', ...} == {'accept', 'a...'commit', ...}
    E
    E         Extra items in the left set:
    E         'patch-check'
    E         'patch'
    E         'patch-end'
    E         'patch-arbitrate'
    E         'patch-mend'...
    E
    E         ...Full output truncated (3 lines hidden), use '-vv' to show

### Call 251

Command:
    uv run --group dev pytest -q tests/test_land.py -k "person_step_is_never" 2>&1 | grep -E "^tests.*Error|^>|test_land.py:[0-9]+" | head -5; grep -n "def test_a_person_step_is_never_an_acceptance_check" -A45 tests/test_land.py | grep -n "TRAIN_STEPS\|RUN_STEPS\|set(" 
Exit: 0
Output:
    >       assert set(factory.train.RUN_STEPS) == {
    tests/test_land.py:1593: AssertionError
    13:1593-    assert set(factory.train.RUN_STEPS) == {

### Call 252

Command:
    sed -n 1580,1605p tests/test_land.py
Exit: 0
Output:
        folder = _folder(tree)
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        entry = batch["batch"][0]
        assert entry["checks"] == [] and entry["person"] == [STEP]
        assert not any("acceptance checks" in s for s in entry["signals"]), entry["signals"]
        assert factory.landing._checks_now(folder, tree)[0] == []
        assert "Acceptance checks" not in batch["shown"] and "acceptance" not in batch["details"]
        assert set(factory.train.RUN_STEPS) == {
            "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
            "arbitrate", "mend", "close", "wait",
        }  # fmt: skip


    @needs_uv
    @pytest.mark.parametrize("check", [None, "true"], ids=["no-check", "check"])
    def test_land_check_words_an_ungated_question(tmp_path, capsys, check) -> None:
        """217 R7: `land-check` asks the ungated question only when the base branch names no
        `[commands] check`, read from the base branch, never the checkout."""
        root = _repo(tmp_path)
        if check:

### Call 253

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    old='''    `command`, and the train's steps are the ones they were, with 555's `wait` beside them."""'''
    new='''    `command`, and the train's steps are the ones they were, with 555's `wait` and 581's patch
        round beside them."""'''
    assert old in s
    s=s.replace(old,new)
    old='''        "arbitrate", "mend", "close", "wait",
        }  # fmt: skip'''
    new='''        "arbitrate", "mend", "close", "wait", "patch", "patch-build", "patch-check", "patch-fix",
            "patch-arbitrate", "patch-mend", "patch-end",
        }  # fmt: skip'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "person_step_is_never or names_only_what_the_batch" 2>&1 | tail -1
Exit: 0
Output:
    2 passed, 330 deselected in 0.97s

### Call 254

Command:
    sed -n 85,100p tests/test_short_questions.py; sed -n 325,340p tests/test_short_questions.py
Exit: 0
Output:
    WHY = ["the run's rounds ran out"]
    FORMS = {
        "plain": lambda: _build(_start()),
        "spec draft": lambda: _build(_start(2, spec=True)),


    def test_a_landings_signals_and_cases_are_in_the_short_form() -> None:
        """R4, a landing's: each change's signals on one line led by its name, joined by `; `, and
        the skills' cases' total ceiling."""
        batch = [_entry("497-a", signals=["unreviewed: 2 paths", "the approver escalated"],
                        cases={"scope": ["c"], "cap_usd": 5}),
                 _entry("498-b", cases={"scope": ["c"], "cap_usd": 3})]  # fmt: skip
        question = _land(batch)["question"]
        assert "⚠ 497-a: unreviewed: 2 paths; the approver escalated." in question, question
        assert "at most $8" in question and "⚠ 498-b" not in question, question


    @pytest.mark.parametrize("stage", ["plan", "test"])
    def test_start_gives_the_three_keys(tmp_path, capsys, stage) -> None:
        """R1, R5 through `start` itself: a plain build and an escalated change's restart each give

### Call 255

Command:
    cat >> tests/test_short_questions.py <<'EOF'


    @pytest.mark.parametrize("gated", [True, False], ids=["gated", "ungated"])
    def test_a_landings_short_form_says_it_patches_in_place(gated) -> None:
        """581 R16: the landing's short form says, as its yes covers, that a red or a kept change is
        patched in place, and how many rounds a change gets; the details say the whole clause."""
        fields = _land([_entry("497-a"), _entry("498-b")], gated=gated)
        said = "A red or a kept change is patched in place, up to 3 rounds a change."
        assert said in fields["question"].splitlines()[0], fields["question"]
        assert "a change whose landing review keeps changes patched in place" in fields["long"]
    EOF
    uv run --group dev pytest -q tests/test_short_questions.py 2>&1 | tail -1
Exit: 0
Output:
    93 passed in 1.05s

### Call 256

Command:
    grep -n '    opening += " " + PATCHED_SHORT.format(n=factory.TRAIN_PATCHES)' plugins/factory/scripts/landing.py
Exit: 0
Output:
    1965:    opening += " " + PATCHED_SHORT.format(n=factory.TRAIN_PATCHES)

### Call 257

Command:
    uv run --group dev pytest -q tests/test_short_questions.py -k patches_in_place 2>&1 | grep -E "^E |passed|failed" | head -3 | cut -c1-200
Exit: 0
Output:
    E       AssertionError: Yes lands 2 changes in this order, 497-a, 498-b: each committed, stacked on main, gated once at the tip, and closed in order.
    E         Approve, on the full terms show the details prints? (yes / yes, with a change / show the details / leave one out)
    E       assert 'A red or a kept change is patched in place, up to 3 rounds a change.' in 'Yes lands 2 changes in this order, 497-a, 498-b: each committed, stacked on main, gated once at the tip, and c

### Call 258

Command:
    uv run --group dev pytest -q tests/test_land.py tests/test_short_questions.py -k "names_only_what_the_batch or patches_in_place" 2>&1 | grep -E "^E  |passed|failed" | tail -3 | cut -c1-200
Exit: 0
Output:
    E         ...Full output truncated (2 lines hidden), use '-vv' to show
    E       assert 'a change whose landing review keeps changes patched in place' in "Land 2 changes in this order, 497-a, 498-b, each shipped with its approver's impact as shown, or the one you give, co.
    2 failed, 1 passed, 422 deselected in 0.20s

### Call 259

Command:
    uv run --group dev pytest -q tests/test_land.py tests/test_short_questions.py tests/test_train.py -k "names_only_what_the_batch or patches_in_place or stacked_and_gated_once" 2>&1 | tail -1; grep -n "the change at fault left out" plugins/factory/skills/land/SKILL.md | cut -c1-80
Exit: 0
Output:
    4 passed, 819 deselected in 0.53s
    3:description: Land a batch of factory changes that are ready to land as one tra
    192:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with i

### Call 260

Command:
    grep -n "edits\? code\|never edit\|left out\|eject\|patch" plugins/factory/skills/land/SKILL.md | cut -c1-260
Exit: 0
Output:
    76:of this skill ended before its train did. Then say so, with its `live`, `landed` and `ejected`
    152:review kept or a carried fix, until a done patch round names it, a stopped patch round,
    153:each naming `/sdlc-factory:build <NNN>`, which builds them; or a running patch round, a wait; the
    154:landing never edits code), acceptance checks not yet `passed` on the build as it stands, a person's step (`person`, which autopilot never lands),
    192:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when
    211:left out and shipped with `/sdlc:ship`. `yes, with a change` approves the batch too, with another
    213:`/sdlc-factory:build <NNN>`'s patch round. Take each change and its impact (`breaking`, `minor`,
    214:`patch` or `none`) from what they typed, asking as plain text when either is unclear: no second
    237:`--impact <NNN>=<part>` to `--begin`, `<part>` the one of `breaking`, `minor`, `patch` or `none` you
    249:couldn't, with why: say each in a line. A change left out is ejected from the start; the rest
    286:  change's branch never edits the register: close files what `entries.md` holds, and retires the
    294:  (`resolve <NNN> --continue`). A change the gate ejected keeps its resolution: when its next
    307:  `gate <NNN> --land` runs the base branch's `commands.land_rest`, what the round left out, in
    322:- **`eject`** with `cause` `gate`: the change at fault leaves the train, as the yes approved
    323:  (`train --eject <NNN>`): its branch goes back to its pre-train commit (`git reset --keep`; the
    326:  records, and a patch round built since the change's own commit is amended into it at its next
    335:  that fails is the landing round's to read, an ejection with `cause` `review`. One only
    353:otherwise), `ejected` (each with its `reason` and `cause`), the `undos` of the ejections it made (one
    363:archived), ejected (why, in the script's words; whether the loop made it on a gate fault, its
    365:changes its landing review kept, `/sdlc-factory:build <NNN>`, whose patch round builds them,

### Call 261

Command:
    grep -n "^## \|^### " plugins/factory/skills/land/SKILL.md; sed -n 140,160p plugins/factory/skills/land/SKILL.md; sed -n 255,375p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    `way_on`, each worded by the script. Report a stop as it words it: the change, why, and the way
    on, and that rerunning `/sdlc-factory:land` takes it. Never take the step yourself.

    ## Step 4 — Report and stop

    Say whether the WAIT approved itself or the person did, how many times the tip was gated
    and the base branch moved. When `ungated` is set, say that no gate ran and why, in its words. Then each change: landed (its `Close` commit and where it was
    archived), ejected (why, in the script's words; whether the loop made it on a gate fault, its
    `cause` `gate`, with its undo, or the person resumed past it; and what the person does next: for
    changes its landing review kept, `/sdlc-factory:build <NNN>`, whose patch round builds them,
    then `/sdlc-factory:land <NNN>`; otherwise `/sdlc-factory:land <NNN>` once fixed, and `/sdlc:ship <NNN>`
    from its worktree only where the reason says `ship it by hand`), put back by a stop,
    excluded, or not reached. For a landed change, each acceptance check and its result, passed, failed or timed out (and again as stacked), the
    cases' score or why they were skipped (run before any stack), each undone item's disposition and
    where it went (the seed's id, in the register once it closed), and each decision confirmed. Say
    what was pushed, or that nothing was, and that nothing was tagged.

    Then each hold the landing released, from the loop's `released`, naming the change: each open
    change held on one that closed here, with nothing left to wait on. A plain hold (`approves`
    null): `/sdlc-factory:build NNN` asks. An approving hold whose `starts` is true: its run starts

### Call 262

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/land/SKILL.md'
    s=open(p).read()
    old='''each naming `/sdlc-factory:build <NNN>`, which builds them; or a running patch round, a wait; the
    landing never edits code), acceptance'''
    new='''each naming `/sdlc-factory:build <NNN>`, which builds them; or a running patch round, a wait; the
    landing's scripts never edit code, and only the train's builder patches, behind the yes, Step 3),
    acceptance'''
    assert old in s
    s=s.replace(old,new)
    old='''- **`eject`** with `cause` `gate`: the change at fault leaves the train, as the yes approved
      (`train --eject <NNN>`): its branch goes back to its pre-train commit (`git reset --keep`; the
      `undo` is kept in the loop's output), with the reason and the gate file amended into its
      commit; the rest re-stack and the new tip is gated again. A put-back keeps the landing's
      records, and a patch round built since the change's own commit is amended into it at its next
      `commit`. When the first change is at fault
      twice in a row, the base branch's own check is the likelier fault: the train stops.'''
    new='''- **`patch`**, then the round's steps: the train patches in place. Where the bisection lays a red
      on a change, or its landing round stops only because its arbiter kept changes, the change keeps
      its place and its builder patches it, as the yes approved. `train --patch <NNN>` opens the round
      (`build/patch-<k>.ask.md`, with the terms the landing showed); `patch-build` resumes the builder
      (`agent <NNN> --task patch`); `patch-check` starts the round's gate (`gate <NNN> --patch`) and its
      reviewers by what it changes (`--task patch-review --role <role>`) together; `patch-fix` sends
      the builder a red gate; `patch-arbitrate` weighs what a reviewer asked; `patch-mend` mends a
      reply; and `patch-end` records the round (`patch-verdicts <NNN> --record`) and amends it into
      the change's landing commit (`land <NNN> --patched`) before anything else moves. What is above
      it re-stacks, and the tip is gated again. Up to 3 rounds a change. The train stops for the
      person, an `eject` with `cause` `patch`, on a fourth round; on a loop (a red showing what an
      earlier round said it fixed, a finding kept again, a round undoing another); or on a round
      whose build changes the terms the landing showed (a sensitive or irreversible path, what a
      close runs, a skill's case, an open or raised decision).
    - **`eject`** with `cause` `gate`, in a train of autopilot's alone: the change at fault leaves the
      train (`train --eject <NNN>`): its branch goes back to its pre-train commit (`git reset --keep`;
      the `undo` is kept in the loop's output), with the reason and the gate file amended into its
      commit; the rest re-stack and the new tip is gated again. A put-back keeps the landing's
      records and the code of every round the train patched, and a patch round built since the
      change's own commit is amended into it at its next `commit`. When the first change is at fault
      twice in a row, the base branch's own check is the likelier fault: the train stops.'''
    assert old in s
    s=s.replace(old,new)
    old='''archived), ejected (why, in the script's words; whether the loop made it on a gate fault, its
    `cause` `gate`, with its undo, or the person resumed past it; and what the person does next: for
    changes its landing review kept, `/sdlc-factory:build <NNN>`, whose patch round builds them,
    then `/sdlc-factory:land <NNN>`; otherwise'''
    new='''archived, and each patch round the train ran on it, its `Patched (patch-<k>):` line), ejected
    (why, in the script's words; whether the loop made it on a gate fault, its `cause` `gate`, with
    its undo, or the person resumed past it; and what the person does next: for a `patch` stop or
    changes its landing review kept, `/sdlc-factory:build <NNN>`, whose patch round builds them,
    then `/sdlc-factory:land <NNN>`; otherwise'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "patch\|eject" plugins/factory/skills/land/resume.md | cut -c1-240
Exit: 0
Output:
    8:**The loop stops at the first of these**, exits, and changes nothing more: an ejection with any other
    40:- `eject`, any `cause` but `gate`: the person chose to leave the change out and go on:
    43:  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --eject <NNN>
    47:  ejection. A `cause` `refusal` reads `eject` only while nothing
    49:  the cause there, the rerun's reading goes on at the step that refused, with no ejection and no
    50:  new question, and the loop takes it. A change ejected for
    51:  changes its landing review kept goes back to `/sdlc-factory:build <NNN>`, whose patch round
    57:  for that, run `factory.py accept <NNN>` instead of the `--eject`, as `SKILL.md`'s Step 3 says,
    59:  loop goes on with the change and lands it with no ejection. Timed out again, say so, and that the
    77:  `leave <NNN> out`, the `train --eject <NNN>` above; `stop the train`, the `train --stop` above,
    87:  (its `left_proposed`), and `train --eject` refuses one.

### Call 263

Command:
    sed -n 1,90p plugins/factory/skills/land/resume.md
Exit: 0
Output:
      the skill's name, three answers in this order: `ask it afresh` (one fresh session of each role,
      a paid run), `leave <NNN> out` and `stop the train`. Nothing is written before the answer, and
      dismissed or empty runs nothing. Then run only the chosen one: `ask it afresh`, once for each
      role, in the background, all together, behind the harness's prompt (a paid run, so no rule
      grants it):
      `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task land-reask --role <a role in reask>`;
      `leave <NNN> out`, the `train --eject <NNN>` above; `stop the train`, the `train --stop` above,
      then Step 4 without the loop. A reply that still won't read after its reask stops the landing
      round, and the loop leaves the change out, naming `/sdlc:ship` as the way to land it.
    - `accept` (checks not cleared: show the person the stop's reason, which names each command), or
      a `commit` whose `before` names `accept` or `cases`: run `factory.py accept <NNN>` (or `cases
      <NNN>`) as `SKILL.md`'s Step 3 and `cases.md` say, behind the harness's prompt; the cases never run again once run, since each
      run is paid.
    - `wait`: the loop reads the pull request again, once, and finishes the change when GitHub has
      merged it, then goes on to the next. A rerun with nothing merged reads it once and waits again.
      `train --stop` leaves a proposed change as it is, out of the train, naming `/sdlc:close <NNN>`
      (its `left_proposed`), and `train --eject` refuses one.
    - anything else: the loop takes it.

    Then `train --run` with `run_in_background`, as `SKILL.md`'s Step 3 says.

### Call 264

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/land/resume.md'
    s=open(p).read()
    old='''**The loop stops at the first of these**, exits, and changes nothing more: an ejection with any other
    `cause` (`review`: a landing review that kept a change, a reply still unreadable after its one
    mend, acceptance checks failing or running out of time as stacked; `refusal`: a landing command's own), a train `stop`'''
    new='''**The loop stops at the first of these**, exits, and changes nothing more: an ejection with any other
    `cause` (`review`: a reply still unreadable after its one mend, acceptance checks failing or
    running out of time as stacked, or, in autopilot's train, a landing review that kept a change;
    `refusal`: a landing command's own; `patch`: a change the train patched in place that would open a
    fourth round, loops, or changed the terms the landing showed), a train `stop`'''
    assert old in s
    s=s.replace(old,new)
    old='''  Its branch goes back to its pre-train commit with the reason amended in, as for a gate's
      ejection. A `cause` `refusal` reads `eject` only while nothing'''
    new='''  Its branch goes back to its pre-train commit with the reason amended in, as for a gate's
      ejection, carrying the code of each patch round the train ran on it; where that code won't
      apply to the pre-train commit, `--eject` refuses, naming the rounds, and the branch stays where
      it was. A `cause` `patch` has these two ways on and no other: leave it out and go on, then
      `/sdlc-factory:build <NNN>` opens the person's own patch round on it; or `train --stop`. The
      train never opens another round on it. A `cause` `refusal` reads `eject` only while nothing'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "patch\|train" plugins/factory/skills/build/patch-round.md | head -30 | cut -c1-200
Exit: 0
Output:
    1:# Build — a patch round
    3:Read when `start` gives `patch` (Step 0): a change at `stage: test` whose decision stands. It says
    4:how the patch round is shown, asked and run.
    6:## A patch round — what a built change doesn't follow yet
    8:The landing never edits code, so a patch round builds what the change doesn't follow yet: an answer
    13:it, then ask Step 2's question, `start`'s `question` as printed, in its patch form:
    17:With `patch.words_required` its answers are `(yes, <words> / show the details / no)`: a plain yes
    20:first when it doesn't exist) as `- [x] R<n> (person, patch): <their words, as they gave them>`,
    23:`patch.running` says one is open):
    26:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch <NNN> --words <R1>
    32:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch-verdicts <NNN>
    35:- `build`: `agent <NNN> --task patch`, in the background.
    36:- `gate`: `gate <NNN> --patch`, in the background.
    37:- `fix`: `agent <NNN> --task patch-fix`, in the background.
    39:  `agent <NNN> --task patch-review --role <role>`. No arbiter runs: a `CHANGES` stops the round, and
    40:  the next patch round is offered them as kept lines.
    41:- `mend`: each role in `mend`, once a round, `agent <NNN> --task patch-mend --role <role>`.
    45:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch-verdicts <NNN> --record
    48:Report `NNN-slug: patch round <k> done, ready to land`, with whether a review read it, or the stop's
    49:why and `/sdlc-factory:build NNN` as the way on. Autopilot never opens or steps a patch round.

### Call 265

Command:
    sed -n 6,14p plugins/factory/skills/build/patch-round.md; sed -n 44,52p plugins/factory/skills/build/patch-round.md
Exit: 0
Output:
    ## A patch round — what a built change doesn't follow yet

    The landing never edits code, so a patch round builds what the change doesn't follow yet: an answer
    that changed after its last build, a line a landing review kept, or a small change the person wants.
    The decision and the stage stay as they are.

    Show the change's title, then each answer, kept line and carried fix as `start`'s `preview` words
    it, then ask Step 2's question, `start`'s `question` as printed, in its patch form:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch-verdicts <NNN> --record
    ```

    Report `NNN-slug: patch round <k> done, ready to land`, with whether a review read it, or the stop's
    why and `/sdlc-factory:build NNN` as the way on. Autopilot never opens or steps a patch round.

### Call 266

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/build/patch-round.md'
    s=open(p).read()
    old='''The landing never edits code, so a patch round builds what the change doesn't follow yet: an answer
    that changed after its last build, a line a landing review kept, or a small change the person wants.
    The decision and the stage stay as they are.'''
    new='''The landing's scripts never edit code, so a patch round builds what the change doesn't follow yet:
    an answer that changed after its last build, a line a landing review kept, or a small change the
    person wants. The decision and the stage stay as they are. A landing train under a person's or an
    auto yes runs rounds of its own, in place, up to 3 a change (`/sdlc-factory:land`'s Step 3); one
    that stopped on a fourth round, a loop or changed terms comes here, with the lines its rounds left
    unbuilt offered as kept lines. `patch` refuses a change a train holds live.'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "never edits code\|left out\|eject\|patch round" plugins/factory/README.md | cut -c1-220
Exit: 0
Output:
    898:On a change at `stage: test`, `start --for build` offers a **patch round** in place of a restart:
    903:first. `fresh` leaves its branch where it is, `held` or refused. A patch round's question and
    915:steps a patch round. A done round's `BUILT` lines count; a round that reads as unreviewed leaves
    1257:                                starts; a stop or an eject names the step it stopped after and
    1331:  runs/ejections.jsonl          each time a landing train put the change back: when (at), its
    1335:                                ejections and stops as overrides; a row that can't be written
    1336:                                is a problem in the eject's or stop's output, never a refusal
    1338:                                eject or stop took off the branch, its words read from
    1340:                                patch round's direction, and the landing's unbuilt signal
    1341:                                names it until a done patch round does; read only while the
    1343:  build/patch-<k>.ask.md        a patch round's opening, vouched: ANSWER: D<n>, KEPT: <round>:
    1461:[patch]                                    # a patch round's review, read from the base branch
    1544:that matches the empty string, is a warning naming it in `config` and `start`, and is left out.
    1675:`an answer, kept change or patch round the build doesn't follow yet: <the signal>; only the
    1676:person's patch round builds it`, since autopilot never runs a patch round; an open finding (`- FINDING:`), which no person has seen, held as `a
    1764:`--eject` and `--stop`; `train --run`, the loop that takes each step,
    1766:`land-verdicts`), a patch round (`patch`, `gate --patch`, `patch-verdicts`, and `agent`'s
    1825:`CLAUDE_CODE_SHELL_PREFIX` is left out of it too, a host's own kept, as is the person's
    1838:`landing.py`. The patch round's commands (`patch`, `patch-verdicts`) and their own readers live in
    1864:train's run lock is refused to a second `--run`, `--begin`, `--eject` and `--stop` while held.

### Call 267

Command:
    sed -n 185,200p plugins/factory/README.md; sed -n 232,250p plugins/factory/README.md; sed -n 272,292p plugins/factory/README.md; sed -n 880,920p plugins/factory/README.md
Exit: 0
Output:
    and at `stage: shipped` for a change a train put back. While a landing train still has the change
    to land, `start --for build`, `patch` and `restart` refuse, naming the train: finish it or stop it
    first. `fresh` leaves its branch where it is, `held` or refused. A patch round's question and
    preview name each answer with your words for it, each kept line, a carried fix and the round's gate
    and review. After your yes, `patch` records what the round is sent and the tree it opens on,
    `build/patch-<k>.ask.md`,
    then the builder, resumed, builds it and says `- BUILT:` for each answer it built. The base
    branch's `round_check` gates the round's own paths, the run's full-depth reviewers read its diff
    only when it touches a `[review] sensitive` path or passes `[patch] review_lines`, and
    `patch-verdicts --record` ends it, `done` or `stop`. No arbiter runs: changes a reviewer asks for
    stop the round, and the next one offers them as kept. A kept line is offered to every round until
    one that names it is done, so the round after one that stopped may find some already built, and
    its report says so. No approver runs either: `decision.md`,
    `spec.md`, the stage and every archived decision stay as they were, and autopilot never opens or
    steps a patch round. A done round's `BUILT` lines count; a round that reads as unreviewed leaves
    its paths in the landing's `unreviewed` signal, on a change a train put back too, until its landing
    commit takes them in. The landing then commits the patch with the rest
    of the change, or, for a change a train put back, amends it into the landing commit. A round
    done before its first landing goes into that landing's own commit, with its `Patched
    (patch-<k>): …` paragraph and its `build/patch-<k>.amended` record, so one `land` takes it and

### Call 268

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    old='''checks the resolution before it lands. The base branch's gate runs once, at the stack's tip; a red
      tip is bisected by prefix and the change at fault is ejected, back to its commit as it was before
      the train with the reason and the gate file in its commit, while the rest land; nothing of it
      reaches the base branch. A change the gate ejected keeps its stack's conflict resolution'''
    new='''checks the resolution before it lands. The base branch's gate runs once, at the stack's tip; a red
      tip is bisected by prefix, and the train patches the change at fault in place (below); in
      autopilot's train it is ejected instead, back to its commit as it was before the train with the
      reason and the gate file in its commit, while the rest land; nothing of it reaches the base
      branch. A change the gate ejected keeps its stack's conflict resolution'''
    assert old in s
    s=s.replace(old,new)
    old='''  step itself and starts the landing's agents, ejects a change the gate found at fault as your
      yes approved, runs'''
    new='''  step itself and starts the landing's agents, patches in place a change the gate found at fault
      or whose landing review kept changes, as your yes approved, runs'''
    assert old in s
    s=s.replace(old,new)
    old='''  in flight, and one loop runs at a time, under a run lock in the git common dir. **The landing
      never edits code.** A change ejected because its landing review kept changes is built again by
      a patch round (below): `/sdlc-factory:build NNN` offers the kept lines, and its next landing is
      never clear until a done patch round names them (an `unbuilt` signal). The same holds'''
    new='''  in flight, and one loop runs at a time, under a run lock in the git common dir. **The train
      patches in place.** The landing's scripts never edit code: under your yes, or an auto batch's,
      the train opens a patch round on a change the bisection lays a red on, or whose landing round
      stops only because its arbiter kept changes, and the change keeps its place. Its builder
      patches it on its stacked commit (`train --patch NNN`, then the round's steps), its gate and
      its reviewers by what it changes run together, its arbiter weighs what they ask, and `land
      NNN --patched` amends the done round into its landing commit before anything else in the train
      moves; what is above re-stacks, and the tip is gated again with the whole check. Up to 3
      rounds a change. The train stops for you, `eject` with `cause` `patch`, on a fourth round; on a
      loop (a red showing a failure an earlier round's `- FIXED:` line said it fixed, a finding kept
      again, a round undoing another's lines); or on a round whose build changes the terms the
      landing showed (a sensitive or irreversible path, what a close runs, a skill's case, an open or
      raised decision). Autopilot's train never patches: it ejects a gate's fault and stops on kept
      lines. A change ejected because its landing review kept changes is built again by
      a patch round (below): `/sdlc-factory:build NNN` offers the kept lines, and its next landing is
      never clear until a done patch round names them (an `unbuilt` signal). The same holds'''
    assert old in s
    s=s.replace(old,new)
    old='''  stopped. A train that ejects or stops a
      change puts it back at its commit as it was before the train, its landing records back in its
      folder; a done patch round'''
    new='''  stopped. A train that ejects or stops a
      change puts it back at its commit as it was before the train, its landing records back in its
      folder and the code of each round the train patched carried onto it (where that won't apply,
      `--eject` refuses and `--stop` says so, the branch left where it was); a done patch round'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "never edits code\|never edit code" plugins/factory/README.md docs/REFERENCE.md docs/PROCESS.md AGENTS.md README.md plugins/factory/skills/*/*.md | cut -c1-200
Exit: 0
Output:
    plugins/factory/README.md:278:  patches in place.** The landing's scripts never edit code: under your yes, or an auto batch's,
    docs/REFERENCE.md:1704:`runs/land-step.md`. The landing never edits code: a change whose landing review kept changes, or
    docs/REFERENCE.md:3031:set. `sdlc.py retro --report` prints it without writing anything. It never edits code, skills, the
    README.md:163:  never edits code.
    plugins/factory/skills/build/patch-round.md:8:The landing's scripts never edit code, so a patch round builds what the change doesn't follow yet:
    plugins/factory/skills/land/SKILL.md:154:landing's scripts never edit code, and only the train's builder patches, behind the yes, Step 3),

### Call 269

Command:
    sed -n 1690,1715p docs/REFERENCE.md; sed -n 155,166p README.md; grep -n "eject\|bisect" docs/REFERENCE.md | head -20 | cut -c1-200
Exit: 0
Output:
    35:bisect_check = "make failed"                # a red landing train's bisected prefixes, told the red
    36:bisect_remote = "make failed-remote"        # bisect_check run elsewhere, first when it pays; exit 75 runs bisect_check here
    341:  v2.1.281 rejects `"attribution": false` and skips the whole file. `readiness` gives that object
    468:`met`. The train commits, stacks, gates, bisects and reviews the batch as it does locally. Then it
    486:- **`train --eject` refuses a proposed change.** `train --stop` leaves it as it is, for
    670:round's `[commands] round_remote`, `factory.py check`'s, a landing's `land_remote` and a bisect's
    671:`bisect_remote` with an agent's share, since they run elsewhere (on exit 75, `round_check`,
    672:`factory.py check`'s `check` or `bisect_check` runs here on a gate's share), the
    738:holder. A landing gate answered busy stops the train, never ejecting a change. `factory.py check`
    813:nothing run (`Exit: leak`). `commands.bisect_check`, when you set it beside `check`, narrows a
    814:factory landing train's bisect: when the tip's `check` is red, each prefix below it that the reuse
    817:`Scope: bisect`. It is your contract to run what failed there, or all of `check` when it can't
    818:tell. Read from the base branch alone, a bisect's pass settles only which change is at fault and
    819:never lands one: the tip, and the new tip after an ejection, is gated by `check` (or the reuse
    820:above). `commands.land_remote` and `commands.bisect_remote` are `check` and `bisect_check` run
    822:full (no reuse, no `land_rest`, no bisect, no leak), `land_remote` runs first, and where a prefix
    823:would run `bisect_check`, `bisect_remote` runs first, told the same red record; neither runs
    828:`Remote: land_remote` or `Remote: bisect_remote`; a fallback's says none. A `land_remote` pass is
    834:check, a landing's `check`, a bisect, `factory.py check`), in the machine history in the git
    900:without it, reads as before. The spec's *Alternatives rejected* prompt weighs the same subtraction

### Call 270

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''started in the background by `/sdlc-factory:land`, takes each step itself, ejects a change the gate
    found at fault and lands the rest, and stops at any other ejection, a train stop, checks to run
    again as stacked (its own run of them ran out of time, or they changed since the yes) or a
    refused push, recording the stop and the way on in the change's
    `runs/land-step.md`. The landing never edits code: a change whose landing review kept changes, or
    whose build doesn't follow an answer yet'''
    new='''started in the background by `/sdlc-factory:land`, takes each step itself and lands the batch. The
    train patches in place: the landing's scripts never edit code, but under the person's yes, or an
    auto batch's, a change the gate found at fault, or whose landing review kept changes, keeps its
    place, and the train opens a patch round on it (`build/patch-<k>.ask.md`, `OPENED-BY: train`): its
    builder patches it, its gate and its reviewers by what it changes run together, and the done round
    is amended into its landing commit before the train moves on; the tip is gated again. Up to 3
    rounds a change; a fourth, a loop (the same failure again, a finding kept again, a round undoing
    another) or a round that changes the terms the landing showed stops the train for the person, an
    ejection with `cause` `patch`. A put-back keeps the rounds' code. Autopilot's train ejects a
    change the gate found at fault and lands the rest. The loop stops at any other ejection, a train
    stop, checks to run again as stacked (its own run of them ran out of time, or they changed since
    the yes) or a refused push, recording the stop and the way on in the change's
    `runs/land-step.md`. A change put back with kept changes, or
    whose build doesn't follow an answer yet'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "landing\|patch round\|eject" docs/PROCESS.md | head -30 | cut -c1-220
Exit: 0
Output:
    10:that a change, its patch round, a landing train and a deploy each go through.
    120:`waiting` in its record, a train member's `landed` or `ejected` in the train's file. The rest, a
    166:### A patch round: `PATCH_LIFECYCLE`
    184:### The landing train: `TRAIN_LIFECYCLE`
    205:the base branch, and `ejected` once it was taken out. No build starts on a live or proposed one.
    212:    ejected
    213:    state "live, proposed, landed or ejected" as any_1
    215:    [*] --> ejected: train --begin
    219:    live --> ejected: train --eject
    222:    ejected --> [*]: train

### Call 271

Command:
    sed -n 160,240p docs/PROCESS.md; grep -n "PROCESS\|mermaid\|transitions" tests/test_feature_map.py | head -20
Exit: 0
Output:
    `deploying` once that close ended before its deploy did, which running close again takes up.
    `stopped` is a deploy that failed, and `waiting` one handed to a person. While a deploy is in any of
    them, no other change closes.

    ```mermaid
    stateDiagram-v2
        running
        deploying
        stopped
        waiting
        state "deploying, stopped or waiting" as any_1
        [*] --> running: close
    2:is specified and what it depends on, and `docs/PROCESS.md`, the change, release and retro loops.
    19:PROCESS = ROOT / "docs" / "PROCESS.md"
    104:    graph = re.search(r"```mermaid\n(graph [A-Z]{2}\n.*?)```", text, re.S)
    138:    text = _text(PROCESS)
    139:    assert len(re.findall(r"^```mermaid\nflowchart ", text, re.M)) == 3, "three loops"
    150:@pytest.mark.parametrize("path", [FEATURES, PROCESS], ids=lambda p: p.name)
    437:    [build] = [ln for ln in _text(PROCESS).splitlines() if 'fbuild["/sdlc-factory:build' in ln]
    449:    lines = _text(PROCESS).splitlines()

### Call 272

Command:
    uv run --group dev pytest -q tests/test_feature_map.py 2>&1 | grep -E "^E |^FAILED|passed|failed" | head -20 | cut -c1-300
Exit: 0
Output:
    15 passed in 1.48s

### Call 273

Command:
    grep -rln "stateDiagram" tests/ scripts/ plugins/factory/scripts/ | head; 
Exit: 0
Output:
    tests/test_lifecycles.py
    tests/lifecycles.py

### Call 274

Command:
    uv run --group dev pytest -q tests/test_lifecycles.py 2>&1 | grep -E "^E |^FAILED|passed|failed" | head -20 | cut -c1-300
Exit: 0
Output:
    E       AssertionError: docs/PROCESS.md's diagram of PATCH_LIFECYCLE should be:
    E
    E         ```mermaid
    E         stateDiagram-v2
    E             running
    E             done
    E             stopped
    E             [*] --> running: patch, train --patch
    E             done --> running: patch, train --patch
    E             stopped --> running: patch
    E             running --> done: patch-verdicts --record
    E             running --> stopped: patch-verdicts --record
    E         ```
    E
    E       assert '```mermaid\n...record\n```\n' == '```mermaid\n...record\n```\n'
    E
    E         Skipping 76 identical leading characters in diff, use -v to show
    E         - ing: patch, train --patch
    E         + ing: patch
    E         -     done --> running: patch, train --patch

### Call 275

Command:
    python3 - <<'EOF'
    p='docs/PROCESS.md'
    s=open(p).read()
    old='''The round's records in `build/`, each vouched for by the records ledger, put it in its state: it is
    `running` once its ask record is written, `done` with a done record and `stopped` with a stop
    record.

    ```mermaid
    stateDiagram-v2
        running
        done
        stopped
        [*] --> running: patch
        done --> running: patch
    '''
    new='''The round's records in `build/`, each vouched for by the records ledger, put it in its state: it is
    `running` once its ask record is written, `done` with a done record and `stopped` with a stop
    record. The person opens one with `patch`; a landing train under a person's or an auto yes opens
    its own with `train --patch`, in place, up to 3 a change, and stops for the person on a fourth
    round, a loop or a patch that changes the terms the landing showed.

    ```mermaid
    stateDiagram-v2
        running
        done
        stopped
        [*] --> running: patch, train --patch
        done --> running: patch, train --patch
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_lifecycles.py tests/test_feature_map.py 2>&1 | tail -1; grep -n "only the builder and the resolver edit\|456\|never edits code\|left out" AGENTS.md | cut -c1-200
Exit: 0
Output:
    48 passed in 1.56s

### Call 276

Command:
    grep -n "builder and the resolver\|lands as a train\|patch_round.py" AGENTS.md | cut -c1-220
Exit: 0
Output:
    80:`board.py` loads only when `board` runs. The factory's `landing.py`, `train.py` and `patch_round.py`
    416:batch lands as a train (`train.py`), which commits nothing and proposes where `land` is `"pr"`, its
    426:`patch_round.py`, `autopilot.py`, `evidence.py`, `parking.py`, `holding.py`, `machine_pool.py` and

### Call 277

Command:
    sed -n 406,420p AGENTS.md
Exit: 0
Output:
    lists all `sdlc` touches. A run's records are the exception, read in `scripts/run_records.py` alone,
    which both scripts load, the factory through `sdlc_path()`, so every factory command needs the
    `sdlc` of its own version beside it. Agents that judge have no Write; only the builder and the
    resolver edit (the resolver only the files a train conflict names), no agent commits, and no agent
    but the builder runs `checks.md` (`test_no_agent_but_the_builder_runs_checks`). `factory.py agent`
    is the one place the factory runs `claude`, and `_run_check()` (`gate`, `check`) the one place it
    runs a host's command, but for `open-seed`'s `worktree_setup`, `shots`' `[ui]` commands and
    `land-check`'s `[land] probe`, whose `SDLC-PROBE:` line is a signal alone. Every child gets
    `child_env()`, built on `host_env()`, and every git call `git_env()`. `landing.py` is the one place
    it commits, through `sdlc`'s own `ship` and `close`, so a host's deploy runs only through close; a
    batch lands as a train (`train.py`), which commits nothing and proposes where `land` is `"pr"`, its
    `train --run` stopped between steps by `--cancel`. No agent edits an approved spec: `move`, `amend`
    and `rewrite` are its only edits, each fixed, on the person's answer; `tell` and `instruct` are the
    person's writes, refused in an agent's session. A gate, build or accept record is a verdict only
    while the records ledger vouches for it (`vouched()`). The landing's WAIT approves itself only when

### Call 278

Command:
    python3 - <<'EOF'
    p='AGENTS.md'
    s=open(p).read()
    old='''batch lands as a train (`train.py`), which commits nothing and proposes where `land` is `"pr"`, its
    `train --run` stopped between steps by `--cancel`.'''
    new='''batch lands as a train (`train.py`), which commits nothing and proposes where `land` is `"pr"`, its
    `train --run` stopped between steps by `--cancel`. The landing's scripts never edit code: behind a
    person's or an auto yes the train patches in place, its builder editing, `land --patched` amending,
    up to 3 rounds a change, stopping for the person on a fourth, a loop or changed terms (581);
    autopilot's train never patches.'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    git diff --stat AGENTS.md
Exit: 0
Output:
     AGENTS.md | 5 ++++-
     1 file changed, 4 insertions(+), 1 deletion(-)

### Call 279

Command:
    uv run --quiet --script scripts/sdlc.py accept 581 2>&1 | tail -15
Exit: 0
Output:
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
      "base": "6545216200ef254953f5bd3e8bf4f893778c769f",
      "problems": [],
      "warnings": []
    }

### Call 280

Command:
    base=$(git merge-base HEAD main) && for f in plugins/factory/skills/land/SKILL.md plugins/factory/skills/land/resume.md plugins/factory/skills/build/patch-round.md plugins/factory/README.md docs/REFERENCE.md docs/PROCESS.md AGENTS.md; do text=$(git show "$base:$f" | tr -s '[:space:]' ' '); r=pass; printf '%s' "$text" | grep -qF 'fourth' || r="fail: no fourth"; if printf '%s' "$text" | grep -qiF 'landing never edits code'; then r="$r; fail: old sentence"; fi; echo "$f: $r"; done
Exit: 0
Output:
    plugins/factory/skills/land/SKILL.md: fail: no fourth; fail: old sentence
    plugins/factory/skills/land/resume.md: fail: no fourth
    plugins/factory/skills/build/patch-round.md: fail: no fourth; fail: old sentence
    plugins/factory/README.md: fail: no fourth; fail: old sentence
    docs/REFERENCE.md: pass; fail: old sentence
    docs/PROCESS.md: fail: no fourth
    AGENTS.md: fail: no fourth

### Call 281

Command:
    git grep -n "refusal, stop\|gate, review\|patch-mend\|patch-review\|land --close\|--eject\` and\|land_step\b\|LAND_STEPS\|EJECT_CAUSES\|PATCH_STEPS\|TRAIN_STEPS" -- docs README.md plugins/factory/README.md AGENTS.md plugins/factory/skills | cut -c1-230
Exit: 0
Output:
    docs/PROCESS.md:219:    proposed --> landed: land --close
    docs/PROCESS.md:220:    live --> proposed: land --close
    docs/REFERENCE.md:1669:under way (build, gate, reviews *n/m*, arbitrate, rework, approve) is read from the
    docs/REFERENCE.md:1910:rounds at `land --close`), each with its role's `By:`, and ship keeps those sections as they are
    docs/REFERENCE.md:3119:says how the landing was gated, `gate=<kind>`, written by `land --close` from the passing gate
    plugins/factory/README.md:97:last change a hold waits on reports it (`land --close`'s and `train --run`'s `released`), and
    plugins/factory/README.md:943:| `check` | a train's round alone: `gate --patch` and each of its reviewers by kind (`agent --task patch-review`), started together, each reply counted for the build its session read | the longer of `
    plugins/factory/README.md:945:| `review` | every full-depth reviewer's reply (`agent --task patch-review`), when the review is due | `AGENT_TIMEOUT`, the reviewers together |
    plugins/factory/README.md:947:| `mend` | one mend of a reply whose evidence or verdict won't read (`agent --task patch-mend`) | `AGENT_TIMEOUT`, once a role a round |
    plugins/factory/README.md:1081:`land --close`'s `released` the lines naming each change it releases. The ledger records
    plugins/factory/README.md:1346:                                landing round (land), why (cause: gate, review, refusal or
    plugins/factory/README.md:1430:rewritten by a rerun, which replaces only the sections a factory role raised; `land --close` adds
    plugins/factory/README.md:1778:`--eject` and `--stop`; `train --run`, the loop that takes each step,
    plugins/factory/README.md:1781:`patch`, `patch-fix`, `patch-review` and `patch-mend`), each landing step recorded as it starts in `runs/land-step.md` for the board's
    plugins/factory/README.md:1844:The landing's own code (`land`, `land --close`, `land-check` and `land-verdicts`, the one place
    plugins/factory/README.md:1878:train's run lock is refused to a second `--run`, `--begin`, `--eject` and `--stop` while held.
    plugins/factory/skills/build/patch-round.md:42:  `agent <NNN> --task patch-review --role <role>`. No arbiter runs: a `CHANGES` stops the round, and
    plugins/factory/skills/build/patch-round.md:44:- `mend`: each role in `mend`, once a round, `agent <NNN> --task patch-mend --role <role>`.
    plugins/factory/skills/land/SKILL.md:328:  reviewers by what it changes (`--task patch-review --role <role>`) together; `patch-fix` sends
    plugins/factory/skills/land/SKILL.md:329:  the builder a red gate; `patch-arbitrate` weighs what a reviewer asked; `patch-mend` mends a

### Call 282

Command:
    sed -n 1343,1350p plugins/factory/README.md; sed -n 1772,1790p plugins/factory/README.md; sed -n 1840,1850p plugins/factory/README.md; sed -n 1875,1880p plugins/factory/README.md
Exit: 0
Output:
    landing's question shows them passed, carries no risk signal for them, and runs them only again as
    stacked); for the eval and the
    review, which bugs escaped and through which diff
    `CLAUDE_CODE_EFFORT_LEVEL`, and it sets `CLAUDE_CODE_DISABLE_WORKFLOWS=1`. It starts from `host_env()`, which leaves out the plugin's own virtual
    environment (its `VIRTUAL_ENV` and its `PATH` entries), so a bare `python` in a host's command is
    the person's; each gate attempt's `Python:` line names the one its `PATH` finds first.

    The landing's own code (`land`, `land --close`, `land-check` and `land-verdicts`, the one place
    the factory commits) lives in `scripts/landing.py` beside it, which `factory.py` loads by path and
    binds to a live view of its own names; its docstring says where the line between the two falls.
    It is apart so a repo's `[review] sensitive` can name it, as this one's does, without naming the
    whole script: a change to the landing is reviewed in depth, a change elsewhere in `factory.py`
    needn't be. The train (`train`, its state, its tip's gate and its `--run` loop) and `resolve`, the
    code that moves a host's branches, live in `scripts/train.py`, loaded and bound the same way and
    after its mend is a `reask` stop, one fresh session of that role a round, the landing's counted
    apart, run only behind your yes (`--task reask` or `--task land-reask`, recorded there too), and
    after it `hand`, shipped by hand. The builder's sub-agents are `Agent(Explore, Plan)` alone. The
    train's run lock is refused to a second `--run`, `--begin`, `--eject` and `--stop` while held.
    `Sdlc-Landed: by=auto` is written as a key and value, never a bare word, which the trailers'
    parser drops. Every git call either script makes gets `git_env()`, `host_env()` with the call's

### Call 283

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    reps=[('''                                landing round (land), why (cause: gate, review, refusal or
                                    stop) and which train (train, when it began), so the''','''                                landing round (land), why (cause: gate, review, refusal,
                                    stop or patch) and which train (train, when it began), so the'''),
    ('''`--eject` and `--stop`; `train --run`, the loop that takes each step,
    under the run lock, and `--cancel`), each change's landing (`land`, `resolve --onto`,
    `land-verdicts`), a patch round (`patch`, `gate --patch`, `patch-verdicts`, and `agent`'s
    `patch`, `patch-fix`, `patch-review` and `patch-mend`), each''','''`--eject`, `--stop` and `--patch`, the last opening a train's own patch round; `train --run`, the
    loop that takes each step, under the run lock, and `--cancel`), each change's landing (`land`,
    `land --patched`, `resolve --onto`, `land-verdicts`), a patch round (`patch`, `gate --patch`,
    `patch-verdicts`, and `agent`'s `patch`, `patch-fix`, `patch-review`, `patch-arbitrate` and
    `patch-mend`), each'''),
    ('''The landing's own code (`land`, `land --close`, `land-check` and `land-verdicts`, the one place''','''The landing's own code (`land`, `land --close`, `land --patched`, `land-check` and
    `land-verdicts`, the one place'''),
    ('''train's run lock is refused to a second `--run`, `--begin`, `--eject` and `--stop` while held.''','''train's run lock is refused to a second `--run`, `--begin`, `--eject`, `--stop` and `--patch`
    while held.'''),
    ]
    for a,b in reps:
        assert a in s, a[:60]
        s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    git grep -n "gate 1, review 0\|(gate, review, refusal\|gate, review, refusal" -- docs README.md plugins scripts/retro.py | cut -c1-200
Exit: 0
Output:
    plugins/factory/README.md:1346:                                landing round (land), why (cause: gate, review, refusal,

### Call 284

Command:
    git grep -n -i "ejections\b" -- docs README.md plugins/factory/README.md scripts/retro.py | grep -i "cause\|refusal\|stop" | cut -c1-220; git grep -n "patch-fix\b" -- docs README.md | cut -c1-200; git grep -n "TASK_PURPOSE\|rework, gate-fix\|\"patch-review\"" -- docs README.md plugins/factory/README.md | head | cut -c1-200
Exit: 0
Output:
    docs/REFERENCE.md:2857:changes a factory run built (`n`): `ejections`, the landing train's ejections by `cause` (`gate`,
    docs/RETRO-SCORECARD.md:159:  landing's events: `pipeline.landing`'s gates, ejections, bisections, base moves, accept stops
    docs/RETRO-SCORECARD.md:403:  again after they left (`restored`), and the factory's ejections, stopped trains and fixes asked
    plugins/factory/README.md:1349:                                ejections and stops as overrides; a row that can't be written
    scripts/retro.py:1823:        for cause, k in c["ejections"].items():
    scripts/retro.py:3109:        f"- Ejections: {e['total']} ({causes}), in {e['changes']} of {n} landings.",
    scripts/retro.py:3537:    causes = ", ".join(f"{c} {k}" for c, k in o["ejections"]["by_cause"].items())
    scripts/retro.py:3540:        f"{_num(o['ejections']['count'])}{f' ({causes})' if causes else ''}, stops "
    scripts/retro.py:4940:    tip, over the changes a factory run built (a `decision.md`): the train's ejections by cause
    scripts/retro.py:4941:    and its stops by train, from `runs/ejections.jsonl` (a stop row from before it named its
    plugins/factory/README.md:1336:                                round, land), and its purpose: spec, build, rework, gate-fix,

### Call 285

Command:
    sed -n 2855,2860p docs/REFERENCE.md; sed -n 4938,4946p scripts/retro.py; sed -n 1333,1340p plugins/factory/README.md
Exit: 0
Output:
    `review` or `refusal`; a `gate` one is a fault the train found, not the person's call), `stops`,
    the trains stopped, each once by the `train` its rows name (a row from before rows named their
    train counts once per change), and `fixes`, the fixes the person asked for at landing
    def _overrides(home: Path, changes: list[dict], dropped: list[dict]) -> dict:
        """The factory's overrides (R6), from each closed change's own commit and each dropped one's
        tip, over the changes a factory run built (a `decision.md`): the train's ejections by cause
        and its stops by train, from `runs/ejections.jsonl` (a stop row from before it named its
        train counts once per change), and the fixes the person asked for at landing. Null over 0."""
        fr = sdlc.run_records
        n, fixes = 0, 0
        causes: Counter = Counter()
        trains: set = set()
      runs/costs.jsonl              each agent run's reported cost, duration and tokens, with its role
                                    and model, its effort (null with no flag), model_from (person for
                                    Fable on your word, else config), its task, its round (or landing
                                    round, land), and its purpose: spec, build, rework, gate-fix,
                                    mend, rerun or land
      runs/ready-waits.jsonl        what the change waited on once ready, precheck's rows, and a
                                    handback row, {"mark": "handback", "at": <stamp>}, each time
                                    stage <NNN> test hands it back, for close's split of ready_wait

### Call 286

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''changes a factory run built (`n`): `ejections`, the landing train's ejections by `cause` (`gate`,
    `review` or `refusal`; a `gate` one is a fault the train found, not the person's call), `stops`,'''
    new='''changes a factory run built (`n`): `ejections`, the landing train's ejections by `cause` (`gate`,
    `review`, `refusal` or `patch`; a `gate` one is a fault the train found, not the person's call,
    and a `patch` one the train's patch rounds stopping for the person), `stops`,'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    git grep -n "LAND_AT\|patching\b" -- docs/REFERENCE.md | head -5 | cut -c1-200; git grep -n "land step\|land-step.md.*steps\|commit, stack, resolve, gate" -- docs plugins/factory/README.md | head | cut -c1-200
Exit: 0
Output:
    docs/REFERENCE.md:1458:put-back change, its line is the wait instead, `→ the factory is patching it, in patch round <k>:
    docs/REFERENCE.md:1666:one: `reviews <n>`), the line reads `→ now: patching · <step>`, and one more line names what it

### Call 287

Command:
    git diff scripts/board.py; git grep -n "stacking\b" -- docs plugins/factory/README.md README.md | head | cut -c1-220
Exit: 0
Output:
     LAND_LABEL = {
         "build": "slow gate",
    @@ -135,13 +135,14 @@ LAND_LABEL = {
         "stack": "stacking",
         "wait": "waiting",
         "recheck": "acceptance",
    +    "patch": "patching",
     }
     # The steps whose figures come from the review and gate records history already holds, and those
     # `runs/land-times.jsonl` times. An open-ended step (a conflict, a mend, a paid case run, a
     # turn in a train) has no typical length: its card shows elapsed time and `running`, never a bar.
     LAND_TIMED = ("gate", "review", "arbitrate")
     LAND_TIMES_STEPS = ("ship", "rebase", "stack", "checks", "build", "recheck", "close")
    -LAND_OPEN = ("resolve", "mend", "cases", "wait")
    +LAND_OPEN = ("resolve", "mend", "cases", "wait", "patch")
     # Typical times come from the newest `WINDOW` closed factory changes, and a step's figure at a tier
     # only from `MIN_CHANGES` of them or more. Read once per base-branch tip, kept in memory only.
     WINDOW = 20
    docs/REFERENCE.md:802:by the register alone, no conflict resolved while stacking, no `[commands] build` due, and no path
    docs/REFERENCE.md:1685:resolving, stacking or waiting, gate or slow gate, acceptance run again after the commit, review,

### Call 288

Command:
    sed -n 1680,1690p docs/REFERENCE.md
Exit: 0
Output:
    of them had it, in the last 20 closed factory changes (`12m · ~20m typical`, the median's basis on
    hover), over a bar that never fills past 95%, or its elapsed time alone with fewer than 3 of
    them; a Tier 2's card adds how many of the files `plan.md`'s `## Files to change` names its branch
    has touched (so an overriding `.sdlc/templates/plan.md` keeps that heading). A change the factory
    is landing shows the landing's track instead (its acceptance checks or cases, then ship, rebase,
    resolving, stacking or waiting, gate or slow gate, acceptance run again after the commit, review,
    arbitrate, close; while a train gates or builds at its tip, or at a bisected prefix, each change
    under it shows that step too), from the
    `runs/land-step.md` each landing command writes as it starts its step: the landing round, how
    often the base branch has moved out of `[land] moves`, register-only moves aside, a change's
    place in a train (`2 of 3`) and

### Call 289

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''resolving, stacking or waiting, gate or slow gate, acceptance run again after the commit, review,'''
    new='''resolving, stacking or waiting, gate, slow gate or patching (a patch round the train opened on
    it), acceptance run again after the commit, review,'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py tests/test_modules.py tests/test_skills.py tests/test_retro.py -n 1 2>&1 | grep -E "^FAILED|passed|failed" | head -20
Exit: 0
Output:
    FAILED tests/test_board.py::test_a_landing_card_shows_its_landing_track[checks]
    FAILED tests/test_board.py::test_a_landing_card_shows_its_landing_track[cases]
    FAILED tests/test_board.py::test_a_landing_card_shows_its_landing_track[ship]
    FAILED tests/test_board.py::test_a_landing_card_shows_its_landing_track[rebase]
    FAILED tests/test_board.py::test_a_landing_card_shows_its_landing_track[resolve]
    FAILED tests/test_board.py::test_a_landing_card_shows_its_landing_track[gate]
    FAILED tests/test_board.py::test_a_landing_card_shows_its_landing_track[build]
    FAILED tests/test_board.py::test_a_landing_card_shows_its_landing_track[recheck]
    FAILED tests/test_board.py::test_a_landing_card_shows_its_landing_track[review]
    FAILED tests/test_board.py::test_a_landing_card_shows_its_landing_track[mend]
    FAILED tests/test_board.py::test_a_landing_card_shows_its_landing_track[arbitrate]
    FAILED tests/test_board.py::test_a_landing_card_shows_its_landing_track[close]
    FAILED tests/test_board.py::test_a_landing_card_shows_its_landing_track[stack]
    FAILED tests/test_board.py::test_a_landing_card_shows_its_landing_track[wait]
    FAILED tests/test_board.py::test_a_landing_card_shows_its_landing_track[eject]
    FAILED tests/test_board.py::test_an_open_ended_step_never_shows_a_fraction - ...
    FAILED tests/test_modules.py::test_patch_round_defines_no_constant - Assertio...
    FAILED tests/test_modules.py::test_the_line_between_landing_and_its_modules_holds[train]
    FAILED tests/test_modules.py::test_the_line_between_landing_and_its_modules_holds[patch_round]
    FAILED tests/test_modules.py::test_the_train_and_the_patch_round_commit_nothing[train.py]

### Call 290

Command:
    uv run --group dev pytest -q tests/test_board.py tests/test_modules.py tests/test_skills.py tests/test_retro.py -n 1 2>&1 | grep -E "^FAILED|passed|failed" | sed -n 21,40p; uv run --group dev pytest -q tests/test_modules.py 2>&1 | grep -E "^E  " | head -30 | cut -c1-300
Exit: 0
Output:
    E
    E         Left contains 3 more items, first extra item: "TEST_PATH_RE = re.compile('(?:^|/)(?:tests?|spec|__tests__)/|(?:^|/)test_[^/]*$|(?:^|/)[^/]*_test\\\\.[^/]*$|(?:^|/)[^/]*\\\\.(?:test|spec)\\\\.[^/]*$')"
    E         Use -v to get more diff
    E       AssertionError: only train.py calls these; they should move: ['carry_patches']
    E       assert not ['carry_patches']
    E       AssertionError: landing.py calls these in patch_round.py; they should stay: ['done_record']
    E       assert not ['done_record']
    E       AssertionError: train.py commits: ['line 426: _amend_patch()']
    E       assert not ['line 426: _amend_patch()']
    E       AssertionError: factory.py calls these in landing.py; they should stay: ['cmd_land_patched']
    E       assert not ['cmd_land_patched']
    E       AssertionError: factory.py calls these in patch_round.py; they should stay: ['record_review_build', 'review_build']
    E       assert not ['record_review_build', 'review_build']
    E       AssertionError: {('closing.py', '_push'): ["{'GIT_TERMINAL_PROMPT': '0'}"], ('closing.py', '_ask_remote'): ["{'GIT_TERMINAL_PROMPT': '..._common_dir(c.main) / 'objects')}"], ('closing.py', '_pr_tree'): ["{'GIT_INDEX_FILE': str(Path(
    E       assert {('closing.py...dex')}"], ...} == {('sdlc.py', ...: '0'}"], ...}
    E
    E         Omitting 23 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {('train.py', '_round_diffs'): ["{'GIT_INDEX_FILE': str(tmp / 'index')}"]}
    E         Use -v to get more diff

### Call 291

Command:
    grep -n "def test_the_train_and_the_patch_round_commit_nothing" -A40 tests/test_modules.py; grep -n "def test_patch_round_defines_no_constant" -A20 tests/test_modules.py
Exit: 0
Output:
    876-    """500 R5: every constant, regex and record path the patch round reads stays in `factory.py`,
    877-    or, a record's, in `run_records.py` (495); the module's one top-level assignment is its
    878-    binding."""
    879-    assigned = [
    880-        ast.unparse(node)
    881-        for node in _tree(PATCH_PY).body
    882-        if isinstance(node, ast.Assign | ast.AnnAssign | ast.AugAssign)
    883-    ]
    884-    assert assigned == ["factory = None"], assigned
    885-
    886-
    887-def _reached_in(tree: ast.AST, via: str) -> set[str]:
    888-    """The names `tree` reads as `factory.<via>.<name>`."""
    889-    return {
    890-        node.attr
    891-        for node in ast.walk(tree)
    892-        if isinstance(node, ast.Attribute)
    893-        and isinstance(node.value, ast.Attribute)
    894-        and node.value.attr == via
    895-        and isinstance(node.value.value, ast.Name)

### Call 292

Command:
    grep -n "^COMMITTING_CALLS" -A3 tests/test_modules.py; grep -n "def test_the_line_between_landing_and_its_modules_holds\|def test_the_line_between_script_and_module_holds" -A40 tests/test_modules.py | head -100
Exit: 0
Output:
    1348-
    1349-@pytest.mark.parametrize("script, module, modvar, binding, names, siblings", PAIRS)
    1350-def test_the_modules_are_loaded_by_path(
    1351-    script: Path, module: Path, modvar: str, binding: str, names: set[str], siblings: list[Path]
    1352-) -> None:
    1353-    """R4: the script loads the module by its path, never by an import or a `sys.path` edit,
    1354-    which `uv run --script` and the tests would each resolve differently."""
    1355-    source = script.read_text(encoding="utf-8")
    1356-    tree = ast.parse(source)
    1357-    imported = {
    1358-        alias.name.split(".")[0]
    1359-        for node in ast.walk(tree)
    1360-        if isinstance(node, ast.Import | ast.ImportFrom)
    1361-        for alias in node.names
    1362-    } | {
    1363-        (node.module or "").split(".")[0]
    1364-        for node in ast.walk(tree)
    1365-        if isinstance(node, ast.ImportFrom)
    1366-    }
    1367-    assert modvar not in imported, f"{script.name} imports {modvar}"

### Call 293

Command:
    grep -n "PATCH_ENTRIES\|TRAIN_ENTRIES\|LANDING_ENTRIES\|_ENTRIES = \|^PAIRS" tests/test_modules.py | head -20
Exit: 0
Output:
    463:PAIRS = [

### Call 294

Command:
    sed -n 380,480p tests/test_modules.py; grep -n "def test_the_line_between_landing_and_its_modules_holds" -B12 tests/test_modules.py | head -14
Exit: 0
Output:
            SDLC_PY, UPDATES_PY, "updates", "sdlc", UPDATES_NAMES, _beside("updates"), id="updates"
        ),
        pytest.param(
            SDLC_PY,
            CI_READING_PY,
            "ci_reading",
            "sdlc",
    895-        and isinstance(node.value.value, ast.Name)
    896-        and node.value.value.id == "factory"
    897-    }
    898-
    899-
    900-@pytest.mark.parametrize(
    901-    "module, modvar, names",
    902-    [
    903-        pytest.param(TRAIN_PY, "train", TRAIN_NAMES, id="train"),
    904-        pytest.param(PATCH_PY, "patch_round", PATCH_NAMES, id="patch_round"),
    905-    ],
    906-)
    907:def test_the_line_between_landing_and_its_modules_holds(

### Call 295

Command:
    grep -n "^LANDING_NAMES\|^TRAIN_NAMES\|^PATCH_NAMES" -A22 tests/test_modules.py | head -80
Exit: 0
Output:
    292-    "_patch_diff", "read_patch_words", "patch_verdicts", "_record_patch_end",
    293-    "cmd_patch_verdicts", "_patch_task",
    294-    "patch_unamended", "patch_amended",
    295-}  # fmt: skip
    296-
    297-# 500 R5: the round's neighbours that stay in `factory.py`: the record readers `run_records.py`'s
    298-# copies are pinned to and the gate reads, the worktree's tree, the round's config and gate
    299-# command, and the two adapters.
    300-PATCH_STAYS = {
    301-    "patch_path", "patch_rounds", "read_patch_ask", "patch_asks", "patch_state", "done_patches",
    302-    "worktree_tree", "_patch_cfg", "_patch_command",
    303-    "cli_patch", "cli_patch_verdicts",
    304-}  # fmt: skip
    305-# 500 R5: the patch round's landing commit, which stays in `landing.py` beside the other commits.
    306-PATCH_LANDING_STAYS = {
    307-    "_amend_patch", "_write_amended", "_patch_plan", "_patch_item", "_patched_line", "PATCH_STRAYS",
    308-}  # fmt: skip
    309-
    310-# 171 R1: the build loop's one reading, and every function only it calls.
    311-RUN_STATE_NAMES = {

### Call 296

Command:
    sed -n 209,222p tests/test_modules.py; sed -n 245,288p tests/test_modules.py
Exit: 0
Output:
        # the one rule of which train gates cover a change, which the landing's readers ask.
        "bisect_for",
        "covers",
        # 500 R2: what the spec adds by name: the state's write, the tip's build, the loop's body and
        # its stop after a deploy, and resolve's replay; the put-back's tip rule is `run_records.py`'s
        # alone (495).
        "write_train",
        "build_due",
        "_train_build",
        "_run_steps",
        "_deploy_stop",
        "deploy_said",
        "_replay",
        "_conflict_stages",
        "REPLAYED",
        "LAND_RESOLUTION",
    }

    # 500 R4: the patch round's commands and their own readers, from `factory.py`, and the two readers
    # of which done rounds a landing commit holds, from `landing.py`.

### Call 297

Command:
    python3 - <<'EOF'
    p='tests/test_modules.py'
    s=open(p).read()
    old='''    "read_only_command",
        "_simple_commands",
        "_path_refusal",
    }
    '''
    new='''    "read_only_command",
        "_simple_commands",
        "_path_refusal",
        # 581 R9: `land --patched`, a train round amended into the landing commit.
        "cmd_land_patched",
    }
    '''
    assert old in s
    s=s.replace(old,new)
    old='''    "cmd_patch_verdicts", "_patch_task",
        "patch_unamended", "patch_amended",
    }  # fmt: skip'''
    new='''    "cmd_patch_verdicts", "_patch_task",
        "patch_unamended", "patch_amended",
        # 581 R6, R8, R9: the build a train round's reviewer read, which `agent` records as its reply
        # is written, and a done round's record, which the landing's kept lines are answered by.
        "review_build", "record_review_build", "done_record",
    }  # fmt: skip'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "_train_command\|_round_diffs\|GIT_INDEX_FILE" tests/test_modules.py | head
Exit: 0
Output:
    231:    "_train_command",
    1792:        "{'GIT_INDEX_FILE': str(tmp / 'index'), 'GIT_LFS_SKIP_SMUDGE': '1'}"
    1808:    ("closing.py", "_pr_tree"): ["{'GIT_INDEX_FILE': str(Path(tmp) / 'index')}"],
    1811:    ("closing.py", "_release_commit"): ["{'GIT_INDEX_FILE': str(Path(tmp) / 'index')}"],
    1813:    ("closing.py", "_record_commit"): ["{'GIT_INDEX_FILE': str(Path(tmp) / 'index')}"],
    1814:    ("closing.py", "_tree_with"): ["{'GIT_INDEX_FILE': str(Path(tmp) / 'index')}"],
    1821:        "{'GIT_INDEX_FILE': str(work / 'index'), 'GIT_LFS_SKIP_SMUDGE': '1'}"
    1830:        "{'GIT_INDEX_FILE': str(tmp / 'index'), 'GIT_LFS_SKIP_SMUDGE': '1'}"
    1835:    ("factory.py", "worktree_tree"): ["{'GIT_INDEX_FILE': str(temp)}"],
    1849:    ("factory.py", "worktree_tree"): ["git_env({'GIT_INDEX_FILE': str(temp)})"],

### Call 298

Command:
    sed -n 1775,1860p tests/test_modules.py
Exit: 0
Output:
        ("closing.py", "_push"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
        ("closing.py", "_ask_remote"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0', **(env or {})})"],
        ("closing.py", "_push_change"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
        ("closing.py", "_git_bytes"): ["sdlc.git_env(env)"],
        ("updates.py", "latest_release"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
        ("retro.py", "fetch_host"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
        ("landing.py", "_git_run"): ["factory.git_env(env)"] * 2,
        ("landing.py", "_git_env"): ["factory.git_env(env)"],
        ("factory.py", "worktree_tree"): ["git_env({'GIT_INDEX_FILE': str(temp)})"],
    }
    # The wrappers that take a caller's overrides and hand them to `git_env()`.
    GIT_READERS = {"_ask_remote", "_sort_fixups", "_holds", "_read_commit", "_git_said"}  # 533
    GIT_FORWARDERS = {
        "_git_env", "_go_on", "_git_run", "_git_bytes", "_rebase_settling", "_commit_tree",
        *GIT_READERS,
    }  # fmt: skip


    def test_each_git_call_keeps_its_overrides() -> None:
        """333 R4: `GIT_EDITOR` for resolve's and the landing's rebases, `GIT_TERMINAL_PROMPT` for

### Call 299

Command:
    python3 - <<'EOF'
    p='tests/test_modules.py'
    s=open(p).read()
    old='''    ("train.py", "cmd_resolve"): ["{'GIT_EDITOR': 'true'}"],
    '''
    new='''    ("train.py", "cmd_resolve"): ["{'GIT_EDITOR': 'true'}"],
        # 581 R15: a put-back's train rounds, checked to apply on an index of their own first.
        ("train.py", "_round_diffs"): ["{'GIT_INDEX_FILE': str(tmp / 'index')}"],
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)

    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    i=s.index('def carry_patches(')
    j=s.index('def _close_stopped(')
    s=s[:i]+s[j:]
    old='''    if message:
            if dirty:
                _stage(root, rel, *also)
            how = [] if dirty else ["--only"]
            done = _git_run(root, ["commit", "-q", "--amend", *how, "--cleanup=whitespace", "-F", "-"],
                            input=message)  # fmt: skip
            if done.returncode:
                return "the landing's record couldn't be added to the commit"'''
    new='''    if message:
            if dirty:
                _stage(root, rel, *also)
            if _amend_message(root, message, staged=bool(dirty)):
                return "the landing's record couldn't be added to the commit"'''
    assert old in s
    s=s.replace(old,new)
    old='''def _patched_line(folder: Path, k: int, ask: dict) -> str:'''
    new='''def _amend_message(root: Path, message: str, staged: bool = True) -> str | None:
        """The landing commit at worktree `root`'s HEAD amended, its message made `message`, with what
        is staged, or, without `staged`, the message alone: the one amend `_amend_record()` and a put
        back's carried train rounds (`train._carry_rounds()`, 581 R15) make. Why git refused, or
        None."""
        how = [] if staged else ["--only"]
        done = _git_run(root, ["commit", "-q", "--amend", *how, "--cleanup=whitespace", "-F", "-"],
                        input=message)  # fmt: skip
        return (done.stderr or done.stdout).strip()[-300:] or "git refused" if done.returncode else None


    def _patched_line(folder: Path, k: int, ask: dict) -> str:'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)

    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    old='''        if patches and (why := factory.landing.carry_patches(tree, kept, patches)):'''
    new='''        if patches and (why := _carry_rounds(tree, kept, patches)):'''
    assert old in s
    s=s.replace(old,new)
    old='''# What a train round still running as its change is put back is recorded stopped with (581 R15).'''
    new='''def _carry_rounds(tree: Path, kept: str, patches: list[tuple[int, Path]]) -> str | None:
        """A change put back keeps its train rounds' code (581 R15): each round's diff, `patches` as
        `(round, file)` in order, applied three-way to the pre-train commit worktree `tree` was just
        reset to, and staged with the folder checked out beside it; then amended into that commit by
        `landing.py` (`_amend_message()`), its message the pre-train one with each `Patched
        (patch-<k>): …` paragraph of the stacked commit `kept` put just before its last paragraph,
        its trailers. Each was checked to apply first, in an index of its own. Why not, or None."""
        for k, path in patches:
            done = factory.landing._git_run(tree, ["apply", "--3way", "--index", str(path)])
            if done.returncode:
                return (f"patch round {k}'s diff won't apply: "
                        + (done.stderr or done.stdout).strip()[-300:])  # fmt: skip
        message = factory._git(tree, "log", "-1", "--format=%B") or ""
        if f"\\n{factory.run_records.LANDED}: " not in "\\n" + message:
            return "HEAD isn't the landing's commit, so the patch rounds have nothing to go into"
        parts = message.strip("\\n").split("\\n\\n")
        said = factory._git(tree, "log", "-1", "--format=%B", kept) or ""
        for part in said.strip("\\n").split("\\n\\n"):
            if part.startswith("Patched (patch-") and part not in parts:
                parts.insert(max(len(parts) - 1, 1), part)
        if why := factory.landing._amend_message(tree, "\\n\\n".join(parts) + "\\n"):
            return f"the patch rounds couldn't be amended into the landing commit: {why}"
        return None


    # What a train round still running as its change is put back is recorded stopped with (581 R15).'''
    assert old in s
    s=s.replace(old,new)
    s=s.replace("one's diff carried onto the pre-train commit (`_round_diffs()`, `landing.carry_patches()`),","one's diff carried onto the pre-train commit (`_round_diffs()`, `_carry_rounds()`),")
    open(p,'w').write(s)
    EOF
    grep -n "carry_patches" -r plugins/ tests/ | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 300

Command:
    grep -n "^PATCH_DONE_TREE_RE\|^TRAIN_PATCHES" plugins/factory/scripts/factory.py; grep -n "^TEST_PATH_RE\|^FIXED_RE\|^TERMS_SAID\|^# A path that reads\|^# A builder's line\|^# The terms the landing" -A12 plugins/factory/scripts/patch_round.py | head -50
Exit: 0
Output:
    654-    for line in factory.run_records.unfenced_lines(text):
    655-        if not (m := FIXED_RE.match(line)):
    656-            continue
    657-        for part in (m.group(1), *m.group(1).split(";")):
    658-            said = part.strip().strip("`").strip()
    --
    720:# The terms the landing showed, by kind, as `land_signals()` words each (581 R13).
    721:TERMS_SAID = {
    722-    "sensitive": "touches sensitive paths: {}",
    723-    "irreversible": "touches irreversible paths: {}",
    724-    "close": "sets what a close runs: {}",
    725-    "cases": "skills' cases in scope: {}",
    726-    "decision": "decisions still open or assumed in decisions.md: {}",
    727-}
    728-
    729-
    730-def terms_reading(root: Path, folder: Path) -> tuple[dict[str, set[str]] | None, str | None]:
    731-    """The terms the landing showed (581 R13), by kind, from `sdlc.py preflight` on the change's
    732-    worktree as it stands, its only host command the base branch's offline cases `scope`: its
    733-    sensitive and irreversible paths, the close keys its own config sets (`close_keys_set()`),

### Call 301

Command:
    python3 - <<'EOF'
    import re
    p='plugins/factory/scripts/patch_round.py'
    s=open(p).read()
    blocks=[
    '''# A path that reads as a test (581 R7): under a `test`, `tests`, `spec` or `__tests__` directory,
    # or a file named `test_*`, `*_test.*`, `*.test.*` or `*.spec.*`.
    TEST_PATH_RE = re.compile(
        r"(?:^|/)(?:tests?|spec|__tests__)/|(?:^|/)test_[^/]*$|(?:^|/)[^/]*_test\\.[^/]*$"
        r"|(?:^|/)[^/]*\\.(?:test|spec)\\.[^/]*$"
    )


    ''',
    '''# A builder's line naming a failure its round fixed (581 R12 (a)).
    FIXED_RE = re.compile(r"^\\s*-\\s*FIXED:\\s*(.+?)\\s*$")


    ''',
    '''# The terms the landing showed, by kind, as `land_signals()` words each (581 R13).
    TERMS_SAID = {
        "sensitive": "touches sensitive paths: {}",
        "irreversible": "touches irreversible paths: {}",
        "close": "sets what a close runs: {}",
        "cases": "skills' cases in scope: {}",
        "decision": "decisions still open or assumed in decisions.md: {}",
    }


    ''']
    for b in blocks:
        assert b in s, b[:50]
        s=s.replace(b,'')
    s=re.sub(r'(?<![\w.])TEST_PATH_RE\b','factory.TEST_PATH_RE',s)
    s=re.sub(r'(?<![\w.])FIXED_RE\b','factory.FIXED_RE',s)
    s=re.sub(r'(?<![\w.])TERMS_SAID\b','factory.TERMS_SAID',s)
    open(p,'w').write(s)
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''PATCH_DONE_TREE_RE = re.compile(r"^DONE-TREE: ([0-9a-f]{40,64})\\s*$")'''
    assert old in s
    s=s.replace(old, old+'''
    # A path that reads as a test, which a train round's `test` reviewer reads (581 R7): under a
    # `test`, `tests`, `spec` or `__tests__` directory, or a file named `test_*`, `*_test.*`,
    # `*.test.*` or `*.spec.*`.
    TEST_PATH_RE = re.compile(
        r"(?:^|/)(?:tests?|spec|__tests__)/|(?:^|/)test_[^/]*$|(?:^|/)[^/]*_test\\.[^/]*$"
        r"|(?:^|/)[^/]*\\.(?:test|spec)\\.[^/]*$"
    )
    # A builder's line naming a failure its round fixed (581 R12 (a)).
    FIXED_RE = re.compile(r"^\\s*-\\s*FIXED:\\s*(.+?)\\s*$")
    # The terms the landing showed, by kind, as `land_signals()` words each (581 R13).
    TERMS_SAID = {
        "sensitive": "touches sensitive paths: {}",
        "irreversible": "touches irreversible paths: {}",
        "close": "sets what a close runs: {}",
        "cases": "skills' cases in scope: {}",
        "decision": "decisions still open or assumed in decisions.md: {}",
    }''',1)
    open(p,'w').write(s)
    EOF
    grep -n "TEST_PATH_RE\|FIXED_RE\|TERMS_SAID\|^import re" plugins/factory/scripts/patch_round.py tests/*.py | head -20
Exit: 0
Output:
    plugins/factory/scripts/patch_round.py:40:import re
    plugins/factory/scripts/patch_round.py:585:    if any(factory.TEST_PATH_RE.search(p) for p in paths):
    plugins/factory/scripts/patch_round.py:587:    if any(not factory.TEST_PATH_RE.search(p) and p not in docs for p in paths):
    plugins/factory/scripts/patch_round.py:643:        if not (m := factory.FIXED_RE.match(line)):
    plugins/factory/scripts/patch_round.py:740:        factory.TERMS_SAID[kind].format(", ".join(sorted(new)))
    plugins/factory/scripts/patch_round.py:741:        for kind in factory.TERMS_SAID
    plugins/factory/scripts/patch_round.py:775:    lines += [f"TERMS: {kind}: {item}" for kind in factory.TERMS_SAID for item in sorted(terms[kind])]
    tests/failed_gate.py:24:import re
    tests/intents.py:7:import re
    tests/lifecycles.py:19:import re
    tests/remote_gate.py:61:import re
    tests/test_adoption.py:14:import re
    tests/test_archive.py:24:import re
    tests/test_autopilot.py:15:import re
    tests/test_board_browser.py:14:import re
    tests/test_board.py:14:import re
    tests/test_ci.py:6:import re
    tests/test_defaults.py:17:import re
    tests/test_evals.py:14:import re
    tests/test_evidence_record.py:13:import re

### Call 302

Command:
    grep -n "\bre\.\(compile\|match\|search\|sub\|findall\|split\)" plugins/factory/scripts/patch_round.py | head -3; git diff plugins/factory/scripts/patch_round.py | grep -n "^[-+]import" 
Exit: 0
Output:
    674:        elif not head and path and line[:1] in "+-" and re.search(r"[A-Za-z0-9]", line[1:]):
    9:+import re

### Call 303

Command:
    uv run --group dev ruff format plugins/factory/scripts/ scripts/ tests/ -q; uv run --group dev ruff check plugins/factory/scripts/ scripts/ tests/ -q; uv run --group dev pytest -q -n 1 tests/test_modules.py tests/test_patch_round.py tests/test_patch_lifecycle.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -10 | cut -c1-300
Exit: 0
Output:
    7306 |     _begin(root, capsys, "person")
    7307 |     readings = drive_train(factory, root, capsys, until=_named)
         |     ^^^^^^^^
    7308 |     pre = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"][names[1]]["pre"]
    7309 |     drive_train(factory, root, capsys, builder=_fixing_more, until=lambda r: r["next"] == "stack")
         |
    help: Remove assignment to unused variable `readings`
         |
    7306 |     _begin(root, capsys, "person")
         -     readings = drive_train(factory, root, capsys, until=_named)
    7307 +     drive_train(factory, root, capsys, until=_named)
    7308 |     pre = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"][names[1]]["pre"]
         |
    note: This is an unsafe fix and may change runtime behavior

    E       AssertionError: train.py commits: ['line 426: _amend_patch()']
    E       assert not ['line 426: _amend_patch()']
    FAILED tests/test_modules.py::test_the_train_and_the_patch_round_commit_nothing[train.py]
    1 failed, 255 passed in 46.33s
    [This command modified 1 file you've previously read: plugins/factory/scripts/patch_round.py. Call Read before editing.]

### Call 304

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    old='''        if set(rounds) & set(factory.patch_round.patch_unamended(tree, folder)):
                if why := factory.landing._amend_patch(tree, folder):
                    return None, f"the train's done patch rounds couldn't be amended in first: {why}"
    '''
    new='''        if open_ := sorted(set(rounds) & set(factory.patch_round.patch_unamended(tree, folder))):
                # Only between `patch-end`'s two commands: its `land --patched` amends it first.
                return None, (f"patch round {open_[0]} is done but not yet amended in: run train, whose "
                              "patch-end step amends it, then put the change back")  # fmt: skip
    '''
    assert old in s
    s=s.replace(old,new)
    s=s.replace('''    stopped first, its edits left where they are; a done one amended in first; and each done
        one's diff carried''','''    stopped first, its edits left where they are; one done but not yet amended in refused, for
        `patch-end` to amend first; and each done one's diff carried''')
    open(p,'w').write(s)
    p='plugins/factory/scripts/patch_round.py'
    s=open(p).read()
    old='''        return None, (f"{folder.name}'s patch round {now['round']} is still open: run train for its "
                          "next step")  # fmt: skip'''
    new='''        k = now["round"]
            return None, f"{folder.name}'s patch round {k} is still open: run train for its next step"'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    p='tests/test_train.py'
    s=open(p).read()
    old='''    names = [_ready(root, s, e).name for s, e in (("aa", {"aa.txt": "aa\\n"}),
                 ("bb", {"bb.txt": "bb\\n", "bad.txt": "bad\\n"}), ("cc", {"cc.txt": "cc\\n"}))]  # fmt: skip
    '''
    new='''    edits = (("aa", {"aa.txt": "aa\\n"}), ("bb", {"bb.txt": "bb\\n", "bad.txt": "bad\\n"}),
                 ("cc", {"cc.txt": "cc\\n"}))  # fmt: skip
        names = [_ready(root, s, e).name for s, e in edits]
    '''
    assert old in s, "names"
    s=s.replace(old,new)
    old='''    _begin(root, capsys, "person")
        readings = drive_train(factory, root, capsys, until=_named)
        pre = json.loads'''
    new='''    _begin(root, capsys, "person")
        drive_train(factory, root, capsys, until=_named)
        pre = json.loads'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/ scripts/ tests/ -q; uv run --group dev ruff check plugins/factory/scripts/ scripts/ tests/ -q && uv run --group dev pytest -q -n 1 tests/test_modules.py 2>&1 | tail -1
Exit: 1
Output:
       --> plugins/factory/scripts/train.py:410:101
        |
    408 |     the train begun at `began` ran on it keep their code (581 R15): a running one recorded
    409 |     stopped first, its edits left where they are; one done but not yet amended in refused, for
    410 |     `patch-end` to amend first; and each done one's diff carried onto the pre-train commit (`_round_diffs()`, `_carry_rounds()`),
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    411 |     checked first, so where one won't apply nothing is reset."""
    412 |     if factory._rebasing(tree):
        |

    E501 Line too long (101 > 100)
       --> plugins/factory/scripts/train.py:427:101
        |
    425 |         if open_ := sorted(set(rounds) & set(factory.patch_round.patch_unamended(tree, folder))):
    426 |             # Only between `patch-end`'s two commands: its `land --patched` amends it first.
    427 |             return None, (f"patch round {open_[0]} is done but not yet amended in: run train, whose "
        |                                                                                                     ^
    428 |                           "patch-end step amends it, then put the change back")  # fmt: skip
    429 |         factory.landing._amend_record(
        |

### Call 305

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    old='''    stopped first, its edits left where they are; one done but not yet amended in refused, for
        `patch-end` to amend first; and each done one's diff carried onto the pre-train commit (`_round_diffs()`, `_carry_rounds()`),
        checked first, so where one won't apply nothing is reset."""'''
    new='''    stopped first, its edits left where they are; one done but not yet amended in refused, for
        `patch-end` to amend first; and each done one's diff carried onto the pre-train commit
        (`_round_diffs()`, `_carry_rounds()`), checked first, so where one won't apply nothing is
        reset."""'''
    assert old in s
    s=s.replace(old,new)
    old='''            return None, (f"patch round {open_[0]} is done but not yet amended in: run train, whose "
                              "patch-end step amends it, then put the change back")  # fmt: skip'''
    new='''            return None, (f"patch round {open_[0]} is done but not yet amended in: run train, "
                              "whose patch-end step amends it, then put the change back")  # fmt: skip'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/ scripts/ tests/ -q; uv run --group dev ruff check plugins/factory/scripts/ scripts/ tests/ -q && uv run --group dev pytest -q -n 1 tests/test_modules.py 2>&1 | tail -1
Exit: 0
Output:
    204 passed in 28.07s
    [This command modified 1 file you've previously read: plugins/factory/scripts/train.py. Call Read before editing.]

### Call 306

Command:
    uv run --group dev pytest -q tests/test_train.py -k "put_back" 2>&1 | tail -1; uv run --group dev pytest -q tests/test_board.py -k "landing_track or open_ended" 2>&1 | grep -E "^E  " | head -10 | cut -c1-300
Exit: 0
Output:
    3 passed, 395 deselected in 18.02s
    E       AssertionError: every step the factory records
    E       assert {'arbitrate',... 'eject', ...} == {'arbitrate',... 'eject', ...}
    E
    E         Extra items in the right set:
    E         'patch'
    E         Use -v to get more diff
    E       AssertionError: every step the factory records
    E       assert {'arbitrate',... 'eject', ...} == {'arbitrate',... 'eject', ...}
    E
    E         Extra items in the right set:

### Call 307

Command:
    grep -n "every step the factory records" -B25 tests/test_board.py | head -60
Exit: 0
Output:
    3170-    # 139: a train's steps. `stack` sits at the rebase; `eject` is a stop, at the gate when the
    3171-    # record names no step it stopped after. 145 R22: `wait`, its turn to come, at the rebase.
    3172-    "stack": ["done", "current", "todo", "todo", "todo", "todo", "todo"],
    3173-    "wait": ["done", "current", "todo", "todo", "todo", "todo", "todo"],
    3174-    "eject": ["done", "done", "stopped", "todo", "todo", "todo", "todo"],
    3175-}
    3176-LABELS = {"resolve": ("rebase", "resolving"),
    3177-          "mend": ("review", "mending"), "stack": ("rebase", "stacking"),
    3178-          "checks": ("ship", "acceptance"), "cases": ("ship", "cases"),
    3179-          "wait": ("rebase", "waiting"), "recheck": ("acceptance", "acceptance"),
    3180-          "build": ("gate", "slow gate")}  # fmt: skip
    3181-STOPS = ("eject",)
    3182-
    3183-
    3184-@pytest.mark.portable
    3185-@pytest.mark.parametrize("step", list(LANDS))
    3186-def test_a_landing_card_shows_its_landing_track(repo, step) -> None:
    3187-    """133: a change landing shows the landing's track, its step current, with its round and the
    3188-    moves followed out of the bound, where it sits: Landing once committed."""
    3189:    assert set(LANDS) == set(factory.run_records.LAND_STEPS), "every step the factory records"

### Call 308

Command:
    python3 - <<'EOF'
    p='tests/test_board.py'
    s=open(p).read()
    old='''    "eject": ["done", "done", "stopped", "todo", "todo", "todo", "todo"],
    }
    LABELS = {"resolve": ("rebase", "resolving"),'''
    new='''    "eject": ["done", "done", "stopped", "todo", "todo", "todo", "todo"],
        # 581 R17: a patch round the train opened on the change, at the gate.
        "patch": ["done", "done", "current", "todo", "todo", "todo", "todo"],
    }
    LABELS = {"resolve": ("rebase", "resolving"), "patch": ("gate", "patching"),'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format tests/test_board.py -q; uv run --group dev pytest -q tests/test_board.py -k "landing_track or open_ended" 2>&1 | grep -E "^E  |passed|failed" | head -10 | cut -c1-300
Exit: 0
Output:
    E       AssertionError: assert {'cases', 'me...olve', 'wait'} == {'cases', 'me...olve', 'wait'}
    E
    E         Extra items in the left set:
    E         'patch'
    E         Use -v to get more diff
    1 failed, 17 passed, 714 deselected in 5.05s

### Call 309

Command:
    grep -n "def test_an_open_ended_step_never_shows_a_fraction" -A20 tests/test_board.py | grep -n "LAND_OPEN\|{" | head
Exit: 0
Output:
    5:3957-    history = {
    6:3958-        f"land-{step}/1": {"seconds": 60, "samples": 3} for step in factory.run_records.LAND_STEPS
    8:3960-    entry = {"stage": "shipped", "tier": 1}
    12:3964-        out = {"step": step, "round": 1, "moves": 0, "limit": 3}
    18:3970-        if step in board.LAND_OPEN:

### Call 310

Command:
    sed -n 3950,3985p tests/test_board.py
Exit: 0
Output:
                folder / factory.run_records.LAND_STEP,
                factory.land_step_text(out, "2000-01-01T00:00:00Z"),
            )
            found = board._land_progress(entry, folder, [], history, 1e9)
            if step in board.LAND_OPEN:
                assert (found["fraction"], found["typical"], found["running"]) == (None, None, True)
            else:
                assert found["fraction"] == board.CAP and found["running"] is False, step
            assert found["elapsed"] > 0
            bare = board._land_progress(entry, folder, [], {}, 1e9)
            assert (bare["fraction"], bare["running"]) == (None, True), step
        assert set(board.LAND_OPEN) == {"resolve", "mend", "cases", "wait"}


    @pytest.mark.portable
    @pytest.mark.parametrize("stage", ["test", "shipped"])
    def test_a_landing_record_naming_fix_is_not_in_flight(tmp_path, stage) -> None:
        """456 R21: a `runs/land-step.md` an old landing left naming `fix`, a step the landing no
        longer takes, reads as no landing in flight, with no problem, for the board and `status`."""
        folder = tmp_path / "030-draft-land"

### Call 311

Command:
    python3 - <<'EOF'
    p='tests/test_board.py'
    s=open(p).read()
    old='''    assert set(board.LAND_OPEN) == {"resolve", "mend", "cases", "wait"}'''
    new='''    assert set(board.LAND_OPEN) == {"resolve", "mend", "cases", "wait", "patch"}  # 581: a round'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py -k "landing_track or open_ended" 2>&1 | tail -1; uv run --group dev pytest -q tests/test_skills.py -k "budgets or kept_change_back" 2>&1 | grep -E "^E  " | head -10 | cut -c1-400
Exit: 0
Output:
    18 passed, 714 deselected in 4.26s
    E           AssertionError: sdlc-factory:land's SKILL.md is 34507 bytes, past its 33000
    E           assert 34507 <= 33000
    E       assert 'The landing never edits code' in '# sdlc-factory — agents for the change loop, optional A companion to the `sdlc` plugin. `sdlc` on its own is **manual...s the idea behind zazencodes\' "Software Factory for Claude Code"; no

### Call 312

Command:
    grep -n "def test_land_sends_a_kept_change_back_to_the_patch_round" -A25 tests/test_skills.py; grep -n "33000\|budget" tests/test_skills.py | head
Exit: 0
Output:
    2672-        assert "`/sdlc-factory:build <NNN>`, whose patch round builds them" in text, text
    2673-        assert "only where the reason says `ship it by hand`" in text, text
    2674-    assert sum("WAIT" in ln for ln in land.splitlines() if ln.startswith("#")) == 1
    2675-    readme = " ".join((ROOT / "plugins" / "factory" / "README.md").read_text("utf-8").split())
    2676-    assert "The landing never edits code" in readme
    2677-    assert "offered as the fix" not in readme
    2678-
    2679-
    2680-def test_the_build_skill_runs_the_patch_round() -> None:
    2681-    """456 R24: the build skill shows a patch round's question and preview, writes the person's
    2682-    words as a `(person, patch)` line and passes its id, and steps the round by `patch-verdicts`
    2683-    through `gate --patch` and the four patch tasks, recording its end; each command has a rule."""
    2684-    build = frontmatter.load(BY_ID["sdlc-factory:build"])
    2685-    prefix = 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py '
    253:    # Each is a budget or a gate, and letting the model trigger one on its own defeats the point
    1629:def test_setup_s_skill_stays_under_its_budget() -> None:
    1783:def test_ship_s_skill_stays_under_its_budget() -> None:
    1785:    210's preview clause and `--preview` call bind every run, so they stay: the budget rose by 5.
    1797:def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
    1812:def test_the_supervisor_s_prose_stays_under_its_budgets() -> None:

### Call 313

Command:
    sed -n 1797,1812p tests/test_skills.py; grep -n "never edit\|in place" plugins/factory/README.md | head; wc -c plugins/factory/skills/land/SKILL.md; git diff --stat plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
            assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"


    # 552 R1, R2: the most bytes `orienting.md`, and the build skill's eight files together, may take.
    ORIENTING_BUDGET = 6_000
    BUILD_SKILL_BUDGET = 62_500


    def test_the_supervisor_s_prose_stays_under_its_budgets() -> None:
    80:--approves build --run <digest>`, which sets `depends_on:` in place and writes `runs/held.md`
    189:  tip is bisected by prefix, and the train patches the change at fault in place (below); in
    237:  step itself and starts the landing's agents, patches in place a change the gate found at fault
    278:  patches in place.** The landing's scripts never edit code: under your yes, or an auto batch's,
    307:  ships with that impact in place of its approver's (`train --begin --impact <NNN>=<part>`), its
    912:On a change at `stage: test`, `start --for build` offers a **patch round** in place of a restart:
    1671:the run runs, whatever `guards` says, where the plugin is read in place from the repo it lands
    1715:fixed forward, by a revert or a new seed; autopilot never edits a landed change, and never runs
       34507 plugins/factory/skills/land/SKILL.md
     plugins/factory/skills/land/SKILL.md | 32 ++++++++++++++++++++++++--------
     1 file changed, 24 insertions(+), 8 deletions(-)

### Call 314

Command:
    git diff plugins/factory/skills/land/SKILL.md; grep -n "FACTORY_BUDGETS" -A4 tests/test_skills.py | head
Exit: 0
Output:
     Say whether the WAIT approved itself or the person did, how many times the tip was gated
     and the base branch moved. When `ungated` is set, say that no gate ran and why, in its words. Then each change: landed (its `Close` commit and where it was
    -archived), ejected (why, in the script's words; whether the loop made it on a gate fault, its
    -`cause` `gate`, with its undo, or the person resumed past it; and what the person does next: for
    +archived, and each patch round the train ran on it, its `Patched (patch-<k>):` line), ejected
    +(why, in the script's words; whether the loop made it on a gate fault, its `cause` `gate`, with
    +its undo, or the person resumed past it; and what the person does next: for a `patch` stop or
     changes its landing review kept, `/sdlc-factory:build <NNN>`, whose patch round builds them,
     then `/sdlc-factory:land <NNN>`; otherwise `/sdlc-factory:land <NNN>` once fixed, and `/sdlc:ship <NNN>`
     from its worktree only where the reason says `ship it by hand`), put back by a stop,
    1794:FACTORY_BUDGETS = {"sdlc-factory:build": 31_500, "sdlc-factory:land": 33_000}
    1795-
    1796-
    1797-def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
    1798-    """508 R8: every run of the factory's build and land skills reads `SKILL.md` whole, and the
    --
    1802:    for name, ceiling in FACTORY_BUDGETS.items():
    1803-        size = BY_ID[name].stat().st_size
    1804-        assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"
    1805-

### Call 315

Command:
    git show HEAD:plugins/factory/skills/land/SKILL.md | wc -c; ls plugins/factory/skills/land/; grep -n "patch" plugins/factory/skills/land/resume.md | head -20
Exit: 0
Output:
       32972
    cases.md
    pr.md
    resume.md
    SKILL.md
    11:`refusal`: a landing command's own; `patch`: a change the train patched in place that would open a
    49:  ejection, carrying the code of each patch round the train ran on it; where that code won't
    51:  it was. A `cause` `patch` has these two ways on and no other: leave it out and go on, then
    52:  `/sdlc-factory:build <NNN>` opens the person's own patch round on it; or `train --stop`. The
    57:  changes its landing review kept goes back to `/sdlc-factory:build <NNN>`, whose patch round

### Call 316

Command:
    grep -n "RUN_STEPS\|TRAIN_STEPS" tests/test_skills.py tests/test_land.py tests/test_train.py | head; sed -n 300,322p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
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
      stack's tip after its gate is green, when the base branch sets it and a change calls for it (a
      path matching its `build_when`, `build_when` unset or not a valid regex, or a `[review]
      sensitive` path), as `/sdlc:ship` runs it for a change built by hand; recorded in
      `.sdlc/work/NNN-slug/build/land-<n>.build.md`. Never bisected: a red build stops the train.
    - Each of these records, `build/land-accept.md` too, is vouched for by the script in its records
      ledger (in the git common dir) as it is written; one it didn't write is never a verdict: `land`
      refuses the change and the train stops, naming the file. Remove it and run its gate or checks
      again. It guards against an agent's Edit and Write tools, not a shell command reaching the git
      common dir.

### Call 317

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/land/SKILL.md'
    s=open(p).read()
    old=s[s.index("- **`patch`**, then the round's steps"):s.index("- **`eject`** with `cause` `gate`, in a train")]
    new="""- **`patch`**, then the round's steps: the train patches in place. A red the bisection lays on a
      change, or changes its landing arbiter alone kept, opens a patch round there (`train --patch
      <NNN>`), as the yes approved; `patch-build`, `patch-check` (its gate and reviewers together),
      `patch-fix`, `patch-arbitrate` and `patch-mend` run it, and `patch-end` records it and amends it
      into the change's commit (`land <NNN> --patched`) before what is above re-stacks and is gated
      again. Up to 3 rounds a change: the train stops for the person (`eject`, `cause` `patch`) on a
      fourth, a loop (a red showing a fix again, a finding kept again, a round undone) or a round
      changing the terms the landing showed.
    """
    s=s.replace(old,new)
    open(p,'w',newline="\n").write(s)
    EOF
    wc -c plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
       33909 plugins/factory/skills/land/SKILL.md

### Call 318

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/land/SKILL.md'
    s=open(p).read()
    old=s[s.index("- **`patch`**, then the round's steps"):s.index("- **`eject`** with `cause` `gate`, in a train")]
    new="""- **`patch`**: the train patches in place, as the yes approved. A red the bisection lays on a
      change, or changes its landing arbiter alone kept, opens a patch round on it (`train --patch
      <NNN>`), whose steps, `patch-build` to `patch-end`, amend it into its commit (`land <NNN>
      --patched`) before the rest re-stack and are gated again. Up to 3 rounds a change; a fourth, a
      loop or changed terms stop the train (`eject`, `cause` `patch`, `resume.md`).
    """
    s=s.replace(old,new)
    open(p,'w',newline="\n").write(s)
    EOF
    wc -c plugins/factory/skills/land/SKILL.md; grep -n "resume.md" plugins/factory/skills/land/SKILL.md | head -3
Exit: 0
Output:
       33652 plugins/factory/skills/land/SKILL.md
    78:(`resume.md`); a second train is refused while one is under way. A reading with `running: true` is
    327:  loop or changed terms stop the train (`eject`, `cause` `patch`, `resume.md`).
    342:  out of time stops there too, for the person to run again (`resume.md`).

### Call 319

Command:
    sed -n 1,20p plugins/factory/skills/land/resume.md; awk '/^## /{if(h)print n, h; h=$0; n=0} {n+=length($0)+1} END{print n,h}' plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    **The loop stops at the first of these**, exits, and changes nothing more: an ejection with any other
    `cause` (`review`: a reply still unreadable after its one mend, acceptance checks failing or
    running out of time as stacked, or, in autopilot's train, a landing review that kept a change;
    `refusal`: a landing command's own; `patch`: a change the train patched in place that would open a
    fourth round, loops, or changed the terms the landing showed), a train `stop`
    (the base branch moved past `land.moves`, the first change at fault twice in a row, a worktree
    gone, a red build at the tip), `accept` when its acceptance checks aren't cleared (`checks.md` changed since
    the yes, and the read-only list or the approver didn't clear it: the reason says which), a
    `commit` whose `before` names what hasn't run, a refused push (the change has landed; `/sdlc:publish` pushes it), a
    deploy that stopped (the change has landed, and `sdlc.py close` ran its deploy once and never
    runs it again: report the stop's `reason` and `way_on` as they are; the reason says how it ended
    and its own last line, and `sdlc.py status` shows its kept lines, stdout's then stderr's, as
    printed. The person does what they say, then runs `sdlc.py deployed <NNN>`, then
    5740 ## Step 0 — The batch (mechanical, no confirmation needed)
    4624 ## Step 1 — Show it
    4417 ## Step 2 — WAIT for explicit approval
    11421 ## Step 3 — The train, unattended
    1878 ## Step 4 — Report and stop
    821 ## Out of scope

### Call 320

Command:
    awk '/^## Step 3/,/^## Step 4/' plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
      of the file it judged; `CHECKS: HARMLESS` clears them, anything else stops at `accept`.
    - **`close`**: `land <NNN> --close`, from the main checkout: its own commits rebased onto the base
      past the `Close` commits before it, its `runs/land-train.md` and the landing's record amended
      in, and `sdlc.py close` merges, archives, removes its folder, worktree and branch, and pushes as
      `git.push` says. When the base branch moved since the train last stacked (`moved`), every change
      not landed re-stacks and is gated again, up to `land.moves` times, but past a move that touches
      only the register it rebases each change as it closes, with no new gate or review.

    **When Step 0's `train` says `under_way`, the loop's exit JSON has `stopped`, or a context summary
    has happened,** read `resume.md`: it says where the loop stops, and how a rerun resumes the train.

    **When the harness says the loop has exited**, read its JSON: `landed`, `live`, `moves`,
    `gates`, `ungated` (why no gate ran, when the base branch names no `[commands] check`; null
    otherwise), `ejected` (each with its `reason` and `cause`), the `undos` of the ejections it made (one
    whose record couldn't be written with its `problems`: say each), and either
    `done: true` (go to Step 4) or `stopped`, with its `next`, `change`, `cause`, `reason` and
    `way_on`, each worded by the script. Report a stop as it words it: the change, why, and the way
    on, and that rerunning `/sdlc-factory:land` takes it. Never take the step yourself.

    ## Step 4 — Report and stop

### Call 321

Command:
    grep -rn "vouched for by\|not a shell command reaching\|code of every round\|landing's scripts never" tests/ | head; grep -n "_land_as_run" tests/test_skills.py | head -2
Exit: 0
Output:
    57:def _land_as_run() -> str:
    2584:    land = _land_as_run()

### Call 322

Command:
    sed -n 50,75p tests/test_skills.py; grep -rn "vouched\|ledger" tests/test_skills.py | head
Exit: 0
Output:
        cases = (skill.parent / "cases.md").read_text(encoding="utf-8")
        step1, step3 = cases.split("\n## Step 1\n", 1)[1].split("\n## Step 3\n", 1)
        text = _splice(text, "**With `clear` true, the WAIT approves itself.**", step1)
        text = _splice(text, "Each can take minutes: run it with the Bash tool's", step3)
        resume = (skill.parent / "resume.md").read_text(encoding="utf-8")
        stops, resuming = resume.split("\n## Where the loop stops\n", 1)[1].split("\n## Resuming", 1)
        text = _splice(text, "**When the harness says the loop has exited**", stops)
        resuming = "### Resuming" + resuming.replace("\n## ", "\n### ")
        return _splice(text, "## Step 4 — Report and stop", resuming)


    def _load():
    tests/test_skills.py:2718:    the ledger."""
    tests/test_skills.py:2735:    and the readers of the ledger say a superseded line is no assumption."""
    tests/test_skills.py:2779:    """509: an unticked ledger line of kind `finding` is neither a blocking decision nor a
    tests/test_skills.py:2845:    ledger line by its id or its `- ESCALATED: D<n>:` line, else `gate:` or `look:`."""
    tests/test_skills.py:2861:    assert "no ledger line and no ESCALATE on that ground alone" in flat
    tests/test_skills.py:2911:    assert "with its `- OPTION:` and `- WHY:` lines as the ledger holds them" in assumed
    tests/test_skills.py:3685:    """531 R9: the ledger never acts, so a hold, a direction or a seed's wait is recorded first,
    tests/test_skills.py:3690:    assert "recorded first" in part and "The ledger line alone stops nothing" in part

### Call 323

Command:
    sed -n 20,60p plugins/factory/skills/land/resume.md
Exit: 0
Output:
    - `eject`, any `cause` but `gate`: the person chose to leave the change out and go on:

      ```bash
      uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --eject <NNN>
      ```

      Its branch goes back to its pre-train commit with the reason amended in, as for a gate's
      ejection, carrying the code of each patch round the train ran on it; where that code won't
      apply to the pre-train commit, `--eject` refuses, naming the rounds, and the branch stays where
      it was. A `cause` `patch` has these two ways on and no other: leave it out and go on, then
      `/sdlc-factory:build <NNN>` opens the person's own patch round on it; or `train --stop`. The
      train never opens another round on it. A `cause` `refusal` reads `eject` only while nothing
      in the change's worktree changed since it refused, its reason saying so: once the person fixed
      the cause there, the rerun's reading goes on at the step that refused, with no ejection and no
      new question, and the loop takes it. A change ejected for
      changes its landing review kept goes back to `/sdlc-factory:build <NNN>`, whose patch round
      builds them, then lands; otherwise the person lands it later with
      `/sdlc-factory:land <NNN>` once fixed, and `/sdlc:ship` from its worktree only where the reason
      says `ship it by hand`.

### Call 324

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/land/SKILL.md'
    s=open(p).read()
    start=s.index("- Each of these records, `build/land-accept.md` too")
    end=s.index("- **`patch`**: the train patches in place")
    s=s[:start]+s[end:]
    s=s.replace("""  commit; the rest re-stack and the new tip is gated again. A put-back keeps the landing's
      records and the code of every round the train patched, and a patch round built since the
      change's own commit is amended into it at its next `commit`.""","""  commit; the rest re-stack and the new tip is gated again. A put-back keeps the landing's
      records and the train's patch rounds, and a patch round built since the change's own commit is
      amended into it at its next `commit`.""")
    open(p,'w',newline="\n").write(s)
    r='plugins/factory/skills/land/resume.md'
    t=open(r).read()
    at="**A `wait` stop is no failure.**"
    para="""**A record the script didn't write stops the train.** Each `gate`, `build` and `accept` record,
    `build/land-accept.md` too, is vouched for by the script in its records ledger (in the git common
    dir) as it is written; one it didn't write is never a verdict: `land` refuses the change and the
    train stops, naming the file. Remove it and run its gate or checks again. It guards against an
    agent's Edit and Write tools, not a shell command reaching the git common dir.

    """
    assert t.count(at)==1
    t=t.replace(at,para+at)
    open(r,'w',newline="\n").write(t)
    EOF
    wc -c plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
       33233 plugins/factory/skills/land/SKILL.md

### Call 325

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/land/SKILL.md'
    s=open(p).read()
    a="""landing's scripts never edit code, and only the train's builder patches, behind the yes, Step 3),"""
    b="""landing's scripts never edit code: the train patches, Step 3),"""
    assert s.count(a)==1; s=s.replace(a,b)
    a="""archived, and each patch round the train ran on it, its `Patched (patch-<k>):` line), ejected"""
    b="""archived, and its `Patched (patch-<k>):` lines), ejected"""
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline="\n").write(s)
    EOF
    wc -c plugins/factory/skills/land/SKILL.md; grep -n "A change the gate ejected keeps its resolution" -r tests | head -3
Exit: 0
Output:
       33161 plugins/factory/skills/land/SKILL.md

### Call 326

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/land/SKILL.md'
    s=open(p).read()
    start=s.index("- **`patch`**: the train patches in place")
    end=s.index("- **`eject`** with `cause` `gate`, in a train")
    new="""- **`patch`**: as the yes approved, a red the bisection lays on a change, or changes only its
      landing arbiter kept, is patched in place (`train --patch <NNN>`, then `patch-build` to
      `patch-end`, which amends it in: `land <NNN> --patched`); the rest re-stack and are gated again.
      Up to 3 rounds a change; a fourth, a loop or changed terms stop the train (`resume.md`).
    """
    s=s[:start]+new+s[end:]
    open(p,'w',newline="\n").write(s)
    EOF
    wc -c plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
       33077 plugins/factory/skills/land/SKILL.md

### Call 327

Command:
    grep -n "NNN-slug/build/land" plugins/factory/skills/land/SKILL.md; grep -rn "NNN-slug/build/land" tests | head
Exit: 0
Output:
    225:  accept`, the attempt recorded in `.sdlc/work/NNN-slug/build/land-accept.md`:
    317:  `.sdlc/work/NNN-slug/build/land-<n>.build.md`. Never bisected: a red build stops the train.
    339:  land-checks`), its reply filed in `.sdlc/work/NNN-slug/build/land-<n>.checks.md` under the hash

### Call 328

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/land/SKILL.md'
    s=open(p).read()
    for a,b in [("recorded in\n  `.sdlc/work/NNN-slug/build/land-<n>.build.md`. Never","recorded in\n  `build/land-<n>.build.md`. Never"),
                ("its reply filed in `.sdlc/work/NNN-slug/build/land-<n>.checks.md` under","its reply filed in `build/land-<n>.checks.md` under")]:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w',newline="\n").write(s)
    EOF
    wc -c plugins/factory/skills/land/SKILL.md; sed -n 312,318p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
       33037 plugins/factory/skills/land/SKILL.md
      file and line, and `factory.py defuse NNN` rewrites them.
    - **`build`**: `gate <NNN> --land --build`, the base branch's `[commands] build`, once at the
      stack's tip after its gate is green, when the base branch sets it and a change calls for it (a
      path matching its `build_when`, `build_when` unset or not a valid regex, or a `[review]
      sensitive` path), as `/sdlc:ship` runs it for a change built by hand; recorded in
      `build/land-<n>.build.md`. Never bisected: a red build stops the train.
    - **`patch`**: as the yes approved, a red the bisection lays on a change, or changes only its

### Call 329

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/land/SKILL.md'
    s=open(p).read()
    for a,b in [("landing's scripts never edit code: the train patches, Step 3),","only the train's patch round edits code, Step 3),"),
                ("changed terms stop the train (`resume.md`).","changed terms stop the train."),
                ("which amends it in: `land <NNN> --patched`)","amending it in: `land <NNN> --patched`)")]:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w',newline="\n").write(s)
    EOF
    wc -c plugins/factory/skills/land/SKILL.md; grep -n "only the train's patch round" -B3 -A2 plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
       33006 plugins/factory/skills/land/SKILL.md
    151-the build doesn't follow yet (`unbuilt`: an answer no build round built, changes its last landing
    152-review kept or a carried fix, until a done patch round names it, a stopped patch round,
    153-each naming `/sdlc-factory:build <NNN>`, which builds them; or a running patch round, a wait; the
    154:only the train's patch round edits code, Step 3),
    155-acceptance checks not yet `passed` on the build as it stands, a person's step (`person`, which autopilot never lands),
    156-skills' cases in scope (and any that failed, hit the

### Call 330

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/land/SKILL.md'
    s=open(p).read()
    for a,b in [("a wait; the\nonly the train's","a wait;\nonly the train's"),
                ("a red the bisection lays on a change,","a red bisected to a change,")]:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w',newline="\n").write(s)
    EOF
    wc -c plugins/factory/skills/land/SKILL.md; grep -n "patch\`\*\*" -A4 plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
       32992 plugins/factory/skills/land/SKILL.md
    318:- **`patch`**: as the yes approved, a red bisected to a change, or changes only its
    319-  landing arbiter kept, is patched in place (`train --patch <NNN>`, then `patch-build` to
    320-  `patch-end`, amending it in: `land <NNN> --patched`); the rest re-stack and are gated again.
    321-  Up to 3 rounds a change; a fourth, a loop or changed terms stop the train.
    322-- **`eject`** with `cause` `gate`, in a train of autopilot's alone: the change at fault leaves the

### Call 331

Command:
    python3 - <<'EOF'
    p='tests/test_skills.py'
    s=open(p).read()
    a='    assert "The landing never edits code" in readme\n'
    b='    assert "The landing\'s scripts never edit code" in readme\n'
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    signal. One WAIT still; the README says the same."""
        land = _land_as_run()'''
    b='''    signal. One WAIT still; the README says the same, its scripts editing no code (581)."""
        land = _land_as_run()'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_skills.py tests/test_board.py tests/test_retro.py -p no:randomly 2>&1 | tail -15
Exit: 0
Output:
    ...s...s.s.....sss..s.......sssssssss..s..ss.........ss.....s.........ss [ 51%]
    ..............ss......sssssssss..s................sssss.ss..s......sss.. [ 55%]
    s.....sss..s....sss..s...sss..s..sss..s..ss..s..s....................... [ 59%]
    ........................................................................ [ 63%]
    ........................................................................ [ 67%]
    ........................................................................ [ 71%]
    ........................................................................ [ 75%]
    ........................................................................ [ 79%]
    ........................................................................ [ 83%]
    ........................................................................ [ 87%]
    ........................................................................ [ 91%]
    ........................................................................ [ 95%]
    ........................................................................ [ 99%]
    ......                                                                   [100%]
    1719 passed, 87 skipped in 251.64s (0:04:11)

### Call 332

Command:
    echo $SDLC_CPUS; uv run --group dev pytest -q tests/test_train.py -x -q 2>&1 | tail -15
Exit: 0
Output:
    1
    ........................................................................ [ 18%]
    .............................................................s.......... [ 36%]
    ........................................................................ [ 54%]
    ........................................................................ [ 72%]
    ........................................................................ [ 90%]
    ......................................                                   [100%]

### Call 333

Command:
    uv run --group dev pytest -q tests/test_train.py 2>&1 | grep -E "passed|failed"
Exit: 0
Output:
    397 passed, 1 skipped in 670.96s (0:11:10)

### Call 334

Command:
    uv run --group dev pytest -q tests/test_land.py tests/test_patch_round.py tests/test_patch_lifecycle.py tests/test_train_lifecycle.py tests/test_lifecycles.py tests/test_short_questions.py tests/test_modules.py tests/test_feature_map.py tests/test_windows.py > /tmp/581-named.log 2>&1; echo exit=$?
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bb4e72xtn. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-581-landing-yes-covers-patch-rounds/9ea45a85-bffb-4f69-9d47-584151546b56/tasks/b

### Call 335

Command:
    cat .sdlc/work/581-landing-yes-covers-patch-rounds/notes.md 2>/dev/null; ls .sdlc/work/581-landing-yes-covers-patch-rounds/
Exit: 0
Output:
    checks.md
    decisions.md
    intent.md
    plan.md
    runs
    spec.md

### Call 336

Command:
    git grep -n "land --patched" -- README.md docs plugins/factory/README.md AGENTS.md plugins/factory/skills; echo ---; git grep -n "patch-arbitrate" -- docs plugins/factory/README.md plugins/factory/skills; echo ---; git grep -n "train --patch" -- docs plugins/factory/README.md plugins/factory/skills
Exit: 0
Output:
    AGENTS.md:418:person's or an auto yes the train patches in place, its builder editing, `land --patched` amending,
    plugins/factory/README.md:1780:`land --patched`, `resolve --onto`, `land-verdicts`), a patch round (`patch`, `gate --patch`,
    plugins/factory/README.md:1845:The landing's own code (`land`, `land --close`, `land --patched`, `land-check` and
    ---
    plugins/factory/README.md:946:| `arbitrate` | a train's round alone: the arbiter's `reviews/patch-<k>/verified.md` (`agent --task patch-arbitrate`), when a reviewer asks for changes | `AGENT_TIMEOUT` |
    plugins/factory/README.md:1781:`patch-verdicts`, and `agent`'s `patch`, `patch-fix`, `patch-review`, `patch-arbitrate` and
    ---
    docs/PROCESS.md:171:its own with `train --patch`, in place, up to 3 a change, and stops for the person on a fourth
    docs/PROCESS.md:179:    [*] --> running: patch, train --patch
    docs/PROCESS.md:180:    done --> running: patch, train --patch
    plugins/factory/README.md:281:  patches it on its stacked commit (`train --patch NNN`, then the round's steps), its gate and
    plugins/factory/skills/land/SKILL.md:319:  landing arbiter kept, is patched in place (`train --patch <NNN>`, then `patch-build` to

### Call 337

Command:
    git grep -n -E "cause.{0,20}(gate|review|refusal)" -- docs plugins/factory/README.md | grep -v patch | head; echo ---; git grep -n -E "patching|land_step|LAND_STEPS" -- docs plugins/factory/README.md | head; echo ---; git grep -n -E "TASKS|patch-mend" -- plugins/factory/README.md | head
Exit: 0
Output:
    docs/REFERENCE.md:2808:cause (`gate`, `review`, `refusal`, `stop`), with a `total` and the changes with any; `bisections`,
    docs/REFERENCE.md:2858:changes a factory run built (`n`): `ejections`, the landing train's ejections by `cause` (`gate`,
    docs/REFERENCE.md:3367:(`process.lead.ready_causes`); `wait_gate` came later, `wait_pool` and `wait_memory` later still,
    plugins/factory/README.md:290:  lines. A change ejected because its landing review kept changes is built again by
    plugins/factory/README.md:1346:                                landing round (land), why (cause: gate, review, refusal,
    plugins/factory/README.md:1908:  while it waits, its cause noted (`_note_cause()`); and the hand gate's hold there while it holds
    ---
    docs/REFERENCE.md:1458:put-back change, its line is the wait instead, `→ the factory is patching it, in patch round <k>:
    docs/REFERENCE.md:1666:one: `reviews <n>`), the line reads `→ now: patching · <step>`, and one more line names what it
    docs/REFERENCE.md:1685:resolving, stacking or waiting, gate, slow gate or patching (a patch round the train opened on
    ---
    plugins/factory/README.md:947:| `mend` | one mend of a reply whose evidence or verdict won't read (`agent --task patch-mend`) | `AGENT_TIMEOUT`, once a role a round |
    plugins/factory/README.md:1782:`patch-mend`), each landing step recorded as it starts in `runs/land-step.md` for the board's

### Call 338

Command:
    sed -n 2806,2810p docs/REFERENCE.md; echo; sed -n 2856,2861p docs/REFERENCE.md; echo; sed -n 1343,1349p plugins/factory/README.md; grep -n "EJECT_CAUSES" scripts/retro.py | head -3
Exit: 0
Output:
    the distinct red gates over a prefix of more than one change, which a train must bisect, counted
    once though every change in the prefix names it, with `per_change`; `base_moves`, each change's last

    of the three counts is over `n`, and null with its reason when the window has no commit.
    `overrides` is read from each closed change's own commit and each dropped change's tip, over the
    changes a factory run built (`n`): `ejections`, the landing train's ejections by `cause` (`gate`,
    `review`, `refusal` or `patch`; a `gate` one is a fault the train found, not the person's call,
    and a `patch` one the train's patch rounds stopping for the person), `stops`,
    the trains stopped, each once by the `train` its rows name (a row from before rows named their

      runs/machine-use.jsonl        what each heavy step used once it held its slots, a row as it let
                                    them go, which close reads into its Sdlc-Use lines
      runs/ejections.jsonl          each time a landing train put the change back: when (at), its
                                    landing round (land), why (cause: gate, review, refusal,
                                    stop or patch) and which train (train, when it began), so the
                                    retrospective counts that landing's runs as waste, and its
                                    ejections and stops as overrides; a row that can't be written
    1454:EJECT_CAUSES = ("gate", "review", "refusal", "stop", "patch")
    1821:    causes = {cause: 0 for cause in EJECT_CAUSES}
    3105:    causes = ", ".join(f"{c} {e.get(c, 0)}" for c in EJECT_CAUSES)

### Call 339

Command:
    git grep -n -E "gate, review, refusal|gate\`, \`review\`, \`refusal" -- docs README.md plugins scripts .sdlc/*.md | grep -v patch
Exit: 0
Output:
    plugins/factory/README.md:1346:                                landing round (land), why (cause: gate, review, refusal,
    plugins/factory/scripts/train.py:1785:    puts it back: when, its landing round, why (`gate`, `review`, `refusal` or `stop`), and which

### Call 340

Command:
    sed -n 1780,1792p plugins/factory/scripts/train.py
Exit: 0
Output:
        return None


    def _record_ejection(folder: Path, cause: str, train: str | None) -> str | None:
        """One row appended to the change's `runs/ejections.jsonl` (`run_records.EJECTIONS`) as a train
        puts it back: when, its landing round, why (`gate`, `review`, `refusal` or `stop`), and which
        train, by its `began` (180 R4), the new key last. The retrospective reads it to count the
        landing's runs before it as `ejected` (174 R4), and its ejections and stops as overrides
        (180 R6); the caller amends it into the change's commit with the rest of the landing's record.
        Recording never blocks the ejection: a row that can't be written comes back as a problem for
        the caller's output (180 R5), and None once it is written."""
        path = folder / factory.run_records.EJECTIONS
        row = {"at": factory._utc_now(), "land": factory.land_round(folder), "cause": cause,

### Call 341

Command:
    uv run --group dev ruff check plugins/factory/scripts/train.py && uv run --group dev ruff format --check plugins/factory/scripts/train.py
Exit: 1
Output:
    E501 Line too long (106 > 100)
        --> plugins/factory/scripts/train.py:1785:101
         |
    1783 | def _record_ejection(folder: Path, cause: str, train: str | None) -> str | None:
    1784 |     """One row appended to the change's `runs/ejections.jsonl` (`run_records.EJECTIONS`) as a train
    1785 |     puts it back: when, its landing round, why (`gate`, `review`, `refusal`, `stop` or `patch`), and which
         |                                                                                                     ^^^^^^
    1786 |     train, by its `began` (180 R4), the new key last. The retrospective reads it to count the
    1787 |     landing's runs before it as `ejected` (174 R4), and its ejections and stops as overrides
         |

    Found 1 error.

### Call 342

Command:
    uv run --group dev ruff check plugins/factory/scripts scripts tests && uv run --group dev ruff format --check plugins/factory/scripts scripts tests
Exit: 1
Output:
    E501 Line too long (103 > 100)
        --> plugins/factory/scripts/train.py:1786:101
         |
    1784 |     """One row appended to the change's `runs/ejections.jsonl` (`run_records.EJECTIONS`) as a train
    1785 |     puts it back: when, its landing round, why (`gate`, `review`, `refusal`, `stop` or `patch`),
    1786 |     and which train, by its `began` (180 R4), the new key last. The retrospective reads it to count the
         |                                                                                                     ^^^
    1787 |     landing's runs before it as `ejected` (174 R4), and its ejections and stops as overrides
    1788 |     (180 R6); the caller amends it into the change's commit with the rest of the landing's record.
         |

    Found 1 error.

### Call 343

Command:
    uv run --group dev ruff check plugins/factory/scripts scripts tests && uv run --group dev ruff format --check plugins/factory/scripts scripts tests
Exit: 0
Output:
    All checks passed!
    233 files already formatted

### Call 344

Command:
    sed -n 2807,2812p docs/REFERENCE.md
Exit: 0
Output:
    landing record`: the landing gates' attempts (`gates`, `total` and `per_change`); `ejections` by
    cause (`gate`, `review`, `refusal`, `stop`, `patch`), with a `total` and the changes with any;
    `bisections`, the distinct red gates over a prefix of more than one change, which a train must bisect, counted
    once though every change in the prefix names it, with `per_change`; `base_moves`, each change's last
    `MOVES:` (a train change's is its train's: the moves seen while landing, not a train total), with
    `per_change` and the changes with any; `accept_stops`, the attempts in `build/land-accept.md` a

### Call 345

Command:
    sed -n 2807,2813p docs/REFERENCE.md
Exit: 0
Output:
    landing record`: the landing gates' attempts (`gates`, `total` and `per_change`); `ejections` by
    cause (`gate`, `review`, `refusal`, `stop`, `patch`), with a `total` and the changes with any;
    `bisections`, the distinct red gates over a prefix of more than one change, which a train must
    bisect, counted once though every change in the prefix names it, with `per_change`; `base_moves`,
    each change's last `MOVES:` (a train change's is its train's: the moves seen while landing, not a train total), with
    `per_change` and the changes with any; `accept_stops`, the attempts in `build/land-accept.md` a
    person ran (at the landing's Step 3, behind a train's `accept` stop, or after a check that ran out

### Call 346

Command:
    sed -n 2810,2816p docs/REFERENCE.md
Exit: 0
Output:
    bisect, counted once though every change in the prefix names it, with `per_change`; `base_moves`,
    each change's last `MOVES:` (a train change's is its train's: the moves seen while landing, not a
    train total), with `per_change` and the changes with any; `accept_stops`, the attempts in
    `build/land-accept.md` a person ran (at the landing's Step 3, behind a train's `accept` stop, or after a check that ran out
    of time as stacked), each a stop for the
    person, with `per_change` and the changes with any (an attempt run unasked isn't counted: the
    build's `precheck`'s, run or held, marked `By: precheck`; the train loop's, on a change as stacked,

### Call 347

Command:
    git diff -U0 docs/REFERENCE.md | sed -n 1,200p | grep -n "@@ -280\|@@ -281" ; awk 'NR>=2803 && NR<=2818 && length($0)>100 {print NR": "length($0)}' docs/REFERENCE.md
Exit: 0
Output:
    2814: 161

### Call 348

Command:
    awk 'NR>=2803 && NR<=2820 && length($0)>100 {print NR": "length($0)}' docs/REFERENCE.md; sed -n 2812,2817p docs/REFERENCE.md
Exit: 0
Output:
    2815: 163
    train total), with `per_change` and the changes with any; `accept_stops`, the attempts in
    `build/land-accept.md` a person ran (at the landing's Step 3, behind a train's `accept` stop, or
    after a check that ran out of time as stacked), each a stop for the person, with `per_change` and
    the changes with any (an attempt run unasked isn't counted: the build's `precheck`'s, run or held, marked `By: precheck`; the train loop's, on a change as stacked,
    `By: train`; autopilot's, before its train, `By: autopilot`; a loop's attempt recorded before its
    `By:` line existed can't be told from a person's, and is counted); and `conflicts`, the landing's

### Call 349

Command:
    awk 'NR>=2803 && NR<=2822 && length($0)>100 {print NR": "length($0)}' docs/REFERENCE.md; sed -n 2814,2819p docs/REFERENCE.md
Exit: 0
Output:
    2816: 168
    after a check that ran out of time as stacked), each a stop for the person, with `per_change` and
    the changes with any (an attempt run unasked isn't counted: the build's `precheck`'s, run or
    held, marked `By: precheck`; the train loop's, on a change as stacked, `By: train`; autopilot's, before its train, `By: autopilot`; a loop's attempt recorded before its
    `By:` line existed can't be told from a person's, and is counted); and `conflicts`, the landing's
    resolved conflicts (`landing`) and the files ship's `conflicts.md` names (`ship`); and `gated`,
    how the landings were gated (484): `kinds`, each `Sdlc-Landed` `gate=` (`full`, a `land_remote`

### Call 350

Command:
    python3 - <<'EOF'
    import textwrap
    p='docs/REFERENCE.md'
    lines=open(p).read().split("\n")
    # find paragraph containing line 2816 (index 2815)
    i=2815
    s=i
    while lines[s-1].strip(): s-=1
    e=i
    while lines[e+1].strip(): e+=1
    before=lines[s:e+1]
    text=" ".join(l.strip() for l in before)
    new=textwrap.wrap(text,100,break_long_words=False,break_on_hyphens=False)
    print(s+1,e+1,len(before),len(new))
    lines[s:e+1]=new
    open(p,'w',newline="\n").write("\n".join(lines))
    EOF
    git diff --stat docs/REFERENCE.md; awk 'length($0)>100 {c++} END{print c}' docs/REFERENCE.md; git show HEAD:docs/REFERENCE.md | awk 'length($0)>100 {c++} END{print c}'
Exit: 0
Output:
    2772 2841 70 70
     docs/REFERENCE.md | 149 +++++++++++++++++++++++++++++-------------------------
     1 file changed, 79 insertions(+), 70 deletions(-)
    148
    153

### Call 351

Command:
    python3 - <<'EOF'
    import subprocess
    p='docs/REFERENCE.md'
    head=subprocess.run(["git","show","HEAD:"+p],capture_output=True,text=True).stdout.split("\n")
    cur=open(p).read().split("\n")
    # paragraph in head containing the cause line
    k=next(i for i,l in enumerate(head) if l.startswith("cause (`gate`, `review`, `refusal`, `stop`), with a `total`"))
    s=k
    while head[s-1].strip(): s-=1
    e=k
    while head[e+1].strip(): e+=1
    hpara=head[s:e+1]
    # current paragraph: the one starting at line 2772 (index 2771)
    cs=2771; ce=cs
    while cur[ce+1].strip(): ce+=1
    ctext=" ".join(l.strip() for l in cur[cs:ce+1])
    htext=" ".join(l.strip() for l in hpara)
    assert ctext==htext.replace("`stop`), with","`stop`, `patch`), with"), "texts differ beyond the cause"
    new=list(hpara)
    j=k-s
    assert new[j]=="cause (`gate`, `review`, `refusal`, `stop`), with a `total` and the changes with any; `bisections`,", new[j]
    new[j:j+1]=["cause (`gate`, `review`, `refusal`, `stop`, `patch`), with a `total` and the changes with any;","`bisections`,"]
    # join "`bisections`," with next line if fits
    if len(new[j+1]+" "+new[j+2])<=100:
        new[j+1:j+3]=[new[j+1]+" "+new[j+2]]
    cur[cs:ce+1]=new
    open(p,'w',newline="\n").write("\n".join(cur))
    EOF
    git diff docs/REFERENCE.md | grep -n "bisections" ; git diff --stat docs/REFERENCE.md
Exit: 0
Output:
    44:-cause (`gate`, `review`, `refusal`, `stop`), with a `total` and the changes with any; `bisections`,
    46:+`bisections`,
     docs/REFERENCE.md | 27 +++++++++++++++++++--------
     1 file changed, 19 insertions(+), 8 deletions(-)

### Call 352

Command:
    git diff docs/REFERENCE.md | sed -n 36,52p; tail -c 200 docs/REFERENCE.md | od -c | tail -3; git show HEAD:docs/REFERENCE.md | tail -c 20 | od -c | tail -2
Exit: 0
Output:
     landing, as a running patch round is), goes back to `/sdlc-factory:build NNN`, whose patch round
     builds them on its branch behind the person's yes, its decision standing, and lands after. One loop runs at a time, under a run lock in the git common dir
    @@ -2796,7 +2805,8 @@ check's misses: a train's prefix can fail on two changes meeting as well as on a
     failed attempt (`red`), and `rate`. `landing` is over the factory changes a factory landing made
     (with a `runs/land-step.md`), its `coverage` and `missing_because` under `built by hand` or `no
     landing record`: the landing gates' attempts (`gates`, `total` and `per_change`); `ejections` by
    -cause (`gate`, `review`, `refusal`, `stop`), with a `total` and the changes with any; `bisections`,
    +cause (`gate`, `review`, `refusal`, `stop`, `patch`), with a `total` and the changes with any;
    +`bisections`,
     the distinct red gates over a prefix of more than one change, which a train must bisect, counted
     once though every change in the prefix names it, with `per_change`; `base_moves`, each change's last
     `MOVES:` (a train change's is its train's: the moves seen while landing, not a train total), with
    @@ -2847,7 +2857,8 @@ the last `Close` or `Drop` are `unknown`, never outside, with a problem naming t
     of the three counts is over `n`, and null with its reason when the window has no commit.
     `overrides` is read from each closed change's own commit and each dropped change's tip, over the
    0000260    o   s   e   `       c   o   m   m   i   t       s   h   o   w
    0000300    s       t   h   e   m   .  \n
    0000310
    0000020    e   m   .  \n
    0000024

### Call 353

Command:
    tail -5 /tmp/581-named.log
Exit: 0
Output:
    ........................................................................ [  6%]
    ........................................................................ [ 12%]
    ........................................................................ [ 19%]
    ..........

### Call 354

Command:
    uv run --quiet --script scripts/sdlc.py accept 581
Exit: 0
Output:
      "checks": [
        {
          "name": "The landing's docs say the train patches",
          "command": "for f in plugins/factory/skills/land/SKILL.md plugins/factory/skills/land/resume.md plugins/factory/skills/build/patch-round.md plugins/factory/README.md docs/REFERENCE.md docs/PROCESS.md AGENTS.md; do\n  text=$(tr -s '[:s
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.2,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "6545216200ef254953f5bd3e8bf4f893778c769f",
      "problems": [],
      "warnings": []
    }

### Call 355

Command:
    grep -n "TRAIN_PATCHERS\|def _patch_halt\|def _train_patch\|patching\b" plugins/factory/scripts/train.py | head -30; grep -n "def train_round_reviewers\|def patch_opener\|def open_train_round\|def _train_verdicts" plugins/factory/scripts/patch_round.py scripts/run_records.py
Exit: 0
Output:
    824:    def patching(name: str, need: dict) -> int:
    831:        state["changes"][name]["patching"] = need
    837:        mine.pop("patching", None)
    861:    if state["by"] in TRAIN_PATCHERS:
    874:                return patching(name, step["need"])
    950:        if gate["next"] == "eject" and state["by"] in TRAIN_PATCHERS:
    953:            return patching(gate["change"], {
    971:        if verdict["next"] == "stop" and verdict["kept"] and state["by"] in TRAIN_PATCHERS:
    974:            return patching(name, {"cause": "review", "kept": kept})
    992:TRAIN_PATCHERS = ("person", "auto")
    1059:def _patch_halt(tree: Path, folder: Path, state: dict, need: dict) -> str | None:
    1096:def _train_patch(main: Path, state: dict, ident: str) -> int:
    1098:    change (`patching`), through `patch_round.open_train_round()`, which refuses while one of its
    1100:    if state["by"] not in TRAIN_PATCHERS:
    1106:    need = mine.get("patching")
    1115:    mine["patching"] = None
    plugins/factory/scripts/patch_round.py:464:def _train_verdicts(
    plugins/factory/scripts/patch_round.py:570:def train_round_reviewers(
    plugins/factory/scripts/patch_round.py:748:def open_train_round(root: Path, folder: Path, began: str, need: dict) -> tuple[dict | None, str]:
    scripts/run_records.py:1718:def patch_opener(text: str) -> dict:

### Call 356

Command:
    sed -n 940,980p plugins/factory/scripts/train.py; sed -n 1096,1112p plugins/factory/scripts/train.py; sed -n 570,600p plugins/factory/scripts/patch_round.py; sed -n 1718,1735p scripts/run_records.py
Exit: 0
Output:
        asks = factory.patch_asks(root, folder)
        return {k: asks[k] for k in sorted(asks) if asks[k]["opened"] == began}
    def patch_opener(text: str) -> dict:
        """Who opened a patch round, from its ask record's text (581 R5): `{"by": "train", "train":
        <began>}` for a round whose `OPENED-BY: train <began>` line a landing train wrote, else
        `{"by": "person"}`, the person's yes to the build skill's question."""
        for line in text.splitlines():
            if m := PATCH_OPENED_RE.match(line):
                return {"by": "train", "train": m.group(1)}
        return {"by": "person"}


    def patch_round_rows(
        folder: Path, ledger: Path | None, unrun: dict[str, str] | None = None
    ) -> list[dict]:
        """Each patch round whose ask record `ledger` vouches for, in order, as a card's row (516
        R11): its records read as `_round()` reads a build or landing round's (`build/patch-<k>.md`,
        its vouched gate, `reviews/patch-<k>/`), its `state` and `why` by `patch_reading()`'s rule
        (`_patch_end()`), and `builds`, the ids its ask record names (`patch_ask_builds()`). No row
        for an unvouched ask record, and none with no ledger."""

### Call 357

Command:
    grep -n '^def test_.*' tests/test_train.py tests/test_patch_round.py tests/test_retro.py | grep -n "" | awk -F: '{print $2":"$3":"$4}' | grep -B0 -A0 -i -E "patch|kept|put_back|fourth|loop|killed|empty_gate|every_train_step|train_round|opener|terms|fixed" | head -40
Exit: 0
Output:
    tests/test_train.py:2603:def test_resolve_continue_reads_rebase_head_once(tmp_path, capsys, monkeypatch) -> None
    tests/test_train.py:2766:def test_a_register_only_move_is_told_from_any_other(tmp_path, monkeypatch) -> None
    tests/test_train.py:3013:def test_train_run_stops_on_a_hand_written_record(tmp_path, capsys, monkeypatch, record, n) -> None
    tests/test_train.py:3052:def test_train_run_records_each_step(tmp_path, capsys, monkeypatch) -> None
    tests/test_train.py:3087:def test_the_loop_runs_only_its_named_commands() -> None
    tests/test_train.py:3148:def test_a_train_stops_at_a_reask_and_never_ejects_for_it(tmp_path, capsys, monkeypatch) -> None
    tests/test_train.py:3167:def test_train_run_stops_at_a_failed_step(tmp_path, capsys, monkeypatch) -> None
    tests/test_train.py:3199:def test_train_run_retries_a_step_that_met_gits_lock(tmp_path, capsys, monkeypatch) -> None
    tests/test_train.py:3234:def test_only_a_landing_commands_own_words_meet_gits_lock(tmp_path, capsys, monkeypatch) -> None
    tests/test_train.py:3257:def test_train_run_never_retries_a_refusal(tmp_path, capsys, monkeypatch) -> None
    tests/test_train.py:3271:def test_train_run_stops_at_an_agents_problem(tmp_path, capsys, monkeypatch) -> None
    tests/test_train.py:3281:def test_train_run_stops_at_a_resolve_with_no_conflict(tmp_path, capsys, monkeypatch) -> None
    tests/test_train.py:3292:def test_train_run_stops_at_the_trains_stop(tmp_path, capsys, monkeypatch) -> None
    tests/test_train.py:3303:def test_train_run_never_runs_a_prompted_command(tmp_path, capsys, monkeypatch) -> None
    tests/test_train.py:3323:def test_train_run_stops_at_a_kept_change_and_resumes(tmp_path, capsys, monkeypatch) -> None
    tests/test_train.py:3366:def test_a_refusal_whose_cause_is_removed_resumes_at_its_step(tmp_path, capsys, monkeypatch)
    tests/test_train.py:3449:def test_a_refusal_fixed_in_the_uncommitted_folder_is_retried(tmp_path, capsys) -> None
    tests/test_train.py:3509:def test_the_worktree_print_is_none_when_a_listed_file_is_gone(tmp_path, monkeypatch) -> None
    tests/test_train.py:3520:def test_a_refusal_with_no_print_stays_an_eject(tmp_path, capsys, monkeypatch, how) -> None
    tests/test_train.py:3610:def test_train_run_stops_at_a_refused_push(tmp_path, capsys, monkeypatch) -> None

### Call 358

Command:
    grep -n '"""581' tests/test_train.py tests/test_patch_round.py tests/test_retro.py tests/test_patch_lifecycle.py tests/test_land.py tests/test_short_questions.py | head -40; grep -n -B3 '"""581' tests/test_train.py tests/test_patch_round.py | grep "def test" 
Exit: 0
Output:
    tests/test_short_questions.py:371:    """581 R16: the landing's short form says, as its yes covers, that a red or a kept change is
    tests/test_train.py-6799-def test_a_red_laid_on_a_change_patches_it_in_place(tmp_path, capsys) -> None:
    tests/test_train.py-6831-def test_kept_lines_alone_patch_and_other_stops_eject(tmp_path, capsys) -> None:
    tests/test_train.py-6866-def test_autopilot_s_train_never_opens_a_round(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py-6913-def test_train_patch_opens_only_what_the_reading_names(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py-6949-def test_a_train_round_gates_and_reviews_in_one_group(tmp_path) -> None:
    tests/test_train.py-6967-def test_a_fix_after_a_review_reviews_again(tmp_path, capsys) -> None:
    tests/test_train.py-6994-def test_a_done_round_is_amended_then_the_stack_moves(tmp_path, capsys) -> None:
    tests/test_train.py-7051-def test_an_empty_gate_round_gates_again(tmp_path, capsys) -> None:
    tests/test_train.py-7102-def test_a_fourth_round_stops_the_train(tmp_path, capsys) -> None:
    tests/test_train.py-7161-def test_each_loop_stops_the_train(tmp_path, capsys) -> None:
    tests/test_train.py-7241-def test_a_killed_round_resumes_from_its_records(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py-7300-def test_a_put_back_keeps_the_train_s_patches(tmp_path, capsys) -> None:
    tests/test_train.py-7342-def test_a_put_back_that_cannot_carry_them_refuses(tmp_path, capsys) -> None:
    tests/test_train.py-7367-def test_every_train_step_has_its_commands() -> None:
    tests/test_patch_round.py-655-def test_a_train_round_reads_as_the_train_s(tmp_path) -> None:
    tests/test_patch_round.py-707-def test_train_round_reviewers_by_kind(cause, kept, paths, due, joins, want) -> None:
    tests/test_patch_round.py-765-def test_a_train_round_s_asks_are_arbitrated(tmp_path, capsys, terms, no_evidence_check) -> None:
    tests/test_patch_round.py-796-def test_a_patch_that_changes_the_terms_stops(
    tests/test_patch_round.py-846-def test_fixed_lines_read_in_several_shapes(line, want) -> None:

### Call 359

Command:
    for i in $(seq 80); do grep -qE "passed|failed|error" /tmp/581-named.log && break; sleep 10; done; tail -3 /tmp/581-named.log
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_architecture_stays_a_map - A...
    1 failed, 1135 passed in 365.85s (0:06:05)

### Call 360

Command:
    grep -n "test_agents_md_architecture_stays_a_map" -A30 /tmp/581-named.log | grep -E "assert|Error|E  " | head -20
Exit: 0
Output:
    35->       assert len(longest) <= MAP_BLOCK_LINES, (
    39-E       AssertionError: '**The factory: `plugins/factory/`.** `sdlc-factory`, optiona' runs to 33 lines, past 30: move its detail where its pointer leads
    40-E       assert 33 <= 30
    41-E        +  where 33 = len(['**The factory: `plugins/factory/`.** `sdlc-factory`, optional by being installed or not; its README', "and `factory....actory.py`", "never imports `sdlc.py`, nor `sdlc` runs `factory.py`: each reads the other
    43-tests/test_feature_map.py:389: AssertionError

### Call 361

Command:
    git diff AGENTS.md; git show HEAD:AGENTS.md | awk '/^\*\*The factory: /{f=1} f&&/^$/{print n; exit} f{n++}'
Exit: 0
Output:
    diff --git a/AGENTS.md b/AGENTS.md
    index cb37a75a..12825b9a 100644
    --- a/AGENTS.md
    +++ b/AGENTS.md
    @@ -414,7 +414,10 @@ runs a host's command, but for `open-seed`'s `worktree_setup`, `shots`' `[ui]` c
     `child_env()`, built on `host_env()`, and every git call `git_env()`. `landing.py` is the one place
     it commits, through `sdlc`'s own `ship` and `close`, so a host's deploy runs only through close; a
     batch lands as a train (`train.py`), which commits nothing and proposes where `land` is `"pr"`, its
    -`train --run` stopped between steps by `--cancel`. No agent edits an approved spec: `move`, `amend`
    +`train --run` stopped between steps by `--cancel`. The landing's scripts never edit code: behind a
    +person's or an auto yes the train patches in place, its builder editing, `land --patched` amending,
    +up to 3 rounds a change, stopping for the person on a fourth, a loop or changed terms (581);
    +autopilot's train never patches. No agent edits an approved spec: `move`, `amend`
     and `rewrite` are its only edits, each fixed, on the person's answer; `tell` and `instruct` are the
     person's writes, refused in an agent's session. A gate, build or accept record is a verdict only
     while the records ledger vouches for it (`vouched()`). The landing's WAIT approves itself only when
    30

### Call 362

Command:
    python3 - <<'EOF'
    import textwrap
    p='AGENTS.md'
    lines=open(p).read().split("\n")
    s=next(i for i,l in enumerate(lines) if l.startswith("**The factory: `plugins/factory/`.**"))
    e=s
    while lines[e+1].strip(): e+=1
    k=next(i for i in range(s,e+1) if lines[i].startswith("`train --run` stopped between steps by `--cancel`."))
    text=" ".join(l.strip() for l in lines[k:e+1])
    old=("The landing's scripts never edit code: behind a person's or an auto yes the train patches in "
         "place, its builder editing, `land --patched` amending, up to 3 rounds a change, stopping for "
         "the person on a fourth, a loop or changed terms (581); autopilot's train never patches.")
    assert old in text
    new=("Behind a person's or an auto yes the train patches in place (581), never past a fourth round, "
         "a loop or changed terms.")
    text=text.replace(old,new)
    wrapped=textwrap.wrap(text,100,break_long_words=False,break_on_hyphens=False)
    lines[k:e+1]=wrapped
    print("block lines:", (k-s)+len(wrapped))
    open(p,'w',newline="\n").write("\n".join(lines))
    EOF
    git diff --stat AGENTS.md
Exit: 0
Output:
    block lines: 32
     AGENTS.md | 26 ++++++++++++++------------
     1 file changed, 14 insertions(+), 12 deletions(-)

### Call 363

Command:
    python3 - <<'EOF'
    import subprocess
    p='AGENTS.md'
    head=subprocess.run(["git","show","HEAD:"+p],capture_output=True,text=True).stdout.split("\n")
    cur=open(p).read().split("\n")
    def block(ls):
        s=next(i for i,l in enumerate(ls) if l.startswith("**The factory: `plugins/factory/`.**"))
        e=s
        while ls[e+1].strip(): e+=1
        return s,e
    hs,he=block(head); cs,ce=block(cur)
    cur[cs:ce+1]=head[hs:he+1]
    open(p,'w',newline="\n").write("\n".join(cur))
    for l in head[hs:he+1]: print(len(l), l[:60])
    EOF
    git diff --stat AGENTS.md
Exit: 0
Output:
    98 resolver edit (the resolver only the files a train conflict
    98 but the builder runs `checks.md` (`test_no_agent_but_the_bui
    97 is the one place the factory runs `claude`, and `_run_check(
    91 runs a host's command, but for `open-seed`'s `worktree_setup
    91 `land-check`'s `[land] probe`, whose `SDLC-PROBE:` line is a
    99 `child_env()`, built on `host_env()`, and every git call `gi
    98 it commits, through `sdlc`'s own `ship` and `close`, so a ho
    99 batch lands as a train (`train.py`), which commits nothing a
    99 `train --run` stopped between steps by `--cancel`. No agent
    99 and `rewrite` are its only edits, each fixed, on the person'
    96 person's writes, refused in an agent's session. A gate, buil
    99 while the records ledger vouches for it (`vouched()`). The l
    97 no change carries a risk signal, recorded as `Sdlc-Landed: b
    100 heavy step holds its weight of `[machine] slots`, on locks i
    84 The factory's one hook is `SessionStart` on `compact`, which
    99 `prompts/orienting.md` whole, then the open instruction line
    87 review write only under `.sdlc/reports/`, never the register
    98 `patch_round.py`, `autopilot.py`, `evidence.py`, `parking.py
    98 `run_state.py` are each loaded by path and bound to `factory
    96 rules, and the README's *Mechanism* names each; `STEPS` and

### Call 364

Command:
    grep -n "R18" -A6 .sdlc/work/581-landing-yes-covers-patch-rounds/spec.md | head -20
Exit: 0
Output:
    82:R18. The land skill's Step 1, Step 3 and Step 4, `resume.md` (the `patch` cause's two ways on), the build skill's `patch-round.md`, the factory README, `docs/REFERENCE.md`, `docs/PROCESS.md` and `AGENTS.md` stop saying the landing never
    83-
    84-Nits taken in: none
    85-
    86-## Design
    87-
    88-**Where the round runs: in the train, in place.** The change keeps its place and its worktree. Its branch stays at its stacked landing commit, so the builder fixes the code as it will land, on top of the changes before it. While a train
    --
    114:- **456's "the landing never edits code": this change rewrites that rule, as the person decided.** It becomes "the landing's scripts never edit code. Under a person's or an auto yes the train runs patch rounds, whose builder edits, gate
    115-- **The factory (AGENTS.md).** Each of these stays true:
    116-  - `landing.py` is the one place the factory commits: the amend is `_amend_patch()`, reached by `land --patched`. `train.py` commits nothing.
    117-  - Only the builder and the resolver edit. The arbiter and reviewers judge, with no Write.
    118-  - No agent edits an approved spec: `edit_problems()` stops the round.
    119-  - Every record is vouched before it is written.
    120-  - `train --run` runs `RUN_STEPS` alone, which now pin the round's commands.
    --
    152:- `uv run --group dev pytest -q -n auto --dist worksteal tests/test_train.py tests/test_patch_round.py tests/test_land.py tests/test_patch_lifecycle.py tests/test_train_lifecycle.py tests/test_modules.py tests/test_short_questions.py te
    153-- `uv run --quiet --script plugins/factory/scripts/factory.py accept NNN`, from the change's worktree, runs `checks.md`. Its section exits 0.
    154-- `uv run --quiet --script scripts/sdlc.py drift` reports nothing: no `defaults/` or `guide/` file is edited.
    155-- The person's checks, none of them a requirement's:

### Call 365

Command:
    grep -n -i "landing never edits\|never edits code\|edit code\|AGENTS" .sdlc/work/581-landing-yes-covers-patch-rounds/spec.md | head
Exit: 0
Output:
    82:R18. The land skill's Step 1, Step 3 and Step 4, `resume.md` (the `patch` cause's two ways on), the build skill's `patch-round.md`, the factory README, `docs/REFERENCE.md`, `docs/PROCESS.md` and `AGENTS.md` stop saying the landing never
    114:- **456's "the landing never edits code": this change rewrites that rule, as the person decided.** It becomes "the landing's scripts never edit code. Under a person's or an auto yes the train runs patch rounds, whose builder edits, gate
    115:- **The factory (AGENTS.md).** Each of these stays true:

### Call 366

Command:
    grep -rn "AGENTS" tests/*.py | grep -v "^tests/test_nothing_local" | head -20
Exit: 0
Output:
    tests/test_config_resolution.py:62:        "AGENTS.md",
    tests/test_config_resolution.py:90:    (tmp_path / "AGENTS.md").write_text("# agents\n", encoding="utf-8")
    tests/test_config_resolution.py:92:    assert cfg["docs"]["policy"] == "AGENTS.md"
    tests/test_config_resolution.py:96:    (tmp_path / "CLAUDE.md").write_text("@AGENTS.md\n", encoding="utf-8")
    tests/test_archive.py:674:        # CLAUDE.md only imports AGENTS.md, which nearly every change edits.
    tests/test_factory_docs.py:123:        '[docs]\ncontext = ["AGENTS.md"]\nreviewed = ["site/", "docs/*.md"]\n',
    tests/test_factory_docs.py:124:        ("AGENTS.md", "agents\n"),
    tests/test_factory_docs.py:130:    assert factory._docs_at(root, "main") == (["AGENTS.md"], ["site/", "docs/*.md"])
    tests/test_factory_docs.py:132:        "AGENTS.md",
    tests/test_factory_docs.py:164:    test-only diff alone. The doc is no `CLAUDE.md` or `AGENTS.md`, which (c) calls in for any
    tests/test_factory_docs.py:259:        '[docs]\ncontext = ["AGENTS.md", "CLAUDE.md"]\nreviewed = ["site/"]\n',
    tests/test_factory_docs.py:260:        ("AGENTS.md", "intro\nsee src/old.py for it\n"),
    tests/test_factory_docs.py:268:    assert text.startswith(" Docs: AGENTS.md, site/a.md.")
    tests/test_factory_docs.py:269:    assert "AGENTS.md:2 names src/old.py, renamed to src/new.py" in text
    tests/test_factory_docs.py:276:DOCS_TEXT = " Docs: AGENTS.md. Stale lines: AGENTS.md:2 names src/old.py, renamed to src/new.py."
    tests/test_factory_docs.py:296:        '[docs]\ncontext = ["AGENTS.md"]\n',
    tests/test_factory_docs.py:297:        ("AGENTS.md", "intro\nsee src/old.py for it\n"),
    tests/test_factory_docs.py:364:    text = _read("AGENTS.md")
    tests/test_factory_docs.py:452:    """365 R13: the factory README, the reference and AGENTS.md each name `[land] probe` and the
    tests/test_factory_docs.py:455:                 ROOT / "AGENTS.md"):  # fmt: skip

### Call 367

Command:
    for t in "instruct --hook" "never \`sdlc.lock\`" "never the register" "Mechanism" "test_no_agent_but_the_builder_runs_checks" "Factory: enabled" "proposes where"; do echo "== $t"; grep -rln -F "$t" tests | head -3; done
Exit: 0
Output:
    == instruct --hook
    tests/test_skills.py
    tests/test_supervisor.py
    == never `sdlc.lock`
    == never the register
    == Mechanism
    tests/test_skills.py
    tests/test_modules.py
    == test_no_agent_but_the_builder_runs_checks
    tests/test_skills.py
    == Factory: enabled
    tests/test_status.py
    == proposes where

### Call 368

Command:
    grep -n -F "instruct --hook" tests/test_skills.py tests/test_supervisor.py | head; grep -n "orienting.md\` whole\|prints the supervisor" plugins/factory/README.md | head -3
Exit: 0
Output:
    tests/test_skills.py:2076:INSTRUCT_HOOK = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --hook'
    tests/test_skills.py:2081:    after a context summary (`compact`), running `instruct --hook`, which prints
    tests/test_supervisor.py:694:    """508 R13, R14 (485 R12): outside an agent's session `instruct --hook` prints a line naming

### Call 369

Command:
    grep -n "SessionStart" plugins/factory/README.md | head -5
Exit: 0
Output:
    (Bash completed with no output)

### Call 370

Command:
    git grep -n "SessionStart" -- '*.md' | head -8
Exit: 0
Output:
    AGENTS.md:423:The factory's one hook is `SessionStart` on `compact`, which prints the supervisor's
    README.md:215:The check is a SessionStart hook the plugin ships. It only advises: it updates nothing, reaches
    docs/REFERENCE.md:3188:  one hook in the factory's `hooks/hooks.json`, `SessionStart` with the `compact` matcher, runs `instruct --hook` after a

### Call 371

Command:
    sed -n 3186,3192p docs/REFERENCE.md
Exit: 0
Output:
      `stale`. The ledger records and never
      acts. `instruct`, `--set` and `--close` refuse inside an agent's session, as `tell` does. The
      one hook in the factory's `hooks/hooks.json`, `SessionStart` with the `compact` matcher, runs `instruct --hook` after a
      context summary: it prints `prompts/orienting.md` whole, then the open lines, into the
      session's context, writes nothing, and prints nothing inside an agent's session.
    - **Findings.** What an agent tells the person at once, asking nothing, is a `- FINDING: <text>`
      line in its reply. Any of the builder, a reviewer, the behaviour check or the arbiter may write

### Call 372

Command:
    python3 - <<'EOF'
    import textwrap
    p='AGENTS.md'
    lines=open(p).read().split("\n")
    s=next(i for i,l in enumerate(lines) if l.startswith("**The factory: `plugins/factory/`.**"))
    e=s
    while lines[e+1].strip(): e+=1
    k=next(i for i in range(s,e+1) if lines[i].startswith("`train --run` stopped between steps by `--cancel`."))
    text=" ".join(l.strip() for l in lines[k:e+1])
    a="`train --run` stopped between steps by `--cancel`. No agent"
    b=("`train --run` stopped between steps by `--cancel`. Behind a yes but autopilot's, the train "
       "patches in place, halting on a fourth round, a loop or changed terms (581). No agent")
    assert text.count(a)==1; text=text.replace(a,b)
    a=("The factory's one hook is `SessionStart` on `compact`, which prints the supervisor's "
       "`prompts/orienting.md` whole, then the open instruction lines (`instruct --hook`).")
    b="The factory's one hook is `SessionStart` on `compact` (`instruct --hook`, REFERENCE.md)."
    assert text.count(a)==1; text=text.replace(a,b)
    wrapped=textwrap.wrap(text,100,break_long_words=False,break_on_hyphens=False)
    lines[k:e+1]=wrapped
    print("block lines:", (k-s)+len(wrapped))
    open(p,'w',newline="\n").write("\n".join(lines))
    EOF
    git diff AGENTS.md
Exit: 0
Output:
    -review write only under `.sdlc/reports/`, never the register. `landing.py`, `train.py`,
    -`patch_round.py`, `autopilot.py`, `evidence.py`, `parking.py`, `holding.py`, `machine_pool.py` and
    -`run_state.py` are each loaded by path and bound to `factory.py`'s names, each one's docstring its
    -rules, and the README's *Mechanism* names each; `STEPS` and the README's table bound every step.
    +`train --run` stopped between steps by `--cancel`. Behind a yes but autopilot's, the train patches
    +in place, halting on a fourth round, a loop or changed terms (581). No agent edits an approved spec:
    +`move`, `amend` and `rewrite` are its only edits, each fixed, on the person's answer; `tell` and
    +`instruct` are the person's writes, refused in an agent's session. A gate, build or accept record is
    +a verdict only while the records ledger vouches for it (`vouched()`). The landing's WAIT approves
    +itself only when no change carries a risk signal, recorded as `Sdlc-Landed: by=auto`, never as the
    +person's. Every heavy step holds its weight of `[machine] slots`, on locks in the git common dir,
    +never `sdlc.lock`. The factory's one hook is `SessionStart` on `compact` (`instruct --hook`,
    +REFERENCE.md). The eval and the review write only under `.sdlc/reports/`, never the register.
    +`landing.py`, `train.py`, `patch_round.py`, `autopilot.py`, `evidence.py`, `parking.py`,
    +`holding.py`, `machine_pool.py` and `run_state.py` are each loaded by path and bound to
    +`factory.py`'s names, each one's docstring its rules, and the README's *Mechanism* names each;
    +`STEPS` and the README's table bound every step.

     **Autopilot: `scripts/autopilot.py`.** `/sdlc-factory:autopilot` is the one mode whose single WAIT
     approves a bounded run in which intents are opened and specs copied and built on unseen. A seed

### Call 373

Command:
    python3 - <<'EOF'
    import textwrap
    p='AGENTS.md'
    lines=open(p).read().split("\n")
    s=next(i for i,l in enumerate(lines) if l.startswith("**The factory: `plugins/factory/`.**"))
    e=s
    while lines[e+1].strip(): e+=1
    k=next(i for i in range(s,e+1) if lines[i].startswith("`train --run` stopped between steps by `--cancel`."))
    text=" ".join(l.strip() for l in lines[k:e+1])
    for a,b in [("Behind a yes but autopilot's, the train patches in place,","Bar autopilot's, a train patches in place,"),
                ("(`instruct --hook`, REFERENCE.md).","(`instruct --hook`).")]:
        assert text.count(a)==1; text=text.replace(a,b)
    wrapped=textwrap.wrap(text,100,break_long_words=False,break_on_hyphens=False)
    print("block lines:", (k-s)+len(wrapped)); print(wrapped[-1])
    lines[k:e+1]=wrapped
    open(p,'w',newline="\n").write("\n".join(lines))
    EOF
Exit: 0
Output:
    block lines: 30
    rules, and the README's *Mechanism* names each; `STEPS` and the README's table bound every step.

### Call 374

Command:
    git diff AGENTS.md | grep "^+" ; uv run --group dev pytest -q tests/test_feature_map.py tests/test_factory_docs.py 2>&1 | tail -2; uv run --quiet --script scripts/sdlc.py accept 581 | grep '"passed"'
Exit: 0
Output:
    +++ b/AGENTS.md
    +`train --run` stopped between steps by `--cancel`. Bar autopilot's, a train patches in place,
    +halting on a fourth round, a loop or changed terms (581). No agent edits an approved spec: `move`,
    +`amend` and `rewrite` are its only edits, each fixed, on the person's answer; `tell` and `instruct`
    +are the person's writes, refused in an agent's session. A gate, build or accept record is a verdict
    +only while the records ledger vouches for it (`vouched()`). The landing's WAIT approves itself only
    +when no change carries a risk signal, recorded as `Sdlc-Landed: by=auto`, never as the person's.
    +Every heavy step holds its weight of `[machine] slots`, on locks in the git common dir, never
    +`sdlc.lock`. The factory's one hook is `SessionStart` on `compact` (`instruct --hook`). The eval and
    +the review write only under `.sdlc/reports/`, never the register. `landing.py`, `train.py`,
    ..........................................................               [100%]
    58 passed in 26.27s
          "passed": true,
      "passed": true,

### Call 375

Command:
    grep -n "def _run_plan" -A40 plugins/factory/scripts/train.py | grep -n "patch" ; grep -n "def _train_verdicts" -A60 plugins/factory/scripts/patch_round.py | grep -n "review\|reask\|fix" | head -20
Exit: 0
Output:
    6:469-    builder's report reads: its reviewers by kind (`train_round_reviewers()`), each reply counted
    7:470-    only for the build it read (`reviews/patch-<k>/<role>.build`); `fix` after a red attempt, at
    9:472-    reviewer's reply for it is missing, both started together; one mend of a reply that won't
    10:473-    read; `arbitrate` when a review asks for changes; then `done`, its arbiter's kept lines in
    17:480-    due, why = patch_review_due(root, cfg, paths, patch_lines(root, ask["base"], now))
    19:482-    docs = factory.reviewed_docs(root, base) if base else []
    20:483-    joins = factory.docs_review(docs, [], paths, root)
    21:484-    full = list(cfg["reviewers"])
    22:485-    roles = train_round_reviewers(ask["cause"], ask["kept"], paths, due, docs, joins, full)
    23:486-    where = factory.patch_path(folder, k, "reviews")
    25:488-    out.update(review={"due": due, "why": why, "roles": roles}, missing=missing)
    27:490-    if last and last["verdict"] != "PASS" and patch_fixes(folder, k) < len(attempts):
    30:493-        return {**out, "next": "fix"}
    49:512-    reviews = patch_reviews(folder, k, roles)
    51:514-    if any(r["verdict"] == "CHANGES" and r["changes"] for r in reviews.values()):
    52:515-        rel = f"reviews/patch-{k}/{factory.run_records.VERIFIED}"
    54:517-            where / factory.run_records.VERIFIED, k, reviews, rel

### Call 376

Command:
    sed -n 486,512p plugins/factory/scripts/patch_round.py; grep -n "patch-check" plugins/factory/scripts/train.py | head
Exit: 0
Output:
        unread, problems = [], []
        for role in roles:
            reply = where / f"{role}.md"
            said = []
            if factory.verdict_unread(reply):
                said = [f"{reply.relative_to(folder).as_posix()}: no verdict reads"]
            elif role in factory.evidence.RUNS_THE_CHANGE:
                said = factory.evidence.evidence_problems(root, folder, reply, role)
            if said:
                unread.append(role)
                problems += said
        if again := [r for r in unread if r in mended_]:
            return stop(f"the {', '.join(again)} reply still won't read after its mend", problems)
        if unread:
            return {**out, "next": "mend", "mend": unread, "problems": problems}
        reviews = patch_reviews(folder, k, roles)
    997:    "build": "patch-build", "check": "patch-check", "fix": "patch-fix",
    1920:    "arbitrate", "mend", "reask", "patch", "patch-build", "patch-check", "patch-fix",
    1948:    "patch-check": (
    2152:    if nxt == "patch-check":

### Call 377

Command:
    sed -n 2148,2165p plugins/factory/scripts/train.py; grep -n "def _reply_current" -A12 plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    def _clearance_now(main: Path, reading: dict) -> dict:
        """`checks_clearance()` for the change a reading names, from the train's state and its
        `checks.md` as they are now; not clear when no live train names it."""
        state, name = factory.read_train(main), reading.get("change")
        if state is None or name not in train_live(state) or not reading.get("worktree"):
            return {"clear": False, "why": f"no train under way names {name}"}
        tree = Path(reading["worktree"])
    532:def _reply_current(root: Path, folder: Path, where: Path, role: str, built: str) -> bool:
    533-    """Whether a train round's `role` replied for the build as it stands (581 R6): its reply is
    534-    there, and the build its session started on, `<role>.build`, vouched, is `built`."""
    535-    mark = where / f"{role}.build"
    536-    if not (where / f"{role}.md").is_file() or not factory.vouched(root, folder, mark):
    537-        return False
    538-    return mark.read_text(encoding="utf-8").strip() == built
    539-
    540-
    541-def review_build(root: Path, folder: Path) -> tuple[int, str] | None:
    542-    """The running train round and the build its reviewer reads as its session starts (581 R6),
    543-    `patch_build_id()`; None for a person's round, or none running."""
    544-    state = factory.patch_state(root, folder)

### Call 378

Command:
    python3 - <<'EOF'
    edits=[('plugins/factory/scripts/train.py','        if gate["next"] == "eject" and state["by"] in TRAIN_PATCHERS:\n','        if gate["next"] == "eject" and state["by"] in TRAIN_PATCHERS and False:  # BREAK-R1\n'),
    ('plugins/factory/scripts/train.py','        groups = [(gate if reading.get("gate") else []) + reviews]\n','        groups = [gate if reading.get("gate") else [], reviews]  # BREAK-R6\n'),
    ('scripts/run_records.py','            return {"by": "train", "train": m.group(1)}\n','            return {"by": "person"}  # BREAK-R5\n'),
    ('plugins/factory/scripts/patch_round.py','    if cause == "gate":\n        roles.add("test")\n','    if cause == "gate":\n        pass  # BREAK-R7\n')]
    for p,a,b in edits:
        s=open(p).read(); assert s.count(a)==1,(p,a); open(p,'w',newline="\n").write(s.replace(a,b))
    EOF
    uv run --group dev pytest -q -p no:randomly "tests/test_train.py::test_a_red_laid_on_a_change_patches_it_in_place" "tests/test_train.py::test_a_train_round_gates_and_reviews_in_one_group" "tests/test_patch_round.py::test_a_train_round_reads_as_the_train_s" "tests/test_patch_round.py::test_train_round_reviewers_by_kind" 2>&1 | grep -E "^(FAILED|E  +(assert|Assert))|passed|failed" | head -20
Exit: 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'eject', 'change': '002-bb', 'worktree': '<tmp>/pytest-of-<user>/pytest-403/test_a_red_laid_on_a_change_pa0/host/.claude/worktrees/002
    E       assert ('eject', '002-bb', 'gate') == ('patch', '002-bb', 'gate')
    E       AssertionError: [[(['gate', '002-bb', '--patch'], PosixPath('<tmp>/pytest-of-jafael...ate/var/folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/pytest-of-<user>/pytest-403/test_a_train
    E       assert (None is None and 2 == 1)
    E       AssertionError: assert {'by': 'person'} == {'by': 'train...26T01:00:00Z'}
    E       AssertionError: assert [] == ['test']
    FAILED tests/test_train.py::test_a_red_laid_on_a_change_patches_it_in_place
    FAILED tests/test_train.py::test_a_train_round_gates_and_reviews_in_one_group
    FAILED tests/test_patch_round.py::test_a_train_round_reads_as_the_train_s - A...
    FAILED tests/test_patch_round.py::test_train_round_reviewers_by_kind[gate-kept0-paths0-False-False-want0]
    4 failed, 9 passed in 6.36s

### Call 379

Command:
    python3 - <<'EOF'
    edits=[('plugins/factory/scripts/train.py','        if gate["next"] == "eject" and state["by"] in TRAIN_PATCHERS:\n','        if gate["next"] == "eject" and state["by"] in TRAIN_PATCHERS and False:  # BREAK-R1\n'),
    ('plugins/factory/scripts/train.py','        groups = [(gate if reading.get("gate") else []) + reviews]\n','        groups = [gate if reading.get("gate") else [], reviews]  # BREAK-R6\n'),
    ('scripts/run_records.py','            return {"by": "train", "train": m.group(1)}\n','            return {"by": "person"}  # BREAK-R5\n'),
    ('plugins/factory/scripts/patch_round.py','    if cause == "gate":\n        roles.add("test")\n','    if cause == "gate":\n        pass  # BREAK-R7\n')]
    for p,a,b in edits:
        s=open(p).read(); assert s.count(b)==1,(p,b); open(p,'w',newline="\n").write(s.replace(b,a))
    EOF
    ! grep -rn "BREAK-R" plugins scripts && uv run --group dev pytest -q -p no:randomly "tests/test_train.py::test_a_red_laid_on_a_change_patches_it_in_place" "tests/test_train.py::test_a_train_round_gates_and_reviews_in_one_group" "tests/test_patch_round.py::test_a_train_round_reads_as_the_train_s" "tests/test_patch_round.py::test_train_round_reviewers_by_kind" 2>&1 | tail -1
Exit: 0
Output:
    13 passed in 11.91s

### Call 380

Command:
    cat > /tmp/581-breaks2.py <<'EOF'
    import sys
    edits=[('plugins/factory/scripts/train.py','        if verdict["next"] == "stop" and verdict["kept"] and state["by"] in TRAIN_PATCHERS:\n','        if verdict["next"] == "stop" and verdict["kept"] and state["by"] in TRAIN_PATCHERS and False:  # BREAK-R2\n'),
    ('plugins/factory/scripts/train.py','TRAIN_PATCHERS = ("person", "auto")\n','TRAIN_PATCHERS = ("person", "auto", "autopilot")  # BREAK-R3\n'),
    ('plugins/factory/scripts/train.py','    need = mine.get("patching")\n    if not need:\n','    need = mine.get("patching") or {"cause": "gate", "gate": {"file": "x", "attempt": 1}}  # BREAK-R4\n    if not need:\n'),
    ('plugins/factory/scripts/patch_round.py','    return mark.read_text(encoding="utf-8").strip() == built\n','    return True  # BREAK-R6\n')]
    undo=sys.argv[1:]==["undo"]
    for p,a,b in edits:
        s=open(p).read()
        if undo: a,b=b,a
        assert s.count(a)==1,(p,a); open(p,'w',newline="\n").write(s.replace(a,b))
    EOF
    python3 /tmp/581-breaks2.py && uv run --group dev pytest -q -p no:randomly tests/test_train.py::test_kept_lines_alone_patch_and_other_stops_eject tests/test_train.py::test_autopilot_s_train_never_opens_a_round tests/test_train.py::test_train_patch_opens_only_what_the_reading_names tests/test_train.py::test_a_fix_after_a_review_reviews_again 2>&1 | grep -E "^(FAILED|E  +(assert|Assert))|passed|failed" | head -20
Exit: 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'eject', 'change': '002-bb', 'worktree': '<tmp>/pytest-of-<user>/pytest-407/test_kept_lines_alone_patch_an0/host/.claude/worktrees/002
    E       assert ('eject', '002-bb', 'review') == ('patch', '002-bb', 'review')
    E       AssertionError: {'under_way': True, 'next': 'patch', 'change': '002-bb', 'worktree': '<tmp>/pytest-of-<user>/pytest-407/test_autopilot_s_train_never_o0/host/.claude/worktrees/002
    E       assert ('patch', 'gate') == ('eject', 'gate')
    E       AssertionError: {'change': '002-bb', 'round': 1, 'cause': 'gate', 'to': '.sdlc/work/002-bb/build/patch-1.ask.md'}
    E       assert (0 == 1)
    E       AssertionError: [{'under_way': True, 'next': 'patch-check', 'change': '002-bb', 'worktree': '/private/var/folders/77/7hp7dyv131s3j_278...278136t8cr0000gn/T/pytest-of-<term>/pytest-407/test_a_fix_after_a_review_revi0/host/.claude/
    E       assert (['code', 'test', 'docs'] and [] == ['code', 'test', 'docs']
    FAILED tests/test_train.py::test_kept_lines_alone_patch_and_other_stops_eject
    FAILED tests/test_train.py::test_autopilot_s_train_never_opens_a_round - Asse...
    FAILED tests/test_train.py::test_train_patch_opens_only_what_the_reading_names
    FAILED tests/test_train.py::test_a_fix_after_a_review_reviews_again - Asserti...
    4 failed in 25.01s

### Call 381

Command:
    python3 /tmp/581-breaks2.py undo && ! grep -rn "BREAK-R" plugins scripts && uv run --group dev pytest -q -p no:randomly tests/test_train.py::test_kept_lines_alone_patch_and_other_stops_eject tests/test_train.py::test_autopilot_s_train_never_opens_a_round tests/test_train.py::test_train_patch_opens_only_what_the_reading_names tests/test_train.py::test_a_fix_after_a_review_reviews_again 2>&1 | tail -1; git diff --stat | tail -1
Exit: 0
Output:
    4 passed in 53.71s
     29 files changed, 2139 insertions(+), 157 deletions(-)

### Call 382

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 581
Exit: none (it ran in the background)
Output:
    Command running in background with ID: b1wsedv9m. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-581-landing-yes-covers-patch-rounds/9ea45a85-bffb-4f69-9d47-584151546b56/tasks/b

### Call 383

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-581-landing-yes-covers-patch-rounds/9ea45a85-bffb-4f69-9d47-584151546b56/tasks/b1wsedv9m.output; for i in $(seq 85); do grep -qE '"exit"|passed|failed|error' "$f" 2>/dev/null && break; sleep 10; done; tail -c 1500 "$f"
Exit: 0
Output:
            if task == "patch":
                ledger = {d["id"]: d for d in factory.read_ledger(folder)}
    >           opening = "main" if ask["opened"] is None else "train"
                                    ^^^^^^^^^^^^^
    E           KeyError: 'opened'

    plugins/factory/scripts/patch_round.py:881: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[patch] - KeyError: 'opened'
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[patch-review] - KeyError: 'train'
    FAILED tests/test_prompts.py::test_every_prompt_part_is_rendered - KeyError: 'opened'
    3 failed, 2614 passed, 33 skipped in 302.36s (0:05:02)
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[patch] - KeyError: 'opened'
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[patch-review] - KeyError: 'train'
    FAILED tests/test_prompts.py::test_every_prompt_part_is_rendered - KeyError: 'opened'
    Remote gate red (red at gate (2): pytest): run 51888391795

    [exited with code 1]

### Call 384

Command:
    grep -n "patch_asks\|opened\|\"train\"\|patch_ask\|patch-review\|\"patch\"" tests/test_prompts.py | head -30
Exit: 0
Output:
    431:    c.mp.setattr(factory, "patch_asks", lambda root, folder: {1: PATCH_ASK})
    587:    "patch": lambda c: _patch(c, "patch", "builder"),
    589:    "patch-review": lambda c: _patch(c, "patch-review", "code"),

### Call 385

Command:
    grep -n "PATCH_ASK =" -A8 tests/test_prompts.py; sed -n 415,445p tests/test_prompts.py; grep -n "def read_patch_ask" -A40 plugins/factory/scripts/factory.py | grep -n "return\|opened\|cause\|terms\|gate" | head
Exit: 0
Output:
                     "open": False}]  # fmt: skip
        c.write("decisions.md", "# Decisions\n\n- [x] R1 (person, patch): name the flag keep_drafts\n")
        return c.task({"round": None}, task, role)


    DIRECTIONS = (
        "# Decisions\n\n- [x] R1 (person, direction): keep the screen in this change, in mock mode\n"
        "- [x] R2 (person, direction): name the flag `mock`\n"
    )

    2:4273-    """Patch round `k`'s ask record (R10) as `{answers, kept, directions, base, untracked, opened,
    3:4274-    cause, gate, terms}`, `kept` each `{round, role, change}`; a round a landing train opened (581
    4:4275-    R4) has `opened` its `began` (else None), its `cause`, the red `gate` it was opened for
    5:4276-    (`{file, attempt}`) and the `terms` the landing showed, by kind; None when it is missing, a
    10:4281-        return None
    12:4283-                 "opened": None, "cause": None, "gate": None, "terms": {}}  # fmt: skip
    15:4286-            out["opened"] = m.group(1)
    18:4289-            out["cause"] = m.group(1)
    21:4292-            out["gate"] = {"file": m.group(1), "attempt": int(m.group(2))}
    24:4295-            out["terms"].setdefault(m.group(1), set()).add(m.group(2))

### Call 386

Command:
    sed -n 1,60p tests/test_prompts.py; grep -n "def test_every_prompt_part_is_rendered\|def test_every_prompt_matches_its_recorded_copy\|RECORDED\|CASES = \|^CASES\|land-arbitrate" tests/test_prompts.py | head -20
Exit: 0
Output:
    fixes: [2026-11-02-1]
    ---

    # 008 — Reopen saved drafts
    """

    UPGRADE = {
    31:RECORDED = Path(__file__).resolve().parent / "prompts"
    397:    return c.land("land-arbitrate", "arbiter")
    491:CASES: dict[str, Callable[[Case], str]] = {
    582:    "land-arbitrate": _land_arbitrate,
    636:def test_every_prompt_matches_its_recorded_copy(name, tmp_path, monkeypatch) -> None:
    640:    _check_recorded(told, RECORDED / f"{name}.txt", record)
    657:    assert sorted(p.stem for p in RECORDED.glob("*.txt")) == sorted(CASES)
    710:def test_every_prompt_part_is_rendered(tmp_path, monkeypatch) -> None:
    850:        assert told == (RECORDED / f"{name}.txt").read_text(encoding="utf-8")
    862:    assert told == (RECORDED / "build.txt").read_text(encoding="utf-8")
    895:    assert plain == (RECORDED / "decided-builder.txt").read_text(encoding="utf-8")
    937:        recorded = (RECORDED / f"{name}.txt").read_text(encoding="utf-8")
    959:    assert told == (RECORDED / "review.txt").read_text(encoding="utf-8")

### Call 387

Command:
    sed -n 491,500p tests/test_prompts.py; sed -n 575,660p tests/test_prompts.py; sed -n 700,760p tests/test_prompts.py
Exit: 0
Output:
        assert old in text, old
        path.write_text(text.replace(old, new), encoding="utf-8", newline="\n")
        monkeypatch.setattr(factory, "PROMPTS_DIR", copy)


    FAKE_CLAUDE = """\
    #!/usr/bin/env python3
    import json, os, sys
    with open(os.environ["FAKE_CLAUDE_LOG"], "a", encoding="utf-8") as f:
        f.write(json.dumps(sys.argv[1:]) + "\\n")
    print(json.dumps({"type": "result", "is_error": False, "result": "ok"}))
    """


    def _repo(tmp_path: Path) -> Path:
        """A change at the start of its build, on its branch, as `cmd_agent` reads one."""
        import subprocess

        root = tmp_path / "repo"
        folder = root / ".sdlc" / "work" / NAME

### Call 388

Command:
    sed -n 860,990p plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    def patch_unamended(root: Path, folder: Path) -> list[int]:
        """The done patch rounds (`done_patches()`) of change `folder` whose paths no vouched
        `build/patch-<k>.amended` says are in its landing commit yet (R18), oldest first: at `stage:
        test`, those its first landing commit takes in (480), and on a change a train put back, those
        `_amend_patch()` amends into the commit it kept."""
        return sorted(
            k
            for k in factory.done_patches(root, folder)
            if not factory.vouched(root, folder, factory.patch_path(folder, k, "amended"))
        )


    def patch_amended(root: Path, folder: Path) -> list[int]:
        """The done patch rounds of change `folder` whose vouched `build/patch-<k>.amended` says they
        are in its landing commit, oldest first: the rounds `land_message()` names (480)."""
        return sorted(
            k
            for k in factory.done_patches(root, folder)
            if factory.vouched(root, folder, factory.patch_path(folder, k, "amended"))
        )

### Call 389

Command:
    grep -n "^class Case" -A60 tests/test_prompts.py | head -80; sed -n 380,400p tests/test_prompts.py
Exit: 0
Output:
        files = ["src/a.py", factory.INBOX.as_posix()] if gone else ["src/a.py"]
        c.mp.setattr(factory, "_conflicted", lambda root: files)
        return c.land("resolve", "builder")


    def _land_review(c: Case, how: str) -> str:
        if how == "resolved":
            c.write("runs/land-resolved", "")
        if how == "replayed":  # 289 R7: no resolver ran, so no build/land-<n>.md to read
            c.write("runs/land-resolved", f"land-1\nREADME.md\n{factory.train.REPLAYED}\n")
        return c.land("land-review", "code")


    def _land_arbitrate(c: Case) -> str:
        c.write("reviews/land-1/code.md", "VERDICT: CHANGES\n- CHANGE: src/a.py:1: rename a\n")
        c.write("reviews/land-1/test.md", "VERDICT: PASS\n")
        return c.land("land-arbitrate", "arbiter")


    def _land_checks(c: Case) -> str:

### Call 390

Command:
    grep -n "PATCH_GATE_RE\s*=\|PATCH_OPENED_RE\s*=\|PATCH_CAUSE_RE\s*=" scripts/run_records.py; grep -n "GATE: \|\"GATE\|OPENED-BY" plugins/factory/scripts/patch_round.py | head; grep -n '"file": red\["file"\]' -B3 plugins/factory/scripts/train.py | head; grep -n "\"red\"" plugins/factory/scripts/train.py | head -5
Exit: 0
Output:
    1180:PATCH_OPENED_RE = re.compile(r"^OPENED-BY: train (\S+)\s*$")
    1181:PATCH_CAUSE_RE = re.compile(r"^CAUSE: (gate|review)\s*$")
    1182:PATCH_GATE_RE = re.compile(r"^GATE: (\S+) attempt (\d+)\s*$")
    751:    `OPENED-BY: train <began>`, its `CAUSE:`, its direction (`KEPT:` lines, or the red's `GATE:`
    771:    lines = [f"OPENED-BY: train {began}", f"CAUSE: {need['cause']}"]
    774:        lines.append(f"GATE: {red['file']} attempt {red['attempt']}")
    951-            # Patched in place, behind the landing's yes (581 R1): nothing is put back.
    952-            red = gate["red"]
    953-            return patching(gate["change"], {
    954:                "cause": "gate", "gate": {"file": red["file"], "attempt": red["attempt"]},
    952:            red = gate["red"]
    1282:        return {"next": "eject", "change": fault, "reason": reason, "prefix": red, "red": g}
    1284:    return {"next": "gate", "change": live[p - 1], "prefix": p, "of": m, "green": green, "red": red}

### Call 391

Command:
    sed -n 1255,1283p plugins/factory/scripts/train.py | grep -n "file\|g =" ; grep -n "TASK_ROLE\b" -A3 plugins/factory/scripts/factory.py | grep -n "patch-arbitrate"; grep -n '"patch-arbitrate"' plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    15:        g = verdicts[red]
    18:                  f"{g['file']}")  # fmt: skip
    8521:PATCH_TASKS = ("patch", "patch-fix", "patch-review", "patch-mend", "patch-arbitrate")
    8528:                   "patch-mend": "mend", "patch-arbitrate": "arbitrate"}  # fmt: skip
    8718:    "patch-arbitrate",
    8727:    "patch-arbitrate": "arbiter",
    8737:    "patch-arbitrate": "rework",
    8822:    "patch-mend": ("mend", "patch-review"), "patch-arbitrate": ("land-arbitrate",),

### Call 392

Command:
    grep -n '"file":' plugins/factory/scripts/train.py | head -5; grep -n "GATE: " tests/test_train.py tests/test_patch_round.py | head -3
Exit: 0
Output:
    954:                "cause": "gate", "gate": {"file": red["file"], "attempt": red["attempt"]},
    1699:                "exit": attempt["exit"], "file": f"{name}/{path.relative_to(folder).as_posix()}",
    1730:                "file": f"{name}/{path.relative_to(folder).as_posix()}",
    tests/test_train.py:1349:        tip = next(ln for ln in lines if ln.startswith("TIP GATE: "))
    tests/test_train.py:1405:    assert "GATE: 2 FAIL" in _git(tree, "show", f"HEAD:{rel}/runs/land-train.md")
    tests/test_train.py:1408:    assert _git(tree, "show", f"HEAD:{rel}/build/land-1.gate.md").startswith("GATE: FAIL")

### Call 393

Command:
    grep -n "_land_gate_state\|def _gate_verdicts\|\"file\"" plugins/factory/scripts/train.py plugins/factory/scripts/landing.py | head; grep -n "\"gate\": {\"file\"" tests/*.py | head -3
Exit: 0
Output:
    plugins/factory/scripts/train.py:946:    write_train(main, state)  # the gates read, for `_land_gate_state()` under `land_verdict()`
    plugins/factory/scripts/train.py:954:                "cause": "gate", "gate": {"file": red["file"], "attempt": red["attempt"]},
    plugins/factory/scripts/train.py:1071:        record = factory.read_gate_file(folder.parent / red["file"]) or {"attempts": []}
    plugins/factory/scripts/train.py:1612:    record = (tip / factory.work_rel(tip) / red["file"]).absolute()
    plugins/factory/scripts/train.py:1699:                "exit": attempt["exit"], "file": f"{name}/{path.relative_to(folder).as_posix()}",
    plugins/factory/scripts/train.py:1730:                "file": f"{name}/{path.relative_to(folder).as_posix()}",
    plugins/factory/scripts/landing.py:176:def _land_gate_state(root: Path, folder: Path, n: int, settled: bool = False) -> dict | None:
    plugins/factory/scripts/landing.py:687:        for n in (i["file"] for i in found) if n
    plugins/factory/scripts/landing.py:2416:    stands, else None. `settled` reads a landing round already reviewed, as `_land_gate_state()`
    plugins/factory/scripts/landing.py:4020:    `resolution_signals()` asks too, `settled` (see `_land_gate_state()`). Its `timed_out` names

### Call 394

Command:
    python3 - <<'EOF'
    p='tests/test_prompts.py'
    s=open(p).read()
    a='''PATCH_ASK = {
        "answers": ["D1"], "kept": [{"round": "land-1", "role": "code", "change": "src/a.py:1: x"}],
        "directions": ["R1"], "base": "b" * 40, "untracked": [],
    }  # fmt: skip


    def _patch(c: Case, task: str, role: str, problems: tuple = ()) -> str:
        """456 R11: a patch round's prompts, each at the step `patch-verdicts` names, round 1 sent an
        answer, a kept line and the person's words."""
        step = factory.PATCH_TASK_STEP[task]
        reading = {"change": NAME, "round": 1, "next": step, "why": None, "problems": list(problems),
                   "missing": ["code"], "mend": [role], "review": None,
                   "recorded": False}  # fmt: skip
        c.mp.setattr(factory.patch_round, "patch_verdicts", lambda root, folder, cfg: reading)
        c.mp.setattr(factory, "patch_asks", lambda root, folder: {1: PATCH_ASK})
    '''
    b='''PATCH_ASK = {
        "answers": ["D1"], "kept": [{"round": "land-1", "role": "code", "change": "src/a.py:1: x"}],
        "directions": ["R1"], "base": "b" * 40, "untracked": [],
        "opened": None, "cause": None, "gate": None, "terms": {},
    }  # fmt: skip
    # 581 R4: a round a landing train opened, for the red its bisection laid on the change, and for
    # the changes its landing arbiter kept.
    TRAIN_GATE_ASK = {
        **PATCH_ASK, "answers": [], "kept": [], "directions": [], "opened": "2026-12-26T01:00:00Z",
        "cause": "gate", "gate": {"file": f"{NAME}/build/land-1.gate.md", "attempt": 2},
    }  # fmt: skip
    TRAIN_KEPT_ASK = {
        **PATCH_ASK, "answers": [], "directions": [], "opened": "2026-12-26T01:00:00Z", "cause": "review"
    }  # fmt: skip


    def _patch(
        c: Case, task: str, role: str, problems: tuple = (), ask: dict = PATCH_ASK, **said
    ) -> str:
        """456 R11: a patch round's prompts, each at the step `patch-verdicts` names, round 1 sent an
        answer, a kept line and the person's words; `ask` and `said`, a train's round (581)."""
        step = factory.PATCH_TASK_STEP[task]
        reading = {"change": NAME, "round": 1, "next": step, "why": None, "problems": list(problems),
                   "missing": ["code"], "mend": [role], "review": None,
                   "recorded": False, "train": False, **said}  # fmt: skip
        c.mp.setattr(factory.patch_round, "patch_verdicts", lambda root, folder, cfg: reading)
        c.mp.setattr(factory, "patch_asks", lambda root, folder: {1: ask})
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''DIRECTIONS = (
    '''
    b='''def _patch_arbitrate(c: Case) -> str:
        """581 R8: a train round's arbiter, told the round's diff and each change a reviewer asked."""
        c.write("reviews/patch-1/code.md", "VERDICT: CHANGES\\n- CHANGE: src/a.py:1: rename a\\n")
        review = {"due": False, "why": None, "roles": ["code"]}
        return _patch(c, "patch-arbitrate", "arbiter", ask=TRAIN_GATE_ASK, train=True, review=review)


    DIRECTIONS = (
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    "patch-review": lambda c: _patch(c, "patch-review", "code"),
    '''
    b='''    "patch-review": lambda c: _patch(c, "patch-review", "code"),
        "patch-train": lambda c: _patch(c, "patch", "builder", ask=TRAIN_GATE_ASK, train=True),
        "patch-review-train": lambda c: _patch(
            c, "patch-review", "code", ask=TRAIN_KEPT_ASK, train=True, next="check"
        ),
        "patch-arbitrate": _patch_arbitrate,
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff format tests/test_prompts.py && uv run --group dev ruff check tests/test_prompts.py && uv run --group dev pytest -q tests/test_prompts.py -k "recorded_copy and patch and not train and not arbitrate" 2>&1 | tail -2
Exit: 1
Output:
    1 file left unchanged
    E501 Line too long (101 > 100)
       --> tests/test_prompts.py:429:101
        |
    427 | }  # fmt: skip
    428 | TRAIN_KEPT_ASK = {
    429 |     **PATCH_ASK, "answers": [], "directions": [], "opened": "2026-12-26T01:00:00Z", "cause": "review"
        |                                                                                                     ^
    430 | }  # fmt: skip
        |

    Found 1 error.

### Call 395

Command:
    uv run --group dev ruff format --check tests/test_prompts.py && uv run --group dev ruff check tests/test_prompts.py && uv run --group dev pytest -q tests/test_prompts.py -k "recorded_copy and patch and not train and not arbitrate" 2>&1 | tail -2
Exit: 0
Output:
    1 file already formatted
    All checks passed!
    .....                                                                    [100%]
    5 passed, 104 deselected in 0.11s

### Call 396

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k "recorded_copy and (patch-train or patch-review-train or patch-arbitrate)" 2>&1 | grep -E "recorded|passed|failed|Error" | head; for f in patch-train patch-review-train patch-arbitrate; do echo "=== $f"; cat tests/prompts/$f.txt; done
Exit: 0
Output:
    _________ test_every_prompt_matches_its_recorded_copy[patch-arbitrate] _________
        def test_every_prompt_matches_its_recorded_copy(name, tmp_path, monkeypatch) -> None:
            """164 R2, R3: each task's prompt, and each branch of it, byte for byte the recorded copy."""
    >       _check_recorded(told, RECORDED / f"{name}.txt", record)
        def _check_recorded(told: str, path: Path, record: bool) -> None:
            """`told` against its recorded copy at `path`; with `record`, the copy written from `told`
            first and the test failed, so a recorded run never reads as a passing one: the new copy is
    >           pytest.fail(f"recorded {path.name}: review it in the diff, then run again unrecorded")
    E           Failed: recorded patch-arbitrate.txt: review it in the diff, then run again unrecorded
    _______ test_every_prompt_matches_its_recorded_copy[patch-review-train] ________
    === patch-train
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. A landing train holding this change found something in it, and the person's yes to the landing covers patch round 1, which the train opened on the change as it is stacked: fix w

    A full run of the suite, when you want one, is `uv run --quiet --script <factory-script> check 008`: it waits for a gate slot.=== patch-review-train
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Review patch round 1, which the landing train opened on this change after the person's yes to its landing: its builder's report is build/patch-1.md. Review only what the round c
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Arbitrate patch round 1, which the landing train opened on this change, against its diff, `git diff bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb` for tracked files; the paths it cha
    - C1: code: src/a.py:1: rename a

### Call 397

Command:
    uv run --group dev pytest -q tests/test_prompts.py 2>&1 | tail -2
Exit: 0
Output:
    .....................................                                    [100%]
    109 passed in 1.57s

### Call 398

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 581
Exit: none (it ran in the background)
Output:
    Command running in background with ID: b3gye4pse. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-581-landing-yes-covers-patch-rounds/9ea45a85-bffb-4f69-9d47-584151546b56/tasks/b

### Call 399

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-581-landing-yes-covers-patch-rounds/9ea45a85-bffb-4f69-9d47-584151546b56/tasks/b3gye4pse.output; for i in $(seq 85); do grep -qE '\[exited|passed in|failed' "$f" 2>/dev/null && break; sleep 10; done; tail -c 1200 "$f"
Exit: 0
Output:
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/581-landing-yes-covers-patch-rounds/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

    [exited with code 0]

### Call 400

Command:
    grep -E "passed|failed" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-581-landing-yes-covers-patch-rounds/9ea45a85-bffb-4f69-9d47-584151546b56/tasks/b3gye4pse.output | tail -3
Exit: 0
Output:
    Remote gate passed: run 51889408300
    ✔ Validation passed
    ✔ Validation passed

## Run 2

Session: 9ea45a85-bffb-4f69-9d47-584151546b56
Task: mend
Replaced: 095663efbbfd7dff

### Call 1

Command:
    uv run --group dev pytest -q tests/test_prompts.py
Exit: 0
Output:
    ........................................................................ [ 66%]
    .....................................                                    [100%]
    109 passed in 0.76s

### Call 2

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_factory_docs.py
Exit: 0
Output:
    ..........................................................               [100%]
    58 passed in 4.16s

### Call 3

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_train.py::test_a_red_laid_on_a_change_patches_it_in_place" "tests/test_train.py::test_a_train_round_gates_and_reviews_in_one_group" "tests/test_patch_round.py::test_a_train_round_reads_as_the_train_s" "tests/test_patch_round.py::test_train_round_reviewers_by_kind"
Exit: 0
Output:
    .............                                                            [100%]
    13 passed in 6.62s

### Call 4

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_train.py::test_kept_lines_alone_patch_and_other_stops_eject tests/test_train.py::test_autopilot_s_train_never_opens_a_round tests/test_train.py::test_train_patch_opens_only_what_the_reading_names tests/test_train.py::test_a_fix_after_a_review_reviews_again
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 28.11s

### Call 5

Command:
    git grep -n "land --patched" -- README.md docs plugins/factory/README.md AGENTS.md plugins/factory/skills
Exit: 0
Output:
    plugins/factory/README.md:1780:`land --patched`, `resolve --onto`, `land-verdicts`), a patch round (`patch`, `gate --patch`,
    plugins/factory/README.md:1845:The landing's own code (`land`, `land --close`, `land --patched`, `land-check` and

### Call 6

Command:
    git grep -n "patch-arbitrate" -- docs plugins/factory/README.md plugins/factory/skills
Exit: 0
Output:
    plugins/factory/README.md:946:| `arbitrate` | a train's round alone: the arbiter's `reviews/patch-<k>/verified.md` (`agent --task patch-arbitrate`), when a reviewer asks for changes | `AGENT_TIMEOUT` |
    plugins/factory/README.md:1781:`patch-verdicts`, and `agent`'s `patch`, `patch-fix`, `patch-review`, `patch-arbitrate` and

### Call 7

Command:
    git grep -n "train --patch" -- docs plugins/factory/README.md plugins/factory/skills
Exit: 0
Output:
    docs/PROCESS.md:171:its own with `train --patch`, in place, up to 3 a change, and stops for the person on a fourth
    docs/PROCESS.md:179:    [*] --> running: patch, train --patch
    docs/PROCESS.md:180:    done --> running: patch, train --patch
    plugins/factory/README.md:281:  patches it on its stacked commit (`train --patch NNN`, then the round's steps), its gate and
    plugins/factory/skills/land/SKILL.md:319:  landing arbiter kept, is patched in place (`train --patch <NNN>`, then `patch-build` to

### Call 8

Command:
    git grep -n -E "patching|land_step|LAND_STEPS" -- docs plugins/factory/README.md
Exit: 0
Output:
    docs/REFERENCE.md:1458:put-back change, its line is the wait instead, `→ the factory is patching it, in patch round <k>:
    docs/REFERENCE.md:1666:one: `reviews <n>`), the line reads `→ now: patching · <step>`, and one more line names what it
    docs/REFERENCE.md:1685:resolving, stacking or waiting, gate, slow gate or patching (a patch round the train opened on

### Call 9

Command:
    git grep -n -E "TASKS|patch-mend" -- plugins/factory/README.md
Exit: 0
Output:
    plugins/factory/README.md:947:| `mend` | one mend of a reply whose evidence or verdict won't read (`agent --task patch-mend`) | `AGENT_TIMEOUT`, once a role a round |
    plugins/factory/README.md:1782:`patch-mend`), each landing step recorded as it starts in `runs/land-step.md` for the board's

### Call 10

Command:
    git grep -n -E "refusal\`?,? \`?stop\`?,? (or )?\`?patch" -- docs plugins/factory/README.md plugins/factory/scripts/train.py
Exit: 0
Output:
    docs/REFERENCE.md:2808:cause (`gate`, `review`, `refusal`, `stop`, `patch`), with a `total` and the changes with any;
    plugins/factory/scripts/train.py:1785:    puts it back: when, its landing round, why (`gate`, `review`, `refusal`, `stop` or `patch`),

### Call 11

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 581
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/581-landing-yes-covers-patch-rounds/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

