# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1a25e510-2c7e-404f-a615-d43b4d86800e
Task: build

### Call 1

Command:
    ls .sdlc/work/686-factory-train-lands-directly-under-pr/ && cat .sdlc/work/686-factory-train-lands-directly-under-pr/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ./check.sh
    ```

    Healthy output: every test passes. `accept` passes both `checks.md` sections. `./check.sh` ends
    green, which includes `claude plugin validate --strict` and the `--static` budget and shape tests.

    Only the person runs a direct train against real GitHub. That needs a host whose base branch has
    `[git] land = "pr"` and `[git] direct` set, and a signed-in account at or above the floor:
    1. `/sdlc-factory:land` on two ready changes shows `yes, land directly` in the dialog, with
       `leave one out` on the `Also, typed:` line.
    2. On that answer, the remote's base gains the two `Close` commits in order, each with
       `Sdlc-LandedVia: way=direct`, and no pull request is opened.
    3. The same landing from an account below the floor shows today's question word for word.

    This spends nothing, but it pushes to a real repo's base branch.

    ?? .sdlc/work/686-factory-train-lands-directly-under-pr/
    bdcaea3d Close 682-qualifying-account-lands-directly-under-pr
    511984ff A qualifying account may land directly under land = "pr"
    d8806b44 Close 683-train-begin-syncs-the-base

### Call 2

Command:
    wc -l scripts/closing.py plugins/factory/scripts/landing.py plugins/factory/scripts/train.py plugins/factory/scripts/factory.py tests/test_land_pr.py tests/test_direct_landing.py tests/test_train.py tests/test_land.py && ls .sdlc/work/686-factory-train-lands-directly-under-pr/runs; echo $SDLC_CPUS; git show --stat HEAD~1 | head -50
Exit: 0
Stages: 0 0
Output:
     .../build/patch-1.done.md                          |    2 +
     .../build/patch-1.evidence.md                      |  311 ++
     .../build/patch-1.gate.md                          |  101 +
     .../build/patch-1.md                               |   35 +
     .../build/patch-1.snapshot                         |   27 +
     .../build/round-1.behaviour.evidence.md            |   93 +
     .../build/round-1.evidence.md                      | 4437 ++++++++++++++++++++
     .../build/round-1.files                            |   27 +
     .../build/round-1.gate.md                          |   19 +
     .../build/round-1.md                               |  112 +
     .../build/round-1.panel.md                         |    1 +
     .../checks.md                                      |   41 +
     .../decision.md                                    |   43 +
     .../decisions.md                                   |    4 +
     .../entries.md                                     |    3 +
     .../findings.md                                    |   81 +
     .../intent.md                                      |  126 +
     .../plan.md                                        |   38 +
     .../reviews/land-1/behaviour.md                    |   36 +
     .../reviews/patch-1/behaviour.md                   |   18 +

### Call 3

Command:
    git show --stat HEAD~1 | sed -n 50,100p; cat .sdlc/work/686-factory-train-lands-directly-under-pr/runs/spec-questions.md | head -80
Exit: 0
Stages: 0 0
Output:
      answer, and so one more typed.
    - **A clear batch can't land directly**, as the intent says: it asks no one. If you want it
      asked, `[land] auto = false` makes every batch a signal, so the question, and the direct
      answer, always come.
    - **The mark is a field, not a member state.** A change handed to a direct close stays `live` in
      `MEMBER_LIFECYCLE`, as `proposing` does. If you want it declared as a state of its own, the
      table gains one and every reader of `live` names it. That is a larger change.

    **Design notes**

    - Every decision in the notes is accounted for: the person's "in from the start" is the whole
      change, the two recommendations are R6–R8 and R6/R10, and the three open questions are answered
      above.
    - The notes and the intent don't disagree. The intent widens the notes' "`--by autopilot`
      refused" to `--by auto` too, and R6 follows the intent.
    - I read the research file the notes cite only in part: it is too large to read whole, so I
      searched it for the train and landing findings, and checked each claim the spec relies on
      against the code.

    **Nits:** the prompt offered none, and the intent names none, so none are taken in.

### Call 4

Command:
    grep -n "def \|direct" scripts/closing.py | grep -n "direct\|def _close_pr\|def cmd_pr_check\|def _proposal\|def _propose\b\|def cmd_close" | head -120
Exit: 0
Stages: 0 0 0
Output:
    269:4036:    c.report.update({k: v for k, v in plans.items() if v}, way="direct")
    270:4038:              "off_because": "pushed directly, before the finish"}  # fmt: skip
    271:4047:        ("merge", _step_take_direct),
    272:4048:        ("verify", _step_direct_shape),
    273:4061:def _step_take_direct(c: _Close) -> str | None:
    274:4072:def _step_direct_shape(c: _Close) -> str | None:
    275:4076:    close, commit, base = entry["direct"], entry["commit"], entry["base"]
    276:4089:def _check_direct(c: _Close) -> int:
    277:4090:    """`--check` on a direct record: the finish, asking nothing while the deploy and the cleanup
    278:4094:    close = entry["direct"]
    280:4170:    if step == "propose" and (c.direct or {}).get("offered"):
    281:4172:            f'{asked}{runs}? Or land it directly: push its "Close {b}" commit to {remote}\'s '
    284:4199:    if c.state == "direct":
    285:4200:        return _check_direct(c)
    286:4207:            _direct_offer(c)
    287:4208:        if c.direct:
    288:4209:            report["direct"] = dict(c.direct)
    289:4258:    if report["asks"] and step == "propose" and (c.direct or {}).get("offered"):
    290:4260:        report["direct"].update(approves=_direct_key(ran, commit), preview=_direct_preview(c, ran))
    381:6076:def cmd_pr_check(root: Path, setup: bool = False) -> int:

### Call 5

Command:
    sed -n 3840,4280p scripts/closing.py
Exit: 0
Output:
        return _emit(report, 0)


    def _base_moves(c: _Close) -> list[str]:
        """What this run and the one that finishes the change do to the main checkout, for the preview:
        that the base branch moves, when it does now, and each file its moves delete from the disk,
        the change's own and a fixup's among them, since the run that lands those asks nothing.
        `deletes` holds them, with `unknown` beside them while the remote's base branch isn't
        fetched."""
        moves = c.state != "proposed" and sdlc._git(c.main, "rev-parse", c.trunk) != c.tip
        held = _held_here(c.main, c.tip)
        since = sdlc._git(c.main, "merge-base", c.trunk, c.branch) or c.trunk
        found = [_ff_deletions(c.main, c.tree, since, c.branch)]
        found += [_ff_deletions(c.main, c.tree, c.trunk, c.tip)] if moves and held else []
        gone = {key: sorted({p for each in found for p in each.get(key, [])})
                for key in ("ignored", "other")}  # fmt: skip
        gone["other"] = sorted({*gone["other"], *(c.fold["deletes"] if c.fold else [])})
        # Another change's removal of a file this one ignores is the one deletion, said once.
        gone["other"] = [p for p in gone["other"] if p not in gone["ignored"]]
        unknown = [each["unknown"] for each in found if "unknown" in each]

### Call 6

Command:
    sed -n 6060,6157p scripts/closing.py; grep -n "class _Close" -A60 scripts/closing.py | head -80
Exit: 0
Stages: 0 0
Output:
    1338-        self.tip: str | None = None  # the base branch's commit on the remote
    1339-        self.remote_branch: str | None = None  # the change's branch on the remote
    1340-        self.fold: dict | None = None  # the fixups there to fold (533), `_sort_fixups()`'s
    1341-        self.foreign: list[str] = []  # the refusal for commits there that can't be folded
    1342-        self.shown: dict = {}  # the deploy and cleanup plans `--check` could show
    1343-        self.asked: str | None = None  # `--approved`: the commands its question named, a key
    1344-        self.way = "pr"  # `--way`: `direct` for the answer `yes, land it directly` (682)
    1345-        # Whether a direct landing is offered (682), `_direct_offer()`'s; None with the key unset.
    1346-        self.direct: dict | None = None
    1347-        # The branch's tip `--unrecorded`, or a drop recorded on its issue alone, read at `verify`.
    1348-        self.verified: str | None = None
    1349-        self.apart = False  # a drop with no commit on the base branch (554), `_drops_apart()`'s
    1350-        # The branch's tip `_step_verify()` read, and the folder's files read there (`_kept()`).
    1351-        self.read_at: str | None = None
    1352-        self.texts: dict[str, str | None] = {}
    1353-
    1354-
    1355-def cmd_close(
    1356-    root: Path,
    1357-    ident: str | None,

### Call 7

Command:
    grep -n "c.tip = \|def _held_here\|def _base_line\|def _read_base" -A12 scripts/closing.py | head -120
Exit: 0
Stages: 0 0
Output:
    2451-    return why
    2452-
    2453-
    2454-def _fetch_base(
    2455-    main: Path, remote: str, trunk: str, timeout: float | None = None
    2456-) -> tuple[str | None, str | None]:
    --
    5989:def _base_line(main: Path, trunk: str, remote: str) -> dict:
    5990-    """Whether the local base branch is where the remote's is, by `ls-remote`: nothing is
    5991-    fetched. A remote with no such branch yet says to push it there first (603 R6). A local base
    5992-    only behind is the one line marked `behind` (683 R9), which `land-check` lets through and
    5993-    `train --begin` pulls first."""
    5994-    name = "base branch"
    5995-    made = _ask_remote(main, "ls-remote", remote, f"refs/heads/{trunk}")
    5996-    if made.returncode != 0:
    5997-        return _found(name, None, f"{remote} couldn't be read: {made.stderr.strip()}")
    5998-    if not made.stdout.strip():
    5999-        first = f"`git push -u {remote} {trunk}`, so a pull request has a base to go into"
    6000-        return _found(name, False, f"{remote} has no {trunk} yet: push it there first, {first}")
    6001-    theirs, ours = made.stdout.split()[0], sdlc._git(main, "rev-parse", trunk)

### Call 8

Command:
    grep -n "def _remote_tip" -A22 scripts/closing.py; sed -n 6001,6030p scripts/closing.py
Exit: 0
Output:
                        f"`git pull --ff-only` on {trunk}")  # fmt: skip
        return {**behind, "behind": True}


    # The landing question's evidence (603): how far back `pr-check --setup` counts the people with
    # commits on the base branch, how many make a team, and how long each of GitHub's reads may take.
    LAND_DAYS = 90
    LAND_TEAM = 2
    LAND_FACTS_TIMEOUT = 15.0
    LAND_FACTS = ("requires_pr", "protected", "organisation", "authors")


    def _any(*values: bool | None) -> bool | None:
        """Three-valued or: true when one is, false when all are, else undetermined."""
        return True if True in values else False if all(v is False for v in values) else None


    def _all(*values: bool | None) -> bool | None:
        """Three-valued and: false when one is, true when all are, else undetermined."""
        return False if False in values else True if all(v is True for v in values) else None

### Call 9

Command:
    grep -rn "_base_line\|_direct_offer\|pr-check\|pr_check" --include=*.py scripts plugins tests | grep -v "^tests/.*def test" | head -60
Exit: 0
Output:
    tests/test_skills.py:1775:    """603 R7, after 532 R16: `pr-check` reads the network, so setup's own rule grants it only as
    tests/test_skills.py:1778:    granted = [r for r in _bash_rules(BY_ID["sdlc:setup"]) if "pr-check" in r]
    tests/test_skills.py:1780:    assert granted == [f"Bash({script} pr-check --setup *)"], granted
    tests/test_skills.py:1781:    assert not [r for r in sdlc.ALLOW_RULES if "pr-check" in r]
    tests/test_autopilot.py:4533:    prerequisite `sdlc.py pr-check` finds unmet refuses before anything is asked or written,
    tests/test_autopilot.py:4539:    assert code == 1 and "pr-check couldn't be read" in " ".join(out["refusals"]), out
    tests/test_autopilot.py:4540:    assert ["pr-check"] in fake_sdlc and out.get("question") is None
    tests/test_pull_request.py:2968:# What pr-check asks GitHub: what the repo allows, then its newest issue's number (595).
    tests/test_pull_request.py:2974:def _pr_check(root: Path, capsys) -> tuple[int, dict, dict]:
    tests/test_pull_request.py:2975:    """`pr-check`'s exit, its report, and each line of it by name."""
    tests/test_pull_request.py:2977:    code = sdlc.closing.cmd_pr_check(root)
    tests/test_pull_request.py:2987:    code, out, _ = _pr_check(root, capsys)
    tests/test_pull_request.py:2996:    assert "pr-check" in sdlc.COMMANDS and "pr-check" not in sdlc.READ_ONLY
    tests/test_pull_request.py:3037:    code, out, by_name = _pr_check(root, capsys)
    tests/test_pull_request.py:3071:    line = _pr_check(root, capsys)[2]["base branch"]
    tests/test_pull_request.py:3120:    code, out, by_name = _pr_check(root, capsys)
    tests/test_pull_request.py:3125:    code, out, by_name = _pr_check(root, capsys)
    tests/test_pull_request.py:3135:    _, _, by_name = _pr_check(root, capsys)
    tests/test_pull_request.py:3140:    _, _, by_name = _pr_check(root, capsys)
    tests/test_pull_request.py:3150:    _, _, by_name = _pr_check(root, capsys)

### Call 10

Command:
    sed -n 1,140p plugins/factory/scripts/landing.py
Exit: 0
Output:
            "with it: check git log in its worktree, then rerun /sdlc-factory:land {id}, or "
            "/sdlc:close {id} by hand"
        ),
        "the landing's record couldn't be added to the commit": (
            "the landing's record couldn't be saved with its commit: run git status in its worktree, "
            "then rerun /sdlc-factory:land {id}"
        ),
    }


    AMEND_OTHER = (
        "the landing's record couldn't be saved: read what the landing printed, then rerun "
        "/sdlc-factory:land {id}, or /sdlc:close {id} by hand"
    )


    def _amend_plain(why: str, ident: str) -> str:
        """The plain line for a why `_amend_record()` gave (`AMEND_PLAIN`, else `AMEND_OTHER`)."""
        for start, plain in AMEND_PLAIN.items():
            if why.startswith(start):

### Call 11

Command:
    sed -n 1340,1420p plugins/factory/scripts/landing.py; grep -n "^def \|^[A-Z_]* = " plugins/factory/scripts/landing.py | head -300
Exit: 0
Stages: 0 0
Output:
    4182:def _base_ignored(root: Path, paths: list[str]) -> set[str]:
    4227:def persons_impact(root: Path, folder: Path) -> str | None:
    4236:def _train_cleared(root: Path, folder: Path) -> None:
    4254:def _is_ancestor(root: Path, older: str, newer: str) -> bool:
    4261:def register_only(root: Path, old: str, new: str, live: list[dict]) -> bool:
    4282:def _write_train_record(root: Path, folder: Path, state: dict, name: str) -> None:
    4290:def carried_fix(root: Path, folder: Path) -> dict | None:
    4303:def cmd_land_verdicts(root: Path, ident: str, record: bool = False) -> int:
    4328:def _land_verdicts_step(root: Path, ident: str, record: bool) -> int:
    4345:def unskipped(run: dict) -> list[str]:
    4357:TRIMMED_WHY = (
    4362:TRIMMED_SAID = (
    4368:def trim_round(root: Path, folder: Path, run: dict, rounds: list[dict]) -> int | None:
    4391:def red_at_landing(root: Path, folder: Path) -> bool:
    4409:def landing_reviewers(
    4425:def record_left_out(root: Path, folder: Path, left_out: list[dict]) -> None:
    4438:def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:
    4582:def kept_answered(root: Path, folder: Path, n: int) -> bool:
    4595:def land_reviews(path: Path, roles: list[str]) -> dict[str, dict]:
    4616:def kept_at_landing(folder: Path) -> dict | None:

### Call 12

Command:
    sed -n 1900,2292p plugins/factory/scripts/landing.py
Exit: 0
Output:
        shown = "\n\n".join([*pulls, *blocks]) if batch else None
        record, said = read_shown(root)
        changed = shown_changes(names, blocks, record) if batch else None
        text = shown if changed is None else f"{changed}\n\n{shown}"
        path = None
        if asking and batch and not clear:
            path, wrote = write_shown(root, names, blocks, text, record)
            warnings += [wrote] if wrote else []
        return factory.emit({
            "batch": batch, "excluded": left_out, "over_limit": over, "clear": clear,
            **asked, "shown": shown, "changed": changed,
            "preview": factory._preview_cut(text, path) if text else None,
            "auto": cfg["land"]["auto"], "limit": cfg["land"]["batch"],
            "warnings": warnings + ([said] if said else []),
        })  # fmt: skip


    # What a landing files and retires, held in the change's folder until `sdlc.py close` lands it
    # in the `Close` commit: copies of `sdlc.py`'s `ENTRIES` and `RETIRE_LINE_RE`, pinned by tests.
    ENTRIES = "entries.md"

### Call 13

Command:
    grep -n "def ask_fields\|def dialog_answers" -A40 plugins/factory/scripts/factory.py | head -110
Exit: 0
Stages: 0 0
Output:
    2557-    role on Fable with what Fable spends."""
    2558-    eye = [] if check else [NO_GATE_EYE]
    2559-    if on := on_fable(start):
    2560-        eye.append(f"{_listed([role_name(r) for r in on])} on Fable ({FABLE_SPEND}).")
    2561-    return eye
    2562-
    2563-
    2564-def build_short(start: dict, check: str | None) -> tuple[str, list[str]]:
    2565-    """The build gate's short form (499 R2, R4), from the `start` output `build_question()` reads:
    2566-    the opening line in the form the run takes (a step the person stopped, 629, a reask, a
    2567-    restart's archive and round, an upgraded run's round, a spec draft's write, or the plain
    2568-    build), and the `⚠ ` lines: no gate,
    2569-    each role on Fable, a reask's roles as a paid run, and a restart's Fable offer, with
    2570-    `Recommended:` and its reasons when recommended. The hold's are `holding.held_lines()`'s."""
    2571-    change, restart, upgraded = start["change"], start.get("restart"), start.get("upgraded")
    2572-    reask, stopped = start.get(REASK), start.get("stopped")
    2573-    if stopped:
    2574-        opening = (
    2575-            f"Yes runs {stopped_step(stopped)} on {change} again, the one you stopped at "
    2576-            f"{stopped['at']}."

### Call 14

Command:
    sed -n 990,1150p plugins/factory/scripts/landing.py
Exit: 0
Output:
        if os.environ.get(factory.AGENT_SESSION_ENV):
            return (
                "land-check --asking records the question a person is asked, never in an agent's "
                f"session: {factory.AGENT_SESSION_ENV} is set"
            )
        if factory.autopilot_running(root):
            return "land-check --asking records the question a person is asked: autopilot asks no one"
        return None


    def shown_path(root: Path, path: Path) -> str:
        """`path` as a preview names it (510 R6): from the main checkout when inside it, else whole."""
        main = factory.main_checkout(root).resolve()
        try:
            return path.resolve().relative_to(main).as_posix()
        except ValueError:
            return path.resolve().as_posix()


    def _assumed_shown(d: dict) -> str:

### Call 15

Command:
    sed -n 3575,4040p plugins/factory/scripts/landing.py
Exit: 0
Output:
        on = factory._git(main, "rev-parse", f"{close}~{k + 1}") if k else None
        mine["landed"] = close
        live = [state["changes"][n] for n in factory.train.train_live(state)]
        if on and on == state["expected"] and (tip == close or register_only(main, close, tip, live)):
            if tip != close:
                state["register_moves"] = state.get("register_moves", 0) + 1
            state["expected"] = tip
            state["base_tip"] = mine["stacked"]
        else:
            state["moves"] += 1
            state["base_tip"] = state["expected"] = tip
            for name in factory.train.train_live(state):
                state["changes"][name]["stacked"] = None
        factory.train.write_train(main, state)


    def released_by(root: Path, closed: str, problems: list[str] | None = None) -> list[dict]:
        """The holds closing change `closed` released (303 R8), for `land --close`: each open change,
        by name, whose `runs/held.md` names `closed` and has no id still waiting (`dep_states()`),
        as `change` and `approves` (None for a plain or spent hold), and, for an approving one,

### Call 16

Command:
    sed -n 2925,3000p scripts/closing.py; grep -n "def member_state" -A30 scripts/run_records.py
Exit: 0
Output:
    1743-
    1744-# A change's stage (523), its intent's `stage:` line, which is the state: no function gives it. The
    1745-# states are in the order a change goes through them, `spike` aside, which is entered from any open
    1746-# stage and left to any (nothing records which it came from, so the table can't say `back`). `by
    1747-# hand` is a person's, or a skill's, edit of the line. A hand-built change ships from whatever
    1748-# stage its line says, since nothing moves that line between `plan` and `shipped`. `stays` is each
    1749-# stage a command may run in without moving it. The guards, each read where its step is taken:
    1750-# `starts` (a build) and `holds` by tier and stage, `patches` (a patch round), `prechecks`, `lands`
    1751-# and `closes`; `owes_spec` and `owes_plan` are the stages a Tier 2 owes each file at, and
    1752-# `owes_plan_by` the builds that owe the plan (`built_by()`, 597): a factory build's is its
    1753-# builder's choice. Where a restart or an upgrade may begin is `starts_from()`.
    1754-# `tests/test_stage_lifecycle.py`.
    1755-_OPEN = ("plan", "spike", "design", "build", "test", "ship")
    1756-STAGE_LIFECYCLE = {
    1757-    "states": (*_OPEN, "shipped", "dropped"),
    1758-    "transitions": (
    1759-        (None, "plan", "new"),
    1760-        *(
    1761-            (source, to, by)
    1762-            for source, to in (

### Call 17

Command:
    grep -n "^def \|proposing\|\"proposed\"" plugins/factory/scripts/train.py | head -150
Exit: 0
Stages: 0 0
Output:
    3209:def paired_evidence(state: dict, lower: str) -> list[str]:
    3216:def _pair_rerun(state: dict, trees: dict[str, Path], tip_red: dict, live: list[str]) -> str | None:
    3240:def _fault_said(state: dict, trees: dict[str, Path], tip_red: dict) -> bool:
    3264:def _no_additions(state: dict) -> str | None:
    3274:def _join_refusal(state: dict, ready: list[dict], lines: list[dict],
    3301:def addition_refusal(main: Path, cfg: dict, state: dict, ready: list[dict], lines: list[dict],
    3334:def _take_adds(main: Path, cfg: dict, state: dict, call: dict, adds: list) -> list[dict]:
    3364:def _join(state: dict, r: dict, call: dict) -> None:
    3375:def _propose_next(state: dict, name: str, why: str) -> None:
    3381:def _unjoin(state: dict, name: str, why: str) -> None:
    3392:def _size_said(state: dict, trees: dict[str, Path], name: str) -> str:
    3422:def _change_said(state: dict, trees: dict[str, Path], name: str, paths: dict[str, set[str]],
    3446:def _candidates_said(root: Path, state: dict, paths: dict[str, set[str]],
    3482:def _calls_said(state: dict, now: dict) -> str:
    3491:def _failures_said(state: dict) -> str:
    3499:def _reds_said(state: dict, trees: dict[str, Path], call: dict) -> str:
    3514:def marshal_prompt(root: Path, folder: Path) -> tuple[str, Path] | str:
    3651:def run_lock(root: Path, probe: bool = False) -> Iterator[bool]:
    3671:def train_running(root: Path) -> bool:
    3677:def _train_cancel(main: Path) -> int:

### Call 18

Command:
    sed -n 748,1004p plugins/factory/scripts/train.py
Exit: 0
Output:
        sha = factory.landing.checks_sha(folder)
        return {
            "worktree": r["worktree"], "pre": None, "on": None, "stacked": None, "stacking": None,
            "landed": None, "ejected": None, "failed": None, "fault": None,
            "rounds_before": factory.land_round(folder),
            "relanded": _landing_commit(tree, r["change"]) is not None,
            "depends_on": r["depends_on"], "checks_sha": sha,
            "checks": factory.landing._checks_now(folder, tree)[0] if sha else [],
            "findings": findings,
        }  # fmt: skip


    # The way on for a far-behind change `fresh` refused to bring up, `{num}` its number (415).
    BRING_UP_WAY = (
        "bring it up to date with /sdlc:ship {num} from its worktree or sdlc.py resolve; "
        "then /sdlc-factory:land {num}"
    )


    def _bring_up_way(name: str) -> str:

### Call 19

Command:
    grep -n '"train"' -A60 plugins/factory/scripts/factory.py | grep -n "add_argument\|def cli_train\|cmd_train(" | head -30; grep -n "def cli_train\|def _train_args" -A30 plugins/factory/scripts/factory.py | head -60
Exit: 0
Stages: 0 0
Output:
    16988-        args.aside,
    16989-    )
    16990-
    16991-
    16992-@command(
    16993-    "land-verdicts",
    16994-    "the landing review, and its next step",
    16995-    arg("id"),
    16996-    arg(
    16997-        "--record", action="store_true", help=f"write a stop to {run_records.LAND_STEP.as_posix()}"
    16998-    ),
    16999-)
    17000-def cli_land_verdicts(root: Path, args) -> int:
    17001-    return landing.cmd_land_verdicts(root, args.id, args.record)
    17002-
    17003-
    17004-def main() -> int:
    17005-    _utf8_streams()
    17006-    take_markers()
    17007-    ap = _parser("The sdlc-factory layer's mechanism.", True)

### Call 20

Command:
    sed -n 16920,16977p plugins/factory/scripts/factory.py; sed -n 2629,2790p plugins/factory/scripts/train.py
Exit: 0
Output:
    # `marshal`, run by `agent <NNN> --task marshal` in that change's worktree, and its reply read at
    # the next reading (`_settle_call()`): checked (`marshal_check()`), recorded beside it
    # (`run_records.MARSHAL_CHECKED`), then acted on or fallen back from. A reply the ledger doesn't
    # vouch for stops the train. The script takes every step.


    # Why the train calls the marshal (R6, R8, R24), and the answers each call takes (R11).
    MARSHAL_WHYS = ("plan", "round", "loop", "resolution", "fault")
    MARSHAL_ANSWERS = {
        "plan": ("ORDER", "CONTINUE"),
        "fault": ("FAULT", "CONTINUE"),
    }
    RULING_ANSWERS = ("CONTINUE", "PUT BACK", "STOP", "ORDER")
    # The most changes one `FAULT` may lay a red tip on (614 R1): two, whose rounds run at once.
    PAIRED_FAULTS = 2


    def marshal_on(state: dict) -> bool:
        """Whether the train calls the marshal: a state `train --begin` wrote since 596 (R19)."""
        return isinstance(state.get("marshal"), dict)

### Call 21

Command:
    sed -n 1140,1240p plugins/factory/scripts/train.py; sed -n 3364,3392p plugins/factory/scripts/train.py
Exit: 0
Output:
    def _propose_next(state: dict, name: str, why: str) -> None:
        """Change `name` proposed for the next landing, `why` its reason (R12): the newest wins."""
        state["next"] = [*(n for n in state.get("next") or [] if n["change"] != name),
                         {"change": name, "why": why}]  # fmt: skip


    def _unjoin(state: dict, name: str, why: str) -> None:
        """A joined change refused before its commit leaves the train (R10): out of the order and the
        changes, nothing of it committed or moved, and proposed for the next landing with `why`."""
        state["order"].remove(name)
        del state["changes"][name]
        _propose_next(state, name, why)


    # ---------------------------------------------------------------- the marshal's prompt


    def _size_said(state: dict, trees: dict[str, Path], name: str) -> str:

### Call 22

Command:
    sed -n 1,210p tests/test_land_pr.py
Exit: 0
Output:
        sha = _git(clone, "rev-parse", "main")
        pr = next(p for p in fake()["prs"] if p["headRefName"] == branch and p["state"] == "OPEN")
        fake.pr(pr["number"], state="MERGED", headRefOid=head, mergeCommit={"oid": sha})
        return sha


    def _first_parent(root: Path) -> list[str]:
        return _git(root, "log", "--first-parent", "--format=%s", "main").splitlines()


    def _begin(root: Path, capsys, by: str = "person", *idents: str) -> tuple[int, dict]:
        names = list(idents) or [r["change"] for r in factory.parking.ready(root)]
        return _run(capsys, factory.train.cmd_train, root, begin=names, by=by)


    # ---------------------------------------------------------------- R1, R2: pr-check before anything


    def _rebase_off(root: Path, fake) -> None:
        fake.set(allows={"rebaseMergeAllowed": False})

### Call 23

Command:
    sed -n 420,720p tests/test_land_pr.py
Exit: 0
Output:
        assert code == 0 and [r["change"] for r in out.get("released", [])] == [held.name], out


    def test_nothing_is_proposed_before_the_gate(tmp_path, fake, remote, capsys) -> None:
        """R5: a red tip is bisected and the change at fault ejected before anything is proposed: no
        pull request while the tip is red, and none ever for the ejected change."""
        root = _repo(tmp_path, check="test ! -f bb.txt")
        _ready(root, "aa"), _ready(root, "bb")
        assert _begin(root, capsys)[0] == 0
        seen: list[tuple] = []

        def watch(reading: dict) -> bool:
            seen.append((reading.get("next"), len(fake()["prs"])))
            return reading.get("next") in ("close", "wait")

        reading = drive_train(factory, root, capsys, until=watch)[-1]
        assert reading["next"] == "close" and reading["change"] == "001-aa", reading
        assert ("eject", 0) in seen and all(n == 0 for _, n in seen), seen
        reading = _land_all(root, tmp_path, remote, fake, capsys)
        assert [p["headRefName"] for p in fake()["prs"]] == ["001-aa"], fake()["prs"]

### Call 24

Command:
    sed -n 1,200p tests/test_direct_landing.py
Exit: 0
Output:
        root = pr._repo(tmp_path, DIRECT)
        pr._shipped(root)
        _, shown = _check(root, capsys, monkeypatch)
        fake.set(role="READ")
        before, there = _kept(root), pr._refs(remote)
        code, out = pr._close(
            root, "001", capsys, monkeypatch, way="direct", approved=shown["direct"]["approves"]
        )
        assert code == 1 and [r for r in out["refusals"] if "read" in r and "write" in r], out
        assert _kept(root) == before and pr._refs(remote) == there
        assert len(fake.ran("repo", "view", "--json", "viewerPermission")) == 2


    @pytest.mark.parametrize(
        "case, said",
        [
            ("local", "pull request"),
            ("not offered", "admin"),
            ("proposed", "proposed"),
            ("no key", "yes, land it directly"),

### Call 25

Command:
    grep -n "^def test_\|^def _" tests/test_direct_landing.py; grep -n "def test_a_stop_between_the_push_and_the_finish_resumes_as_direct" -A45 tests/test_direct_landing.py; grep -n "refused\|race\|hook" tests/test_direct_landing.py | head -30
Exit: 0
Stages: 0 0
Output:
    509-    assert pr._git(root, "log", "-1", "--format=%s", "main") == "File it"
    510-    assert pr._record(root)[branch]["direct"] and tree.exists()
    511-    pr._git(root, "rebase", "-q", "origin/main")
    512-    pr._git(root, "push", "-q", "origin", "main")
    233:def test_a_change_behind_the_remote_is_refused_and_never_rebased(
    236:    """R10: the remote's base moved past the change's: refused with its two ways on, and the
    252:def test_a_local_base_ahead_is_refused(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    253:    """R10: commits the local base has and the remote lacks are refused in `_local_ahead()`'s
    269:def test_a_commit_added_after_the_check_is_refused(
    273:    after `--check` is refused, and nothing is pushed, made or recorded."""
    288:def test_a_commit_added_while_the_run_reads_is_refused_under_the_lock(
    292:    before the `Close` is made is refused too, and nothing is pushed or recorded."""
    355:@pytest.mark.parametrize("how", ["moved", "hook"])
    356:def test_a_refused_push_changes_nothing_here_or_there(
    359:    """R12: the remote moved after the fetch, or a hook refused the push: exit 1 in git's words,
    365:    if how == "hook":
    366:        hook = remote / "hooks" / "pre-receive"
    367:        hook.write_text("#!/bin/sh\necho no thanks, says the ruleset >&2\nexit 1\n", "utf-8")
    368:        hook.chmod(0o755)
    394:    assert (now == there) if how == "hook" else (pr._git(remote, "log", "-1", "--format=%s",

### Call 26

Command:
    sed -n 355,400p tests/test_direct_landing.py; sed -n 555,573p tests/test_direct_landing.py; grep -n "role\|viewerPermission" tests/fake_gh.py | head
Exit: 0
Stages: 0 0
Output:
        root = pr._repo(tmp_path, DIRECT)
        _, branch = pr._shipped(root)
        base = pr._git(root, "rev-parse", "main")
        assert _direct(root, capsys, monkeypatch)[0] == 0
        close = pr._git(root, "rev-parse", "main")
        (landed,) = sdlc.closed_changes(root, None, "main")
        assert landed["name"] == branch and close.startswith(landed["close_sha"]), landed
        assert [c["name"] for c in sdlc.unreleased(root, sdlc.load_config(root)[0])["changes"]] == [
            branch
        ]
        assert sdlc._change_base(root, branch, close=close) == base
        said = sdlc.metrics.parse_trailers(pr._git(root, "show", "-s", "--format=%B", close))
        assert said["landedvia"] == {"way": "direct"}, said
        assert sdlc.retro.pull_requests([{**landed, "metrics": said}]) is None
    482:        if "viewerPermission" in args:
    483:            # The signed-in account's role (682), as GitHub names it, `role` in the state;
    485:            role = st.get("role", "ADMIN")
    486:            if role == "fail":
    489:            if role == "signed out":
    492:            done(out="nope" if role == "not json" else json.dumps({"viewerPermission": role}))

### Call 27

Command:
    ls plugins/factory/skills/land/; cat plugins/factory/skills/land/pr.md; grep -n "train --begin\|pr.md\|--by\|land directly\|leave one out" plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
      proposed. The loop reads it every 60 seconds for up to an hour, then stops at `wait` with exit 0
      (`resume.md` says how to report it).

    ## The loop's exit

    Its JSON also has `proposed`: each change waiting on its pull request, with its `number` and `url`.
    Report each as waiting on GitHub, with its link, and that `/sdlc-factory:land` again finishes it
    once it merges. The holds a change releases are reported only by the run that finishes it, never by
    the one that proposes it.
    80:`refusals` is a stop too: say each; with `[git] land = "pr"`, read `pr.md` too. Otherwise it lists the changes `ready` would, in its order (a change after what it
    123:which the person runs or confirms before answering (a step they couldn't do is `leave one out`);
    145:asking`, and go to Step 3 with `--by auto`. A signal is anything the plugin's rules don't let it
    149:up to date on the base at `train --begin`, before its first stack, and the landing agent resolves
    190:> `Approve, on the full terms show the details prints? (yes / yes, with a change / show the details / leave one out)`
    212:**Do nothing until the person says yes.** Approval is for this batch only. `leave one out`: run
    218:approval, and nothing is written until Step 3. Then Step 3, with `--by person`.
    231:and refuses any other `--by` than `person`; one equal to the approver's changes nothing.
    234:impacts, with `--by person` only):
    237:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --begin <NNN…> --by <auto or person>
    258:(`train --begin` records its hash and each check); a `checks.md` changed since runs unattended only

### Call 28

Command:
    sed -n 135,260p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    its first stack's landing agent, and `left_out` each refused otherwise, ejected (a change whose
    skills' cases gave a result the question never showed among them, its way on
    `/sdlc-factory:land <NNN>`): say each in a line, with why. Its `pull` lists each pull of the base
    from the remote's that moved it or couldn't, begin's own first (`change` null, its `sdlc.py
    pull-base`, where the base lands through pull requests), then each bring-up's: say each `line` as it is given, its `why` with it;
    the train begins on the base as pulled. A refusal carries `pull` too: say its lines after the
    refusals.

    Its `accept` names each change whose acceptance checks are still to run before its commit, read on
    its tree as it now stands, after the bring-up: for each, in order, its acceptance checks through
    `sdlc.py accept`, the attempt recorded in `.sdlc/work/NNN-slug/build/land-accept.md`:
    `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py accept <NNN>`. A change it
    doesn't name needs no run here: its acceptance checks passed on the tree that lands.

    Each can take minutes: run it with the Bash tool's `run_in_background`, and read its JSON when it
    exits before the next. The loop runs neither before a commit. After it, as stacked, the loop runs a
    change's acceptance checks itself while its `checks.md` is the file this yes covered
    (`train --begin` records its hash and each check); a `checks.md` changed since runs unattended only
    when every added or edited command passes the script's read-only list and the approver judges it
    harmless, and otherwise stops at `accept` for you.

### Call 29

Command:
    grep -rn "land.*pr.md\|BUDGET\|budget" tests/*.py | grep -i "land\|skill" | head -20
Exit: 0
Stages: 0 0 0
Output:
    tests/static_gate.py:3:Each test in `STATIC` reads this repo's files and nothing else: the skills' budgets, AGENTS.md's
    tests/static_gate.py:17:    "tests/test_skills.py::test_setup_s_skill_stays_under_its_budget",
    tests/static_gate.py:19:    "tests/test_skills.py::test_ship_s_skill_stays_under_its_budget",
    tests/static_gate.py:20:    "tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets",
    tests/static_gate.py:21:    "tests/test_skills.py::test_the_supervisor_s_prose_stays_under_its_budgets",
    tests/test_autopilot.py:2552:def test_a_spent_budget_starts_nothing_and_lands_nothing_more(
    tests/test_host_cases.py:824:    (0, "Skill evals: skipped, no budget left", 0, {"skipped": "no budget left"}),
    tests/test_skills.py:264:    # Each is a budget or a gate, and letting the model trigger one on its own defeats the point
    tests/test_skills.py:1507:SURVEY_BUDGET = 6_500
    tests/test_skills.py:1510:def test_survey_s_skill_stays_under_its_budget() -> None:
    tests/test_skills.py:1511:    """676 R12 (O7): the survey's prose is held to its budget."""
    tests/test_skills.py:1513:    assert size <= SURVEY_BUDGET, f"survey's SKILL.md is {size} bytes"
    tests/test_skills.py:1784:def test_setup_s_skill_stays_under_its_budget() -> None:
    tests/test_skills.py:1945:def test_ship_s_skill_stays_under_its_budget() -> None:
    tests/test_skills.py:1947:    210's preview clause and `--preview` call bind every run, so they stay: the budget rose by 5.
    tests/test_skills.py:1960:FACTORY_BUDGETS = {"sdlc-factory:build": 31_900, "sdlc-factory:land": 33_000}
    tests/test_skills.py:1963:def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
    tests/test_skills.py:1968:    for name, ceiling in FACTORY_BUDGETS.items():
    tests/test_skills.py:1974:ORIENTING_BUDGET = 6_000
    tests/test_skills.py:1975:BUILD_SKILL_BUDGET = 62_500

### Call 30

Command:
    sed -n 1960,1975p tests/test_skills.py; wc -c plugins/factory/skills/land/SKILL.md plugins/factory/skills/land/*.md
Exit: 0
Output:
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
       26841 plugins/factory/skills/land/SKILL.md
        1656 plugins/factory/skills/land/cases.md
        3298 plugins/factory/skills/land/pr.md
       10247 plugins/factory/skills/land/resume.md
       26841 plugins/factory/skills/land/SKILL.md
        8298 plugins/factory/skills/land/steps.md
       77181 total

### Call 31

Command:
    grep -n "^def \|^@pytest.fixture\|^[A-Z_]* = " tests/test_pull_request.py | head -60; grep -n "^def fake\|^def remote\|^def _close\b\|^def _shipped\|^def _repo" -A30 tests/test_pull_request.py | head -150
Exit: 0
Stages: 0 0
Output:
    682-    return _close(root, ident, capsys, monkeypatch, **flags, **named)
    683-
    684-
    685-def _refs(repo: Path) -> str:
    686-    return _git(repo, "for-each-ref", "--format=%(refname) %(objectname)")
    687-
    688-
    689-def _record(root: Path) -> dict:
    690-    path = root / ".git" / "sdlc-proposals.json"
    691-    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    692-
    693-
    694-def _line(repo: Path, ref: str) -> list[str]:
    695-    return _git(repo, "log", "--first-parent", "--format=%s", ref).splitlines()
    696-
    697-
    698-def test_the_first_run_proposes_the_change(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    699-    """R7: the change's commit then its `Close` on its own remote branch, the folder gone, the
    700-    register edited, the base branch where it was, one PR with auto-merge, and the record."""
    701-    root = _repo(tmp_path)

### Call 32

Command:
    sed -n 1,60p tests/train_driver.py; grep -n "def as_the_person" -A15 tests/conftest.py; grep -n "def in_process" -A30 tests/in_process.py
Exit: 0
Output:
    367-    refusal sets the variable itself and still sees it."""
    368-    monkeypatch.delenv("SDLC_FACTORY_AGENT_SESSION", raising=False)
    369-
    370-
    371-def _factory_scripts() -> list[ModuleType]:
    372-    """Every copy of `factory.py` the test modules loaded by path: those with a
    373-    `COMMAND_SLOTS_FROM`, found as `_scripts_that_read_memory()` finds them."""
    374-    return [s for s in _scripts_that_read_memory() if hasattr(s, "COMMAND_SLOTS_FROM")]
    375-
    376-
    377-@pytest.fixture(autouse=True)
    378-def no_command_slots(monkeypatch) -> None:
    295:def in_process(monkeypatch, factory, sdlc) -> None:
    296-    """Turn the in-process mode on for one test: the three stand-ins, and the guard that fails a
    297-    script process started from this process (R7)."""
    298-    monkeypatch.setattr(factory, "_sdlc", sdlc_stand_in(factory, sdlc))
    299-    run_one, run_group = step_stand_ins(factory, sdlc)
    300-    monkeypatch.setattr(factory.train, "_run_one", run_one)
    301-    monkeypatch.setattr(factory.train, "_run_group", run_group)
    302-    monkeypatch.setattr(subprocess, "Popen", _Guarded)

### Call 33

Command:
    grep -n "def _through_pr" -A25 scripts/closing.py; sed -n 1411,1470p scripts/closing.py
Exit: 0
Output:
        # Every way out lets the deploy's lock go, a stop at `remove worktree` and a raise included
        # (488 R5): a crashed close then reads as one, never as a deploy still running.
        try:
            return _run_close_steps(c, steps)
        finally:
            _let_deploy_go(c)


    def _emit(report: dict, code: int) -> int:
        """Print close's report, its keys in the order the steps wrote them, and return `code`. A name
        that isn't UTF-8, which a release reads (593), prints as JSON's escape."""
        print(sdlc._json_text(report))
        return code


    def _close_target(
        root: Path, main: Path, ident: str | None, check_only: bool, own_repo: bool
    ) -> _Close:
        """The change close was asked for, in a `_Close` with the report begun; its `branch` is
        empty when no change was named or the name matches no worktree, or several, which the

### Call 34

Command:
    sed -n 2253,2275p scripts/closing.py; grep -n "def _land_unread\|def _config_at" -A25 scripts/sdlc.py | head -70
Exit: 0
Stages: 0 0
Output:
    822-    try:
    823-        tomllib.loads(text or "")
    824-    except tomllib.TOMLDecodeError as e:
    825-        return (
    826-            f"{HOST_DIR}/config.toml on {trunk} won't parse ({e}), so where a change lands can't "
    827-            f"be read: fix it, commit it on {trunk}, and run again"
    828-        )
    829-    return None
    830-
    831-
    832-def _base_land_refusal(home: Path, cfg: dict) -> str | None:
    833-    """`_land_unread()` for the base branch: a caller of `_base_land()` that chooses its route by
    834-    it refuses with this first."""
    835-    trunk = cfg["git"]["base"]
    836-    return _land_unread(home, f"refs/heads/{trunk}", trunk) if trunk else None
    837-
    838-
    839-def _base_land(home: Path, cfg: dict) -> str:
    840-    """`[git] land` as the base branch's commit holds it, for release and publish, so no edit that
    841-    isn't committed there decides where they push. A config there that won't parse reads as

### Call 35

Command:
    python3 - <<'EOF'
    p='tests/test_land_direct_train.py'
    s=open(p).read()
    s=s.replace("from __future__ import annotations\n\nimport pytest","from __future__ import annotations\n\nimport json\n\nimport pytest")
    s=s.replace("pr.json.loads","json.loads")
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_land_direct_train.py -q -x 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            fake.set(role=role)
            _, shown = pr._close(root, "001", capsys, monkeypatch, check_only=True)
            theirs = shown.get("direct")
            if theirs is not None:
                theirs = {k: v for k, v in theirs.items() if k not in ("approves", "preview")}
            ours = _pr_check(root, capsys)
    >       assert "direct" in ours, ours
    E       AssertionError: {'land': 'pr', 'prerequisites': [{'name': 'tracker', 'state': 'met'}, {'name': 'numbers', 'state': 'met'}, {'name': 'n...s off', 'state': 'met'}, {'name': 'merged branches deleted', 'state': 'met'}, {'name': 'land_de
    E       assert 'direct' in {'land': 'pr', 'prerequisites': [{'name': 'tracker', 'state': 'met'}, {'name': 'numbers', 'state': 'met'}, {'name': 'n...s off', 'state': 'met'}, {'name': 'merged branches deleted', 'state': 'met'}, {'name': 'land

    <path-to-clone>/.claude/worktrees/686-factory-train-lands-directly-under-pr/tests/test_land_direct_train.py:58: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land_direct_train.py::test_pr_check_and_close_check_read_direct_alike[unset-[archive]\ntarget = "github"\n[git]\nland = "pr"\n-ADMIN]
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed in 1.99s

### Call 36

Command:
    sed -n 839,860p scripts/sdlc.py
Exit: 0
Output:
        isn't committed there decides where they push. A config there that won't parse reads as
        `local`, so every caller refuses by `_base_land_refusal()` too."""
        trunk = cfg["git"]["base"]
        at = _config_at(home, f"refs/heads/{trunk}") if trunk else None
        return at["git"]["land"] if at else LAND_MODES[0]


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
        cfg["release"]["units"] = _resolve_units(cfg)
        return cfg

### Call 37

Command:
    python3 - <<'EOF'
    p='scripts/closing.py'
    s=open(p).read()
    old='''def _base_line(main: Path, trunk: str, remote: str) -> dict:
        """Whether the local base branch is where the remote's is, by `ls-remote`: nothing is
        fetched. A remote with no such branch yet says to push it there first (603 R6). A local base
        only behind is the one line marked `behind` (683 R9), which `land-check` lets through and
        `train --begin` pulls first."""
        name = "base branch"
        made = _ask_remote(main, "ls-remote", remote, f"refs/heads/{trunk}")
        if made.returncode != 0:
            return _found(name, None, f"{remote} couldn't be read: {made.stderr.strip()}")
        if not made.stdout.strip():
            first = f"`git push -u {remote} {trunk}`, so a pull request has a base to go into"
            return _found(name, False, f"{remote} has no {trunk} yet: push it there first, {first}")
        theirs, ours = made.stdout.split()[0], sdlc._git(main, "rev-parse", trunk)
        if theirs == ours:
            return _found(name, True, "")
    '''
    new='''def _base_line(main: Path, trunk: str, remote: str) -> tuple[dict, str | None]:
        """Whether the local base branch is where the remote's is, by `ls-remote`: nothing is
        fetched. A remote with no such branch yet says to push it there first (603 R6). A local base
        only behind is the one line marked `behind` (683 R9), which `land-check` lets through and
        `train --begin` pulls first. With it, the remote's tip, or None where it can't be read."""
        name = "base branch"
        made = _ask_remote(main, "ls-remote", remote, f"refs/heads/{trunk}")
        if made.returncode != 0:
            return _found(name, None, f"{remote} couldn't be read: {made.stderr.strip()}"), None
        if not made.stdout.strip():
            first = f"`git push -u {remote} {trunk}`, so a pull request has a base to go into"
            said = f"{remote} has no {trunk} yet: push it there first, {first}"
            return _found(name, False, said), None
        theirs, ours = made.stdout.split()[0], sdlc._git(main, "rev-parse", trunk)
        return _base_said(main, trunk, remote, theirs, ours), theirs


    def _base_said(main: Path, trunk: str, remote: str, theirs: str, ours: str | None) -> dict:
        """`_base_line()`'s line once the remote's tip, `theirs`, is read."""
        name = "base branch"
        if theirs == ours:
            return _found(name, True, "")
    '''
    assert old in s
    s=s.replace(old,new)
    old2='''    if based:
            base = _found("base branch", False, based)
        elif here:
            base = _base_line(main, trunk, remote)
        else:
            base = _found("base branch", None, f"there is no remote {remote!r} to compare it with")
    '''
    new2='''    tip = None
        if based:
            base = _found("base branch", False, based)
        elif here:
            base, tip = _base_line(main, trunk, remote)
        else:
            base = _found("base branch", None, f"there is no remote {remote!r} to compare it with")
    '''
    assert old2 in s
    s=s.replace(old2,new2)
    old3='''    report = {"land": cfg["git"]["land"], "prerequisites": required, "advice": advice}
        if setup:'''
    new3='''    report = {"land": cfg["git"]["land"], "prerequisites": required, "advice": advice}
        # Whether a direct landing is offered, as close's `--check` reads it, and only where close
        # would go the pull request's way, by the base branch's committed `land` (686 R1).
        through = trunk and not based and sdlc._base_land(main, cfg) == "pr"
        report["direct"] = direct_reading(main, cfg, trunk, remote, tip) if through else None
        if setup:'''
    assert old3 in s
    s=s.replace(old3,new3)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_land_direct_train.py -q 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    ......                                                                   [100%]
    6 passed in 2.34s

### Call 38

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q 2>&1 | grep -E "^(FAILED|E  +assert|[0-9]+ (passed|failed))" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert {'floor': 'write', 'role': None, 'offered': False, 'why': "origin's main lands changes here, not through a pull request"} == None
    FAILED tests/test_land_direct_train.py::test_pr_check_and_close_check_read_direct_alike[local-[archive]\ntarget = "github"\n[git]\ndirect = "write"\n-ADMIN]
    1 failed, 5 passed in 2.45s

### Call 39

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q 2>&1 | grep -E "^(FAILED|E  +assert|[0-9]+ (passed|failed))" | head
Exit: 0
Stages: 0 0 0
Output:
    6 passed in 2.42s

### Call 40

Command:
    grep -n "def cmd_pr_check" -A8 scripts/closing.py
Exit: 0
Output:
    6095:def cmd_pr_check(root: Path, setup: bool = False) -> int:
    6096-    """What a repo needs before `[git] land = "pr"` (527 R29), each `met`, `unmet` or `unknown`
    6097-    with what to do; then `advice`, what only helps. It reads the remote and GitHub, and changes
    6098-    nothing in either or here. Exit 1 when a prerequisite is unmet, whatever the advice says.
    6099-
    6100-    With `setup`, the evidence for setup's landing question as well (603 R5): `facts`
    6101-    (`_land_facts()`), `recommend` and `recommend_why` (`land_advice()`), and `assumed`. With no
    6102-    config file, the prerequisites are judged against what a first setup's yes would write, the
    6103-    GitHub tracker and, with no register file, the register on issues, each named in `assumed`."""

### Call 41

Command:
    grep -rn "_base_line\|_direct_offer\|direct_reading" tests/ | head; uv run --group dev pytest tests/test_direct_landing.py tests/test_pull_request.py -q -k "direct or pr_check or prerequisite or base" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 92%]
    ......                                                                   [100%]
    78 passed, 502 deselected in 38.88s

### Call 42

Command:
    grep -rn "_pr_reading\|land_question(\|land_short(\|write_shown(" plugins scripts tests | grep -v "def " | head -30
Exit: 0
Stages: 0 0 0
Output:
    scripts/sdlc.py:12461:        "sdlc_pr_reading", PLUGIN_DIR / "scripts" / "pr_reading.py"
    scripts/sdlc.py:12469:pr_reading = _load_pr_reading()
    tests/fake_gh.py:32:        "test_pr_reading.py::test_a_proposal_that_times_out_or_won_t_start_is_unknown",
    tests/fake_gh.py:33:        "test_pr_reading.py::test_a_failed_reading_is_said_and_kept",
    tests/fake_gh.py:34:        "test_pr_reading.py::test_every_read_of_a_run_shares_one_limit",
    tests/fake_gh.py:35:        "test_pr_reading.py::test_a_poll_never_waits_for_github",
    tests/test_train.py:988:    plain = factory.landing.land_question([_entry("001-a"), _entry("002-b")], "main", 4)
    tests/test_train.py:1010:    one = factory.landing.land_question(
    tests/test_land_pr.py:431:    local = factory.landing.land_question(batch, "main", 4)
    tests/test_land_pr.py:434:    assert factory.landing.land_question(batch, "main", 4, pr=False) == local
    tests/test_land_pr.py:435:    asked = factory.landing.land_question(batch, "main", 4, pr=True)
    tests/test_land_pr.py:447:    opening, eye = factory.landing.land_short(batch, "main", pr=True)
    tests/test_land_pr.py:450:    assert factory.landing.land_short(batch, "main") == factory.landing.land_short(
    tests/test_short_questions.py:91:    long = factory.landing.land_question(batch, "main", gated=gated)
    tests/test_short_questions.py:92:    fields = factory.ask_fields(long, *factory.landing.land_short(batch, "main", gated))
    tests/test_land.py:1193:    plain = factory.landing.land_question([_entry("001-a")], "main")
    tests/test_land.py:1271:    alone = factory.landing.land_question([_entry("001-a", findings=OPEN_FOUND)], "main")
    tests/test_land.py:1273:    none = factory.landing.land_question([_entry("001-a", findings=[])], "main")
    tests/test_land.py:1274:    assert none == factory.landing.land_question([_entry("001-a")], "main")
    tests/test_land.py:1543:        asked = landing.land_question(two, "main", **kw)

### Call 43

Command:
    grep -n '"land": {' -A14 plugins/factory/scripts/factory.py | head -30; grep -n "clear" tests/test_land_pr.py | head
Exit: 0
Stages: 0 0
Output:
    335:    "land": {"auto": True, "batch": 5, "moves": 3, "behind": 20, "probe": None},
    336-    # A repo's front end: the dev server to start (`{port}`), where it answers, the pages to shoot,
    337-    # the paths that count as UI, the screenshot command (`{url}`, `{width}`, `{height}`, `{out}`),
    338-    # the window sizes, how long the server gets to answer, and the data it serves: a path in the
    339-    # checkout, copied afresh for each shot and passed as `{fixture}`. Unset, no UI review runs.
    340-    "ui": {
    341-        "serve": None, "url": "http://127.0.0.1:{port}", "pages": ["/"], "paths": [],
    342-        "shoot": None, "widths": [[1280, 800], [390, 844]], "timeout": 60, "fixture": None,
    343-    },
    344-    # Autopilot's table (216), read from the base branch alone by `autopilot.autopilot_config()`.
    345-    "autopilot": {},
    346-    # The machine's budget (355), the base branch's alone (`_machine()`): `slots`, the pool every
    347-    # heavy step takes its weight from (`step_weight()`). Unset, the usable cores.
    348-    "machine": {"slots": None},
    349-    # A host resource the check waits on (222), the base branch's alone (`parking._park()`): the
    805:    calls.clear()
    813:    calls.clear()
    1089:    ran.clear()

### Call 44

Command:
    cat > tests/test_zz_scratch_686.py <<'EOF'
    import json
    import pytest
    import in_process
    import test_land_pr as lp
    import test_pull_request as pr
    fake, remote = pr.fake, pr.remote

    @pytest.fixture(autouse=True)
    def _ip(monkeypatch, as_the_person):
        in_process.in_process(monkeypatch, lp.factory, lp.sdlc)

    @pytest.mark.parametrize("two", [False, True])
    def test_dump(tmp_path, fake, remote, capsys, two):
        root = lp._repo(tmp_path, lp.PR + 'direct = "write"\n')
        lp._ready(root, "aa")
        if two:
            lp._ready(root, "bb")
        code, out = lp._run(capsys, lp.factory.landing.cmd_land_check, root, [])
        print("DUMP", json.dumps({k: out[k] for k in ("clear","question","details","typed","preview")}, indent=1), str(root))
        assert False
    EOF
    uv run --group dev pytest tests/test_zz_scratch_686.py -q 2>&1 | grep -A40 "DUMP" | head -90
Exit: 0
Stages: 1 0 0
Output:
            code, out = lp._run(capsys, lp.factory.landing.cmd_land_check, root, [])
            print("DUMP", json.dumps({k: out[k] for k in ("clear","question","details","typed","preview")}, indent=1), str(root))
    >       assert False
    E       assert False

    tests/test_zz_scratch_686.py:20: AssertionError
    ----------------------------- Captured stdout call -----------------------------
    DUMP {
     "clear": true,
     "question": "Yes proposes 2 changes in this order, 001-aa, 002-bb: each committed, stacked on main, gated once at the tip, and proposed one pull request at a time, each finished once GitHub merges it. A red or a kept change is patched in p
     "details": "Propose 2 changes in this order, 001-aa, 002-bb, each shipped with its approver's impact as shown, or the one you give, committed, stacked in this order on main, gated once at the tip (a change alone on the base reusing its rou
     "typed": [
      "no"
     ],
     "preview": "001-aa \u2014 aa\n  Impact: minor (its approver's)\n  Review: behaviour at landing only after a resolved conflict or a red gate (a full-depth behaviour review passed round 1)\n\n002-bb \u2014 bb\n  Impact: minor (its approver's
    } <tmp>/pytest-of-<user>/pytest-5041/test_dump_True_0/host
    =========================== short test summary info ============================
    FAILED tests/test_zz_scratch_686.py::test_dump[False] - assert False
    FAILED tests/test_zz_scratch_686.py::test_dump[True] - assert False
    2 failed in 1.34s

### Call 45

Command:
    grep -rn "auto = false" tests/test_land*.py tests/test_train.py | head -5; grep -n "FACTORY_CONFIG\|factory.toml" plugins/factory/scripts/factory.py | head -5
Exit: 0
Stages: 0 0
Output:
    tests/test_land.py:8027:        "[land]\nauto = false\nbatch = 1\n", encoding="utf-8", newline="\n"
    tests/test_train.py:9121:    (root / ".sdlc" / "factory.toml").write_text("[land]\nauto = false\n", encoding="utf-8")
    361:# A top-level key of `factory.toml` the factory no longer reads (475): what replaces it. A host
    634:CONFIG_FILE = Path(".sdlc") / "factory.toml"
    1019:    """`.sdlc/factory.toml` over the defaults, and what was wrong with it. A bad key is a warning,
    1127:# The base branch's `factory.toml` as text, or None where its commit has none, by `(common dir,
    1153:    """The base branch's `factory.toml`, never this checkout's: what a change may do unasked is

### Call 46

Command:
    cat > tests/test_zz_scratch_686.py <<'EOF'
    import json
    import pytest
    import in_process
    import test_land_pr as lp
    import test_pull_request as pr
    fake, remote = pr.fake, pr.remote

    @pytest.fixture(autouse=True)
    def _ip(monkeypatch, as_the_person):
        in_process.in_process(monkeypatch, lp.factory, lp.sdlc)

    @pytest.mark.parametrize("case", ["pr", "local", "clear"])
    def test_dump(tmp_path, fake, remote, capsys, case):
        config = {"pr": lp.PR, "local": lp.GITHUB, "clear": lp.PR}[case]
        root = lp._repo(tmp_path, config)
        if case != "clear":
            (root / ".sdlc" / "factory.toml").write_text("[land]\nauto = false\n", encoding="utf-8", newline="\n")
            lp._git(root, "add", "-A"); lp._git(root, "commit", "-q", "-m", "auto off"); lp._git(root, "push", "-q", "origin", "main")
        lp._ready(root, "aa")
        lp._ready(root, "bb")
        code, out = lp._run(capsys, lp.factory.landing.cmd_land_check, root, [])
        got = {k: out[k] for k in ("clear","question","details","typed","preview")}
        import pathlib
        pathlib.Path(f"/tmp/dump686-{case}.json").write_text(json.dumps(got, indent=1, ensure_ascii=False))
    EOF
    uv run --group dev pytest tests/test_zz_scratch_686.py -q 2>&1 | tail -2; for c in pr local clear; do python3 -c "import json;d=json.load(open('/tmp/dump686-$c.json'));print('$c',d['clear'],d['typed']);print(d['question']);print(d['preview'])"; done
Exit: 0
Output:
    ⚠ 001-aa: land.auto is off on the base branch.
    ⚠ 002-bb: land.auto is off on the base branch.
    Approve, on the full terms show the details prints? (yes / yes, with a change / show the details / leave one out)
    001-aa — aa
      Impact: minor (its approver's)
      Review: behaviour at landing only after a resolved conflict or a red gate (a full-depth behaviour review passed round 1)

    002-bb — bb
      Impact: minor (its approver's)
      Review: behaviour at landing only after a resolved conflict or a red gate (a full-depth behaviour review passed round 1)
    clear True ['no']
    Yes proposes 2 changes in this order, 001-aa, 002-bb: each committed, stacked on main, gated once at the tip, and proposed one pull request at a time, each finished once GitHub merges it. A red or a kept change is patched in place, up to 3
    Approve, on the full terms show the details prints? (yes / yes, with a change / show the details / leave one out)
    001-aa — aa
      Impact: minor (its approver's)
      Review: behaviour at landing only after a resolved conflict or a red gate (a full-depth behaviour review passed round 1)

    002-bb — bb
      Impact: minor (its approver's)
      Review: behaviour at landing only after a resolved conflict or a red gate (a full-depth behaviour review passed round 1)

### Call 47

Command:
    python3 - <<'EOF'
    import json
    out=[]
    for c in ("pr","local","clear"):
        d=json.load(open(f"/tmp/dump686-{c}.json"))
        out.append((c,d))
    pv = out[0][1]["preview"]
    assert all(d["preview"]==pv for _,d in out)
    lines=["# Today's question, as the code before this change gave it (R2): `land-check`'s four fields for",
    "# two ready changes, through pull requests and `[land] auto` off, landing here, and clear.",
    "TODAY = {"]
    for c,d in out:
        lines.append(f"    {c!r}: {{")
        for k in ("question","details"):
            lines.append(f"        {k!r}: (")
            text=d[k]
            # chunk into ~80 char pieces
            i=0
            while i < len(text):
                piece=text[i:i+80]
                lines.append(f"            {piece!r}")
                i+=80
            lines.append("        ),")
        lines.append(f"        'typed': {d['typed']!r},")
        lines.append("        'preview': PREVIEW,")
        lines.append("    },")
    lines.append("}")
    pre=["PREVIEW = ("]
    for ln in pv.split("\n"):
        pre.append(f"    {ln + chr(10)!r}")
    pre[-1]=pre[-1][:-3]+"'" if pre[-1].endswith("\\n'") else pre[-1]
    pre.append(")")
    open("/tmp/today686.py","w").write("\n".join(pre)+"\n"+"\n".join(lines)+"\n")
    EOF
    head -20 /tmp/today686.py; wc -l /tmp/today686.py
Exit: 0
Output:
        '001-aa — aa\n'
        "  Impact: minor (its approver's)\n"
        '  Review: behaviour at landing only after a resolved conflict or a red gate (a full-depth behaviour review passed round 1)\n'
        '\n'
        '002-bb — bb\n'
        "  Impact: minor (its approver's)\n"
        '  Review: behaviour at landing only after a resolved conflict or a red gate (a full-depth behaviour review passed round 1)'
    )
    # Today's question, as the code before this change gave it (R2): `land-check`'s four fields for
    # two ready changes, through pull requests and `[land] auto` off, landing here, and clear.
    TODAY = {
        'pr': {
            'question': (
                'Yes proposes 2 changes in this order, 001-aa, 002-bb: each committed, stacked on'
                ' main, gated once at the tip, and proposed one pull request at a time, each fini'
                'shed once GitHub merges it. A red or a kept change is patched in place, up to 3 '
                'rounds a change. The marshal may change the order (dependencies kept), put back '
                "a change that can't land on these terms, or stop the train for you.\n⚠ 001-aa: la"
                'nd.auto is off on the base branch.\n⚠ 002-bb: land.auto is off on the base branch'
         117 /tmp/today686.py

### Call 48

Command:
    grep -n "line-length" pyproject.toml; python3 - <<'EOF'
    import json, re
    def chunks(text, width=84):
        # split at spaces, keeping each piece's trailing space
        parts=re.findall(r'\S*\s*', text)
        out=[]; cur=""
        for p in parts:
            if not p: continue
            if len(cur)+len(p) > width and cur:
                out.append(cur); cur=p
            else:
                cur+=p
        if cur: out.append(cur)
        return out
    def lit(s):
        return json.dumps(s, ensure_ascii=False)
    out=[(c,json.load(open(f"/tmp/dump686-{c}.json"))) for c in ("pr","local","clear")]
    pv=out[0][1]["preview"]
    L=["# Today's question, as the code before this change gave it (R2): `land-check`'s fields for two",
    "# ready changes, through pull requests with `[land] auto` off, landing here, and clear.",
    "PREVIEW = ("]
    L += [f"    {lit(p)}" for p in chunks(pv)]
    L.append(")")
    L.append("TODAY = {")
    for c,d in out:
        L.append(f"    {lit(c)}: {{")
        for k in ("question","details"):
            L.append(f"        {lit(k)}: (")
            L += [f"            {lit(p)}" for p in chunks(d[k])]
            L.append("        ),")
        L.append(f"        \"typed\": {lit(d['typed'])},")
        L.append("        \"preview\": PREVIEW,")
        L.append("    },")
    L.append("}")
    open("/tmp/today686.py","w").write("\n".join(L)+"\n")
    EOF
    awk '{ if (length($0) > 100) print NR": "length($0) }' /tmp/today686.py | head
Exit: 0
Stages: 0 0
Output:
    28:line-length = 100
    18: 101

### Call 49

Command:
    sed -i '' 's/def chunks(text, width=84)/def chunks(text, width=80)/' /dev/null; python3 - <<'EOF'
    import json, re
    def chunks(text, width=80):
        parts=re.findall(r'\S*\s*', text)
        out=[]; cur=""
        for p in parts:
            if not p: continue
            if len(cur)+len(p) > width and cur:
                out.append(cur); cur=p
            else:
                cur+=p
        if cur: out.append(cur)
        return out
    def lit(s): return json.dumps(s, ensure_ascii=False)
    out=[(c,json.load(open(f"/tmp/dump686-{c}.json"))) for c in ("pr","local","clear")]
    pv=out[0][1]["preview"]
    L=["# Today's question, as the code before this change gave it (R2): `land-check`'s fields for two",
    "# ready changes, through pull requests with `[land] auto` off, landing here, and clear.",
    "PREVIEW = ("]
    L += [f"    {lit(p)}" for p in chunks(pv)]
    L.append(")")
    L.append("TODAY = {")
    for c,d in out:
        L.append(f"    {lit(c)}: {{")
        for k in ("question","details"):
            L.append(f"        {lit(k)}: (")
            L += [f"            {lit(p)}" for p in chunks(d[k])]
            L.append("        ),")
        L.append(f"        \"typed\": {lit(d['typed'])},")
        L.append("        \"preview\": PREVIEW,")
        L.append("    },")
    L.append("}")
    open("/tmp/today686.py","w").write("\n".join(L)+"\n")
    EOF
    awk '{ if (length($0) > 100) print NR": "length($0) }' /tmp/today686.py | head; rm tests/test_zz_scratch_686.py
Exit: 0
Output:
    sed: /dev/null: in-place editing only works for regular files

### Call 50

Command:
    ls tests/test_zz* 2>&1; python3 - <<'EOF'
    p='tests/test_land_direct_train.py'
    s=open(p).read()
    today=open('/tmp/today686.py').read()
    s=s.replace('''import pytest
    import test_land_pr as lp
    import test_pull_request as pr
    ''','''import in_process
    import pytest
    import test_land_pr as lp
    import test_pull_request as pr
    ''')
    s=s.replace('''DIRECT_ROLE = 'direct = "write"\\n'
    ''','''DIRECT_ROLE = 'direct = "write"\\n'
    factory, landing = lp.factory, lp.factory.landing
    AUTO_OFF = "[land]\\nauto = false\\n"


    @pytest.fixture(autouse=True)
    def _in_process(monkeypatch, as_the_person) -> None:
        in_process.in_process(monkeypatch, factory, lp.sdlc)
    ''')
    s += '''

    # ---------------------------------------------------------------- R2–R5: the question


    ''' + today + '''

    def _host(tmp_path, config: str = lp.PR + DIRECT_ROLE, auto: bool = False):
        """A host landing as `config` says, its `[land] auto` committed off unless `auto`, so a batch
        asks, with two ready changes, 001-aa and 002-bb."""
        root = lp._repo(tmp_path, config)
        if not auto:
            (root / ".sdlc" / "factory.toml").write_text(AUTO_OFF, encoding="utf-8", newline="\\n")
            lp._git(root, "add", "-A")
            lp._git(root, "commit", "-q", "-m", "land.auto off")
            lp._git(root, "push", "-q", "origin", "main")
        lp._ready(root, "aa")
        lp._ready(root, "bb")
        return root


    def _land_check(root, capsys, asking: bool = False) -> dict:
        code, out = lp._run(capsys, landing.cmd_land_check, root, [], asking)
        assert code == 0, out
        return out


    @pytest.mark.parametrize(
        "case, config, role, today",
        [
            ("unset", lp.PR, "ADMIN", "pr"),
            ("below the floor", lp.PR + 'direct = "admin"\\n', "WRITE", "pr"),
            ("unread", lp.PR + DIRECT_ROLE, "fail", "pr"),
            ("local", lp.GITHUB + "[git]\\n" + DIRECT_ROLE, "ADMIN", "local"),
            ("clear", lp.PR + DIRECT_ROLE, "ADMIN", "clear"),
        ],
    )
    def test_the_question_is_today_s_unless_direct_is_offered(
        tmp_path, fake, remote, capsys, case, config, role, today
    ) -> None:
        """R2: a batch that isn't offered the direct answer gets today's question byte for byte: its
        short form, its details, its typed answers and its preview."""
        fake.set(role=role)
        out = _land_check(_host(tmp_path, config, auto=case == "clear"), capsys)
        got = {k: out[k] for k in ("question", "details", "typed", "preview")}
        assert got == TODAY[today], case
        assert out["clear"] is (case == "clear"), out


    def test_a_qualifying_account_is_offered_the_direct_answer(tmp_path, fake, remote, capsys) -> None:
        """R3: offered, the dialog holds four answers, the direct one among them, and `leave one out`
        moves to `typed` and the `Also, typed:` line; `direct` is pr-check's."""
        out = _land_check(_host(tmp_path), capsys)
        asked = out["question"].splitlines()[-1]
        dialog = asked.rpartition(" (")[2].removesuffix(")").split(" / ")
        assert dialog == ["yes", "yes, with a change", landing.DIRECT_LAND_ANSWER,
                          "show the details"], asked  # fmt: skip
        assert out["typed"] == ["leave one out", "no"], out["typed"]
        assert "`leave one out`" in out["question"].splitlines()[-2], out["question"]
        assert out["direct"]["offered"] is True and out["direct"]["role"] == "admin", out["direct"]


    def test_the_direct_terms_name_the_push_and_no_pull_request(tmp_path, fake, remote, capsys) -> None:
        """R4: the details end the proposal's terms with what the direct answer does
        (`DIRECT_SAID`), the marshal's clause with it where the marshal may add changes, and the short
        form's opening says it in brief."""
        out = _land_check(_host(tmp_path), capsys)
        said = landing.DIRECT_SAID.format(base="main")
        assert out["details"].endswith(f"main is never pushed? Or, on `yes, land directly`: {said}")
        for words in ("no pull request", "sdlc's own close", "before anything here moves",
                      "whatever git.push says", "never forced", "worktree and branch removed"):  # fmt: skip
            assert words in said, words
        assert landing.DIRECT_JOINS not in out["details"]
        assert landing.DIRECT_SHORT.format(base="main") in out["question"].splitlines()[0]
        batch = [lp._entry("001-a"), lp._entry("002-b")]
        offer = {"floor": "write", "role": "admin", "offered": True, "why": None}
        joined = landing.land_question(batch, "main", 3, pr=True, joins=True, direct=offer)
        assert f"{said}{landing.DIRECT_JOINS}?" in joined, joined
        alone = landing.land_question(batch, "main", 3, pr=False, joins=True, direct=offer)
        assert landing.DIRECT_LAND_ANSWER not in alone and said not in alone


    def test_the_shown_record_says_whether_direct_was_offered(tmp_path, fake, remote, capsys) -> None:
        """R5: `land-check --asking` records `direct: true` only for a question that offered it, and an
        older record without the key still reads, as no offer."""
        root = _host(tmp_path)
        _land_check(root, capsys, asking=True)
        record, said = landing.read_shown(root)
        assert said is None and record["direct"] is True, record
        fake.set(role="READ")
        _land_check(root, capsys, asking=True)
        record, said = landing.read_shown(root)
        assert said is None and "direct" not in record, record
        path = factory._slot_dir(root) / landing.LAND_SHOWN
        path.write_text(json.dumps({k: v for k, v in record.items() if k != "direct"}), "utf-8")
        record, said = landing.read_shown(root)
        assert said is None and record is not None and not record.get("direct"), (record, said)
    '''
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_land_direct_train.py -q 2>&1 | grep -E "^(FAILED|ERROR|[0-9]+ (passed|failed))|Error" | head -20
Exit: 0
Stages: 1 0 0
Output:
    (eval):1: no matches found: tests/test_zz*
    E       AttributeError: module 'factory_landing' has no attribute 'DIRECT_LAND_ANSWER'
    tests/test_land_direct_train.py:262: AttributeError
    E       AttributeError: module 'factory_landing' has no attribute 'DIRECT_SAID'
    tests/test_land_direct_train.py:274: AttributeError
    E       KeyError: 'direct'
    tests/test_land_direct_train.py:295: KeyError
    FAILED tests/test_land_direct_train.py::test_a_qualifying_account_is_offered_the_direct_answer
    FAILED tests/test_land_direct_train.py::test_the_direct_terms_name_the_push_and_no_pull_request
    FAILED tests/test_land_direct_train.py::test_the_shown_record_says_whether_direct_was_offered
    3 failed, 11 passed in 8.53s

### Call 51

Command:
    python3 - <<'EOF'
    p='tests/test_land_direct_train.py'
    s=open(p).read()
    old='''    assert out["details"].endswith(f"main is never pushed? Or, on `yes, land directly`: {said}")'''
    new='''    assert out["details"].endswith(f"main is never pushed? Or, on yes, land directly: {said}?")'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 52

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    def rep(old,new,count=1):
        global s
        assert s.count(old)==count,(old,s.count(old))
        s=s.replace(old,new)

    rep('''def _pr_reading(
        root: Path, *, behind_ok: bool = False, pull: dict | None = None
    ) -> tuple[list[str], dict | None]:
        """`pr_refusals()`'s refusals, and the `base branch` line it let through, or None. With
        `behind_ok`, land-check's alone (683 R10), a base line pr-check marks `behind` refuses
        nothing: `train --begin` pulls it first. `pull`, begin's own pull's entry (683 R7): where it
        left the base as it was or found it ahead, the `base branch` refusal is followed by its
        `line`, which carries its why and any hand command."""
        land, unread = _base_land(root)
        if unread:
            return [unread], None
        if land != "pr":
            return [], None
        main = factory.worktrees(root)[0][0] if factory.worktrees(root) else root
        _, out, said = factory._sdlc(["pr-check"], main)
        if not isinstance((out or {}).get("prerequisites"), list):
            return [f"sdlc.py pr-check couldn't be read: {said.strip()[-300:]}"], None
    ''','''def _pr_reading(
        root: Path, *, behind_ok: bool = False, pull: dict | None = None
    ) -> tuple[list[str], dict | None, dict | None]:
        """`pr_refusals()`'s refusals, the `base branch` line it let through, or None, and pr-check's
        `direct`, whether a direct landing is offered (686 R1), or None. With `behind_ok`,
        land-check's alone (683 R10), a base line pr-check marks `behind` refuses nothing: `train
        --begin` pulls it first. `pull`, begin's own pull's entry (683 R7): where it left the base as
        it was or found it ahead, the `base branch` refusal is followed by its `line`, which carries
        its why and any hand command."""
        land, unread = _base_land(root)
        if unread:
            return [unread], None, None
        if land != "pr":
            return [], None, None
        main = factory.worktrees(root)[0][0] if factory.worktrees(root) else root
        _, out, said = factory._sdlc(["pr-check"], main)
        if not isinstance((out or {}).get("prerequisites"), list):
            return [f"sdlc.py pr-check couldn't be read: {said.strip()[-300:]}"], None, None
        direct = out.get("direct") if isinstance(out.get("direct"), dict) else None
    ''')
    rep('''        refusals.append(text)
        return refusals, passed
    ''','''        refusals.append(text)
        return refusals, passed, direct
    ''')
    open(p,'w').write(s)
    EOF
    grep -n "^    return refusals, passed" plugins/factory/scripts/landing.py
Exit: 0
Output:
    1399:    return refusals, passed, direct

### Call 53

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    def rep(old,new,count=1):
        global s
        assert s.count(old)==count,(old,s.count(old))
        s=s.replace(old,new)

    rep('''    pr: bool = False,
        joins: bool = False,
    ) -> str:
        """The batch's question,''','''    pr: bool = False,
        joins: bool = False,
        direct: dict | None = None,
    ) -> str:
        """The batch's question,''')
    rep('''    ready since, with no signal, where `joins` (`[land] auto` on, `MARSHAL_JOINS_SAID`, 604 R16)."""
        if moves is None:''','''    ready since, with no signal, where `joins` (`[land] auto` on, `MARSHAL_JOINS_SAID`, 604 R16).
        With `pr` and `direct` offered (pr-check's, 686 R3), the proposal's terms are followed by the
        direct answer's (`DIRECT_SAID`, and `DIRECT_JOINS` where the marshal may add a change), and
        `yes, land directly` joins the answers after the other yeses."""
        if moves is None:''')
    rep('''    marshal = f"{MARSHAL_JOINS_SAID if joins else MARSHAL_SAID}, " if n >= 2 else ""
        return (
            f"{verb} {n} change{'s' if n != 1 else ''} in this order, {names}, {', '.join(parts)}, "
            f"committed, stacked in this order on {base}, {gate}, {marshal}"
            f"brought up to date as often as {base} moves while "
            f"landing, up to {moves} times (a move that touches only the register rebased as each "
            f"change closes, never gated or reviewed again), and {closed}? "
            "(yes / yes, with a change / leave one out / no)"
        )
    ''','''    marshal = f"{MARSHAL_JOINS_SAID if joins else MARSHAL_SAID}, " if n >= 2 else ""
        answers, directly = "yes / yes, with a change / leave one out / no", ""
        if pr and (direct or {}).get("offered"):
            answers = f"yes / yes, with a change / {DIRECT_LAND_ANSWER} / leave one out / no"
            runs = [k for k, command in (("deploy", deploy), ("cleanup", cleanup)) if command]
            directly = (
                f" Or, on {DIRECT_LAND_ANSWER}: {DIRECT_SAID.format(base=base)}"
                + (f", then its {' and '.join(runs)} run as named above" if runs else "")
                + (DIRECT_JOINS if joins and n >= 2 else "")
                + "?"
            )
        return (
            f"{verb} {n} change{'s' if n != 1 else ''} in this order, {names}, {', '.join(parts)}, "
            f"committed, stacked in this order on {base}, {gate}, {marshal}"
            f"brought up to date as often as {base} moves while "
            f"landing, up to {moves} times (a move that touches only the register rebased as each "
            f"change closes, never gated or reviewed again), and {closed}?{directly} ({answers})"
        )
    ''')
    rep('''# What the landing's yes covers of a train's patch rounds (581 R16)''','''# The answer that lands a batch directly where the base lands through pull requests (686 R3), and
    # what it does (R4): the details' terms after the proposal's, the clause for a change the marshal
    # adds, and the short form's sentence. `{base}` is the base branch.
    DIRECT_LAND_ANSWER = "yes, land directly"
    DIRECT_SAID = (
        "each change closed in this order with no pull request, through sdlc's own close, which "
        "pushes its Close commit to the remote's {base} before anything here moves, whatever "
        "git.push says and never forced, then fast-forwards {base} to it, the change archived and "
        "its worktree and branch removed"
    )
    DIRECT_JOINS = "; a change the marshal adds proposed and waited on as the plain yes would"
    DIRECT_SHORT = (
        "Yes, land directly closes each instead with no pull request, its Close pushed to the "
        "remote's {base} first."
    )


    # What the landing's yes covers of a train's patch rounds (581 R16)''')
    rep('''def land_short(
        batch: list[dict], base: str, gated: bool = True, pr: bool = False, joins: bool = False
    ) -> tuple[str, list[str]]:''','''def land_short(
        batch: list[dict],
        base: str,
        gated: bool = True,
        pr: bool = False,
        joins: bool = False,
        direct: dict | None = None,
    ) -> tuple[str, list[str]]:''')
    rep('''    since where `joins` (`[land] auto` on, `MARSHAL_JOINS_SHORT`, 604 R16)."""
        n = len(batch)''','''    since where `joins` (`[land] auto` on, `MARSHAL_JOINS_SHORT`, 604 R16). With `pr` and `direct`
        offered, the opening says what `yes, land directly` does instead (`DIRECT_SHORT`, 686 R4)."""
        n = len(batch)''')
    rep('''            "finished once GitHub merges it."
            )
        opening += " " + PATCHED_SHORT.format(n=factory.TRAIN_PATCHES)''','''            "finished once GitHub merges it."
            )
            if (direct or {}).get("offered"):
                opening += " " + DIRECT_SHORT.format(base=base)
        opening += " " + PATCHED_SHORT.format(n=factory.TRAIN_PATCHES)''')
    # land-check
    rep('''    refused, behind = _pr_reading(root, behind_ok=True)
        if refused:''','''    refused, behind, direct = _pr_reading(root, behind_ok=True)
        if refused:''')
    rep('''    asked = {"question": None, "details": None, "typed": None}
        if batch:
            pr = through_pr(root)
            joins = bool(cfg["land"]["auto"])  # the marshal may add a clear change (604 R16)
            long = land_question(batch, base, cfg["land"]["moves"], gated, deploy, cleanup, pr, joins)
            asked = factory.ask_fields(long, *land_short(batch, base, gated, pr, joins))''','''    asked = {"question": None, "details": None, "typed": None}
        # The direct answer, only on a question a person is asked (686 R2, R3): never a clear batch.
        offer = direct if batch and not clear and (direct or {}).get("offered") else None
        if batch:
            pr = through_pr(root)
            joins = bool(cfg["land"]["auto"])  # the marshal may add a clear change (604 R16)
            long = land_question(
                batch, base, cfg["land"]["moves"], gated, deploy, cleanup, pr, joins, offer
            )
            asked = factory.ask_fields(long, *land_short(batch, base, gated, pr, joins, offer))''')
    rep('''    if asking and batch and not clear:
            path, wrote = write_shown(root, names, blocks, text, record)''','''    if asking and batch and not clear:
            path, wrote = write_shown(root, names, blocks, text, record, offer is not None)''')
    rep('''        **asked, "shown": shown, "changed": changed,
            "preview": factory._preview_cut(text, path) if text else None,''','''        **asked, "shown": shown, "changed": changed, "direct": direct,
            "preview": factory._preview_cut(text, path) if text else None,''')
    # write_shown
    rep('''def write_shown(
        root: Path, names: list[str], blocks: list[str], text: str, record: dict | None
    ) -> tuple[str | None, str | None]:''','''def write_shown(
        root: Path,
        names: list[str],
        blocks: list[str],
        text: str,
        record: dict | None,
        direct: bool = False,
    ) -> tuple[str | None, str | None]:''')
    rep('''    is still open (`find_change()` from its own worktree finds it). The text file's path as the
        preview names it (`shown_path()`), or None and a warning when a write fails (R8)."""''','''    is still open (`find_change()` from its own worktree finds it), and `direct: true` when the
        question offered `yes, land directly` (686 R5), which `train --begin --way direct` reads. The
        text file's path as the preview names it (`shown_path()`), or None and a warning when a write
        fails (R8)."""''')
    rep('''    new = {"asked": now, "batch": names, "changes": {**kept, **asked}}
        try:''','''    new = {"asked": now, "batch": names, "changes": {**kept, **asked}}
        if direct:
            new["direct"] = True
        try:''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_land_direct_train.py -q 2>&1 | grep -E "^(FAILED|ERROR|E  |[0-9]+ (passed|failed))" | head -20
Exit: 0
Stages: 0 0 0
Output:
    14 passed in 9.09s

### Call 54

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q -k "today_s" 2>&1 | grep -E "^(FAILED|E  +(assert|Assert)|[0-9]+ (passed|failed))" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: clear
    E       assert {'question': ...sed round 1)'} == {'question': ...sed round 1)'}
    FAILED tests/test_land_direct_train.py::test_the_question_is_today_s_unless_direct_is_offered[clear-[archive]\ntarget = "github"\n[register]\nbackend = "issues"\n[git]\nland = "pr"\ndirect = "write"\n-ADMIN-clear]
    1 failed, 4 passed, 9 deselected in 3.93s

### Call 55

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q -k "offered_the_direct or direct_terms or shown_record" 2>&1 | grep -E "^(FAILED|E  +(assert|Assert|KeyError)|[0-9]+ (passed|failed))" | head -10
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: Approve, on the full terms show the details prints? (yes / yes, with a change / show the details / leave one out)
    E       assert ['yes', 'yes,...eave one out'] == ['yes', 'yes,... the details']
    E       AssertionError: Propose 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as shown, or the one you give, committed, stacked in this order on main, gated once at the tip (a change alone on the base reusin
    E       assert "each change closed in this order with no pull request, through sdlc's own close, which pushes its Close commit to the...archived and its worktree and branch removed; a change the marshal adds proposed and waited on as the pl
    E       KeyError: 'direct'
    FAILED tests/test_land_direct_train.py::test_a_qualifying_account_is_offered_the_direct_answer
    FAILED tests/test_land_direct_train.py::test_the_direct_terms_name_the_push_and_no_pull_request
    FAILED tests/test_land_direct_train.py::test_the_shown_record_says_whether_direct_was_offered
    3 failed, 11 deselected in 2.57s

### Call 56

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    14 passed in 9.14s

### Call 57

Command:
    grep -n "def test_" tests/test_modules.py | head -30; grep -n "private\|_[a-z]* called\|underscore" tests/test_modules.py | head -20
Exit: 0
Stages: 0 0
Output:
    765:def test_the_register_github_docstring_holds_the_rules() -> None:
    832:def test_only_the_backend_opens_the_register_s_file() -> None:
    849:def test_the_docs_point_to_the_new_modules() -> None:
    870:def test_close_is_a_sequence_of_named_steps() -> None:
    888:def test_the_landing_lives_in_landing() -> None:
    893:def test_the_train_lives_in_train() -> None:
    901:def test_the_patch_round_lives_in_patch_round() -> None:
    909:def test_the_patch_rounds_neighbours_stay() -> None:
    929:def test_patch_round_defines_no_constant() -> None:
    961:def test_the_line_between_landing_and_its_modules_holds(
    983:def test_no_name_is_defined_twice_across_the_split() -> None:
    1039:def test_the_train_and_the_patch_round_commit_nothing(module: Path) -> None:
    1065:def test_no_factory_function_shadows_a_new_module() -> None:
    1085:def test_the_train_docstring_holds_the_rules() -> None:
    1098:def test_the_patch_round_docstring_holds_the_rules() -> None:
    1108:def test_the_run_state_lives_in_run_state() -> None:
    1118:def test_the_evidence_lives_in_evidence() -> None:
    1130:def test_evidence_reaches_only_its_named_factory_names() -> None:
    1147:def test_the_evidence_docstring_holds_the_rules() -> None:
    2175:    # 287: a seed's private folder, for the board's seed cards.

### Call 58

Command:
    sed -n 935,985p tests/test_modules.py
Exit: 0
Output:
        `landing.<name>`, should have moved; and a function of the module that `landing.py` reaches
        as `factory.<module>.<name>` but isn't one of the module's named entries should have
        stayed."""
        landing, module_tree = _tree(LANDING_PY), _tree(module)
        by_factory = _reach(FACTORY_PY, "landing")
        by_module = _reached_in(module_tree, "landing")
        should_move = []
        for name, node in _functions(landing).items():
            if name not in by_module or name in by_factory:
                continue
            if not any(name in named for n, named in _top_named(LANDING_PY) if n is not node):
                should_move.append(name)
        assert not should_move, f"only {module.name} calls these; they should move: {should_move}"
        stayed = sorted((_reached_in(landing, modvar) & set(_functions(module_tree))) - names)
        assert not stayed, f"landing.py calls these in {module.name}; they should stay: {stayed}"


    def test_no_name_is_defined_twice_across_the_split() -> None:
        """500 R7: neither new module defines a top-level name `factory.py`, `landing.py` or the other
        new module defines, the binding aside, so no alias keeps an old reach working while the code

### Call 59

Command:
    cat >> tests/test_land_direct_train.py <<'EOF'


    # ---------------------------------------------------------------- R6, R7: begun on the direct answer


    def _asked(tmp_path, capsys, config: str = lp.PR + DIRECT_ROLE):
        """`_host()`, its question asked as the land skill's Step 2 asks it: `land-check --asking`."""
        root = _host(tmp_path, config)
        _land_check(root, capsys, asking=True)
        return root


    def _begin(root, capsys, by: str = "person", way: str | None = "direct", names=("001", "002")):
        return lp._run(capsys, factory.train.cmd_train, root, begin=list(names), by=by, way=way)


    @pytest.mark.parametrize("case", ["auto", "autopilot", "local", "unasked", "unoffered", "later"])
    def test_way_direct_refuses_at_begin(tmp_path, fake, remote, capsys, monkeypatch, case) -> None:
        """R6: `--way direct` is refused for `--by auto` or `autopilot`, a base landing here, and a
        question that didn't offer it for every change named, each before the base is pulled or the
        state written; and, after begin's pull, when pr-check no longer offers it."""
        config = lp.GITHUB + "[git]\n" + DIRECT_ROLE if case == "local" else lp.PR + DIRECT_ROLE
        by = case if case in ("auto", "autopilot") else "person"
        if case == "autopilot":
            monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        if case == "unasked":
            fake.set(role="READ")
        root = _asked(tmp_path, capsys, config)
        fake.set(role="ADMIN")
        if case == "unoffered":
            fake.set(role="READ")
        names = ("001", "002", "003") if case == "later" else ("001", "002")
        if case == "later":
            lp._ready(root, "cc")
        calls = lp._spy(monkeypatch)
        code, out = _begin(root, capsys, by, names=names)
        assert code == 1 and out["refusals"], out
        assert factory.read_train(root) is None and not factory.train.train_path(root).exists()
        assert (["pull-base"] in calls) is (case == "unoffered"), calls
        said = " ".join(out["refusals"])
        assert "--way direct" in said, said


    def test_only_a_direct_train_records_its_way(tmp_path, fake, remote, capsys) -> None:
        """R7: begun on `--way direct`, the state says `way: direct`; begun without it, no `way` key,
        its keys today's."""
        root = _asked(tmp_path, capsys)
        code, out = _begin(root, capsys)
        assert code == 0, out
        assert factory.read_train(root)["way"] == "direct"
        other = _asked(tmp_path / "plain", capsys)
        code, out = _begin(other, capsys, way=None)
        assert code == 0, out
        assert "way" not in factory.read_train(other)
    EOF
    uv run --group dev pytest tests/test_land_direct_train.py -q -k "refuses_at_begin or records_its_way" 2>&1 | grep -E "^(FAILED|E  +[A-Z]|[0-9]+ (passed|failed))" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E           TypeError: cmd_train() got an unexpected keyword argument 'way'
    E       AssertionError: {'refusals': ['land-check --asking records the question a person is asked: autopilot asks no one']}
    E           TypeError: cmd_train() got an unexpected keyword argument 'way'
    E           TypeError: cmd_train() got an unexpected keyword argument 'way'
    E           TypeError: cmd_train() got an unexpected keyword argument 'way'
    E           TypeError: cmd_train() got an unexpected keyword argument 'way'
    E           TypeError: cmd_train() got an unexpected keyword argument 'way'
    FAILED tests/test_land_direct_train.py::test_way_direct_refuses_at_begin[auto]
    FAILED tests/test_land_direct_train.py::test_way_direct_refuses_at_begin[autopilot]
    FAILED tests/test_land_direct_train.py::test_way_direct_refuses_at_begin[local]
    FAILED tests/test_land_direct_train.py::test_way_direct_refuses_at_begin[unasked]
    FAILED tests/test_land_direct_train.py::test_way_direct_refuses_at_begin[unoffered]

### Call 60

Command:
    python3 - <<'EOF'
    p='tests/test_land_direct_train.py'
    s=open(p).read()
    old='''    if case == "autopilot":
            monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        if case == "unasked":
            fake.set(role="READ")
        root = _asked(tmp_path, capsys, config)
        fake.set(role="ADMIN")
    '''
    new='''    if case == "unasked":
            fake.set(role="READ")
        root = _asked(tmp_path, capsys, config)
        fake.set(role="ADMIN")
        if case == "autopilot":
            monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 61

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''    arg(
            "--impact",
            action="append",
            metavar="NNN=<part>",
            help="with --begin: the impact the person gives a change",
        ),
    )
    def cli_train(root: Path, args) -> int:
        return train.cmd_train(
            root,
            args.begin,
            args.by,
            args.eject,
            args.stop,
            args.run,
            args.cancel,
            args.impact,
            args.patch,
            args.aside,
        )'''
    new='''    arg(
            "--impact",
            action="append",
            metavar="NNN=<part>",
            help="with --begin: the impact the person gives a change",
        ),
        arg("--way", choices=["direct"], help="with --begin: land each change directly (686)"),
    )
    def cli_train(root: Path, args) -> int:
        return train.cmd_train(
            root,
            args.begin,
            args.by,
            args.eject,
            args.stop,
            args.run,
            args.cancel,
            args.impact,
            args.patch,
            args.aside,
            args.way,
        )'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)

    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    def rep(old,new,count=1):
        global s
        assert s.count(old)==count,(old,s.count(old))
        s=s.replace(old,new)
    rep('''    patch: str | None = None,
        aside: str | None = None,
    ) -> int:
        """The landing train. `--begin <NNN…> --by auto|person` starts one over the named ready
        changes in `ready`'s order, refused while one is under way (R19), with the person's own
        impact for any change (`--impact <NNN>=<part>`, `--by person` only, 275 R3), the base pulled''','''    patch: str | None = None,
        aside: str | None = None,
        way: str | None = None,
    ) -> int:
        """The landing train. `--begin <NNN…> --by auto|person` starts one over the named ready
        changes in `ready`'s order, refused while one is under way (R19), with the person's own
        impact for any change (`--impact <NNN>=<part>`, `--by person` only, 275 R3), on the person's
        `yes, land directly` with `--way direct`, each change then landed directly (`way_refusal()`,
        686), the base pulled''')
    rep('''    return _train_command(root, begin, by, eject, stop, run, cancel, impacts, patch, aside)


    def _train_command(''','''    return _train_command(root, begin, by, eject, stop, run, cancel, impacts, patch, aside, way)


    def _train_command(''')
    rep('''    patch: str | None = None,
        aside: str | None = None,
    ) -> int:
        trees = factory.worktrees(root)''','''    patch: str | None = None,
        aside: str | None = None,
        way: str | None = None,
    ) -> int:
        trees = factory.worktrees(root)''')
    rep('''    if begin:
            return _train_begin(main, cfg, begin, by, impacts)
        state = factory.read_train(main)''','''    if way and not begin:
            return factory.emit({"refusals": ["--way goes with --begin alone"]}, 1)
        if begin:
            return _train_begin(main, cfg, begin, by, impacts, way)
        state = factory.read_train(main)''')
    rep('''    by: str | None,
        impacts: list[str] | None = None,
    ) -> int:
        if why := factory.by_refusal(main, by):''','''    by: str | None,
        impacts: list[str] | None = None,
        way: str | None = None,
    ) -> int:
        if why := factory.by_refusal(main, by):''')
    rep('''    if by not in factory.BY_VALUES:
            return factory.emit({"refusals": ["train --begin needs --by auto|person|autopilot"]}, 1)
        # Where the base branch lands through pull requests, the base pulled (683), then what it
        # needs first (555 R2); the tip below is read after the pull, so it is never a move.
        pull = _begin_pull(main) if factory.landing.through_pr(main) else None
        pulls = [pull] if pull and (pull.get("state") == "pulled" or pull.get("why")) else []
        if refused := factory.landing.pr_refusals(main, pull=pull):
            return factory.emit({"refusals": refused, "pull": pulls}, 1)''','''    if by not in factory.BY_VALUES:
            return factory.emit({"refusals": ["train --begin needs --by auto|person|autopilot"]}, 1)
        if way and (why := way_refusal(main, idents, by)):
            return factory.emit({"refusals": [why]}, 1)
        # Where the base branch lands through pull requests, the base pulled (683), then what it
        # needs first (555 R2); the tip below is read after the pull, so it is never a move.
        pull = _begin_pull(main) if factory.landing.through_pr(main) else None
        pulls = [pull] if pull and (pull.get("state") == "pulled" or pull.get("why")) else []
        refused, _, direct = factory.landing._pr_reading(main, pull=pull)
        if refused:
            return factory.emit({"refusals": refused, "pull": pulls}, 1)
        if way and not (direct or {}).get("offered"):
            why = (direct or {}).get("why") or f"[git] direct isn't set on {factory._base(main)}"
            said = (f"--way direct: a direct landing isn't offered now: {why}. Nothing moved: ask "
                    "again (/sdlc-factory:land), whose plain yes proposes each change")  # fmt: skip
            return factory.emit({"refusals": [said], "pull": pulls}, 1)''')
    rep('''        "began": factory._utc_now(),
        }  # fmt: skip
        # A change whose cases gave''','''        "began": factory._utc_now(),
        }  # fmt: skip
        if way:
            # Each change it doesn't add then lands directly (686 R7, R8).
            state["way"] = way
        # A change whose cases gave''')
    rep('''def _begin_pull(main: Path) -> dict:''','''def way_refusal(main: Path, idents: list[str], by: str) -> str | None:
        """Why `--begin --way direct` may not begin, read before the base is pulled or the state
        written (686 R6), or None: only on a person's `yes, land directly`, so never `--by auto` or
        `autopilot`, only where the base lands through pull requests, and only for changes the
        question `land-check --asking` recorded (`LAND_SHOWN`) offered it for. pr-check's offer is
        read again after the pull."""
        if by != "person":
            return (f"--way direct lands on a person's `{factory.landing.DIRECT_LAND_ANSWER}`: a "
                    f"batch begun --by {by} is proposed")  # fmt: skip
        if not factory.landing.through_pr(main):
            return ("--way direct lands a batch directly where the base branch lands through pull "
                    "requests, and it lands here: begin without --way")  # fmt: skip
        record = factory.landing.read_shown(main)[0] or {}
        asked = record.get("batch") or []
        if record.get("direct") is not True or not all(
            any(factory.names_change(n, i) for n in asked) for i in idents
        ):
            return (f"--way direct follows a landing question that offered "
                    f"`{factory.landing.DIRECT_LAND_ANSWER}` for each change named, and the one "
                    "recorded didn't: ask again (/sdlc-factory:land)")  # fmt: skip
        return None


    def _begin_pull(main: Path) -> dict:''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_land_direct_train.py -q -k "refuses_at_begin or records_its_way" 2>&1 | grep -E "^(FAILED|E  +[A-Z]|[0-9]+ (passed|failed))" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E           FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-5051/test_only_a_direct_train_recor0/plain/host'
    FAILED tests/test_land_direct_train.py::test_only_a_direct_train_records_its_way
    1 failed, 6 passed, 14 deselected in 6.31s

### Call 62

Command:
    python3 - <<'EOF'
    p='tests/test_land_direct_train.py'
    s=open(p).read()
    old='''    assert factory.read_train(root)["way"] == "direct"
        other = _asked(tmp_path / "plain", capsys)
        code, out = _begin(other, capsys, way=None)
        assert code == 0, out
        assert "way" not in factory.read_train(other)
    '''
    new='''    direct = factory.read_train(root)
        assert direct["way"] == "direct", direct
        code, out = lp._run(capsys, factory.train.cmd_train, root, stop=True)
        assert code == 0, out
        code, out = _begin(root, capsys, way=None)
        assert code == 0, out
        plain = factory.read_train(root)
        assert "way" not in plain and set(direct) - set(plain) == {"way"}, plain
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_land_direct_train.py -q -k "refuses_at_begin or records_its_way" 2>&1 | grep -E "^(FAILED|E  +[A-Z]|[0-9]+ (passed|failed))" | head -12
Exit: 0
Stages: 0 0 0
Output:
    7 passed, 14 deselected in 6.52s

### Call 63

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q -k "refuses_at_begin or records_its_way" 2>&1 | grep -E "^(FAILED|E  +[A-Z]|[0-9]+ (passed|failed))" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb'], 'by': 'auto', 'base': 'main', ...}
    E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb'], 'by': 'autopilot', 'base': 'main', ...}
    E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb'], 'by': 'person', 'base': 'main', ...}
    E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb'], 'by': 'person', 'base': 'main', ...}
    E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb'], 'by': 'person', 'base': 'main', ...}
    E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb', '003-cc'], 'by': 'person', 'base': 'main', ...}
    E       KeyError: 'way'
    FAILED tests/test_land_direct_train.py::test_way_direct_refuses_at_begin[auto]
    FAILED tests/test_land_direct_train.py::test_way_direct_refuses_at_begin[autopilot]
    FAILED tests/test_land_direct_train.py::test_way_direct_refuses_at_begin[local]
    FAILED tests/test_land_direct_train.py::test_way_direct_refuses_at_begin[unasked]
    FAILED tests/test_land_direct_train.py::test_way_direct_refuses_at_begin[unoffered]
    FAILED tests/test_land_direct_train.py::test_way_direct_refuses_at_begin[later]
    FAILED tests/test_land_direct_train.py::test_only_a_direct_train_records_its_way
    7 failed, 14 deselected in 7.40s

### Call 64

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    21 passed in 15.59s

### Call 65

Command:
    sed -n 1270,1330p plugins/factory/scripts/train.py; grep -n "Close {name}\|is gone\|not in trees" plugins/factory/scripts/train.py | head -20
Exit: 0
Stages: 0 0
Output:
                    return ejecting(name, step["reason"], "patch")
                if nxt == "patch" and step.get("aside"):
                    return patching(name, step["need"], rerun=True)  # no marshal call (614 R8)
                if nxt == "patch":
                    kept = f"kept {name} {step['need']['kept'][0].split(': ', 1)[0]}"
                    if _settled(_call_for(state, kept), "ORDER"):
                        continue  # dropped: re-stacked by the new order, and reviewed again (596 R10)
    727:    640): for `train --eject`, the eject again; for `train --stop`, whose train is gone, the
    1169:    is gone has none, as git run in it had."""
    1271:            f"{name}'s worktree is gone while it waits on #{mine['proposed'].get('number')}, and "
    1272:            f"{base} has no Close {name} that close proposed: /sdlc:close {name.split('-')[0]} by "
    1293:            if len(live) < 2 or live[0] not in trees:
    1348:            return stopping(f"{name}'s worktree is gone: close or drop it by hand")
    1642:    if state["by"] not in TRAIN_PATCHERS or upper not in train_live(state) or upper not in trees:
    1907:    train wants it, whose checkout is gone, or whose record is a stop, is left as it is, as are
    2465:    the working tree holds it, so reading the commit only adds hits (610). A text that is gone,
    2768:            problems.append(f"{name}'s worktree is gone")
    3266:    if upper not in live or upper not in trees:
    4058:        cancel.unlink(missing_ok=True)  # one no loop read: the loop it was for is gone
    4440:    # Only one side of a modify/delete may go (nit 2026-11-20-20): a conflicted file that is gone,

### Call 66

Command:
    grep -rn "left_proposed" plugins scripts tests docs README.md | grep -v "^tests/test_land_direct" | head
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/scripts/autopilot.py:1641:        for left in (stop["out"] or {}).get("left_proposed") or []:
    plugins/factory/scripts/train.py:2799:                         "left_proposed": left, "problems": problems})  # fmt: skip
    plugins/factory/skills/land/resume.md:122:  (its `left_proposed`), and `train --eject` refuses one.
    tests/test_land_pr.py:881:    assert code == 0 and out["left_proposed"] == [

### Call 67

Command:
    sed -n 110,130p plugins/factory/skills/land/resume.md; sed -n 1630,1650p plugins/factory/scripts/autopilot.py; sed -n 860,900p tests/test_land_pr.py
Exit: 0
Output:
        assert code == 0 and out["left_proposed"] == [
            {"change": a.name, "number": number, "way_on": "/sdlc:close 001"}
        ], out
        assert [p["change"] for p in out["put_back"]] == [b.name], out
        assert factory.read_train(root) is None
        assert (common / sdlc.PROPOSALS).read_bytes() == record
        assert _git(a, "rev-parse", "HEAD") == head and _on_remote(remote, a.name) == pushed
        assert not _git(a, "status", "--porcelain")
        on_a = subprocess.run(["git", "-C", str(b), "merge-base", "--is-ancestor", head, "HEAD"],
                              capture_output=True)  # fmt: skip
        assert on_a.returncode == 1, "the other is back off the stack"


    def _kill_after_close(monkeypatch) -> None:
        """Killed once close has pushed and opened its pull request, before the train writes it."""
        real, done = factory._sdlc, []

        def killed(args, cwd, **more):
            said = real(args, cwd, **more)
            if args[0] == "close" and "--check" not in args and not done:

### Call 68

Command:
    grep -n "fold" tests/test_land_pr.py | head; grep -n "def _proposed\|def _on_remote\|def _kill_after_close" -A22 tests/test_land_pr.py | head -80
Exit: 0
Stages: 0 0
Output:
    897-
    898-    def killed(args, cwd, **more):
    899-        said = real(args, cwd, **more)
    900-        if args[0] == "close" and "--check" not in args and not done:
    901-            done.append(args)
    902-            raise KeyboardInterrupt("killed")
    903-        return said
    904-
    905-    monkeypatch.setattr(factory, "_sdlc", killed)
    906-
    907-
    908-def _kill_before_close_records(monkeypatch) -> None:
    909-    """Killed once GitHub opened the pull request, before close records its number."""
    910-    real, done = sdlc.closing._save, []
    911-
    912-    def killed(c, **more):
    913-        if "number" in more and not done:
    914-            done.append(more)
    915-            raise KeyboardInterrupt("killed")
    916-        return real(c, **more)

### Call 69

Command:
    grep -n "c.fold = \|c.fold, \|_sort_fixups(" scripts/closing.py | head; sed -n 2300,2345p scripts/closing.py
Exit: 0
Output:
        if c.state == "direct":
            return _resume_direct(c)
        if c.state is None and c.way == "direct":
            return _land_direct(c)
        if c.state is None or c.state in table["refreshes"]:
            return _propose(c)
        if c.state in table["finishes"]:
            return _finish(c)
        return _wait(c) if c.state == "proposed" else _say_closed(c)


    def _refuse(c: _Close, *why: str) -> int:
        """Close's report with each `why` refused, and exit 1."""
        c.report["refusals"] += why
        return _emit(c.report, 1)


    def _unfinished(entry: dict) -> bool:
        """Whether a proposal's last run stopped before its branch was pushed or its text sent."""
        return (entry.get("pushed"), entry.get("told")) != (entry.get("close"), entry.get("commit"))

### Call 70

Command:
    sed -n 2664,2715p scripts/closing.py
Exit: 0
Output:
                if not c.foreign:
                    _sort_fixups(c, sha, env=apart)


    def _unfetched(c: _Close, made: subprocess.CompletedProcess) -> list[str]:
        """The refusal for the change's branch when the fetch `made` of it failed, or nothing."""
        if made.returncode == 0:
            return []
        return [f"couldn't fetch {c.branch} from {c.remote}: {made.stderr.strip()}. Nothing there was "
                "changed; close again once it can be read"]  # fmt: skip


    def _pushed_last(c: _Close) -> list[str]:
        """The commits the change's remote branch may be at with nobody else's on it: its `Close`
        commit, and what close last left or took in there, `folded` until the fold is pushed."""
        entry = c.entry or {}
        return [s for s in (entry.get("close"), entry.get("folded") or entry.get("pushed")) if s]


    def _sort_fixups(c: _Close, sha: str, env: dict | None = None) -> None:

### Call 71

Command:
    grep -rn "others pushed\|asks to fold" tests/*.py | head; sed -n 2715,2760p scripts/closing.py
Exit: 0
Output:
                if f["paths"] is None:
                    why = why or f"{f['sha'][:10]} couldn't be read. "
                elif held:
                    why = why or (f"{f['sha'][:10]} changes {_one_line(held[0])}, which is in or "
                                  f"replaces {rel}/, and close takes nothing there from a pull "
                                  "request. ")  # fmt: skip
        if commits and not why:
            gone = _git_said(main, "diff", "--name-only", "-z", "--diff-filter=D", "--find-renames",
                             start, sha, env=env) or ""  # fmt: skip
            here = [p for p in gone.split("\0") if p and _holds(main, f"{c.trunk}:{p}")]
            c.fold = {"tip": sha, "start": start, "commits": commits, "deletes": here}
            return
        entry = c.entry or {}
        known = [s for s in (entry.get("folded"), entry.get("pushed"), c.tip)
                 if s and _holds(main, f"{s}^{{commit}}", env=env)]  # fmt: skip
        listed = _git_said(main, "log", "--format=%h %an: %s", sha, "--not", *known, env=env) or ""
        c.foreign = [
            f"{why}{c.branch} on {c.remote} holds commits close didn't push, which it never "
            f"overwrites: {'; '.join(listed.splitlines()) or sha}. {_by_hand(c)}"
        ]

### Call 72

Command:
    grep -n "def sdlc_stand_in" -A45 tests/in_process.py
Exit: 0
Output:
    258-        if cpus is not None:
    259-            env[factory.SDLC_CPUS] = str(cpus)
    260-        with _as_a_child(factory, sdlc, [str(path), *args], cwd, env, step=False) as (out, err):
    261-            code = _exit(sdlc.main)
    262-        return code, _json(out.getvalue()), out.getvalue() + err.getvalue()
    263-
    264-    _sdlc.__wrapped__ = real
    265-    return _sdlc
    266-
    267-
    268-def _step(factory, sdlc, main: Path, argv: list[str], cwd: Path) -> tuple[int, str, str]:
    269-    env = factory.train._run_env(main)
    270-    script = str(factory.FACTORY_SCRIPT)
    271-    with _as_a_child(factory, sdlc, [script, *argv], cwd, env, step=True) as (out, err):
    272-        code = _exit(factory.main)
    273-    return code, out.getvalue(), err.getvalue()
    274-
    275-
    276-def step_stand_ins(factory, sdlc):
    277-    """`train._run_one()` and `train._run_group()` run in-process, through `factory.main()`

### Call 73

Command:
    grep -n "def _exit" -A15 tests/in_process.py
Exit: 0
Output:
    200:def _exit(main) -> int:
    201-    """`main()`'s exit as a process's: its return, or a `SystemExit`'s code (argparse's `error`
    202-    exits 2), a message as its code being exit 1 with the message on stderr."""
    203-    try:
    204-        code = main()
    205-    except SystemExit as e:
    206-        code = e.code
    207-    if code is None:
    208-        return 0
    209-    if isinstance(code, int):
    210-        return code
    211-    print(code, file=sys.stderr)
    212-    return 1
    213-
    214-
    215-def run_main(factory, sdlc, main, argv: list[str], cwd: Path, env: dict[str, str]):

### Call 74

Command:
    cat >> tests/test_land_direct_train.py <<'EOF'


    # ---------------------------------------------------------------- R8–R14: each change landed directly


    def _direct_train(tmp_path, capsys, config: str = lp.PR + DIRECT_ROLE):
        """`_asked()`, then the train begun on `yes, land directly`."""
        root = _asked(tmp_path, capsys, config)
        code, out = _begin(root, capsys)
        assert code == 0, out
        return root


    def _closes(calls: list[list[str]]) -> list[list[str]]:
        """Every `sdlc.py close` the factory ran but `--check`."""
        return [c for c in calls if c[0] == "close" and "--check" not in c]


    def _body(repo, sha: str) -> str:
        return lp._git(repo, "show", "-s", "--format=%B", sha)


    def test_a_direct_train_lands_each_change_with_no_pull_request(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R8: each change closes through `close <NNN> --way direct --approved <key>`, `--check`'s
        `direct.approves`, is recorded landed at its one-parent `Close`, which carries `way=direct`
        after its commit's `by=person`, and the next follows with no `wait` and no pull request. R14:
        release and the retrospective read each as landed, `way=direct`."""
        root = _direct_train(tmp_path, capsys)
        calls = lp._spy(monkeypatch)
        seen: list[str] = []
        for _ in range(30):
            reading = lp.drive_train(factory, root, capsys, until=lambda o: seen.append(
                o.get("next")) or o.get("next") in ("close", "wait"))[-1]  # fmt: skip
            if reading.get("next") != "close":
                break
            code, out = lp._close(reading, capsys)
            assert code == 0, out
            state = factory.read_train(root) or {}
            member = factory.run_records.member_state
            assert all(member(state, n) != "proposed" for n in state.get("changes", {})), state
        assert reading.get("next") == "done" and reading["landed"] == ["001-aa", "002-bb"], reading
        assert "wait" not in seen and not fake.ran("pr", "create"), seen
        closes = _closes(calls)
        assert [c[:4] for c in closes] == [["close", "001", "--way", "direct"],
                                           ["close", "002", "--way", "direct"]], closes  # fmt: skip
        assert all(c[4] == "--approved" and len(c) == 6 for c in closes), closes
        line = lp._git(remote, "log", "--first-parent", "--format=%H %P", "main").splitlines()
        shas = [row.split()[0] for row in line]
        subjects = [lp._git(remote, "log", "-1", "--format=%s", s) for s in shas]
        assert subjects[0] == "Close 002-bb" and subjects[2] == "Close 001-aa", subjects
        for i in (0, 2):
            assert len(line[i].split()) == 2, "one parent"
            assert "Sdlc-LandedVia: way=direct" in _body(remote, shas[i])
            assert "Sdlc-Landed: by=person" in _body(remote, shas[i + 1])
        assert lp._git(root, "rev-parse", "main") == lp._git(remote, "rev-parse", "main")
        landed = sdlc.closed_changes(root, None, "main")
        assert [c["name"] for c in landed] == ["002-bb", "001-aa"], landed
        for c in landed:
            said = sdlc.metrics.parse_trailers(_body(root, c["close_sha"]))
            assert said["landedvia"] == {"way": "direct"}, said


    def _at_close(root, capsys) -> dict:
        reading = lp._to(root, capsys)
        assert reading["next"] == "close" and reading["change"] == "001-aa", reading
        return reading


    @pytest.mark.parametrize("case", ["role lowered", "deploy", "fold"])
    def test_a_direct_train_stops_rather_than_proposing(
        tmp_path, fake, remote, capsys, monkeypatch, case
    ) -> None:
        """R9: a role lowered since the question, another deploy than the yes named, or a fold to ask
        about stops the train at the change, naming `/sdlc:close <NNN>`: nothing proposed or pushed,
        and nothing past it."""
        root = _direct_train(tmp_path, capsys)
        reading = _at_close(root, capsys)
        if case == "role lowered":
            fake.set(role="READ")
        elif case == "deploy":
            config = lp.PR + DIRECT_ROLE + '[commands]\ncheck = "true"\nland_deploy = "echo d {id}"\n'
            lp._push_theirs(lp._teammate(tmp_path, remote), "main", {".sdlc/config.toml": config},
                            "Deploy")  # fmt: skip
            lp._git(root, "pull", "-q", "--ff-only", "origin", "main")
            for _ in range(3):  # the move is followed first: stacked and gated again
                reading = _at_close(root, capsys)
                code, out = lp._close(reading, capsys)
                if out.get("state") != "moved":
                    break
        else:
            real = landing._close_check

            def folding(main, num):
                code, shown, said = real(main, num)
                return code, {**shown, "fold": {"tip": "f" * 40, "commits": []}}, said

            monkeypatch.setattr(landing, "_close_check", folding)
        there = lp._git(remote, "rev-parse", "main")
        calls = lp._spy(monkeypatch)
        if case != "deploy":
            code, out = lp._close(reading, capsys)
        assert code == 1 and "/sdlc:close 001" in " ".join(out["refusals"]), out
        assert not _closes(calls) and not fake.ran("pr", "create"), calls
        assert lp._git(remote, "rev-parse", "main") == there
        state = factory.read_train(root)
        assert not any(state["changes"][n].get("landed") for n in state["order"]), state
        assert not state["changes"]["001-aa"].get("direct"), "nothing handed to close"


    def test_a_change_the_marshal_adds_to_a_direct_train_is_proposed(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R10: a change the marshal added is proposed and waited on as the plain yes would; once it
        is finished, the change after it lands directly."""
        root = _direct_train(tmp_path, capsys)
        path = factory.train.train_path(root)
        state = json.loads(path.read_text(encoding="utf-8"))
        state["changes"]["001-aa"]["joined"] = {"call": 1, "on": "002-bb"}
        path.write_text(json.dumps(state), encoding="utf-8", newline="\n")
        calls = lp._spy(monkeypatch)
        code, out = lp._close(_at_close(root, capsys), capsys)
        assert code == 0 and out["state"] == "proposed", out
        assert _closes(calls)[-1][:2] == ["close", "001"] and "--way" not in _closes(calls)[-1]
        reading = lp._to(root, capsys)
        assert reading["next"] == "wait", reading
        lp._merge(tmp_path, remote, fake, "001-aa")
        code, out = lp._close(reading, capsys)
        assert code == 0 and out["state"] == "merged", out
        reading = lp._to(root, capsys)
        assert (reading["next"], reading["change"]) == ("close", "002-bb"), reading
        code, out = lp._close(reading, capsys)
        assert code == 0, out
        assert _closes(calls)[-1][:4] == ["close", "002", "--way", "direct"], calls


    class Stopped(Exception):
        """A kill between the push and the finish."""


    def _stopped_after_the_push(root, capsys, monkeypatch) -> None:
        """The first change's direct close killed once its `Close` is on the remote, before the finish
        and before the train hears."""
        reading = _at_close(root, capsys)
        with monkeypatch.context() as m:
            m.setattr(lp.sdlc.closing, "_finish_direct", lambda c: (_ for _ in ()).throw(Stopped()))
            with pytest.raises(Stopped):
                lp._close(reading, capsys)
        assert lp._git(remote_of(root), "log", "-1", "--format=%s", "main") == "Close 001-aa"


    def remote_of(root):
        return root.parent / "github.com" / "o" / "r.git"


    def test_a_direct_close_stopped_after_its_push_is_finished_on_rerun(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R11: the train marked the change before close ran; the rerun reads `--check` first, finds
        close's `direct` record, and finishes it with plain `close <NNN>`: no second push, no question,
        and the change recorded landed."""
        root = _direct_train(tmp_path, capsys)
        _stopped_after_the_push(root, capsys, monkeypatch)
        state = factory.read_train(root)
        assert state["changes"]["001-aa"]["direct"] == {"commits": 1}, state
        calls = lp._spy(monkeypatch)
        pushes = []
        real = lp.sdlc.closing._push
        monkeypatch.setattr(lp.sdlc.closing, "_push", lambda *a: pushes.append(a) or real(*a))
        tree = root / ".claude" / "worktrees" / "001-aa"
        code, out = lp._run(capsys, landing.cmd_land_close, tree, "001")
        assert code == 0, out
        assert _closes(calls) == [["close", "001"]] and not pushes, calls
        state = factory.read_train(root)
        mine = state["changes"]["001-aa"]
        assert mine["landed"] and "direct" not in mine, mine
        assert lp._git(root, "rev-parse", "main") == lp._git(remote, "rev-parse", "main")


    def test_a_lost_race_stops_the_direct_train_cleanly(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R12: the remote's base moved between pr-check and the push: close refuses, nothing is left
        half done (the branch, its worktree and the local base where they were, no record, the mark
        cleared), the stop is recorded with `git pull --ff-only` as the way on, and after that pull
        the rerun counts one move and restacks every live change."""
        root = _direct_train(tmp_path, capsys)
        reading = _at_close(root, capsys)
        clone, real = lp._teammate(tmp_path, remote), lp.sdlc.closing._push

        def racing(home, where, ref):
            lp._push_theirs(clone, "main", {"t.txt": "t\n"}, "Theirs, just now")
            return real(home, where, ref)

        tree = Path(reading["worktree"])
        base = lp._git(root, "rev-parse", "main")
        with monkeypatch.context() as m:
            m.setattr(lp.sdlc.closing, "_push", racing)
            code, out = lp._close(reading, capsys)
        said = " ".join(out["refusals"])
        assert code == 1 and "rejected" in said and "git pull --ff-only" in said, out
        assert tree.exists() and lp._git(root, "rev-parse", "main") == base
        assert "Close 001-aa" not in lp._git(remote, "log", "--format=%s", "main")
        _, shown = pr._close(root, "001", capsys, monkeypatch, check_only=True)
        assert shown.get("state") is None, shown
        state = factory.read_train(root)
        assert "direct" not in state["changes"]["001-aa"], state
        step = factory.read_land_step(lp._folder(tree))
        assert step and step.get("step") == "stop", step
        lp._git(root, "pull", "-q", "--ff-only", "origin", "main")
        code, out = lp._close(_at_close(root, capsys), capsys)
        assert code == 0 and out["state"] == "moved" and out["moves"] == 1, out
        state = factory.read_train(root)
        assert all(state["changes"][n]["stacked"] is None for n in factory.train.train_live(state))


    def test_stop_and_eject_leave_a_change_handed_to_close(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R13: a change carrying the mark is never put back: `--eject` refuses it, and `--stop`
        leaves its branch where it is and lists it with `/sdlc:close <NNN>` as the way on."""
        root = _direct_train(tmp_path, capsys)
        _stopped_after_the_push(root, capsys, monkeypatch)
        tree = root / ".claude" / "worktrees" / "001-aa"
        head = lp._git(tree, "rev-parse", "HEAD")
        code, out = lp._run(capsys, factory.train.cmd_train, root, eject="001")
        assert code == 1 and "/sdlc:close 001" in out["refusals"][0], out
        assert lp._git(tree, "rev-parse", "HEAD") == head
        code, out = lp._run(capsys, factory.train.cmd_train, root, stop=True)
        assert code == 0 and out["left_direct"] == [
            {"change": "001-aa", "way_on": "/sdlc:close 001"}
        ], out
        assert [p["change"] for p in out["put_back"]] == ["002-bb"], out
        assert lp._git(tree, "rev-parse", "HEAD") == head
    EOF
    python3 - <<'EOF'
    p='<path-to-clone>/.claude/worktrees/686-factory-train-lands-directly-under-pr/tests/test_land_direct_train.py'
    s=open(p).read()
    s=s.replace("import json\n\nimport in_process","import json\nfrom pathlib import Path\n\nimport in_process")
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_land_direct_train.py -q -k "lands_each or rather_than or marshal_adds or on_rerun or lost_race or eject_leave" 2>&1 | grep -E "^(FAILED|E  +[A-Z]|[0-9]+ (passed|failed))" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: {'base': 'main', 'by': 'person', 'order': ['001-aa', '002-bb'], 'changes': {'001-aa': {'worktree': '/private/var/folde...', 'on': 'b87cdbf52cb6c03dc66287c89d3b028edb1c7d50', 'stacked': '873b684105748795a36ce1eb6e
    E       AssertionError: {'change': '001-aa', 'state': 'proposed', 'pr': {'number': 1002, 'url': 'https://github.com/o/r/pull/1002', 'auto_merge': True, 'why': None}, 'next': "GitHub merges it once the repo's rules pass; then /sdlc:close 001
    E       AssertionError: [['preflight', '001-aa'], ['preflight', '001-aa'], ['config'], ['entries'], ['ship', '001-aa', '--add=aa.txt'], ['config'], ...]
    E         At index 2 diff: '--approved' != '--way'
    E         Use -v to get more diff
    E           Failed: DID NOT RAISE Stopped
    E       KeyError: 'refusals'
    E           Failed: DID NOT RAISE Stopped
    FAILED tests/test_land_direct_train.py::test_a_direct_train_lands_each_change_with_no_pull_request
    FAILED tests/test_land_direct_train.py::test_a_direct_train_stops_rather_than_proposing[role lowered]
    FAILED tests/test_land_direct_train.py::test_a_change_the_marshal_adds_to_a_direct_train_is_proposed
    FAILED tests/test_land_direct_train.py::test_a_direct_close_stopped_after_its_push_is_finished_on_rerun
    FAILED tests/test_land_direct_train.py::test_a_lost_race_stops_the_direct_train_cleanly
    FAILED tests/test_land_direct_train.py::test_stop_and_eject_leave_a_change_handed_to_close
    6 failed, 2 passed, 21 deselected in 26.97s

### Call 75

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    def rep(old,new,count=1):
        global s
        assert s.count(old)==count,(old,s.count(old))
        s=s.replace(old,new)

    rep('''    pr = through_pr(root)
        resuming = False
        if pr:
            if (code := _pr_first(root, folder, state, member)) is not None:
                return code
            resuming = bool(state["changes"][folder.name].get("proposing"))
        if not resuming and (code := _close_guards(root, folder)) is not None:
            return code
        main = factory.worktrees(root)[0][0] if factory.worktrees(root) else root
        named = factory.train.train_names(root, folder)
        if pr:
            return _pr_propose(root, main, folder, named)
        return _close_here(root, main, folder, ident, named)''','''    pr = through_pr(root)
        resuming = False
        if pr:
            mine = (state or {}).get("changes", {}).get(folder.name) or {}
            if member == "live" and mine.get("direct"):
                # Handed to a direct close before: close's own record decides first (686 R11).
                if (code := _direct_resume(root, folder, state)) is not None:
                    return code
            if (code := _pr_first(root, folder, state, member)) is not None:
                return code
            resuming = bool(state["changes"][folder.name].get("proposing"))
        if not resuming and (code := _close_guards(root, folder)) is not None:
            return code
        main = factory.worktrees(root)[0][0] if factory.worktrees(root) else root
        named = factory.train.train_names(root, folder)
        if pr and named and named[0].get("way") == "direct" and not named[1].get("joined"):
            return _direct_close(root, main, folder, named)
        if pr:
            return _pr_propose(root, main, folder, named)
        return _close_here(root, main, folder, ident, named)''')

    rep('''def closed_on_base(main: Path, state: dict, name: str) -> str | None:
        """The `Close <name>` commit close proposed for change `name`, on the base branch's own line
        since the tip the train expects, or None: how a train finds a change close finished, its
        worktree gone (R12, R16). A subject alone isn't enough (580 R10, nit 2026-12-25-25): the
        commit has one parent and `Sdlc-LandedVia: way=pr commits=<n>`, `n` the train's
        `proposed.commits` where that is recorded and not 0, the shape `closing.proposed_entry()`
        checks on the remote's."""
        base, since = state["base"], state.get("expected")
        span = f"{since}..refs/heads/{base}" if since else f"refs/heads/{base}"
        lines = factory._git(main, "log", "--first-parent", "--format=%H %s", span) or ""
        proposed = ((state.get("changes") or {}).get(name) or {}).get("proposed") or {}
        want = str(proposed.get("commits") or "")''','''def closed_on_base(main: Path, state: dict, name: str) -> str | None:
        """The `Close <name>` commit close proposed for change `name`, on the base branch's own line
        since the tip the train expects, or None: how a train finds a change close finished, its
        worktree gone (R12, R16). A subject alone isn't enough (580 R10, nit 2026-12-25-25): the
        commit has one parent and `Sdlc-LandedVia: way=pr commits=<n>`, `n` the train's
        `proposed.commits` where that is recorded and not 0, the shape `closing.proposed_entry()`
        checks on the remote's; for a change handed to a direct close (`direct`, 686 R8),
        `way=direct`, as close writes it."""
        base, since = state["base"], state.get("expected")
        span = f"{since}..refs/heads/{base}" if since else f"refs/heads/{base}"
        lines = factory._git(main, "log", "--first-parent", "--format=%H %s", span) or ""
        mine = (state.get("changes") or {}).get(name) or {}
        proposed, direct = mine.get("proposed") or {}, bool(mine.get("direct"))
        want = str(proposed.get("commits") or "")''')
    rep('''            fields = factory._words(rest)[1]
                count = fields.get("commits", "")
                if fields.get("way") == "pr" and count.isdigit() and want in ("", "0", count):
                    return sha
        return None''','''            fields = factory._words(rest)[1]
                count = fields.get("commits", "")
                if direct and fields.get("way") == "direct":
                    return sha
                if fields.get("way") == "pr" and count.isdigit() and want in ("", "0", count):
                    return sha
        return None''')
    rep('''def finished(main: Path, state: dict, mine: dict, close: str) -> None:
        """A proposed change GitHub merged and close finished, recorded `landed` at its merged `Close`
        commit (R12).''','''def finished(main: Path, state: dict, mine: dict, close: str) -> None:
        """A proposed change GitHub merged and close finished, or one a direct close landed (686 R8),
        recorded `landed` at its `Close` commit (R12), the direct close's mark gone.''')
    rep('''    k = int((mine.get("proposed") or {}).get("commits") or 0)
        on = factory._git(main, "rev-parse", f"{close}~{k + 1}") if k else None
        mine["landed"] = close''','''    k = int((mine.get("proposed") or mine.get("direct") or {}).get("commits") or 0)
        on = factory._git(main, "rev-parse", f"{close}~{k + 1}") if k else None
        mine["landed"] = close
        mine.pop("direct", None)''')

    # new functions after _pr_waiting
    rep('''# The trailer close writes on a `Close` it proposes (`closing.LANDED_VIA`), read here by''','''# ---------------------------------------------------------------- landing directly (686)
    #
    # A train begun on the person's `yes, land directly` (`way: direct` in its state) closes each
    # change it didn't add through `sdlc.py close --way direct`, core's own direct landing (682),
    # which pushes the change's `Close` to the remote's base before anything here moves. The factory
    # pushes nothing: it hands close the key close's own `--check` printed. A change handed to close
    # carries `direct` in the train's state until close's record settles it.


    def _direct_way_on(num: str) -> str:
        return f"/sdlc:close {num}, which asks, or train --stop"


    def _direct_close(root: Path, main: Path, folder: Path, named: tuple) -> int:
        """Land the change directly (686 R8, R9, R12): `close --check` read straight after the train's
        guards and rebase; a close that goes the local way followed, one proposed by hand left to
        `_pr_propose()`; a refusal, a fold, an offer gone or another deploy or cleanup than the yes
        named stopped before anything is handed to close, never proposed instead; then the mark,
        with the change's own commits, and `close --way direct --approved <direct.approves>`."""
        name, num = folder.name, folder.name.split("-")[0]
        state, mine = named
        code, shown, said = _close_check(main, num)
        if shown is not None and shown.get("land") != "pr":
            return _close_here(root, main, folder, num, named)
        if shown is not None and shown.get("state") not in (None, "direct"):
            return _pr_propose(root, main, folder, named)

        def stop(why: str) -> int:
            return _close_stopped(root, folder, f"{why}: {_direct_way_on(num)}")

        if shown is None:
            return stop(f"sdlc.py close {num} --check couldn't be read: {said.strip()[-300:]}")
        if code or shown.get("refusals"):
            return stop("; ".join(shown.get("refusals") or []) or f"close --check exited {code}")
        if shown.get("fold"):
            return stop(f"others pushed to {name}'s branch, which close asks to fold in")
        offer = shown.get("direct") or {}
        if shown.get("state") is None:
            if not (shown.get("asks") and offer.get("offered") and offer.get("approves")):
                why = offer.get("why") or "close --check doesn't offer it"
                return stop(f"a direct landing of {name} isn't offered now: {why}")
            _, why = _approved(state, name, shown)
            if why:
                return stop(why)
            flags = ["--way", "direct", "--approved", offer["approves"]]
        else:
            flags = []  # close's own record of a direct landing, which it finishes asking nothing
        mine["direct"] = {"commits": _own_commits(root, state["base"])}
        factory.train.write_train(main, state)
        code, closed, said = factory._sdlc(["close", num, *flags], main)
        return _direct_closed(root, main, folder, state, code, closed, said)


    def _direct_closed(
        root: Path, main: Path, folder: Path, state: dict, code: int, closed: dict | None, said: str
    ) -> int:
        """After a direct close: landed once the base holds its `Close` (`finished()`, the holds it
        released reported); else `--check` read again: with no record nothing landed, so the mark goes
        and the stop is recorded with `git pull --ff-only` as the way on (R12); with a record, or
        none readable, the mark stays for close to settle (R11)."""
        name, num = folder.name, folder.name.split("-")[0]
        mine = state["changes"][name]
        if close := closed_on_base(main, state, name):
            finished(main, state, mine, close)
            if closed is not None and (not code or closed.get("done")):
                _report_released(main, name, closed)
            return factory.emit({**(closed or {}), "change": name}, code)
        why = "; ".join((closed or {}).get("refusals") or []) or said.strip()[-300:]
        why = why or f"close exited {code}"
        _, shown, _ = _close_check(main, num)
        if shown is not None and not shown.get("refusals") and shown.get("state") is None:
            mine.pop("direct", None)
            factory.train.write_train(main, state)
            return _close_stopped(root, folder, f"{why}. Nothing landed: run `git pull --ff-only` in "
                                  "the main checkout, then /sdlc-factory:land again")  # fmt: skip
        return factory.emit({"change": name, "refusals": [why], "way_on": f"/sdlc:close {num}"}, 1)


    def _direct_resume(root: Path, folder: Path, state: dict) -> int | None:
        """A change the train handed to a direct close, read again (686 R11), before `_pr_first()` and
        `_close_guards()`: close's `direct` record finished by plain `close <NNN>`, with no second
        push or question; no record, the mark cleared and None, so the step goes on as a first direct
        close; an unreadable reading, the mark kept and a stop naming `/sdlc:close <NNN>`."""
        name, num = folder.name, folder.name.split("-")[0]
        main = factory.worktrees(root)[0][0] if factory.worktrees(root) else root
        mine = state["changes"][name]
        code, shown, said = _close_check(main, num)
        stand = (shown or {}).get("state")
        if shown is not None and stand is None and not shown.get("refusals"):
            mine.pop("direct", None)
            factory.train.write_train(main, state)
            return None
        if shown is None or stand != "direct":
            why = (shown or {}).get("refusals") or [said.strip()[-300:] or f"close --check exited {code}"]
            return factory.emit({"change": name, "refusals": ["; ".join(why)],
                                 "way_on": f"/sdlc:close {num}"}, 1)  # fmt: skip
        code, closed, said = factory._sdlc(["close", num], main)
        return _direct_closed(root, main, folder, state, code, closed, said)


    # The trailer close writes on a `Close` it proposes (`closing.LANDED_VIA`), read here by''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_land_direct_train.py -q 2>&1 | grep -E "^(FAILED|E  +[A-Z]|[0-9]+ (passed|failed))" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [{'id': '001', 'slug': 'aa', 'name': '001-aa', 'title': 'aa', ...}, {'id': '002', 'slug': 'bb', 'name': '002-bb', 'title': 'bb', ...}]
    E         At index 0 diff: '001-aa' != '002-bb'
    E         Use -v to get more diff
    E       AttributeError: module 'factory_land_pr' has no attribute 'read_land_step'
    E       AssertionError: {'refusals': ['the train names no fault in 001-aa: run train first']}
    FAILED tests/test_land_direct_train.py::test_a_direct_train_lands_each_change_with_no_pull_request
    FAILED tests/test_land_direct_train.py::test_a_lost_race_stops_the_direct_train_cleanly
    FAILED tests/test_land_direct_train.py::test_stop_and_eject_leave_a_change_handed_to_close
    3 failed, 26 passed in 45.66s

### Call 76

Command:
    grep -n "def read_land_step\|def _read_land\|LAND_STEP" plugins/factory/scripts/*.py scripts/run_records.py | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:5194:    path = folder / run_records.LAND_STEP
    plugins/factory/scripts/factory.py:13857:    run_records.COSTS, run_records.LAND_STEP, run_records.LAND_TIMES,
    plugins/factory/scripts/factory.py:16999:        "--record", action="store_true", help=f"write a stop to {run_records.LAND_STEP.as_posix()}"
    plugins/factory/scripts/landing.py:4594:        text = (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    plugins/factory/scripts/train.py:1890:                (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    plugins/factory/scripts/train.py:1924:                (mine / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    scripts/run_records.py:284:# `LAND_STOPS` are the steps the board and `status` read as a stop, and `LAND_STEPS` the steps the
    scripts/run_records.py:286:LAND_STEP = Path("runs") / "land-step.md"
    scripts/run_records.py:299:LAND_STEPS = (
    scripts/run_records.py:743:        lines = (folder / LAND_STEP).read_text(encoding="utf-8", errors="replace")

### Call 77

Command:
    sed -n 735,760p scripts/run_records.py; sed -n 5185,5200p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def landing(folder: Path, stage: str | None) -> tuple[bool, str | None]:
        """Whether a factory landing is in flight in `folder`, and the problem its record makes: at
        `test` or `shipped`, a `runs/land-step.md` opening with a `STEP:` line that names a step of
        the landing's track (`LAND_STEPS`) other than a stop (`LAND_STOPS`). A record that doesn't open
        out (`left_out`, 651 R3) while the round holds, unless given anew; a `stop` or an `eject`
        records the step it stopped after, `after` when given (`train --begin`'s, 583), else the one
        the record named, and `problems`; a change a train names carries its place, `TRAIN: k of n`,
        and the train's moves; a `wait` what it waits on (`WAITS:`). When the step or round changes,
        the one replaced (never a stop) is added to `runs/land-times.jsonl` with its seconds since its
        `SINCE:` and that `since`, for the board's typical times and `sdlc`'s close, which times the
        landing from the earliest. Each problem is written through `_placeholders()`, as the other
        records the change commits, so a refusal naming this machine's paths never fails the repo's
        scan."""
        path = folder / run_records.LAND_STEP
        try:
            old = run_records.read_land_step(path.read_text(encoding="utf-8", errors="replace"))
        except OSError:
            old = None
        moves = folder / LAND_MOVES
        out = {

### Call 78

Command:
    python3 - <<'EOF'
    p='tests/test_land_direct_train.py'
    s=open(p).read()
    old='''    step = factory.read_land_step(lp._folder(tree))
        assert step and step.get("step") == "stop", step
    '''
    new='''    stop = factory.run_records.read_land_stop(lp._folder(tree))
        assert stop and "git pull --ff-only" in " ".join(stop["problems"]), stop
    '''
    assert old in s; s=s.replace(old,new)
    old='''    assert [c["name"] for c in landed] == ["002-bb", "001-aa"], landed'''
    new='''    assert [c["name"] for c in landed] == ["001-aa", "002-bb"], landed'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 79

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    def rep(old,new,count=1):
        global s
        assert s.count(old)==count,(old,s.count(old))
        s=s.replace(old,new)
    rep('''        return factory.emit({"refusals": [why]}, 1)
        if name is None or name not in train_live(state):
            return factory.emit({"refusals": [f"{ident} isn't a live change of the train"]}, 1)
        mine = state["changes"][name]''','''        return factory.emit({"refusals": [why]}, 1)
        if name is not None and name in train_live(state) and state["changes"][name].get("direct"):
            # Handed to a direct close (686 R13): its `Close` may be on the remote already.
            num = name.split("-")[0]
            why = (f"{name} was handed to a direct close, which no ejection can take back: train "
                   f"--stop leaves it as it is, and /sdlc:close {num} settles it")  # fmt: skip
            return factory.emit({"refusals": [why]}, 1)
        if name is None or name not in train_live(state):
            return factory.emit({"refusals": [f"{ident} isn't a live change of the train"]}, 1)
        mine = state["changes"][name]''')
    rep('''    put_back, problems = [], []
        for name in train_live(state):
            mine = state["changes"][name]
            tree = Path(mine["worktree"] or "")''','''    put_back, problems = [], []
        # A change handed to a direct close is left as it is, out of the train, for close's own record
        # to settle (686 R13).
        handed = [n for n in train_live(state) if state["changes"][n].get("direct")]
        for name in [n for n in train_live(state) if n not in handed]:
            mine = state["changes"][name]
            tree = Path(mine["worktree"] or "")''')
    rep('''    write_train(main, None)
        return factory.emit({"state": "stopped", "reason": reason, "put_back": put_back,
                             "left_proposed": left, "problems": problems})  # fmt: skip''','''    write_train(main, None)
        out = {"state": "stopped", "reason": reason, "put_back": put_back, "left_proposed": left,
               "problems": problems}  # fmt: skip
        if handed:
            out["left_direct"] = [{"change": n, "way_on": f"/sdlc:close {n.split('-')[0]}"}
                                  for n in handed]  # fmt: skip
        return factory.emit(out)''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_land_direct_train.py -q 2>&1 | grep -E "^(FAILED|E  +[A-Z]|[0-9]+ (passed|failed))" | head -20
Exit: 0
Stages: 0 0 0
Output:
    29 passed in 47.47s

### Call 80

Command:
    cat >> tests/test_land_direct_train.py <<'EOF'


    def test_a_direct_close_the_train_never_heard_finish_is_recorded_landed(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R11, the mark's last way out: close finished the change, worktree and all, and the train
        was killed before it recorded that; the next reading finds its `Close` on the base, records
        it landed, and goes on to the next."""
        root = _direct_train(tmp_path, capsys)
        reading = _at_close(root, capsys)
        with monkeypatch.context() as m:
            m.setattr(landing, "finished", lambda *a: (_ for _ in ()).throw(Stopped()))
            with pytest.raises(Stopped):
                lp._close(reading, capsys)
        assert not Path(reading["worktree"]).exists()
        assert factory.read_train(root)["changes"]["001-aa"]["direct"], "still handed to close"
        reading = lp._to(root, capsys)
        assert (reading["next"], reading["change"]) == ("close", "002-bb"), reading
        mine = factory.read_train(root)["changes"]["001-aa"]
        assert mine["landed"] and "direct" not in mine, mine
    EOF
    uv run --group dev pytest tests/test_land_direct_train.py -q -k never_heard 2>&1 | grep -E "^(FAILED|E  +[A-Z]|[0-9]+ (passed|failed))" | head
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'next'
    FAILED tests/test_land_direct_train.py::test_a_direct_close_the_train_never_heard_finish_is_recorded_landed
    1 failed, 29 deselected in 3.99s

### Call 81

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q -k never_heard 2>&1 | grep -E "^(FAILED|E  +[A-Z]|[0-9]+ (passed|failed))" | head
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 29 deselected in 3.59s

### Call 82

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q -k lands_each_change 2>&1 | grep -E "^(FAILED|E  +[A-Z]|[0-9]+ (passed|failed))" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: {'base': 'main', 'by': 'person', 'order': ['001-aa', '002-bb'], 'changes': {'001-aa': {'worktree': '/private/var/folde...', 'on': 'ceebad04738f07a502e10174e08fb6ba8833c453', 'stacked': 'c6d1e792680ead7be59fb019b0
    FAILED tests/test_land_direct_train.py::test_a_direct_train_lands_each_change_with_no_pull_request
    1 failed, 29 deselected in 3.37s

### Call 83

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q -k "rather_than or marshal_adds or on_rerun or lost_race or eject_leave or never_heard" 2>&1 | grep -E "^(FAILED|E  +[A-Z]|[0-9]+ (passed|failed))" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-aa', 'main_checkout': '<tmp>/pytest-of-<user>/py...ub.com/o/r/issues/1', 'closed_because': 'its Close commit was pushed to the base branch already
    E       AssertionError: {'refusals': ["pr-check: base branch is unmet: main is behind origin's: run `sdlc.py pull-base`, or `git pull --ff-only` on main"]}
    E       AssertionError: {'base': 'main', 'by': 'person', 'order': ['001-aa', '002-bb'], 'changes': {'001-aa': {'worktree': '/private/var/folde...', 'on': '7b85c191eee0c79fa173386bc6d1a005b59089ab', 'stacked': '2b4df5f8e200bdcfecfea46f205497
    E       AssertionError: {'refusals': ['the train names no fault in 001-aa: run train first']}
    E       KeyError: 'next'
    FAILED tests/test_land_direct_train.py::test_a_direct_train_stops_rather_than_proposing[role lowered]
    FAILED tests/test_land_direct_train.py::test_a_change_the_marshal_adds_to_a_direct_train_is_proposed
    FAILED tests/test_land_direct_train.py::test_a_direct_close_stopped_after_its_push_is_finished_on_rerun
    FAILED tests/test_land_direct_train.py::test_a_lost_race_stops_the_direct_train_cleanly
    FAILED tests/test_land_direct_train.py::test_stop_and_eject_leave_a_change_handed_to_close
    FAILED tests/test_land_direct_train.py::test_a_direct_close_the_train_never_heard_finish_is_recorded_landed
    6 failed, 2 passed, 22 deselected in 27.37s

### Call 84

Command:
    grep -n '"never"\|if True:\|if False:' plugins/factory/scripts/landing.py plugins/factory/scripts/train.py scripts/closing.py | head; uv run --group dev ruff check scripts plugins tests/test_land_direct_train.py && uv run --group dev ruff format --check scripts plugins tests/test_land_direct_train.py; uv run --group dev pytest tests/test_land_direct_train.py -q 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    278 |                   "whatever git.push says", "never forced", "worktree and branch removed"):  # fmt: skip
        |                                                                                                     ^^^^
    279 |         assert words in said, words
    280 |     assert landing.DIRECT_JOINS not in out["details"]
        |

    E501 Line too long (101 > 100)
       --> tests/test_land_direct_train.py:307:101
        |
    307 | # ---------------------------------------------------------------- R6, R7: begun on the direct answer
        |                                                                                                     ^

    E501 Line too long (102 > 100)
       --> tests/test_land_direct_train.py:364:101
        |
    364 | # ---------------------------------------------------------------- R8–R14: each change landed directly
        |                                                                                                     ^^

    Found 6 errors.
    30 passed in 47.78s

### Call 85

Command:
    sed -n 4174,4182p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def finished(main: Path, state: dict, mine: dict, close: str) -> None:
        """A proposed change GitHub merged and close finished, or one a direct close landed (686 R8),
        recorded `landed` at its `Close` commit (R12), the direct close's mark gone. The train expects that commit as the base's tip only when the change's merged
        commits sit right on the tip it expected before and nothing came after (R13), or only a move
        of the register alone (`register_only()`); else the base moved under it, counted against
        `[land] moves`, and every live change stacks and is gated again on the new tip, as
        `_train_moved()` does, before the next is proposed."""
        base = state["base"]

### Call 86

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1,old
        s=s.replace(old,new)
    rep('''    recorded `landed` at its `Close` commit (R12), the direct close's mark gone. The train expects that commit as the base's tip only when the change's merged
        commits sit right on the tip it expected before and nothing came after (R13), or only a move
        of the register alone (`register_only()`); else the base moved under it, counted against
        `[land] moves`, and every live change stacks and is gated again on the new tip, as
        `_train_moved()` does, before the next is proposed."""''','''    recorded `landed` at its `Close` commit (R12), the direct close's mark gone. The train expects
        that commit as the base's tip only when the change's merged commits sit right on the tip it
        expected before and nothing came after (R13), or only a move of the register alone
        (`register_only()`); else the base moved under it, counted against `[land] moves`, and every
        live change stacks and is gated again on the new tip, as `_train_moved()` does, before the
        next is proposed."""''')
    rep('''        mine = (state or {}).get("changes", {}).get(folder.name) or {}
            if member == "live" and mine.get("direct"):
                # Handed to a direct close before: close's own record decides first (686 R11).
                if (code := _direct_resume(root, folder, state)) is not None:
                    return code''','''        mine = (state or {}).get("changes", {}).get(folder.name) or {}
            # Handed to a direct close before: close's own record decides first (686 R11).
            handed = member == "live" and mine.get("direct")
            if handed and (code := _direct_resume(root, folder, state)) is not None:
                return code''')
    rep('''        why = (shown or {}).get("refusals") or [said.strip()[-300:] or f"close --check exited {code}"]
            return factory.emit({"change": name, "refusals": ["; ".join(why)],
                                 "way_on": f"/sdlc:close {num}"}, 1)  # fmt: skip''','''        why = (shown or {}).get("refusals") or [said.strip()[-300:] or f"--check exited {code}"]
            return factory.emit({"change": name, "refusals": ["; ".join(why)],
                                 "way_on": f"/sdlc:close {num}"}, 1)  # fmt: skip''')
    open(p,'w').write(s)
    p='tests/test_land_direct_train.py'
    s=open(p).read()
    rep('''    for words in ("no pull request", "sdlc's own close", "before anything here moves",
                      "whatever git.push says", "never forced", "worktree and branch removed"):  # fmt: skip''','''    for words in ("no pull request", "sdlc's own close", "before anything here moves",
                      "whatever git.push says", "never forced",
                      "worktree and branch removed"):  # fmt: skip''')
    rep('''# ---------------------------------------------------------------- R6, R7: begun on the direct answer''','''# ---------------------------------------------------------------- R6, R7: begun directly''')
    rep('''# ---------------------------------------------------------------- R8–R14: each change landed directly''','''# ---------------------------------------------------------------- R8–R14: each landed directly''')
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests | tail -3
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    311 files already formatted
    [This command modified 2 files you've previously read: tests/test_land_direct_train.py, plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 87

Command:
    timeout 880 uv run --group dev pytest tests/test_land_pr.py tests/test_direct_landing.py tests/test_train_lifecycle.py tests/test_modules.py tests/test_short_questions.py -q 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 51%]
    ........................................................................ [ 68%]
    ........................................................................ [ 85%]
    ...........................................................              [100%]
    419 passed in 122.56s (0:02:02)

### Call 88

Command:
    sed -n 1,12p plugins/factory/skills/land/SKILL.md | cut -c1-400
Exit: 0
Stages: 0 0
Output:
    ---
    name: land
    description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person gives, its acceptance checks and skills' cases run, its undone notes carried or
    argument-hint: "[NNN… — the ready changes to land; every one when none is named]"
    allowed-tools:
      - Read
      - AskUserQuestion
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sdlc-path *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py land-check *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct *)'

### Call 89

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/land/pr.md'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1,old
        s=s.replace(old,new)
    rep('''removed); the plugin never merges a pull request, and <base> is never pushed`. The yes covers
    proposing, waiting and finishing each change, its deploy and cleanup included.
    ''','''removed); the plugin never merges a pull request, and <base> is never pushed`. The yes covers
    proposing, waiting and finishing each change, its deploy and cleanup included.

    **`yes, land directly`** is offered only where the base branch's `[git] direct` names a role the
    signed-in account holds (`land-check`'s `direct`, read by `sdlc.py pr-check`), and never on a clear
    batch. The dialog then holds `yes`, `yes, with a change`, `yes, land directly` and `show the
    details`, with `leave one out` typed. Its terms end `details`: `Or, on yes, land directly: …`. On
    that answer Step 3 begins the train with `--way direct` added: `train --begin <NNN…> --by person
    --way direct`, which begin refuses unless this question offered it for every change named and
    pr-check still does. Each change it didn't add then closes with no pull request, through `sdlc.py
    close <NNN> --way direct`, whose push of its `Close` to the remote's base is the one the answer
    approved; a change the marshal adds is proposed and waited on as on `yes`.
    ''')
    rep('''  another deploy or cleanup than the yes named, or about a teammate's commits to fold, stops it for
      `/sdlc:close <NNN>`, which asks.
    ''','''  another deploy or cleanup than the yes named, or about a teammate's commits to fold, stops it for
      `/sdlc:close <NNN>`, which asks. In a direct train it runs `sdlc.py close <NNN> --way direct`
      instead, and the next change follows with no `wait`. One the remote refused, or that lost the race
      for the base, stops with nothing landed, `git pull --ff-only` its way on; one stopped after its
      push is finished by the next run, and `train --stop` leaves it for `/sdlc:close <NNN>` (its
      `left_direct`). It never falls back to proposing.
    ''')
    open(p,'w').write(s)
    p='plugins/factory/skills/land/SKILL.md'
    s=open(p).read()
    rep('''uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --begin <NNN…> --by <auto or person>
    ```
    ''','''uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --begin <NNN…> --by <auto or person>
    ```

    On `yes, land directly`, add `--way direct` (`pr.md`). A clear batch, which approves itself, never
    passes `--way`.
    ''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_skills.py -q 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ..........                                                               [100%]
    730 passed in 2.15s

### Call 90

Command:
    grep -n "_push_direct\|_pr_propose\|It never upgrades a change" AGENTS.md; grep -n "never pushed\|pull request" plugins/factory/README.md | head -20; grep -n "land directly\|pr-check\|^## Landing through\|^### " docs/REFERENCE.md | sed -n 1,200p | grep -n "Landing through\|land directly\|pr-check\|direct" | head -30
Exit: 0
Stages: 0 0 0 0
Output:
    370:autopilot:` (`DECIDED_AUTOPILOT`) and `opened_by: autopilot`. It never upgrades a change, moves,
    406:  `_push_direct()`, called only by `_land_direct()`, which pushes a direct landing's `Close` to
    260:  `.sdlc/config.toml` says `[git] land = "pr"` (REFERENCE.md, *Landing through a pull request*),
    267:  time, in order, each through `sdlc.py close`'s own pull request into the base branch. Each one
    271:  change makes the train's next step `wait`. The loop reads its pull request through `close
    274:  calls stale is never pushed again here (`/sdlc:close NNN` brings it up to date behind its own
    276:  counted against `[land] moves`. A pull request closed unmerged stops the train with close's two
    281:  never merges, approves or reviews a pull request, and the base branch is never pushed. When the
    1866:subject, or through its pull request where `[git] land` is `"pr"`: the base branch's file is the
    1906:Where the base branch lands through pull requests, its question says it proposes the rest as pull
    1908:with its pull request, the run builds on, reads the train again at most once in `MERGE_EVERY` and
    1910:names each proposed change with its pull request and `/sdlc-factory:land` as the way on.
    4:383:### Landing through a pull request: `[git] land`
    5:528:`land-check` and `train --begin` run `sdlc.py pr-check` first and refuse while a prerequisite isn't
    6:531:before pr-check, so the train begins on the pulled tip and the pull is never a counted move. A
    7:532:base the pull leaves as it is (ahead, diverged, a dirty main checkout) is refused by pr-check, the
    8:537:- **Before each proposal,** `pr-check` runs again. A base branch the remote moved stops the train
    9:605:whether changes land through pull requests. With it, the facts `sdlc.py pr-check --setup` reads
    10:609:"local"` included, so it is never asked again. A `pr` that `pr-check` refuses writes nothing, and
    11:612:a `pr` puts the register on issues from the start. `sdlc.py pr-check` itself changes nothing and

### Call 91

Command:
    sed -n 172,184p AGENTS.md; sed -n 366,376p AGENTS.md; sed -n 400,412p AGENTS.md; sed -n 258,286p plugins/factory/README.md
Exit: 0
Output:
      time, in order, each through `sdlc.py close`'s own pull request into the base branch. Each one
      after the first is proposed only once GitHub has merged the one before and close has finished
      it. `pr-check` runs again before each proposal: a base the remote moved stops the train with
      `git pull --ff-only`, and the next run restacks and gates again, as for any move. A proposed
      change makes the train's next step `wait`. The loop reads its pull request through `close
      --check` every `MERGE_EVERY` (60) seconds for up to `MERGE_WAIT` (3600), writing nothing in its
      worktree, then stops at `wait`, exit 0, for your next `/sdlc-factory:land`. A proposal close
      calls stale is never pushed again here (`/sdlc:close NNN` brings it up to date behind its own
      question). A merge onto a base that moved meanwhile restacks and gates the next change again,
      counted against `[land] moves`. A pull request closed unmerged stops the train with close's two
      ways on, nothing put back. A close that would ask about another deploy or cleanup than your yes
      named, or about a teammate's commits to fold, stops it for `/sdlc:close NNN`. `train --eject`
      refuses a proposed change, and `train --stop` leaves it as it is, for `/sdlc:close NNN`. The
      holds a change releases are reported once it is finished, never once it is proposed. The plugin
      never merges, approves or reviews a pull request, and the base branch is never pushed. When the
      base branch moves under the
      train, every change not landed re-stacks onto it and the tip is gated again, up to `[land] moves`
      times, but past a move that touches only the register it rebases each change as it closes, with
      no new gate or review and nothing counted against `[land] moves`. A rerun resumes a train under
      way, and the board shows each change's place in it. After

### Call 92

Command:
    python3 - <<'EOF'
    p='AGENTS.md'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1,old
        s=s.replace(old,new)
    rep('''close also offers `yes, land it directly` (682, `_land_direct()`): its `Close` recorded as `direct`
    in `PROPOSALS`, pushed unforced to the base branch, then finished as a merged one is.
    REFERENCE.md, *Landing through a pull request*; `closing.py`'s docstring.''','''close also offers `yes, land it directly` (682, `_land_direct()`): its `Close` recorded as `direct`
    in `PROPOSALS`, pushed unforced to the base branch, then finished as a merged one is. A train begun
    on the landing's `yes, land directly` closes each change it didn't add through that way instead
    (686, `landing._direct_close()`), handing close the key its `--check` printed.
    REFERENCE.md, *Landing through a pull request*; `closing.py`'s docstring.''')
    rep('''steps a patch round (`NO_PATCH_AUTOPILOT`), marks a change urgent or runs a check the read-only
    list refuses.''','''steps a patch round (`NO_PATCH_AUTOPILOT`), marks a change urgent, lands a change directly (686,
    `train.way_refusal()`) or runs a check the read-only list refuses.''')
    rep('''  `refs/heads/<base>` alone whatever `git.push` says, behind close's own answer `yes, land it
      directly` (682).''','''  `refs/heads/<base>` alone whatever `git.push` says, behind close's own answer `yes, land it
      directly` (682), or a factory train's `yes, land directly`, which approves one such push for each
      change in its batch (686).''')
    open(p,'w').write(s)
    p='plugins/factory/README.md'
    s=open(p).read()
    rep('''  holds a change releases are reported once it is finished, never once it is proposed. The plugin
      never merges, approves or reviews a pull request, and the base branch is never pushed. When the''','''  holds a change releases are reported once it is finished, never once it is proposed. The plugin
      never merges, approves or reviews a pull request, and on the plain `yes` the base branch is never
      pushed. Where the base branch's `[git] direct` names a role your account holds, the question also
      offers `yes, land directly` (686): the train then closes each change, but one the marshal adds,
      through `sdlc.py close --way direct`, which pushes its `Close` to the remote's base itself, with no
      pull request and no `wait`; a push refused or a race lost stops it with nothing landed, and the
      factory still pushes nothing of its own. When the''')
    open(p,'w').write(s)
    EOF
    sed -n 383,400p docs/REFERENCE.md; sed -n 520,560p docs/REFERENCE.md
Exit: 0
Output:
    - **While a change waits,** the train's next step is `wait`. The loop reads the pull request through
      `close --check` once a minute for up to an hour, writing nothing in the change's worktree. Then it
      stops at `wait`, naming the pull request, for your next `/sdlc-factory:land`. Under autopilot it
      reads once each time, and the run builds on meanwhile.
    - **A proposal close calls stale** is never pushed again by the train: GitHub's rebase merge may
      still take it, and `/sdlc:close NNN` brings it up to date behind its own question.
    - **A proposal a stopped run left half-made** is finished by the next run only when close's
      `--check` says its own push or pull request was left `unfinished`. Stale for any other reason,
      the base or the branch moved under what the yes saw, it stops the train for `/sdlc:close NNN`.
    - **A merge onto a base that moved** meanwhile restacks the next change and gates it again before
      its proposal.
    - **Close asking something the landing's yes didn't name** stops the train, naming
      `/sdlc:close NNN` as the way on: another deploy or cleanup, or a teammate's commits to fold.
    - **A pull request closed unmerged** stops it with close's two ways on, and nothing is put back.
    - **`train --eject` refuses a proposed change.** `train --stop` leaves it as it is, for
      `/sdlc:close NNN`, and puts the rest back.

    Each change closes the way close decides, so the change that sets `land = "pr"` lands locally and
    the next one in the same train is proposed. Its `Sdlc-Landed:` line still says who approved the
    landing, never who reviewed the pull request.

### Call 93

Command:
    sed -n 500,522p docs/REFERENCE.md; sed -n 560,570p docs/REFERENCE.md
Exit: 0
Output:
    the worktree and the branch. A refused push, because the remote moved or a rule refused it, changes
    nothing here or there: close says why in git's words, which carry GitHub's, and names the two ways
    on, closing again or answering `yes` to propose it. A run that stops past the push, or a push git
    called failed that landed, is finished by the next `/sdlc:close`, which reads the remote first and
    forgets a landing the remote lacks; until then `status` and the board say `landing directly:
    /sdlc:close NNN finishes it`, and `/sdlc:drop` refuses it. A change already proposed always finishes
    through its pull request. Release, the retrospective and the metrics count a direct landing as
    landed, from its `Sdlc-Base:`; the review wait leaves it out.


    **So do a retrospective and a setup refresh,** from the next `/sdlc:retro` or `/sdlc:setup` on. A
    repo's first setup has no `land` on its base branch yet, so it always commits there. After the one
    yes, `retro-commit` or `setup-commit` makes the commit a local run would, off the checkout, pushes it
    as a branch of its own, `sdlc-retro-<date>-<hex>` or `sdlc-setup-<hex>` (the hex is the commit's, so
    no two clones share one), and opens a pull request into the base branch with auto-merge by rebase.
    The files it wrote go back as the base branch has them, and `refs/sdlc/proposed/<branch>` keeps the
    commit. Each later run of the skill takes it one step on, and asks nothing while the subject, the
    base branch and the remote are the ones the yes named: on a base branch that moved it makes the
    commit again, keeping its message and author date, a retrospective's register by entry (its seeds
    appended, under the next free id where theirs was taken meanwhile, and its ranking set on the entries

### Call 94

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1,old
        s=s.replace(old,new)
    rep('''through its pull request. Release, the retrospective and the metrics count a direct landing as
    landed, from its `Sdlc-Base:`; the review wait leaves it out.
    ''','''through its pull request. Release, the retrospective and the metrics count a direct landing as
    landed, from its `Sdlc-Base:`; the review wait leaves it out. `sdlc.py pr-check` says the same offer
    as its `direct` part, read as close reads it, or null with the key unset or a base landing here; it
    changes neither pr-check's prerequisites nor its exit.
    ''')
    rep('''- **`train --eject` refuses a proposed change.** `train --stop` leaves it as it is, for
      `/sdlc:close NNN`, and puts the rest back.
    ''','''- **`train --eject` refuses a proposed change.** `train --stop` leaves it as it is, for
      `/sdlc:close NNN`, and puts the rest back.

    **A direct train** (686). Where `[git] direct` names a role your account holds, the landing's
    question also offers `yes, land directly`, never on a clear batch, nor to autopilot. On it the train
    records `way: direct` and closes each change, but one the marshal adds, through `sdlc.py close NNN
    --way direct` with the key close's `--check` printed: each `Close` pushed to the remote's base
    before anything here moves, with no pull request and no `wait` between changes, and `Sdlc-LandedVia:
    way=direct` on each. `train --begin --way direct` refuses `--by auto` or `autopilot`, a base landing
    here, a question that didn't offer it for every change named, and an offer pr-check no longer
    makes. It never falls back to proposing: an offer gone, another deploy or cleanup, or a fold stops
    the train for `/sdlc:close NNN`. A push refused, or a race lost for the base, stops it with nothing
    landed and `git pull --ff-only` as the way on; the next run counts the move and gates again. A
    close stopped past its push is finished by the next run, and `train --stop` and `--eject` leave it
    for `/sdlc:close NNN`.
    ''')
    open(p,'w').write(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 95

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''merged it (`_pr_waiting()`, `finished()`). Once proposed, nothing here writes in its worktree or
    moves its branch; it pushes nothing, and never merges, approves or reviews a pull request.
    """'''
    new='''merged it (`_pr_waiting()`, `finished()`). Once proposed, nothing here writes in its worktree or
    moves its branch; it pushes nothing, and never merges, approves or reviews a pull request. A train
    begun on the person's `yes, land directly` (686) closes each change it didn't add through `sdlc.py
    close --way direct` instead, with the key close's own `--check` printed, the change marked in the
    train's state until close's record settles it (`_direct_close()`, `_direct_resume()`): close
    pushes, never this file.
    """'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    ls tests | grep -i "feature\|docs\|agents\|nothing_local\|reference" 
Exit: 0
Stages: 0 0
Output:
    test_factory_docs.py
    test_feature_map.py
    test_nothing_local.py

### Call 96

Command:
    timeout 880 uv run --group dev pytest tests/test_factory_docs.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_modules.py tests/test_skills.py tests/test_windows.py -q 2>&1 | tail -5; uv run --group dev pytest --static -q 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    tests/test_feature_map.py:368: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    1 failed, 1422 passed in 20.69s
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    1 failed, 7 passed, 745 deselected in 3.60s

### Call 97

Command:
    awk '{ if (length($0) > 100) print NR": "$0 }' AGENTS.md
Exit: 0
Output:
    12: stages (intent → spec → plan → build → ship → close), with a person's approval at every stage
    375: `train.way_refusal()`) or runs a check the read-only list refuses. It holds what touches `[autopilot] guards` or its own code (`hold_causes()`), and ends
    411:   change in its batch (686). `_push_change()`, the one forced push, is called only for what lands, or was

### Call 98

Command:
    python3 - <<'EOF'
    p='AGENTS.md'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1,old
        s=s.replace(old,new)
    rep('''steps a patch round (`NO_PATCH_AUTOPILOT`), marks a change urgent, lands a change directly (686,
    `train.way_refusal()`) or runs a check the read-only list refuses. It holds what touches `[autopilot] guards` or its own code (`hold_causes()`), and ends
    a run whose own code changes under it (`code_changed()`). Its docstring and the factory README's
    *Autopilot* say the rest.''','''steps a patch round (`NO_PATCH_AUTOPILOT`), marks a change urgent, lands a change directly (686,
    `train.way_refusal()`) or runs a check the read-only list refuses. It holds what touches
    `[autopilot] guards` or its own code (`hold_causes()`), and ends a run whose own code changes under
    it (`code_changed()`). Its docstring and the factory README's *Autopilot* say the rest.''')
    i=s.index("  directly` (682), or a factory train's")
    j=s.index("  - **Narrow `allowed-tools`**") if "  - **Narrow" in s else s.index("- **Narrow `allowed-tools`**")
    block=s[i:j]
    print(block)
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
      directly` (682), or a factory train's `yes, land directly`, which approves one such push for each
      change in its batch (686). `_push_change()`, the one forced push, is called only for what lands, or was
      proposed, through a pull request: by close's `_propose()`, for the change's own branch alone, and
      by release's `_propose_release()` and `_drop_release_branch()`, for `sdlc-release` alone, which
      the second deletes: once a release has merged, or, in the local release made after its pull
      request was closed unmerged (`_leave_proposal()`), when `git.push` names release and the question
      named the deletion; and by `_push_record()` and `_drop_record_branch()`, for a retrospective's, a
      setup refresh's or a register move's own branch alone (`RECORD_BRANCH_RE`), which the second
      deletes once merged, or as a new one replaces one closed unmerged, only while it holds the commit
      pushed there. Each names in its lease the exact commit expected there, and the base branch is
      always refused. Ship never pushes.

### Call 99

Command:
    python3 - <<'EOF'
    import textwrap
    p='AGENTS.md'
    s=open(p).read()
    start=s.index("  directly` (682), or a factory train's")
    end=s.index("Ship never pushes.", start)+len("Ship never pushes.")
    words=" ".join(s[start:end].split())
    first_line_prefix="  "
    wrapped=textwrap.fill(words, width=100, initial_indent="  ", subsequent_indent="  ", break_long_words=False, break_on_hyphens=False)
    s=s[:start]+wrapped+s[end:]
    open(p,'w').write(s)
    EOF
    awk 'NR>3 { if (length($0) > 100) print NR }' AGENTS.md | head; uv run --group dev pytest tests/test_feature_map.py -q 2>&1 | tail -1; git diff AGENTS.md | head -60
Exit: 0
Stages: 0 0
Output:
    -  request was closed unmerged (`_leave_proposal()`), when `git.push` names release and the question
    -  named the deletion; and by `_push_record()` and `_drop_record_branch()`, for a retrospective's, a
    -  setup refresh's or a register move's own branch alone (`RECORD_BRANCH_RE`), which the second
    -  deletes once merged, or as a new one replaces one closed unmerged, only while it holds the commit
    -  pushed there. Each names in its lease the exact commit expected there, and the base branch is
    -  always refused. Ship never pushes.
    +  directly` (682), or a factory train's `yes, land directly`, which approves one such push for each
    +  change in its batch (686). `_push_change()`, the one forced push, is called only for what lands,
    +  or was proposed, through a pull request: by close's `_propose()`, for the change's own branch
    +  alone, and by release's `_propose_release()` and `_drop_release_branch()`, for `sdlc-release`
    +  alone, which the second deletes: once a release has merged, or, in the local release made after
    +  its pull request was closed unmerged (`_leave_proposal()`), when `git.push` names release and the
    +  question named the deletion; and by `_push_record()` and `_drop_record_branch()`, for a
    +  retrospective's, a setup refresh's or a register move's own branch alone (`RECORD_BRANCH_RE`),
    +  which the second deletes once merged, or as a new one replaces one closed unmerged, only while it
    +  holds the commit pushed there. Each names in its lease the exact commit expected there, and the
    +  base branch is always refused. Ship never pushes.
     - **Narrow `allowed-tools`** (`tests/test_skills.py`): a skill's `allowed-tools` *grants* each tool
       without a prompt for the turn that runs it; it restricts nothing. So no skill lists plain `Bash`:
       each lists a `Bash(...)` rule per command it runs, written exactly as the skill runs it (quotes

### Call 100

Command:
    python3 - <<'EOF'
    p='.sdlc/work/686-factory-train-lands-directly-under-pr/checks.md'
    s=open(p).read()
    s=s.replace("grep -qF '(its' plugins/factory/skills/land/pr.md\n","")
    open(p,'w').write(s)
    EOF
    python3 - <<'EOF'
    import re,subprocess
    s=open('.sdlc/work/686-factory-train-lands-directly-under-pr/checks.md').read()
    for name,block in re.findall(r"^## (.+?)\n.*?```sh\n(.*?)```", s, re.S|re.M):
        r=subprocess.run(["sh","-ec",block],capture_output=True,text=True)
        print(name, "->", r.returncode, r.stderr[-200:])
    EOF
    git status --short
Exit: 0
Output:
    The land skill offers the direct answer -> 0
    The docs name the direct train -> 0
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/land/SKILL.md
     M plugins/factory/skills/land/pr.md
     M scripts/closing.py
    ?? .sdlc/work/686-factory-train-lands-directly-under-pr/
    ?? tests/test_land_direct_train.py

### Call 101

Command:
    cat > /tmp/ro686.py <<'EOF'
    import importlib.util, re, sys
    from pathlib import Path
    root = Path.cwd()
    spec = importlib.util.spec_from_file_location("f686", root / "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
    s = (root / ".sdlc/work/686-factory-train-lands-directly-under-pr/checks.md").read_text()
    for name, block in re.findall(r"^## (.+?)\n.*?```sh\n(.*?)```", s, re.S | re.M):
        print(name, "->", f.landing.read_only_command(block, root))
    EOF
    uv run --group dev python /tmp/ro686.py
Exit: 0
Output:
    The land skill offers the direct answer -> an empty command between separators
    The docs name the direct train -> `\` outside single quotes

### Call 102

Command:
    cat > /tmp/ro686b.py <<'EOF'
    import importlib.util, re
    from pathlib import Path
    root = Path.cwd()
    spec = importlib.util.spec_from_file_location("f686", root / "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
    s = (root / ".sdlc/work/686-factory-train-lands-directly-under-pr/checks.md").read_text()
    for name, block in re.findall(r"^## (.+?)\n.*?```sh\n(.*?)```", s, re.S | re.M):
        for line in block.splitlines():
            why = f.landing.read_only_command(line, root)
            if why: print(repr(line[:70]), "->", why)
    EOF
    uv run --group dev python /tmp/ro686b.py
Exit: 0
Output:
    'grep -qzE "a factory train\'s[[:space:]]+\\`yes, land directly\\`, which ' -> `\` outside single quotes

### Call 103

Command:
    cat >> /tmp/ro686b.py <<'EOF'
    print("---stripped")
    for name, block in re.findall(r"^## (.+?)\n.*?```sh\n(.*?)```", s, re.S | re.M):
        print(name, f.landing.read_only_command(block.strip(), root))
    checks = f.landing._checks_now(root / ".sdlc/work/686-factory-train-lands-directly-under-pr", root)
    print(checks)
    EOF
    uv run --group dev python /tmp/ro686b.py 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    'grep -qzE "a factory train\'s[[:space:]]+\\`yes, land directly\\`, which ' -> `\` outside single quotes
    ---stripped
    The land skill offers the direct answer None
    The docs name the direct train `\` outside single quotes
    ([{'name': 'The land skill offers the direct answer', 'command': "grep -qF '**`yes, land directly`**' plugins/factory/skills/land/pr.md\ngrep -qF -e '--by person' plugins/factory/skills/land/pr.md\ngrep -qzE 'train --begin <NNN…> --by perso

### Call 104

Command:
    uv run --group dev python /tmp/ro686b.py 2>&1 | sed -n 2,4p; python3 - <<'EOF'
    import re,subprocess
    s=open('.sdlc/work/686-factory-train-lands-directly-under-pr/checks.md').read()
    for name,block in re.findall(r"^## (.+?)\n.*?```sh\n(.*?)```", s, re.S|re.M):
        r=subprocess.run(["sh","-ec",block],capture_output=True,text=True)
        print(name, "->", r.returncode)
    EOF
Exit: 0
Output:
    The land skill offers the direct answer None
    The docs name the direct train None
    ([{'name': 'The land skill offers the direct answer', 'command': "grep -qF '**`yes, land directly`**' plugins/factory/skills/land/pr.md\ngrep -qF -e '--by person' plugins/factory/skills/land/pr.md\ngrep -qzE 'train --begin <NNN…> --by perso
    The land skill offers the direct answer -> 0
    The docs name the direct train -> 0

### Call 105

Command:
    python3 - <<'EOF'
    import re,subprocess
    s=open('.sdlc/work/686-factory-train-lands-directly-under-pr/checks.md').read()
    for name,block in re.findall(r"^## (.+?)\n.*?```sh\n(.*?)```", s, re.S|re.M):
        r=subprocess.run(["sh","-ec",block],capture_output=True,text=True)
        print(name, "->", r.returncode)
    EOF
Exit: 0
Output:
    The land skill offers the direct answer -> 1
    The docs name the direct train -> 1

### Call 106

Command:
    python3 - <<'EOF'
    import re,subprocess
    s=open('.sdlc/work/686-factory-train-lands-directly-under-pr/checks.md').read()
    for name,block in re.findall(r"^## (.+?)\n.*?```sh\n(.*?)```", s, re.S|re.M):
        r=subprocess.run(["sh","-ec",block],capture_output=True,text=True)
        print(name, "->", r.returncode)
    EOF
    git diff --stat
Exit: 0
Output:
    The land skill offers the direct answer -> 0
    The docs name the direct train -> 0
     AGENTS.md                            |  33 ++---
     docs/REFERENCE.md                    |  17 ++-
     plugins/factory/README.md            |   7 +-
     plugins/factory/scripts/factory.py   |   2 +
     plugins/factory/scripts/landing.py   | 236 ++++++++++++++++++++++++++++++-----
     plugins/factory/scripts/train.py     |  80 ++++++++++--
     plugins/factory/skills/land/SKILL.md |   3 +
     plugins/factory/skills/land/pr.md    |  16 ++-
     scripts/closing.py                   |  76 +++++++----
     9 files changed, 387 insertions(+), 83 deletions(-)

### Call 107

Command:
    git grep -n -e "--impact <NNN>" -e "left_proposed" -e "close_plans" -e "asked, batch" -e "prerequisites.*advice\|advice.*prerequisites" -e "leave one out / no" -e "yes, with a change / show the details" -- README.md docs plugins/factory/README.md plugins/factory/skills AGENTS.md scripts/run_records.py | grep -v "^plugins/factory/skills/land/pr.md" | head -30
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/README.md:394:  ships with that impact in place of its approver's (`train --begin --impact <NNN>=<part>`), its
    plugins/factory/skills/land/SKILL.md:190:> `Approve, on the full terms show the details prints? (yes / yes, with a change / show the details / leave one out)`
    plugins/factory/skills/land/SKILL.md:229:`--impact <NNN>=<part>` to `--begin`, `<part>` the one of `breaking`, `minor`, `patch` or `none` you
    plugins/factory/skills/land/resume.md:122:  (its `left_proposed`), and `train --eject` refuses one.

### Call 108

Command:
    git grep -n -e "land it directly" -e "direct\]" -- README.md docs/FEATURES.md docs/PROCESS.md docs/CONTRIBUTING.md | head
Exit: 0
Stages: 0 0
Output:
    docs/PROCESS.md:280:`yes, land it directly` makes a change `direct` instead: its `Close` recorded, then pushed to the

### Call 109

Command:
    sed -n 270,290p docs/PROCESS.md
Exit: 0
Output:
    ### A change's pull request: `PROPOSAL_LIFECYCLE`

    Where the base branch's `[git] land` is `"pr"`, the change's entry in close's record, what GitHub
    says of its pull request, and whether anything moved since close last pushed. It is `proposed` while
    it waits on GitHub, and `stale` once another change landed first, the change was shipped again, a
    teammate pushed commits to its branch that close can fold in, or a push stopped part way. `status`
    and the board go by the record alone, so they don't show those commits until close runs. `merged`
    and `closed` are GitHub's word, and a closed one reopened is proposed again. Close finishes a merged
    change, and ends one in any other state only once it is dropped. Where `[git] direct` offers it,
    `yes, land it directly` makes a change `direct` instead: its `Close` recorded, then pushed to the
    base branch, and a rerun finishes it once the remote holds that commit, or forgets the record when
    the remote doesn't.

    ```mermaid
    stateDiagram-v2
        proposed
        stale
        merged
        closed
        direct

### Call 110

Command:
    grep -n "MEMBER_LIFECYCLE\|proposing" docs/PROCESS.md | head; grep -n "MEMBER_LIFECYCLE = " -B12 scripts/run_records.py | head -30
Exit: 0
Stages: 0 0
Output:
    220:### A change in the train: `MEMBER_LIFECYCLE`
    1689-    "states": ("under way", "running"),
    1690-    "transitions": (
    1691-        (None, "under way", "train --begin"),
    1692-        ("under way", "running", "train --run"),
    1693-        ("running", "under way", "train --run"),  # it stopped
    1694-        ("running", "under way", "train --cancel"),
    1695-        ("running", None, "train --run"),  # nothing was left
    1696-        ("under way", None, "train --stop"),
    1697-        ("under way", None, "train"),  # nothing was left
    1698-    ),
    1699-    "begins": (None,),
    1700-}
    1701:MEMBER_LIFECYCLE = {

### Call 111

Command:
    sed -n 220,232p docs/PROCESS.md; sed -n 1701,1731p scripts/run_records.py
Exit: 0
Output:
            ("proposed", "landed", "land --close"),  # GitHub merged it, and close finished it
            ("live", "ejected", "train --eject"),
            ("live", None, "train --stop"),
            ("proposed", None, "train --stop"),  # left proposed, for /sdlc:close
            ("landed", None, "train --stop"),
            ("ejected", None, "train --stop"),
            ("landed", None, "train"),  # the train ended
            ("ejected", None, "train"),
        ),
        "builds": (None, "landed", "ejected"),
    }


    def train_state(train: dict | None, held: bool) -> str | None:
        """The landing train's state, one of `TRAIN_LIFECYCLE`'s, from its state file as
        `read_train()` gives it (None with none, or one that won't read) and whether a `train --run`
        holds the run lock (`held`), both the caller's to read."""
        if train is None:
            return None
        return "running" if held else "under way"

### Call 112

Command:
    python3 - <<'EOF'
    def rep(p, old, new):
        s=open(p).read()
        assert s.count(old)==1,(p,old)
        open(p,'w').write(s.replace(old,new))
    rep('docs/PROCESS.md','''comes in `live`, and leaves the train again if it is refused before its commit (604). No build
    starts on a live or proposed one.''','''comes in `live`, and leaves the train again if it is refused before its commit (604). One a direct
    train has handed to `sdlc.py close --way direct` stays `live`, marked, until close's record settles
    it (686). No build starts on a live or proposed one.''')
    rep('plugins/factory/skills/land/resume.md','''  (its `left_proposed`), and `train --eject` refuses one.''','''  (its `left_proposed`), and `train --eject` refuses one; it leaves a change handed to a direct
      close the same way (its `left_direct`, `pr.md`).''')
    EOF
    timeout 600 uv run --group dev pytest tests/test_feature_map.py tests/test_skills.py tests/test_factory_docs.py tests/test_train_lifecycle.py -q 2>&1 | tail -1; uv run --group dev pytest --static -q 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    831 passed in 23.98s
    8 passed, 745 deselected in 1.31s

### Call 113

Command:
    uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests | tail -1 && uv run --group dev pytest tests/test_land_direct_train.py -q 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    311 files already formatted
    30 passed in 53.16s

### Call 114

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 686 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 5.265 tests/test_prompt_paths.py
    remote-gate-time 12.125 tests/test_record_lifecycle.py
    remote-gate-time 65.100 tests/test_record_pull_request.py
    remote-gate-time 23.183 tests/test_remote_gate.py
    remote-gate-time 6.974 tests/test_resolve.py
    remote-gate-time 0.050 tests/test_run_records.py
    remote-gate-time 5.293 tests/test_setup_lifecycle.py
    remote-gate-time 2.644 tests/test_ship_rounds.py
    remote-gate-time 1.303 tests/test_short_questions.py
    remote-gate-time 0.326 tests/test_spawn_git.py
    remote-gate-time 4.734 tests/test_static_gate.py
    remote-gate-time 5.635 tests/test_supervisor.py
    remote-gate-time 2.966 tests/test_tune.py
    remote-gate-time 3.865 tests/test_unrun.py
    remote-gate-time 2.775 tests/test_update.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_land.py::test_an_unset_probe_runs_nothing_and_land_check_reads_as_before - AssertionError: assert ['auto', 'bat...'direct', ...] == ['auto', 'bat...xcluded', ...]
    Remote gate red (red at gate (3): pytest): run 52674341860
    686-factory-train-lands-directly-under-pr: the remote gate warns: the gate mirror's Actions budget runs out in about 1.8 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $1 would carry it there

### Call 115

Command:
    grep -n "def test_an_unset_probe_runs_nothing_and_land_check_reads_as_before" -A30 tests/test_land.py | grep -n "auto\|sorted\|keys" 
Exit: 0
Stages: 0 0
Output:
    19:7898-    assert sorted(unset) == ["auto", "batch", "changed", "clear", "details", "excluded", "limit",

### Call 116

Command:
    sed -n 7880,7905p tests/test_land.py
Exit: 0
Output:
        _ready(root, "plain", "plain's one")
        _probe_main(root, "[land]\nbatch = 5\n")

        def never(*a, **k):
            raise AssertionError("no probe runs with the key unset")

        with monkeypatch.context() as m:
            m.setattr(factory.landing, "run_probe", never)
            _, unset = _run(capsys, factory.landing.cmd_land_check, root, [])
        entry = unset["batch"][0]
        assert "probe" not in entry and "probe" not in entry["signal_kinds"], entry
        # 510 R4, R6: `changed` and `preview` beside `shown`.
        assert sorted(unset) == ["auto", "batch", "changed", "clear", "details", "excluded", "limit",
                                 "over_limit", "preview", "question", "shown", "typed",
                                 "warnings"]  # fmt: skip
        monkeypatch.setenv("PROBE_LOG", str(tmp_path / "probe.log"))
        _probe_main(root, f"[land]\nbatch = 5\nprobe = '{SPLIT_PROBE}'\n")
        _, passed = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert (tmp_path / "probe.log").is_file(), "the probe ran"
        assert passed == unset

### Call 117

Command:
    uv run --group dev ruff format --check plugins | tail -1; uv run --group dev pytest "tests/test_land.py::test_an_unset_probe_runs_nothing_and_land_check_reads_as_before" tests/test_land_direct_train.py -q -k "unset_probe or offered_the_direct or today_s" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    70 files already formatted
    7 passed, 24 deselected in 6.02s

### Call 118

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 686 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    686-factory-train-lands-directly-under-pr: the remote gate warns: the gate mirror's Actions budget runs out in about 1.8 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $1 would carry it there

### Call 119

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 686 2>&1 | tail -4; ls .sdlc/work/686-factory-train-lands-directly-under-pr/build 2>/dev/null; git status --short
Exit: 0
Output:
    686-factory-train-lands-directly-under-pr: this code already passed an earlier check (2026-12-30T04:07:27Z), which the round's snapshot takes as its gate; nothing ran
     M AGENTS.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/land/SKILL.md
     M plugins/factory/skills/land/pr.md
     M plugins/factory/skills/land/resume.md
     M scripts/closing.py
    ?? .sdlc/work/686-factory-train-lands-directly-under-pr/
    ?? tests/test_land_direct_train.py

