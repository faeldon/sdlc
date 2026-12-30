# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b8ae67c5-94d0-498a-adbc-5d84a328d1e3
Task: build

### Call 1

Command:
    ls .sdlc/work/708-pr-landing-remote-check-is-the-gate/ && cat .sdlc/work/708-pr-landing-remote-check-is-the-gate/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    Where the base branch lands through pull requests (`[git] land = "pr"`), a factory landing runs the
    host's suite up to three times for one change. The train gates the stack's tip locally with
    `[commands] check` before anything is pushed (`train.py`, its `gate` step). Pushing the change's
    branch then starts the host's CI on the pull request, which in this repo runs the same suite
    (`.github/workflows/check.yml`). Once GitHub merges it, CI runs a third time on the base branch.
    The first landing through a pull request here, 706 on 2026-12-30, showed all three: about 18
    minutes of local gate, then two full Actions runs. The Actions runs cost money, and the local
    gate holds a machine slot for work GitHub repeats. The plugin has no way for a host to say that
    its remote check is the one that blocks a landing, so it can only gate locally and in full.

    ## Outcome

    A host that lands through pull requests can name its remote check as the landing's gate. For such
    a host, a factory landing by pull request runs locally only what the host says CI doesn't run,
    proposes the change, and treats the pull request's check as the gate: a change whose check is red
    is not finished, and is handled as a red gate is today. `sdlc.py pr-check` says whether the remote
    requires that check, so a host is told when GitHub would merge without waiting for it. A host that
    names nothing lands exactly as now. A `land = "local"` landing and a direct landing under `pr` run
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/708-pr-landing-remote-check-is-the-gate/intent.md; ls -R .sdlc/work/708-pr-landing-remote-check-is-the-gate/runs | head -30
Exit: 0
Stages: 0 0
Output:
    - ~~In a train of several changes, is each pull request's own check enough, with no gate at the
      tip?~~ Resolved: yes; the local remainder still runs once at the tip (spec, Design).
    - ~~Who answers a red remote check?~~ Resolved: a person's train patches it; a change with an open
      pull request is never ejected, the train stops instead (spec R9, R10).
    - ~~The third run, on the base branch after a merge: document how a host skips it for a merged pull
      request whose check passed, or leave it out of this change?~~ Resolved: documented, not written
      (spec R15).
    - ~~If the remote doesn't require the named check, does the landing refuse, or fall back to the
      full local gate with a warning?~~ Resolved: it refuses until the ruleset requires each named
      check (spec R12).

    - **Moves O5:** a pull-request landing costs a host one run of its suite where it cost up to
      three, and holds no local slot for the gate.
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions

### Call 3

Command:
    cat .sdlc/work/708-pr-landing-remote-check-is-the-gate/spec.md
Exit: 0
Output:
    - `./check.sh` is green. Healthy output: ruff and the format check silent, `pytest --static`
      passing, the full pytest run with no failures (its usual `skipped` count), and both `claude
      plugin validate --strict` runs saying they passed.
    - The new tests by file:
      - `uv run --group dev pytest tests/test_land_pr.py tests/test_train.py tests/test_train_lifecycle.py tests/test_pull_request.py tests/test_archive.py tests/test_land.py tests/test_metrics.py tests/test_retro.py tests/test_sdlc.py -q -n au
        passes.
      - `uv run --group dev pytest -q -m portable` passes, and includes the `proposal_of()` and
        `required_checks()` parse tests.
    - `sdlc.py drift` prints nothing to do in this checkout after `sdlc.py record`.
    - `factory.py accept` passes the change's `checks.md` section *docs name the pull-request gate*.
    - **The person's:**
      - One real landing through a pull request on a repo whose ruleset requires the named checks,
        with `pr_checks` and `pr_rest` set on its base branch. It spends Actions minutes, so it is
        never a requirement's check. Healthy behaviour:
        1. `sdlc.py pr-check` shows `required checks: met`.
        2. The landing question says each change is gated by its pull request's checks.
        3. The tip's record shows a `Scope: pr_rest` attempt and no `check` run.
        4. The change waits at `wait` until GitHub merges it, and lands with `gate=pr`.
      - A deliberately red check on a scratch change shows the change back at `live`, a patch round
        opened, and the same pull request updated once the round is done.

### Call 4

Command:
    cat .sdlc/work/708-pr-landing-remote-check-is-the-gate/plan.md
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

### Call 5

Command:
    wc -l scripts/sdlc.py scripts/closing.py scripts/pr_reading.py scripts/run_records.py scripts/metrics.py scripts/retro.py scripts/trackers/github.py plugins/factory/scripts/*.py tests/test_land_pr.py tests/test_train.py tests/test_pull_request.py tests/test_archive.py tests/test_land.py tests/test_train_lifecycle.py; echo $SDLC_CPUS
Exit: 0
Output:
        1782 scripts/trackers/github.py
        2414 plugins/factory/scripts/autopilot.py
         870 plugins/factory/scripts/evidence.py
       17046 plugins/factory/scripts/factory.py
         952 plugins/factory/scripts/holding.py
        4806 plugins/factory/scripts/landing.py
        1320 plugins/factory/scripts/machine_pool.py
         417 plugins/factory/scripts/parking.py
        1120 plugins/factory/scripts/patch_round.py
         809 plugins/factory/scripts/run_state.py
        4602 plugins/factory/scripts/train.py
         463 plugins/factory/scripts/tuning.py
        1146 tests/test_land_pr.py
       10328 tests/test_train.py
        3463 tests/test_pull_request.py
        3976 tests/test_archive.py
        9272 tests/test_land.py
         941 tests/test_train_lifecycle.py
      106795 total
    1

### Call 6

Command:
    grep -n "land_rest\|\"direct\"\|land_remote\|round_remote" scripts/sdlc.py | head -60
Exit: 0
Stages: 0 0
Output:
    281:        "round_remote": None,
    284:        "land_remote": None,
    291:        "land_rest": None,
    438:        "direct": None,
    782:            elif (section, key) == ("git", "direct"):
    1135:            if (k, v) not in (("land", LAND_MODES[0]), ("direct", None))
    5127:    `.sdlc/config.toml` naming both `[commands] round_check` and `round_remote`, as the factory's
    5128:    `_round_remote()` reads them. A change can't give its own gate, nor its agents, more room.
    5146:        for key in ("round_check", "round_remote")
    6033:    if state == "direct":
    8258:    if entry.get("direct"):
    12565:        choices=("pr", "direct"),

### Call 7

Command:
    sed -n 260,300p scripts/sdlc.py && sed -n 420,460p scripts/sdlc.py && sed -n 700,830p scripts/sdlc.py
Exit: 0
Output:
            _apply_config(cfg, tomllib.loads(text))
        except tomllib.TOMLDecodeError:
            return None
        return cfg


    def _land_unread(home: Path, ref: str, trunk: str) -> str | None:
        """Why `[git] land` can't be read at `ref`, the commit `trunk` names: its `.sdlc/config.toml`
        is there and won't parse (679). None when it parses, or there is no config or no `ref`, which
        read as the defaults. Each command that chooses its route by the key refuses with it, since
        `_config_at()`'s None would read as `local`, the route the key is there to stop."""
        text = _git(home, "show", f"{ref}:{HOST_DIR}/config.toml")
        try:
            tomllib.loads(text or "")
        except tomllib.TOMLDecodeError as e:
            return (
                f"{HOST_DIR}/config.toml on {trunk} won't parse ({e}), so where a change lands can't "
                f"be read: fix it, commit it on {trunk}, and run again"
            )
        return None

### Call 8

Command:
    grep -n "^LIST_KEYS\|^COMMAND_LISTS\|^BOOL_KEYS\|^LAND_MODES\|^DIRECT_FLOORS\|^READS_CONFIG\|^def backend_problem\|def through_pr\|def _through_pr" scripts/sdlc.py scripts/closing.py && grep -n "land_rest" scripts/*.py plugins/factory/scripts/*.py docs/*.md plugins/factory/README.md defaults/* guide/* tests/*.py | grep -v "^plugins/factory/scripts/factory.py\|^plugins/factory/scripts/train.py\|^tests/test_land\|^tests/test_train" | head -40
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/scripts/tuning.py:99:    "commands.land_rest",
    docs/CONTRIBUTING.md:156:land_rest`, so no landing stands on a round's gate: each runs the whole suite, `./check.sh
    docs/CONTRIBUTING.md:179:`tests/test_impact_gate.py` fails while this repo sets `land_rest`. The suite's own children see
    docs/REFERENCE.md:34:land_rest = "make rest"                     # what round_check leaves out, for a reused landing gate
    docs/REFERENCE.md:928:`commands.land_rest` runs in
    docs/REFERENCE.md:929:`check`'s place, told the same `SDLC_CHANGED` (checked by digest) and `SDLC_FORK`. `land_rest` is
    docs/REFERENCE.md:930:your contract that `round_check` and `land_rest` together check what `check` does, on the same tree
    docs/REFERENCE.md:932:`round_check` and `land_rest`, passed on its tree as it lands. Every factory landing gate, a
    docs/REFERENCE.md:947:full (no reuse, no `land_rest`, no bisect, no leak), `land_remote` runs first, and where a prefix
    docs/REFERENCE.md:1230:The keys that make changes faster (`round_check` with `land_rest`, the `[review]` lists that decide
    docs/REFERENCE.md:1240:  `note` appears in two cases: `commands.land_rest` while `round_check` is set and it isn't, since a
    docs/REFERENCE.md:3191:attempts that ran, `check`'s and `land_rest`'s apart, each over attempts run here alone, and
    docs/REFERENCE.md:3196:`check`'s median, plus `rest` times `check`'s less `land_rest`'s, null when a median it needs is
    docs/REFERENCE.md:3533:passed on the tree that lands, and nothing ran), `rest` (`commands.land_rest` ran what its round
    plugins/factory/README.md:529:  branch's `[commands] land_rest` runs what it left out, told the same paths (`Scope:
    plugins/factory/README.md:530:  land_rest`). Without `land_rest`, a round check's gate is never reused. With `[commands]
    plugins/factory/README.md:561:  gate, a reused or `land_rest` one too, first scans the folder of each change it covers, in its
    plugins/factory/README.md:1875:`land_rest`, and `[review] sensitive`) are its, not this skill's: `tune` runs `sdlc.py tune` once
    tests/round_gate.py:11:land_rest`, which this repo no longer sets (565). On GitHub Actions, `tests/remote_gate.py`
    tests/test_config_resolution.py:393:def test_land_rest_is_a_commands_key(tmp_path: Path, capsys):

### Call 9

Command:
    grep -n "land_rest_for\|bisect_for\|def _base_command\|REMOTE_PAIRS\|def covers\|def leak_scan\|def through_pr\|def _base_land\|def _ungated\|def _reuse_gate\|def _read_gates\|def _pr_waiting\|def _pr_propose\|def ejecting\|def _named_gate\|GATE_KINDS\|def gate_kind\|TRAIN_PATCHERS\|def _close_guards\|def _train_reading" plugins/factory/scripts/*.py | head -60
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/train.py:1318:    if state["by"] in TRAIN_PATCHERS:
    plugins/factory/scripts/train.py:1458:        if gate["next"] == "eject" and state["by"] in TRAIN_PATCHERS:
    plugins/factory/scripts/train.py:1486:        if verdict["next"] == "stop" and verdict["kept"] and state["by"] in TRAIN_PATCHERS:
    plugins/factory/scripts/train.py:1507:TRAIN_PATCHERS = ("person", "auto")
    plugins/factory/scripts/train.py:1658:    if state["by"] not in TRAIN_PATCHERS or upper not in train_live(state) or upper not in trees:
    plugins/factory/scripts/train.py:1759:    if state["by"] not in TRAIN_PATCHERS or factory.autopilot_running(main):
    plugins/factory/scripts/train.py:1847:    if state["by"] not in TRAIN_PATCHERS:
    plugins/factory/scripts/train.py:1949:def _ungated(main: Path, base: str) -> str | None:
    plugins/factory/scripts/train.py:1961:    one, when `land_rest_for()` gives one, names it in the step's `rest`, which `gate --land` runs
    plugins/factory/scripts/train.py:1966:    `gate --land` runs there in `check`'s place, when `bisect_for()` gives one (564 R3)."""
    plugins/factory/scripts/train.py:1969:        if cut := bisect_for(trees[step["change"]], state, step["change"]):
    plugins/factory/scripts/train.py:1985:            if rest := land_rest_for(trees[name], state["base"], found):
    plugins/factory/scripts/train.py:1994:def _named_gate(main: Path, cfg: dict, state: dict, trees: dict[str, Path]) -> dict | None:
    plugins/factory/scripts/train.py:2352:def land_rest_for(tree: Path, base: str, found: dict | None) -> tuple[str, dict] | None:
    plugins/factory/scripts/train.py:2370:def covers(gate: dict) -> bool:
    plugins/factory/scripts/train.py:2417:def bisect_for(tree: Path, state: dict, name: str) -> tuple[str, dict, str] | None:
    plugins/factory/scripts/train.py:2450:def leak_scan(root: Path, folder: Path) -> tuple[list[str], list[str]]:
    plugins/factory/scripts/train.py:2521:def _reuse_gate(tree: Path, name: str, stacked: str, found: dict) -> str | None:
    plugins/factory/scripts/train.py:2585:def _read_gates(main: Path, state: dict, trees: dict[str, Path]) -> list[str]:
    plugins/factory/scripts/train.py:3292:    if call is None or state.get("by") not in TRAIN_PATCHERS:

### Call 10

Command:
    sed -n 8080,8460p plugins/factory/scripts/factory.py
Exit: 0
Output:
        if not lines or lines[0].strip() != "---":
            return text, ["a --- frontmatter block"]
        wanted = {"stage": stage, "updated": today}
        seen = set()
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                break
            key = lines[i].split(":", 1)[0].strip()
            if key in wanted:
                end = "\n" if lines[i].endswith("\n") else ""
                lines[i] = f"{key}: {wanted[key]}{end}"
                seen.add(key)
        return "".join(lines), [k for k in wanted if k not in seen]


    def nearly_ready(reading: dict) -> bool:
        """A building change nearly ready (614 R16), from a `verdicts` reading or `runs/step.md` as
        `{next, round, limit}`: at `approve`, or reviewed in its last round. Autopilot's
        `landing_due()` and the handback's `landing_facts()` both judge by it."""
        return reading.get("next") == "approve" or (

### Call 11

Command:
    sed -n 1,140p plugins/factory/scripts/train.py
Exit: 0
Output:
                if dropping:
                    gone.append(m.group(1))
            if not dropping:
                kept.append(line)
        if gone:
            register.write_text("".join(kept), encoding="utf-8", newline="\n")
        return gone


    def _fresh_round(folder: Path, mine: dict) -> None:
        """Open a landing round for a train's change already in place, when its newest round is an
        earlier train's (`rounds_before`, from `train --begin`): a change brought up to date by hand
        after an ejection would otherwise be judged by that landing's replies. A stack that moves a
        change opens its round itself."""
        if (n := factory.land_round(folder)) and n == mine.get("rounds_before"):
            (folder / "reviews" / f"land-{n + 1}").mkdir(parents=True, exist_ok=True)


    # `git status`'s codes for an unmerged path: the files a conflict left for its resolution.
    UNMERGED = ("DD", "AU", "UD", "UA", "DU", "AA", "UU")

### Call 12

Command:
    sed -n 1185,1520p plugins/factory/scripts/train.py
Exit: 0
Output:
        # 5. Closed in order.
        return done("close", train_live(state)[0])


    # The trains whose yes covers patch rounds (581 R1–R3): a person's or an auto batch's. Autopilot's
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

### Call 13

Command:
    sed -n 1940,2200p plugins/factory/scripts/train.py
Exit: 0
Output:
        changes in the same order), every path it differs from the tip's stacked commit in outside
        the change folders (as `build_due()` reads a change) missed by the base branch's `build_when`
        and `[review] sensitive`. None when `build_when` is unset or no valid regex, as `build_due()`
        errs. `{round, attempt, commit, command}`."""
        base, live = state["base"], train_live(state)
        tip = live[-1]
        tree, stacked, base_tip = trees[tip], state["changes"][tip].get("stacked"), state["base_tip"]
        when = factory._base_command(main, base, "build_when")
        command = factory._base_command(main, base, "build")
        if not (when and command and stacked and base_tip):
            return None
        try:
            pattern = re.compile(when)
        except re.error:
            return None
        if not _stack_matches(tree, stacked, base_tip, live):
            return None
        sensitive = factory._sensitive(main, base)
        work = factory.work_rel(tree) + "/"
        folder = tree / factory.work_rel(tree) / tip

### Call 14

Command:
    sed -n 2340,2720p plugins/factory/scripts/train.py
Exit: 0
Output:
        if name is None or name not in train_live(state):
            return factory.emit({"refusals": [f"{ident} isn't a live change of the train"]}, 1)
        mine = state["changes"][name]
        tree = Path(mine["worktree"])
        folder = tree / factory.work_rel(tree) / name
        reason = mine.get("fault") or mine.get("failed")
        due = None if reason else _accept_fault(tree, folder, mine)
        reason = reason or due
        if not reason:
            return factory.emit(
                {"refusals": [f"the train names no fault in {name}: run train first"]}, 1
            )
        # A fault from a state written before the cause was kept reads as a refusal, which pauses.
        cause = (mine.get("fault_cause") if mine.get("fault") else None) or "refusal"
        out = {"change": name, "state": "ejected", "reason": reason, "cause": cause, "undo": None,
               "edits": None, "problems": []}  # fmt: skip
        undo, why, edits = _put_back(
            tree, folder, mine, "eject", state.get("began"), lambda: write_train(main, state)
        )
        if why:

### Call 15

Command:
    grep -n "def _remote_tip\|def _base_line\|def cmd_pr_check\|def pr_refusals\|def _requires_pr\|def _pr_prereqs\|def _check_report\|\"checks\"\|def proposal_state\|def _close_check\|ls-remote\|required\b" scripts/closing.py scripts/sdlc.py scripts/run_records.py | head -50
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:4829:    for check in found["checks"]:
    scripts/sdlc.py:4874:    report = {"change": path.name, "checks": results, "passed": passed, "timed_out": slow,
    scripts/sdlc.py:5985:    if word := checks.get(reading.get("checks")):
    scripts/sdlc.py:6004:    if reading.get("checks") == "failing":
    scripts/sdlc.py:6010:        if not first and reading.get("checks") == "pending":
    scripts/sdlc.py:7549:        required=True,
    scripts/sdlc.py:11605:    out = _git(home, "ls-remote", remote, ref)
    scripts/sdlc.py:12456:    arg("--to", required=True, choices=["github"], help="where the register goes: github"),
    scripts/sdlc.py:12650:    arg("--since", required=True, help="an ISO time in UTC, e.g. 2026-12-26T01:48:00Z"),
    scripts/sdlc.py:15242:        "checks": _checks_report(root, path),
    scripts/sdlc.py:15258:    for name in ("nits", "checks", "findings", "decisions"):
    scripts/sdlc.py:15916:    arg("--questions-file", required=True, help="the approved questions"),
    scripts/sdlc.py:16000:    "status", "vet", "config", "next", "undone", "checks", "context", "readiness", "unreleased",
    scripts/sdlc.py:16127:    `required` items stop a skill until fixed; the rest the plugin works without, less well. A
    scripts/sdlc.py:16138:    def item(name: str, status: str, detail: str, required: bool = False) -> None:
    scripts/sdlc.py:16139:        items.append({"name": name, "status": status, "detail": detail, "required": required})
    scripts/sdlc.py:16145:        item("work", "missing", ignored_message(home), required=True)
    scripts/sdlc.py:16147:        item("work", "missing", ignores_message(hits), required=True)
    scripts/sdlc.py:16149:        item("work", "ok", f"{work_rel(home)}/ is committed", required=True)
    scripts/sdlc.py:16158:            required=not parsed,

### Call 16

Command:
    sed -n 2460,2490p scripts/closing.py && sed -n 6040,6333p scripts/closing.py
Exit: 0
Output:
        deletes = allows.get("delete_branch")
        advice = [
            _found("auto-merge", allows.get("auto_merge"), auto if allows.get("signed_in") else unread),
            _found("squash merging off", ways["squash"], unread if ways["squash"] is None else off),
            _found("merge commits off", ways["merge"], unread if ways["merge"] is None else off),
            _found("merged branches deleted", deletes, unread if deletes is None else delete),
            _found("land_deploy", None if cfg["commands"]["land_deploy"] else True, twice),
        ]
        report = {"land": cfg["git"]["land"], "prerequisites": required, "advice": advice}
        # Whether a direct landing is offered, as close's `--check` reads it, and only where close
        # would go the pull request's way, by the base branch's committed `land` (686 R1).
        through = trunk and not based and sdlc._base_land(main, cfg) == "pr"
        report["direct"] = direct_reading(main, cfg, trunk, remote, tip) if through else None
        if setup:
            facts = _land_facts(found, trunk, away, target)
            recommend, because = land_advice(facts)
            report |= {"facts": facts, "recommend": recommend, "recommend_why": because,
                       "assumed": assumed}  # fmt: skip
        _emit(report, 0)
        return 1 if any(p["state"] == "unmet" for p in required) else 0

### Call 17

Command:
    grep -n "def pr_refusals" -A40 plugins/factory/scripts/*.py | head -60; sed -n 1330,1380p plugins/factory/scripts/landing.py
Exit: 0
Output:
        """Whether the base branch's committed config says `[git] land = "pr"` (555): read at the
        branch, as close reads it, so neither the main checkout's own edit nor a change decides it; a
        config that won't parse is False here and a refusal in `pr_refusals()` (679), as close refuses
        it. A change's own close may still go the other way (R17): `land --close` follows close's
        report."""
        return _base_land(root)[0] == "pr"


    # What a prerequisite `sdlc.py pr-check` doesn't find `met` refuses (555 R2, R8), with its way on.
    PR_UNMET = "pr-check: {name} is {state}: {do}"


    def pr_refusals(root: Path, *, behind_ok: bool = False, pull: dict | None = None) -> list[str]:
        """Where the base branch lands through pull requests (`through_pr()`), each prerequisite
        `sdlc.py pr-check` of the factory's own version finds `unmet` or `unknown`, named with its way
        on (555 R2, R8); [] where it lands locally, with nothing run. pr-check reads the remote and
        GitHub and changes neither, nor anything here; one that can't be read is a refusal too, and
        so is a base config that won't parse (679), whose way can't be told. `behind_ok` and `pull`:
        `_pr_reading()`'s."""
        return _pr_reading(root, behind_ok=behind_ok, pull=pull)[0]

### Call 18

Command:
    grep -n "^def \|^    def \|PR_FIELDS\|statusCheckRollup\|checks_state" scripts/trackers/github.py | head -120
Exit: 0
Stages: 0 0
Output:
    1355:    def needs_info(self, number: int, comment: str) -> str | None:
    1380:    def _wanted(change: dict) -> set[str]:
    1389:    def _managed(change: dict) -> set[str]:
    1394:    def _reconcile(self, url: str, change: dict) -> tuple[list[str], list[str], str | None]:
    1445:    def _sub_issues(self, change: dict, seen: dict, done: list[str], skipped: list[str]) -> None:
    1472:    def _fields(
    1506:    def _kept(issue: dict, change: dict) -> str | None:
    1516:    def _body(cls, issue: dict, change: dict) -> str:
    1522:    def sync(self, change: dict) -> dict:
    1566:    def _give_back(self, url: str, issue: dict, change: dict) -> dict:
    1584:    def _archive_seed(self, change: dict) -> tuple[str | None, str | None]:
    1601:    def _key(text: str) -> str:
    1607:    def _holds(self, issue: dict, marker: str, comments: list[str]) -> bool:
    1618:    def _fill_and_close(
    1653:    def _landing(self, change: dict) -> bool:
    1681:    def closed_by(message: str) -> list[int]:
    1687:    def _closing(url: str) -> str:
    1691:    def archive(self, change: dict) -> tuple[str | None, str | None]:
    1744:    def _settle(self, change: dict, own: str | None, land: bool) -> None:
    1781:def make(home: Path, cfg: dict) -> Tracker:

### Call 19

Command:
    sed -n 95,200p scripts/trackers/github.py && sed -n 335,512p scripts/trackers/github.py
Exit: 0
Output:
            query = f"sha={quote(base, safe='')}&since={quote(since, safe='')}&per_page={LAND_PAGE}"
            people: set[str] = set()
            for page in range(1, LAND_PAGES + 1):
                rows, said = self._read("api", f"{repo}/commits?{query}&page={page}", timeout=timeout)
                if rows is None and "Git Repository is empty" in said:
                    return 0, False, None
                if not isinstance(rows, list):
                    return None, False, said or "GitHub listed no commits"
                for row in (r for r in rows if isinstance(r, dict)):
                    login = (row.get("author") or {}).get("login")
                    email = ((row.get("commit") or {}).get("author") or {}).get("email")
                    if login and not login.endswith("[bot]"):
                        people.add(login)
                    elif not login and email:
                        people.add(email)
                if len(rows) < LAND_PAGE or len(people) >= enough:
                    return len(people), False, None
            return len(people), True, None

        def owns(self, change: dict) -> str | None:

### Call 20

Command:
    sed -n 380,420p tests/test_config_resolution.py; grep -n "def test.*direct.*config\|git.direct must\|def test_git_direct" tests/test_sdlc.py | head; sed -n 1,40p tests/test_sdlc.py | head -40
Exit: 0
Stages: 0 0
Output:
    import sys
    import tempfile
    import threading
    import time
    from datetime import UTC, date, datetime
    from pathlib import Path

    import intents
    import pytest

    REPO = Path(__file__).resolve().parents[1]
    SDLC_PY = REPO / "scripts" / "sdlc.py"
    # The core's code, which the guards that read source scan: retro.py and closing.py beside the
    # script loading them.
    CORE = [
        SDLC_PY,
        REPO / "scripts" / "retro.py",
        REPO / "scripts" / "closing.py",
        REPO / "scripts" / "updates.py",
        REPO / "scripts" / "ci_reading.py",

### Call 21

Command:
    grep -n "def _config\b\|def _config(\|cmd_config\|load_config(" tests/test_sdlc.py | head; grep -n "def _config\|def _a_commands_key" -A12 tests/test_config_resolution.py | head -40
Exit: 0
Stages: 0 0
Output:
    39-    assert code == 0
    40-    assert out["config_file"] is None
    41-    assert set(out["commands"]) == set(sdlc.CONFIG_KEYS["commands"])
    42-    commands = dict(out["commands"])
    43-    assert commands.pop("close_cleanup_runs") is False, "the one switch, off"
    44-    assert commands.pop("land_deploy_handover") == [], "516 R1: no handover codes"
    --
    368:def _a_commands_key(tmp_path: Path, capsys, key: str) -> None:
    369-    """`[commands] <key>` is null by default and unset, the string set, and never a warning."""
    370-    assert key in sdlc.CONFIG_KEYS["commands"]
    371-    assert sdlc.CONFIG_KEYS["commands"][key] is None
    372-    _, out = _config(tmp_path, capsys)
    373-    assert out["commands"][key] is None
    374-    (tmp_path / ".sdlc").mkdir(exist_ok=True)
    375-    (tmp_path / ".sdlc" / "config.toml").write_text(
    376-        f'[commands]\ncheck = "make check"\n{key} = "make remote"\n', encoding="utf-8"
    377-    )
    378-    code, out = _config(tmp_path, capsys)
    379-    assert code == 0 and out["commands"][key] == "make remote"
    380-    assert not [w for w in out["warnings"] if key in w], out["warnings"]

### Call 22

Command:
    sed -n 2195,2235p tests/test_sdlc.py; sed -n 2350,2375p tests/test_sdlc.py; grep -n "def cmd_config" -A40 scripts/sdlc.py | grep -n "git\|commands" | head
Exit: 0
Stages: 0 1 0
Output:
        assert "retro.evidence must be a list of commands" in warnings


    def test_test_times_must_be_a_list_of_commands(tmp_path: Path) -> None:
        """130 R1: `retro.test_times` is checked as `evidence` is: a string is a warning, never a
        crash, and a list of commands is read."""
        (tmp_path / ".sdlc").mkdir(exist_ok=True)
        config = tmp_path / ".sdlc" / "config.toml"
        config.write_text('[retro]\ntest_times = "cat junit.xml"\n', "utf-8")
        cfg, warnings, _ = sdlc.load_config(tmp_path)
        assert "retro.test_times must be a list of commands" in warnings
        assert cfg["retro"]["test_times"] == []
        config.write_text('[retro]\ntest_times = ["cat junit.xml"]\n', "utf-8")
        cfg, warnings, _ = sdlc.load_config(tmp_path)
        assert (cfg["retro"]["test_times"], warnings) == (["cat junit.xml"], [])


    @pytest.mark.parametrize(
        ("serves", "stage", "error"),
        [

### Call 23

Command:
    sed -n 1100,1175p scripts/sdlc.py
Exit: 0
Output:
    def repo_root() -> Path:
        """The git repo containing the current directory.

        `git rev-parse` rather than walking up looking for a marker file: the host repo decides its own
        layout, and this plugin shouldn't assert that some file must exist at the root to be found.
        """
        try:
            out = subprocess.run(
                ["git", "rev-parse", "--show-toplevel"],
                capture_output=True,
                encoding="utf-8",
                check=True,
                env=git_env(),
            )
            return Path(out.stdout.strip())
        except (subprocess.CalledProcessError, FileNotFoundError):
            # Not a git repo, or no git. Fall back to cwd so `status` can still say something useful
            # instead of a traceback; `ship` will fail later on its own terms.
            return Path.cwd()

### Call 24

Command:
    grep -rn 'out\["git"\]\|\["git"\] ==' tests/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    tests/test_adoption.py:196:    assert out["git"] == {"base": trunk, "base_source": "detected", "attribution": None,
    tests/test_config_resolution.py:547:    assert out["git"] == {
    tests/test_config_resolution.py:557:    assert out["git"] == {
    tests/test_config_resolution.py:568:    assert out["git"] == {"base": None, "base_source": "unset", "attribution": None, **GIT_REST}
    tests/test_config_resolution.py:595:    assert out["git"] == {"base": "trunk", "base_source": "config", "attribution": None, **GIT_REST}
    tests/test_config_resolution.py:625:    assert out["git"]["base"] is None
    tests/test_config_resolution.py:626:    refusal = sdlc.trunk_refusal(root, None, out["git"]["base_source"])
    tests/test_config_resolution.py:662:    assert out["git"]["base"] == "main"
    tests/test_config_resolution.py:682:    assert out["git"]["attribution"] is want
    tests/test_config_resolution.py:689:    assert out["git"]["attribution"] is None
    tests/test_config_resolution.py:735:    assert out["git"].get("direct") == kept and ("direct" in out["git"]) is (kept is not None)
    tests/test_pull_request.py:82:    assert "land" not in out["git"]
    tests/test_pull_request.py:90:    assert out["git"]["land"] == "pr"

### Call 25

Command:
    grep -n "GIT_REST" tests/test_config_resolution.py | head -3; sed -n 190,200p tests/test_adoption.py; sed -n 70,95p tests/test_pull_request.py
Exit: 0
Output:
    @pytest.mark.parametrize("value", [None, "local"])
    def test_a_local_land_leaves_config_s_output_as_it_was(tmp_path, capsys, value) -> None:
        """R1: unset or `local`, `config` says nothing of the key and warns of nothing."""
        root = _repo(tmp_path, f'[git]\nland = "{value}"\n' if value else "", remote=False)
        out = _config(root, capsys)
        assert "land" not in out["git"]
        assert not [w for w in out["warnings"] if "git.land" in w]
        assert sdlc.load_config(root)[0]["git"]["land"] == "local"


    def test_config_names_pr_mode(tmp_path, capsys) -> None:
        """R1: `pr` is printed and is no warning."""
        out = _config(_repo(tmp_path, '[git]\nland = "pr"\n', remote=False), capsys)
        assert out["git"]["land"] == "pr"
        assert not [w for w in out["warnings"] if "git.land" in w]


    @pytest.mark.parametrize("value, shown", [('"squash"', "squash"), ("true", "True")])
    def test_another_land_is_a_warning(tmp_path, capsys, value, shown) -> None:

### Call 26

Command:
    uv run --group dev pytest -q tests/test_sdlc.py -k "pr_checks" 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_sdlc.py::test_pr_checks_and_pr_rest_are_config_keys - KeyEr...
    FAILED tests/test_sdlc.py::test_a_pr_checks_that_is_no_list_of_names_is_a_problem["check"]
    FAILED tests/test_sdlc.py::test_a_pr_checks_that_is_no_list_of_names_is_a_problem[["check", ""]]
    FAILED tests/test_sdlc.py::test_a_pr_checks_that_is_no_list_of_names_is_a_problem[["check", 3]]
    FAILED tests/test_sdlc.py::test_a_pr_checks_that_is_no_list_of_names_is_a_problem[[[]]]
    FAILED tests/test_sdlc.py::test_pr_checks_off_a_pr_landing_is_a_warning - Ass...
    6 failed, 356 deselected in 2.52s

### Call 27

Command:
    sed -n 500,530p scripts/sdlc.py; grep -n '"git": {' scripts/sdlc.py | head -3
Exit: 0
Stages: 0 0
Output:
    # The most one may hold, where there is a most: a check's limit stops at the gate's and the
    # deploy's, so a typo never holds a landing for hours.
    INT_MAX = {"timeout": 1800}
    # Every key that holds true or false.
    BOOL_KEYS = ("transcripts", "attribution", "close_cleanup_runs")
    # The steps `git.push` may name.
    PUSH_POINTS = ("close", "release")
    # How close lands a change, `[git] land`: here, or through a pull request (527).
    LAND_MODES = ("local", "pr")
    # GitHub's roles on a repo, lowest first (682), and those `[git] direct` may name as its floor.
    ROLES = ("read", "triage", "write", "maintain", "admin")
    DIRECT_FLOORS = ROLES[2:]
    # Where the register is, `[register] backend` (558): the file, or GitHub issues.
    REGISTER_BACKENDS = ("file", "issues")


    def backend_problem(cfg: dict) -> str | None:
        """Why `cfg`'s `[register] backend` can't stand: a value that is none of REGISTER_BACKENDS, or
    419:    "git": {
    1132:        "git": {

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    old = '''        "direct": None,
            # `status` and close's report suggest a push'''
    new = '''        "direct": None,
            # Where `land` is `pr`, the GitHub checks a pull request's own CI runs, by name, that are
            # a factory landing's gate in place of a full local `check` (708): read from the base
            # branch, and refused by `pr-check` until a ruleset or protection requires each one.
            "pr_checks": [],
            # `status` and close's report suggest a push'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''        "bisect_check": None,
            "build": None,'''
    new = '''        "bisect_check": None,
            # What a pull request's named checks (`[git] pr_checks`) leave out, run once at a factory
            # landing's tip in `check`'s place where they are the gate (708); unset, the leak scan alone.
            "pr_rest": None,
            "build": None,'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''            elif (section, key) == ("git", "direct"):'''
    new = '''            elif (section, key) == ("git", "pr_checks"):
                    names = value if isinstance(value, list) else None
                    if names is not None and all(isinstance(v, str) and v.strip() for v in names):
                        cfg[section][key] = names
                    else:
                        warnings.append(f"{section}.{key} must be a list of check names")
                elif (section, key) == ("git", "direct"):'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    if cfg["commands"]["close_cleanup_runs"] and not cfg["commands"]["close_cleanup"]:'''
    new = '''    if cfg["git"]["pr_checks"] and cfg["git"]["land"] != "pr":
            warnings.append('git.pr_checks is set with no [git] land = "pr": nothing reads it')
        if cfg["commands"]["close_cleanup_runs"] and not cfg["commands"]["close_cleanup"]:'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''            if (k, v) not in (("land", LAND_MODES[0]), ("direct", None))'''
    new = '''            if (k, v) not in (("land", LAND_MODES[0]), ("direct", None), ("pr_checks", []))'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''        # `land` and `direct` only once set,'''
    new = '''        # `land`, `direct` and `pr_checks` only once set,'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_sdlc.py -k "pr_checks" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ......                                                                   [100%]
    6 passed, 356 deselected in 0.91s

### Call 29

Command:
    uv run --group dev pytest -q -n 1 tests/test_config_resolution.py tests/test_defaults.py tests/test_pull_request.py tests/test_adoption.py -x 2>&1 | tail -15; grep -rln "CONFIG_KEYS" tests/ | head
Exit: 0
Stages: 0 0
Output:
    E           commands.pr_rest (new): record
    E           git.pr_checks (new): record
    E       assert not ['commands.pr_rest (new): record', 'git.pr_checks (new): record']

    tests/test_defaults.py:413: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_defaults.py::test_this_repos_setup_record_is_current - Asse...
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    !!!!!!!!!!!! xdist.dsession.Interrupted: stopping after 1 failures !!!!!!!!!!!!!
    1 failed, 189 passed in 10.49s
    tests/test_factory_docs.py
    tests/test_git_reads.py
    tests/test_deprecations.py
    tests/test_tune.py
    tests/test_setup_lifecycle.py
    tests/test_sdlc.py
    tests/test_config_resolution.py
    tests/test_feature_map.py
    tests/test_surface.py
    tests/test_groom.py

### Call 30

Command:
    uv run --quiet --script scripts/sdlc.py record | tail -5; git diff --stat; uv run --group dev pytest -q -n 1 tests/test_config_resolution.py tests/test_defaults.py tests/test_pull_request.py tests/test_adoption.py tests/test_factory_docs.py tests/test_git_reads.py tests/test_deprecations.py tests/test_tune.py tests/test_setup_lifecycle.py tests/test_feature_map.py tests/test_surface.py tests/test_groom.py 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
      wrote  .sdlc/setup.json  (plugin 2.4.0, 3 doc(s))
     .sdlc/setup.json   |  4 +++-
     scripts/sdlc.py    | 19 +++++++++++++++++--
     tests/test_sdlc.py | 42 ++++++++++++++++++++++++++++++++++++++++++
     3 files changed, 62 insertions(+), 3 deletions(-)
        def test_every_key_has_a_reader() -> None:
            """Each key the config holds is read by some command or skill: one the scan can't find would
            read as unused, a retire candidate, while the code still reads it."""
            readers = sdlc.retro._key_readers(True)
            keys = {f"{s}.{k}" for s, ks in sdlc.CONFIG_KEYS.items() for k in ks} - set(sdlc.RETIRED_KEYS)
    >       assert sorted(k for k in keys if not readers.get(k)) == []
    E       AssertionError: assert ['commands.pr_rest'] == []
    E
    E         Left contains one more item: 'commands.pr_rest'
    E         Use -v to get more diff

    tests/test_surface.py:417: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_surface.py::test_every_key_has_a_reader - AssertionError: a...
    1 failed, 1052 passed, 1 skipped in 400.57s (0:06:40)

### Call 31

Command:
    sed -n 1,68p tests/test_pull_request.py; grep -n "_base_line\|_remote_tip" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
            _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))
            _git(root, "remote", "add", "origin", str(bare))
            _git(root, "push", "-q", "origin", "main")
        return root


    def _bare(tmp_path: Path) -> Path:
        return tmp_path / "github.com" / "o" / "r.git"


    # ---------------------------------------------------------------- phase 1: the key
    tests/test_base_pull.py:635:def test_a_close_on_a_branch_holding_the_remote_tip_lands(
    tests/test_land_pr.py:274:def _remote_tip(root: Path) -> str:
    tests/test_land_pr.py:288:    assert _tip(root) == _remote_tip(root) != old
    tests/test_land_pr.py:290:    assert state["base_tip"] == state["expected"] == _remote_tip(root), state
    tests/test_land_pr.py:294:    assert first["line"].split()[0] == "pulled" and first["to"] == _remote_tip(root), first
    tests/test_land_pr.py:327:    assert _tip(root) == old != _remote_tip(root)
    tests/test_land_pr.py:414:    assert code == 0 and _tip(root) == _remote_tip(root), out
    tests/test_train.py:5827:def test_a_remote_tip_gate_covers_the_train_and_lands_gate_full(tmp_path, capsys) -> None:
    tests/test_train.py:5847:def test_a_red_remote_tip_is_bisected_remotely(tmp_path, capsys) -> None:

### Call 32

Command:
    grep -n "sdlc.closing\.\|closing = " tests/test_pull_request.py | head -5; sed -n 2630,2660p scripts/closing.py; grep -n "class _Close" -A15 scripts/closing.py | head -25
Exit: 0
Stages: 0 0
Output:
        def count(span: str) -> int:
            said = sdlc._git(main, "rev-list", "--count", span) or "0"
            return int(said) if said.isdigit() else 0

    1297:class _Close:
    1298-    """What close's steps share, in place of the locals one long function held: the change and
    1299-    its settings, the refs and plans the preview works out, and the report every step writes
    1300-    into. Each `_step_*` takes it and returns an error, or None. A plain class, not a dataclass:
    1301-    this file is loaded by path and never registered in `sys.modules`, where `dataclass` looks
    1302-    up a class's module."""
    1303-
    1304-    def __init__(
    1305-        self,
    1306-        main: Path,
    1307-        report: dict,
    1308-        check_only: bool,
    1309-        cfg: dict,
    1310-        own_repo: bool,
    1311-        unavailable: str | None,
    1312-    ) -> None:

### Call 33

Command:
    sed -n 95,135p tests/test_pull_request.py
Exit: 0
Output:
        one runs through `Popen`, which `_spied()` doesn't see."""
        seen, ask = [], sdlc.closing._ask_remote

        def spy(main, *args, **more):
            seen.append(args)
            return ask(main, *args, **more)

        monkeypatch.setattr(sdlc.closing, "_ask_remote", spy)
        return seen


    def _only_the_base_read(ran: list, asked: list) -> list:
        """What either spy saw reach the remote for anything but the base branch, or build a commit
        without a checkout: none, for a local landing (685 R15)."""
        base = ("refs/heads/main", "+refs/heads/main:")
        return [
            a for a in [*ran, *asked]
            if a[0] in ("merge-tree", "commit-tree")
            or (a[0] in ("fetch", "ls-remote") and not any(w.startswith(base) for w in a))
        ]  # fmt: skip

### Call 34

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "exact_ref" 2>&1 | grep -E "assert|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
            assert listed[0].endswith("refs/heads/a/refs/heads/main") and len(listed) == 2, listed
    >       assert sdlc.closing._remote_tip(close, "main") == (ours, None)
    E       AssertionError: assert ('d194b3286bd...0789ac', None) == ('769a8bcbb25...791e75', None)
    1 failed, 548 deselected in 3.93s

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py")
    s = p.read_text()
    old = '''def _remote_tip(c: _Close, branch: str) -> tuple[str | None, str | None]:
        """(the commit `branch` is at on the remote, or None with no such branch; why it can't be
        read)."""
        made = _ask_remote(c.main, "ls-remote", c.remote, f"refs/heads/{branch}")
        if made.returncode != 0:
            return None, f"couldn't read {branch} on {c.remote}: {made.stderr.strip()}"
        return (made.stdout.split() or [None])[0], None
    '''
    new = '''def _remote_tip(c: _Close, branch: str) -> tuple[str | None, str | None]:
        """(the commit `branch` is at on the remote, or None with no such branch; why it can't be
        read)."""
        made = _ask_remote(c.main, "ls-remote", c.remote, f"refs/heads/{branch}")
        if made.returncode != 0:
            return None, f"couldn't read {branch} on {c.remote}: {made.stderr.strip()}"
        return _listed_tip(made.stdout, branch), None


    def _listed_tip(listed: str, branch: str) -> str | None:
        """The commit `ls-remote`'s output `listed` gives `refs/heads/<branch>` itself, or None: its
        pattern matches any ref ending in it (`refs/heads/a/refs/heads/main`), listed first (708 R14)."""
        named = [line.split() for line in listed.splitlines()]
        return next((w[0] for w in named if w[1:] == [f"refs/heads/{branch}"]), None)
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    # The pattern matches any ref ending in it (`refs/heads/a/refs/heads/main`): only the exact one.
        named = [ln.split() for ln in asked.stdout.splitlines()]
        tip = next((w[0] for w in named if w[1:] == [f"refs/heads/{trunk}"]), None)
        if tip is None:'''
    new = '''    tip = _listed_tip(asked.stdout, trunk)
        if tip is None:'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    if not made.stdout.strip():
            first = f"`git push -u {remote} {trunk}`, so a pull request has a base to go into"
            said = f"{remote} has no {trunk} yet: push it there first, {first}"
            return _found(name, False, said), None
        theirs, ours = made.stdout.split()[0], sdlc._git(main, "rev-parse", trunk)'''
    new = '''    theirs = _listed_tip(made.stdout, trunk)
        if theirs is None:
            first = f"`git push -u {remote} {trunk}`, so a pull request has a base to go into"
            said = f"{remote} has no {trunk} yet: push it there first, {first}"
            return _found(name, False, said), None
        ours = sdlc._git(main, "rev-parse", trunk)'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_pull_request.py -k "exact_ref or base_line or pr_check" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .........................                                                [100%]
    25 passed, 524 deselected in 4.80s

### Call 36

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "exact_ref" 2>&1 | grep -E "^E|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ('ccd310364c5...609a31', None) == ('b76583959ad...2844af', None)
    E
    E         At index 0 diff: 'ccd310364c5a6a5ec25649c2cee124121d609a31' != 'b76583959ad7283a0cb94f6c6deb9501dd2844af'
    E         Use -v to get more diff

### Call 37

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "exact_ref" 2>&1 | tail -1; uv run --group dev pytest -q -n 1 tests/test_base_pull.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed, 548 deselected in 0.26s
    87 passed in 39.40s

### Call 38

Command:
    grep -n "proposal_of\|checks_state" tests/test_archive.py | head; grep -n "statusCheckRollup\|def _fake_gh\|FAKE_GH\|pr view" tests/conftest.py | head -20
Exit: 0
Stages: 0 0
Output:
    450:FAKE_GH_PY = Path(__file__).resolve().with_name("fake_gh.py")
    451:FAKE_GH = f"""#!/usr/bin/env python3
    454:spec = importlib.util.spec_from_file_location("fake_gh", {str(FAKE_GH_PY)!r})
    471:    (bin_dir / "gh").write_text(FAKE_GH, encoding="utf-8", newline="\n")
    475:    monkeypatch.setenv("FAKE_GH_STATE", str(state))
    476:    monkeypatch.delenv("FAKE_GH_FAIL", raising=False)
    477:    monkeypatch.delenv("FAKE_GH_FAIL_FLAG", raising=False)
    478:    monkeypatch.delenv("FAKE_GH_START", raising=False)
    479:    monkeypatch.delenv("FAKE_GH_DEFAULT", raising=False)
    480:    monkeypatch.delenv("FAKE_GH_NOAUTH", raising=False)
    481:    monkeypatch.delenv("FAKE_GH_SLEEP", raising=False)
    482:    monkeypatch.delenv("FAKE_GH_FAIL_PR", raising=False)
    483:    monkeypatch.delenv("FAKE_GH_HOLD_PR", raising=False)
    484:    monkeypatch.delenv("FAKE_GH_REMOTE", raising=False)
    485:    monkeypatch.delenv("FAKE_GH_FAIL_AFTER", raising=False)
    486:    monkeypatch.delenv("FAKE_GH_LAG", raising=False)
    487:    monkeypatch.delenv("FAKE_GH_ASSOC", raising=False)
    488:    monkeypatch.delenv("FAKE_GH_PAGE", raising=False)

### Call 39

Command:
    grep -n "statusCheckRollup\|rules/branches\|protection\|def _pr_view\|\"checks\"\|def main\|FAKE_GH_STATE\|state\[\"" tests/fake_gh.py | head -40; grep -rn "checks_state\|proposal_of" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    8:named by `FAKE_GH_STATE` is the one store for both. The tests that keep a real process are named
    164:    """`gh args` answered from the state file `env["FAKE_GH_STATE"]` names: `(exit, stdout,
    188:    path = env["FAKE_GH_STATE"]
    423:    if args[0] == "api" and "/rules/branches/" in args[1]:
    430:    if args[0] == "api" and args[1].endswith("/protection/required_pull_request_reviews"):
    431:        # ... classic protection's pull request reviews, which GitHub shows only to an admin; ...
    581:                "statusCheckRollup": [], "mergeable": "MERGEABLE", "autoMergeRequest": None,
    tests/test_pr_reading.py:599:    found = sdlc._tracker_module("github").proposal_of(one)
    tests/test_pull_request.py:453:def test_the_checks_state(tmp_path, fake, rollup, said) -> None:
    tests/test_pull_request.py:468:def test_proposal_of_none_says_what_the_repo_allows(tmp_path, fake, monkeypatch) -> None:

### Call 40

Command:
    sed -n 400,450p tests/fake_gh.py; sed -n 560,620p tests/fake_gh.py; sed -n 430,470p tests/test_pull_request.py
Exit: 0
Output:
        ],
    )
    def test_the_checks_state(tmp_path, fake, rollup, said) -> None:
        """R4: a check run and a commit status are read alike."""
        n = _tracker(tmp_path).propose(CHANGE)["number"]
        fake.pr(n, statusCheckRollup=rollup)
        assert _tracker(tmp_path).proposal(n)["checks"] == said


    def test_an_unreadable_pull_request_is_unknown(tmp_path, fake, monkeypatch) -> None:
        """R4: never closed or merged, and it says why."""
        n = _tracker(tmp_path).propose(CHANGE)["number"]
        monkeypatch.setenv("FAKE_GH_FAIL_PR", "view")
        out = _tracker(tmp_path).proposal(n)
        assert out["state"] == "unknown" and "boom" in out["why"]


    def test_proposal_of_none_says_what_the_repo_allows(tmp_path, fake, monkeypatch) -> None:
        """R4: the repo's merge settings, or `unknown` with why."""
        fake.set(allows={"squashMergeAllowed": True})

### Call 41

Command:
    grep -n "portable\|_tracker_module\|^def _load\|^github\|^gh =\|^GH" tests/test_archive.py | head -20
Exit: 0
Stages: 0 0
Output:
    37:def _load():
    3205:    `portable`: CI's Windows job would fail it on the missing function."""
    3962:    found = sdlc._tracker_module("github").make(tmp_path, {"archive": {"target": "github"}})

### Call 42

Command:
    sed -n 30,60p tests/test_archive.py; sed -n 3195,3225p tests/test_archive.py; tail -30 tests/test_archive.py
Exit: 0
Output:
        from one `gh repo view --json viewerPermission` given its timeout: one of GitHub's five roles,
        or None with why for another value, a failed or signed-out `gh`, a timeout, or no JSON."""
        (tmp_path / "gh.json").write_text(
            json.dumps({"issues": [], "calls": [], "role": said}), encoding="utf-8"
        )
        found = sdlc._tracker_module("github").make(tmp_path, {"archive": {"target": "github"}})
        if said == "timeout":

            def hangs(self, *args, stdin=None, timeout=None):
                raise subprocess.TimeoutExpired(["gh", *args], timeout)

            monkeypatch.setattr(type(found), "_gh", hangs)
        answer = found.permission(7.0)
        assert answer["role"] == role and set(answer) == {"role", "why"}, answer
        assert (answer["why"] is None) is (role is not None), answer
        if said == "timeout":
            assert "timed out" in answer["why"], answer
            return
        calls = [c for c in gh()["calls"] if c[:2] == ["repo", "view"]]
        assert calls == [["repo", "view", "--json", "viewerPermission"]], calls

### Call 43

Command:
    grep -n 'report\["proposal"\]\|"proposal":\|report\[.proposed.\]\|c.answer\b\|c\.answer\[' scripts/closing.py | head -40
Exit: 0
Stages: 0 0
Output:
    2390:    if c.answer:
    2391:        c.report["pr"] = {k: v for k, v in c.answer.items() if k not in ("state", "head", "sha")}
    2492:    """Read the change's pull request into `c.answer`: why it can't be, or None. Once close has
    2501:        c.answer = dict(entry.get("seen") or {})
    2520:    c.answer = answer
    2710:    sha = (c.answer or {}).get("sha")
    2722:    merged = (c.answer or {}).get("state") == "merged"
    3599:    answer = dict(c.answer)
    3615:    if not c.check_only and (err := _save(c, seen=_seen(c.answer))):
    3617:    number, pr = _number(c), c.answer["number"]
    3647:    main, entry, sha = c.main, c.entry, c.answer.get("sha")
    3661:    if c.answer["head"] != entry["pushed"]:
    3662:        return (f"{pr} merged with {c.answer['head'][:10]} as its head, not "
    3719:        _save(c, seen=_seen(c.answer, problem="shape"))
    3778:    commit = f"{c.answer['sha']}^"
    3787:    entry, sha = c.entry, c.answer.get("sha")
    3818:    return _save(c, landed=c.answer["sha"], seen=_seen(c.answer))
    3868:    said = (c.answer or {}).get("state") or ("unknown" if unread else None)
    3891:            if c.answer["state"] == "merged":
    4391:        held = _held_here(c.main, c.tip, c.answer.get("sha"))

### Call 44

Command:
    sed -n 2300,2420p scripts/closing.py; sed -n 2490,2530p scripts/closing.py
Exit: 0
Output:
                f"couldn't read pull request {shown}: {answer['why']}. Nothing was changed; close "
                "again once it can be read"
            )
        if entry.get("number") is None:
            link = entry.get("url")
            ours = answer["url"] == link if link else answer["state"] == "open"
            if answer["state"] == "unknown" or not (ours or answer["head"] == entry["pushed"]):
                return None
            c.entry = {**entry, "number": answer["number"], "url": answer["url"]}
        c.answer = answer
        return None


    def _read_base(c: _Close) -> str | None:
        """Set `c.tip`, the base branch's commit on the remote: why it can't be read, or None. A close
        fetches it into the remote-tracking ref; `--check` only asks."""
        if c.check_only:
            c.tip, why = _remote_tip(c, c.trunk)
            return why or (None if c.tip else f"{c.remote} has no {c.trunk}")
        c.tip, why = _fetch_base(c.main, c.remote, c.trunk)

### Call 45

Command:
    grep -n "^def _seen" -A22 scripts/closing.py; grep -n "^def _check_pr" -A60 scripts/closing.py | head -90
Exit: 0
Stages: 0 0
Output:
    4399-    if not proposing and c.state != "proposed":
    4400-        names += [name for name, command in ran.items() if command]
    4401-    report.update({k: v for k, v in c.shown.items() if v})
    4402-    report["skipped"] = [f"{name} (--check)" for name in names]
    4403-    if report["refusals"]:
    4404-        return _emit(report, 1)
    4405-    lines = []
    4406-    if proposing:
    4407-        title, body = _pr_text(c)
    4408-        report["pr"] = {**report.get("pr", {}), "title": title, "body": body}
    4409-        lines = [title, "", *body.splitlines()]
    4410-    elif c.state == "proposed":
    4411-        lines = [report["next"]]
    4412-    # First, so a long pull request never cuts them off.
    4413-    folds = [
    4414-        f"Folded into the change: {f['author']}: {f['subject']} "
    4415-        f"({', '.join(map(_one_line, f['paths']))})"
    4416-        for f in (c.fold or {}).get("commits", [])
    4417-    ]
    4418-    if moves := [*folds, *_base_moves(c)]:

### Call 46

Command:
    cat >> tests/test_archive.py <<'EOF'


    # ---------------------------------------------------------------- a pull request's named checks (708)


    @pytest.mark.portable
    def test_proposal_of_reads_each_check_by_its_name() -> None:
        """708 R6: `check_runs` keys a check run by its `name` and a commit status by its `context`,
        each reduced by `checks_state()`'s rule, so a run and a status of one name are both read."""
        github = sdlc._tracker_module("github")
        pr = {"number": 7, "url": "u", "state": "OPEN", "statusCheckRollup": [
            {"__typename": "CheckRun", "name": "check", "status": "COMPLETED", "conclusion": "SUCCESS"},
            {"__typename": "StatusContext", "context": "check", "state": "FAILURE"},
            {"__typename": "CheckRun", "name": "lint", "status": "IN_PROGRESS", "conclusion": ""},
            {"__typename": "StatusContext", "context": "deploy", "state": "SUCCESS"},
        ]}  # fmt: skip
        said = github.proposal_of(pr)
        assert said["check_runs"] == {"check": "failing", "lint": "pending", "deploy": "passing"}
        assert said["checks"] == "failing", "the one-word rollup is kept as it was"
        assert github.proposal_of({**pr, "statusCheckRollup": []})["check_runs"] == {}


    PUSHED = "a" * 40


    @pytest.mark.portable
    @pytest.mark.parametrize(
        "answer, states, gate",
        [
            ({"state": "open", "head": PUSHED, "check_runs": {"check": "passing", "lint": "passing"}},
             {"check": "passing", "lint": "passing"}, "passed"),
            ({"state": "open", "head": PUSHED, "check_runs": {"check": "passing", "lint": "failing"}},
             {"check": "passing", "lint": "failing"}, "red"),
            ({"state": "open", "head": PUSHED, "check_runs": {"check": "passing", "lint": "pending"}},
             {"check": "passing", "lint": "pending"}, "waiting"),
            ({"state": "merged", "head": PUSHED, "check_runs": {"check": "passing"}},
             {"check": "passing", "lint": "missing"}, "waiting"),
            ({"state": "open", "head": "b" * 40, "check_runs": {"check": "passing", "lint": "passing"}},
             {"check": "unknown", "lint": "unknown"}, "waiting"),
            ({"state": "open", "head": PUSHED}, {"check": "unknown", "lint": "unknown"}, "waiting"),
            ({"state": "unknown", "head": None, "check_runs": None},
             {"check": "unknown", "lint": "unknown"}, "waiting"),
            (None, {"check": "unknown", "lint": "unknown"}, "waiting"),
        ],
    )  # fmt: skip
    def test_a_named_check_passes_only_when_read_passing_on_the_pushed_head(answer, states, gate):
        """708 R6: each named check's state on the commit close pushed, and `passed` only when every
        one is `passing`: `missing`, `unknown`, an unread pull request, a head that moved or a
        tracker giving no `check_runs` never makes it."""
        assert sdlc.closing.pr_gate(["check", "lint"], answer, PUSHED) == (states, gate)


    @pytest.mark.portable
    def test_the_required_checks_are_read_from_rulesets_and_protection() -> None:
        """708 R12: a ruleset's `required_status_checks` rule names its checks by `context`; classic
        protection by `contexts` and by each of `checks`; anything else names none."""
        github = sdlc._tracker_module("github")
        rules = [
            {"type": "pull_request", "parameters": {}},
            {"type": "required_status_checks", "parameters": {"required_status_checks": [
                {"context": "check", "integration_id": 15368}, {"context": "lint"},
            ]}},
            {"type": "required_status_checks", "parameters": {"required_status_checks": [
                {"context": "docs"},
            ]}},
            "junk",
        ]  # fmt: skip
        assert github.ruled_checks(rules) == {"check", "lint", "docs"}
        assert github.ruled_checks([{"type": "required_status_checks"}]) == set()
        assert github.ruled_checks({"message": "nope"}) == set()
        protection = {"contexts": ["check"], "checks": [{"context": "check"}, {"context": "e2e"}]}
        assert github.protected_checks(protection) == {"check", "e2e"}
        assert github.protected_checks({"contexts": None}) == set()
    EOF
    uv run --group dev pytest -q tests/test_archive.py -k "named_check or each_check or required_checks_are" 2>&1 | tail -4
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_archive.py::test_a_named_check_passes_only_when_read_passing_on_the_pushed_head[answer6-states6-waiting]
    FAILED tests/test_archive.py::test_a_named_check_passes_only_when_read_passing_on_the_pushed_head[None-states7-waiting]
    FAILED tests/test_archive.py::test_the_required_checks_are_read_from_rulesets_and_protection
    10 failed, 227 deselected in 0.51s

### Call 47

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/trackers/github.py")
    s = p.read_text()
    old = '''        state, head, sha, approvals, approved, changes_requested, checks, mergeable, behind,
            auto_merge, why}`.'''
    new = '''        state, head, sha, approvals, approved, changes_requested, checks, check_runs, mergeable,
            behind, auto_merge, why}`, `check_runs` each check's word by its name (`check_runs()`).'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "def _number(c" scripts/closing.py
Exit: 0
Output:
    2419:def _number(c: _Close) -> str:

### Call 48

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "named_check or each_check or required_checks_are" 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    ..........                                                               [100%]
    10 passed, 227 deselected in 0.11s

### Call 49

Command:
    grep -n "c.trunk = \|self.trunk = \|\.trunk =" scripts/closing.py | head; grep -n "def test.*proposed.*check\|def _propose_one\|def _close(\|def _merge(\|fake.merge\|def _shipped(" tests/test_pull_request.py | head -20
Exit: 0
Stages: 0 0
Output:
    1320:        self.trunk = ""
    1600:    c.trunk = trunk = c.cfg["git"]["base"]
    4513:        self.trunk = cfg["git"]["base"] or ""
    5286:        self.trunk = cfg["git"]["base"] or ""
    689:def _shipped(
    714:def _close(root: Path, ident: str, capsys, monkeypatch, **flags) -> tuple[int, dict]:
    1299:def _merge(tmp_path: Path, bare: Path, fake, branch: str, how: str = "rebase") -> str:

### Call 50

Command:
    sed -n 680,760p tests/test_pull_request.py; sed -n 1295,1330p tests/test_pull_request.py; grep -n "^def fake\|def pr(\|def set(" tests/conftest.py tests/fake_gh.py | head
Exit: 0
Stages: 1 0
Output:
            subprocess.run(["git", "-C", str(clone), *args], check=True, env=env, capture_output=True)

        head = _git(clone, "rev-parse", f"origin/{branch}")
        if how == "rebase":
            for sha in _git(clone, "rev-list", "--reverse", f"main..{head}").splitlines():
                run("cherry-pick", "--allow-empty", sha)
        elif how == "squash":
            run("merge", "--squash", "-q", head)
            run("commit", "-q", "-m", f"{branch} (#1)")
        else:
            run("merge", "-q", "--no-ff", "-m", f"Merge {branch}", head)
        _git(clone, "push", "-q", "origin", "main")
        sha = _git(clone, "rev-parse", "main")
        prs = fake()["prs"]
        pr = next(p for p in prs if p["headRefName"] == branch and p["state"] == "OPEN")
        fake.pr(pr["number"], state="MERGED", headRefOid=head, mergeCommit={"oid": sha})
        # Each issue its body closes, as GitHub acts on it, wherever in the text it says so.
        issues = fake()["issues"]
        for issue in issues:
            if issue["number"] in _closers(pr["body"]):

### Call 51

Command:
    sed -n 1330,1345p tests/test_pull_request.py && grep -n "^def test_a_proposed_change_waits\|^def test.*wait" tests/test_pull_request.py | head -5
Exit: 0
Stages: 0 0
Output:
            if issue["number"] in _closers(pr["body"]):
                issue["state"] = "CLOSED"
        fake.set(issues=issues)
        return sha


    def _proposed(root, capsys, monkeypatch, slug: str = "thing", **more) -> tuple[Path, str]:
        """A change shipped and proposed."""
        tree, branch = _shipped(root, slug, **more)
        code, out = _yes(root, branch[:3], capsys, monkeypatch)
        assert code == 0 and out["state"] == "proposed", out
        return tree, branch


    def test_an_open_pull_request_waits(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R15: exit 0, `proposed`, with the approvals, the checks and auto-merge said and nothing
    1344:def test_an_open_pull_request_waits(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    2218:def test_a_run_that_waits_approves_nothing_new(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    2921:def test_the_retrospective_counts_the_review_wait(
    2964:def test_status_and_the_board_say_what_a_proposed_change_waits_on(

### Call 52

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "close_check_reads or close_check_says" 2>&1 | grep -E "^E|passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    2 passed, 549 deselected in 2.70s

### Call 53

Command:
    uv run --group dev pytest -q tests/test_pull_request.py tests/test_archive.py -k "close_check_reads or named_check" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
            assert out["pr_gate"] == "passed", out
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...est-5336/test_close_check_reads_each_na0/repo', 'archive': {'target': 'github', 'location': Non
    E       assert ({'check': 'p...g'}, 'passed') == ({'check': 'u...'}, 'waiting')
    E
    E         At index 0 diff: {'check': 'passing', 'lint': 'passing'} != {'check': 'unknown', 'lint': 'unknown'}
    E         Use -v to get more diff
                 {"check": "passing", "lint": "passing"}, "passed"),
            """708 R6: each named check's state on the commit close pushed, and `passed` only when every

### Call 54

Command:
    uv run --group dev pytest -q tests/test_pull_request.py tests/test_archive.py -k "close_check_reads or each_check" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ({'check': 'p...g'}, 'passed') == ({'check': 'f...sing'}, 'red')
    E
    E         At index 0 diff: {'check': 'passing', 'lint': 'passing'} != {'check': 'failing', 'lint': 'passing'}
    E         Use -v to get more diff
    E       AssertionError: assert {'check': 'pa...t': 'pending'} == {'check': 'fa...y': 'passing'}
    E

### Call 55

Command:
    uv run --group dev pytest -q tests/test_pull_request.py tests/test_archive.py tests/test_pr_reading.py -k "close_check or each_check or named_check or required_checks_are or proposal or checks_state" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .................................                                        [100%]
    33 passed, 853 deselected in 5.79s

### Call 56

Command:
    grep -n "def _pr_check\|def test.*pr_check\|cmd_pr_check" tests/test_pull_request.py | head -10
Exit: 0
Stages: 0 0
Output:
    3065:def _pr_check(root: Path, capsys) -> tuple[int, dict, dict]:
    3068:    code = sdlc.closing.cmd_pr_check(root)
    3073:def test_pr_check_on_a_repo_that_is_ready(tmp_path, fake, remote, capsys) -> None:
    3122:def test_pr_check_names_each_prerequisite_unmet(
    3203:def test_pr_check_s_numbers_stand_above_every_one_history_used(
    3220:def test_pr_check_s_numbers_are_unknown_when_github_can_t_say(
    3236:def test_pr_check_s_register_is_met_on_issues_alone(tmp_path, fake, remote, capsys) -> None:
    3251:def test_pr_check_s_advice_never_fails_it(tmp_path, fake, remote, capsys) -> None:
    3265:def test_pr_check_says_what_it_couldn_t_read(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    3459:    code = sdlc.closing.cmd_pr_check(root, setup=True)

### Call 57

Command:
    sed -n 3040,3125p tests/test_pull_request.py
Exit: 0
Output:
        [
            ("tracker", lambda r, f, m: _set_config(r, '[archive]\ntarget = "none"\n'), "github"),
            ("numbers", lambda r, f, m: _set_config(r, '[archive]\ntarget = "none"\n'), "github"),
            ("remote", lambda r, f, m: _git(r, "remote", "rename", "origin", "up"), "release.remote"),
            ("gh signed in", lambda r, f, m: m.setenv("FAKE_GH_SIGNED_OUT", "1"), "gh auth login"),
            ("rebase merging", lambda r, f, m: f.set(allows={"rebaseMergeAllowed": False}), "GitHub"),
            ("git", lambda r, f, m: m.setattr(sdlc.closing, "GIT_NEEDED", (99, 0)), "99.0 or later"),
            ("base branch", lambda r, f, m: _git(r, "commit", "-q", "--allow-empty", "-m", "mine"),
             "/sdlc:publish"),
            ("base branch", lambda r, f, m: _behind_theirs(r), "git pull --ff-only"),
            ("closes", lambda r, f, m: _half_closed(r), "/sdlc:close 001"),
            ("deploys", lambda r, f, m: _open_deploy(r), "sdlc.py deployed 000"),
            ("register", lambda r, f, m: _set_config(r, GITHUB), "/sdlc:setup register"),
            ("numbers above history", lambda r, f, m: _last_id(r, 7, m, 5), "open and close 2 "),
        ],
    )  # fmt: skip
    def test_pr_check_names_each_prerequisite_unmet(
        tmp_path, fake, remote, capsys, monkeypatch, name, broken, do
    ) -> None:
        """R29: each on its own, with what to do, and exit 1."""

### Call 58

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "required_checks or no_required_checks" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 558 deselected in 0.37s

### Call 59

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "requires_the_named_checks or no_required_checks" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'required checks'
    E       KeyError: 'required checks'
    E       KeyError: 'required checks'
    E       KeyError: 'required checks'
    E       KeyError: 'required checks'
    E       KeyError: 'required checks'

### Call 60

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "requires_the_named_checks or no_required_checks or pr_check" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: GET calls alone
    E       assert False
    E        +  where False = all(<generator object test_pr_check_says_whether_github_requires_the_named_checks.<locals>.<genexpr> at 0x1094276b0>)
    E       AssertionError: GET calls alone
    E       assert False
    E        +  where False = all(<generator object test_pr_check_says_whether_github_requires_the_named_checks.<locals>.<genexpr> at 0x1095efe00>)
    E       AssertionError: GET calls alone
    E       assert False

### Call 61

Command:
    grep -n '"calls"' tests/fake_gh.py | head -5; sed -n 186,200p tests/fake_gh.py
Exit: 0
Output:
    191:    st = _load(path) if os.path.exists(path) else {"issues": [], "calls": []}
    192:    st["calls"].append(args)

    def _answer(args, read_stdin, env, hang, stdout, stderr) -> None:
        path = env["FAKE_GH_STATE"]
        fail = env.get("FAKE_GH_FAIL", "")
        start = int(env.get("FAKE_GH_START", "0"))
        st = _load(path) if os.path.exists(path) else {"issues": [], "calls": []}
        st["calls"].append(args)

        def say(value="") -> None:
            stdout.write(f"{value}\n")

        def warn(value="") -> None:
            stderr.write(f"{value}\n")

        def save():

### Call 62

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "requires_the_named_checks or no_required_checks or pr_check" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 0 0 0
Output:
    32 passed, 527 deselected in 5.61s

### Call 63

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "requires_the_named_checks" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'name': 'required checks', 'state': 'unmet', 'do': "main doesn't require check, lint, so GitHub would merge without waiting for them: require each in a ruleset on main, or unset git.pr_checks"}
    E       assert 'unmet' == 'met'
    E
    E         - met

### Call 64

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "requires_the_named_checks" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    7 passed, 552 deselected in 1.24s

### Call 65

Command:
    grep -n "LANDED_GATES" scripts/*.py plugins/factory/scripts/*.py tests/*.py | head -20; sed -n 210,230p scripts/metrics.py; sed -n 4280,4330p plugins/factory/scripts/landing.py
Exit: 0
Output:
                return _attempt_kind(tip["exit"], tip.get("scope")) if mine else "train"
        else:
            path = factory.land_gate_path(folder, factory.land_round(folder) or 1)
            attempts = (factory.read_gate_file(path) or {"attempts": []})["attempts"]
            tip = next((a for a in reversed(attempts) if a["verdict"] == "PASS"), None)
            if tip is not None:
                return _attempt_kind(tip["exit"], tip["scope"])
        base = named[0]["base"] if named else factory._base(root)
        return "none" if base is not None and factory._base_check(root, base) is None else None


    def _landed_gate(root: Path, folder: Path) -> str | None:
        """`land --close`'s amend of the landing's record into its commit (`_amend_record()`), its
        `Sdlc-Landed:` line given `gate=<kind>` (`gate_kind()`) in the same amend, written last, any
        `gate=` before it replaced, the line's other keys as they were (484 R11). Read after the
        train's record is written, so git is asked nothing it wasn't already (326). A rerun that finds
        the field current changes nothing it wouldn't have, and with no kind to read the line is left
        as it is. Why not, or None."""
        kind = gate_kind(root, folder)
        message = factory._git(root, "log", "-1", "--format=%B") if kind else None

### Call 66

Command:
    sed -n 1825,1840p tests/test_land.py; sed -n 3125,3150p tests/test_metrics.py; sed -n 2035,2045p scripts/metrics.py; sed -n 2205,2265p scripts/retro.py; sed -n 3820,3845p scripts/retro.py; grep -n "def test.*landings_gated\|Landings gated\|gated_landings\|landed_gates" tests/test_retro.py | head
Exit: 0
Stages: 0 0
Output:
            return []
        k, s, w = gated["kinds"], gated["seconds"], gated["ready_wait"]
        kinds = ", ".join(f"{kind} {k[kind]}" for kind in (*sdlc.metrics.LANDED_GATES, "unknown"))
        saved = gated["saved_s"]["estimate"]
        # A report from before 572 counted no remote landing gate.
        far = s.get("land_remote")
        far = f", land_remote median {_secs(far['median'])} ({far['n']})" if far else ""
        return [
            f"- Landings gated: {kinds}, of {k['n']}; alone {gated['alone']['changes']} of "
            f"{gated['alone']['n']}; landing gates ran check median {_secs(s['check']['median'])} "
            f"({s['check']['n']}), land_rest median {_secs(s['land_rest']['median'])} "
            f"({s['land_rest']['n']}){far}; saved about {_secs(saved)} (an estimate); ready and "
            f"waiting alone median {_num(w['alone']['median'])} ({w['alone']['n']}), in trains "
            f"median {_num(w['trains']['median'])} ({w['trains']['n']})."
        ]


    def _accepts_text(accepts: dict | None) -> list[str]:
    6669:    assert ("- Landings gated: full 3, reused 1, rest 1, train 1, none 1, unknown 1, of 8; alone "
    6696:def test_landings_gated_is_null_with_nothing_to_count(tmp_path: Path) -> None:

### Call 67

Command:
    sed -n 6600,6700p tests/test_retro.py
Exit: 0
Output:
            ("002-tip", "gate=full", "2 of 2", _land_gate(300.0)),
        ]
        for name, landed, train, gate in window:
            files = {"decision.md": READY, "runs/land-step.md": _land_step(),
                     "runs/land-train.md": f"# {name} — landing train\n\nTRAIN: {train}\n",
                     "build/land-1.gate.md": gate}  # fmt: skip
            _factory(root, name, files, own=(f"Sdlc-Landed: by=auto {landed}",))
        [bisect] = sdlc.run_records.read_gate_attempts(_land_gate(5.0, "bisect"))
        assert bisect["scope"] == "bisect", "never full"
        gated = _pipeline(root)["landing"]["gated"]
        assert gated["seconds"] == {"check": {"median": 300.0, "n": 1},
                                    "land_rest": {"median": None, "n": 0},
                                    "land_remote": {"median": None, "n": 0}}, gated  # fmt: skip


    def test_landings_gated_is_null_with_nothing_to_count(tmp_path: Path) -> None:
        """484 R12: with no factory landing, every count is 0 and every median and the estimate
        null, never 0."""
        root = _repo(tmp_path)
        _factory(root, "001-unlanded", {"decision.md": READY})

### Call 68

Command:
    grep -n "gate=full\|\"gate\"\]" tests/test_metrics.py | head -5; grep -n "def test_landings_gated_is_null" -A25 tests/test_retro.py | head -30
Exit: 0
Stages: 0 0
Output:
    6702-    assert gated["kinds"]["n"] == 0 and gated["alone"] == {"changes": 0, "n": 0}
    6703-    assert gated["seconds"]["check"] == {"median": None, "n": 0}
    6704-    assert gated["saved_s"] == {"estimate": None, "n": 0}
    6705-    assert gated["ready_wait"]["alone"] == {"median": None, "n": 0}
    6706-
    6707-
    6708-def test_round_check_misses_need_a_scoped_change(tmp_path: Path) -> None:
    6709-    """321 R8: with no landed change gated by a round check, nothing is divided: the rate is null,
    6710-    never 0, and `pipeline_counts()` says the change wasn't scoped."""
    6711-    root = _repo(tmp_path)
    6712-    _factory(root, "001-full", {
    6713-        "decision.md": READY, "runs/land-step.md": _land_step(),
    6714-        "build/round-1.gate.md": _gate_file(("PASS", 300.0, 9.0)),
    6715-        "runs/ejections.jsonl": _ejected("gate"),
    6716-    })  # fmt: skip
    6717-    out = _pipeline(root)
    6718-    assert out["round_check"] == {"changes": 0, "missed": 0, "ejections": 0, "rate": None, "n": 0}
    6719-    assert out["gates"]["window"]["round_check"]["seconds"]["n"] == 0
    6720-    counts = sdlc.run_records.pipeline_counts(
    6721-        lambda rel: {"decision.md": READY, "runs/ejections.jsonl": _ejected("gate", "review")}.get(

### Call 69

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py")
    s = p.read_text()
    old = '''def test_landings_gated_is_null_with_nothing_to_count(tmp_path: Path) -> None:'''
    new = '''def test_a_landing_gated_by_its_pull_request_counts_as_pr(tmp_path: Path) -> None:
        """708 R11: `gate=pr` is a kind of its own, never `unknown`, and its `pr_rest` attempt moves
        neither `check`'s median nor `land_rest`'s."""
        root = _repo(tmp_path)
        files = {"decision.md": READY, "runs/land-step.md": _land_step(),
                 "runs/land-train.md": "# 001-pr — landing train\\n\\nTRAIN: 1 of 1\\n",
                 "build/land-1.gate.md": _land_gate(20.0, "pr_rest")}  # fmt: skip
        _factory(root, "001-pr", files, own=("Sdlc-Landed: by=person gate=pr",))
        gated = _pipeline(root)["landing"]["gated"]
        assert (gated["kinds"]["pr"], gated["kinds"]["unknown"], gated["kinds"]["n"]) == (1, 0, 1)
        assert gated["seconds"]["check"]["n"] == gated["seconds"]["land_rest"]["n"] == 0, gated
        assert "pr 1, none 0, unknown 0, of 1" in _part(_report(root), "Speed")


    def test_landings_gated_is_null_with_nothing_to_count(tmp_path: Path) -> None:'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    assert gated["kinds"] == {"full": 3, "reused": 1, "rest": 1, "train": 1, "none": 1,
                                  "unknown": 1, "n": 8}  # fmt: skip'''
    new = '''    assert gated["kinds"] == {"full": 3, "reused": 1, "rest": 1, "train": 1, "pr": 0, "none": 1,
                                  "unknown": 1, "n": 8}  # fmt: skip'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    assert ("- Landings gated: full 3, reused 1, rest 1, train 1, none 1, unknown 1, of 8; alone "'''
    new = '''    assert ("- Landings gated: full 3, reused 1, rest 1, train 1, pr 0, none 1, unknown 1, of 8; "
                "alone "'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)

    p = Path("tests/test_land.py")
    s = p.read_text()
    old = '''    assert factory.landing.GATE_KINDS == sdlc.metrics.LANDED_GATES
    '''
    new = '''    assert factory.landing.GATE_KINDS == sdlc.metrics.LANDED_GATES
        assert "pr" in factory.landing.GATE_KINDS, "708 R11: a pull request's checks gated it"
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "def test_a_machine_class_reads_back_as_written" tests/test_metrics.py
Exit: 0
Output:
    3147:def test_a_machine_class_reads_back_as_written() -> None:

### Call 70

Command:
    grep -n "LANDED_GATES\|\"gate\"" scripts/metrics.py | head; grep -n "Sdlc-Landed: by=" tests/test_metrics.py | head -3
Exit: 0
Stages: 0 0
Output:
    217:and read back as `landed["gate"]`: `full`, `[commands] check` ran on the change's own stacked
    1268:        "gate": 0,
    1288:        "agent", "away", "blocked", "gate", "question", "extra", "harness", "command", "prompts",
    1373:                stop["kind"] = "gate"
    1434:            stops.append({"stage": current or "build", "kind": "gate", "reply": "approve"})
    1521:        if stop["kind"] == "gate":
    1548:        "stops": sum(s["gate"] + s["question"] + s["extra"] for s in stages.values()),
    1915:USE_STEPS = ("gate", "build", "check", "precheck", "accept", "agent")
    1994:            "gate": s["gate"],
    2041:LANDED_GATES = ("full", "reused", "rest", "train", "none")
    1065:    tip = metrics.parse_trailers("Sdlc-Landed: by=autopilot unreviewed=1")
    1088:    tip = metrics.parse_trailers("Sdlc-Landed: by=person impact=minor proposed=major unreviewed=2")
    1095:    unset = metrics.parse_trailers("Sdlc-Landed: by=person impact=patch proposed=unset")

### Call 71

Command:
    sed -n 1060,1100p tests/test_metrics.py
Exit: 0
Output:
                                  "person")  # fmt: skip
        counted = sum(by_person[st] in ("yes", "fixed", "no") for st in ("ship", "close"))
        assert counted and by_person["of"] - first["of"] == counted, (by_person, first)


    def test_sdlc_landed_reads_back_impact_and_proposed() -> None:
        """275 R5: a landing whose person changed the impact says so on `Sdlc-Landed`, `impact=` and
        `proposed=` before any `unreviewed=`, read back as fields of `landed`, and the module's
        contract documents both."""
        tip = metrics.parse_trailers("Sdlc-Landed: by=person impact=minor proposed=major unreviewed=2")
        assert tip["landed"] == {
            "by": "person",
            "impact": "minor",
            "proposed": "major",
            "unreviewed": 2,
        }
        unset = metrics.parse_trailers("Sdlc-Landed: by=person impact=patch proposed=unset")
        assert unset["landed"] == {"by": "person", "impact": "patch", "proposed": "unset"}
        doc = " ".join(metrics.__doc__.split())
        assert "`impact=<part>`" in doc and "`proposed=<part|unset>`" in doc, "documented"

### Call 72

Command:
    uv run --group dev pytest -q tests/test_metrics.py tests/test_land.py tests/test_retro.py -k "reads_back_as_pr or landed_gate_kinds or gated_by_its_pull or counts_how_landings" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'pr' in ('full', 'reused', 'rest', 'train', 'none')
    E        +  where ('full', 'reused', 'rest', 'train', 'none') = metrics.LANDED_GATES
    E       AssertionError: 708 R11: a pull request's checks gated it
    E       assert 'pr' in ('full', 'reused', 'rest', 'train', 'none')
    E        +  where ('full', 'reused', 'rest', 'train', 'none') = <module 'factory_landing' from '<path-to-clone>/.claude/worktrees/708-pr-landing-remote-check-is-the-gate/plugins/factory/scripts/landing.py'>.GATE_KIND
    E        +    where <module 'factory_landing' from '<path-to-clone>/.claude/worktrees/708-pr-landing-remote-check-is-the-gate/plugins/factory/scripts/landing.py'> = factory.landing
    E       AssertionError: assert {'full': 3, '...rain': 1, ...} == {'full': 3, '...rain': 1, ...}
    E

### Call 73

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/metrics.py")
    s = p.read_text()
    old = 'LANDED_GATES = ("full", "reused", "rest", "train", "none")'
    new = 'LANDED_GATES = ("full", "reused", "rest", "train", "pr", "none")'
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''on a later change's commit, covered it; `none`, the base branch names no `[commands] check`. A
    reader names all five.'''
    new = '''on a later change's commit, covered it; `pr`, the change landed through a pull request whose checks
    the base branch names in `[git] pr_checks` were its gate (708); `none`, the base branch names no
    `[commands] check`. A reader names all six.'''
    assert s.count(old) == 1, "doc"; s = s.replace(old, new)
    p.write_text(s)
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    old = 'GATE_KINDS = ("full", "reused", "rest", "train", "none")'
    new = 'GATE_KINDS = ("full", "reused", "rest", "train", "pr", "none")'
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    p = Path("scripts/retro.py")
    s = p.read_text()
    old = '''    check = [g["seconds"] for g in here if g["scope"] not in ("land_rest", "bisect")]'''
    new = '''    check = [g["seconds"] for g in here if g["scope"] not in ("land_rest", "bisect", "pr_rest")]'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''    `check`'s and `land_rest`'s apart, a bisect's in neither (564 R10);'''
    new = '''    `check`'s and `land_rest`'s apart, a bisect's and a pull request gate's `pr_rest` in neither
        (564 R10, 708);'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "SCOPE_RE\|def read_gate_attempts" -A3 scripts/run_records.py | head -20
Exit: 0
Stages: 0 0
Output:
    3397:SCOPE_RE = re.compile(r"^Scope: (round|land_rest|bisect)\s*$")
    3398-# Where an attempt ran when a remote decided it (572 R7): the last line before `Build:`. `Scope:`
    3399-# still says what part of the check ran; an attempt without this line ran here, a remote's 75
    3400-# fallback included.
    --
    3484:def read_gate_attempts(text: str) -> list[dict]:
    3485-    """A gate record's attempts, oldest first, each its verdict, build, exit, seconds and slot
    3486-    wait (`waited`, None for an attempt from before the `Waited:` line), the command it ran
    3487-    (`command`, None before the `Command:` line), its `scope` (`round` for a round check's
    --
    3509:        elif attempts and (m := SCOPE_RE.match(line)):
    3510-            attempts[-1]["scope"] = m.group(1)
    3511-        elif attempts and (m := REMOTE_RE.match(line)):
    3512-            attempts[-1]["remote"] = m.group(1)

### Call 74

Command:
    sed -n 3390,3398p scripts/run_records.py; sed -n 3484,3495p scripts/run_records.py; grep -rn "SCOPE_RE\|round|land_rest|bisect" plugins/ scripts/ tests/ | grep -v "^scripts/run_records.py:339" | head
Exit: 0
Stages: 0 0 0
Output:
    TAIL_RE = re.compile(r"^Last \d+ lines of its output:\s*$")
    # A round check's attempt (321), a landing's run of `land_rest` (484 R10), or a bisected train
    # prefix's run of `bisect_check` (564 R6): the line after `Command:`; an attempt without it is full.
    SCOPE_RE = re.compile(r"^Scope: (round|land_rest|bisect)\s*$")
    # Where an attempt ran when a remote decided it (572 R7): the last line before `Build:`. `Scope:`
    def read_gate_attempts(text: str) -> list[dict]:
        """A gate record's attempts, oldest first, each its verdict, build, exit, seconds and slot
        wait (`waited`, None for an attempt from before the `Waited:` line), the command it ran
        (`command`, None before the `Command:` line), its `scope` (`round` for a round check's
        attempt, `land_rest` for a landing's remainder, `bisect` for a bisected prefix's, else
        `full`), the remote that decided it (`remote`, the key `REMOTE_RE` reads, else None, 572), the
        acceptance checks that ran
        out of time (`timed_out`, as `TIMED_OUT_RE` reads them, else None), its `source` (`check` for
        one taken from a `factory.py check`, 559, else None) and its output's tail,
        unindented (`tail`, [] for none), read by line as `factory.py`'s `read_gate_file()` reads one:
        the output is indented, so a line of it never reads as the record's."""
        attempts: list[dict] = []
    plugins/factory/scripts/factory.py:5844:        elif attempts and (m := run_records.SCOPE_RE.match(line)):
    scripts/run_records.py:3509:        elif attempts and (m := SCOPE_RE.match(line)):
    tests/test_modules.py:2129:    "BUILD_RE", "SECONDS_RE", "WAITED_RE", "DEPTH_RE", "TRAIN_GATE_RE", "SCOPE_RE",

### Call 75

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/run_records.py")
    s = p.read_text()
    old = '''# prefix's run of `bisect_check` (564 R6): the line after `Command:`; an attempt without it is full.
    SCOPE_RE = re.compile(r"^Scope: (round|land_rest|bisect)\\s*$")'''
    new = '''# prefix's run of `bisect_check` (564 R6), or, where a pull request's named checks are the gate
    # (708), a landing's run of `pr_rest` and the red those checks gave (`pr`): the line after
    # `Command:`; an attempt without it is full.
    SCOPE_RE = re.compile(r"^Scope: (round|land_rest|bisect|pr_rest|pr)\\s*$")'''
    assert s.count(old) == 1, "re"; s = s.replace(old, new)
    old = '''    attempt, `land_rest` for a landing's remainder, `bisect` for a bisected prefix's, else
        `full`),'''
    new = '''    attempt, `land_rest` for a landing's remainder, `bisect` for a bisected prefix's, `pr_rest`
        and `pr` for a pull request gate's remainder and its checks' red (708), else `full`),'''
    assert s.count(old) == 1, "doc"; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_metrics.py tests/test_land.py tests/test_retro.py -k "reads_back_as_pr or landed_gate_kinds or gated_by_its_pull or counts_how_landings or gate_kinds" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: , written by `land --close` from the passing gate that covered the change: `full` (`check` ran on its own stacked commit, or `commands.land_remote` passed in its place, its attempt `Remote: land_remote`: `gate=` says
    E       assert ['full', 'reu...rain', 'none'] == ['full', 'reu... 'pr', 'none']
    E
    E         At index 4 diff: 'none' != 'pr'
    E         Right contains one more item: 'none'
    E         Use -v to get more diff
    1 failed, 4 passed, 1141 deselected in 3.45s

### Call 76

Command:
    grep -n "an earlier gate at the train's tip, on a later change's commit) or" docs/REFERENCE.md; sed -n 3525,3540p docs/REFERENCE.md
Exit: 0
Output:
    3534:check left out), `train` (an earlier gate at the train's tip, on a later change's commit) or
    marshal added to a train under way, one that became ready after the yes and had no signal, says
    `Sdlc-Landed: by=auto joined=mid-train`, `joined=` right after `by=` and before the rest: an
    extension of the line, `by=` still one of its three values and never `person`, since you never
    saw it. Its last field
    says how the landing was gated, `gate=<kind>`, written by `land --close` from the passing gate
    that covered the change: `full` (`check` ran on its own stacked commit, or `commands.land_remote`
    passed in its place, its attempt `Remote: land_remote`: `gate=` says what ran, never where),
    `reused` (its round gate
    passed on the tree that lands, and nothing ran), `rest` (`commands.land_rest` ran what its round
    check left out), `train` (an earlier gate at the train's tip, on a later change's commit) or
    `none` (the base names no `commands.check`); a line without it, every landing from before, is
    unknown, never a gate. Close carries
    the unreviewed count to `Sdlc-Totals` as `unreviewed=`, beside `auto=`, on a landed change whose
    commit has it; no other change has the field.

    **A factory run's words mid-run.** Three kinds of words reach a run while it builds, each recorded

### Call 77

Command:
    uv run --group dev pytest -q tests/test_metrics.py tests/test_land.py tests/test_retro.py -k "reads_back_as_pr or landed_gate_kinds or gated_by_its_pull or counts_how_landings or gate_kinds or gated" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 0 0 0
Output:
    16 passed, 1130 deselected in 5.31s

### Call 78

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "gated_by_its_pull" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'kinds': {'full': 0, 'reused': 0, 'rest': 0, 'train': 0, ...}, 'alone': {'changes': 1, 'n': 1}, 'seconds': {'check': ...d_rest': {'median': None, 'n': 0}, 'land_remote': {'median': None, 'n': 0}}, 'saved_s': {'estim
    E       assert 1 == 0
    1 failed, 486 deselected in 1.41s

### Call 79

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "gated_by_its_pull" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed, 486 deselected in 1.44s

### Call 80

Command:
    sed -n 3720,3760p plugins/factory/scripts/landing.py; sed -n 3925,4120p plugins/factory/scripts/landing.py
Exit: 0
Output:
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
        nothing = shown is not None and not shown.get("refusals") and shown.get("state") is None
        if nothing and folder.is_dir():
            mine.pop("direct", None)
            factory.train.write_train(main, state)
            return _close_stopped(root, folder, f"{why}. Nothing landed: run `git pull --ff-only` in "
                                  "the main checkout, then /sdlc-factory:land again")  # fmt: skip
        return factory.emit({"change": name, "refusals": [why], "way_on": f"/sdlc:close {num}"}, 1)


    def _direct_resume(root: Path, folder: Path, state: dict) -> int | None:

### Call 81

Command:
    sed -n 1,140p tests/test_land_pr.py; grep -n "^def " tests/test_land_pr.py
Exit: 0
Output:
    702:def test_nothing_is_proposed_before_the_gate(tmp_path, fake, remote, capsys) -> None:
    721:def test_a_repo_that_switches_to_pull_requests_mid_train(tmp_path, fake, remote, capsys) -> None:
    747:def _clocked(monkeypatch, on_pause=None) -> list[float]:
    764:def _reads(calls: list[list[str]], num: str = "001") -> int:
    768:def _proposed(root: Path, capsys, *slugs: str) -> list[Path]:
    777:def _run_train(root: Path, capsys) -> tuple[int, dict]:
    781:def _on_remote(bare: Path, branch: str) -> str:
    785:def test_the_loop_waits_then_stops_at_wait(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    826:def test_a_stale_proposal_is_never_pushed_again(
    848:def test_a_closed_pull_request_stops_the_train(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    868:def test_stop_leaves_a_proposed_change_proposed(tmp_path, fake, remote, capsys) -> None:
    894:def _kill_after_close(monkeypatch) -> None:
    908:def _kill_before_close_records(monkeypatch) -> None:
    921:def _kill_in_the_finish(monkeypatch) -> None:
    937:def test_a_killed_train_proposes_once(tmp_path, fake, remote, capsys, monkeypatch, kill) -> None:
    967:def test_a_resumed_stale_proposal_goes_on_only_for_close_s_own_push(
    1010:def test_a_merge_onto_a_moved_base_gates_the_next_again(tmp_path, fake, remote, capsys) -> None:
    1041:def test_autopilot_builds_on_while_a_proposal_waits(tmp_path, monkeypatch) -> None:
    1106:def _a_close(root: Path, name: str, trailer: str | None, *parents: str) -> str:
    1118:def test_a_close_subject_alone_never_finishes_a_proposed_change(tmp_path, capsys) -> None:

### Call 82

Command:
    sed -n 150,270p tests/test_land_pr.py; sed -n 400,470p tests/test_land_pr.py; sed -n 500,720p tests/test_land_pr.py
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

### Call 83

Command:
    grep -n 'state\["way"\]\|state.get("way")\|"way":' plugins/factory/scripts/*.py | head; grep -n "def _base_check\|def _base_command\|def _base(" -A14 plugins/factory/scripts/factory.py | head -60
Exit: 0
Stages: 0 0
Output:
    1717-    commands = data.get("commands")
    1718-    value = commands.get(key) if isinstance(commands, dict) else None
    1719-    return value if isinstance(value, str) and value.strip() else None
    1720-
    1721-
    1722:def _base_check(root: Path, base: str) -> str | None:
    1723-    """`[commands] check` as the base branch holds it (`_base_command()`)."""
    1724-    return _base_command(root, base, "check")
    1725-
    1726-
    1727-def _round_remote(root: Path) -> bool:
    1728-    """Whether the base branch names `round_check` and `round_remote`, so a builder's `check` runs
    1729-    the round gate off this machine first (`cmd_check()`, 571): what `command_kind()` is told for
    1730-    a `factory.py check` (577), and what opens the wide room to an agent's `small` command
    1731-    (`machine_pool._machine()`, 598), which every `load_config()` reads: so the base's config is
    1732-    read once a commit a process (`_base_file()`), as `_base_command()` would read each key, a
    1733-    blank value or a file that won't parse naming none. False with no base branch."""
    1734-    try:
    1735-        data = tomllib.loads(_base_file(root, SDLC_CONFIG.as_posix(), by_name=True) or "")
    1736-    except tomllib.TOMLDecodeError:

### Call 84

Command:
    sed -n 905,930p plugins/factory/scripts/train.py
Exit: 0
Output:
            "ejections": [],
            # The marshal's calls and the failures it reads (596): its plan due once two or more
            # changes are live, set below once begin knows which are.
            "marshal": {"plan": None, "calls": []}, "failures": [],
            # What the question named for each close to run, `{id}` unfilled (555 R6): a close through
            # a pull request runs with the yes only while close names these.
            "close_plans": {"deploy": factory.landing.base_deploy(main),
                            "cleanup": factory.landing.base_cleanup(main)},
            "began": factory._utc_now(),
        }  # fmt: skip
        if way:
            # Each change it doesn't add then lands directly (686 R7, R8).
            state["way"] = way
        # A change whose cases gave a result the question never showed is left out before any branch
        # moves (632 R6): the yes approved running them, never a result nobody read.
        shown, ways = factory.landing.read_shown(main)[0], {}
        unseen = {}
        for r in picked:
            tree = Path(r["worktree"])
            folder = tree / factory.work_rel(tree) / r["change"]

### Call 85

Command:
    grep -n "covers(" plugins/factory/scripts/*.py scripts/*.py | grep -v "def covers"
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:187:    attempt is never read as either (`train.covers()`, 564 R9): it only settles the bisect."""
    plugins/factory/scripts/landing.py:199:            if factory.train.covers(g) and _is_ancestor(root, stacked, g["commit"]):
    plugins/factory/scripts/landing.py:572:def _covers(paths: list[str], named: list[str]) -> list[str]:
    plugins/factory/scripts/landing.py:581:    covered = set(_covers(paths, named))
    plugins/factory/scripts/landing.py:588:    return [s for s, _ in recover if not _covers(paths, recover_subjects(s) or [])]
    plugins/factory/scripts/landing.py:4308:        tip = next((g for g in reversed(took) if factory.train.covers(g)), None)
    plugins/factory/scripts/train.py:31:it was told, and its pass never covers a change (`covers()`), so the tip, and whatever lands, is
    plugins/factory/scripts/train.py:381:    (`covers()`, 564 R9), and each gate it took part in."""
    plugins/factory/scripts/train.py:387:    tip = next((g for g in reversed(gates) if covers(g)), None)
    plugins/factory/scripts/train.py:2038:        if green == m and covers(verdicts[m]):
    scripts/closing.py:4521:        self.key = ""  # what a yes to this run covers, `_release_covers()`'s
    scripts/closing.py:4580:    r.key = _release_covers(r, _release_units(r.plan))
    scripts/closing.py:4663:def _release_covers(r: _ReleasePr, units: list[dict]) -> str:
    scripts/closing.py:4949:    r.key = _release_covers(r, entry["plan"])
    scripts/closing.py:4971:    r.key = _release_covers(r, entry["plan"])

### Call 86

Command:
    sed -n 178,215p plugins/factory/scripts/landing.py; sed -n 370,395p plugins/factory/scripts/train.py
Exit: 0
Output:
    def train_record(state: dict, name: str, gates: list[dict]) -> str:
        """`runs/land-train.md`: the change's place in the train, what it stacked on, the tip's gate
        (verdict, commit, the change folder whose gate file holds it), never a bisect's pass
        (`covers()`, 564 R9), and each gate it took part in."""
        order = state["order"]
        k, n = order.index(name) + 1, len(order)
        before = [c for c in order[: k - 1] if not state["changes"][c].get("ejected")]
        lines = [f"# {name} — landing train", "", f"TRAIN: {k} of {n}"]
        lines.append(f"STACKED ON: {before[-1] if before else state['base']}")
        tip = next((g for g in reversed(gates) if covers(g)), None)
        if tip:
            lines.append(f"TIP GATE: PASS {tip['commit'][:12]} {tip['file']}")
        if tip and (said := _gate_reused(tip)):
            # The round attempt the tip's gate stood on (484 R6); never a `GATE:` line.
            ran = f" then {said['ran']}" if said["ran"] else ""
            lines.append(f"REUSED GATE: {said['from']} attempt {said['attempt']} tree "
                         f"{said['tree'][:12]}{ran}")  # fmt: skip
        lines += [f"GATE: {g['prefix']} {g['verdict']} {g['commit'][:12]} {g['file']}" for g in gates]

### Call 87

Command:
    grep -n "train_record(\|_train_took_part(" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:3782:        _write_train_record(root, folder, state, folder.name)
    plugins/factory/scripts/landing.py:4300:    in a train, the newest PASS among the gates it took part in (`_train_took_part()`), `train`
    plugins/factory/scripts/landing.py:4306:        took = factory.train._train_took_part(root, named[0], folder.name)
    plugins/factory/scripts/landing.py:4455:def _write_train_record(root: Path, folder: Path, state: dict, name: str) -> None:
    plugins/factory/scripts/landing.py:4456:    text = factory.train.train_record(
    plugins/factory/scripts/landing.py:4457:        state, name, factory.train._train_took_part(root, state, name)
    plugins/factory/scripts/train.py:367:def _train_took_part(root: Path, state: dict, name: str) -> list[dict]:
    plugins/factory/scripts/train.py:378:def train_record(state: dict, name: str, gates: list[dict]) -> str:
    plugins/factory/scripts/train.py:2733:        factory.landing._write_train_record(tree, folder, state, name)

### Call 88

Command:
    grep -n "terms.local\|def _leak\|leak" tests/test_train.py | head -20
Exit: 0
Stages: 0 0
Output:
    5594:# A line the repo's leak scan refuses, split so this file holds none.
    5598:def _leaked(tree: Path) -> None:
    5608:def test_a_leak_in_the_folder_is_a_red_landing_gate(tmp_path, capsys, ran) -> None:
    5609:    """484 D6: a line the leak scan refuses, written in the change's folder after its round gate,
    5611:    `check`), with nothing run: the record says `Exit: leak` and names the file and line, never
    5622:    _leaked(tree)
    5626:    assert eject["change"] == tree.name and "(exit leak)" in eject["reason"], eject
    5628:    assert not [r for r in readings if r.get("gate_reused")], "a leak reuses nothing"
    5630:    assert text.startswith("GATE: FAIL\n") and "Exit: leak\n" in text, text
    5637:def test_a_leak_under_the_tip_ejects_the_change_that_holds_it(tmp_path, capsys) -> None:
    5639:    so a leak in the first change's folder reddens the tip's gate, the bisection finds the first
    5644:    _leaked(aa)
    5659:    """594: a term of the main checkout's `.sdlc/terms.local` in a doc the change edits, outside
    5667:    ignore = ".claude/worktrees/\n.sdlc/terms.local\n"
    5669:    (root / ".sdlc" / "terms.local").write_text(f"{TERM}\n", encoding="utf-8", newline="\n")
    5682:    assert text.startswith("GATE: FAIL\n") and "Exit: leak\n" in text, text
    5697:    read as clean: `pushed_leaks()` gives `UNLISTED`, which reddens the gate."""
    5699:    (root / ".sdlc" / "terms.local").write_text(f"{TERM}\n", encoding="utf-8", newline="\n")
    5700:    assert factory.train.pushed_leaks(root) == []
    5702:    assert factory.train.pushed_leaks(root) == [factory.train.UNLISTED]

### Call 89

Command:
    sed -n 5590,5636p tests/test_train.py; cat tests/train_driver.py | head -80
Exit: 0
Stages: 0 0
Output:
        capsys,
        begin: list[Path] | None = None,
        by: str = "auto",
        resolve=None,
        review=None,
        arbitrate=None,
        mend=None,
        reask=None,
        checks=None,
        strict: bool = False,
        limit: int = 80,
        until=None,
        builder=None,
        patch_review=None,
        patch_arbitrate=None,
        marshal=None,
    ) -> list[dict]:
        """Run the train as the land skill did, step by step, in process. With `begin`, first begin
        one over those worktrees' changes `by` auto or person, unless one is under way.
        `resolve(tree, files)` writes a resolution, unless the reading says it was `replayed` or

### Call 90

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''def _ungated(main: Path, base: str) -> str | None:
        """Why the train gates nothing, or None while the base branch names a `[commands] check`
        (217 R6): read from the base branch each time, never stored in the train's state."""
        if factory._base_check(main, base) is not None:
            return None''', '''def _ungated(main: Path, base: str, state: dict | None = None) -> str | None:
        """Why the train gates nothing, or None while the base branch names a `[commands] check`
        (217 R6), or its pull requests' named checks are the gate (`landing.pr_gated()`, 708), whose
        leak scan runs at the tip all the same: read from the base branch each time, never stored in
        the train's state."""
        if factory._base_check(main, base) is not None or factory.landing.pr_gated(main, state):
            return None''')
    rep('''        "ungated": _ungated(main, base), "problems": [], "marshal": [],''',
        '''        "ungated": _ungated(main, base, state), "problems": [], "marshal": [],''')
    rep('''    red, which `gate --land` runs there in `check`'s place, when `bisect_for()` gives one (564 R3)."""

        def bisecting(step: dict) -> dict:''', '''    red, which `gate --land` runs there in `check`'s place, when `bisect_for()` gives one (564 R3).
        Where the pull requests' named checks are the gate (`landing.pr_gated()`, 708 R4), nothing is
        reused: `gate --land` runs the leak scan and `[commands] pr_rest` at each prefix it names."""
        if factory.landing.pr_gated(main, state):
            return _named_gate(main, cfg, state, trees)

        def bisecting(step: dict) -> dict:''')
    rep('''    evidence names the upper again, `rerun` (614 R9, `_pair_rerun()`)."""
        base = state["base"]
        if factory._base_check(main, base) is None:
            return None''', '''    evidence names the upper again, `rerun` (614 R9, `_pair_rerun()`). Where the pull requests'
        named checks are the gate (`landing.pr_gated()`, 708 R4), a gate is due whatever `check` says,
        and a `pr_rest` PASS covers (`covers()`, R5)."""
        base = state["base"]
        gated = factory.landing.pr_gated(main, state)
        if factory._base_check(main, base) is None and not gated:
            return None''')
    rep('''        if green == m and covers(verdicts[m]):''', '''        if green == m and covers(verdicts[m], gated):''')
    rep('''def covers(gate: dict) -> bool:
        """Whether a train's gate entry is a PASS that covers what it gated (564 R9): any PASS but a
        bisect's, which only settles the bisect, never a tip or a landing. The one rule every reader
        that takes a train's PASS as a change's gate asks."""
        return gate["verdict"] == "PASS" and gate.get("scope") != "bisect"''', '''def covers(gate: dict, pr_gated: bool = False) -> bool:
        """Whether a train's gate entry is a PASS that covers what it gated (564 R9): any PASS but a
        bisect's, which only settles the bisect, never a tip or a landing, and but a `pr_rest` one
        unless the pull requests' named checks are the gate now, `pr_gated` (`landing.pr_gated()`,
        708 R5): a base that stopped naming them gates the tip again with `check`. The one rule every
        reader that takes a train's PASS as a change's gate asks."""
        scope = gate.get("scope")
        return gate["verdict"] == "PASS" and scope != "bisect" and (scope != "pr_rest" or pr_gated)''')
    rep('''    record is still there; None otherwise, which runs `check`."""
        live = _gating(state)''', '''    record is still there; None otherwise, which runs `check`, or, where the pull requests' named
        checks are the gate (`landing.pr_gated()`, 708 R4), `pr_rest`."""
        if factory.landing.pr_gated(tree, state):
            return None
        live = _gating(state)''')
    p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 21, in <module>
      File "<stdin>", line 6, in rep
    AssertionError:     red, which `gate --land` runs there in `check`'s place, when `bisect_for()` gives one (564 R3)."""

        def bisecting(step: dict) -> dict:
    ok

### Call 91

Command:
    git diff --stat plugins/factory/scripts/train.py; sed -n 1958,1972p plugins/factory/scripts/train.py
Exit: 0
Output:
        """`_named_gate()`'s step, but that a `gate` it names on a change whose round gate passed on
        the tree that lands (`reusable_gate()`, 484) is settled: a full-scope one by a reused PASS
        (`_reuse_gate()`), read back as the prefix's verdict, and the step named again; a round-scope
        one, when `land_rest_for()` gives one, names it in the step's `rest`, which `gate --land` runs
        in `check`'s place. Each reuse settles a prefix, so the loop ends. A folder or pushed file the
        leak scan refuses (`leak_lines()`, 484 D6, 594) is never reused: its `gate` is named, and is
        red. A prefix
        the reuse rules leave to run, below a red tip, names in `bisect` the `bisect_check` that
        `gate --land` runs there in `check`'s place, when `bisect_for()` gives one (564 R3)."""

        def bisecting(step: dict) -> dict:
            if cut := bisect_for(trees[step["change"]], state, step["change"]):
                step["bisect"] = cut[0]
            return step

### Call 92

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''def _ungated(main: Path, base: str) -> str | None:
        """Why the train gates nothing, or None while the base branch names a `[commands] check`
        (217 R6): read from the base branch each time, never stored in the train's state."""
        if factory._base_check(main, base) is not None:
            return None''', '''def _ungated(main: Path, base: str, state: dict | None = None) -> str | None:
        """Why the train gates nothing, or None while the base branch names a `[commands] check`
        (217 R6), or its pull requests' named checks are the gate (`landing.pr_gated()`, 708), whose
        leak scan runs at the tip all the same: read from the base branch each time, never stored in
        the train's state."""
        if factory._base_check(main, base) is not None or factory.landing.pr_gated(main, state):
            return None''')
    rep('''        "ungated": _ungated(main, base), "problems": [], "marshal": [],''',
        '''        "ungated": _ungated(main, base, state), "problems": [], "marshal": [],''')
    rep('''    `gate --land` runs there in `check`'s place, when `bisect_for()` gives one (564 R3)."""

        def bisecting(step: dict) -> dict:''', '''    `gate --land` runs there in `check`'s place, when `bisect_for()` gives one (564 R3). Where the
        pull requests' named checks are the gate (`landing.pr_gated()`, 708 R4), nothing is reused:
        `gate --land` runs the leak scan and `[commands] pr_rest` at each prefix it names."""
        if factory.landing.pr_gated(main, state):
            return _named_gate(main, cfg, state, trees)

        def bisecting(step: dict) -> dict:''')
    rep('''    evidence names the upper again, `rerun` (614 R9, `_pair_rerun()`)."""
        base = state["base"]
        if factory._base_check(main, base) is None:
            return None''', '''    evidence names the upper again, `rerun` (614 R9, `_pair_rerun()`). Where the pull requests'
        named checks are the gate (`landing.pr_gated()`, 708 R4), a gate is due whatever `check` says,
        and a `pr_rest` PASS covers (`covers()`, R5)."""
        base = state["base"]
        gated = factory.landing.pr_gated(main, state)
        if factory._base_check(main, base) is None and not gated:
            return None''')
    rep('''        if green == m and covers(verdicts[m]):''', '''        if green == m and covers(verdicts[m], gated):''')
    rep('''def covers(gate: dict) -> bool:
        """Whether a train's gate entry is a PASS that covers what it gated (564 R9): any PASS but a
        bisect's, which only settles the bisect, never a tip or a landing. The one rule every reader
        that takes a train's PASS as a change's gate asks."""
        return gate["verdict"] == "PASS" and gate.get("scope") != "bisect"''', '''def covers(gate: dict, pr_gated: bool = False) -> bool:
        """Whether a train's gate entry is a PASS that covers what it gated (564 R9): any PASS but a
        bisect's, which only settles the bisect, never a tip or a landing, and but a `pr_rest` one
        unless the pull requests' named checks are the gate now, `pr_gated` (`landing.pr_gated()`,
        708 R5): a base that stopped naming them gates the tip again with `check`. The one rule every
        reader that takes a train's PASS as a change's gate asks."""
        scope = gate.get("scope")
        return gate["verdict"] == "PASS" and scope != "bisect" and (scope != "pr_rest" or pr_gated)''')
    rep('''    record is still there; None otherwise, which runs `check`."""
        live = _gating(state)''', '''    record is still there; None otherwise, which runs `check`, or, where the pull requests' named
        checks are the gate (`landing.pr_gated()`, 708 R4), `pr_rest`."""
        if factory.landing.pr_gated(tree, state):
            return None
        live = _gating(state)''')
    p.write_text(s)
    EOF
    git diff --stat plugins/factory/scripts/train.py
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 53, in <module>
      File "<stdin>", line 6, in rep
    AssertionError:     record is still there; None otherwise, which runs `check`."""
        live = _gating(state)

### Call 93

Command:
    grep -n "^def bisect_for" -A8 plugins/factory/scripts/train.py
Exit: 0
Output:
    2417:def bisect_for(tree: Path, state: dict, name: str) -> tuple[str, dict, str] | None:
    2418-    """What a landing gate on change `name`, in `tree`, runs in `check`'s place at a bisected
    2419-    prefix (564 R3), once the reuse rules settled nothing there: the base branch's
    2420-    `[commands] bisect_check`, the `BISECT_ENV` it is told (the absolute path of the tip's red
    2421-    record, from the tip change's worktree, and the red attempt's number), and the `Bisects:` line
    2422-    its attempt records. Only while `name` is live and not the train's last change, the tip has a
    2423-    red (`_tip_red()`), and its record is still there; None otherwise, which runs `check`."""
    2424-    live = _gating(state)
    2425-    if name not in live or name == live[-1]:

### Call 94

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''def _ungated(main: Path, base: str) -> str | None:
        """Why the train gates nothing, or None while the base branch names a `[commands] check`
        (217 R6): read from the base branch each time, never stored in the train's state."""
        if factory._base_check(main, base) is not None:
            return None''', '''def _ungated(main: Path, base: str, state: dict | None = None) -> str | None:
        """Why the train gates nothing, or None while the base branch names a `[commands] check`
        (217 R6), or its pull requests' named checks are the gate (`landing.pr_gated()`, 708), whose
        leak scan runs at the tip all the same: read from the base branch each time, never stored in
        the train's state."""
        if factory._base_check(main, base) is not None or factory.landing.pr_gated(main, state):
            return None''')
    rep('''        "ungated": _ungated(main, base), "problems": [], "marshal": [],''',
        '''        "ungated": _ungated(main, base, state), "problems": [], "marshal": [],''')
    rep('''    `gate --land` runs there in `check`'s place, when `bisect_for()` gives one (564 R3)."""

        def bisecting(step: dict) -> dict:''', '''    `gate --land` runs there in `check`'s place, when `bisect_for()` gives one (564 R3). Where the
        pull requests' named checks are the gate (`landing.pr_gated()`, 708 R4), nothing is reused:
        `gate --land` runs the leak scan and `[commands] pr_rest` at each prefix it names."""
        if factory.landing.pr_gated(main, state):
            return _named_gate(main, cfg, state, trees)

        def bisecting(step: dict) -> dict:''')
    rep('''    evidence names the upper again, `rerun` (614 R9, `_pair_rerun()`)."""
        base = state["base"]
        if factory._base_check(main, base) is None:
            return None''', '''    evidence names the upper again, `rerun` (614 R9, `_pair_rerun()`). Where the pull requests'
        named checks are the gate (`landing.pr_gated()`, 708 R4), a gate is due whatever `check` says,
        and a `pr_rest` PASS covers (`covers()`, R5)."""
        base = state["base"]
        gated = factory.landing.pr_gated(main, state)
        if factory._base_check(main, base) is None and not gated:
            return None''')
    rep('''        if green == m and covers(verdicts[m]):''', '''        if green == m and covers(verdicts[m], gated):''')
    rep('''def covers(gate: dict) -> bool:
        """Whether a train's gate entry is a PASS that covers what it gated (564 R9): any PASS but a
        bisect's, which only settles the bisect, never a tip or a landing. The one rule every reader
        that takes a train's PASS as a change's gate asks."""
        return gate["verdict"] == "PASS" and gate.get("scope") != "bisect"''', '''def covers(gate: dict, pr_gated: bool = False) -> bool:
        """Whether a train's gate entry is a PASS that covers what it gated (564 R9): any PASS but a
        bisect's, which only settles the bisect, never a tip or a landing, and but a `pr_rest` one
        unless the pull requests' named checks are the gate now, `pr_gated` (`landing.pr_gated()`,
        708 R5): a base that stopped naming them gates the tip again with `check`. The one rule every
        reader that takes a train's PASS as a change's gate asks."""
        scope = gate.get("scope")
        return gate["verdict"] == "PASS" and scope != "bisect" and (scope != "pr_rest" or pr_gated)''')
    rep('''    red (`_tip_red()`), and its record is still there; None otherwise, which runs `check`."""
        live = _gating(state)''', '''    red (`_tip_red()`), and its record is still there; None otherwise, which runs `check`, or,
        where the pull requests' named checks are the gate (`landing.pr_gated()`, 708 R4), `pr_rest`."""
        if factory.landing.pr_gated(tree, state):
            return None
        live = _gating(state)''')
    p.write_text(s)
    EOF
    git diff --stat plugins/factory/scripts/train.py
Exit: 0
Output:
     plugins/factory/scripts/train.py | 41 +++++++++++++++++++++++++++-------------
     1 file changed, 28 insertions(+), 13 deletions(-)

### Call 95

Command:
    sed -n 4470,4480p plugins/factory/scripts/landing.py; python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''    attempt is never read as either (`train.covers()`, 564 R9): it only settles the bisect."""
        base = factory._base(root)
        command = factory._base_check(root, base) if base else None
        if command is None:
            return None
        # In a train the tip's gate stands in for each change's own: a PASS on a commit that has the
        # change's stacked commit as an ancestor gated this change as it stands in the stack.
        named = factory.train.train_names(root, folder)
        if named is not None:
            state, mine = named
            stacked = mine.get("stacked")
            for g in reversed(state["gates"]):
                if factory.train.covers(g) and _is_ancestor(root, stacked, g["commit"]):''', '''    attempt is never read as either (`train.covers()`, 564 R9): it only settles the bisect. Where
        the pull requests' named checks are the gate (`pr_gated()`, 708 R4), its command is the base
        branch's `[commands] pr_rest`, or the leak scan alone, whatever `check` says."""
        base = factory._base(root)
        named = factory.train.train_names(root, folder)
        gated = pr_gated(root, named[0] if named else None)
        command = factory._base_check(root, base) if base else None
        if gated:
            command = factory._base_command(root, base, "pr_rest") or PR_SCAN_ONLY
        if command is None:
            return None
        # In a train the tip's gate stands in for each change's own: a PASS on a commit that has the
        # change's stacked commit as an ancestor gated this change as it stands in the stack.
        if named is not None:
            state, mine = named
            stacked = mine.get("stacked")
            for g in reversed(state["gates"]):
                if factory.train.covers(g, gated) and _is_ancestor(root, stacked, g["commit"]):''')
    rep('''    `build/land-<n>.gate.md`. With none, `none` when the base branch names no `[commands] check`
        (asked only then, 326), else None: no covering attempt to read."""
        named = factory.train.train_names(root, folder)
        if named:
            took = factory.train._train_took_part(root, named[0], folder.name)
            # A bisect's pass covers nothing (564 R9).
            tip = next((g for g in reversed(took) if factory.train.covers(g)), None)''', '''    `build/land-<n>.gate.md`. With none, `none` when the base branch names no `[commands] check`
        (asked only then, 326), else None: no covering attempt to read. Where the pull requests' named
        checks are the gate (`pr_gated()`), `pr`, whatever covered it at the tip (708 R11)."""
        named = factory.train.train_names(root, folder)
        if pr_gated(root, named[0] if named else None):
            return "pr"
        if named:
            took = factory.train._train_took_part(root, named[0], folder.name)
            # A bisect's pass covers nothing (564 R9).
            tip = next((g for g in reversed(took) if factory.train.covers(g)), None)''')
    rep('''    text = factory.train.train_record(
            state, name, factory.train._train_took_part(root, state, name)''', '''    text = factory.train.train_record(
            state, name, factory.train._train_took_part(root, state, name), pr_gated(root, state)''')
    rep('''def pr_gated(root: Path, state: dict | None = None) -> bool:''', '''# A pull request gate's command where the base branch names no `[commands] pr_rest` (708 R4): its
    # leak scan alone, run before every push.
    PR_SCAN_ONLY = "(the leak scan alone: the base names no [commands] pr_rest)"


    def pr_gated(root: Path, state: dict | None = None) -> bool:''')
    p.write_text(s)
    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()
    rep('''def train_record(state: dict, name: str, gates: list[dict]) -> str:''', '''def train_record(state: dict, name: str, gates: list[dict], pr_gated: bool = False) -> str:''')
    rep('''    tip = next((g for g in reversed(gates) if covers(g)), None)
        if tip:
            lines.append(f"TIP GATE''', '''    tip = next((g for g in reversed(gates) if covers(g, pr_gated)), None)
        if tip:
            lines.append(f"TIP GATE''')
    p.write_text(s)
    EOF
    sed -n 4475,4485p plugins/factory/scripts/landing.py
Exit: 0
Output:
        return True


    def _write_train_record(root: Path, folder: Path, state: dict, name: str) -> None:
        text = factory.train.train_record(
            state, name, factory.train._train_took_part(root, state, name)
        )
        (folder / factory.run_records.LAND_TRAIN).parent.mkdir(parents=True, exist_ok=True)
        (folder / factory.run_records.LAND_TRAIN).write_text(text, encoding="utf-8", newline="\n")
            return False
        moved = _z_listing(root, "diff", "--name-only", "--no-renames", "-z", old, new)
        if moved is None or any(p != register for p in moved):
            return False
        for mine in live:
            if mine.get("on") and mine.get("stacked"):
                own = _z_listing(root, "diff", "--name-only", "-z", mine["on"], mine["stacked"],
                                 "--", register)  # fmt: skip
                if own != []:
                    return False
        return True

### Call 96

Command:
    grep -n "^landing = \|^train = \|landing\.through_pr\|landing\.pr_refusals" plugins/factory/scripts/factory.py | head -5; grep -n "def _leak_output" -A12 plugins/factory/scripts/factory.py
Exit: 0
Output:
    16690:landing = _load_landing()
    16708:train = _load_train()
    6987:def _leak_output(in_folders: list[str], pushed: list[str] = ()) -> str:
    6988-    """A landing gate's output for the lines the leak scan refuses (`train.leak_scan()`, 484 D6,
    6989-    594): each `<change>/<path>:<line>` in a change folder, with the command that rewrites them,
    6990-    and each `<path>:<line>` in the code or docs the landing pushes, which the change's builder
    6991-    fixes; never the text."""
    6992-    parts = ["gate: not run: the leak scan refuses lines the landing would push\n"]
    6993-    if in_folders:
    6994-        said = "\n".join(f"  {line}" for line in in_folders)
    6995-        parts.append(
    6996-            "in the change folders close would push (a home path, a change cited by its bare "
    6997-            f"number, a term in .sdlc/terms.local):\n{said}\n"
    6998-            "rewrite them (factory.py defuse <id> rewrites the shapes), then land again\n"
    6999-        )

### Call 97

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''    key = "build" if build else "check"
        command = _base_command(root, base, key)
        if command is None:
            why = f"the base branch's .sdlc/config.toml has no [commands] {key}"
            return emit({"refusals": [why]}, 1)''', '''    key = "build" if build else "check"
        command = _base_command(root, base, key)
        # 708 R4: where the pull requests' named checks are the gate, a landing's own gate is the leak
        # scan and the base branch's `pr_rest`, whatever `check` says.
        gated = land and not build and not patch and landing.pr_gated(
            root, (train.train_names(root, folder) or (None,))[0]
        )
        if command is None and not gated:
            why = f"the base branch's .sdlc/config.toml has no [commands] {key}"
            return emit({"refusals": [why]}, 1)''')
    rep('''        found = train.reusable_gate(named[0], folder.name) if named and not leaks else None
            if ran := train.land_rest_for(root, base, found):''', '''        found = train.reusable_gate(named[0], folder.name) if named and not leaks else None
            if gated:
                # 708 R4: no reuse, no `land_rest`, no `bisect_check` and no remote: the remainder the
                # pull requests' checks leave out, here, or the leak scan alone.
                command, scope = _base_command(root, base, "pr_rest"), "pr_rest"
            elif ran := train.land_rest_for(root, base, found):''')
    rep('''    if leaks:
            # Red with nothing run, so no slot is taken: no check's verdict could clear it (484 D6).
            slot, waited, seconds, busy = None, 0, 0.0, None
            code, exit_text, output = None, "leak", _leak_output(in_folders, pushed)
        else:''', '''    if leaks:
            # Red with nothing run, so no slot is taken: no check's verdict could clear it (484 D6).
            slot, waited, seconds, busy = None, 0, 0.0, None
            code, exit_text, output = None, "leak", _leak_output(in_folders, pushed)
        elif command is None:
            # 708 R4: a pull request gate with no `pr_rest`, its leak scan clean: nothing else runs.
            slot, waited, seconds, busy = None, 0, 0.0, None
            command, code, exit_text = landing.PR_SCAN_ONLY, 0, "0"
            output = "gate: the leak scan found nothing; the pull requests' named checks are the gate\\n"
        else:''')
    p.write_text(s)
    EOF
    git diff --stat
Exit: 0
Output:
     .sdlc/setup.json                   |   4 +-
     docs/REFERENCE.md                  |   5 +-
     plugins/factory/scripts/factory.py |  18 +++++-
     plugins/factory/scripts/landing.py |  45 ++++++++++++--
     plugins/factory/scripts/train.py   |  45 +++++++++-----
     scripts/closing.py                 |  80 +++++++++++++++++++++++--
     scripts/metrics.py                 |   7 ++-
     scripts/retro.py                   |   5 +-
     scripts/run_records.py             |  10 ++--
     scripts/sdlc.py                    |  19 +++++-
     scripts/trackers/github.py         |  67 ++++++++++++++++++++-
     tests/fake_gh.py                   |   8 +++
     tests/test_archive.py              |  73 +++++++++++++++++++++++
     tests/test_land.py                 |   1 +
     tests/test_metrics.py              |   9 +++
     tests/test_pull_request.py         | 117 +++++++++++++++++++++++++++++++++++++
     tests/test_retro.py                |  19 +++++-
     tests/test_sdlc.py                 |  42 +++++++++++++
     18 files changed, 527 insertions(+), 47 deletions(-)

### Call 98

Command:
    sed -n 1035,1060p tests/test_land_pr.py; tail -30 tests/test_land_pr.py; grep -n "def cmd_train" -A6 plugins/factory/scripts/train.py | head
Exit: 0
Stages: 0 0
Output:
        _a_close(root, name, "Sdlc-LandedVia: way=local commits=1")
        side = _git(root, "commit-tree", _git(root, "rev-parse", "main^{tree}"), "-m", "aside")
        _a_close(root, name, "Sdlc-LandedVia: way=pr commits=1", side)
        assert closed_on_base(root, state, name) is None, "no Close close proposed"
        code, out = _run(capsys, factory.train._train_reading, root, factory.load_config(root)[0],
                         state)  # fmt: skip
        assert out["next"] == "stop" and "/sdlc:close 001 by hand" in out["reason"], out
        assert f"no Close {name} that close proposed" in out["reason"], out
        assert mine["landed"] is None, "never recorded landed"
        made = _a_close(root, name, "Sdlc-Base: abc\nSdlc-LandedVia: way=pr commits=1")
        assert closed_on_base(root, state, name) == made
        mine["proposed"].pop("commits")
        assert closed_on_base(root, state, name) == made, "no count recorded: any count"
    748:def cmd_train(
    749-    root: Path,
    750-    begin: list[str] | None = None,
    751-    by: str | None = None,
    752-    eject: str | None = None,
    753-    stop: bool = False,
    754-    run: bool = False,

### Call 99

Command:
    cat >> tests/test_land_pr.py <<'EOF'


    # ---------------------------------------------------------------- 708: the pull request's checks


    # The base names `check` and `lint` as its pull requests' gate, and GitHub requires both.
    GATED = PR + 'pr_checks = ["check", "lint"]\n'
    REQUIRED = [{"type": "required_status_checks", "parameters": {"required_status_checks": [
        {"context": "check"}, {"context": "lint"},
    ]}}]  # fmt: skip


    def _logged(tmp_path: Path, word: str) -> str:
        """A command that appends `word` to `ran.log` beside the host, and passes."""
        return f"echo {word} >> {json.dumps(str(tmp_path / 'ran.log'))}"


    def _ran(tmp_path: Path) -> list[str]:
        log = tmp_path / "ran.log"
        return log.read_text(encoding="utf-8").split() if log.is_file() else []


    def _gated_repo(tmp_path: Path, fake, rest: str | None = "rest", config: str = GATED) -> Path:
        """A host whose base names `pr_checks`, GitHub requiring them, its `check` logging `check` and,
        with `rest`, its `pr_rest` logging `rest`."""
        if rest:
            config = config.replace("[git]", f"[commands]\npr_rest = {json.dumps(_logged(tmp_path, rest))}"
                                    "\n[git]", 1)  # fmt: skip
        fake.set(land={"rules": REQUIRED})
        return _repo(tmp_path, config, check=_logged(tmp_path, "check"))


    def _gate_text(tree: Path) -> str:
        return factory.land_gate_path(_folder(tree), 1).read_text(encoding="utf-8")


    def test_pr_gated_is_read_from_the_base_branch_alone(tmp_path, fake, remote, capsys) -> None:
        """708 R2: the mode only where the base's committed config says `land = "pr"` and names
        `pr_checks`, the train not begun `--way direct`; never a change's own worktree's."""
        root = _gated_repo(tmp_path, fake)
        assert factory.landing.pr_gated(root) and factory.landing.pr_gated(root, {"base": "main"})
        assert not factory.landing.pr_gated(root, {"base": "main", "way": "direct"}), "direct"
        local = _repo(tmp_path / "local", GITHUB + '[git]\npr_checks = ["check"]\n')
        assert not factory.landing.pr_gated(local), "a local base naming pr_checks"
        plain = _repo(tmp_path / "plain")
        tree = _ready(plain, "aa")
        (tree / ".sdlc" / "config.toml").write_text(GATED, encoding="utf-8", newline="\n")
        _git(tree, "commit", "-q", "-am", "my own gate")
        assert not factory.landing.pr_gated(tree), "a change's own config"


    def test_a_change_naming_its_own_pr_checks_is_gated_in_full(
        tmp_path, fake, remote, capsys
    ) -> None:
        """708 R2, R3: a change whose own worktree sets `pr_checks` lands as today: `check` at its
        tip, a full attempt, no `pr_rest`."""
        rest = json.dumps(_logged(tmp_path, "rest"))
        root = _repo(tmp_path, PR, check=_logged(tmp_path, "check"))
        tree = _ready(root, "aa")
        own = GATED.replace("[git]", f"[commands]\npr_rest = {rest}\n[git]", 1)
        (tree / ".sdlc" / "config.toml").write_text(own, encoding="utf-8", newline="\n")
        assert _begin(root, capsys)[0] == 0
        reading = _to(root, capsys)
        assert reading["next"] == "close", reading
        assert _ran(tmp_path) == ["check"] and "Scope:" not in _gate_text(tree)


    def test_a_pr_landing_naming_no_checks_runs_check_at_its_tip(
        tmp_path, fake, remote, capsys
    ) -> None:
        """708 R3: with `pr_checks` unset, a pull request's landing runs `check` at its tip and
        nothing else, and lands `gate=full`."""
        rest = json.dumps(_logged(tmp_path, "rest"))
        config = PR.replace("[git]", f"[commands]\npr_rest = {rest}\n[git]", 1)
        root = _repo(tmp_path, config, check=_logged(tmp_path, "check"))
        tree = _ready(root, "aa")
        assert _begin(root, capsys)[0] == 0
        reading = _to(root, capsys)
        assert reading["next"] == "close" and _ran(tmp_path) == ["check"], reading
        assert "Scope:" not in _gate_text(tree)
        assert factory.landing.gate_kind(tree, _folder(tree)) == "full"


    def test_the_pull_request_gate_runs_the_leak_scan_and_pr_rest_alone(
        tmp_path, fake, remote, capsys
    ) -> None:
        """708 R4, R11: under the mode the tip's gate runs `pr_rest` in `check`'s place, recorded
        `Scope: pr_rest`, never `check`, and the change lands `gate=pr`."""
        root = _gated_repo(tmp_path, fake)
        tree = _ready(root, "aa")
        assert _begin(root, capsys)[0] == 0
        reading = _to(root, capsys)
        assert reading["next"] == "close", reading
        assert _ran(tmp_path) == ["rest"], "pr_rest, never check"
        text = _gate_text(tree)
        assert text.startswith("GATE: PASS\n") and "Scope: pr_rest\n" in text, text
        assert factory.landing.gate_kind(tree, _folder(tree)) == "pr"
        code, out = _close(reading, capsys)
        assert code == 0 and out["state"] == "proposed", out
        pushed = _git(remote, "log", "-1", "--format=%B", f"{tree.name}~1")
        assert "Sdlc-Landed: by=person" in pushed and pushed.rstrip().endswith("gate=pr"), pushed


    def test_with_no_pr_rest_the_leak_scan_alone_decides(tmp_path, fake, remote, capsys) -> None:
        """708 R4: no `pr_rest`: the leak scan alone, a clean one a PASS with nothing run, a hit red
        with nothing run."""
        root = _gated_repo(tmp_path, fake, rest=None)
        tree = _ready(root, "aa")
        assert _begin(root, capsys)[0] == 0
        assert _to(root, capsys)["next"] == "close"
        text = _gate_text(tree)
        assert _ran(tmp_path) == [] and "Scope: pr_rest\n" in text and "GATE: PASS" in text, text
        assert f"Command: {factory.landing.PR_SCAN_ONLY}\n" in text, text


    def test_a_leak_reddens_the_pull_request_gate(tmp_path, fake, remote, capsys) -> None:
        """708 R4: a line the leak scan refuses is red with nothing run, `pr_rest` included."""
        root = _gated_repo(tmp_path, fake)
        tree = _ready(root, "aa")
        with (_folder(tree) / "notes.md").open("a", encoding="utf-8", newline="\n") as f:
            f.write("Seen at /Users/" + "someone/x first.\n")
        assert _begin(root, capsys)[0] == 0
        readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") in ("close",))
        assert not fake()["prs"] and _ran(tmp_path) == [], readings[-1]
        text = _gate_text(tree)
        assert text.startswith("GATE: FAIL\n") and "Exit: leak\n" in text, text


    def test_a_red_remainder_is_bisected_by_pr_rest(tmp_path, fake, remote, capsys) -> None:
        """708 R4: a red `pr_rest` at a tip of two is bisected with `pr_rest` itself, never
        `bisect_check` or `check`, and nothing is proposed while it is red."""
        log = json.dumps(str(tmp_path / "ran.log"))
        rest = f"echo rest >> {log} && test ! -f bb.txt"
        config = GATED.replace("[git]", f"[commands]\npr_rest = {json.dumps(rest)}\nbisect_check = "
                               f"{json.dumps(_logged(tmp_path, 'bisect'))}\n[git]", 1)  # fmt: skip
        fake.set(land={"rules": REQUIRED})
        root = _repo(tmp_path, config, check=_logged(tmp_path, "check"))
        _ready(root, "aa"), _ready(root, "bb")
        assert _begin(root, capsys)[0] == 0
        seen = []

        def watch(reading: dict) -> bool:
            seen.append(reading.get("next"))
            return reading.get("next") in ("close", "patch", "eject", "stop")

        reading = drive_train(factory, root, capsys, until=watch, by="person")[-1]
        assert set(_ran(tmp_path)) == {"rest"} and len(_ran(tmp_path)) >= 2, _ran(tmp_path)
        assert reading["next"] in ("patch", "eject") and reading["change"] == "002-bb", reading
        assert not fake()["prs"]


    def test_a_pr_rest_pass_covers_only_while_the_mode_holds() -> None:
        """708 R5: `covers()` takes a `pr_rest` PASS as the tip's gate only under the mode."""
        rest = {"verdict": "PASS", "scope": "pr_rest"}
        assert factory.train.covers(rest, True) and not factory.train.covers(rest)
        assert factory.train.covers({"verdict": "PASS", "scope": None})
        assert not factory.train.covers({"verdict": "PASS", "scope": "bisect"}, True)


    def test_a_base_that_stops_naming_pr_checks_gates_the_tip_with_check(
        tmp_path, fake, remote, capsys
    ) -> None:
        """708 R5: a `pr_rest` PASS settles the tip only while the mode holds: once the base stops
        naming `pr_checks`, the next reading gates the tip again, with `check`."""
        root = _gated_repo(tmp_path, fake)
        tree = _ready(root, "aa")
        assert _begin(root, capsys)[0] == 0
        assert _to(root, capsys)["next"] == "close" and _ran(tmp_path) == ["rest"]
        config = root / ".sdlc" / "config.toml"
        text = config.read_text(encoding="utf-8").replace('pr_checks = ["check", "lint"]\n', "")
        config.write_text(text, encoding="utf-8", newline="\n")
        _git(root, "commit", "-q", "-am", "No pull request gate")
        _git(root, "push", "-q", "origin", "main")
        for _ in range(4):
            reading = _to(root, capsys)
            if reading["next"] != "close":
                break
            code, out = _close(reading, capsys)
            if out.get("state") != "moved":
                break
        assert "check" in _ran(tmp_path), (_ran(tmp_path), reading)
        assert "Scope: pr_rest" in _gate_text(tree) and _gate_text(tree).count("## Attempt") >= 2
    EOF
    uv run --group dev pytest -q -n 4 tests/test_land_pr.py -k "pr_gated or own_pr_checks or naming_no_checks or leak_scan_and or leak_alone or leak_reddens or bisected_by_pr_rest or covers_only or stops_naming" 2>&1 | grep -E "^(E  |FAILED)|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert (False)
    E        +  where False = <function pr_gated at 0x10c4d4540>(PosixPath('<tmp>/pytest-of-<user>/pytest-5350/popen-gw0/test_pr_gated_is_read_from_the0/host'))
    E        +    where <function pr_gated at 0x10c4d4540> = <module 'factory_landing' from '<path-to-clone>/.claude/worktrees/708-pr-landing-remote-check-is-the-gate/plugins/factory/scripts/landing.py'>.pr_gated
    E        +      where <module 'factory_landing' from '<path-to-clone>/.claude/worktrees/708-pr-landing-remote-check-is-the-gate/plugins/factory/scripts/landing.py'> = factory.landing
    E       assert 1 == 0
    E       assert 1 == 0
    E       assert 1 == 0
    E       assert 1 == 0
    E       assert 1 == 0
    FAILED tests/test_land_pr.py::test_pr_gated_is_read_from_the_base_branch_alone
    FAILED tests/test_land_pr.py::test_a_base_that_stops_naming_pr_checks_gates_the_tip_with_check
    FAILED tests/test_land_pr.py::test_a_leak_reddens_the_pull_request_gate - ass...
    FAILED tests/test_land_pr.py::test_a_pr_landing_naming_no_checks_runs_check_at_its_tip
    FAILED tests/test_land_pr.py::test_the_pull_request_gate_runs_the_leak_scan_and_pr_rest_alone
    FAILED tests/test_land_pr.py::test_a_red_remainder_is_bisected_by_pr_rest - a...
    6 failed, 2 passed in 1.79s

### Call 100

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land_pr.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''def _gated_repo(tmp_path: Path, fake, rest: str | None = "rest", config: str = GATED) -> Path:
        """A host whose base names `pr_checks`, GitHub requiring them, its `check` logging `check` and,
        with `rest`, its `pr_rest` logging `rest`."""
        if rest:
            config = config.replace("[git]", f"[commands]\\npr_rest = {json.dumps(_logged(tmp_path, rest))}"
                                    "\\n[git]", 1)  # fmt: skip
        fake.set(land={"rules": REQUIRED})
        return _repo(tmp_path, config, check=_logged(tmp_path, "check"))''', '''def _commands(config: str, **commands: str) -> str:
        """`config` with one `[commands]` table holding `commands`, for `_repo(check=None)`."""
        return config + "[commands]\\n" + "".join(f"{k} = {json.dumps(v)}\\n" for k, v in commands.items())


    def _gated_repo(tmp_path: Path, fake, rest: str | None = "rest", config: str = GATED) -> Path:
        """A host whose base names `pr_checks`, GitHub requiring them, its `check` logging `check` and,
        with `rest`, its `pr_rest` logging `rest`."""
        commands = {"check": _logged(tmp_path, "check")}
        if rest:
            commands["pr_rest"] = _logged(tmp_path, rest)
        fake.set(land={"rules": REQUIRED})
        return _repo(tmp_path, _commands(config, **commands), check=None)''')
    rep('''    rest = json.dumps(_logged(tmp_path, "rest"))
        root = _repo(tmp_path, PR, check=_logged(tmp_path, "check"))
        tree = _ready(root, "aa")
        own = GATED.replace("[git]", f"[commands]\\npr_rest = {rest}\\n[git]", 1)''', '''    root = _repo(tmp_path, PR, check=_logged(tmp_path, "check"))
        tree = _ready(root, "aa")
        own = _commands(GATED, check=_logged(tmp_path, "check"), pr_rest=_logged(tmp_path, "rest"))''')
    rep('''    rest = json.dumps(_logged(tmp_path, "rest"))
        config = PR.replace("[git]", f"[commands]\\npr_rest = {rest}\\n[git]", 1)
        root = _repo(tmp_path, config, check=_logged(tmp_path, "check"))''', '''    config = _commands(PR, check=_logged(tmp_path, "check"), pr_rest=_logged(tmp_path, "rest"))
        root = _repo(tmp_path, config, check=None)''')
    rep('''    rest = f"echo rest >> {log} && test ! -f bb.txt"
        config = GATED.replace("[git]", f"[commands]\\npr_rest = {json.dumps(rest)}\\nbisect_check = "
                               f"{json.dumps(_logged(tmp_path, 'bisect'))}\\n[git]", 1)  # fmt: skip
        fake.set(land={"rules": REQUIRED})
        root = _repo(tmp_path, config, check=_logged(tmp_path, "check"))''', '''    config = _commands(GATED, check=_logged(tmp_path, "check"),
                           pr_rest=f"echo rest >> {log} && test ! -f bb.txt",
                           bisect_check=_logged(tmp_path, "bisect"))  # fmt: skip
        fake.set(land={"rules": REQUIRED})
        root = _repo(tmp_path, config, check=None)''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_land_pr.py -k "pr_gated or own_pr_checks or naming_no_checks or leak_scan_and or leak_alone or leak_reddens or bisected_by_pr_rest or covers_only or stops_naming" 2>&1 | grep -E "^(E  |FAILED)|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E           FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-5351/popen-gw0/test_pr_gated_is_read_from_the0/local/host'
    E       AssertionError: {'under_way': True, 'next': 'done', 'change': None, 'worktree': None, ...}
    E       assert (not [] and ['check', 'check'] == []
    E
    E         Left contains 2 more items, first extra item: 'check'
    E         Use -v to get more diff)
    FAILED tests/test_land_pr.py::test_pr_gated_is_read_from_the_base_branch_alone
    FAILED tests/test_land_pr.py::test_a_leak_reddens_the_pull_request_gate - Ass...
    2 failed, 6 passed in 5.72s

### Call 101

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land_pr.py")
    s = p.read_text()
    old = '''    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") in ("close",))
        assert not fake()["prs"] and _ran(tmp_path) == [], readings[-1]'''
    new = '''    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") in ("close",))
        assert not fake()["prs"] and _ran(tmp_path) == [], [(r.get("next"), r.get("reason")) for r in readings]'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_land_pr.py -k "leak_reddens" 2>&1 | grep -E "^E  " | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [('commit', None), ('gate', None), ('patch', None), ('patch-build', None), ('patch-check', None), ('patch-end', None), ...]
    E       assert (not [] and ['check', 'check'] == []
    E
    E         Left contains 2 more items, first extra item: 'check'
    E         Use -v to get more diff)

### Call 102

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land_pr.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''    readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") in ("close",))
        assert not fake()["prs"] and _ran(tmp_path) == [], [(r.get("next"), r.get("reason")) for r in readings]''', '''    stops = ("close", "patch", "eject")
        readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") in stops)
        assert readings[-1]["next"] == "patch" and "(exit leak)" in readings[-1]["reason"], readings[-1]
        assert not fake()["prs"] and _ran(tmp_path) == [], readings[-1]''')
    rep('''    local = _repo(tmp_path / "local", GITHUB + '[git]\\npr_checks = ["check"]\\n')''', '''    (tmp_path / "local").mkdir()
        local = _repo(tmp_path / "local", GITHUB + '[git]\\npr_checks = ["check"]\\n')''')
    rep('''    plain = _repo(tmp_path / "plain")''', '''    (tmp_path / "plain").mkdir()
        plain = _repo(tmp_path / "plain")''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_land_pr.py -k "pr_gated or leak_reddens" 2>&1 | grep -E "^(E  |FAILED)|passed|failed" | head -10
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'reason'
    FAILED tests/test_land_pr.py::test_a_leak_reddens_the_pull_request_gate - Key...
    1 failed, 1 passed in 1.61s

### Call 103

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land_pr.py")
    s = p.read_text()
    old = '''    assert readings[-1]["next"] == "patch" and "(exit leak)" in readings[-1]["reason"], readings[-1]'''
    new = '''    assert readings[-1]["next"] == "patch" and readings[-1]["change"] == tree.name, readings[-1]'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_land_pr.py 2>&1 | grep -E "^(E  |FAILED)|passed|failed" | head -10
Exit: 0
Stages: 0 0 0
Output:
    47 passed in 27.48s

### Call 104

Command:
    uv run --group dev pytest -q -n 4 tests/test_land_pr.py -k "leak_scan_and or leak_alone or bisected_by_pr_rest" 2>&1 | grep -E "^(E  |FAILED)|passed|failed" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: pr_rest, never check
    E       assert ['check'] == ['rest']
    E
    E         At index 0 diff: 'check' != 'rest'
    E         Use -v to get more diff
    E       AssertionError: ['check']
    E       assert ({'check'} == {'rest'}
    E
    E         Extra items in the left set:
    E         'check'
    E         Extra items in the right set:
    E         'rest'

### Call 105

Command:
    uv run --group dev pytest -q -n 4 tests/test_land_pr.py -k "covers_only or stops_naming" 2>&1 | grep -E "^(E  |FAILED)|passed|failed" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert (True and not True)
    E        +  where True = <function covers at 0x10c389bc0>({'verdict': 'PASS', 'scope': 'pr_rest'}, True)
    E        +    where <function covers at 0x10c389bc0> = <module 'factory_train' from '<path-to-clone>/.claude/worktrees/708-pr-landing-remote-check-is-the-gate/plugins/factory/scripts/train.py'>.covers
    E        +      where <module 'factory_train' from '<path-to-clone>/.claude/worktrees/708-pr-landing-remote-check-is-the-gate/plugins/factory/scripts/train.py'> = factory.train
    E        +  and   True = <function covers at 0x10c389bc0>({'verdict': 'PASS', 'scope': 'pr_rest'})
    E        +    where <function covers at 0x10c389bc0> = <module 'factory_train' from '<path-to-clone>/.claude/worktrees/708-pr-landing-remote-check-is-the-gate/plugins/factory/scripts/train.py'>.covers
    E        +      where <module 'factory_train' from '<path-to-clone>/.claude/worktrees/708-pr-landing-remote-check-is-the-gate/plugins/factory/scripts/train.py'> = factory.train
    FAILED tests/test_land_pr.py::test_a_pr_rest_pass_covers_only_while_the_mode_holds
    1 failed, 1 passed in 2.77s

### Call 106

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "pr_gated_is_read" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: a local base naming pr_checks
    E       assert not True
    E        +  where True = <function pr_gated at 0x10828ec00>(PosixPath('<tmp>/pytest-of-<user>/pytest-5357/test_pr_gated_is_read_from_the0/local/host'))

### Call 107

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "pr_gated_is_read" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: direct
    E       assert not True
    E        +  where True = <function pr_gated at 0x109f463e0>(PosixPath('<tmp>/pytest-of-<user>/pytest-5358/test_pr_gated_is_read_from_the0/host'), {'base': 'main', 'way': 'direct'})

### Call 108

Command:
    uv run --group dev pytest -q -n 4 tests/test_land_pr.py -k "708 or pr_gated or own_pr_checks or naming_no_checks or leak_scan_and or leak_alone or leak_reddens or bisected_by_pr_rest or covers_only or stops_naming" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    8 passed in 4.09s

### Call 109

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "leak_scan_and_pr_rest" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert None == 'pr'
    E        +  where None = <function gate_kind at 0x107ebe0c0>(PosixPath('<tmp>/pytest-of-<user>/pytest-5360/test_the_pull_request_gate_run0/host/.claude/worktrees/001-aa'), PosixPath('/pr
    E        +    where <function gate_kind at 0x107ebe0c0> = <module 'factory_landing' from '<path-to-clone>/.claude/worktrees/708-pr-landing-remote-check-is-the-gate/plugins/factory/scripts/landing.py'>.gate_kind

### Call 110

Command:
    grep -n "gated once at the tip\|def land_question\|def land_short\|land_question(\|land_short(" plugins/factory/scripts/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:13053:# stacked on the one before it, gated once at the tip, and closed, by `sdlc.py`'s own `ship` and
    plugins/factory/scripts/landing.py:1948:def land_question(
    plugins/factory/scripts/landing.py:2059:        f"gated once at the tip ({REUSE_SAID}; {PATCHED_SAID.format(n=factory.TRAIN_PATCHES)}; "
    plugins/factory/scripts/landing.py:2159:def land_short(
    plugins/factory/scripts/landing.py:2167:    """The batch's short form (499 R4), from the batch `land_question()` reads: the opening line
    plugins/factory/scripts/landing.py:2179:    gate = "gated once at the tip, " if gated else ""
    plugins/factory/scripts/landing.py:2309:    question to ask (`land_question()`), the text the dialog shows beside it
    plugins/factory/scripts/landing.py:2351:        long = land_question(
    plugins/factory/scripts/landing.py:2354:        asked = factory.ask_fields(long, *land_short(batch, base, gated, pr, joins, offer))

### Call 111

Command:
    sed -n 1930,2075p plugins/factory/scripts/landing.py; sed -n 2155,2215p plugins/factory/scripts/landing.py; sed -n 2300,2370p plugins/factory/scripts/landing.py
Exit: 0
Output:
            long = land_question(
                batch, base, cfg["land"]["moves"], gated, deploy, cleanup, pr, joins, offer
            )
            asked = factory.ask_fields(long, *land_short(batch, base, gated, pr, joins, offer))
        # What changed since each change was last asked, leading the preview (510 R4, R6): read from
        # the record always, written only as the question is asked, and only one that asks (R2).
        warnings = list(warnings)
        names, blocks = [c["change"] for c in batch], land_blocks(batch)
        pulls = [BEHIND_SHOWN.format(do=str(behind.get("do") or "").rstrip("."))] if behind else []
        shown = "\n\n".join([*pulls, *blocks]) if batch else None
        record, said = read_shown(root)
        changed = shown_changes(names, blocks, record) if batch else None
        text = shown if changed is None else f"{changed}\n\n{shown}"
        path = None
        if asking and batch and not clear:
            path, wrote = write_shown(root, names, blocks, text, record, offer is not None)
            warnings += [wrote] if wrote else []
        return factory.emit({
            "batch": batch, "excluded": left_out, "over_limit": over, "clear": clear,
            **asked, "shown": shown, "changed": changed,

### Call 112

Command:
    sed -n 2075,2100p plugins/factory/scripts/landing.py; grep -n "^PATCHED_SAID\|^PATCHED_SHORT\|^REUSE_SAID\|^PATCHED_KEPT_SAID" -A4 plugins/factory/scripts/landing.py
Exit: 0
Output:
    1287-)
    1288-
    --
    2118:PATCHED_SAID = (
    2119-    "a red tip bisected and the change at fault patched in place by the builder; a change whose "
    2120-    "landing review keeps changes patched in place too; up to {n} patch rounds a change, each "
    2121-    "gated and, beside its gate, reviewed by the reviewers that raised what it builds and, on a "
    2122-    "sensitive path, security (none for one that changes no code, or answers a red alone off a "
    --
    2126:PATCHED_KEPT_SAID = (
    2127-    "a change whose landing review keeps changes patched in place by the builder; up to {n} patch "
    2128-    "rounds a change, each reviewed by the reviewers that raised what it builds and, on a "
    2129-    "sensitive path, security (none for one that changes no code); the train stopping for you "
    2130-    "on a fourth round, a loop, or a patch that changes these terms"
    --
    2132:PATCHED_SHORT = "A red or a kept change is patched in place, up to {n} rounds a change."
    2133-
    2134-
    2135-# What the landing's yes covers of the marshal (596 R17), for a batch of two or more alone: the
    2136-# long form's clause and the short form's line.

### Call 113

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''def pr_gated(root: Path, state: dict | None = None) -> bool:
        """Whether a landing's gate is its pull requests' named checks (708 R2): the base branch's
        committed config says `[git] land = "pr"` and names a `pr_checks` list of check names, and
        the train, `state`, wasn't begun `--way direct`. Read at the branch on every call, as
        `through_pr()` reads it, never stored in the train's state, so a change can't set its own
        gate; a config that won't parse is False, and `pr_refusals()` refuses it."""
        if (state or {}).get("way") == "direct":
            return False''', '''def pr_gated(root: Path, state: dict | None = None) -> bool:
        """Whether a landing's gate is its pull requests' named checks (708 R2): `gate_checks()` names
        some."""
        return bool(gate_checks(root, state))


    def gate_checks(root: Path, state: dict | None = None) -> list[str]:
        """The checks a landing's pull requests are gated by (708 R2), or []: the base branch's
        committed config says `[git] land = "pr"` and names a `pr_checks` list of check names, and
        the train, `state`, wasn't begun `--way direct`. Read at the branch on every call, as
        `through_pr()` reads it, never stored in the train's state, so a change can't set its own
        gate; a config that won't parse names none, and `pr_refusals()` refuses it."""
        if (state or {}).get("way") == "direct":
            return []''')
    rep('''    try:
            git = tomllib.loads(text or "").get("git")
        except tomllib.TOMLDecodeError:
            return False
        checks = git.get("pr_checks") if isinstance(git, dict) else None
        if not checks or not isinstance(checks, list):
            return False
        return git.get("land") == "pr" and all(isinstance(c, str) and c.strip() for c in checks)''', '''    try:
            git = tomllib.loads(text or "").get("git")
        except tomllib.TOMLDecodeError:
            return []
        checks = git.get("pr_checks") if isinstance(git, dict) else None
        if not checks or not isinstance(checks, list) or git.get("land") != "pr":
            return []
        return checks if all(isinstance(c, str) and c.strip() for c in checks) else []''')
    # land_question
    rep('''    joins: bool = False,
        direct: dict | None = None,
    ) -> str:
        """The batch's question, worded here so the skill never words its own:''', '''    joins: bool = False,
        direct: dict | None = None,
        pr_gate: dict | None = None,
    ) -> str:
        """The batch's question, worded here so the skill never words its own:''')
    rep('''    `yes, land directly` joins the answers after the other yeses."""
        if moves is None:''', '''    `yes, land directly` joins the answers after the other yeses. With `pr_gate`, where the pull
        requests' named checks are the gate (`pr_gated()`, 708 R13), `{rest, checks}`, the gate's
        clause says the local remainder runs once at the tip and each change is gated by its pull
        request's named checks, which the base requires (`PR_GATE_SAID`), never `gated once at the
        tip`."""
        if moves is None:''')
    rep('''    gate = (
            f"gated once at the tip ({REUSE_SAID}; {PATCHED_SAID.format(n=factory.TRAIN_PATCHES)}; "
            f"{resolved})"
            if gated
            else f"not gated, since {base} names no [commands] check ({resolved}; "
            f"{PATCHED_KEPT_SAID.format(n=factory.TRAIN_PATCHES)})"
        )''', '''    gate = (
            f"gated once at the tip ({REUSE_SAID}; {PATCHED_SAID.format(n=factory.TRAIN_PATCHES)}; "
            f"{resolved})"
            if gated
            else f"not gated, since {base} names no [commands] check ({resolved}; "
            f"{PATCHED_KEPT_SAID.format(n=factory.TRAIN_PATCHES)})"
        )
        if pr_gate:
            gate = PR_GATE_SAID.format(
                rest=pr_gate["rest"], checks=", ".join(pr_gate["checks"]), base=base,
                patched=PATCHED_SAID.format(n=factory.TRAIN_PATCHES), resolved=resolved,
            )  # fmt: skip''')
    rep('''# How the question says a batch ends where the base branch lands through pull requests (555 R3),''', '''# How the question says the gate runs where the pull requests' named checks are it (708 R13): the
    # details' clause, in place of `gated once at the tip`, and the short form's, `{rest}` the base's
    # `pr_rest` or `PR_REST_NONE`.
    PR_GATE_SAID = (
        "its local remainder ({rest}) run once at the tip ({patched}; {resolved}), and each change "
        "gated by its pull request's named checks ({checks}), which {base} requires before it merges, "
        "a change whose checks fail patched in place and proposed again"
    )
    PR_GATE_SHORT = (
        "its local remainder ({rest}) run once at the tip, each gated by its pull request's named "
        "checks, "
    )
    PR_REST_NONE = "the leak scan alone"


    # How the question says a batch ends where the base branch lands through pull requests (555 R3),''')
    # land_short
    rep('''    joins: bool = False,
        direct: dict | None = None,
    ) -> tuple[str, list[str]]:''', '''    joins: bool = False,
        direct: dict | None = None,
        pr_gate: dict | None = None,
    ) -> tuple[str, list[str]]:''')
    rep('''    offered, the opening says what `yes, land directly` does instead (`DIRECT_SHORT`, 686 R4)."""
        n = len(batch)
        names = ", ".join(c["change"] for c in batch)
        gate = "gated once at the tip, " if gated else ""''', '''    offered, the opening says what `yes, land directly` does instead (`DIRECT_SHORT`, 686 R4).
        With `pr_gate`, `land_question()`'s, the gate is said as `PR_GATE_SHORT` (708 R13)."""
        n = len(batch)
        names = ", ".join(c["change"] for c in batch)
        gate = "gated once at the tip, " if gated else ""
        if pr_gate:
            gate = PR_GATE_SHORT.format(rest=pr_gate["rest"])''')
    # cmd_land_check
    rep('''    gated = bool(trunk) and factory._base_check(root, trunk) is not None
        deploy, cleanup = base_deploy(root), base_cleanup(root)''', '''    gated = bool(trunk) and factory._base_check(root, trunk) is not None
        # 708 R13: where the pull requests' named checks are the gate, the question says so.
        checks = gate_checks(root)
        rest = factory._base_command(root, trunk, "pr_rest") if checks and trunk else None
        pr_gate = {"rest": rest or PR_REST_NONE, "checks": checks} if checks else None
        gated = gated or bool(pr_gate)
        deploy, cleanup = base_deploy(root), base_cleanup(root)''')
    rep('''        long = land_question(
                batch, base, cfg["land"]["moves"], gated, deploy, cleanup, pr, joins, offer
            )
            asked = factory.ask_fields(long, *land_short(batch, base, gated, pr, joins, offer))''', '''        long = land_question(
                batch, base, cfg["land"]["moves"], gated, deploy, cleanup, pr, joins, offer, pr_gate
            )
            short = land_short(batch, base, gated, pr, joins, offer, pr_gate)
            asked = factory.ask_fields(long, *short)''')
    p.write_text(s)
    EOF
    echo done
Exit: 0
Output:
    done

### Call 114

Command:
    cat >> tests/test_land_pr.py <<'EOF'


    def test_the_question_says_the_pull_requests_checks_are_the_gate(
        tmp_path, fake, remote, capsys
    ) -> None:
        """708 R13: under the mode, neither text says `gated once at the tip`: each says the local
        remainder runs once at the tip and each change is gated by its pull request's named checks,
        which the base requires; otherwise the question is worded as now."""
        batch = [_entry("001-a"), _entry("002-b")]
        gate = {"rest": "make rest", "checks": ["check", "lint"]}
        long = factory.landing.land_question(batch, "main", 4, pr=True, pr_gate=gate)
        opening, _ = factory.landing.land_short(batch, "main", pr=True, pr_gate=gate)
        for text in (long, opening):
            assert "gated once at the tip" not in text, text
            assert "local remainder (make rest) run once at the tip" in text, text
            assert "gated by its pull request's named checks" in text, text
        assert "named checks (check, lint), which main requires" in long, long
        plain = factory.landing.land_question(batch, "main", 4, pr=True)
        assert "gated once at the tip" in plain and "named checks" not in plain
        assert "gated once at the tip" in factory.landing.land_short(batch, "main", pr=True)[0]
        root = _gated_repo(tmp_path, fake, rest=None)
        _ready(root, "aa")
        code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert code == 0 and "gated once at the tip" not in out["details"], out
        assert "local remainder (the leak scan alone) run once at the tip" in out["details"], out
        assert "gated by its pull request's named checks" in out["question"], out["question"]


    def test_land_check_refuses_until_github_requires_each_named_check(
        tmp_path, fake, remote, capsys
    ) -> None:
        """708 R12: `land-check` and `train --begin` refuse a pull-request-gated landing while
        pr-check's `required checks` isn't `met`, naming the check and the way on."""
        root = _gated_repo(tmp_path, fake)
        _ready(root, "aa")
        fake.set(land={"rules": [{"type": "required_status_checks", "parameters": {
            "required_status_checks": [{"context": "check"}]}}]})  # fmt: skip
        code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert code == 1 and not out.get("question"), out
        [why] = [r for r in out["refusals"] if "required checks is unmet" in r]
        assert "lint" in why and "ruleset" in why, why
        code, out = _begin(root, capsys)
        assert code == 1 and any("required checks" in r for r in out["refusals"]), out
    EOF
    uv run --group dev pytest -q -n 2 tests/test_land_pr.py -k "checks_are_the_gate or refuses_until_github" 2>&1 | grep -E "^(E  |FAILED)|passed|failed" | head -10
Exit: 0
Stages: 0 0 0
Output:
    2 passed in 0.85s

### Call 115

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "checks_are_the_gate" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: Propose 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as shown, or the one you give, committed, stacked in this order on main, gated once at the tip (a change alone on the base re
    E           assert 'gated once at the tip' not in 'Propose 2 c...ne out / no)'
    E

### Call 116

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "refuses_until_github" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'batch': [{'change': '001-aa', 'worktree': '<tmp>/pytest-of-jafael...worktrees/001-aa', 'decision': 'READY', 'impact': 'minor', ...}], 'excluded': [], 'over_limit':
    E       assert (0 == 1)
    1 failed, 48 deselected in 0.69s

### Call 117

Command:
    grep -n "MEMBER_LIFECYCLE" -A40 scripts/run_records.py | head -80; grep -n "def member_state" -A30 scripts/run_records.py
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

### Call 118

Command:
    grep -n '"waiting"\|== "wait"\|"wait":' plugins/factory/scripts/train.py | head -20; grep -n "def _train_stop" -A60 plugins/factory/scripts/train.py | grep -n "proposed\|def \|reset\|_put_back" | head -20
Exit: 0
Stages: 0 0 0
Output:
    3693:    "wait": (("land", "{change}", "--close"),),
    3946:    if deploy.get("state") == "waiting":
    4001:            "way_on": way_on, "waiting": True}  # fmt: skip
    4055:    return factory.emit({**out, "stopped": stopped}, 0 if stopped.get("waiting") else 1)
    4200:                if nxt == "wait" and out.get("state") == "waiting":
    1:2798:def _train_stop(main: Path, state: dict) -> int:
    14:2811-        undo, why, edits = _put_back(
    33:2830-    # A proposed change is left as it is, out of the train: its branch on the remote, close's
    36:2833-        {"change": n, "number": state["changes"][n]["proposed"].get("number"),
    38:2835-        for n in state["order"] if factory.run_records.member_state(state, n) == "proposed"
    41:2838-    out = {"state": "stopped", "reason": reason, "put_back": put_back, "left_proposed": left,

### Call 119

Command:
    sed -n 2798,2850p plugins/factory/scripts/train.py; sed -n 4180,4230p plugins/factory/scripts/train.py
Exit: 0
Output:
                        undos.append(undo)
                        print(f"train: ejected {name} ({reading.get('cause')}): undo with "
                              f"{out.get('undo')}", file=sys.stderr, flush=True)  # fmt: skip


    def _settle_counter(root: Path) -> None:
        """`.sdlc/last-id` conflicted, as it is whenever two locally numbered changes land one after
        the other: never the builder's, it keeps the higher of the two numbers, as `sdlc.py base` does
        on a fast-forward, so no number is handed out twice."""
        if factory.COUNTER not in factory._conflicted(root):
            return
        sides = [factory._git(root, "show", f":{n}:{factory.COUNTER}") or "" for n in (2, 3)]
        numbers = [int(s) for s in sides if s.strip().isdigit()]
        if not numbers:
            return
        (root / factory.COUNTER).write_text(f"{max(numbers):03d}\n", encoding="utf-8", newline="\n")
        factory.landing._stage(root, factory.COUNTER)


    def _rebase_settling(

### Call 120

Command:
    grep -n "def cmd_land_close" -A60 plugins/factory/scripts/landing.py | grep -n "proposed\|_pr_propose\|_pr_waiting\|member_state\|direct\|through_pr" ; grep -n "^def train_live" -A10 plugins/factory/scripts/train.py; grep -n "^def _approved" -A30 plugins/factory/scripts/landing.py
Exit: 0
Output:
    3982-    if have == want and shown.get("approves"):
    3983-        return ["--approved", shown["approves"]], None
    3984-
    3985-    def said(plan: dict) -> str:
    3986-        return " and ".join(f"{k} {v}" for k, v in plan.items() if v) or "no deploy or cleanup"
    3987-
    3988-    return None, (
    3989-        f"close names {said(have)}, where the landing's yes named {said(want)}: "
    3990-        f"/sdlc:close {name.split('-')[0]} asks with them"
    3991-    )
    3992-
    3993-
    3994-def _proposal(shown: dict) -> dict:
    3995-    """The pull request close reports, as the train records it: its `number` and `url`."""
    3996-    pr = shown.get("pr") or {}
    3997-    return {"number": pr.get("number"), "url": pr.get("url")}
    3998-
    3999-
    4000-def _pr_propose(root: Path, main: Path, folder: Path, named: tuple | None) -> int:
    4001-    """Propose the change through `sdlc.py close` (R6): `close --check` read first, a close that

### Call 121

Command:
    sed -n 80,140p tests/train_driver.py; grep -n "patch" tests/train_driver.py | head -40
Exit: 0
Stages: 0 0
Output:
    262:                f.write(f"fix-{factory.patch_round.patch_fixes(folder, k) + 1}\n")
    263:    elif nxt == "patch-check":
    266:        where = factory.patch_path(folder, k, "reviews")
    268:        read = factory.patch_round.review_build(tree, folder)
    276:            assert factory.patch_round.record_review_build(tree, folder, reply, read) is None
    277:    elif nxt == "patch-arbitrate":
    278:        found = factory.patch_round.patch_verdicts(tree, folder, factory.load_config(tree)[0])
    279:        reviews = factory.patch_round.patch_reviews(folder, k, found["review"]["roles"])
    286:            (factory.patch_path(folder, k, "reviews") / factory.run_records.VERIFIED).write_text(
    290:        verified = factory.patch_path(folder, k, "reviews") / factory.run_records.VERIFIED
    291:        read = factory.patch_round.review_build(tree, folder)
    292:        assert factory.patch_round.record_review_build(tree, folder, verified, read) is None
    293:    elif nxt == "patch-mend":
    295:            where = factory.patch_path(folder, k, "reviews")
    301:                found = factory.patch_round.patch_verdicts(
    304:                reviews = factory.patch_round.patch_reviews(folder, k, found["review"]["roles"])
    315:                read = factory.patch_round.review_build(tree, folder)
    316:                assert factory.patch_round.record_review_build(tree, folder, reply, read) is None
    318:                f.write(f"{role} patch-{k}\n")
    319:    elif nxt == "patch-end":

### Call 122

Command:
    grep -n "proposed\|def test" tests/test_train_lifecycle.py | head -40
Exit: 0
Stages: 0 0
Output:
    360:def test_a_train_begins_only_in_the_states_the_table_lets_it(
    416:def test_no_build_starts_on_a_change_live_in_a_train(tmp_path, monkeypatch, capsys, command):
    420:    assert set(lifecycles.states(MEMBER)) - set(MEMBER["builds"]) == {"live", "proposed"}
    441:def test_fresh_never_moves_the_branch_of_a_change_live_in_a_train(tmp_path, capsys, state) -> None:
    515:def _by_live(yes, no, proposed=None) -> dict:
    517:    proposed (555) as `no`, unless `proposed` says otherwise."""
    519:            "proposed": no if proposed is None else proposed}  # fmt: skip
    574:         "proposed": "proposed"}),
    578:         "proposed": "proposed"}),
    582:         "proposed": "proposed"}),
    586:         "proposed": "waiting on #7"}),
    589:        {None: False, "live": True, "landed": False, "ejected": False, "proposed": True}),
    600:         "proposed": "it refused"}),
    605:         "proposed": "it refused"}),
    655:                 f"{NAME} is proposed as #7")),
    670:    "board._mark_proposed": (
    885:def test_every_reader_has_a_cell_for_every_state(table, readers) -> None:
    904:def test_every_reader_of_a_changes_state_says_what_its_cell_does(
    914:def test_every_reader_of_the_trains_state_says_what_its_cell_does(
    925:def test_no_reader_of_either_state_is_left_out() -> None:

### Call 123

Command:
    sed -n 205,325p tests/test_train_lifecycle.py
Exit: 0
Output:
        path = factory.train.train_path(root)
        state = json.loads(path.read_text(encoding="utf-8"))
        state["order"].remove(MINE)
        del state["changes"][MINE]
        path.write_text(json.dumps(state), encoding="utf-8", newline="\n")


    # A train state as `status` may meet it: good, and garbled in each way a reader can meet.
    TRAIN_TEXTS = [
        json.dumps({"order": ["002-bb", "001-aa", "003-cc"], "changes": {
            "001-aa": {}, "002-bb": {"landed": "0" * 40}, "003-cc": {"ejected": "its gate is red"}}}),
        '{"order": ["002-bb", "001-aa"], "changes": {"002-bb": {}}}',
        '{"order": [], "changes": {}, "base": "main"}',
        '{"order": ["002-bb"], "changes": {}', '{"order": "002-bb", "changes": {}}',
        '{"order": ["002-bb"], "changes": []}', '{"order": ["002-bb"]}', '{"changes": {}}',
        '["002-bb"]', "null", "", "not json",
    ]  # fmt: skip


    @pytest.mark.portable

### Call 124

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/run_records.py")
    s = p.read_text()
    old = '''        ("proposed", "landed", "land --close"),  # GitHub merged it, and close finished it
    '''
    new = '''        ("proposed", "landed", "land --close"),  # GitHub merged it, and close finished it
            # A named check red on its open pull request (708 R8): back in line, `reproposes` kept.
            ("proposed", "live", "land --close"),
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "def _way_on" -A6 plugins/factory/scripts/landing.py
Exit: 0
Output:
    3936:def _way_on(num: str) -> str:
    3937-    return f"/sdlc:close {num} by hand, or train --stop, which leaves a proposed change as it is"
    3938-
    3939-
    3940-def _pr_first(root: Path, folder: Path, state: dict | None, member: str | None) -> int | None:
    3941-    """What refuses a proposal before anything is written, or None: a change outside a train (the
    3942-    train is what proposes, one at a time), one while another waits, one that isn't next, and,

### Call 125

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    # _pr_waiting
    rep('''    is finished by `close`, `--approved` only as `_approved()` allows, and recorded `landed`
        (`finished()`), the holds it released reported then and only then (R21)."""''', '''    is finished by `close`, `--approved` only as `_approved()` allows, and recorded `landed`
        (`finished()`), the holds it released reported then and only then (R21). Where the pull
        requests' named checks are the gate (`pr_gated()`, 708), close's `pr_gate` decides: an open
        one at `red` is put back in line (`_pr_red()`, R8), and a merged one is finished only at
        `passed`, else a stop naming each check's state, close run for nothing (R7)."""''')
    rep('''    if stand in ("proposed", "stale"):
            return factory.emit({"change": name, "state": "waiting", "pr": pr,
                                 "stale": stand == "stale", "next": shown.get("next")})  # fmt: skip
        if stand != "merged":
            return stop(f"close has no pull request for {name}, which the train recorded as #"
                        f"{pr.get('number')}")  # fmt: skip''', '''    gate = shown.get("pr_gate") if pr_gated(root, state) else None
        if stand in ("proposed", "stale") and gate == "red":
            return _pr_red(root, main, folder, state, shown)
        if stand in ("proposed", "stale"):
            return factory.emit({"change": name, "state": "waiting", "pr": pr,
                                 "stale": stand == "stale", "next": shown.get("next")})  # fmt: skip
        if stand != "merged":
            return stop(f"close has no pull request for {name}, which the train recorded as #"
                        f"{pr.get('number')}")  # fmt: skip
        if pr_gated(root, state) and gate != "passed":
            # Merged past its gate, by an admin or a rule that didn't hold: never finished here (R7).
            return stop(f"#{pr.get('number')} merged with its named checks {_checks_said(shown)}, "
                        f"not all passing, so the train doesn't finish {name}",
                        f"/sdlc:close {num} finishes it by hand once you have read them")  # fmt: skip''')
    rep('''# ---------------------------------------------------------------- landing directly (686)''', '''def _checks_said(shown: dict) -> str:
        """Close's `pr_checks` as a stop names them, each with its state (708)."""
        checks = shown.get("pr_checks") or {}
        return ", ".join(f"{n} {s}" for n, s in checks.items()) or "unread"


    def _pr_red(root: Path, main: Path, folder: Path, state: dict, shown: dict) -> int:
        """A named check red on an open pull request (708 R8): the change put back in line, three
        writes in this order, so a rerun after a kill finds a state it resumes from. It is recorded
        `live` with its pull request under `reproposes`, a train write alone; then a FAIL attempt,
        `Scope: pr`, naming each failing check, is appended to its landing gate record on its stacked
        commit, vouched as `train._reuse_gate()` vouches one, which the train's next reading reads as
        its red; then `state: red`, exit 0. Nothing is pushed, nothing on GitHub changes and close's
        record is left as it is: a train of the person's or a self-approving batch patches it in place
        (R9), autopilot's stops (R10)."""
        name = folder.name
        mine = state["changes"][name]
        pr = {k: v for k, v in (mine.get("proposed") or {}).items() if k != "commits"}
        checks = shown.get("pr_checks") or {}
        mine["reproposes"] = {**pr, "checks": checks}
        mine.pop("proposed", None)
        factory.train.write_train(main, state)
        out = {"change": name, "state": "red", "pr": pr, "checks": checks}
        if why := _pr_red_attempt(root, folder, mine.get("stacked"), pr, checks):
            out["problems"] = [why]
        return factory.emit(out)


    def _pr_red_attempt(
        tree: Path, folder: Path, stacked: str | None, pr: dict, checks: dict
    ) -> str | None:
        """Append the red a pull request's named checks gave as a FAIL attempt, `Scope: pr`, to change
        `folder`'s landing gate record on its `stacked` commit (708 R8), vouched before it is written;
        `Exit: red`, nothing run here. Each failing check by its name, its state and where GitHub shows
        it, the pull request's checks. Why it couldn't, or None."""
        path = factory.land_gate_path(folder, factory.land_round(folder) or 1)
        built = stacked or factory._git(tree, "rev-parse", "HEAD") or ""
        attempt = len((factory.read_gate_file(path) or {"attempts": []})["attempts"]) + 1
        link = f"{pr['url']}/checks" if pr.get("url") else f"#{pr.get('number')}"
        red = [f"    {n}: {s}, {link}\\n" for n, s in checks.items() if s == "failing"]
        section = (
            f"## Attempt {attempt}\\n\\nVerdict: FAIL\\nCommand: the named checks of #{pr.get('number')}\\n"
            f"Scope: pr\\nBuild: {built[:16]}\\nExit: red\\nTree: unchanged\\n\\n"
            f"Last {factory.GATE_TAIL} lines of its output:\\n\\n"
            f"    gate: #{pr.get('number')}'s named checks are red on the commit close pushed\\n"
            + "".join(red)
        )
        earlier = path.read_text(encoding="utf-8").partition("\\n")[2] if path.is_file() else ""
        earlier = earlier.rstrip("\\n") + "\\n" if earlier.strip() else ""
        text = f"GATE: FAIL\\n{earlier}\\n{section}"
        try:
            factory._vouch(tree, folder, path, text)
        except OSError as e:
            return f"couldn't vouch for {path.relative_to(folder).as_posix()}, so recorded no red: {e}"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\\n")
        return None


    # ---------------------------------------------------------------- landing directly (686)''')
    # _pr_propose
    rep('''    stale stops for `/sdlc:close NNN` (588)."""
        name, num = folder.name, folder.name.split("-")[0]
        state, mine = named''', '''    stale stops for `/sdlc:close NNN` (588). A change put back on a red check (`reproposes`, 708
        R9) is proposed again only by close's own refresh of its stale proposal, the same pull
        request: never recorded `proposed` from the stale reading."""
        name, num = folder.name, folder.name.split("-")[0]
        state, mine = named''')
    rep('''    stand = shown.get("state") if shown else None
        resuming = bool(mine.get("proposing"))''', '''    stand = shown.get("state") if shown else None
        resuming = bool(mine.get("proposing"))
        again = bool(mine.get("reproposes"))''')
    rep('''    if stand == "stale" and resuming and not shown.get("unfinished"):''', '''    if stand == "stale" and resuming and not again and not shown.get("unfinished"):''')
    rep('''    if stand is not None and not (stand == "stale" and resuming):''', '''    if stand is not None and not (stand == "stale" and (resuming or again)):''')
    rep('''    mine["proposed"] = {**_proposal(closed), "commits": commits}
        mine.pop("proposing", None)
        factory.train.write_train(main, state)
        return factory.emit({"change": name, "state": "proposed", "pr": closed.get("pr"),''', '''    mine["proposed"] = {**_proposal(closed), "commits": commits}
        mine.pop("proposing", None)
        mine.pop("reproposes", None)
        factory.train.write_train(main, state)
        return factory.emit({"change": name, "state": "proposed", "pr": closed.get("pr"),''')
    p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 126

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    old = '''        mine["proposed"] = {**_proposal(shown), "commits": _own_commits(root, state["base"])}
            mine.pop("proposing", None)
            factory.train.write_train(main, state)
            return _pr_waiting(root, folder, state, shown)'''
    new = '''        mine["proposed"] = {**_proposal(shown), "commits": _own_commits(root, state["base"])}
            mine.pop("proposing", None)
            mine.pop("reproposes", None)
            factory.train.write_train(main, state)
            return _pr_waiting(root, folder, state, shown)'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)

    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''        change whose patch rounds halt the train for the person (581 R11–R13)."""
            state["changes"][name].update(fault=why, fault_cause=cause)
            return done("eject", name, reason=why, cause=cause, **more)''', '''        change whose patch rounds halt the train for the person (581 R11–R13). A change whose
            pull request is open (`reproposes`, 708 R10) is never put back: the train stops instead."""
            if open_pr := state["changes"][name].get("reproposes"):
                return stopping(_open_pr_stop(name, open_pr, why))
            state["changes"][name].update(fault=why, fault_cause=cause)
            return done("eject", name, reason=why, cause=cause, **more)''')
    rep('''# The trains whose yes covers patch rounds (581 R1–R3): a person's or an auto batch's. Autopilot's''', '''def _open_pr_stop(name: str, open_pr: dict, why: str) -> str:
        """The stop in place of putting back a change whose pull request is open (708 R10): its red
        checks, the pull request's link, and the two ways on."""
        num = name.split("-")[0]
        red = [n for n, s in (open_pr.get("checks") or {}).items() if s == "failing"]
        checks = f"its named checks {', '.join(red)} red" if red else "its named checks not passing"
        link = open_pr.get("url") or f"#{open_pr.get('number')}"
        return (f"{name} has its pull request open ({link}), {checks}, so it is never put back: "
                f"{why}; /sdlc:close {num} finishes it by hand once it passes, or train --stop leaves "
                "it as it is")  # fmt: skip


    # The trains whose yes covers patch rounds (581 R1–R3): a person's or an auto batch's. Autopilot's''')
    rep('''    if name is not None and name in train_live(state) and state["changes"][name].get("direct"):''', '''    if name is not None and (open_pr := state["changes"][name].get("reproposes")):
            # Back in line on a red check, its pull request still open (708 R10).
            num = name.split("-")[0]
            why = (f"{name}'s pull request {open_pr.get('url') or '#' + str(open_pr.get('number'))} "
                   f"is open, which no ejection can take back: train --stop leaves it as it is, and "
                   f"/sdlc:close {num} finishes it once it passes")  # fmt: skip
            return factory.emit({"refusals": [why]}, 1)
        if name is not None and name in train_live(state) and state["changes"][name].get("direct"):''')
    rep('''    handed = [n for n in train_live(state) if state["changes"][n].get("direct")]
        for name in [n for n in train_live(state) if n not in handed]:''', '''    handed = [n for n in train_live(state) if state["changes"][n].get("direct")]
        # A change back in line on a red check is left as a proposed one is (708 R10).
        reopened = [n for n in train_live(state) if state["changes"][n].get("reproposes")]
        for name in [n for n in train_live(state) if n not in handed and n not in reopened]:''')
    rep('''    left = [
            {"change": n, "number": state["changes"][n]["proposed"].get("number"),
             "way_on": f"/sdlc:close {n.split('-')[0]}"}
            for n in state["order"] if factory.run_records.member_state(state, n) == "proposed"
        ]  # fmt: skip''', '''    left = [
            {"change": n, "number": state["changes"][n]["proposed"].get("number"),
             "way_on": f"/sdlc:close {n.split('-')[0]}"}
            for n in state["order"] if factory.run_records.member_state(state, n) == "proposed"
        ] + [
            {"change": n, "number": state["changes"][n]["reproposes"].get("number"),
             "way_on": f"/sdlc:close {n.split('-')[0]}"}
            for n in reopened
        ]  # fmt: skip''')
    p.write_text(s)
    EOF
    grep -n "ejecting(" plugins/factory/scripts/train.py | head; grep -n "def stopping" plugins/factory/scripts/train.py
Exit: 0
Output:
    1219:    def ejecting(name: str, why: str, cause: str, **more) -> int:
    1247:            return ejecting(name, why, "patch")
    1310:                return ejecting(name, mine["fault"], "marshal")
    1343:                return ejecting(name, step["reason"], "patch")
    1380:                return ejecting(name, mine["failed"] + said, "refusal")
    1394:                return ejecting(name, ready_["refusal"], "refusal")
    1469:            return ejecting(gate["change"], gate["reason"], "gate")
    1497:            return ejecting(name, "; ".join(verdict["problems"]), "review", **late)
    1214:    def stopping(why: str) -> int:
    1747:    def stopping(s: dict | None) -> bool:

### Call 127

Command:
    uv run --group dev pytest -q -n 4 tests/test_land_pr.py tests/test_train_lifecycle.py tests/test_land_direct_train.py 2>&1 | grep -E "^(E  |FAILED)|passed|failed" | head -10
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['never seen: proposed to live by land --close']
    E       assert not ['never seen: proposed to live by land --close']
    FAILED tests/test_train_lifecycle.py::test_each_command_makes_a_changes_declared_moves_and_no_other
    1 failed, 124 passed in 54.36s

### Call 128

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train_lifecycle.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''        ("proposed", "land --close"): ("waits", "merged"),
        }''', '''        # 708 R8: a named check red on its open pull request puts it back in line.
            ("proposed", "land --close"): ("waits", "merged", "red"),
        }''')
    rep('''            if way in ("pr", "waits", "merged"):
                    _through_pr(root, patched, way)''', '''            if way in ("pr", "waits", "merged", "red"):
                    _through_pr(root, patched, way)''')
    rep('''    """The base branch landing through pull requests (555), close's answers stood in for: `pr`
        proposes, `waits` finds the pull request open, `merged` finds it merged and finishes it, the
        base's line then holding its `Close` commit."""
        patched.setattr(factory.landing, "through_pr", lambda root: True)
        patched.setattr(factory.landing, "pr_refusals", lambda root, **_: [])
        stand = {"pr": None, "waits": "proposed", "merged": "merged"}[way]
        pr = {k: v for k, v in ENTRY["proposed"]["proposed"].items() if k != "commits"}

        def close(args: list[str], cwd: Path, **more) -> tuple[int, dict, str]:
            if "--check" in args:
                return 0, {"land": "pr", "state": stand, "asks": False, "refusals": [], "pr": pr}, ""''', '''    """The base branch landing through pull requests (555), close's answers stood in for: `pr`
        proposes, `waits` finds the pull request open, `merged` finds it merged and finishes it, the
        base's line then holding its `Close` commit; `red` finds it open with a named check failing,
        the base naming its checks as the gate (708)."""
        patched.setattr(factory.landing, "through_pr", lambda root: True)
        patched.setattr(factory.landing, "pr_refusals", lambda root, **_: [])
        stand = {"pr": None, "waits": "proposed", "merged": "merged", "red": "proposed"}[way]
        pr = {k: v for k, v in ENTRY["proposed"]["proposed"].items() if k != "commits"}
        gated = {}
        if way == "red":
            patched.setattr(factory.landing, "gate_checks", lambda root, state=None: ["check"])
            gated = {"pr_checks": {"check": "failing"}, "pr_gate": "red"}

        def close(args: list[str], cwd: Path, **more) -> tuple[int, dict, str]:
            if "--check" in args:
                return 0, {"land": "pr", "state": stand, "asks": False, "refusals": [], "pr": pr,
                           **gated}, ""  # fmt: skip''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_train_lifecycle.py 2>&1 | grep -E "^(E  |FAILED)|passed|failed" | head -10
Exit: 0
Stages: 0 0 0
Output:
    43 passed in 9.69s

### Call 129

Command:
    uv run --group dev pytest -q tests/test_train_lifecycle.py -k "changes_declared_moves" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ["land --close moves proposed to live, which the table doesn't declare"]
    E       assert not ["land --close moves proposed to live, which the table doesn't declare"]
    1 failed, 42 deselected in 9.16s

### Call 130

Command:
    cat >> tests/test_land_pr.py <<'EOF'


    def _run_of(name: str, conclusion: str | None) -> dict:
        """A check run in GitHub's rollup, completed with `conclusion`, or still going with None."""
        if conclusion is None:
            return {"__typename": "CheckRun", "name": name, "status": "IN_PROGRESS", "conclusion": ""}
        return {"__typename": "CheckRun", "name": name, "status": "COMPLETED", "conclusion": conclusion}


    def _gated_proposed(tmp_path, fake, remote, capsys, by: str = "person") -> tuple[Path, Path, dict]:
        """A pull-request-gated host with change `aa` proposed by a train begun `by`: its worktree,
        the host, and its pull request as the fake holds it."""
        root = _gated_repo(tmp_path, fake)
        tree = _ready(root, "aa")
        assert _begin(root, capsys, by)[0] == 0
        code, out = _close(_to(root, capsys), capsys)
        assert code == 0 and out["state"] == "proposed", out
        (pr,) = fake()["prs"]
        return tree, root, pr


    @pytest.mark.parametrize("lint", ["FAILURE", "missing"])
    def test_a_merge_past_a_named_check_is_never_finished(
        tmp_path, fake, remote, capsys, lint
    ) -> None:
        """708 R7: open, with a check still going, it waits; merged with a named check failing or
        missing, the train stops naming each check's state and `/sdlc:close <NNN>`, and finishes
        nothing; merged with both passing, it lands `gate=pr`."""
        tree, root, pr = _gated_proposed(tmp_path, fake, remote, capsys)
        fake.pr(pr["number"], statusCheckRollup=[_run_of("check", "SUCCESS"), _run_of("lint", None)])
        reading = _to(root, capsys)
        code, out = _close(reading, capsys)
        assert code == 0 and out["state"] == "waiting", out
        _merge(tmp_path, remote, fake, tree.name)
        rollup = [_run_of("check", "SUCCESS")] + ([_run_of("lint", lint)] if lint != "missing" else [])
        fake.pr(pr["number"], statusCheckRollup=rollup)
        code, out = _close(_to(root, capsys), capsys)
        state = "failing" if lint == "FAILURE" else "missing"
        assert code == 1 and f"check passing, lint {state}" in out["refusals"][0], out
        assert "/sdlc:close 001" in out["way_on"], out
        assert tree.exists() and f"Close {tree.name}" not in _first_parent(root)
        assert factory.read_train(root)["changes"][tree.name].get("landed") is None
        fake.pr(pr["number"], statusCheckRollup=[_run_of("check", "SUCCESS"), _run_of("lint", "SUCCESS")])
        code, out = _close(_to(root, capsys), capsys)
        assert code == 0 and out["state"] == "merged" and not tree.exists(), out
        landed = _git(root, "log", "-1", "--format=%B", "main~1")
        assert landed.rstrip().endswith("gate=pr"), landed


    def test_a_red_check_puts_the_change_back_in_line(tmp_path, fake, remote, capsys) -> None:
        """708 R8: a named check failing on the open pull request moves the change back to `live`,
        its pull request under `reproposes`, a vouched FAIL attempt `Scope: pr` naming the check on
        its stacked commit, which the train's next reading reads as its red and patches; nothing is
        pushed and nothing on GitHub changes."""
        tree, root, pr = _gated_proposed(tmp_path, fake, remote, capsys)
        fake.pr(pr["number"], statusCheckRollup=[_run_of("check", "SUCCESS"), _run_of("lint", "FAILURE")])
        before = _git(remote, "for-each-ref"), json.dumps(fake()["prs"])
        proposals = (root / ".git" / "sdlc-proposals.json").read_text(encoding="utf-8")
        code, out = _close(_to(root, capsys), capsys)
        assert code == 0 and out["state"] == "red" and out["checks"]["lint"] == "failing", out
        mine = factory.read_train(root)["changes"][tree.name]
        assert factory.run_records.member_state(factory.read_train(root), tree.name) == "live"
        assert mine["reproposes"]["number"] == pr["number"] and "proposed" not in mine, mine
        text = _gate_text(tree)
        assert text.startswith("GATE: FAIL\n") and "Scope: pr\n" in text, text
        assert f"Build: {mine['stacked'][:16]}\n" in text and "lint: failing, " in text, text
        assert factory.vouched(tree, _folder(tree), factory.land_gate_path(_folder(tree), 1))
        assert (_git(remote, "for-each-ref"), json.dumps(fake()["prs"])) == before
        assert (root / ".git" / "sdlc-proposals.json").read_text(encoding="utf-8") == proposals
        reading = _to(root, capsys, "patch", "eject", "stop")
        assert (reading["next"], reading["change"]) == ("patch", tree.name), reading
        assert reading["gate"]["file"].endswith("land-1.gate.md"), reading


    def test_an_unvouched_pr_red_is_a_forged_record(tmp_path, fake, remote, capsys) -> None:
        """708 R8: a `Scope: pr` FAIL the script didn't write is never a verdict: the train stops on
        it as on any record it didn't write."""
        tree, root, pr = _gated_proposed(tmp_path, fake, remote, capsys)
        fake.pr(pr["number"], statusCheckRollup=[_run_of("check", "SUCCESS"), _run_of("lint", "FAILURE")])
        assert _close(_to(root, capsys), capsys)[1]["state"] == "red"
        path = factory.land_gate_path(_folder(tree), 1)
        path.write_text(path.read_text(encoding="utf-8") + "\n", encoding="utf-8", newline="\n")
        reading = _to(root, capsys, "patch", "eject", "stop")
        assert reading["next"] == "stop" and "isn't a record the script wrote" in reading["reason"]


    def _fixed(tree: Path, folder: Path, k: int, reading: dict) -> str:
        """The builder's patch: a line added to the change's own file."""
        with (tree / "aa.txt").open("a", encoding="utf-8", newline="\n") as f:
            f.write("fixed\n")
        return None


    def test_a_patched_red_is_proposed_again_by_close_itself(
        tmp_path, fake, remote, capsys
    ) -> None:
        """708 R9: a person's train patches the red in place; once the remainder passes at the tip
        again, close itself pushes the change again to the same pull request, and only then is it
        recorded waiting, its checks read on the commit close pushed."""
        tree, root, pr = _gated_proposed(tmp_path, fake, remote, capsys)
        fake.pr(pr["number"], statusCheckRollup=[_run_of("check", "SUCCESS"), _run_of("lint", "FAILURE")])
        assert _close(_to(root, capsys), capsys)[1]["state"] == "red"
        old = _git(remote, "rev-parse", tree.name)
        pushed = json.loads((root / ".git" / "sdlc-proposals.json").read_text("utf-8"))[tree.name]
        readings = drive_train(factory, root, capsys, builder=_fixed,
                               until=lambda o: o.get("next") in ("close", "wait", "stop"))  # fmt: skip
        reading = readings[-1]
        assert (reading["next"], reading["change"]) == ("close", tree.name), reading
        assert _ran(tmp_path).count("rest") == 2, "the remainder ran at the tip again"
        code, out = _close(reading, capsys)
        assert code == 0 and out["state"] == "proposed", out
        new = _git(remote, "rev-parse", tree.name)
        assert new != old and "fixed" in _git(remote, "show", f"{tree.name}~1:aa.txt"), "pushed again"
        after = json.loads((root / ".git" / "sdlc-proposals.json").read_text("utf-8"))[tree.name]
        assert after["number"] == pushed["number"] and after["pushed"] != pushed["pushed"], after
        assert [p["number"] for p in fake()["prs"]] == [pr["number"]], "the same pull request"
        mine = factory.read_train(root)["changes"][tree.name]
        assert mine["proposed"]["number"] == pr["number"] and "reproposes" not in mine, mine
        code, out = _close(_to(root, capsys), capsys)
        assert code == 0 and out["state"] == "waiting", "read on the new head: no red yet"


    def test_autopilot_s_train_stops_on_a_red_check_and_moves_no_branch(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """708 R10: autopilot's train, where today's rule ejects, stops on a red check: the branch is
        never reset, the stop names the red check, the pull request, `/sdlc:close <NNN>` and
        `train --stop`; `--eject` refuses it, and `--stop` leaves it as a proposed change."""
        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        tree, root, pr = _gated_proposed(tmp_path, fake, remote, capsys, "autopilot")
        fake.pr(pr["number"], statusCheckRollup=[_run_of("check", "SUCCESS"), _run_of("lint", "FAILURE")])
        assert _close(_to(root, capsys), capsys)[1]["state"] == "red"
        head = _git(tree, "rev-parse", "HEAD")
        reading = _to(root, capsys, "eject", "stop", "patch")
        assert reading["next"] == "stop", reading
        for words in ("lint red", pr["url"], "/sdlc:close 001", "train --stop"):
            assert words in reading["reason"], (words, reading["reason"])
        code, out = _run(capsys, factory.train.cmd_train, root, eject="001")
        assert code == 1 and "no ejection can take back" in out["refusals"][0], out
        code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
        assert code == 0 and [e["change"] for e in out["left_proposed"]] == [tree.name], out
        assert not out["put_back"] and _git(tree, "rev-parse", "HEAD") == head


    def test_a_halted_round_on_an_open_pull_request_stops(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """708 R10: a patch halt that would put the change back stops the train instead, its branch
        where it was."""
        tree, root, pr = _gated_proposed(tmp_path, fake, remote, capsys)
        fake.pr(pr["number"], statusCheckRollup=[_run_of("check", "SUCCESS"), _run_of("lint", "FAILURE")])
        assert _close(_to(root, capsys), capsys)[1]["state"] == "red"
        monkeypatch.setattr(factory.train, "_patch_halt", lambda *a: "a fourth round is due")
        head = _git(tree, "rev-parse", "HEAD")
        reading = _to(root, capsys, "eject", "stop", "patch")
        assert reading["next"] == "stop" and "a fourth round is due" in reading["reason"], reading
        assert "never put back" in reading["reason"] and _git(tree, "rev-parse", "HEAD") == head
    EOF
    uv run --group dev pytest -q -n 4 tests/test_land_pr.py -k "merge_past or back_in_line or unvouched_pr_red or proposed_again or stops_on_a_red or halted_round" 2>&1 | grep -E "^(E  |FAILED)|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: read on the new head: no red yet
    E       assert (0 == 0 and 'red' == 'waiting'
    E
    E         - waiting
    E         + red)
    FAILED tests/test_land_pr.py::test_a_patched_red_is_proposed_again_by_close_itself
    1 failed, 6 passed in 7.40s

### Call 131

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land_pr.py")
    s = p.read_text()
    old = '''    assert _close(_to(root, capsys), capsys)[1]["state"] == "red"
        old = _git(remote, "rev-parse", tree.name)'''
    new = '''    assert _close(_to(root, capsys), capsys)[1]["state"] == "red"
        fake.pr(pr["number"], statusCheckRollup=[])  # GitHub's runs on the next head are its own
        old = _git(remote, "rev-parse", tree.name)'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''    assert code == 0 and out["state"] == "waiting", "read on the new head: no red yet"'''
    new = '''    assert code == 0 and out["state"] == "waiting", "read on the new head: none reported yet"'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_land_pr.py tests/test_train_lifecycle.py tests/test_land_direct_train.py 2>&1 | grep -E "^(E  |FAILED)|passed|failed" | head -10
Exit: 0
Stages: 0 0 0
Output:
    132 passed in 56.80s

### Call 132

Command:
    uv run --group dev pytest -q -n 2 tests/test_land_pr.py -k "merge_past" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-aa', 'main_checkout': '<tmp>/pytest-of-<user>/py..., 'location': 'https://github.com/o/r/issues/1', 'closed_because': 'its pull request has merged
    E       assert (0 == 1)
    E       AssertionError: {'change': '001-aa', 'main_checkout': '<tmp>/pytest-of-<user>/py..., 'location': 'https://github.com/o/r/issues/1', 'closed_because': 'its pull request has merged
    E       assert (0 == 1)

### Call 133

Command:
    uv run --group dev pytest -q -n 2 tests/test_land_pr.py -k "back_in_line" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-aa', 'state': 'waiting', 'pr': {'number': 1001, 'url': 'https://github.com/o/r/pull/1001'}, 'stale': False, ...}
    E       assert (0 == 0 and 'waiting' == 'red'
    E
    E         - red

### Call 134

Command:
    uv run --group dev pytest -q -n 2 tests/test_land_pr.py -k "proposed_again" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-aa', 'state': 'waiting', 'pr': {'number': 1001, 'url': 'https://github.com/o/r/pull/1001'}, 'stale': True, ...}
    E       assert (0 == 0 and 'waiting' == 'proposed'
    E
    E         - proposed

### Call 135

Command:
    uv run --group dev pytest -q -n 2 tests/test_land_pr.py -k "stops_on_a_red or halted_round" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'eject', 'change': '001-aa', 'worktree': '<tmp>/pytest-of-<user>/pytest-5375/popen-gw0/test_autopilot_s_train_stops_o0/host/.claude/wo
    E       assert 'eject' == 'stop'
    E
    E         - stop
    E         + eject
    E       AssertionError: {'under_way': True, 'next': 'eject', 'change': '001-aa', 'worktree': '<tmp>/pytest-of-<user>/pytest-5375/popen-gw1/test_a_halted_round_on_an_open0/host/.claude/wo

### Call 136

Command:
    uv run --group dev pytest -q -n 4 tests/test_land_pr.py tests/test_train_lifecycle.py 2>&1 | tail -1; git diff --stat | tail -1
Exit: 0
Stages: 0 0
Output:
    99 passed in 38.98s
     20 files changed, 1085 insertions(+), 62 deletions(-)

### Call 137

Command:
    sed -n 20,75p docs/REFERENCE.md; grep -n "^## \|^### " docs/REFERENCE.md | grep -in "pull request\|landing"; ls plugins/factory/skills/land/; grep -n "Writing a tracker" -A3 docs/CONTRIBUTING.md | head
Exit: 0
Stages: 0 0
Output:
    groom_after_changes = 10                    # the default: changes closed since the last groom before status says Groom due; 0 = off

    [release]
    version_files = ["package.json"]            # each with one `version` line, edited in place; unset = no releases
    tag = "v{version}"                          # the default: the release tag, and the next release's boundary
    changelog = "CHANGELOG.md"                  # optional: the notes are added after its <!-- sdlc:releases --> line, else to the top
    after_bump = "uv lock"                      # optional: run by /sdlc:release after the bump; the tracked files it changes are committed too; {version}, {tag}
    prepare = "npm pack"                        # optional: run by /sdlc:release after after_bump; builds into untracked or ignored paths only; what it prints is shown at /sdlc:publish; {version}, {tag}
    remote = "origin"                           # the default: where publish, and close and release by `[git] push`, push main and the tag
    5:398:### Landing through a pull request: `[git] land`
    6:677:### Reviewing a teammate's pull request: `/sdlc:review-pr`
    cases.md
    pr.md
    resume.md
    SKILL.md
    steps.md
    593:## Writing a tracker
    594-
    595-A tracker is `scripts/trackers/<name>.py`; adding the file makes `archive.target = "<name>"`
    596-valid. `sdlc.py` loads it by path and calls `make(home, cfg)`, which returns an object with:

### Call 138

Command:
    grep -n "^\[git\]" -A14 docs/REFERENCE.md | head -20; sed -n 398,520p docs/REFERENCE.md
Exit: 0
Output:
    **What GitHub must keep.** A release, the retrospective and the metrics all count a change by its
    own commits followed by its `Close` on the base branch's first-parent line, which only a rebase
    merge keeps. A pull request merged by squash or with a merge commit has landed, but nothing counts
    it: close refuses it, says so, and `close <NNN> --unrecorded` then finishes the tidying without a
    record. The `Close` commit carries `Sdlc-LandedVia: way=pr commits=<n>`; its author date is the day
    the change was proposed, where its measured time ends, and its committer date the day it landed. The
    retrospective reports how many changes landed this way and their median wait between the two.

    **Landing directly: `[git] direct`.** A base branch on `land = "pr"` may also name the lowest GitHub
    role whose account may land a change directly: `"admin"`, `"maintain"` or `"write"`. Unset, nobody
    may, and close is as above; any other value is a config warning, and reads as unset. For an account
    at or above that role, close's question keeps `yes`, which proposes the change as for everyone, and
    adds `yes, land it directly`, previewed with what the push sends; every other account sees the
    question word for word as before. The key is read from the base branch as `land` is (the remote's
    tip once this repo holds it), never from the change's own config or an edit in the main checkout,
    and the factory's landing names a change that sets it. The role is read through the tracker (`gh
    repo view --json viewerPermission`, within ten seconds) by the run that asks and again by the run
    that lands, never from a cache; one that can't be read offers nothing. The key decides only who is
    offered the answer, and is no boundary: GitHub's reply to the push is the authority, so a ruleset
    that refuses the push is a refusal like any other, and a ruleset stays optional.

### Call 139

Command:
    sed -n 520,600p docs/REFERENCE.md | grep -n "factory\|pr-check\|prerequisit" | head; grep -n "pr-check" docs/REFERENCE.md | head -20
Exit: 0
Stages: 0 0
Output:
    17:landed, from its `Sdlc-Base:`; the review wait leaves it out. `sdlc.py pr-check` says the same offer
    19:changes neither pr-check's prerequisites nor its exit.
    24:**A factory landing.** With the factory installed, `/sdlc-factory:land` and autopilot land through
    26:`land-check` and `train --begin` run `sdlc.py pr-check` first and refuse while a prerequisite isn't
    29:before pr-check, so the train begins on the pulled tip and the pull is never a counted move. A
    30:base the pull leaves as it is (ahead, diverged, a dirty main checkout) is refused by pr-check, the
    35:- **Before each proposal,** `pr-check` runs again. A base branch the remote moved stops the train
    40:  stops at `wait`, naming the pull request, for your next `/sdlc-factory:land`. Under autopilot it
    62:pr-check no longer makes. It never falls back to proposing: an offer gone, another deploy or cleanup, or a fold stops
    536:landed, from its `Sdlc-Base:`; the review wait leaves it out. `sdlc.py pr-check` says the same offer
    538:changes neither pr-check's prerequisites nor its exit.
    545:`land-check` and `train --begin` run `sdlc.py pr-check` first and refuse while a prerequisite isn't
    548:before pr-check, so the train begins on the pulled tip and the pull is never a counted move. A
    549:base the pull leaves as it is (ahead, diverged, a dirty main checkout) is refused by pr-check, the
    554:- **Before each proposal,** `pr-check` runs again. A base branch the remote moved stops the train
    581:pr-check no longer makes. It never falls back to proposing: an offer gone, another deploy or cleanup, or a fold stops
    635:whether changes land through pull requests. With it, the facts `sdlc.py pr-check --setup` reads
    639:"local"` included, so it is never asked again. A `pr` that `pr-check` refuses writes nothing, and
    642:a `pr` puts the register on issues from the start. `sdlc.py pr-check` itself changes nothing and

### Call 140

Command:
    sed -n 540,600p docs/REFERENCE.md; sed -n 600,676p docs/REFERENCE.md | head -80
Exit: 0
Stages: 0 0
Output:
      it there first), no change part way through a close, and no open deploy.

    It advises, and never fails on, auto-merge allowed, squash merging and merge commits turned off,
    merged branches deleted by GitHub, and `commands.land_deploy` unset where your CI deploys on a merge.
    Setup's own commit then sets `land = "pr"`, landing here as every commit before the switch did, and
    the next close proposes; an ordinary change that sets it does the same.

    **Its limits:**

    - **A factory train proposes one change at a time.** Each pull request waits for the one before it
      to merge, so a batch takes as many merges on GitHub as it has changes (*A factory landing*,
      above).
    - **GitHub can merge before close folds.** Auto-merge can stay on when somebody with write access
      pushes, so a teammate's commit can merge as it is, and close then refuses the shape. A rule that
      dismisses approvals on a new push (*Dismiss stale pull request approvals when new commits are
      pushed*) leaves time for close to run.
    - **The `Close` commit isn't signed,** nor is the change's own once close folds commits into it, so a
      base branch that requires signed commits won't take them.
    - **A change is numbered before it is proposed,** so two proposed at once can hold the same register
      id. The second is given the next free one, and close says which.

### Call 141

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''bisect_remote = "make failed-remote"        # bisect_check run elsewhere, first when it pays; exit 75 runs bisect_check here
    ''', '''bisect_remote = "make failed-remote"        # bisect_check run elsewhere, first when it pays; exit 75 runs bisect_check here
    pr_rest = "make rest-pr"                    # with git.pr_checks: what your CI leaves out, run once at a factory landing's tip
    ''')
    rep('''direct = "admin"                            # optional, with land = "pr": the lowest GitHub role close also offers "yes, land it directly"; unset = nobody
    ''', '''direct = "admin"                            # optional, with land = "pr": the lowest GitHub role close also offers "yes, land it directly"; unset = nobody
    pr_checks = ["check"]                       # optional, with land = "pr": the CI checks that gate a factory landing's pull requests in place of a local check
    ''')
    rep('''- **A pull request closed unmerged** stops it with close's two ways on, and nothing is put back.
    - **`train --eject` refuses a proposed change.** `train --stop` leaves it as it is, for
      `/sdlc:close NNN`, and puts the rest back.
    ''', '''- **A pull request closed unmerged** stops it with close's two ways on, and nothing is put back.
    - **`train --eject` refuses a proposed change.** `train --stop` leaves it as it is, for
      `/sdlc:close NNN`, and puts the rest back.

    **The pull request's checks as the gate: `[git] pr_checks`** (708). Where your CI runs your suite
    on every pull request, the train's local `check` at the tip repeats it. Name the checks CI reports,
    by the names GitHub shows (a job's name, or a status's context), in `[git] pr_checks`, and a factory
    landing by pull request treats them as its gate. Read from the base branch, as `land` is, so a
    change can't set its own; set off `land = "pr"` it is a warning and does nothing. Then:

    - **At the tip** the train runs the leak scan, as before every push, then `[commands] pr_rest` in
      `check`'s place: what your CI doesn't run (a validator with no runner, a check needing a local
      tool). Its attempt says `Scope: pr_rest`. Unset, the leak scan alone decides. `check`,
      `land_remote`, `land_rest`, a reused round gate and `bisect_check` never run there; a red
      remainder at a tip of two or more is bisected by `pr_rest` itself. `[commands] build` runs as
      before.
    - **pr-check's `required checks`** is `met` only when GitHub requires every named check before a
      pull request merges into the base branch, by a ruleset's required status checks or classic branch
      protection; `unmet` names those it doesn't, and `unknown` says why GitHub couldn't say (classic
      protection is shown to an admin alone). `land-check` and `train --begin` refuse until it is
      `met`, so GitHub never merges on a red check. The plugin edits no ruleset.
    - **While a change waits,** close's `--check` reports `pr_checks`, each named check `passing`,
      `failing`, `pending`, `missing` (not reported) or `unknown` (the pull request unread, its head not
      the commit close pushed), and `pr_gate`: `passed` only when every one is passing, `red` when one is
      failing, else `waiting`. Missing or unknown waits, never passes.
    - **A red check** puts the change back in line, its pull request open: a `Scope: pr` FAIL naming
      each failing check joins its landing gate record, and the train patches it as it patches a red
      tip. Once the round is done and the remainder passes again, close itself pushes the change to the
      same pull request. Autopilot's train, or a patch round that halts, stops instead, since a change
      whose pull request is open is never put back: the stop names the checks, the pull request,
      `/sdlc:close NNN` and `train --stop`, which leaves it as a proposed change.
    - **A merge with a named check not passing,** by an admin or a rule that changed, is never finished
      by the train: it stops for `/sdlc:close NNN`.
    - **It lands `gate=pr`** on `Sdlc-Landed:` (*Metrics*). The landing question says the remainder
      runs once at the tip and each change is gated by its pull request's named checks.

    A direct landing, a direct train and `land = "local"` run the local gate in full, as before.

    **Skipping CI's run after the merge.** GitHub's rebase merge makes new commits, so your CI runs the
    suite again on the base branch. A host that wants to skip that run can, in its own workflow: on a
    push to the base branch, look up the merged pull request for the pushed commit and skip when its
    required checks passed on a head whose tree matches the pushed commit's tree (match by tree, since
    a rebase merge rewrites the commits). Keep the run for every other push: a direct landing, a
    release and a publish. The plugin writes neither the ruleset nor the workflow.
    ''')
    rep('''- the local base branch where the remote's is (a remote that has no base branch yet says to push
      it there first), no change part way through a close, and no open deploy.
    ''', '''- the local base branch where the remote's is (a remote that has no base branch yet says to push
      it there first), no change part way through a close, and no open deploy;
    - with `[git] pr_checks` named, `required checks`: GitHub requiring each of them on the base
      branch (*The pull request's checks as the gate*, above).
    ''')
    p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 142

Command:
    grep -n "wait\b\|pull request" plugins/factory/README.md | head -40; wc -l plugins/factory/skills/land/pr.md
Exit: 0
Output:
    737:  timeout, which the model sets on the call, is raised by the wait too: the session is started
    762:  change more open changes wait on (by `depends_on:` or a hold) goes first, then whoever has waited
    764:  steps however many changes wait on them, and still behind every landing's step. Nothing pre-empts
    769:  level changes: `NNN-slug: place 2 in line for an agent slot (normal; 1 open changes wait on it;
    775:  Beside its cause each poll writes which wait it is, with its numbers and who holds it up:
    783:  wait it is with it, and the board shows it in the Gate queue part of its Machine strip, a row a
    785:  `MACHINE.md`, *Which wait it is*.
    808:  wait that ran out). Close reads the rows into `Sdlc-Lead`'s `wait_pool`, `wait_memory`,
    849:  naming the holder; the supervisor waits with `factory.py park NNN --wait` in the background, and
    861:  resumes through the same `park --wait` and `verdicts`. Pressure the factory's own steps account
    1034:on, and what bounds the wait, so no state waits forever. An agent step is bounded by
    1077:first `unbuilt` signal is `patch round <k> is running: wait for it, or /sdlc-factory:build NNN if
    1078:its session ended`, a wait and never a stop, so no batch holding it approves itself.
    1484:                                a release reads only a new depends_on: wait), vouched, and
    1577:                                stage <NNN> test hands it back, for close's split of ready_wait
    1578:  runs/machine-waits.jsonl      each wait a heavy step made for the machine's slots or memory, by
    1634:                                step, ROUND:, OWED: supervisor, person or wait, BY: the command
    1782:wait = 30                                  # minutes a batch waits for a nearly ready change
    1842:command to wait for it (Playwright's `--wait-for-selector '<css>'`), or the shot shows it empty. A
          64 plugins/factory/skills/land/pr.md

### Call 143

Command:
    sed -n 255,292p plugins/factory/README.md; cat plugins/factory/skills/land/pr.md
Exit: 0
Output:
      the way on; the next run restacks and gates again, as for any move. A close that would ask about
      another deploy or cleanup than the yes named, or about a teammate's commits to fold, stops it for
      `/sdlc:close <NNN>`, which asks. In a direct train it runs `sdlc.py close <NNN> --way direct`
      instead, and the next change follows with no `wait`. One the remote refused, or that lost the race
      for the base, stops with nothing landed, `git pull --ff-only` its way on; one stopped after its
      push is finished by the next run, and `train --stop` leaves it for `/sdlc:close <NNN>` (its
      `left_direct`). It never falls back to proposing.
    - **`wait`**: `land <NNN> --close` again, for the change waiting on its pull request. It reads the
      pull request once through `close --check` and writes nothing in the change's worktree. Once
      GitHub has merged it, `sdlc.py close <NNN>` finishes it (the base branch fast-forwarded to the
      remote's, archived, worktree and branch removed, deploy and cleanup run), and the next change is
      proposed. The loop reads it every 60 seconds for up to an hour, then stops at `wait` with exit 0
      (`resume.md` says how to report it).

    ## The loop's exit

    Its JSON also has `proposed`: each change waiting on its pull request, with its `number` and `url`.
    Report each as waiting on GitHub, with its link, and that `/sdlc-factory:land` again finishes it
    once it merges. The holds a change releases are reported only by the run that finishes it, never by
    the one that proposes it.

### Call 144

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    old = '''  refuses a proposed change, and `train --stop` leaves it as it is, for `/sdlc:close NNN`. The
      holds a change releases are reported once it is finished, never once it is proposed.'''
    new = '''  refuses a proposed change, and `train --stop` leaves it as it is, for `/sdlc:close NNN`. Where
      the base branch also names `[git] pr_checks` (708, `landing.pr_gated()`), those checks on each
      pull request are the landing's gate: the tip runs the leak scan and `[commands] pr_rest` in
      `check`'s place (`Scope: pr_rest`, bisected by itself), never `check`, a reuse or `land_remote`;
      pr-check's `required checks` must be `met` first; at `wait`, close's `pr_gate` decides, a merge
      finished only at `passed`; a red check puts the change back `live` with its pull request kept
      (`reproposes`) and a vouched `Scope: pr` FAIL in its gate record, which a person's or a
      self-approving batch's train patches in place and close itself proposes again to the same pull
      request, while autopilot's, or a halted round, stops, never putting back a change whose pull
      request is open; and it lands `gate=pr`. The holds a change releases are reported once it is
      finished, never once it is proposed.'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)

    p = Path("plugins/factory/skills/land/pr.md")
    s = p.read_text()
    old = '''removed); the plugin never merges a pull request, and <base> is never pushed`. The yes covers
    proposing, waiting and finishing each change, its deploy and cleanup included.'''
    new = '''removed); the plugin never merges a pull request, and <base> is never pushed`. The yes covers
    proposing, waiting and finishing each change, its deploy and cleanup included. Where the base
    branch names `[git] pr_checks`, both texts say `its local remainder (<pr_rest>) run once at the
    tip` and that each change is gated by its pull request's named checks, which the base requires,
    in place of `gated once at the tip`; `land-check` refuses until pr-check's `required checks` is
    `met`.'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''  proposed. The loop reads it every 60 seconds for up to an hour, then stops at `wait` with exit 0
      (`resume.md` says how to report it).'''
    new = '''  proposed. The loop reads it every 60 seconds for up to an hour, then stops at `wait` with exit 0
      (`resume.md` says how to report it). Where the base names `[git] pr_checks`, the step reads
      close's `pr_gate`: a merge is finished only at `passed`, and any other merge stops for
      `/sdlc:close <NNN>`. A named check failing on the open pull request ends the step `state: red`:
      the change is back in line with a `Scope: pr` FAIL in its gate record, and the train patches it
      and proposes it again to the same pull request; autopilot's train stops instead, naming the red
      checks, the pull request, `/sdlc:close <NNN>` and `train --stop`.'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    sed -n 593,660p docs/CONTRIBUTING.md
Exit: 0
Output:
    - `propose(change)`: open a pull request from the pushed `change["branch"]` into `change["base"]`
      with `title` and `body`, or bring the one already open from that branch up to date, then have the
      host merge it by rebase once its own rules pass, and only at `change["sha"]`, the commit close
      or release pushed: `{number, url, auto_merge, why, error}`. `why` is
      the host's reason when it won't merge by itself, never a failure; `error` why there is no pull
      request. A None `title` leaves an open one's text alone. With `withdraw`, a reason, it closes the
      open one with that comment, `number` None when none was open. It never merges, approves or reviews, and never opens a second;
    - `proposal(ref, timeout=None)`: one pull request read by number or branch: `{number, url, state,
      head, sha, approvals, approved, changes_requested, checks, mergeable, behind, auto_merge, why}`,
      `state` being `open`, `merged`, `closed` or `unknown`, which is what an unreadable one is, or one
      that took more than `timeout` seconds, always with a `why`. `approved` and `changes_requested` are
      the host's verdict on the reviews (with none required, the reviews'), and `behind` whether the
      branch must be updated before it can merge. Close calls it with no `timeout`; `pr_reading.py`, for
      `status` and the board, with one, and caches the reading in `sdlc-pull-requests.json` in the git
      common dir (`PR_CACHE`). With `ref` None, what the repo allows: `{rebase, squash, merge,
      auto_merge, delete_branch, signed_in, why}`, each None when it couldn't be read. `delete_branch`
      is whether the host deletes a merged branch itself;
    - `open_proposals(base, limit, timeout)`: the repo's own open pull requests into `base`, a fork's
      left out, from one listing of the newest `limit`: `{open, more, why}`, each of `open` in
      `proposal()`'s shape with its `branch` and `title`, `more` whether the limit cut it, and `why` when

### Call 145

Command:
    sed -n 660,680p docs/CONTRIBUTING.md
Exit: 0
Output:
      it couldn't be read. `pr_reading.py` alone calls it, within `timeout` seconds and cached beside the
      others, for the teammates' changes `status` and the board show; a tracker without it shows none;
    - `closing(numbers)`: the lines that close those issues as the pull request holding them merges,
      since the keyword is the host's: core puts them at the top of its text. Reads no network;
    - `defused(text)`: `text` with nothing left in it that the host would close an issue by, and the rest
      as it was. Core passes a pull request's prose through it, the intent and the findings, before it
      adds `closing()`'s lines. Pure, and a second pass changes nothing;
    - `owns(change)`: why the issue with the change's number isn't the one it was numbered from, or
      None: a pull request that says `Closes #N` closes it as it merges. Read before a first proposal;
    - `land_facts(base, since, timeout, enough=2)`: the evidence setup's landing question shows, read
      and never set, each call within `timeout` seconds: `{requires_pr, protected, organisation,
      authors, capped, why}`, `requires_pr` whether a pull request is the only way onto `base`,
      `authors` the distinct people with commits on `base` since `since` (an ISO time), read until the
      window ends or `enough` are seen, `capped` when a bound on the reads stopped it short of both,
      and `why` the reason under each fact's name that couldn't be read, which is then None.
      A `base` the host doesn't have yet has none and needs no pull request. Only `pr-check --setup`
      calls it; a tracker without it gives every fact as None;
    - `permission(timeout)`: the signed-in account's role on the repo, `{role, why}`, `role` one of
      `read`, `triage`, `write`, `maintain` or `admin`, or None with `why` for anything else, a failed
      read or one past `timeout` seconds. Close reads it, in the run itself, to offer a direct landing

### Call 146

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/CONTRIBUTING.md")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''- `proposal(ref, timeout=None)`: one pull request read by number or branch: `{number, url, state,
      head, sha, approvals, approved, changes_requested, checks, mergeable, behind, auto_merge, why}`,
      `state` being `open`, `merged`, `closed` or `unknown`, which is what an unreadable one is, or one
      that took more than `timeout` seconds, always with a `why`.''', '''- `proposal(ref, timeout=None)`: one pull request read by number or branch: `{number, url, state,
      head, sha, approvals, approved, changes_requested, checks, check_runs, mergeable, behind,
      auto_merge, why}`, `state` being `open`, `merged`, `closed` or `unknown`, which is what an
      unreadable one is, or one that took more than `timeout` seconds, always with a `why`.
      `check_runs`, optional, is each check on its head by name, one word each (`passing`, `failing`,
      `pending`), which close reduces to the base's `[git] pr_checks` (708); without it every named
      check is `unknown`, never passing.''')
    rep('''- `permission(timeout)`: the signed-in account's role on the repo,''', '''- `required_checks(base, timeout)`: the checks the host requires before a pull request merges
      into `base`, read and never set, each call within `timeout` seconds: `{names, whole, why}`,
      `whole` when every source of them was read, so a name not in `names` isn't required, else `why`
      (708). Only `pr-check`'s `required checks` calls it; a tracker without it reads `unknown`;
    - `permission(timeout)`: the signed-in account's role on the repo,''')
    p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 147

Command:
    SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 708 2>&1 | tail -15
Exit: 0
Output:
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "89ee9ef9ac3a248d2fe867d6d3714d36d4ea926a",
      "problems": [],
      "warnings": [
        "checks.md: ## docs name the pull-request gate: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"
      ]
    }

### Call 148

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/708-pr-landing-remote-check-is-the-gate/checks.md")
    s = p.read_text()
    start = s.index("```sh\n") + len("```sh\n")
    end = s.index("```", start)
    block = r'''grep -qF '"make rest-pr"' docs/REFERENCE.md
    grep -qF '["check"]' docs/REFERENCE.md
    grep -qF 'Scope: pr_rest' docs/REFERENCE.md
    grep -qzE 'checks[[:space:]]+as[[:space:]]+the[[:space:]]+gate:[[:space:]]+`\[git\][[:space:]]+pr_checks`' docs/REFERENCE.md
    grep -qzE "pr-check's[[:space:]]+\`required[[:space:]]+checks\`" docs/REFERENCE.md
    grep -qzE 'match[[:space:]]+by[[:space:]]+tree' docs/REFERENCE.md
    grep -qzE 'a[[:space:]]+direct[[:space:]]+landing,[[:space:]]+a[[:space:]]+release[[:space:]]+and[[:space:]]+a[[:space:]]+publish' docs/REFERENCE.md
    grep -qzE 'writes[[:space:]]+neither[[:space:]]+the[[:space:]]+ruleset[[:space:]]+nor[[:space:]]+the[[:space:]]+workflow' docs/REFERENCE.md
    grep -qzE '\[git\][[:space:]]+pr_checks' plugins/factory/README.md
    grep -qF 'gate=pr' plugins/factory/README.md
    grep -qzE '\[git\][[:space:]]+pr_checks' plugins/factory/skills/land/pr.md
    grep -qF 'pr_gate' plugins/factory/skills/land/pr.md
    '''
    s = s[:start] + block + s[end:]
    p.write_text(s)
    EOF
    uv run --quiet --script scripts/sdlc.py accept 708 2>&1 | grep -E '"passed"|warnings' -A2 | head -8
Exit: 0
Stages: 0 0 0
Output:
          "passed": true,
          "timed_out": false,
          "timeout": 300,
    --
      "passed": true,
      "timed_out": false,
      "base": "89ee9ef9ac3a248d2fe867d6d3714d36d4ea926a",
    --

### Call 149

Command:
    B=$(git merge-base HEAD main); for t in '"make rest-pr"' '["check"]' 'Scope: pr_rest' 'match by tree' 'gate=pr' 'pr_gate' 'pr_checks'; do printf '%s: REF %s README %s pr.md %s\n' "$t" "$(git show $B:docs/REFERENCE.md | grep -cF "$t")" "$(git show $B:plugins/factory/README.md | grep -cF "$t")" "$(git show $B:plugins/factory/skills/land/pr.md | grep -cF "$t")"; done; uv run --quiet --script scripts/sdlc.py accept 708 2>&1 | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d["passed"], d["warnings"])'
Exit: 0
Output:
    "make rest-pr": REF 0 README 0 pr.md 0
    ["check"]: REF 0 README 0 pr.md 0
    Scope: pr_rest: REF 0 README 0 pr.md 0
    match by tree: REF 0 README 0 pr.md 0
    gate=pr: REF 0 README 0 pr.md 0
    pr_gate: REF 0 README 0 pr.md 0
    pr_checks: REF 0 README 0 pr.md 0
    True ["checks.md: ## docs name the pull-request gate: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"]

### Call 150

Command:
    uv run --quiet --script scripts/sdlc.py accept 708 2>&1 | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d["passed"], d["warnings"])'; uv run --quiet --script plugins/factory/scripts/factory.py checks-clear 708 2>&1 | tail -5 || true
Exit: 0
Output:
    True ["checks.md: ## docs name the pull-request gate: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"]
    usage: factory.py [-h]
                      {config,start,seed,open-seed,spike,fresh,verdicts,decisions,ask,carry,defuse,snapshot,gate,check,park,shots,write-spec,stage,hold,urgent,restart,upgrade,move,rewrite,precheck,agent,sdlc-path,land-check,land,resolve,train,l
                      ...
    factory.py: error: argument cmd: invalid choice: 'checks-clear' (choose from config, start, seed, open-seed, spike, fresh, verdicts, decisions, ask, carry, defuse, snapshot, gate, check, park, shots, write-spec, stage, hold, urgent, restart

### Call 151

Command:
    grep -n "greps a phrase in a .md file" scripts/*.py | head -3
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:2245:    "greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't "

### Call 152

Command:
    sed -n 2225,2300p scripts/sdlc.py
Exit: 0
Output:
    def _pipeline_greps_a_phrase(stages: list[list[str]]) -> bool:
        """`_greps_a_phrase()` for one pipeline, its stages in order: `fed` while the pipe carries a
        doc's lines as they are, until a `tr` joins them."""
        fed = False
        for stage in stages:
            words = [w for w in stage if w != "!" and not re.match(r"^\w+=", w)]
            if words and words[0] == "git":  # `git grep`
                words = words[1:]
            if not words:
                continue
            if words[0] in {"tr", "echo", "printf"}:  # joins the lines, or names a file unread
                fed = False
                continue
            if words[0] in {"grep", "egrep", "fgrep"}:
                files = _grep_phrase_files(words[1:])
                if files is not None and (any(_is_doc(f) for f in files) or (fed and not files)):
                    return True
            fed = fed or any(_is_doc(w) for i, w in enumerate(words) if words[i - 1 : i] != [">"])
        return False

### Call 153

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, re
    spec = importlib.util.spec_from_file_location("s", "scripts/sdlc.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    text = open(".sdlc/work/708-pr-landing-remote-check-is-the-gate/checks.md").read()
    block = text.split("```sh\n",1)[1].split("```",1)[0]
    for line in block.splitlines():
        if m._greps_a_phrase(line): print("FLAG:", line)
    EOF
Exit: 0
Output:
    FLAG: grep -qF '"make rest-pr"' docs/REFERENCE.md

### Call 154

Command:
    uv run --quiet --script scripts/sdlc.py accept 708 2>&1 | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d["passed"], d["warnings"])'; git show $(git merge-base HEAD main):docs/REFERENCE.md | grep -cF rest-pr
Exit: 0
Output:
    True []
    0

### Call 155

Command:
    echo "--- gate kinds"; git grep -n "reused\`, \`rest\`\|full, reused, rest\|\`train\` (an earlier\|gate=full\b" -- '*.md' | grep -v "^.sdlc/work" | head; echo "--- scopes"; git grep -n "Scope: land_rest\|round|land_rest\|\`land_rest\` for a landing" -- '*.md' '*.py' | grep -v "^tests/\|^.sdlc/work" | head; echo "--- pr-check lines"; git grep -n "numbers above history" -- '*.md' | grep -v "^.sdlc/work" | head; echo "--- proposal keys"; git grep -n "changes_requested, checks" | grep -v "^tests/\|^.sdlc/work" | head; echo "--- config keys"; git grep -ln "land_rest\|bisect_remote" -- defaults guide skills plugins/factory/skills README.md docs | head
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:1001:all of `check`, so the change lands `gate=full`. It is your contract that each checks what its
    docs/REFERENCE.md:3232:pass included, `reused`, `rest`, `train`, `none`) over the factory's landings, and `unknown` for a
    docs/REFERENCE.md:3579:check left out), `train` (an earlier gate at the train's tip, on a later change's commit), `pr`
    plugins/factory/README.md:544:  `gate=full`. A red tip is bisected
    plugins/factory/README.md:569:  `gate=full|reused|rest|train|none`, for the retrospective's `gated` figures. Every landing
    --- scopes
    plugins/factory/scripts/factory.py:5820:    check's attempt, `land_rest` for a landing's remainder, `bisect` for a bisected train prefix's
    plugins/factory/scripts/factory.py:8393:    `[commands] land_rest` runs in `check`'s place, its attempt `Scope: land_rest` with a
    plugins/factory/skills/land/steps.md:55:  `check`'s place (`Scope: land_rest`). The change's commit then says how it was gated, `gate=` on
    scripts/run_records.py:3401:SCOPE_RE = re.compile(r"^Scope: (round|land_rest|bisect|pr_rest|pr)\s*$")
    scripts/run_records.py:3492:    attempt, `land_rest` for a landing's remainder, `bisect` for a bisected prefix's, `pr_rest`
    --- pr-check lines
    --- proposal keys
    docs/CONTRIBUTING.md:649:  head, sha, approvals, approved, changes_requested, checks, check_runs, mergeable, behind,
    scripts/trackers/github.py:395:        state, head, sha, approvals, approved, changes_requested, checks, check_runs, mergeable,
    --- config keys
    docs/CONTRIBUTING.md
    docs/REFERENCE.md
    plugins/factory/skills/land/steps.md
    skills/retro/SKILL.md

### Call 156

Command:
    sed -n 3228,3236p docs/REFERENCE.md; echo ----; sed -n 565,572p plugins/factory/README.md; echo ----; sed -n 5815,5824p plugins/factory/scripts/factory.py; echo ---; sed -n 50,58p plugins/factory/skills/land/steps.md; echo ---; git grep -n "gated\b.*kind\|each kind\|five kinds\|six kinds" -- '*.md' 'scripts/*.py' 'plugins/**/*.py' | grep -v "^.sdlc/work" | head
Exit: 0
Stages: 0 0 0
Output:
      (`commands.bisect_remote` first, `Scope: bisect`), whose pass lands nothing. A change alone on the
      base whose round gate passed on the tree that lands, but for the register and its own folder, is
      never named for `check`: the train reuses that gate itself (`Exit: reused`, nothing run) and its
      reading says `gate_reused`, or, where the round ran `round_check`, names `gate` with `rest`, and
      `gate <NNN> --land` runs the base branch's `commands.land_rest`, what the round left out, in
      `check`'s place (`Scope: land_rest`). The change's commit then says how it was gated, `gate=` on
      its `Sdlc-Landed:` line. Every landing gate, a reused one too, is red with nothing run (`Exit:
      leak`) while a change folder it covers or a file it pushes holds a line the leak scan refuses,
      named by file and line; `factory.py defuse NNN` fixes a folder's.
    ---
    docs/FEATURES.md:221:- **`Sdlc-Use`**: what each kind of heavy factory step used of the machine: its runs, wall and CPU seconds, the share it was given, the slots it held and its peak memory. Specified: `scripts/metrics.py`. Depends on: `fa
    docs/REFERENCE.md:3197:each kind of step used against the share it was given, from `runs/machine-use.jsonl` (*Metrics*),
    docs/REFERENCE.md:3231:how the landings were gated (484): `kinds`, each `Sdlc-Landed` `gate=` (`full`, a `land_remote`
    docs/REFERENCE.md:3574:says how the landing was gated, `gate=<kind>`, written by `land --close` from the passing gate
    docs/REFERENCE.md:3861:What each kind of heavy step used goes on lines of their own, on a factory change's `Close`
    guide/process.md:523:and how each kind has grown since the last retrospective, and whatever the host's
    plugins/factory/MACHINE.md:156:is load the factory didn't book. A legend then names each kind holding slots in its meter colour,
    plugins/factory/scripts/autopilot.py:66:# Review debt's weight for each kind of call autopilot makes (R24): `[autopilot.debt_weights]`.
    plugins/factory/scripts/factory.py:10606:    each kind means for the per-command hold is `rules_fall_back()`'s."""
    plugins/factory/scripts/parking.py:6:`SDLC-BUSY-RESOURCE:`, `SDLC-BUSY-HOLDER:` and `SDLC-BUSY-UNTIL:`, the last line of each kind

### Call 157

Command:
    git diff scripts/retro.py; sed -n 3236,3242p docs/REFERENCE.md
Exit: 0
Output:
    +    (564 R10, 708); `saved_s`, an estimate:
         `reused` times `check`'s median, plus `rest` times `check`'s less `land_rest`'s, null when a
         median it needs is unknown; and
         `ready_wait`'s median for the changes that landed alone and in trains of two or more, from
    @@ -2233,7 +2234,7 @@ def _gated(window: list[dict], landings: list[dict]) -> dict:
         # attempt a remote decided ran elsewhere, its time mostly a wait on the runners, so `check`'s
         # median, and the estimate made from it, stay local runs' (572 R9).
         here = [g for g in ran if g.get("remote") is None]
    -    check = [g["seconds"] for g in here if g["scope"] not in ("land_rest", "bisect")]
    +    check = [g["seconds"] for g in here if g["scope"] not in ("land_rest", "bisect", "pr_rest")]
         rest = [g["seconds"] for g in here if g["scope"] == "land_rest"]
         remote = [g["seconds"] for g in ran
                   if g.get("remote") == "land_remote" and g["scope"] == "full"]  # fmt: skip
    attempts that ran, `check`'s and `land_rest`'s apart, each over attempts run here alone, and
    `land_remote`'s, the full attempts a `land_remote` decided (their `Remote: land_remote` line,
    572), whose time is mostly a wait on the remote and so moves neither the others nor the estimate
    (a reused gate ran nothing and adds none, and a bisected prefix's `bisect_check` or
    `bisect_remote` counts in none); `saved_s`, an `estimate`: `reused` times
    `check`'s median, plus `rest` times `check`'s less `land_rest`'s, null when a median it needs is
    unknown; and `ready_wait`, the median `Sdlc-Lead` `ready_wait` for the changes that landed alone

### Call 158

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(p, a, b):
        f = Path(p); t = f.read_text()
        assert t.count(a) == 1, (p, a, t.count(a)); f.write_text(t.replace(a, b), newline="\n") if False else f.write_text(t.replace(a, b))
    rep("docs/REFERENCE.md", "pass included, `reused`, `rest`, `train`, `none`) over", "pass included, `reused`, `rest`, `train`, `pr`, `none`) over")
    rep("docs/REFERENCE.md", "`bisect_remote` counts in none); `saved_s`", "`bisect_remote`, or a pull request gate's `pr_rest`, counts in none); `saved_s`")
    rep("plugins/factory/README.md", "`gate=full|reused|rest|train|none`, for", "`gate=full|reused|rest|train|pr|none`, for")
    rep("plugins/factory/scripts/factory.py", "`bisect` for a bisected train prefix's\n    `bisect_check`, else `full`)", "`bisect` for a bisected train prefix's\n    `bisect_check`, `pr_rest` for a pull request gate's local remainder, `pr` for its named\n    checks' red, else `full`)")
    EOF
    git diff --stat
Exit: 0
Output:
     plugins/factory/scripts/factory.py |  21 +-
     plugins/factory/scripts/landing.py | 177 +++++++++++++++--
     plugins/factory/scripts/train.py   |  77 ++++++--
     plugins/factory/skills/land/pr.md  |  13 +-
     scripts/closing.py                 |  80 +++++++-
     scripts/metrics.py                 |   7 +-
     scripts/retro.py                   |   5 +-
     scripts/run_records.py             |  12 +-
     scripts/sdlc.py                    |  19 +-
     scripts/trackers/github.py         |  67 ++++++-
     tests/fake_gh.py                   |   8 +
     tests/test_archive.py              |  73 +++++++
     tests/test_land.py                 |   1 +
     tests/test_land_pr.py              | 390 +++++++++++++++++++++++++++++++++++++
     tests/test_metrics.py              |   9 +
     tests/test_pull_request.py         | 117 +++++++++++
     tests/test_retro.py                |  19 +-
     tests/test_sdlc.py                 |  42 ++++
     tests/test_train_lifecycle.py      |  17 +-
     23 files changed, 1168 insertions(+), 74 deletions(-)

### Call 159

Command:
    grep -n "SCOPE_RE\|land_rest|bisect" plugins/factory/scripts/*.py scripts/*.py | head; git grep -n "\[git\]\` keys\|direct\`, \`land\`\|land, direct" -- docs README.md | head -5
Exit: 0
Stages: 1 0
Output:
    plugins/factory/scripts/factory.py:5845:        elif attempts and (m := run_records.SCOPE_RE.match(line)):
    scripts/run_records.py:3401:SCOPE_RE = re.compile(r"^Scope: (round|land_rest|bisect|pr_rest|pr)\s*$")
    scripts/run_records.py:3513:        elif attempts and (m := SCOPE_RE.match(line)):

### Call 160

Command:
    uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests | tail -3
Exit: 1
Stages: 1
Output:
    1354 |     _, branch = _proposed(root, capsys, monkeypatch)
    1355 |     (pr,) = fake()["prs"]
    1356 |     run = {"__typename": "CheckRun", "name": "check", "status": "COMPLETED", "conclusion": "SUCCESS"}
         |                                                                                                     ^
    1357 |     fake.pr(pr["number"], statusCheckRollup=[run])
    1358 |     _, out = _close(root, "001", capsys, monkeypatch, check_only=True)
         |

    E501 Line too long (101 > 100)
        --> tests/test_pull_request.py:1361:101
         |
    1359 |     assert out["pr_checks"] == {"check": "passing", "lint": "missing"}, out
    1360 |     assert out["pr_gate"] == "waiting"
    1361 |     lint = {"__typename": "CheckRun", "name": "lint", "status": "COMPLETED", "conclusion": "SUCCESS"}
         |                                                                                                     ^
    1362 |     status = {"__typename": "StatusContext", "context": "check", "state": "FAILURE"}
    1363 |     fake.pr(pr["number"], statusCheckRollup=[run, lint, status])
         |

    Found 17 errors.

### Call 161

Command:
    uv run --group dev ruff format scripts plugins tests | tail -2 && uv run --group dev ruff check scripts plugins tests --output-format concise
Exit: 1
Output:
    3 files reformatted, 308 files left unchanged
    plugins/factory/scripts/factory.py:8185:9: SIM102 Use a single `if` statement instead of nested `if` statements
    scripts/closing.py:2516:101: E501 Line too long (101 > 100)
    scripts/metrics.py:222:101: E501 Line too long (115 > 100)
    scripts/run_records.py:3493:101: E501 Line too long (175 > 100)
    scripts/sdlc.py:297:101: E501 Line too long (101 > 100)
    scripts/sdlc.py:1146:101: E501 Line too long (105 > 100)
    scripts/trackers/github.py:396:101: E501 Line too long (166 > 100)
    tests/test_archive.py:3979:101: E501 Line too long (102 > 100)
    Found 8 errors.

### Call 162

Command:
    sed -n 8170,8192p plugins/factory/scripts/factory.py; sed -n 218,223p scripts/metrics.py; sed -n 3488,3496p scripts/run_records.py; sed -n 392,400p scripts/trackers/github.py
Exit: 0
Output:
    `[commands] check`. A reader names all six. A line without it, every landing from before, is unknown, never a gate.

    def read_gate_attempts(text: str) -> list[dict]:
        """A gate record's attempts, oldest first, each its verdict, build, exit, seconds and slot
        wait (`waited`, None for an attempt from before the `Waited:` line), the command it ran
        (`command`, None before the `Command:` line), its `scope` (`round` for a round check's
        attempt, `land_rest` for a landing's remainder, `bisect` for a bisected prefix's, `pr_rest`
        and `pr` for a pull request gate's remainder and its checks' red (708), else `full`), the remote that decided it (`remote`, the key `REMOTE_RE` reads, else None, 572), the
        acceptance checks that ran
        out of time (`timed_out`, as `TIMED_OUT_RE` reads them, else None), its `source` (`check` for
        one taken from a `factory.py check`, 559, else None) and its output's tail,

        def proposal(self, ref: int | str | None, timeout: float | None = None) -> dict:
            """The pull request `ref` (its number, or its branch) as GitHub has it now: `{number, url,
            state, head, sha, approvals, approved, changes_requested, checks, check_runs, mergeable,
            behind, auto_merge, why}`, `check_runs` each check's word by its name (`check_runs()`). `state` is `open`, `merged`, `closed` or, whenever it can't be read or
            `timeout` seconds run out, `unknown` with `why`; `head` is the branch's tip and `sha` the
            commit it merged as; `approved` and `changes_requested` are GitHub's verdict on the
            reviews, `behind` whether the branch must be updated before it can merge, and `auto_merge`
            is on only by rebase. With `ref` None, what the repo allows instead: `{rebase, squash,

### Call 163

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(p, a, b):
        f = Path(p); t = f.read_text()
        assert t.count(a) == 1, (p, a, t.count(a)); f.write_text(t.replace(a, b))
    rep("plugins/factory/scripts/factory.py", """        elif named and not leaks and (found is None or found["scope"] != "full"):
                # 564 R3: a prefix below a red tip, the reuse rules settling nothing, runs the base
                # branch's `bisect_check`, told the tip's red record.
                if cut := train.bisect_for(root, named[0], folder.name):
                    (command, extra, bisects), scope = cut, "bisect"
    """, """        elif (
                named
                and not leaks
                and (found is None or found["scope"] != "full")
                and (cut := train.bisect_for(root, named[0], folder.name))
            ):
                # 564 R3: a prefix below a red tip, the reuse rules settling nothing, runs the base
                # branch's `bisect_check`, told the tip's red record.
                (command, extra, bisects), scope = cut, "bisect"
    """)
    rep("scripts/closing.py", """its
        pattern matches any ref ending in it (`refs/heads/a/refs/heads/main`), listed first (708 R14).\"\"\"""", """its
        pattern matches any ref ending in it (`refs/heads/a/refs/heads/main`), listed first (708
        R14).\"\"\"""")
    rep("scripts/metrics.py", "`[commands] check`. A reader names all six. A line without it, every landing from before, is unknown, never a gate.", "`[commands] check`. A reader names all six. A line without it, every landing from before, is\nunknown, never a gate.")
    rep("scripts/run_records.py", """`pr_rest`
        and `pr` for a pull request gate's remainder and its checks' red (708), else `full`), the remote that decided it (`remote`, the key `REMOTE_RE` reads, else None, 572), the
        acceptance checks that ran""", """`pr_rest`
        and `pr` for a pull request gate's remainder and its checks' red (708), else `full`), the
        remote that decided it (`remote`, the key `REMOTE_RE` reads, else None, 572), the acceptance
        checks that ran""")
    rep("scripts/trackers/github.py", """`check_runs` each check's word by its name (`check_runs()`). `state` is `open`, `merged`, `closed` or, whenever it can't be read or
            `timeout`""", """`check_runs` each check's word by its name (`check_runs()`). `state` is `open`,
            `merged`, `closed` or, whenever it can't be read or `timeout`""")
    rep("scripts/sdlc.py", "        # landing's tip in `check`'s place where they are the gate (708); unset, the leak scan alone.", "        # landing's tip in `check`'s place where they are the gate (708); unset, the leak scan\n        # alone.")
    rep("scripts/sdlc.py", "        # `land`, `direct` and `pr_checks` only once set, so a host that never set them sees nothing new.", "        # `land`, `direct` and `pr_checks` only once set, so a host that never set them sees\n        # nothing new.")
    rep("tests/test_archive.py", "# ---------------------------------------------------------------- a pull request's named checks (708)", "# -------------------------------------------------------------- a pull request's named checks (708)")
    EOF
    sed -n 393,402p scripts/trackers/github.py; uv run --group dev ruff check scripts plugins tests --output-format concise && uv run --group dev ruff format --check scripts plugins tests | tail -1
Exit: 1
Stages: 1
Output:
        def proposal(self, ref: int | str | None, timeout: float | None = None) -> dict:
            """The pull request `ref` (its number, or its branch) as GitHub has it now: `{number, url,
            state, head, sha, approvals, approved, changes_requested, checks, check_runs, mergeable,
            behind, auto_merge, why}`, `check_runs` each check's word by its name (`check_runs()`). `state` is `open`,
            `merged`, `closed` or, whenever it can't be read or `timeout` seconds run out, `unknown` with `why`; `head` is the branch's tip and `sha` the
            commit it merged as; `approved` and `changes_requested` are GitHub's verdict on the
            reviews, `behind` whether the branch must be updated before it can merge, and `auto_merge`
            is on only by rebase. With `ref` None, what the repo allows instead: `{rebase, squash,
            merge, auto_merge, delete_branch, signed_in, why}`, each None when it can't be read;
            `delete_branch` is whether GitHub deletes a merged branch itself."""
    scripts/trackers/github.py:396:101: E501 Line too long (114 > 100)
    scripts/trackers/github.py:397:101: E501 Line too long (149 > 100)
    Found 2 errors.

### Call 164

Command:
    uv run --group dev ruff check scripts plugins tests --output-format concise && uv run --group dev ruff format --check scripts plugins tests | tail -1
Exit: 1
Stages: 1
Output:
    scripts/trackers/github.py:398:101: E501 Line too long (163 > 100)
    Found 1 error.

### Call 165

Command:
    uv run --group dev ruff check scripts plugins tests --output-format concise && uv run --group dev ruff format --check scripts plugins tests | tail -1
Exit: 1
Stages: 1
Output:
    scripts/trackers/github.py:399:101: E501 Line too long (165 > 100)
    Found 1 error.

### Call 166

Command:
    uv run --group dev ruff check scripts plugins tests --output-format concise && uv run --group dev ruff format --check scripts plugins tests | tail -1
Exit: 1
Stages: 1
Output:
    scripts/trackers/github.py:401:101: E501 Line too long (165 > 100)
    Found 1 error.

### Call 167

Command:
    uv run --group dev ruff check scripts plugins tests --output-format concise && uv run --group dev ruff format --check scripts plugins tests | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    311 files already formatted

### Call 168

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 708 2>&1 | tail -40
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 5.701 tests/test_preflight.py
    remote-gate-time 20.840 tests/test_proposal_lifecycle.py
    remote-gate-time 122.725 tests/test_pull_request.py
    remote-gate-time 76.493 tests/test_record_pull_request.py
    remote-gate-time 28.262 tests/test_register_github.py
    remote-gate-time 5.006 tests/test_register_lands.py
    remote-gate-time 16.463 tests/test_retro_hosts.py
    remote-gate-time 0.347 tests/test_risk.py
    remote-gate-time 5.208 tests/test_setup_lifecycle.py
    remote-gate-time 19.293 tests/test_stage_lifecycle.py
    remote-gate-time 2.548 tests/test_stalled.py
    remote-gate-time 15.867 tests/test_windows.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[landing] - AssertionError: factory.py calls these in landing.py; they should stay: ['pr_gated']
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses - AssertionError: drop the argument:
    FAILED tests/test_surface.py::test_every_key_has_a_reader - AssertionError: assert ['commands.pr_rest'] == []
    FAILED tests/test_lifecycles.py::test_every_table_is_drawn_in_the_process_doc[MEMBER_LIFECYCLE] - AssertionError: docs/PROCESS.md's diagram of MEMBER_LIFECYCLE should be:
    FAILED tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing - assert ['docs/CONTRI...r acceptance'] == []
    Remote gate red (red at gate (1): pytest, gate (2): pytest, gate (4): pytest, gate (3): pytest): run 52718053463

### Call 169

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_modules.py::test_the_line_between_script_and_module_holds" tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses tests/test_surface.py::test_every_key_has_a_reader "tests/test_lifecycles.py::test_every_table_is_drawn_in_the_process_doc" tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing 2>&1 | grep -E "^E |Error|passed|failed" | head -60
Exit: 0
Stages: 1 0 0
Output:
    E             live --> ejected: train --eject
    E             any_2 --> [*]: train --stop
    E         ```
    E
    E       assert '```mermaid\n...--stop\n```\n' == '```mermaid\n...--stop\n```\n'
    E
    E         Skipping 373 identical leading characters in diff, use -v to show
    E           close
    E         -     proposed --> live: land --close
    E               live --> ejected: train --eject
    E               any_2 --> [*]: train --stop
    E           ```
    tests/test_lifecycles.py:158: AssertionError
    E       assert ['docs/CONTRI...r acceptance'] == []
    E
    E         Left contains 3 more items, first extra item: "docs/CONTRIBUTING.md:681: 'the checks', write acceptance checks, or acceptance"
    E         Use -v to get more diff
    tests/test_feature_map.py:339: AssertionError
    FAILED tests/test_surface.py::test_every_key_has_a_reader - AssertionError: a...
    5 failed, 26 passed in 4.34s

### Call 170

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing -vv 2>&1 | grep -E "^E  " | head; sed -n 395,420p tests/test_surface.py; sed -n 1380,1400p tests/test_modules.py; grep -n "MEMBER_LIFECYCLE" -A22 docs/PROCESS.md | head -30
Exit: 0
Stages: 0 0
Output:
    223-its pull request is open where the base branch lands through pull requests, `landed` once it is on
    224-the base branch, and `ejected` once it was taken out. A change the marshal adds mid-train
    225-comes in `live`, and leaves the train again if it is refused before its commit (604). One a direct
    226-train has handed to `sdlc.py close --way direct` stays `live`, marked, until close's record settles
    227-it (686). No build starts on a live or proposed one.
    228-
    229-```mermaid
    230-stateDiagram-v2
    231-    live
    232-    proposed
    233-    landed
    234-    ejected
    235-    state "live, landed or ejected" as any_1
    236-    state "live, proposed, landed or ejected" as any_2
    237-    [*] --> live: train --begin, train
    238-    [*] --> ejected: train --begin
    239-    any_1 --> [*]: train
    240-    live --> landed: land --close
    241-    proposed --> landed: land --close
    242-    live --> proposed: land --close

### Call 171

Command:
    grep -n "PAIRS\b\|^LANDING_NAMES\|LANDING" tests/test_modules.py | head; grep -n "pr_gated\|gate_checks" plugins/factory/scripts/*.py | head -30; uv run --group dev pytest -q -p no:randomly tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing -vv 2>&1 | grep -E "^E   +\+ +\"" 
Exit: 0
Stages: 1 0
Output:
    plugins/factory/scripts/landing.py:4076:    requests' named checks are the gate (`pr_gated()`, 708), close's `pr_gate` decides: an open
    plugins/factory/scripts/landing.py:4101:    gate = shown.get("pr_gate") if pr_gated(root, state) else None
    plugins/factory/scripts/landing.py:4110:    if pr_gated(root, state) and gate != "passed":
    plugins/factory/scripts/landing.py:4450:    checks are the gate (`pr_gated()`), `pr`, whatever covered it at the tip (708 R11)."""
    plugins/factory/scripts/landing.py:4452:    if pr_gated(root, named[0] if named else None):
    plugins/factory/scripts/landing.py:4606:        state, name, factory.train._train_took_part(root, state, name), pr_gated(root, state)
    plugins/factory/scripts/train.py:378:def train_record(state: dict, name: str, gates: list[dict], pr_gated: bool = False) -> str:
    plugins/factory/scripts/train.py:387:    tip = next((g for g in reversed(gates) if covers(g, pr_gated)), None)
    plugins/factory/scripts/train.py:1966:    (217 R6), or its pull requests' named checks are the gate (`landing.pr_gated()`, 708), whose
    plugins/factory/scripts/train.py:1969:    if factory._base_check(main, base) is not None or factory.landing.pr_gated(main, state):
    plugins/factory/scripts/train.py:1984:    pull requests' named checks are the gate (`landing.pr_gated()`, 708 R4), nothing is reused:
    plugins/factory/scripts/train.py:1986:    if factory.landing.pr_gated(main, state):
    plugins/factory/scripts/train.py:2027:    named checks are the gate (`landing.pr_gated()`, 708 R4), a gate is due whatever `check` says,
    plugins/factory/scripts/train.py:2030:    gated = factory.landing.pr_gated(main, state)
    plugins/factory/scripts/train.py:2394:def covers(gate: dict, pr_gated: bool = False) -> bool:
    plugins/factory/scripts/train.py:2397:    unless the pull requests' named checks are the gate now, `pr_gated` (`landing.pr_gated()`,
    plugins/factory/scripts/train.py:2401:    return gate["verdict"] == "PASS" and scope != "bisect" and (scope != "pr_rest" or pr_gated)
    plugins/factory/scripts/train.py:2451:    where the pull requests' named checks are the gate (`landing.pr_gated()`, 708 R4), `pr_rest`."""
    plugins/factory/scripts/train.py:2452:    if factory.landing.pr_gated(tree, state):
    E         +     "docs/CONTRIBUTING.md:681: 'the checks', write acceptance checks, or "...

### Call 172

Command:
    sed -n 190,215p tests/test_modules.py; grep -n "def test_no_doc_uses_a_retired_phrasing" -A30 tests/test_feature_map.py | head -40; git diff docs/CONTRIBUTING.md
Exit: 0
Output:
    +  head, sha, approvals, approved, changes_requested, checks, check_runs, mergeable, behind,
    +  auto_merge, why}`, `state` being `open`, `merged`, `closed` or `unknown`, which is what an
    +  unreadable one is, or one that took more than `timeout` seconds, always with a `why`.
    +  `check_runs`, optional, is each check on its head by name, one word each (`passing`, `failing`,
    +  `pending`), which close reduces to the base's `[git] pr_checks` (708); without it every named
    +  check is `unknown`, never passing. `approved` and `changes_requested` are
       the host's verdict on the reviews (with none required, the reviews'), and `behind` whether the
       branch must be updated before it can merge. Close calls it with no `timeout`; `pr_reading.py`, for
       `status` and the board, with one, and caches the reading in `sdlc-pull-requests.json` in the git
    @@ -675,6 +678,10 @@ first two, and close and release refuse a tracker without them by name:
       and `why` the reason under each fact's name that couldn't be read, which is then None.
       A `base` the host doesn't have yet has none and needs no pull request. Only `pr-check --setup`
       calls it; a tracker without it gives every fact as None;
    +- `required_checks(base, timeout)`: the checks the host requires before a pull request merges
    +  into `base`, read and never set, each call within `timeout` seconds: `{names, whole, why}`,
    +  `whole` when every source of them was read, so a name not in `names` isn't required, else `why`
    +  (708). Only `pr-check`'s `required checks` calls it; a tracker without it reads `unknown`;
     - `permission(timeout)`: the signed-in account's role on the repo, `{role, why}`, `role` one of
       `read`, `triage`, `write`, `maintain` or `admin`, or None with `why` for anything else, a failed
       read or one past `timeout` seconds. Close reads it, in the run itself, to offer a direct landing

### Call 173

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    sys.path.insert(0, "tests")
    spec = importlib.util.spec_from_file_location("tfm", "tests/test_feature_map.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    for f in m._retired_phrasings(m._prose(Path("."))): print(f)
    EOF
Exit: 0
Output:
    docs/CONTRIBUTING.md:681: 'the checks', write acceptance checks, or acceptance
    docs/REFERENCE.md:577: 'the checks', write acceptance checks, or acceptance
    docs/REFERENCE.md:601: 'the checks', write acceptance checks, or acceptance

### Call 174

Command:
    sed -n 570,605p docs/REFERENCE.md
Exit: 0
Output:
      remainder at a tip of two or more is bisected by `pr_rest` itself. `[commands] build` runs as
      before.
    - **pr-check's `required checks`** is `met` only when GitHub requires every named check before a
      pull request merges into the base branch, by a ruleset's required status checks or classic branch
      protection; `unmet` names those it doesn't, and `unknown` says why GitHub couldn't say (classic
      protection is shown to an admin alone). `land-check` and `train --begin` refuse until it is
      `met`, so GitHub never merges on a red check. The plugin edits no ruleset.
    - **While a change waits,** close's `--check` reports `pr_checks`, each named check `passing`,
      `failing`, `pending`, `missing` (not reported) or `unknown` (the pull request unread, its head not
      the commit close pushed), and `pr_gate`: `passed` only when every one is passing, `red` when one is
      failing, else `waiting`. Missing or unknown waits, never passes.
    - **A red check** puts the change back in line, its pull request open: a `Scope: pr` FAIL naming
      each failing check joins its landing gate record, and the train patches it as it patches a red
      tip. Once the round is done and the remainder passes again, close itself pushes the change to the
      same pull request. Autopilot's train, or a patch round that halts, stops instead, since a change
      whose pull request is open is never put back: the stop names the checks, the pull request,
      `/sdlc:close NNN` and `train --stop`, which leaves it as a proposed change.
    - **A merge with a named check not passing,** by an admin or a rule that changed, is never finished
      by the train: it stops for `/sdlc:close NNN`.
    - **It lands `gate=pr`** on `Sdlc-Landed:` (*Metrics*). The landing question says the remainder

### Call 175

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(p, a, b):
        f = Path(p); t = f.read_text()
        assert t.count(a) == 1, (p, a, t.count(a)); f.write_text(t.replace(a, b))
    rep("docs/REFERENCE.md", "Name the checks CI reports,\nby the names", "Name each check CI reports,\nby the name")
    rep("docs/REFERENCE.md", "the stop names the checks, the pull request,", "the stop names each failing check, the pull request,")
    rep("docs/CONTRIBUTING.md", "- `required_checks(base, timeout)`: the checks the host requires", "- `required_checks(base, timeout)`: each check the host requires")
    EOF
    sed -n 576,579p docs/REFERENCE.md; grep -n "check_runs\|names the checks\|Name the checks" checks.md .sdlc/work/708-pr-landing-remote-check-is-the-gate/checks.md 2>/dev/null; uv run --group dev pytest -q -p no:randomly tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    **The pull request's checks as the gate: `[git] pr_checks`** (708). Where your CI runs your suite
    on every pull request, the train's local `check` at the tip repeats it. Name each check CI reports,
    by the name GitHub shows (a job's name, or a status's context), in `[git] pr_checks`, and a factory
    landing by pull request treats them as its gate. Read from the base branch, as `land` is, so a
    1 passed in 0.18s

### Call 176

Command:
    grep -n "def _key_readers" -A45 scripts/retro.py | head -70; grep -n "land_rest\|bisect_check" plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
    5194-    return _READERS[cache]
    5195-
    5196-
    5197-def _keys_set(home: Path, ref: str | None) -> set[str] | None:
    5198-    """The `section.key`s the config at `ref` sets itself, read raw, never merged over the
    5199-    defaults; None with no ref to read."""
    5200-    if not ref:
    5201-        return None
    5202-    text = sdlc._git(home, "show", f"{ref}:{sdlc.HOST_DIR}/config.toml")
    5203-    try:
    535:# What a bisected train prefix's `[commands] bisect_check` is told (564 R3): the absolute path of
    1760:    `Changed:` line holds, and what a landing's own list must match to run `land_rest` (R4)."""
    5820:    check's attempt, `land_rest` for a landing's remainder, `bisect` for a bisected train prefix's
    5821:    `bisect_check`, `pr_rest` for a pull request gate's local remainder, `pr` for its named
    7650:    `check` and `bisect_remote` before a bisected prefix's `bisect_check` (572). The host's other
    7929:    "bisect": ("bisect_remote", "bisect_check"),
    8176:            # 708 R4: no reuse, no `land_rest`, no `bisect_check` and no remote: the remainder the
    8179:        elif ran := train.land_rest_for(root, base, found):
    8181:            (command, extra), scope = ran, "land_rest"
    8192:            # branch's `bisect_check`, told the tip's red record.

### Call 177

Command:
    grep -n "pr_rest\|pr_checks" plugins/factory/skills/land/*.md
Exit: 0
Output:
    plugins/factory/skills/land/pr.md:27:branch names `[git] pr_checks`, both texts say `its local remainder (<pr_rest>) run once at the
    plugins/factory/skills/land/pr.md:61:  (`resume.md` says how to report it). Where the base names `[git] pr_checks`, the step reads

### Call 178

Command:
    grep -n "def test_pr_gated_is_read_from_the_base_branch_alone" -A3 tests/test_land_pr.py; grep -n "capsys" tests/test_land_pr.py | grep -n "pr_gated_is_read" 
Exit: 0
Stages: 0 0
Output:
    1190:def test_pr_gated_is_read_from_the_base_branch_alone(tmp_path, fake, remote, capsys) -> None:
    1191-    """708 R2: the mode only where the base's committed config says `land = "pr"` and names
    1192-    `pr_checks`, the train not begun `--way direct`; never a change's own worktree's."""
    1193-    root = _gated_repo(tmp_path, fake)
    123:1190:def test_pr_gated_is_read_from_the_base_branch_alone(tmp_path, fake, remote, capsys) -> None:

### Call 179

Command:
    sed -n 218,250p docs/PROCESS.md
Exit: 0
Output:
        live
        proposed
        landed
        ejected
        state "live, landed or ejected" as any_1
        state "live, proposed, landed or ejected" as any_2
        [*] --> live: train --begin, train
        [*] --> ejected: train --begin
        any_1 --> [*]: train
        live --> landed: land --close
        proposed --> landed: land --close
        live --> proposed: land --close
        live --> ejected: train --eject
        any_2 --> [*]: train --stop
    ```

    ### A landed change's deploy: `DEPLOY_LIFECYCLE`

    The change's entry in the deploy record, and its close's deploy lock. Both `running` and
    `deploying` are an entry the close wrote as it began: it is `running` while the lock is held, and

### Call 180

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(p, a, b):
        f = Path(p); t = f.read_text()
        assert t.count(a) == 1, (p, a, t.count(a)); f.write_text(t.replace(a, b))
    rep("docs/PROCESS.md", "    live --> proposed: land --close\n    live --> ejected", "    live --> proposed: land --close\n    proposed --> live: land --close\n    live --> ejected")
    rep("docs/PROCESS.md", "it (686). No build starts on a live or proposed one.", "it (686). One whose pull request's named checks went red goes back to `live`, its pull request\nstill open, to be patched and proposed again (708). No build starts on a live or proposed one.")
    EOF
    uv run --group dev pytest -q -p no:randomly "tests/test_modules.py" tests/test_suite_shape.py tests/test_surface.py tests/test_lifecycles.py tests/test_feature_map.py tests/test_skills.py tests/test_factory_docs.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 93%]
    .......................................................................  [100%]
    1079 passed in 24.27s

### Call 181

Command:
    uv run --quiet --script scripts/sdlc.py accept 708 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('passed'), d.get('warnings'))"; uv run --group dev ruff check scripts plugins tests -q && uv run --group dev ruff format --check scripts plugins tests | tail -1
Exit: 0
Stages: 0 0
Output:
    True []
    311 files already formatted

### Call 182

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 708 2>&1 | tail -12
Exit: 0
Stages: 0 0
Output:
    Plugin directory checks for <path-to-clone>/.claude/worktrees/708-pr-landing-remote-check-is-the-gate/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it ru

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 183

Command:
    ls .sdlc/work/708-pr-landing-remote-check-is-the-gate/ .sdlc/work/708-pr-landing-remote-check-is-the-gate/build 2>/dev/null; cat .sdlc/work/708-pr-landing-remote-check-is-the-gate/notes.md 2>/dev/null | head -20; git status --short | head -40
Exit: 0
Stages: 0 0
Output:
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/land/pr.md
     M scripts/closing.py
     M scripts/metrics.py
     M scripts/retro.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M tests/fake_gh.py
     M tests/test_archive.py
     M tests/test_land.py
     M tests/test_land_pr.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_pull_request.py
     M tests/test_retro.py
     M tests/test_sdlc.py
     M tests/test_train_lifecycle.py
    ?? .sdlc/work/

### Call 184

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 708 2>&1 | tail -3; echo "exit $?"
Exit: 0
Output:
    708-pr-landing-remote-check-is-the-gate: this code already passed an earlier check (2026-12-30T09:24:04Z), which the round's snapshot takes as its gate; nothing ran
    exit 0

### Call 185

Command:
    awk '/^## Verification/,0' .sdlc/work/708-pr-landing-remote-check-is-the-gate/spec.md | head -30; grep -c "^<" .sdlc/work/708-pr-landing-remote-check-is-the-gate/plan.md
Exit: 0
Output:
      plugin validate --strict` runs saying they passed.
    - The new tests by file:
      - `uv run --group dev pytest tests/test_land_pr.py tests/test_train.py tests/test_train_lifecycle.py tests/test_pull_request.py tests/test_archive.py tests/test_land.py tests/test_metrics.py tests/test_retro.py tests/test_sdlc.py -q -n au
        passes.
      - `uv run --group dev pytest -q -m portable` passes, and includes the `proposal_of()` and
        `required_checks()` parse tests.
    - `sdlc.py drift` prints nothing to do in this checkout after `sdlc.py record`.
    - `factory.py accept` passes the change's `checks.md` section *docs name the pull-request gate*.
    - **The person's:**
      - One real landing through a pull request on a repo whose ruleset requires the named checks,
        with `pr_checks` and `pr_rest` set on its base branch. It spends Actions minutes, so it is
        never a requirement's check. Healthy behaviour:
        1. `sdlc.py pr-check` shows `required checks: met`.
        2. The landing question says each change is gated by its pull request's checks.
        3. The tip's record shows a `Scope: pr_rest` attempt and no `check` run.
        4. The change waits at `wait` until GitHub merges it, and lands with `gate=pr`.
      - A deliberately red check on a scratch change shows the change back at `live`, a patch round
        opened, and the same pull request updated once the round is done.

    4

## Run 2

Session: b8ae67c5-94d0-498a-adbc-5d84a328d1e3
Task: fix

### Call 1

Command:
    grep -n "pr-check" .sdlc/work/708-pr-landing-remote-check-is-the-gate/checks.md
Exit: 0
Output:
    24:grep -qzE "pr-check's[[:space:]]+\`required[[:space:]]+checks\`" docs/REFERENCE.md

### Call 2

Command:
    grep -qzE 'pr-check.s[[:space:]]+.required[[:space:]]+checks.' docs/REFERENCE.md; echo "now $?"; git show $(git merge-base HEAD main):docs/REFERENCE.md | grep -qzE 'pr-check.s[[:space:]]+.required[[:space:]]+checks.'; echo "base $?"; uv run --quiet --script scripts/sdlc.py accept 708 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d.get('passed'), d.get('warnings'))"; uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py --help 2>&1 | grep -io "read-only[^ ]*\|checks-clear[^ ]*\|precheck" | sort -u
Exit: 0
Output:
    now 0
    base 1
    True []
    precheck
    read-only
    read-only;

### Call 3

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, re
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("factory", "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
    text = Path(".sdlc/work/708-pr-landing-remote-check-is-the-gate/checks.md").read_text()
    block = re.search(r"```sh\n(.*?)```", text, re.S).group(1)
    import inspect
    print(inspect.signature(f.landing.read_only_command))
    for line in block.splitlines():
        print(repr(f.landing.read_only_command(line))[:120], line[:50])
    EOF
Exit: 1
Output:
    (text: 'str', checkout: 'Path') -> 'str | None'
    Traceback (most recent call last):
      File "<stdin>", line 10, in <module>
    TypeError: read_only_command() missing 1 required positional argument: 'checkout'

### Call 4

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, re
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("factory", "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
    text = Path(".sdlc/work/708-pr-landing-remote-check-is-the-gate/checks.md").read_text()
    block = re.search(r"```sh\n(.*?)```", text, re.S).group(1)
    print("whole:", f.landing.read_only_command(block, Path.cwd()))
    EOF
Exit: 0
Output:
    whole: an empty command between separators

### Call 5

Command:
    grep -n "read_only_command(" plugins/factory/scripts/*.py | head; uv run --group dev python - <<'EOF'
    import importlib.util, re
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("factory", "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
    text = Path(".sdlc/work/708-pr-landing-remote-check-is-the-gate/checks.md").read_text()
    block = re.search(r"```sh\n(.*?)```", text, re.S).group(1)
    print("stripped:", f.landing.read_only_command(block.strip(), Path.cwd()))
    for line in block.strip().splitlines(): print(f.landing.read_only_command(line, Path.cwd()), "|", line[:40])
    EOF
Exit: 0
Output:
    plugins/factory/scripts/factory.py:5735:        if why := landing.read_only_command(command, root):
    plugins/factory/scripts/factory.py:11117:    checks' read-only list (`landing.read_only_command()`), or `sed -n` printing lines by number
    plugins/factory/scripts/factory.py:11154:            elif landing.read_only_command(shlex.join(words), here):
    plugins/factory/scripts/landing.py:40:`read_only_command()` passes and the approver judged harmless, never the approver alone) and
    plugins/factory/scripts/landing.py:2557:def read_only_command(text: str, checkout: Path) -> str | None:
    plugins/factory/scripts/landing.py:2689:    `read_only_command()` (`off_list` names those that don't, which stops it before any agent),
    plugins/factory/scripts/landing.py:2716:        if why := read_only_command(c["command"], tree):
    stripped: None
    None | grep -qF 'rest-pr' docs/REFERENCE.md
    None | grep -qF '["check"]' docs/REFERENCE.md
    None | grep -qzE 'Scope:[[:space:]]+pr_rest' do
    None | grep -qzE 'checks[[:space:]]+as[[:space:
    None | grep -qzE 'pr-check.s[[:space:]]+.requir
    None | grep -qzE 'match[[:space:]]+by[[:space:]
    None | grep -qzE 'a[[:space:]]+direct[[:space:]
    None | grep -qzE 'writes[[:space:]]+neither[[:s
    None | grep -qzE '\[git\][[:space:]]+pr_checks'
    None | grep -qF 'gate=pr' plugins/factory/READM
    None | grep -qzE '\[git\][[:space:]]+pr_checks'
    None | grep -qF 'pr_gate' plugins/factory/skill

### Call 6

Command:
    sed -n 5719,5726p plugins/factory/scripts/factory.py; uv run --group dev python - <<'EOF'
    import importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("factory", "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
    import re
    src = Path("plugins/factory/scripts/factory.py").read_text()
    name = re.search(r"\ndef (\w+)\([^)]*\)[^:]*:\n    \"\"\"Each of change `folder`'s acceptance checks `landing.read_only_command\(\)` refuses", src).group(1)
    print(name, getattr(f, name)(Path.cwd(), Path(".sdlc/work/708-pr-landing-remote-check-is-the-gate").resolve()))
    EOF
Exit: 0
Output:
    def off_list_checks(root: Path, folder: Path) -> list[dict] | None:
        """Each of change `folder`'s acceptance checks `landing.read_only_command()` refuses, as the
        precheck judges it, read through `sdlc.py checks` as `check_warnings()` reads them, with
        `name`, `command` and the list's `why`, but one naming `"$SDLC_BASE"` (`NAMES_BASE_RE`).
        [] with no `checks.md`; None when the call fails, which is never a refusal."""
        if not (folder / "checks.md").is_file():
            return []
    off_list_checks []

