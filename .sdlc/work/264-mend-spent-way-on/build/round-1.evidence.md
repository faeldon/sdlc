# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 471e8712-cf96-42a6-935e-284cc1028df2
Task: build

### Call 1

Command:
    ls .sdlc/work/264-mend-spent-way-on && cat .sdlc/work/264-mend-spent-way-on/intent.md .sdlc/work/264-mend-spent-way-on/spec.md && cat .sdlc/work/264-mend-spent-way-on/plan.md; git status --short; git log --oneline -3
Exit: 0
Output:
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
    ?? .sdlc/work/264-mend-spent-way-on/
    3a0763a File 2026-12-04-59, 2026-12-04-60
    485df65 Close 268-train-retries-index-lock
    15be73a A landing train waits out git's lock instead of calling it a refusal

### Call 2

Command:
    ls plugins/factory/scripts plugins/factory/scripts/* | head -50; wc -l plugins/factory/scripts/*.py scripts/factory_records.py; ls .sdlc/work/264-mend-spent-way-on/runs; grep -n "rerun\|WAYS\|STOPPED_RE\|def mended\|def loop_state\|mendable\|def stop_text\|def verdicts\|def cmd_verdicts" plugins/factory/scripts/*.py | head -120
Exit: 0
Output:
    plugins/factory/scripts/landing.py:1534:            plain = "its commit failed: the landing's output gives git's words; rerun it once fixed"
    plugins/factory/scripts/landing.py:1537:        # Shipped, but its commit never made: ship again (a rerun is harmless) and commit what
    plugins/factory/scripts/landing.py:1554:            plain = "its commit failed: the landing's output gives git's words; rerun it once fixed"
    plugins/factory/scripts/landing.py:1570:    status`, so a rerun after a failed commit finds the build's files already staged."""
    plugins/factory/scripts/landing.py:1819:    # The landing's review rounds join carry's record before it is amended in, every rerun
    plugins/factory/scripts/landing.py:1847:        merged = _is_ancestor(root, head, tip)  # a close that stopped after its merge, rerun
    plugins/factory/scripts/landing.py:1969:    # never rewritten, so a rerun after the builder ran doesn't count its files as strays.
    plugins/factory/scripts/landing.py:2576:        "it isn't bisected; read it, then rerun /sdlc-factory:land"
    plugins/factory/scripts/landing.py:2583:            "again, then rerun /sdlc-factory:land")  # fmt: skip
    plugins/factory/scripts/landing.py:2795:RERUN = "rerun /sdlc-factory:land"
    plugins/factory/scripts/landing.py:3232:                f"then rerun /sdlc-factory:land {num}"
    plugins/factory/scripts/landing.py:3384:    change, a reply without a verdict, or a mendable problem beside one of those or after its one
    plugins/factory/scripts/landing.py:3413:    mendable: dict[str, list[str]] = {}
    plugins/factory/scripts/landing.py:3424:                mendable.setdefault(role, []).append(problem)
    plugins/factory/scripts/landing.py:3434:            mendable.setdefault(role, []).extend(found)
    plugins/factory/scripts/landing.py:3441:        mendable["arbiter"] = wrong
    plugins/factory/scripts/landing.py:3443:    for role in land_mended(folder, n) & set(mendable):
    plugins/factory/scripts/landing.py:3444:        del mendable[role]
    plugins/factory/scripts/landing.py:3445:    every = {p for found in mendable.values() for p in found}
    plugins/factory/scripts/landing.py:3475:        out["next"], out["mend"] = "mend", [role for role, found in mendable.items() if found]

### Call 3

Command:
    grep -n "def \|^[A-Z_]* = " plugins/factory/scripts/run_state.py | head -80
Exit: 0
Output:
    40:def _untouched(root: Path, change: str, changed: list[str]) -> bool:
    48:def settled(rounds: list[dict], before: int) -> list[str]:
    64:def decision_preamble(folder: Path) -> bool:
    70:def uncarried_text(ident: str, why: str) -> str:
    75:def uncarried(
    109:def unreasoned(folder: Path, ledger: list[dict], decision: str | None) -> list[str]:
    124:def loop_state(
    313:def _moves(folder: Path, ledger: list[dict]) -> tuple[dict | None, list[str]]:
    334:def park_problem(park: dict) -> str:
    342:def _park_state(
    367:def early_stop(folder: Path, rounds: list[dict], first: int) -> tuple[list[str], list[str]]:
    394:def cheap_nits(r: dict) -> list[tuple[str, str]]:
    405:def read_gate(folder: Path, n: int) -> dict | None:
    411:def _gate_state(root: Path, folder: Path, built: int) -> tuple[dict | None, str | None]:

### Call 4

Command:
    sed -n 1,40p plugins/factory/scripts/run_state.py && sed -n 120,312p plugins/factory/scripts/run_state.py
Exit: 0
Output:
        elif changes and last["verified"] is None:
            out["next"], out["round"] = "arbitrate", last["round"]
        elif kept and not stuck and not untestable and last["round"] - first + 1 < run["rounds"]:
            out["next"], out["round"] = "rework", last["round"]
        else:
            out["next"], out["round"], out["exhausted"] = "approve", last["round"], exhausted
        # The round's reading as an answer's round, at a review alone (257).
        out["answered"] = run["answered"].get(out["round"]) if out["next"] == "review" else None
        # The cheap nits a rework is handed, the round's own (`cheap_nits()`), and the ones the round
        # after it reviews: none when it starts a restarted or upgraded run, which starts fresh.
        out["handed"] = []
        rnd = out["round"]
        prev = next((r for r in rounds if r["round"] == (rnd or 0) - 1), None)
        fresh = {(restart or {}).get("round"), (upgrade or {}).get("round")}
        if out["next"] == "rework":
            out["handed"] = [{"role": a, "text": b} for a, b in cheap_nits(last)]
        elif out["next"] == "review" and prev and prev["complete"] and rnd not in fresh:
            kept_before = (prev["verified"] or {}).get("kept")
            out["handed"] = [{"role": a, "text": b} for a, b in cheap_nits(prev)] if kept_before else []
        return out, None

### Call 5

Command:
    sed -n 5560,5700p plugins/factory/scripts/factory.py && sed -n 5960,6000p plugins/factory/scripts/factory.py && sed -n 6205,6235p plugins/factory/scripts/factory.py
Exit: 0
Output:
        round (`rnd`) or landing round (`land`); else the task's own (`TASK_PURPOSE`), or, for
        `ROUND_PURPOSE`'s tasks, `build` in the run's `first` round (a restart's or an upgrade's) and
        `rework` after it. A row with no `task`, from before purposes, never matches. A run whose
        `claude` reported no figures writes no row (`cmd_agent()`), so the next try of the same task
        in the same round is never a `rerun` of it (nit -36)."""
        if task in RERUNNABLE:
            key, value = ("land", land) if task in LAND_TASKS else ("round", rnd)
            if any(
                r.get("task") == task and r.get("role") == role and r.get(key) == value for r in earlier
            ):
                return "rerun"
        if task in ROUND_PURPOSE:
            return "rework" if rnd is not None and rnd > first else "build"
        return TASK_PURPOSE[task]


    def cost_rows(folder: Path) -> list[dict]:
        """The rows of the change's `runs/costs.jsonl` so far, each a dict; a line that isn't one is
        skipped, as `run_cost()` skips it."""
        path = folder / COSTS

### Call 6

Command:
    grep -n "def cmd_agent\|def _task\b\|def _task(\|def _record_mend\|def _unrecord_mend\|def _prompt_file\|PROMPT_PARTS\|LAND_TASKS =\|ROUND_PURPOSE =\|MENDED =\|def autopilot_running\|EVIDENCE_ROLES =" plugins/factory/scripts/factory.py
Exit: 0
Output:
    2107:EVIDENCE_ROLES = ("builder", "resolver", *RUNS_THE_CHANGE)
    3581:def _record_mend(folder: Path, rnd: int, role: str) -> str | None:
    3601:def _unrecord_mend(folder: Path, before: str | None) -> None:
    4642:def autopilot_running(root: Path) -> bool:
    5703:ROUND_PURPOSE = ("build", "review", "arbitrate", "decided")
    5708:LAND_TASKS = (
    5719:MENDED = Path("runs") / "mended"
    5732:PROMPT_PARTS: dict[str, dict[str, frozenset[str]]] = {
    5786:def _prompt_file(name: str) -> dict[str, str] | str:
    5790:    (`PROMPT_PARTS`). Read on every call, never cached, from the plugin alone (`PROMPTS_DIR`);
    5793:    declared = PROMPT_PARTS[name]
    5847:    if values.keys() != PROMPT_PARTS[name][key]:
    6311:def _task(
    6806:def cmd_agent(

### Call 7

Command:
    sed -n 5700,5870p plugins/factory/scripts/factory.py; ls plugins/factory/prompts 2>/dev/null || find plugins/factory -name "*.md" -path "*prompt*"
Exit: 0
Output:
    SPEC_DRAFT = Path("runs") / "spec-draft.md"
    SPEC_QUESTIONS = Path("runs") / "spec-questions.md"
    # A fence's opening or closing line, as CommonMark reads one: its character and its length.
    approve.md
    arbitrate.md
    autopilot.md
    build.md
    common.md
    decided.md
    fix.md
    land-arbitrate.md
    land-checks.md
    land-fix.md
    land-review.md
    mend.md
    resolve.md
    review.md
    rework.md
    spec.md
    train-resolve.md

### Call 8

Command:
    sed -n 6311,6560p plugins/factory/scripts/factory.py
Exit: 0
Output:
            carried = [p[len(UNCARRIED) + 2 :] for p in state["problems"] if p.startswith(UNCARRIED)]
            if carried:
                told = prompt_part("mend", "confirm", problems="; ".join(carried))
                return told, folder / "decision.md", False
            if NO_REASON in state["problems"]:
                return prompt_part("mend", "reason"), folder / "decision.md", False
            return prompt_part("mend", "decision"), folder / "decision.md", False
        if role == "arbiter":
            where = f"reviews/round-{reviewed}/{VERIFIED}"
            found = [p for p in state["problems"] if p.startswith(where)]
            return (
                prompt_part("mend", "arbitrate", problems="; ".join(found)),
                folder / "reviews" / f"round-{reviewed}" / VERIFIED,
                False,
            )
        if verdict_mend(folder, state, role):
            return (
                prompt_part("mend", "verdict"),
                folder / "reviews" / f"round-{reviewed}" / f"{role}.md",
                False,

### Call 9

Command:
    cat plugins/factory/prompts/mend.md plugins/factory/prompts/build.md
Exit: 0
Output:
    ## first

    Build it: plan.md first (Tier 2), then the code, test first.

    ## restart

    The approver escalated this change after round ${before}, and the person sent it back for another build: read ${rel}/${archive} and build round ${round} to answer it, plan.md first where the approach changes, then the code, test first.

    ## restart-words

    The person adds: ${words}

    ## upgraded

    ${decision} is decided in decisions.md: ${answer}. So this change is now Tier 2, upgraded before round ${round}, and ${rel}/spec.md is its approved spec. Rewrite ${rel}/plan.md against it first, keeping what still holds of your plan so far,

    ## autopilot

    This run is autopilot's, while the person is away: no one reads it before it lands. If the change can only be built by breaking a contract, a hard rule or a guard (in ${policy}, AGENTS.md or the invariant tests), say so on its own line, `-

### Call 10

Command:
    sed -n 6560,6600p plugins/factory/scripts/factory.py && sed -n 6806,7180p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # `/sdlc-factory:land` lands a batch of ready changes as a train: each one shipped and committed,
    # stacked on the one before it, gated once at the tip, and closed, by `sdlc.py`'s own `ship` and
    # `close`, never a copy of them (the train's own rebase stacks; `base` is `fresh`'s, before a run).
    # The two plugins always release as one version, so the `sdlc.py` this runs is the one of
    # its own version, beside it: the clone's, read in place, or the marketplace cache's. It is run,
    # never imported, and only for landing. The batch's one gate passes itself when no change in it
    # carries a risk signal (`land-check`), recorded on each change's commit as `Sdlc-Landed: by=auto`.

    FACTORY_ROOT = Path(__file__).resolve().parents[1]
    # Where every agent's prompt is read from (`_prompt_file()`): the plugin's own, never a host's.
    PROMPTS_DIR = FACTORY_ROOT / "prompts"
    # This script, as the builder and the resolver are told to run its `check` (`check_line()`), and
    # as the train runs each step (`landing.py`'s `_run_one()`).
    FACTORY_SCRIPT = Path(__file__).resolve()
    SDLC_TIMEOUT = 3600
    # The environment a landing step runs `sdlc.py` in: without a flag that would stop close handing
    # itself to the main checkout's script, or ship to the change's own, and without this session's
    # virtualenv, so `uv` builds the script's own.
    UNSET_FOR_SDLC = ("SDLC_CLOSE_RAN", "SDLC_OWN_SCRIPT", "VIRTUAL_ENV")
    # What the approver proposes as the change's release impact, read by land.

### Call 11

Command:
    grep -n "def land_mended\|def land_verdict\|def _train_step\|def _run_plan\|def land_round\|land-mend\|\"mend\"" plugins/factory/scripts/landing.py | head -40; sed -n 3370,3493p plugins/factory/scripts/landing.py
Exit: 0
Output:
        if problems and set(problems) <= every:
            out["next"], out["mend"] = "mend", [role for role, found in mendable.items() if found]
        elif problems:
            out["next"] = "stop"
        elif gate and gate["current"] is None:
            out["next"] = "gate"
        elif accept is None:
            out["next"] = "accept"
        elif missing:
            out["next"] = "review"
        elif asks and verified is None:
            out["next"] = "arbitrate"
        elif verified and verified["kept"]:
            out["next"], out["problems"] = (
                "stop",
                [f"the landing review kept {len(verified['kept'])} change(s): ship it by hand"],
            )
        else:
            out["next"] = "pass"
        return out

### Call 12

Command:
    sed -n 175,200p plugins/factory/scripts/landing.py; sed -n 2740,3000p plugins/factory/scripts/landing.py
Exit: 0
Output:
        out = {**summary, "undos": undos}
        if stopped is None:
            return factory.emit({**out, "done": True})
        record = stopped.pop("record", False)
        tree = Path(reading["worktree"]) if reading.get("worktree") else None
        if record and stopped.get("change") and tree is not None:
            folder = tree / factory.work_rel(tree) / stopped["change"]
            if folder.is_dir():
                factory._record_land(tree, folder, "stop", [stopped["reason"], stopped["way_on"]])
        print(f"train: stopped at {stopped['next']}: {stopped['reason']}", file=sys.stderr, flush=True)
        return factory.emit({**out, "stopped": stopped}, 1)


    def _met_lock(result: dict) -> bool:
        """Whether a step's command failed on git's lock (`GIT_LOCK_RE`), in its refusals, its
        problem or its stderr: a red gate or a failed check is never one, as the loop reads them."""
        out = result["out"] or {}
        words = [out.get("problem") or "", *(out.get("refusals") or [])]
        if result["code"] and result["argv"][0] not in ("gate", "accept"):
            words.append(result["said"])  # never a gate's or a check's: a host's output says anything

### Call 13

Command:
    grep -n "land_verdict(\|\"next\"\] == \"mend\"\|def done(\|def _train_step\|def train_step" plugins/factory/scripts/landing.py
Exit: 0
Output:
    265:    `land_verdict()` for the round its marker names (`runs/land-resolved`'s first line) says
    293:        if not n or land_verdict(root, folder, cfg, n, settled=True)["next"] != "pass":
    1200:        # Removed since the yes: nothing runs (`land_verdict()` reads no file as a PASS), and
    1960:    if n and not untouched and land_verdict(root, folder, cfg, n)["next"] != "pass":
    2347:    def done(step: str, name: str | None = None, **more) -> int:
    2419:    write_train(main, state)  # the gates read, for `_land_gate_state()` under `land_verdict()`
    2435:        verdict = land_verdict(tree, folder, cfg, n)
    3395:    out = land_verdict(root, folder, cfg, n)
    3401:def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:

### Call 14

Command:
    sed -n 2335,2480p plugins/factory/scripts/landing.py; sed -n 255,300p plugins/factory/scripts/landing.py; sed -n 1950,1970p plugins/factory/scripts/landing.py
Exit: 0
Output:
        entries = _status_entries(root)
        if entries is None:
            return factory.emit({**out, "refusals": ["git status couldn't be read"]}, 1)
        cfg, _ = factory.load_config(root)
        # A round a stack opened, which no reviewer has answered yet, takes the fix itself, so its
        # review reads it at the run's depth (154); one answered takes it only once it has passed.
        # A round counted, its folder gone by now, is one no reviewer has answered (nit -80).
        answered = n and (d := folder / "reviews" / f"land-{n}").is_dir() and any(d.iterdir())
        untouched = n and factory.land_ask(folder, n) is None and not answered
        if n and not untouched and land_verdict(root, folder, cfg, n)["next"] != "pass":
            why = f"landing round {n} hasn't passed: a fix is asked only after it does"
            return factory.emit({**out, "refusals": [why]}, 1)
        k = n if untouched else n + 1
        (folder / "reviews" / f"land-{k}").mkdir(parents=True, exist_ok=True)
        path = factory.land_ask_path(folder, k)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(words + "\n", encoding="utf-8", newline="\n")
        # What was untracked before the builder ran, so `--commit` tells its new files from strays;
        # never rewritten, so a rerun after the builder ran doesn't count its files as strays.
        if not (listed := _fix_untracked_path(folder, k)).is_file():

### Call 15

Command:
    grep -n '"rerun"' tests/test_factory_agent.py tests/test_factory_decisions.py tests/test_factory_loop.py tests/test_factory_park.py tests/test_land.py tests/test_train.py tests/test_sdlc.py tests/test_board.py tests/test_modules.py | head -50; grep -n "TRAIN_STEPS" -r tests plugins/factory/scripts | head
Exit: 0
Output:
    tests/test_board.py:387:    _write(folder / factory.STOPPED, factory.stop_text(name, "rerun", STOP_PROBLEMS))
    tests/test_board.py:397:    assert card["stopped"]["way"] == "rerun"
    tests/test_board.py:399:    assert card["next"] == factory.WAYS["rerun"].format(id="013")
    tests/test_board.py:456:    assert track("build", {"way": "rerun"}) is None
    tests/test_board.py:457:    assert track("test", {"way": "rerun"}) is None
    tests/test_board.py:458:    _write(folder / factory.STOPPED, factory.stop_text(folder.name, "rerun", ["it broke"]))
    tests/test_board.py:896:    _write(stopped / factory.STOPPED, factory.stop_text("017-draft-stop", "rerun", ["it broke"]))
    tests/test_board.py:1246:    _write(stopped / factory.STOPPED, factory.stop_text("024", "rerun", STOP_PROBLEMS))
    tests/test_board.py:3556:    _mending_run(repo, "rerun", 60)
    tests/test_sdlc.py:2905:        ("rerun", "stopped: fix its cause and rerun"),
    tests/test_sdlc.py:2914:        assert sdlc.needs_of(_rec(stage=stage, stopped={"way": "rerun"})) == [], stage
    tests/test_sdlc.py:2950:    used_up = under_way | {"stopped": {"way": "rerun", "next": "x"}}
    tests/test_sdlc.py:2961:    for way in ("rerun", "mend", "ship", "parked"):
    tests/test_sdlc.py:2970:    rec = _rec(stopped={"way": "rerun"}, pending=_d("D3", "D1"), assumed=_d("D2"))
    tests/test_train.py:1504:    """147 R15: `TRAIN_STEPS` lists every `next` `_train_reading()` can emit (its own `done()`
    tests/test_train.py:1519:    assert emitted <= set(factory.landing.TRAIN_STEPS), emitted - set(factory.landing.TRAIN_STEPS)
    tests/test_train.py:1520:    assert set(factory.landing.TRAIN_STEPS) <= DRIVER_STEPS
    tests/test_train.py:1522:    assert covered == set(factory.landing.TRAIN_STEPS), covered ^ set(factory.landing.TRAIN_STEPS)
    tests/test_modules.py:101:    "TRAIN_STEPS",
    plugins/factory/scripts/landing.py:2754:TRAIN_STEPS = (

### Call 16

Command:
    sed -n 480,700p tests/test_factory_agent.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_a_mend_records_its_step_before_its_session_runs(tmp_path, capsys, monkeypatch):
        """233: `agent --task mend` writes `runs/step.md` as `STEP: mend`, its round, role and start,
        before the session runs, the last reading's limit and reviewers kept; a mend refused writes
        nothing. `runs/stopped.md` stays `verdicts --record`'s."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _report(root, 1, "Built it. The gate passed.\n")
        (folder / "runs").mkdir()
        (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
        last = {"next": "stop", "round": None, "limit": 3, "reviewers": ["code", "test"]}
        text = factory.step_text(last, "2020-01-01T00:00:00Z")
        (folder / factory.STEP).write_text(text, encoding="utf-8")
        seen = []

        def session(argv, cwd):
            seen.append(factory.read_step((folder / factory.STEP).read_text(encoding="utf-8")))
            return 0, ["Built again."], None, None

### Call 17

Command:
    grep -n "def build_question\|def build_preview\|def cmd_start\|park_expired\|\"expired\"" plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    1413:def build_question(start: dict, check: str | None, sensitive: list[str]) -> str:
    1482:def build_preview(start: dict, check: str | None, spec: str | None = None) -> str:
    1538:def cmd_start(root: Path, ident: str, purpose: str) -> int:
    5043:    park["expired"] = now >= _stamp_time(park["deadline"])
    5285:        if park["vouched"] and not park["expired"]:

### Call 18

Command:
    sed -n 1405,1720p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def _disagrees(path: Path, regex: re.Pattern) -> bool:
        if not path.is_file():
            return False
        lines = path.read_text(encoding="utf-8").splitlines()
        return any(map(regex.match, lines)) and opening(lines, regex) is None


    def asked_changes(reviews: dict) -> list[tuple[str, str, str]]:
        """The changes a round's `CHANGES` verdicts ask for, as `(id, role, text)`: each `(role,
        text)` once, numbered `C1`… in `REVIEWERS` order (any other role after, by name), then each
        file's line order. The arbitrate prompt and `read_verified()` both number from here, so an id
        means the same change to the arbiter and to the script."""
        roles = [r for r in REVIEWERS if r in reviews] + sorted(set(reviews) - set(REVIEWERS))
        asked = dict.fromkeys(
            (role, c)
            for role in roles
            if reviews[role]["verdict"] == "CHANGES"
            for c in reviews[role]["changes"]

### Call 19

Command:
    grep -n "^STARTS" -A6 plugins/factory/scripts/factory.py; ls plugins/factory/skills/build; wc -l plugins/factory/skills/build/*.md plugins/factory/skills/land/*.md
Exit: 0
Output:
    269:STARTS = {
    270-    "spec": {(2, "plan")},
    271-    "build": {(2, "plan"), (2, "design"), (2, "build"), (1, "plan"), (1, "build")},
    272-}
    273-# First lines the loop reads, and each required change a reviewer lists below its verdict.
    274-VERDICT_RE = re.compile(r"^VERDICT: (PASS|CHANGES)\s*$")
    275-# The land-fix builder's answer, any `FIX:` line, so two that disagree are no answer; only
    SKILL.md
         684 plugins/factory/skills/build/SKILL.md
         345 plugins/factory/skills/land/SKILL.md
        1029 total

### Call 20

Command:
    sed -n 1,40p plugins/factory/skills/build/SKILL.md; grep -n "park\|rerun\|## \|mend" plugins/factory/skills/build/SKILL.md | head -120
Exit: 0
Output:
    488:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py park <NNN> --wait
    491:     It returns at the retry, at the deadline, or as soon as the park is gone, writing nothing.
    492:     Past the deadline, `verdicts` names a `stop` whose `way` is `parked`.
    508:     recommendation first and marked as such, and who raised it in which round. Record each answer
    536:     `## Verification`. It commits nothing, and a rerun finds nothing left to move. Then the
    547:     and a rerun finishes one cut short. A refusal is a stop for the change, reported. It happens
    595:     reconsidered; only an ESCALATE with a `## Reconsider the approach` section passes the next
    610:     `way` is `mend` is the one kind this run can mend itself,** once for each role its `mend`
    611:     names: a missing `## Evidence`, or a cited command the session never ran, ran with no exit
    621:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task mend --role <a role in mend>
    625:     A second reply that still needs a mend is a stop like any other: `agent` records each mend
    626:     in `runs/mended`, `verdicts` then names that stop `rerun`, and a second mend is refused.
    628:     **A stop whose `way` is `parked`** is a park past its deadline: report it, naming the
    629:     resource and its holder, and leave it. The person frees the resource and reruns
    630:     `/sdlc-factory:build NNN`, which clears the expired park after its yes.
    633:     (`way`: `ship` after a commit, `mend` for evidence the script can't accept or an answer not
    634:     in its shape, `parked` for a park past its deadline, `rerun` otherwise) with its
    637:     cause gone removes it, when the person reruns `/sdlc-factory:build NNN`.
    644:## Step 4 — Report it ready to land
    678:## Out of scope

### Call 21

Command:
    sed -n 120,170p plugins/factory/skills/build/SKILL.md; sed -n 319,440p plugins/factory/skills/build/SKILL.md; sed -n 600,645p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
         A second reply that still needs a mend is a stop like any other: `agent` records each mend
         in `runs/mended`, `verdicts` then names that stop `rerun`, and a second mend is refused.

         **A stop whose `way` is `parked`** is a park past its deadline: report it, naming the
         resource and its holder, and leave it. The person frees the resource and reruns
         `/sdlc-factory:build NNN`, which clears the expired park after its yes.

         The reading that stopped wrote `runs/stopped.md`: its problems word for word, and the way on
         (`way`: `ship` after a commit, `mend` for evidence the script can't accept or an answer not
         in its shape, `parked` for a park past its deadline, `rerun` otherwise) with its
         sentence, which the board and `/sdlc:status` show the person. Name that sentence in your
         report. Never write, edit or delete `runs/stopped.md` yourself: only a reading that finds the
         cause gone removes it, when the person reruns `/sdlc-factory:build NNN`.
    3. **Hand it back.**

       ```bash
       uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> test
       ```

    ## Step 4 — Report it ready to land

### Call 22

Command:
    grep -n "FACTORY_STOP_NEEDS" -A8 scripts/sdlc.py | head -30; grep -n "def mend_running" -A25 scripts/*.py; grep -n "STOPPED_RE" scripts/*.py tests/test_modules.py
Exit: 0
Output:
    scripts/sdlc.py-5805-
    scripts/sdlc.py-5806-
    scripts/sdlc.py-5807-def needs_of(rec: dict) -> list[str]:
    scripts/sdlc.py-5808-    """What a change needs from the person, as short texts, from fields already read: `stage`,
    scripts/sdlc.py-5809-    `id`, `tier`, `problems`, `stopped`, `mending` (`factory_records.mending()`), `parked` and
    scripts/sdlc.py-5810-    `now` (a park and the caller's clock, as stamps), `land_stop`, `decision`, `reconsider`,
    scripts/sdlc.py-5811-    `pending`, `assumed`, `ledger_lines`, `reasons`, `looks`, `gate` (the hand gate's record),
    scripts/sdlc.py-5812-    `spec_filled` and `shipping` (`shipping_of()`). The one place the rules live, so the board and
    scripts/sdlc.py-5813-    `status` can't disagree; it reads nothing itself, the clock included.
    scripts/sdlc.py-5814-    Every problem first, at any stage; then, while a ship by hand is under way (245), nothing
    scripts/sdlc.py-5815-    more but at its question, `answer ship's question`; at `test` or `shipped`, the landing's
    scripts/sdlc.py-5816-    stages, a stopped
    scripts/sdlc.py-5817-    landing (`land_stop`, `factory_records.read_land_stop()`), naming the step it stopped after;
    scripts/sdlc.py-5818-    a closed change nothing more; at `build` a stop (nothing for a `mend` stop being mended within
    scripts/sdlc.py-5819-    the agent's timeout, `mend_running()`, and past it the mend left unanswered), or with none a
    scripts/sdlc.py-5820-    park past its deadline (its supervisor gone before it recorded the stop), then each blocking
    scripts/factory_records.py:116:STOPPED_RE = re.compile(r"^STOPPED: (mend|rerun|ship|parked)\s*$")
    scripts/factory_records.py:222:    way = STOPPED_RE.match(lines[0]) if lines else None
    tests/test_modules.py:490:    "KEPT_RE", "DROPPED_RE", "STOPPED_RE", "NEXT_RE", "PROBLEM_RE", "STEP_RE", "AFTER_RE",
    tests/test_modules.py:533:        "KEPT_RE", "DROPPED_RE", "STOPPED_RE", "NEXT_RE", "PROBLEM_RE", "STEP_RE", "AFTER_RE",

### Call 23

Command:
    grep -n '"mend"\|mend_running\|"rerun"' scripts/board.py scripts/factory_records.py scripts/sdlc.py | head -30; sed -n 3520,3580p tests/test_board.py
Exit: 0
Output:
        card = _cards(repo)["013-draft-escapes"]
        assert card["column"] == "needs-you" and card["progress"] is None
        [need] = card["needs"]
        assert need.startswith("stopped: mending the builder since ") and need.endswith(
            "with no reply: rerun /sdlc-factory:build 013 if no session runs it"
        ), need


    def test_status_lists_a_change_being_mended_under_building(repo, monkeypatch, capsys) -> None:
        """233: `status` reads the mend as the board does: under Building, saying it is mending,
        while the mend runs, and under Needs you once it is left past the agent's timeout."""
        _mending_run(repo, "mend", 60)
        out, _ = _status(repo, monkeypatch, capsys)
        building = "\n".join(_sections(out).get("Building", []))
        assert "013" in building and "mending, " in building, out
        assert "→ the factory is mending the builder: wait for it" in building, building
        assert "013" not in "\n".join(_sections(out).get("Needs you", []))
        _mending_run(repo, "mend", sdlc.factory_records.AGENT_TIMEOUT + 60)
        out, _ = _status(repo, monkeypatch, capsys)
        assert "013" in "\n".join(_sections(out)["Needs you"]), out

### Call 24

Command:
    sed -n 5830,5848p scripts/sdlc.py; grep -n "Resuming" -A40 plugins/factory/skills/land/SKILL.md | head -80; sed -n 1,30p plugins/factory/skills/land/SKILL.md | grep -n "allowed\|Bash\|AskUser"
Exit: 0
Output:
    316-  run is paid.
    317-- anything else: the loop takes it.
    318-
    319-Then `train --run` with `run_in_background`, as above.
    320-
    321-## Step 4 — Report and stop
    322-
    323-Say whether the WAIT approved itself or the person approved it, how many times the tip was gated
    324-and the base branch moved. When `ungated` is set, say that no gate ran and why, in its words. Then each change: landed (its `Close` commit and where it was
    325-archived), ejected (why, in the script's words; whether the loop made it on a gate fault, its
    326-`cause` `gate`, with its undo, or the person resumed past it; and what the person does next:
    327-`/sdlc-factory:land NNN` once fixed, or `/sdlc:ship NNN` from its worktree), put back by a stop,
    328-excluded, or not reached. For a landed change, each acceptance check and its result (and again as stacked), the
    329-cases' score or why they were skipped (run before any stack), each undone item's disposition and
    5:allowed-tools:
    9:  - AskUserQuestion
    10:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)'
    11:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sdlc-path *)'
    12:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py land-check *)'
    13:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train *)'

### Call 25

Command:
    sed -n 1,30p plugins/factory/skills/land/SKILL.md | grep -n "Bash"; grep -n "rerun\|way\b\|WAYS\|stopped.md\|\`mend\`\|\`parked\`" plugins/factory/README.md | head -30; grep -n "def test_" tests/test_factory_docs.py | head -40
Exit: 0
Output:
    68:def test_an_untagged_docs_finding_is_context() -> None:
    73:def test_docs_is_never_chosen_in_a_reviewers_list(tmp_path) -> None:
    86:def test_a_light_run_that_ran_docs_stays_light(tmp_path, capsys) -> None:
    106:def test_with_nothing_set_the_list_is_today_s_context_default(tmp_path) -> None:
    113:def test_a_reviewed_folder_names_every_file_under_it(tmp_path) -> None:
    134:def test_a_change_can_t_take_its_own_docs_out_of_review(tmp_path) -> None:
    146:def test_a_changed_reviewed_doc_calls_it_in(tmp_path) -> None:
    154:def test_a_doc_naming_a_changed_path_calls_it_in(tmp_path) -> None:
    166:def test_a_claude_md_above_a_changed_path_calls_it_in(tmp_path) -> None:
    174:def test_a_run_that_ran_docs_keeps_running_it(tmp_path) -> None:
    200:def test_ship_and_the_factory_join_by_the_same_rule(tmp_path, docs, files, touched, joins) -> None:
    214:def test_a_path_outside_tests_calls_it_in(tmp_path) -> None:
    225:def test_the_round_expects_docs_whatever_the_lists_say(tmp_path, capsys) -> None:
    239:def test_the_full_depth_counts_docs_in_every_round() -> None:
    248:def test_the_prompt_names_the_docs_and_their_stale_lines(tmp_path) -> None:
    271:def test_the_code_reviewer_has_no_context_pass() -> None:
    285:def test_reference_names_every_docs_key() -> None:
    295:def test_the_factory_readme_has_a_row_for_every_reviewer() -> None:
    308:def test_the_build_skill_says_docs_joins_on_its_own() -> None:
    313:def test_agents_md_names_every_core_agent() -> None:

### Call 26

Command:
    sed -n 376,392p plugins/factory/README.md; sed -n 516,526p plugins/factory/README.md; grep -n "^def \|^    def " tests/test_land.py | grep -i "mend\|_land\b\|def _" | head -30
Exit: 0
Output:
    444:def _with_cases(monkeypatch, scope: list[str]) -> None:
    607:def _carried(root: Path) -> tuple[Path, Path]:
    681:def _entry(name: str, **parts) -> dict:
    764:def _stepped(root: Path, slug: str) -> Path:
    1039:def _hook(root: Path, says: str | None) -> None:
    1125:def _ship_calls(monkeypatch) -> list[list[str]]:
    1139:def _flags(args: list[str], flag: str) -> list[str]:
    1346:def _taken_in_forms(tmp_path: Path, read) -> None:
    1433:def _gated(tmp_path: Path) -> Path:
    1443:def _verdict(role: str, verdict: str = "PASS", changes: tuple[str, ...] = ()) -> str:
    1595:def _ledger_rows(tree: Path) -> list[dict]:
    1652:def _forge(path: Path, head: str, build: str) -> None:
    1760:def _a_failed_run(root: Path, name: str = "cases-2026-11-18-1") -> str:
    2260:def _nit(folder: Path, role: str, *nits: str) -> None:
    2408:def _train(root: Path, capsys, trees: list[Path], by: str = "auto") -> None:
    2416:def _stack(root: Path, tree: Path, capsys, by: str = "auto") -> dict:
    2509:def _resolving(tmp_path: Path, capsys, edit: tuple[str, str]) -> tuple[Path, Path]:
    2687:def _landing(tmp_path: Path, capsys, config: str | None = None) -> tuple[Path, Path]:
    2703:def _replies(monkeypatch, reply: str, figures: dict | None = None) -> list[list[str]]:
    2764:def test_a_landing_review_missing_an_exit_is_mended_not_stopped(tmp_path, capsys) -> None:

### Call 27

Command:
    sed -n 2687,2900p tests/test_land.py
Exit: 0
Output:
    def _move(root: Path, n: int) -> None:
        """The base branch moves on, touching nothing a change does: another session's landing."""
        (root / f"elsewhere-{n}.txt").write_text("moved on\n", encoding="utf-8")
        _git(root, "add", f"elsewhere-{n}.txt")
        _git(root, "commit", "-q", "-m", f"main moves on, {n}")


    def _bound(root: Path, moves: int) -> None:
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "factory.toml").write_text(f"[land]\nmoves = {moves}\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", f"land.moves = {moves}")


    def _pass_behaviour(folder: Path, n: int) -> None:
        (folder / "reviews" / f"land-{n}" / "behaviour.md").write_text(
            _verdict("behaviour"), encoding="utf-8"
        )

### Call 28

Command:
    sed -n 6588,6720p plugins/factory/scripts/factory.py
Exit: 0
Output:
            if role == "arbiter":
                gone = [p for p in state["problems"] if p.startswith(f"reviews/land-{n}/{VERIFIED}")]
                told = prompt_part("mend", "arbitrate", problems="; ".join(gone))
                return told, where / VERIFIED, False
            if preamble(where / f"{role}.md"):
                return prompt_part("mend", "verdict"), where / f"{role}.md", False
            planned = _land_task(root, folder, "land-review", role)
            if isinstance(planned, str):
                return planned
            told = evidence_mend(state["problems"], f"reviews/land-{n}/{role}.md")
            return planned[0] + " " + told, planned[1], False
        if task == "land-review":
            if role not in REVIEWERS:
                return f"land-review needs --role, one of {', '.join(REVIEWERS)}"
            resolved = (folder / "runs" / "land-resolved").is_file()
            why = (
                prompt_part("land-review", "resolved", round=n)
                if resolved
                else prompt_part("land-review", "clean")
            )

### Call 29

Command:
    sed -n 3485,3520p plugins/factory/scripts/factory.py; grep -n '"way"\|way ==\|"rerun"' plugins/factory/scripts/autopilot.py | head; grep -rn "mend, rerun\|ship, mend\|mend or rerun\|\`rerun\` otherwise\|names that stop \`rerun\`" --include=*.md --include=*.py . | grep -v "^./.sdlc/work" | head -20
Exit: 0
Output:
        lines += early_lines(stuck, untestable)
        return "\n".join(lines) + "\n"


    def early_lines(stuck: list[str], untestable: list[str]) -> list[str]:
        """The lines a record carries for a run stopped early (`early_stop()`): `- STUCK:` for each
        change its arbiter kept two rounds running, `- UNTESTABLE:` for each requirement its builder
        says no test can show. For the board's card; the loop never reads them back."""
        lines = [f"- STUCK: {' '.join(s.split())}" for s in stuck or ()]
        return lines + [f"- UNTESTABLE: {' '.join(u.split())}" for u in untestable or ()]


    def _utc_now() -> str:
        return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


    def read_step(text: str) -> dict | None:
    747:        "next", "round", "limit", "built", "decision", "way", "problems", "parked")}}  # fmt: skip
    751:    if nxt == "stop" and reading.get("way") == "mend":
    (eval):1: no matches found: --include=*.md

### Call 30

Command:
    grep -rn -e "mend, rerun" -e "ship, mend" -e "mend or rerun" -e "names that stop" -e "rerun. otherwise" --include='*.md' --include='*.py' . | grep -v "^./.sdlc/work" | head -20; sed -n 740,775p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        if nxt in ("stop", "upgrade", "spec", "move"):
            why = {"upgrade": factory.AUTOPILOT_UPGRADES, "move": factory.AUTOPILOT_MOVES,
                   "spec": "an upgraded change's spec is the person's"}.get(nxt)  # fmt: skip
            return {
                **out,
                "hold": why or "verdicts stopped: " + "; ".join(reading.get("problems") or []),
            }
        if nxt == "decide":
            return {**out, **answer_calls(main, name, tree, num, reading.get("pending") or [], True)}
        if nxt == "done":
            return {**out, **finish(main, name, mine, tree, num)}
        if nxt == "review":
            argvs = commands("review", num=num, roles=reading.get("missing"))
            out["results"] += run_all(main, argvs, tree, together=True)
            return out
        if nxt not in AUTOPILOT_STEPS:
            return {**out, "hold": f"the loop can't take the step {nxt!r}"}
        results = []
        for argv in commands(nxt, num=num, round="{round}"):
            if argv[0] == "snapshot":

### Call 31

Command:
    sed -n 1,140p tests/test_factory_agent.py; grep -n "^def _\|^NO_\|^PASSED\|^[A-Z_]* = " tests/test_factory_agent.py
Exit: 0
Output:
        assert any("unknown role 'designer'" in w for w in warnings), "the base's entries are checked"
        assert not (tree / ".sdlc" / "factory.toml").exists(), "the worktree predates it"
        _, out = _run(capsys, factory.cmd_start, tree, "008", "build")
        assert {out["models_at"][d]["builder"] for d in ("light", "full")} == {"fable"}
    181:def _figures(cost: float | None, tokens_in: <redacted> = 10, tokens_out: <redacted> = 5) -> str:
    255:def _stream(monkeypatch, stdout: str, returncode: int = 0) -> None:
    259:def _event(kind: str, text: str | None = None, **fields) -> str:
    417:OPENING_CASES = json.loads(
    532:DISAGREEING = "Both kept changes are in the code.\n\nVERDICT: CHANGES\n\nVERDICT: PASS\n"
    752:FENCED_DRAFT = """\
    784:FENCED_REPLY = "Here is the draft.\n\n" + FENCED_DRAFT + "---\n\n- Resolved: none.\n- Left: none.\n"
    816:WRAPPED_DRAFT = """\
    829:WRAPPED_QUESTIONS = "\nResolved:\n- none.\n\nLeft for you:\n- **Keep drafts?** Recommend 30 days.\n"
    830:NESTED_DRAFT = (
    933:SCAFFOLD = "---\nid: 008\nkind: spec\n---\n\n# 008 — spec\n\n<requirements>\n\n<design>\n"
    936:def _drafted(tmp_path: Path, tier: int = 2, stage: str = "plan") -> Path:
    1212:ANSWERS = (
    1219:def _answering(root: Path, monkeypatch) -> Path:
    1231:def _decide(root: Path, capsys, decision: str) -> dict:
    1292:def _review_prompt(root: Path, capsys, monkeypatch, role: str) -> tuple[int, dict, list]:

### Call 32

Command:
    grep -n "^def \|^[A-Z_]* = " tests/factory_helpers.py; grep -n "def _round\|def _report\|def _review\b\|def _review(\|def _verdicts\|def _change" -A22 tests/factory_helpers.py | head -150
Exit: 0
Output:
    173-    folder.mkdir(parents=True, exist_ok=True)
    174-    (folder / f"round-{n}.md").write_text(text, encoding="utf-8")
    175-
    176-
    177-# ---------------------------------------------------------------- the supervisor
    178-
    179-
    180-def _from_main(tmp_path: Path, stage: str = "design") -> tuple[Path, Path]:
    181-    """A main checkout on `main`, and change 008's own worktree beside it, its folder committed on
    182-    its branch: where the supervisor, a session in the main checkout, finds it."""
    183-    root = _change(tmp_path, stage=stage)
    184-    _git(root, "add", "-A")
    185-    _git(root, "commit", "-q", "-m", "008's folder")
    186-    _git(root, "checkout", "-q", "main")
    187-    tree = tmp_path / "wt-008"
    188-    _git(root, "worktree", "add", "-q", str(tree), NAME)
    189-    return root, tree
    190-
    191-
    192-# ---------------------------------------------------------------- the [ui] table and its reviewers

### Call 33

Command:
    sed -n 325,450p tests/test_factory_loop.py; sed -n 205,235p tests/factory_helpers.py
Exit: 0
Output:
        _git(root, "add", ".sdlc/config.toml")
        _git(root, "commit", "-q", "-m", "gate")
        _git(root, "checkout", "-q", NAME)


    def _gate(root, capsys) -> tuple[int, dict]:
        return _run(capsys, factory.cmd_gate, root, "008")


    def _fixed(root: Path, n: int = 1) -> None:
        """What a fix does to the round's report and snapshot: added to, so the build is a new one."""
        report = root / ".sdlc" / "work" / NAME / "build" / f"round-{n}.md"
        report.write_text(report.read_text(encoding="utf-8") + "\nFixed it.\n", encoding="utf-8")


    # ---------------------------------------------------------------- the step record (088)


    def _step(root: Path) -> Path:
        return root / ".sdlc" / "work" / NAME / factory.STEP

### Call 34

Command:
    sed -n 1150,1200p tests/test_factory_agent.py; tail -30 tests/test_factory_agent.py; grep -n "_gate_config\|_fixed\|_gate\b" tests/factory_helpers.py | head -3
Exit: 0
Output:
    @pytest.mark.portable
    def test_an_answer_added_to_an_unvouched_record_records_nothing(tmp_path, capsys, monkeypatch):
        """257 R2: a record whose ledger line is gone is no record the script wrote: the next answer
        leaves it as it was, so the round reads in full."""
        root = _change(tmp_path)
        folder = _answering(root, monkeypatch)
        _decide(root, capsys, "D1")
        record = folder / "build" / "round-2.answered.md"
        before = record.read_text(encoding="utf-8")
        ledger = factory._slot_dir(root) / factory.RECORDS_LEDGER
        kept = [x for x in ledger.read_text(encoding="utf-8").splitlines() if ".answered.md" not in x]
        ledger.write_text("".join(f"{x}\n" for x in kept), encoding="utf-8")
        assert not factory.vouched(root, folder, record)
        out = _decide(root, capsys, "D2")
        assert out["answered"] is False
        assert record.read_text(encoding="utf-8") == before
    208:def _gate_config(root: Path, command: str, extra: str = "") -> None:
    220:def _gate(root, capsys) -> tuple[int, dict]:
    221:    return _run(capsys, factory.cmd_gate, root, "008")

### Call 35

Command:
    cat >> tests/test_factory_agent.py <<'EOF'


    # ---------------------------------------------------------------- a spent mend's way on (264)


    def _spent(root: Path, case: str) -> tuple[Path, str]:
        """A round-1 run whose reply `case` names won't read, its role's one mend already used: the
        folder and the role."""
        folder = root / ".sdlc" / "work" / NAME
        if case == "builder":
            _report(root, 1, "Built it. The gate passed.\n")
        else:
            _round(root, 1, code="CHANGES" if case == "arbiter" else "PASS")
        reviews = folder / "reviews" / "round-1"
        if case == "behaviour":
            (reviews / "behaviour.md").write_text("VERDICT: PASS\n\nIt ran fine.\n", encoding="utf-8")
        elif case == "code":
            (reviews / "code.md").write_text(DISAGREEING, encoding="utf-8")
        elif case == "approver":
            (folder / "decision.md").write_text(
                "So:\n\nDECISION: ESCALATE\nDECISION: READY\n", encoding="utf-8"
            )
        elif case == "arbiter":
            (reviews / "verified.md").write_text("- **KEPT:** code: C1: code fix 1\n", "utf-8")
        (folder / "runs").mkdir(exist_ok=True)
        with (folder / "runs" / "mended").open("a", encoding="utf-8", newline="\n") as f:
            f.write(f"{case} 1\n")
        return folder, case


    SPENT_CASES = ("builder", "behaviour", "code", "approver", "arbiter")


    @pytest.mark.portable
    @pytest.mark.parametrize("case", SPENT_CASES)
    def test_a_spent_mend_names_reask_not_rerun(tmp_path, capsys, case) -> None:
        """264 R1: a stop whose every problem is a reply problem, its role's mend used and its reask
        left, names `reask` with that role, never `rerun`: a rerun reads the same reply again."""
        folder, role = _spent(_change(tmp_path), case)
        out = _verdicts(folder.parents[2], capsys)
        assert (out["next"], out["way"]) == ("stop", "reask"), out
        assert (out["reask"], out["mend"]) == ([role], []), out


    @pytest.mark.portable
    @pytest.mark.parametrize("case", SPENT_CASES)
    def test_a_spent_reask_names_hand(tmp_path, capsys, case) -> None:
        """264 R3: once the role's reask for the round is used too, the way is `hand`, ship it by hand,
        never `rerun` or `reask`."""
        folder, role = _spent(_change(tmp_path), case)
        with (folder / "runs" / "mended").open("a", encoding="utf-8", newline="\n") as f:
            f.write(f"{role} 1 reask\n")
        out = _verdicts(folder.parents[2], capsys)
        assert (out["next"], out["way"], out["reask"], out["mend"]) == ("stop", "hand", [], []), out


    @pytest.mark.portable
    def test_a_mixed_stop_mends_first_then_reasks(tmp_path, capsys) -> None:
        """264 R2: with one role's mend spent and another's left, the run mends the one left first,
        then asks for the rest afresh."""
        root = _change(tmp_path)
        folder, _ = _spent(root, "code")
        reviews = folder / "reviews" / "round-1"
        (reviews / "behaviour.md").write_text("VERDICT: PASS\n\nIt ran fine.\n", encoding="utf-8")
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"], out["mend"], out["reask"]) == (
            "stop", "mend", ["behaviour"], []
        ), out  # fmt: skip
        with (folder / "runs" / "mended").open("a", encoding="utf-8", newline="\n") as f:
            f.write("behaviour 1\n")
        out = _verdicts(root, capsys)
        assert (out["way"], sorted(out["reask"]), out["mend"]) == (
            "reask", ["behaviour", "code"], []
        ), out  # fmt: skip


    def test_a_spent_mend_beside_another_cause_stays_rerun(tmp_path, capsys) -> None:
        """264 R4: a spent builder mend beside a third red gate is `rerun`: the gate's cause has to be
        fixed whatever the builder says."""
        from factory_helpers import _fixed, _gate, _gate_config

        root = _change(tmp_path)
        _gate_config(root, "exit 3")
        _report(root, 1, "Built it. The gate passed.\n")
        for _ in range(factory.GATE_FIXES):
            _gate(root, capsys)
            _fixed(root)
        _gate(root, capsys)
        folder = root / ".sdlc" / "work" / NAME
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "mended").write_text("builder 1\n", encoding="utf-8")
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"], out["reask"]) == ("stop", "rerun", []), out


    @pytest.mark.portable
    def test_mend_and_reask_lines_are_counted_apart(tmp_path) -> None:
        """264 R7: `mended()` and `land_mended()` skip a reask's line, `reasked()` and
        `land_reasked()` read only those."""
        folder = _change(tmp_path) / ".sdlc" / "work" / NAME
        (folder / "runs").mkdir()
        lines = ["builder 1", "code 2 reask", "behaviour land-1", "arbiter land-1 reask",
                 "verifier 3 reask"]  # fmt: skip
        (folder / "runs" / "mended").write_text("".join(f"{x}\n" for x in lines), encoding="utf-8")
        assert factory.mended(folder) == {("builder", 1)}
        assert factory.reasked(folder) == {("code", 2), ("arbiter", 3)}
        assert factory.landing.land_mended(folder, 1) == {"behaviour"}
        assert factory.landing.land_reasked(folder, 1) == {"arbiter"}
    EOF
    uv run --group dev pytest -q tests/test_factory_agent.py -k "spent or mixed or counted_apart" 2>&1 | tail -15
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_factory_agent.py::test_a_spent_mend_names_reask_not_rerun[builder]
    FAILED tests/test_factory_agent.py::test_a_spent_mend_names_reask_not_rerun[behaviour]
    FAILED tests/test_factory_agent.py::test_a_spent_mend_names_reask_not_rerun[code]
    FAILED tests/test_factory_agent.py::test_a_spent_mend_names_reask_not_rerun[approver]
    FAILED tests/test_factory_agent.py::test_a_spent_mend_names_reask_not_rerun[arbiter]
    FAILED tests/test_factory_agent.py::test_a_spent_reask_names_hand[builder] - ...
    FAILED tests/test_factory_agent.py::test_a_spent_reask_names_hand[behaviour]
    FAILED tests/test_factory_agent.py::test_a_spent_reask_names_hand[code] - Key...
    FAILED tests/test_factory_agent.py::test_a_spent_reask_names_hand[approver]
    FAILED tests/test_factory_agent.py::test_a_spent_reask_names_hand[arbiter] - ...
    FAILED tests/test_factory_agent.py::test_a_mixed_stop_mends_first_then_reasks
    FAILED tests/test_factory_agent.py::test_a_spent_mend_beside_another_cause_stays_rerun
    FAILED tests/test_factory_agent.py::test_mend_and_reask_lines_are_counted_apart
    13 failed, 113 deselected in 26.32s

### Call 36

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "spent or mixed or counted_apart" 2>&1 | grep -E "^E " | sort | uniq -c | head -20
Exit: 0
Output:
       5 E
       5 E         At index 1 diff: 'rerun' != 'reask'
       5 E         Use -v to get more diff
       5 E       assert ('stop', 'rerun') == ('stop', 'reask')
       1 E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [], 'decision': None, 'head': '81e1bae', ...}
       1 E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [{'round': 1, 'kind': 'round', 'reviews': {'code': {'verdict': 'CHANGES', 'c...SS', 'changes': [], 'preexisting': [], 'nits': []}}, 'complete': True, ...}], 'decision':
       1 E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [{'round': 1, 'kind': 'round', 'reviews': {'code': {'verdict': 'PASS', 'chan...SS', 'changes': [], 'preexisting': [], 'nits': []}}, 'complete': True, ...}], 'decision':
       1 E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [{'round': 1, 'kind': 'round', 'reviews': {'code': {'verdict': 'PASS', 'chan...SS', 'changes': [], 'preexisting': [], 'nits': []}}, 'complete': True, ...}], 'decision':
       1 E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [{'round': 1, 'kind': 'round', 'reviews': {'security': {'verdict': 'PASS', '...S', 'changes': [], 'preexisting': [], 'nits': []}}, 'complete': False, ...}], 'decision':
       1 E       AttributeError: module 'factory_under_test' has no attribute 'reasked'. Did you mean: 'reworked'?
       7 E       KeyError: 'reask'

### Call 37

Command:
    sed -i '' 's/^STOPPED_RE = re.compile(r"^STOPPED: (mend|rerun|ship|parked)\\s\*\$")/STOPPED_RE = re.compile(r"^STOPPED: (mend|rerun|ship|parked|reask|hand)\\s*$")/' plugins/factory/scripts/factory.py scripts/factory_records.py && grep -n "^STOPPED_RE" plugins/factory/scripts/factory.py scripts/factory_records.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:5588:STOPPED_RE = re.compile(r"^STOPPED: (mend|rerun|ship|parked|reask|hand)\s*$")
    scripts/factory_records.py:116:STOPPED_RE = re.compile(r"^STOPPED: (mend|rerun|ship|parked|reask|hand)\s*$")
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 38

Command:
    sed -n 3770,3786p plugins/factory/scripts/factory.py
Exit: 0
Output:
        Run `decisions` first: this reads the ledger as it stands, and writes nothing, but with
        `--record`, which only the supervisor passes and only with `--head`: then a stop is written to
        `runs/stopped.md` (`stop_text()`) for the board and status, from this same reading, and any
        other step removes it; and every reading is written to `runs/step.md` (`step_text()`) for the
        board's step track, its `SINCE:` kept while the step and round hold; and a stale park
        (another round's, or one whose gate has run since) is removed. Nothing in the loop reads
        either record back. `now` is the clock a park is read against, the real one by default.

        Beside the step: the run's `depth` (`depth()`), `reworked` (the paths the round to review
        changed since the last, from the snapshots), `settled` (what earlier rounds answered, never
        raised again), and for the arbiter, `repeats` (a change raised again) and `untouched` (one on
        a path the change doesn't touch: pre-existing, never reworked); and `handed`, the cheap nits
        (`cheap_nits()`) a `rework` gives the builder beside its kept changes, or that the `review`
        after it names to the roles that raised them. Nits never make a step: a round with nits and no
        kept change goes to `approve`. At a `review` step, `answered` is the round's reading as a round
        only answers wrote (`answer_round()`): whether its reviewers narrowed, why, the answers, the
        delta and the list it is judged against; null at any other step or with no record.

### Call 39

Command:
    sed -n 3786,3800p plugins/factory/scripts/factory.py
Exit: 0
Output:
        delta and the list it is judged against; null at any other step or with no record.
        """
        if record and not head:
            why = "--record needs --head: without it a stop for HEAD moving would be removed"
            return emit({"refusals": [why]}, 1)
        out, refusal = run_state.loop_state(root, ident, head, now)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        if record:
            folder, _ = find_change(root, ident)
            path = folder / STOPPED
            if out["park_stale"]:
                (folder / PARKED).unlink(missing_ok=True)
            if out["next"] == "stop":
                path.parent.mkdir(parents=True, exist_ok=True)

### Call 40

Command:
    sed -n 3755,3769p plugins/factory/scripts/factory.py
Exit: 0
Output:
          `build` at that round, the builder resumed.
        - `done`: the decision is in.
        - `stop`: a problem, or `HEAD` moved: an agent committed, which none may.

        What has been built and what has been reviewed are compared by round: a builder report newer
        than the last complete review round is always reviewed, whether it came from a rework or from
        an answer the person gave, so no build reaches the approver unreviewed.

        A stop names its `way` on (`WAYS`): `ship` when `HEAD` moved, `mend` when every problem is a
        missing `## Evidence`, verdict lines that disagree in the last round (`preamble()`), the
        arbiter's unread answers in the last round, or decision lines that disagree
        (`decision_preamble()`), with the roles to mend in `mend`, `parked` when the one problem is a
        park past its deadline, `rerun` otherwise. A role is mended
        once a round: one `runs/mended` names for that round no longer counts as mendable.

### Call 41

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "spent or mixed or counted_apart" 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .............                                                            [100%]
    13 passed, 113 deselected in 9.60s

### Call 42

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_agent.py tests/test_factory_decisions.py tests/test_factory_loop.py tests/test_factory_park.py tests/test_land.py tests/test_modules.py 2>&1 | grep -E "FAILED|passed|failed"
Exit: 0
Output:
    Command did not complete within its 120s timeout and was moved to the background (ID: boijgywsf). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-264-mend-spent-way-on/471e8712-c

### Call 43

Command:
    grep -n '^TASKS = \|^TASK_PURPOSE = \|^LAND_TASKS = \|^LAND_TASK_STEP = \|^TASK_PROMPTS = \|"land-mend": ("mend", "land-review"), "mend": ("mend", "review"),\|"mend": {"evidence"' plugins/factory/scripts/factory.py
Exit: 0
Output:
    5639:LAND_TASK_STEP = {
    5700:TASKS = (
    5713:TASK_PURPOSE = {
    5724:LAND_TASKS = (
    5771:        "mend": {"evidence": "problems", "verdict": "", "decision": "", "confirm": "problems",
    5787:TASK_PROMPTS = {
    5788:    "land-mend": ("mend", "land-review"), "mend": ("mend", "review"),

### Call 44

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    reps = [
    ('    "land-arbitrate": "arbitrate", "land-mend": "mend", "land-checks": "recheck",\n}  # fmt: skip',
     '    "land-arbitrate": "arbitrate", "land-mend": "mend", "land-checks": "recheck",\n    "land-reask": "mend",\n}  # fmt: skip'),
    ('''    "resolve", "train-resolve", "land-fix", "land-review", "land-arbitrate", "land-mend",
        "land-checks",
    )  # fmt: skip
    # The role each task runs as''',
    '''    "resolve", "train-resolve", "land-fix", "land-review", "land-arbitrate", "land-mend",
        "land-checks", "reask", "land-reask",
    )  # fmt: skip
    # The role each task runs as'''),
    ('''    "land-review": "land", "land-arbitrate": "land", "land-checks": "land",
    }  # fmt: skip''',
    '''    "land-review": "land", "land-arbitrate": "land", "land-checks": "land",
        "reask": "rerun", "land-reask": "rerun",
    }  # fmt: skip'''),
    ('''LAND_TASKS = (
        "resolve", "train-resolve", "land-fix", "land-review", "land-arbitrate", "land-mend",
        "land-checks",
    )  # fmt: skip''',
    '''LAND_TASKS = (
        "resolve", "train-resolve", "land-fix", "land-review", "land-arbitrate", "land-mend",
        "land-checks", "land-reask",
    )  # fmt: skip'''),
    ('''        "resolve": {"main": "files", "gone": "gone inbox"},''',
    '''        "reask": {"builder": "rel round"},
            "resolve": {"main": "files", "gone": "gone inbox"},'''),
    ('''    "land-mend": ("mend", "land-review"), "mend": ("mend", "review"),''',
    '''    "land-mend": ("mend", "land-review"), "mend": ("mend", "review"),
        "reask": ("reask", "mend", "review", "approve", "arbitrate"),
        "land-reask": ("mend", "land-review", "land-arbitrate"),'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    sed -n 5700,5735p plugins/factory/scripts/factory.py
Exit: 0
Output:
        "land-mend": "mend", "resolve": "land", "train-resolve": "land", "land-fix": "land",
        "land-review": "land", "land-arbitrate": "land", "land-checks": "land",
        "reask": "rerun", "land-reask": "rerun",
    }  # fmt: skip
    # The tasks that are the build in the run's first round and rework after it.
    ROUND_PURPOSE = ("build", "review", "arbitrate", "decided")
    # The landing's tasks: the builder resolving a rebase's conflicts or making a fix the person asked
    # for, the resolver resolving a train's, the review of the change as it now stands on the base
    # branch, and the mend of a landing reply `land-verdicts` names. Never steps of the build's loop,
    # so `verdicts` names none.
    LAND_TASKS = (
        "resolve", "train-resolve", "land-fix", "land-review", "land-arbitrate", "land-mend",
        "land-checks", "land-reask",
    )  # fmt: skip
    # The step `verdicts` must name for a task to run, so no step is taken out of turn.
    TASK_STEP = {"build": "build", "fix": "fix", "review": "review", "arbitrate": "arbitrate",
                 "rework": "rework", "approve": "approve"}  # fmt: skip
    # What the builder resumes on when a task carries on its own session. Never `train-resolve`: the
    # resolver is a session of its own, with every change in the train, not one change's builder.
    RESUMES = ("fix", "rework", "decided", "mend", "resolve", "land-fix")

### Call 45

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    reps = [
    ('''    builder = TASK_ROLE.get(task) == "builder" or (task == "mend" and role == "builder")''',
    '''    builder = TASK_ROLE.get(task) == "builder" or (task in ("mend", REASK) and role == "builder")'''),
    ('''    if task in LAND_TASKS:
            return _land_task(root, folder, task, role)
        if task == "spec" and revise:''',
    '''    if task in LAND_TASKS:
            return _land_task(root, folder, task, role)
        if task == REASK:
            return _reask_prompt(root, folder, state, role, head, rel)
        if task == "spec" and revise:'''),
    ('''def evidence_mend(problems: list[str], where: str) -> str:''',
    '''def _reask_prompt(
        root: Path, folder: Path, state: dict, role: str, head: str, rel: str
    ) -> tuple[str, Path, bool] | str:
        """A reask's prompt (264), for a fresh session of `role`: its own task's prompt for the stop's
        round (the builder's `reask` part, which builds nothing new), then what the script found in
        its last reply, as that role's mend words it; and the file the mend writes, written over. Only
        for a role `verdicts` names in a `reask` stop's `reask`."""
        if state["next"] != "stop" or state.get("way") != REASK or role not in state.get(REASK, []):
            return f"verdicts says {state['next']!r}, not a reask for {role}"
        reviewed = state["rounds"][-1]["round"] if state["rounds"] else 0
        if role == "builder":
            where = f"build/round-{state['built']}.md"
            told = evidence_mend(state["problems"], where)
            own = prompt_part("reask", "builder", rel=rel, round=state["built"])
            return f"{head}{own} {told}", folder / where, False
        if role in ("approver", "arbiter"):
            task = "approve" if role == "approver" else "arbitrate"
            own = _task_prompt(root, folder, {**state, "next": task, "round": reviewed}, task, role, None)
            mend = _task_prompt(root, folder, state, "mend", role, None)
            if isinstance(own, str) or isinstance(mend, str):
                return own if isinstance(own, str) else mend
            return f"{own[0]}\\n\\n{mend[0]}", mend[1], False
        where = f"reviews/round-{reviewed}/{role}.md"
        reply = folder / where
        told = prompt_part("mend", "verdict") if preamble(reply) else evidence_mend(state["problems"], where)
        return f"{head}{prompt_part('review', 'main', round=reviewed)} {told}", reply, False


    def evidence_mend(problems: list[str], where: str) -> str:'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    cat /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-264-mend-spent-way-on/471e8712-cf96-42a6-935e-284cc1028df2/tasks/boijgywsf.output | grep -E "FAILED|passed|failed"
Exit: 0
Output:
    (Bash completed with no output)

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    reps = [
    # refusals
    ('''    if task == "mend" and role is None:
            why = "mend needs --role: one `verdicts` names in `mend`"
            return emit({"refusals": [why]}, 1)
    ''',
    '''    if task == "mend" and role is None:
            why = "mend needs --role: one `verdicts` names in `mend`"
            return emit({"refusals": [why]}, 1)
        # A reask is a paid session the person's yes named (264 R6): never autopilot's, never out of
        # turn, and once a role a round.
        if task in (REASK, "land-reask"):
            named = "verdicts" if task == REASK else "land-verdicts"
            if role is None:
                return emit({"refusals": [f"{task} needs --role: one `{named}` names in `reask`"]}, 1)
            if autopilot_running(root):
                why = f"{task} is the person's paid session, never autopilot's: {BY_AUTOPILOT_REFUSED}"
                return emit({"refusals": [why]}, 1)
        if task == REASK and (role, mend_round(state, role)) in reasked(folder):
            why = f"{role} was asked afresh once in round {mend_round(state, role)}: ship it by hand"
            return emit({"refusals": [why]}, 1)
    '''),
    # never recorded in sessions
    ('''    if not resumed:
            sessions.parent.mkdir(parents=True, exist_ok=True)''',
    '''    # A reask's session is never the role's to resume (264 R5): its next step resumes the one
        # that did the work.
        if not resumed and task not in (REASK, "land-reask"):
            sessions.parent.mkdir(parents=True, exist_ok=True)'''),
    ('''    elif task == "mend":
            step_before = _record_mend(folder, mend_round(state, role), role)''',
    '''    elif task in ("mend", REASK):
            step_before = _record_mend(folder, mend_round(state, role), role)'''),
    ('''    elif task == "mend":
            where = {"round": mend_round(state, role)}''',
    '''    elif task in ("mend", REASK):
            where = {"round": mend_round(state, role)}'''),
    ('''    if problem:
            if task == "mend":
                _unrecord_mend(folder, step_before)''',
    '''    if problem:
            if task in ("mend", REASK):
                _unrecord_mend(folder, step_before)'''),
    ('''    if task in ("mend", "land-mend"):
            rnd = mend_round(state, role) if task == "mend" else f"land-{land_round(folder)}"
            with (folder / MENDED).open("a", encoding="utf-8", newline="\\n") as f:
                f.write(f"{role} {rnd}\\n")''',
    '''    if task in ("mend", "land-mend", REASK, "land-reask"):
            landed = task in LAND_TASKS
            rnd = f"land-{land_round(folder)}" if landed else mend_round(state, role)
            kind = f" {REASK}" if task in (REASK, "land-reask") else ""
            with (folder / MENDED).open("a", encoding="utf-8", newline="\\n") as f:
                f.write(f"{role} {rnd}{kind}\\n")'''),
    ('''    if role in UI_REVIEWERS and task in ("review", "land-review"):
            if not ui_complete(cfg["ui"]):
                return emit({"refusals": ["the base branch's [ui] needs serve, shoot and paths"]}, 1)
            label = f"round-{state['round']}" if task == "review" else f"land-{land_round(folder)}"''',
    '''    if role in UI_REVIEWERS and task in ("review", "land-review", REASK, "land-reask"):
            if not ui_complete(cfg["ui"]):
                return emit({"refusals": ["the base branch's [ui] needs serve, shoot and paths"]}, 1)
            rnd = state["round"] if task == "review" else mend_round(state, role)
            label = f"land-{land_round(folder)}" if task in LAND_TASKS else f"round-{rnd}"'''),
    ('''    if role == "docs" and task in ("review", "land-review") and (base := _base(root)):''',
    '''    reviewing = ("review", "land-review", REASK, "land-reask")
        if role == "docs" and task in reviewing and (base := _base(root)):'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    grep -n "BY_AUTOPILOT_REFUSED =" plugins/factory/scripts/factory.py
Exit: 0
Output:
    4609:BY_AUTOPILOT_REFUSED = "--by autopilot is autopilot's alone: no autopilot --run holds its lock"

### Call 47

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    a = '''            why = f"{task} is the person's paid session, never autopilot's: {BY_AUTOPILOT_REFUSED}"'''
    b = '''            why = f"{task} is a paid session behind the person's prompt: autopilot never asks one"'''
    assert s.count(a) == 1
    s = s.replace(a, b)
    a = '''    session. Writes only in the change's folder: the reply, `runs/<agent>.sessions`, the run's'''
    b = '''    session, a reask (264) a fresh one never recorded as the role's, so its next step resumes the
        one that did the work. Writes only in the change's folder: the reply, `runs/<agent>.sessions`, the run's'''
    assert s.count(a) == 1
    s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py && uv run --group dev ruff check plugins/factory/scripts/ scripts/factory_records.py; cat /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-264-mend-spent-way-on/471e8712-cf96-42a6-935e-284cc1028df2/tasks/boijgywsf.output | grep -E "FAILED|passed|failed"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file reformatted
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (108 > 100)
        --> plugins/factory/scripts/factory.py:6892:101
         |
    6890 |     a mend, the spec-writer for a revision or a recheck of its draft, every other agent a fresh
    6891 |     session, a reask (264) a fresh one never recorded as the role's, so its next step resumes the
    6892 |     one that did the work. Writes only in the change's folder: the reply, `runs/<agent>.sessions`, the run's
         |                                                                                                     ^^^^^^^^
    6893 |     figures in `runs/costs.jsonl`, and, for a reply that owes evidence (`EVIDENCE_ROLES`), its
    6894 |     evidence record (`write_evidence_record()`), with the records ledger's line. A failed session
         |

    Found 1 error.
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 48

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    a = '''    session, a reask (264) a fresh one never recorded as the role's, so its next step resumes the
        one that did the work. Writes only in the change's folder: the reply, `runs/<agent>.sessions`, the run's
        figures in `runs/costs.jsonl`,'''
    b = '''    session, a reask (264) a fresh one never recorded as the role's, so its next step resumes the
        one that did the work. Writes only in the change's folder: the reply, `runs/<agent>.sessions`,
        the run's figures in `runs/costs.jsonl`,'''
    assert s.count(a) == 1
    s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/ 2>&1 | tail -2; git diff --stat
Exit: 0
Output:
    Found 1 error.
     plugins/factory/scripts/factory.py   | 134 +++++++++++++++++++++++++++++------
     plugins/factory/scripts/landing.py   |   9 +++
     plugins/factory/scripts/run_state.py |  27 +++++--
     scripts/factory_records.py           |   2 +-
     tests/test_factory_agent.py          | 108 ++++++++++++++++++++++++++++
     5 files changed, 251 insertions(+), 29 deletions(-)

### Call 49

Command:
    uv run --group dev ruff check plugins/factory/scripts/ 2>&1 | grep -v VIRTUAL | head -12
Exit: 0
Output:
    E501 Line too long (104 > 100)
        --> plugins/factory/scripts/factory.py:6893:101
         |
    6891 |     session, a reask (264) a fresh one never recorded as the role's, so its next step resumes the
    6892 |     one that did the work. Writes only in the change's folder: the reply, `runs/<agent>.sessions`,
    6893 |     the run's figures in `runs/costs.jsonl`, and, for a reply that owes evidence (`EVIDENCE_ROLES`), its
         |                                                                                                     ^^^^
    6894 |     evidence record (`write_evidence_record()`), with the records ledger's line. A failed session
    6895 |     files no reply, only its figures when it reported any, and is reported, never retried."""
         |

    Found 1 error.

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    a = '''    the run's figures in `runs/costs.jsonl`, and, for a reply that owes evidence (`EVIDENCE_ROLES`), its
        evidence record (`write_evidence_record()`), with the records ledger's line. A failed session
        files no reply,'''
    b = '''    the run's figures in `runs/costs.jsonl`, and, for a reply that owes evidence
        (`EVIDENCE_ROLES`), its evidence record (`write_evidence_record()`), with the records ledger's
        line. A failed session files no reply,'''
    assert s.count(a) == 1
    s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/ 2>&1 | tail -1
Exit: 0
Output:
    Found 1 error.

### Call 51

Command:
    uv run --group dev ruff check plugins/factory/scripts/ 2>&1 | grep -v VIRTUAL | head -8
Exit: 0
Output:
    E501 Line too long (116 > 100)
        --> plugins/factory/scripts/factory.py:6895:101
         |
    6893 |     the run's figures in `runs/costs.jsonl`, and, for a reply that owes evidence
    6894 |     (`EVIDENCE_ROLES`), its evidence record (`write_evidence_record()`), with the records ledger's
    6895 |     line. A failed session files no reply, only its figures when it reported any, and is reported, never retried."""
         |                                                                                                     ^^^^^^^^^^^^^^^^
    6896 |     state, refusal = run_state.loop_state(root, ident, None)

### Call 52

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    a = '''    line. A failed session files no reply, only its figures when it reported any, and is reported, never retried."""'''
    b = '''    line. A failed session files no reply, only its figures when it reported any, and is
        reported, never retried."""'''
    assert s.count(a) == 1
    s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/ 2>&1 | tail -1; cat /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-264-mend-spent-way-on/471e8712-cf96-42a6-935e-284cc1028df2/tasks/boijgywsf.output | grep -E "FAILED|passed|failed"
Exit: 0
Output:
    All checks passed!

### Call 53

Command:
    grep -n "figures\b\|\"cost_usd\"" tests/test_land.py | head -5; grep -n "def record_cost" -A20 plugins/factory/scripts/factory.py | head -30; sed -n 700,760p tests/test_factory_agent.py
Exit: 0
Output:
        assert code == 1, "no step out of turn"
        monkeypatch.setenv("FAKE_CLAUDE_EXIT", "1")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        folder = root / ".sdlc" / "work" / NAME
        assert code == 1 and out["exit"] == 1 and "failed" in out["problem"]
        assert not (folder / "build" / "round-1.md").exists()


    # A spec-writer's reply as it comes: a sentence before the draft, the draft's frontmatter, a body
    # holding a fenced block with its own `---` line and a longer fence nesting a shorter one, then the
    # separator and the questions.
    FENCED_DRAFT = """\
    ---
    id: 008
    kind: spec
    ---

    # 008 — Reopen saved drafts · spec

    ## Requirements

### Call 54

Command:
    grep -n "def _record_evidence\|def evidence_record\b\|def evidence_record(" -A12 plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    2183-    try:
    2184-        path = write_evidence_record(root, folder, target, session, task, calls)
    2185-    except OSError as e:
    2186-        return {"record": None, "problem": f"no evidence record: {e}"}
    2187-    return {"record": path.relative_to(root).as_posix(), "problem": None}
    2188-
    --
    2190:def evidence_record(folder: Path, target: Path) -> Path | None:
    2191-    """The evidence record of the reply at `target` in change `folder`: `build/<kind>-<n>.md`'s is
    2192-    `build/<kind>-<n>.evidence.md`, `reviews/<kind>-<n>/<role>.md`'s is
    2193-    `build/<kind>-<n>.<role>.evidence.md` for a role that runs the change, `<kind>` `round` or
    2194-    `land`. None for any other file."""
    2195-    m = REPLY_RE.match(target.relative_to(folder).as_posix())
    2196-    if not m or (m.group(1) == "build") == bool(m.group(4)):
    2197-        return None
    2198-    if m.group(4) and m.group(4) not in RUNS_THE_CHANGE:
    2199-        return None
    2200-    role = f".{m.group(4)}" if m.group(4) else ""
    2201-    return folder / "build" / f"{m.group(2)}-{m.group(3)}{role}.evidence.md"
    2202-

### Call 55

Command:
    cat >> tests/test_factory_agent.py <<'EOF'


    @pytest.mark.portable
    def test_a_reask_runs_a_fresh_session_and_writes_over_the_reply(tmp_path, capsys, monkeypatch):
        """264 R5: `agent --task reask` runs the role in a fresh session, told its own task and what
        the script found; writes over the reply the mend writes, records `runs/step.md` as a mend (put
        back when the session fails), tags its cost `rerun`, writes the evidence record, appends its
        `reask` line, and never adds its session to the role's `.sessions`."""
        root = _change(tmp_path)
        folder, _ = _spent(root, "builder")
        (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
        last = {"next": "stop", "round": None, "limit": 3, "reviewers": ["code"]}
        step = factory.step_text(last, "2020-01-01T00:00:00Z")
        (folder / factory.STEP).write_text(step, encoding="utf-8")
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "the session failed", None))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "reask", "builder", None)
        assert code == 1 and (folder / factory.STEP).read_text(encoding="utf-8") == step
        assert not factory.reasked(folder), "a failed reask is still left"
        seen, calls = [], []

        def session(argv, cwd):
            calls.append(argv)
            seen.append(factory.read_step((folder / factory.STEP).read_text(encoding="utf-8")))
            return 0, ["Built it.\n\n## Evidence\n\n$ ./check.sh\n"], None, {"cost_usd": 0.5}, []

        monkeypatch.setattr(factory, "_claude", session)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "reask", "builder", None)
        assert code == 0 and out["to"] == f".sdlc/work/{NAME}/build/round-1.md", out
        [argv] = calls
        assert "--session-id" in argv and "--resume" not in argv and "s-b" not in argv
        prompt = argv[argv.index("-p") + 1]
        assert "in a fresh session" in prompt and "Build nothing new" in prompt, prompt
        assert "build/round-1.md" in prompt and "factory.py check" in prompt, prompt
        assert (seen[0]["step"], seen[0]["role"], seen[0]["round"]) == ("mend", "builder", 1)
        report = folder / "build" / "round-1.md"
        assert report.read_text(encoding="utf-8").startswith("Built it.\n\n## Evidence"), "written over"
        [row] = [json.loads(x) for x in (folder / factory.COSTS).read_text().splitlines()]
        assert (row["purpose"], row["task"], row["round"]) == ("rerun", "reask", 1), row
        assert out["evidence"]["record"] == f".sdlc/work/{NAME}/build/round-1.evidence.md", out
        lines = (folder / "runs" / "mended").read_text(encoding="utf-8").splitlines()
        assert lines == ["builder 1", "builder 1 reask"]
        assert (folder / "runs" / "builder.sessions").read_text(encoding="utf-8") == "s-b\n"


    @pytest.mark.portable
    def test_a_reask_is_refused_out_of_turn(tmp_path, capsys, monkeypatch) -> None:
        """264 R6: no reask runs, and nothing is written, without `--role`, for a role `verdicts`
        names in no `reask` stop (a mend left, or another role), a second time in a round, or under
        autopilot."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _report(root, 1, "Built it. The gate passed.\n")
        calls = []
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: calls.append(argv) or (0, ["x"]))

        def refused(role: str | None, words: str) -> None:
            before = _files(folder)
            code, out = _run(capsys, factory.cmd_agent, root, "008", "reask", role, None)
            assert code == 1 and words in out["refusals"][0], out
            assert _files(folder) == before and not calls

        refused(None, "reask needs --role")
        refused("builder", "not a reask for builder")  # its mend is left
        _spent(_change(tmp_path / "spent"), "builder")
        root = tmp_path / "spent" / "repo"
        folder = root / ".sdlc" / "work" / NAME
        refused("code", "not a reask for code")
        monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
        refused("builder", "autopilot never asks one")
        monkeypatch.setattr(factory, "autopilot_running", lambda r: False)
        with (folder / "runs" / "mended").open("a", encoding="utf-8", newline="\n") as f:
            f.write("builder 1 reask\n")
        refused("builder", "asked afresh once in round 1")
    EOF
    uv run --group dev pytest -q tests/test_factory_agent.py -k "reask" 2>&1 | tail -15
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..............                                                           [100%]
    14 passed, 114 deselected in 8.81s

### Call 56

Command:
    f=plugins/factory/scripts/factory.py && cp $f /tmp/factory264.bak && python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py"); s = p.read_text()
    s = s.replace('if not resumed and task not in (REASK, "land-reask"):', 'if not resumed:')
    s = s.replace('''    if task == REASK and (role, mend_round(state, role)) in reasked(folder):''', '''    if False:''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_agent.py -k "reask_runs or reask_is_refused" 2>&1 | grep -E "^E  .*assert|passed|failed" | head; cp /tmp/factory264.bak $f && git diff --stat -- $f
Exit: 0
Output:
            monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "the session failed", None))
            assert not factory.reasked(folder), "a failed reask is still left"
    E       AssertionError: assert 's-b\n7f85bca...faba6869185\n' == 's-b\n'
            _report(root, 1, "Built it. The gate passed.\n")
    E       assert (1 == 1 and 'asked afresh once in round 1' in "verdicts says 'stop', not a reask for builder")
    2 failed, 126 deselected in 7.35s
     plugins/factory/scripts/factory.py | 139 +++++++++++++++++++++++++++++++------
     1 file changed, 116 insertions(+), 23 deletions(-)

### Call 57

Command:
    grep -E "FAILED|passed|failed" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-264-mend-spent-way-on/471e8712-cf96-42a6-935e-284cc1028df2/tasks/boijgywsf.output
Exit: 0
Output:
            _report(root, 1, "Built it. The gate passed.\n")
    FAILED tests/test_factory_agent.py::test_a_reviewer_s_disagreeing_verdicts_are_mended_by_the_same_reviewer
    FAILED tests/test_factory_agent.py::test_an_approver_s_disagreeing_decisions_are_mended_by_the_approver
    FAILED tests/test_factory_agent.py::test_a_verifier_s_unread_answers_are_mended_once
    FAILED tests/test_factory_agent.py::test_an_old_verifier_mend_counts_for_its_round
    FAILED tests/test_factory_agent.py::test_the_builder_s_evidence_is_mended_once_a_round
    FAILED tests/test_factory_decisions.py::test_a_second_uncarried_ready_is_a_rerun
    FAILED tests/test_factory_loop.py::test_each_way_on_fits_two_lines_at_phone_width
    FAILED tests/test_factory_loop.py::test_an_escalate_with_no_reason_it_reads_is_a_stop
    8 failed, 578 passed in 233.32s (0:03:53)

### Call 58

Command:
    grep -n "def test_a_second_uncarried_ready_is_a_rerun" -A30 tests/test_factory_decisions.py | grep -n "rerun"; grep -n "def test_an_escalate_with_no_reason_it_reads_is_a_stop" -A40 tests/test_factory_loop.py | grep "rerun"
Exit: 0
Output:
    1:640:def test_a_second_uncarried_ready_is_a_rerun(tmp_path, capsys, claude, monkeypatch) -> None:
    3:642-    second READY still resting on it is a rerun stop."""
    14:653-    assert (out["next"], out["way"], out["mend"]) == ("stop", "rerun", []), out
    1853-    the approver's to mend once a round; with that mend spent, the way is `rerun`, never
    1865-    assert (out["next"], out["way"]) == ("stop", "rerun"), out

### Call 59

Command:
    python3 - <<'EOF'
    from pathlib import Path
    edits = {
     "tests/test_factory_agent.py": [
      ('''    reply.write_text("Still.\\n\\nVERDICT: PASS\\nVERDICT: CHANGES\\n", encoding="utf-8")
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"], out["mend"]) == ("stop", "rerun", []), out''',
       '''    reply.write_text("Still.\\n\\nVERDICT: PASS\\nVERDICT: CHANGES\\n", encoding="utf-8")
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"], out["mend"]) == ("stop", "reask", []), out'''),
      ('''    assert (out["next"], out["way"]) == ("stop", "rerun"), "once a round"''',
       '''    assert (out["next"], out["way"]) == ("stop", "reask"), "once a round, then afresh (264)"'''),
      ('''    verified.write_text("- **KEPT:** code: C1: code fix 1\\n", encoding="utf-8")
        assert _verdicts(root, capsys)["way"] == "rerun"
        calls = len(claude())''',
       '''    verified.write_text("- **KEPT:** code: C1: code fix 1\\n", encoding="utf-8")
        assert _verdicts(root, capsys)["way"] == "reask"
        calls = len(claude())'''),
      ('''    assert code == 0, out
        assert _verdicts(root, capsys)["way"] == "rerun"
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)''',
       '''    assert code == 0, out
        assert _verdicts(root, capsys)["way"] == "reask"
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)'''),
      ('''    assert _verdicts(root, capsys)["way"] == "rerun", "mended once already, as the verifier"''',
       '''    assert _verdicts(root, capsys)["way"] == "reask", "mended once already, as the verifier"'''),
     ],
     "tests/test_factory_decisions.py": [
      ('''def test_a_second_uncarried_ready_is_a_rerun(''', '''def test_a_second_uncarried_ready_is_a_reask('''),
      ('''    assert (out["next"], out["way"], out["mend"]) == ("stop", "rerun", []), out''',
       '''    assert (out["next"], out["way"], out["mend"]) == ("stop", "reask", []), out'''),
     ],
     "tests/test_factory_loop.py": [
      ('''    assert (out["next"], out["way"]) == ("stop", "rerun"), out
    ''', None),
     ],
    }
    for f, reps in edits.items():
        p = Path(f); s = p.read_text()
        for a, b in reps:
            if b is None: continue
            assert s.count(a) == 1, (f, a)
            s = s.replace(a, b)
        p.write_text(s)
    EOF
    sed -n 640,645p tests/test_factory_decisions.py; sed -n 1850,1870p tests/test_factory_loop.py
Exit: 0
Output:
    def test_an_escalate_with_no_reason_it_reads_is_a_stop(tmp_path, capsys) -> None:
        """246 R12: an ESCALATE whose only reason sits where no reader looks is a stop, `NO_REASON`,
        the approver's to mend once a round; with that mend spent, the way is `rerun`, never
        `done`."""
        root = _change(tmp_path)
        folder = _approved_once(
            root, "DECISION: ESCALATE\n\nThe page reads oddly.\n\n> - ESCALATED: look: at 390px\n"
        )
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["approver"]), out
        assert factory.NO_REASON in out["problems"], out["problems"]
        (folder / factory.MENDED).parent.mkdir(parents=True, exist_ok=True)
        (folder / factory.MENDED).write_text("approver 1\n", encoding="utf-8")
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"]) == ("stop", "rerun"), out


    @pytest.mark.parametrize(
        "body",
        [

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_decisions.py"); s = p.read_text()
    a = '''    second READY still resting on it is a rerun stop."""'''
    assert s.count(a) == 1
    s = s.replace(a, '''    second READY still resting on it is a stop that asks it afresh (264), never a rerun."""''')
    p.write_text(s)
    p = Path("tests/test_factory_loop.py"); s = p.read_text()
    reps = [
    ('''    the approver's to mend once a round; with that mend spent, the way is `rerun`, never
        `done`."""''', '''    the approver's to mend once a round; with that mend spent, the way is `reask` (264), never
        `done`."""'''),
    ('''    (folder / factory.MENDED).write_text("approver 1\\n", encoding="utf-8")
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"]) == ("stop", "rerun"), out''',
    '''    (folder / factory.MENDED).write_text("approver 1\\n", encoding="utf-8")
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"], out["reask"]) == ("stop", "reask", ["approver"]), out'''),
    ('''    assert set(factory.WAYS) == set(factory.WAYS_WHY) == {"ship", "mend", "rerun", "parked"}''',
    '''    assert set(factory.WAYS) == set(factory.WAYS_WHY) == {
            "ship", "mend", "rerun", "parked", "reask", "hand"
        }  # fmt: skip'''),
    ('''        assert way == "parked" or "/sdlc:ship 008" in line, way
            assert way == "ship" or "/sdlc-factory:build 008" in line, way''',
    '''        assert way == "parked" or "/sdlc:ship 008" in line, way
            # `hand` is the one way no rerun moves (264 R10): it never names one.
            assert way in ("ship", "hand") or "/sdlc-factory:build 008" in line, way'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    s = s.replace('''@pytest.mark.portable
    def test_verdicts_alone_writes_nothing(''', '''@pytest.mark.portable
    def test_stop_text_writes_every_way() -> None:
        """264 R10: every way has its `NEXT:` and its sentence, and reads back through both copies of
        `STOPPED_RE`; `hand` never names `/sdlc-factory:build`, and a record holding an old `rerun`
        still reads."""
        for way in factory.WAYS:
            text = factory.stop_text(NAME, way, ["it broke"])
            lines = text.splitlines()
            assert factory.STOPPED_RE.match(lines[0]).group(1) == way, way
            assert sdlc.factory_records.STOPPED_RE.match(lines[0]).group(1) == way, way
            assert lines[1] == f"NEXT: {factory.WAYS[way].format(id='008', resource='the resource', holder='unknown')}"
            assert factory.WAYS_WHY[way].split()[0] in text, way
        hand = factory.stop_text(NAME, "hand", ["it broke"])
        assert "/sdlc-factory:build" not in hand and "/sdlc:ship 008" in hand
        assert "/sdlc-factory:build 008" in factory.WAYS["reask"].format(id="008")
        old = "STOPPED: rerun\\nNEXT: fix it\\n\\n- PROBLEM: it broke\\n"
        assert sdlc.factory_records.STOPPED_RE.match(old.splitlines()[0]).group(1) == "rerun"


    @pytest.mark.portable
    def test_verdicts_alone_writes_nothing(''', 1)
    p.write_text(s)
    EOF
    grep -n "^from factory_helpers\|^    sdlc,\|^import\|^from" tests/test_factory_loop.py | head
Exit: 0
Output:
    8:from __future__ import annotations
    10:import copy
    11:import inspect
    12:import re
    13:from pathlib import Path
    15:import pytest
    16:from factory_helpers import (
    46:    sdlc,

### Call 61

Command:
    uv run --group dev ruff format tests/ >/dev/null 2>&1; uv run --group dev ruff check tests/ 2>&1 | grep -v VIRTUAL | head; uv run --group dev pytest -q tests/test_factory_loop.py -k "every_way or two_lines or no_reason_it_reads" tests/test_factory_decisions.py::test_a_second_uncarried_ready_is_a_reask 2>&1 | tail -3
Exit: 0
Output:
    E501 Line too long (103 > 100)
       --> tests/test_factory_loop.py:378:101
        |
    376 |         assert (
    377 |             lines[1]
    378 |             == f"NEXT: {factory.WAYS[way].format(id='008', resource='the resource', holder='unknown')}"
        |                                                                                                     ^^^
    379 |         )
    380 |         assert factory.WAYS_WHY[way].split()[0] in text, way
        |
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....                                                                     [100%]
    4 passed, 136 deselected in 3.44s
    [This command modified 1 file you've previously read: tests/test_factory_loop.py. Call Read before editing.]

### Call 62

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_loop.py"); s = p.read_text()
    a = '''        assert (
                lines[1]
                == f"NEXT: {factory.WAYS[way].format(id='008', resource='the resource', holder='unknown')}"
            )'''
    b = '''        words = {"id": "008", "resource": "the resource", "holder": "unknown"}
            assert lines[1] == f"NEXT: {factory.WAYS[way].format(**words)}", way'''
    assert s.count(a) == 1
    p.write_text(s.replace(a, b))
    EOF
    uv run --group dev ruff check tests/ 2>&1 | tail -1
Exit: 0
Output:
    All checks passed!

### Call 63

Command:
    grep -n "^NO_EXIT\|^PASSED" -A3 tests/test_land.py | head; grep -n "def read_land_step" -A5 plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    2632:NO_EXIT = "VERDICT: PASS\n\nIt reopens.\n\n## Evidence\n\n$ uv run pytest -q\n3 passed\n"
    2633:PASSED = "VERDICT: PASS\n\nIt reopens.\n\n## Evidence\n\n$ head -5 intent.md\n---\nexit: 0\n"
    2634-
    2635-
    2636-@pytest.mark.portable
    3611:def read_land_step(text: str) -> dict | None:
    3612-    """`runs/land-step.md`'s fields, or None when it doesn't open with a `STEP:` line."""
    3613-    lines = text.splitlines()
    3614-    step = STEP_RE.match(lines[0]) if lines else None
    3615-    if not step:
    3616-        return None

### Call 64

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py"); s = p.read_text()
    a = '''    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "stop", "still disagreeing after its one mend"
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)'''
    b = '''    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "reask", "still disagreeing after its one mend: asked afresh (264)"
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)'''
    assert s.count(a) == 1
    s = s.replace(a, b)
    a = '''def test_the_landing_loop_names_its_mend() -> None:'''
    b = '''@needs_uv
    def test_a_landing_round_reasks_once_then_stops(tmp_path, capsys, monkeypatch) -> None:
        """264 R8: a landing reply still unread after its one mend is `reask`, counted apart from every
        build round's; `land-reask` runs that role in a fresh session, writes over its reply under
        `reviews/land-<n>/`, records the landing step `mend`, and is refused out of turn, a second
        time, or under autopilot; after it, the round stops naming `/sdlc:ship`."""
        root, tree = _landing(tmp_path, capsys)
        folder = _folder(tree)
        reply = folder / "reviews" / "land-1" / "behaviour.md"
        reply.write_text(NO_EXIT, encoding="utf-8")
        (folder / "runs").mkdir(exist_ok=True)
        mended = folder / "runs" / "mended"
        mended.write_text("behaviour 1\\nbehaviour 1 reask\\n", encoding="utf-8")
        calls = _replies(monkeypatch, NO_EXIT)
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
        assert code == 1 and "not a reask for behaviour" in out["refusals"][0], "its mend is left"
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert (out["next"], out["mend"], out["reask"]) == ("mend", ["behaviour"], []), out
        with mended.open("a", encoding="utf-8", newline="\\n") as f:
            f.write("behaviour land-1\\n")
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert (out["next"], out["mend"], out["reask"]) == ("reask", [], ["behaviour"]), out
        monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
        assert code == 1 and "autopilot never asks one" in out["refusals"][0] and not calls
        monkeypatch.setattr(factory, "autopilot_running", lambda r: False)
        sessions = folder / "runs" / "reviewer-behaviour.sessions"
        before = sessions.read_text(encoding="utf-8") if sessions.is_file() else None
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
        assert (code, out["to"]) == (0, f".sdlc/work/{tree.name}/reviews/land-1/behaviour.md"), out
        [argv] = calls
        assert "--session-id" in argv and "--resume" not in argv
        assert "Review landing round 1" in argv[argv.index("-p") + 1]
        step = factory.read_land_step((folder / factory.LAND_STEP).read_text(encoding="utf-8"))
        assert step["step"] == "mend", step
        assert mended.read_text(encoding="utf-8").splitlines()[-1] == "behaviour land-1 reask"
        assert (sessions.read_text(encoding="utf-8") if sessions.is_file() else None) == before
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert (out["next"], out["mend"], out["reask"]) == ("stop", [], []), out
        assert "/sdlc:ship 001" in out["problems"][-1], out["problems"]
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
        assert code == 1 and "not a reask for behaviour" in out["refusals"][0] and len(calls) == 1


    def test_the_landing_loop_names_its_mend() -> None:'''
    assert s.count(a) == 1
    s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "reasks_once or mend_is_once" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    E       AssertionError: still disagreeing after its one mend: asked afresh (264)
    E       assert 'stop' == 'reask'
    E
    E         - reask
    E         + stop
    E       AssertionError: its mend is left
    E       assert (1 == 1 and 'not a reask for behaviour' in 'landing round 1 asks for no change: there is nothing to verify')
    2 failed, 115 deselected in 37.64s

### Call 65

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); s = p.read_text()
    reps = [
    ('''    # Each role is mended once a landing round: one already mended is a stop like any other.
        for role in land_mended(folder, n) & set(mendable):
            del mendable[role]
        every = {p for found in mendable.values() for p in found}
    ''',
    '''    # Each role is mended once a landing round, then asked afresh once (264), counted apart from
        # every build round's: `left` has a mend left, `spent` a reask left.
        owed = {role: found for role, found in mendable.items() if found}
        mends, reasks = land_mended(folder, n), land_reasked(folder, n)
        left = [r for r in owed if r not in mends]
        spent = [r for r in owed if r in mends and r not in reasks]
        replies = {p for found in owed.values() for p in found}
    '''),
    ('''           "problems": problems, "mend": []}  # fmt: skip
        asks = any(r["verdict"] == "CHANGES" for r in reviews.values())
        if problems and set(problems) <= every:
            out["next"], out["mend"] = "mend", [role for role, found in mendable.items() if found]
        elif problems:
            out["next"] = "stop"''',
    '''           "problems": problems, "mend": [], "reask": []}  # fmt: skip
        asks = any(r["verdict"] == "CHANGES" for r in reviews.values())
        replied = bool(problems) and set(problems) <= replies
        if replied and left:
            out["next"], out["mend"] = "mend", left
        elif replied and spent:
            out["next"], out["reask"] = "reask", spent
        elif replied:
            num = folder.name.split("-", 1)[0]
            out["next"] = "stop"
            problems.append(
                f"the reply still won't read after its mend and a fresh session in landing round {n}: "
                f"ship it by hand with /sdlc:ship {num}"
            )
        elif problems:
            out["next"] = "stop"'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)

    p = Path("plugins/factory/scripts/factory.py"); s = p.read_text()
    a = '''    if task == "land-review":
            if role not in REVIEWERS:'''
    b = '''    if task == "land-reask":
            # A fresh session of the role (264 R8), told its own landing task and what the script
            # found: the reviewer's `land-review`, the arbiter's `land-arbitrate`.
            cfg, _ = load_config(root)
            state = landing.land_verdict(root, folder, cfg, n)
            if state["next"] != REASK or role not in state.get(REASK, []):
                return f"land-verdicts says {state['next']!r}, not a reask for {role}"
            own = _land_task(root, folder, "land-arbitrate" if role == "arbiter" else "land-review", role)
            if isinstance(own, str):
                return own
            if role == "arbiter":
                gone = [p for p in state["problems"] if p.startswith(f"reviews/land-{n}/{VERIFIED}")]
                told = prompt_part("mend", "arbitrate", problems="; ".join(gone))
            elif preamble(where / f"{role}.md"):
                told = prompt_part("mend", "verdict")
            else:
                told = evidence_mend(state["problems"], f"reviews/land-{n}/{role}.md")
            return f"{own[0]} {told}", own[1], False
        if task == "land-review":
            if role not in REVIEWERS:'''
    assert s.count(a) == 1
    s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev ruff format plugins/ >/dev/null 2>&1; uv run --group dev ruff check plugins/ 2>&1 | tail -1; uv run --group dev pytest -q tests/test_land.py -k "reasks_once or mend_is_once" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    All checks passed!
    2 passed, 115 deselected in 19.73s
    [This command modified 2 files you've previously read: plugins/factory/scripts/factory.py, plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 66

Command:
    grep -n "_run_plan\|def test_.*mend\|def _loop\|def _reading\|_run_loop" tests/test_train.py | head -30; sed -n 1500,1530p tests/test_train.py
Exit: 0
Output:
            re.findall(r'done\(\s*"(\w+)"', inspect.getsource(factory.landing._train_reading))
        )
        for steps in (factory.landing._train_gate, factory.landing._train_build):
            emitted |= set(re.findall(r'"next": "(\w+)"', inspect.getsource(steps)))
        emitted |= {"checks"}  # `checks_clearance()`'s `step`, named through `done()`
        verdicts = inspect.getsource(factory.landing.land_verdict)
        emitted |= set(re.findall(r'out\["next"\](?:, out\["\w+"\])? = \(?\s*"(\w+)"', verdicts))
        emitted |= {"eject", "stop"}  # `ejecting()` and `stopping()`
        emitted.discard("pass")  # a passing round goes on to the next change, never a step
        assert {"commit", "stack", "gate", "build", "review", "close", "fix", "done"} <= emitted
        assert emitted <= set(factory.landing.TRAIN_STEPS), emitted - set(factory.landing.TRAIN_STEPS)
        assert set(factory.landing.TRAIN_STEPS) <= DRIVER_STEPS
        covered = set(factory.landing.RUN_STEPS) | set(factory.landing.RUN_STOPS) | {"done"}
        assert covered == set(factory.landing.TRAIN_STEPS), covered ^ set(factory.landing.TRAIN_STEPS)
        # 185: `accept` is both, the loop's own step while cleared and the person's while not.
        assert set(factory.landing.RUN_STEPS) & set(factory.landing.RUN_STOPS) == {"accept"}
        own = [f"def _{name}(" for name in ("drive", "land_train")]  # never this test's own text
        for path in (ROOT / "tests").glob("test_*.py"):
            text = path.read_text(encoding="utf-8")
            assert not any(d in text for d in own), path.name

### Call 67

Command:
    sed -n 775,840p tests/test_train.py; grep -rn "DRIVER_STEPS" tests/*.py | head -3; sed -n 2690,2710p tests/test_train.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_harmless_never_clears_a_command_off_the_list(tmp_path, monkeypatch) -> None:
        """185 R8: a current `CHECKS: HARMLESS` record, written by hand, for a file holding a command
        the read-only list refuses: not clear, named, and the loop plans no `accept` for it."""
        current = [*APPROVED, {"name": "Tidy", "command": "rm -rf x"}]
        tree, folder, mine = _judging(tmp_path, monkeypatch, current)
        _judged(folder, "CHECKS: HARMLESS\n\nFine.\n")
        found = factory.landing.checks_clearance(tree, folder, mine)
        assert (found["clear"], found["step"]) == (False, "accept"), found
        assert "rm -rf x" in found["why"] and "isn't read-only" in found["why"], found
        state = {"order": ["002-bb"], "changes": {"002-bb": mine}}
        monkeypatch.setattr(factory, "read_train", lambda root: state)
        reading = _step("accept", worktree=str(tree), checks={"clear": True, "why": "as approved"})
        groups, stopped = factory.landing._run_plan(tmp_path, reading)
        assert groups is None and "rm -rf x" in stopped["reason"], stopped


    @needs_uv
    def test_the_loop_rechecks_before_it_runs_accept(tmp_path, capsys) -> None:
        """185 R9: a reading names `accept` cleared as approved; `checks.md` is edited before the loop

### Call 68

Command:
    sed -n 1,120p tests/train_driver.py; grep -n "def _step" -A8 tests/test_train.py
Exit: 0
Output:
            folder = folder_of(tree)
            if nxt == "commit":
                for first in out["before"]:
                    assert _run(capsys, getattr(factory, f"cmd_{first}"), tree, num)[0] == 0
                code, done = _run(capsys, factory.landing.cmd_land, tree, num, out["by"])
                assert code == 0, done
            elif nxt == "stack":
                code, done = _run(
                    capsys, factory.landing.cmd_resolve, tree, num, False, onto=out["onto"]
                )
                states = ("current", "stacked") if strict else ("current", "stacked", "conflict")
    1659:def _step(nxt: str, **parts) -> dict:
    1660-    return {"next": nxt, "change": "002-bb", "worktree": "nowhere", "by": "auto", **parts}
    1661-
    1662-
    1663-@pytest.mark.portable
    1664-def test_train_run_stops_at_a_failed_step(tmp_path, capsys, monkeypatch) -> None:
    1665-    """171 R13 (nit 2026-11-18-70): a step whose command exits non-zero stops the loop, naming
    1666-    the exit, and runs nothing after it."""
    1667-    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("commit"), {"code": 2})

### Call 69

Command:
    sed -n 120,220p tests/train_driver.py; grep -n "def _stubbed_loop" -A30 tests/test_train.py
Exit: 0
Output:
    1647-
    1648-    def group(main: Path, members: list) -> list[dict]:
    1649-        ran.append(members)
    1650-        answer = {"code": 0, "said": "", "out": None, **(result or {})}
    1651-        return [{"argv": argv, **answer} for argv, _ in members]
    1652-
    1653-    monkeypatch.setattr(factory.landing, "_run_group", group)
    1654-    capsys.readouterr()
    1655-    code = factory.landing._run_loop(tmp_path)
    1656-    return code, json.loads(capsys.readouterr().out), ran
    1657-
    1658-
    1659-def _step(nxt: str, **parts) -> dict:
    1660-    return {"next": nxt, "change": "002-bb", "worktree": "nowhere", "by": "auto", **parts}
    1661-
    1662-
    1663-@pytest.mark.portable
    1664-def test_train_run_stops_at_a_failed_step(tmp_path, capsys, monkeypatch) -> None:
    1665-    """171 R13 (nit 2026-11-18-70): a step whose command exits non-zero stops the loop, naming
    1666-    the exit, and runs nothing after it."""

### Call 70

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/train_driver.py"); s = p.read_text()
    reps = [
    ('''     "arbitrate", "mend", "fix", "close", "stop", "done"}''',
     '''     "arbitrate", "mend", "reask", "fix", "close", "stop", "done"}'''),
    ('''    mend=None,
        fix=None,''', '''    mend=None,
        reask=None,
        fix=None,'''),
    ('''    `runs/mended` as `agent --task land-mend` records it; `fix(tree)`''',
     '''    `runs/mended` as `agent --task land-mend` records it; `reask(folder, n, role)` the reply a
        fresh session gives when the person chose to ask it afresh (`mend`'s by default), recorded as
        `agent --task land-reask` records it (264); `fix(tree)`'''),
    ('''                with (folder / factory.MENDED).open("a", encoding="utf-8") as f:
                        f.write(f"{role} land-{n}\\n")
    ''', '''                with (folder / factory.MENDED).open("a", encoding="utf-8") as f:
                        f.write(f"{role} land-{n}\\n")
            elif nxt == "reask":
                n = out["verdict"]["round"]
                for role in out["verdict"]["reask"]:
                    again = reask or mend
                    if again is not None:
                        again(folder, n, role)
                    else:
                        reply = folder / "reviews" / f"land-{n}" / f"{role}.md"
                        reply.write_text(verdict(factory, role), encoding="utf-8")
                    with (folder / factory.MENDED).open("a", encoding="utf-8") as f:
                        f.write(f"{role} land-{n} reask\\n")
    '''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)

    p = Path("tests/test_train.py"); s = p.read_text()
    reps = [
    ('''    """R8: change 2's behaviour check gives verdict lines that disagree, none of them first (a
        verdict after a preamble alone is read, as `opening()` says); mended once, it does so again,
        which is a stop for the round and so 2's ejection alone; 1 and 3 land."""''',
     '''    """R8: change 2's behaviour check gives verdict lines that disagree, none of them first (a
        verdict after a preamble alone is read, as `opening()` says); mended once, it does so again,
        and asked afresh once (264, the person's step), again, which is a stop for the round and so
        2's ejection alone; 1 and 3 land."""'''),
    ('''    assert steps.count(("mend", trees[1].name)) == 1, "mended once, then a stop"''',
     '''    assert steps.count(("mend", trees[1].name)) == 1, "mended once"
        assert steps.count(("reask", trees[1].name)) == 1, "asked afresh once, then a stop"
        assert steps.index(("reask", trees[1].name)) < steps.index(("eject", trees[1].name))
        assert "/sdlc:ship" in last["ejected"][0]["reason"], last["ejected"]'''),
    ('''def _step(nxt: str, **parts) -> dict:
        return {"next": nxt, "change": "002-bb", "worktree": "nowhere", "by": "auto", **parts}
    ''', '''def _step(nxt: str, **parts) -> dict:
        return {"next": nxt, "change": "002-bb", "worktree": "nowhere", "by": "auto", **parts}


    @pytest.mark.portable
    def test_a_train_stops_at_a_reask_and_never_ejects_for_it(tmp_path, capsys, monkeypatch) -> None:
        """264 R9: a landing reading naming `reask` stops the loop, which runs nothing: no ejection
        and no agent. The stop names the change, each role and that a fresh session is a paid run,
        and its way on is `land-reask` for each role, then the landing again, or leaving it out."""
        verdict_ = {"round": 1, "reask": ["behaviour", "code"], "mend": [], "problems": ["x"]}
        code, out, ran = _stubbed_loop(
            tmp_path, capsys, monkeypatch, _step("reask", verdict=verdict_)
        )
        assert code == 1 and ran == [], out
        stopped = out["stopped"]
        assert stopped["next"] == "reask" and stopped["change"] == "002-bb", stopped
        assert "002-bb" in stopped["reason"] and "behaviour" in stopped["reason"], stopped
        assert "code" in stopped["reason"] and "paid" in stopped["reason"], stopped
        for role in ("behaviour", "code"):
            assert f"factory.py agent 002 --task land-reask --role {role}" in stopped["way_on"]
        assert "/sdlc-factory:land" in stopped["way_on"] and "leave 002 out" in stopped["way_on"]
        assert not out["ejected"], out
        assert "reask" not in factory.landing.RUN_STEPS and "reask" in factory.landing.RUN_STOPS
    '''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "reask or unreadable_after_its_mend or every_step_a_reading" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    E       AssertionError: {'reask'}
    E       assert {'accept', 'a...'commit', ...} <= {'accept', 'a...'commit', ...}
    E
    E         Extra items in the left set:
    E         'reask'
    E       AssertionError: {'next': 'reask', 'change': '002-bb', 'cause': None, 'reason': "the loop can't take the step 'reask'", ...}
    E       assert ('002-bb' in "the loop can't take the step 'reask'")
    2 failed, 1 passed, 185 deselected in 59.91s

### Call 71

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); s = p.read_text()
    reps = [
    ('''    "arbitrate", "mend", "fix", "close", "stop", "done",
    )  # fmt: skip''', '''    "arbitrate", "mend", "reask", "fix", "close", "stop", "done",
    )  # fmt: skip'''),
    ('''# The steps that are the person's: a train that stops, and `accept` when the reading doesn't clear
    # its checks (`checks_clearance()`): a `checks.md` changed since the yes that the read-only list and
    # the approver haven't both cleared. A cleared `accept` the loop runs itself, from `RUN_STEPS`.
    RUN_STOPS = ("accept", "stop")''',
    '''# The steps that are the person's: a train that stops, `accept` when the reading doesn't clear
    # its checks (`checks_clearance()`): a `checks.md` changed since the yes that the read-only list and
    # the approver haven't both cleared; and `reask` (264), a fresh paid session of an agent whose
    # landing reply won't read after its mend. A cleared `accept` the loop runs itself, from
    # `RUN_STEPS`; a `reask` never.
    RUN_STOPS = ("accept", "stop", "reask")'''),
    ('''    if nxt == "accept":
            # Read again from `checks.md` as it is now''',
    '''    if nxt == "reask":
            roles = (reading.get("verdict") or {}).get("reask") or []
            asks = ", ".join(f"factory.py agent {num} --task land-reask --role {r}" for r in roles)
            return stop(
                f"{name}'s landing reply from {', '.join(roles)} still won't read after its mend: "
                "asking afresh is a fresh session of each, a paid run, behind your prompt",
                f"{asks}, then {RERUN}; or {RERUN} to leave {num} out",
            )
        if nxt == "accept":
            # Read again from `checks.md` as it is now'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "reask or unreadable_after_its_mend or every_step_a_reading" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    3 passed, 185 deselected in 39.04s

### Call 72

Command:
    grep -n "RUN_STOPS" plugins/factory/scripts/*.py scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:2803:RUN_STOPS = ("accept", "stop", "reask")

### Call 73

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); s = p.read_text()
    a = '''    once a landing round (`land_mended()`), or `stop`, with why: a red gate or check, a kept
        change, a reply without a verdict, or a mendable problem beside one of those or after its one
        mend.'''
    b = '''    once a landing round (`land_mended()`), `reask` once a role's mend is used, with the roles to
        ask afresh in `reask`, each once a landing round (`land_reasked()`, 264), or `stop`, with why:
        a red gate or check, a kept change, a reply without a verdict, a mendable problem beside one of
        those, or one still there after its mend and its reask, which names `/sdlc:ship`.'''
    assert s.count(a) == 1, a
    s = s.replace(a, b)
    p.write_text(s)
    p = Path("plugins/factory/scripts/factory.py"); s = p.read_text()
    a = '''# branch, and the mend of a landing reply `land-verdicts` names. Never steps of the build's loop,'''
    b = '''# branch, and the mend and the reask of a landing reply `land-verdicts` names. Never steps of the
    # build's loop,'''
    assert s.count(a) == 1
    s = s.replace(a, b)
    p.write_text(s)
    EOF
    grep -n "build's loop,$" -A2 plugins/factory/scripts/factory.py
Exit: 0
Output:
    5725:# build's loop,
    5726-# so `verdicts` names none.
    5727-LAND_TASKS = (

### Call 74

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py"); s = p.read_text()
    a = "# build's loop,\n# so `verdicts` names none.\n"
    assert s.count(a) == 1
    s = s.replace(a, "# build's loop, so `verdicts` names none.\n")
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/ 2>&1 | tail -1
Exit: 0
Output:
    All checks passed!

### Call 75

Command:
    sed -n 2895,2970p tests/test_sdlc.py
Exit: 0
Output:
        assert sdlc.needs_of(used_up) == ["stopped: fix its cause and rerun"]
        assert sdlc.mend_running(used_up) is None
        assert sdlc.needs_of(under_way | {"mending": None}) == ["stopped: rerun to ask an agent again"]
        assert sdlc.needs_of(under_way | {"now": None}) == ["stopped: rerun to ask an agent again"]


    @pytest.mark.portable
    def test_a_stop_s_need_is_in_plain_words() -> None:
        """120 (2026-11-17-84): a stop's need never says the factory's own word for a way, and holds
        no comma, since `status` joins a change's needs with one."""
        for way in ("rerun", "mend", "ship", "parked"):
            [need] = sdlc.needs_of(_rec(stopped={"way": way, "next": "x"}))
            assert need.startswith("stopped: ") and "," not in need, need
            assert "mend" not in need, need


    @pytest.mark.portable
    def test_a_blocking_decision_needs_its_id() -> None:
        """R3: one `decide D<n>` per unticked blocking decision, in ledger order, after the stop."""
        rec = _rec(stopped={"way": "rerun"}, pending=_d("D3", "D1"), assumed=_d("D2"))

### Call 76

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_sdlc.py"); s = p.read_text()
    reps = [
    ('''        ("ship", "stopped: review an agent's commit"),
        ):
            assert sdlc.needs_of(_rec(stopped={"way": way, "next": "x"})) == [need]''',
    '''        ("ship", "stopped: review an agent's commit"),
            ("reask", "stopped: rerun to ask an agent afresh"),
            ("hand", "stopped: ship it by hand"),
        ):
            assert sdlc.needs_of(_rec(stopped={"way": way, "next": "x"})) == [need]'''),
    ('''    for way in ("rerun", "mend", "ship", "parked"):
            [need] = sdlc.needs_of(_rec(stopped={"way": way, "next": "x"}))''',
    '''    for way in ("rerun", "mend", "ship", "parked", "reask", "hand"):
            [need] = sdlc.needs_of(_rec(stopped={"way": way, "next": "x"}))'''),
    ('''    assert sdlc.needs_of(under_way | {"now": None}) == ["stopped: rerun to ask an agent again"]
    ''',
    '''    assert sdlc.needs_of(under_way | {"now": None}) == ["stopped: rerun to ask an agent again"]
        # 264 R11: a reask under way is mending too, and left past the timeout says so the same way.
        reasking = under_way | {"stopped": {"way": "reask", "next": "x"}}
        assert sdlc.needs_of(reasking) == [] and sdlc.mend_running(reasking) == mend
        assert sdlc.needs_of(reasking | {"now": "2026-11-22T17:02:00Z"}) == [need]
        assert sdlc.needs_of(reasking | {"mending": None}) == ["stopped: rerun to ask an agent afresh"]
    '''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    p = Path("tests/test_board.py"); s = p.read_text()
    a = '''def test_status_lists_a_change_being_mended_under_building('''
    b = '''@pytest.mark.portable
    def test_a_card_being_reasked_is_building_and_a_hand_stop_needs_you(repo) -> None:
        """264 R11: a `reask` stop whose fresh session runs is Building, mending, as a mend is; a
        `reask` stop with none says to rerun to ask afresh, and a `hand` stop to ship it by hand, each
        with its own `NEXT:`, never the old `rerun` words or a bare `read runs/stopped.md`."""
        _mending_run(repo, "reask", 60)
        card = _cards(repo)["013-draft-escapes"]
        assert card["column"] == "building" and card["needs"] == [], card["needs"]
        assert card["progress"]["steps"][0]["label"] == "mending builder"
        folder = _mending_run(repo, "reask", 60)
        (folder / factory.STEP).unlink()
        card = _cards(repo)["013-draft-escapes"]
        assert card["needs"] == ["stopped: rerun to ask an agent afresh"], card["needs"]
        assert card["next"] == factory.WAYS["reask"].format(id="013"), card["next"]
        _mending_run(repo, "hand", 60)
        card = _cards(repo)["013-draft-escapes"]
        assert card["column"] == "needs-you" and card["needs"] == ["stopped: ship it by hand"]
        assert card["next"] == factory.WAYS["hand"].format(id="013"), card["next"]
        assert "/sdlc-factory:build" not in card["next"]


    def test_status_lists_a_change_being_mended_under_building('''
    assert s.count(a) == 1
    s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_sdlc.py -k "stop_needs_its_way or mend_under_way or plain_words" tests/test_board.py -k "reasked or stop_needs_its_way or mend_under_way or plain_words" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    E           AssertionError: assert ['stopped: re...s/stopped.md'] == ['stopped: re...agent afresh']
    E
    E             At index 0 diff: 'stopped: read runs/stopped.md' != 'stopped: rerun to ask an agent afresh'
    E             Use -v to get more diff
    E       AssertionError: assert (['stopped: re...s/stopped.md'] == []
    E
    E         Left contains one more item: 'stopped: read runs/stopped.md'
    E         Use -v to get more diff)
    E       AssertionError: ['stopped: read runs/stopped.md']
    E       assert ('needs-you' == 'building'

### Call 77

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py"); s = p.read_text()
    reps = [
    ('''    "parked": "free what it waits on and rerun",
    }''', '''    "parked": "free what it waits on and rerun",
        "reask": "rerun to ask an agent afresh",
        "hand": "ship it by hand",
    }'''),
    ('''    """The mend a stopped run is under (233): the record's `mending`
        (`factory_records.mending()`) while its stop's way is `mend` and `now` is before the mend's
        deadline, else None.''', '''    """The mend a stopped run is under (233): the record's `mending`
        (`factory_records.mending()`) while its stop's way is `mend`, or `reask` (264), whose fresh
        session records its step as a mend, and `now` is before the mend's deadline, else None.'''),
    ('''    if stop.get("way") != "mend" or not mend or not now:''',
     '''    if stop.get("way") not in MENDING_WAYS or not mend or not now:'''),
    ('''        elif stop and stop.get("way") == "mend" and mend and rec.get("now"):''',
     '''        elif stop and stop.get("way") in MENDING_WAYS and mend and rec.get("now"):'''),
    ('''def park_line(park: dict) -> str:''', '''# The ways whose stop the supervisor answers itself, a mend or a reask, recorded as a `mend` step.
    MENDING_WAYS = ("mend", "reask")


    def park_line(park: dict) -> str:'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_sdlc.py -k "stop_needs_its_way or mend_under_way or plain_words" tests/test_board.py -k "reasked or stop_needs_its_way or mend_under_way or plain_words" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    4 passed, 700 deselected in 2.69s

### Call 78

Command:
    grep -ln "build_question\|cmd_start" tests/*.py; grep -n "def test.*question" tests/test_factory_loop.py tests/test_factory_agent.py | head
Exit: 0
Output:
    tests/test_factory_decisions.py
    tests/test_factory_park.py
    tests/test_factory_depth.py
    tests/test_factory_agent.py
    tests/test_factory_loop.py
    tests/test_factory_seed.py
    tests/test_skills.py

### Call 79

Command:
    cat >> tests/test_factory_agent.py <<'EOF'


    def test_start_names_a_reask_in_its_question(tmp_path, capsys) -> None:
        """264 R12: `start --for build` on a run whose reading is a `reask` stop gives `reask`, its
        round and roles, and its question and preview name each role's reask as one fresh paid
        session; a run with no such stop gains no field and asks as before."""
        root = _change(tmp_path, stage="build")
        _round(root, 1)
        code, plain = _run(capsys, factory.cmd_start, root, "008", "build")
        assert code == 0 and "reask" not in plain, plain
        folder, _ = _spent(root, "code")
        _spent(root, "behaviour")
        code, out = _run(capsys, factory.cmd_start, root, "008", "build")
        assert code == 0 and out["reask"] == {"round": 1, "roles": ["behaviour", "code"]}, out
        for text in (out["question"], out["preview"]):
            assert "the behaviour reviewer" in text and "the code reviewer" in text, text
            assert "fresh" in text and "paid" in text, text
        assert out["question"].startswith(plain["question"].split(":")[0]), out["question"]
    EOF
    uv run --group dev pytest -q tests/test_factory_agent.py -k "start_names_a_reask" 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Output:
    E       KeyError: 'reask'
    1 failed, 128 deselected in 0.90s

### Call 80

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_agent.py"); s = p.read_text()
    a = '''    folder, _ = _spent(root, "code")
        _spent(root, "behaviour")
        code, out = _run(capsys, factory.cmd_start, root, "008", "build")'''
    b = '''    folder, _ = _spent(root, "behaviour")
        (folder / "reviews" / "round-1" / "code.md").write_text(DISAGREEING, encoding="utf-8")
        with (folder / "runs" / "mended").open("a", encoding="utf-8", newline="\\n") as f:
            f.write("code 1\\n")
        code, out = _run(capsys, factory.cmd_start, root, "008", "build")'''
    assert s.count(a) == 1
    p.write_text(s.replace(a, b))
    EOF
    uv run --group dev pytest -q tests/test_factory_agent.py -k "start_names_a_reask" 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Output:
    E       KeyError: 'reask'
    1 failed, 128 deselected in 0.78s

### Call 81

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py"); s = p.read_text()
    reps = [
    ('''    else:
            opening = f"Run the factory on {change}: the builder plans and builds it"
        revise = "revise a requirement / " if upgraded or start.get("spec") else ""''',
    '''    else:
            opening = f"Run the factory on {change}: the builder plans and builds it"
        if reask := start.get(REASK):
            opening = (
                f"Run the factory on {change} again, first asking {_listed(reask_roles(reask))} "
                f"afresh for round {reask['round']}'s reply (one fresh session each, a paid run)"
            )
        revise = "revise a requirement / " if upgraded or start.get("spec") else ""'''),
    ('''    if upgraded := start.get("upgraded"):
            lines.append(
                f"Upgraded: before round {upgraded['round']}, on {upgraded['decision']}: "''',
    '''    if reask := start.get(REASK):
            lines += [
                f"Reask: {who}, round {reask['round']}: one fresh session, a paid run"
                for who in reask_roles(reask)
            ]
        if upgraded := start.get("upgraded"):
            lines.append(
                f"Upgraded: before round {upgraded['round']}, on {upgraded['decision']}: "'''),
    ('''def _upgraded_spec(root: Path, folder: Path) -> str:''',
    '''def reask_roles(reask: dict) -> list[str]:
        """Each role a reask asks afresh, as the build gate's question names it: `the code
        reviewer`, `the builder`."""
        return [f"the {r} reviewer" if r in REVIEWERS else f"the {r}" for r in reask["roles"]]


    def start_reask(root: Path, ident: str) -> dict | None:
        """The reask a rerun's yes approves (264 R12): `round` and `roles`, when the run's reading is
        a `stop` whose way is `reask`; None otherwise, or when it can't be read."""
        state, refusal = run_state.loop_state(root, ident, None)
        if refusal or state.get("next") != "stop" or state.get("way") != REASK:
            return None
        return {
            "round": max(mend_round(state, r) for r in state[REASK]),
            "roles": list(state[REASK]),
        }


    def _upgraded_spec(root: Path, folder: Path) -> str:'''),
    ('''    if purpose == "build" and not out["refusals"]:
            base = out["base"]
            check = _base_check(root, base)''',
    '''    if purpose == "build" and stage == "build" and not out["refusals"]:
            # A stop a rerun alone can't clear (264): its reask is named by this yes, and run after it.
            if reask := start_reask(root, ident):
                out[REASK] = reask
        if purpose == "build" and not out["refusals"]:
            base = out["base"]
            check = _base_check(root, base)'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev ruff format plugins/ >/dev/null 2>&1; uv run --group dev ruff check plugins/ scripts/ 2>&1 | tail -1; uv run --group dev pytest -q tests/test_factory_agent.py -k "start_names_a_reask" 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Output:
    Found 2 errors.
    1 passed, 128 deselected in 1.42s
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 82

Command:
    uv run --group dev ruff check plugins/ scripts/ 2>&1 | grep -v VIRTUAL | grep -E "^[A-Z][0-9]+|-->"
Exit: 0
Output:
        --> plugins/factory/scripts/factory.py:1616:5
    E501 Line too long (161 > 100)
        --> scripts/sdlc.py:5804:101

### Call 83

Command:
    uv run --group dev ruff check plugins/ 2>&1 | grep -v VIRTUAL | head -12; sed -n 5801,5808p scripts/sdlc.py
Exit: 0
Output:
    SIM102 Use a single `if` statement instead of nested `if` statements
        --> plugins/factory/scripts/factory.py:1616:5
         |
    1614 |       if purpose == "build" and not out["refusals"] and out["base"] is None:
    1615 |           out["refusals"].append("no base branch: set [git] base in .sdlc/config.toml")
    1616 | /     if purpose == "build" and stage == "build" and not out["refusals"]:
    1617 | |         # A stop a rerun alone can't clear (264): its reask is named by this yes, and run after it.
    1618 | |         if reask := start_reask(root, ident):
         | |_____________________________________________^
    1619 |               out[REASK] = reask
    1620 |       if purpose == "build" and not out["refusals"]:
         |
    def mend_running(rec: dict) -> dict | None:
        """The mend a stopped run is under (233): the record's `mending`
        (`factory_records.mending()`) while its stop's way is `mend`, or `reask` (264), whose fresh
        session records its step as a mend, and `now` is before the mend's deadline, else None. Only files and their times decide: a `mend` the step record names was
        written after the stop beside it, since every reading writes that record over."""
        stop, mend, now = rec.get("stopped") or {}, rec.get("mending"), rec.get("now")
        if stop.get("way") not in MENDING_WAYS or not mend or not now:
            return None

### Call 84

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py"); s = p.read_text()
    a = '''    session records its step as a mend, and `now` is before the mend's deadline, else None. Only files and their times decide: a `mend` the step record names was
        written after the stop beside it, since every reading writes that record over."""'''
    b = '''    session records its step as a mend, and `now` is before the mend's deadline, else None. Only
        files and their times decide: a `mend` the step record names was written after the stop beside
        it, since every reading writes that record over."""'''
    assert s.count(a) == 1
    p.write_text(s.replace(a, b))
    p = Path("plugins/factory/scripts/factory.py"); s = p.read_text()
    a = '''    if purpose == "build" and stage == "build" and not out["refusals"]:
            # A stop a rerun alone can't clear (264): its reask is named by this yes, and run after it.
            if reask := start_reask(root, ident):
                out[REASK] = reask'''
    b = '''    # A stop a rerun alone can't clear (264): its reask is named by this yes, and run after it.
        building = purpose == "build" and stage == "build" and not out["refusals"]
        if building and (reask := start_reask(root, ident)):
            out[REASK] = reask'''
    assert s.count(a) == 1
    p.write_text(s.replace(a, b))
    EOF
    uv run --group dev ruff check plugins/ scripts/ 2>&1 | tail -1
Exit: 0
Output:
    All checks passed!

### Call 85

Command:
    grep -rn "def test_only_autopilot_names_by_autopilot" -A25 tests/ | head -40; sed -n 1,55p tests/test_factory_docs.py | grep -n "import\|^ROOT\|README\|factory\b" | head
Exit: 0
Output:
    tests/test_skills.py-2526-    assert own and not [c for c in own if "--by" in c], own
    tests/test_skills.py-2527-
    tests/test_skills.py-2528-
    tests/test_skills.py-2529-# The writing commands of the other skills autopilot's rules must never reach.
    tests/test_skills.py-2530-OTHER_WRITES = ("land", "train", "accept", "cases", "answer", "write-spec", "ship", "close",
    tests/test_skills.py-2531-                "run-cases")  # fmt: skip
    tests/test_skills.py-2532-
    tests/test_skills.py-2533-
    tests/test_skills.py-2534-def test_autopilot_grants_no_other_skills_writes() -> None:
    tests/test_skills.py-2535-    """216 R7: autopilot's `allowed-tools` holds a rule for each `factory.py` command it runs and
    tests/test_skills.py-2536-    no other: none matches a writing command another skill runs behind its own WAIT."""
    4:`factory.py` is loaded by path, once, in `factory_helpers.py`. Each test builds a scratch repo
    8:from __future__ import annotations
    10:from pathlib import Path
    12:import pytest
    13:from factory_helpers import (
    25:    factory,
    48:    base = factory._base(root)
    49:    docs = factory.reviewed_docs(root, base)
    50:    return factory.docs_review(docs, [], factory._changed_paths(root, base), root)

### Call 86

Command:
    sed -n 290,312p tests/test_factory_docs.py; grep -n "^ROOT\|^from factory_helpers" -A14 tests/test_factory_docs.py | head -20
Exit: 0
Output:
    def test_the_build_skill_says_docs_joins_on_its_own() -> None:
        """R12.5."""
        assert "`docs`, which joins on its own" in _read("plugins/factory/skills/build/SKILL.md")


    13:from factory_helpers import (
    14-    FULL,
    15-    LISTED,
    16-    NAME,
    17-    ROOT,
    18-    _build_report,
    19-    _change,
    20-    _git,
    21-    _review,
    22-    _touch,
    23-    _verdicts,
    24-    _verified,
    25-    factory,
    26-    sdlc,
    27-)

### Call 87

Command:
    cat >> tests/test_factory_docs.py <<'EOF'


    def test_the_readme_names_every_way() -> None:
        """264 R15: the factory README's account of a stopped run, its `stop` row and its
        `runs/stopped.md` line, names every way `WAYS` holds."""
        lines = (ROOT / "plugins" / "factory" / "README.md").read_text("utf-8").splitlines()
        [row] = [line for line in lines if line.startswith("| `stop` |")]
        at = next(i for i, line in enumerate(lines) if line.strip().startswith("runs/stopped.md"))
        record = " ".join(lines[at : at + 3])
        assert [w for w in factory.WAYS if f"`{w}`" not in row] == [], row
        assert [w for w in factory.WAYS if w not in record] == [], record
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_skills.py"); s = p.read_text()
    a = '''# The writing commands of the other skills autopilot's rules must never reach.'''
    b = '''def test_only_build_and_land_name_a_reask() -> None:
        """264 R13, R14: a reask is a paid session the person approves, so only the build skill names
        `--task reask` and only the land skill `--task land-reask`, which its *Resuming* names;
        autopilot's script names neither."""
        owner = {"--task reask": "sdlc-factory:build", "--task land-reask": "sdlc-factory:land"}
        found = []
        for skill in SKILLS:
            text = "".join(p.read_text(encoding="utf-8") for p in [skill, *_side_files(skill)])
            for words, own in owner.items():
                if re.search(re.escape(words) + r"\\b", text) and _id(skill) != own:
                    found.append(f"{_id(skill)}: {words}")
        assert not found, found
        build = _skill_text(BY_ID["sdlc-factory:build"])
        assert "--task reask --role" in build
        land = _skill_text(BY_ID["sdlc-factory:land"])
        resuming = land.split("### Resuming", 1)[1].split("\\n## ", 1)[0]
        assert "--task land-reask --role" in resuming, resuming
        autopilot = (ROOT / "plugins" / "factory" / "scripts" / "autopilot.py").read_text("utf-8")
        assert "reask" not in autopilot


    # The writing commands of the other skills autopilot's rules must never reach.'''
    assert s.count(a) == 1
    p.write_text(s.replace(a, b))
    EOF
    grep -n "^import re\|^def _skill_text\|^def _side_files\|^BY_ID" tests/test_skills.py | head; uv run --group dev pytest -q tests/test_skills.py -k "name_a_reask" tests/test_factory_docs.py -k "name_a_reask or every_way" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Output:
    12:import re
    37:BY_ID = {_id(s): s for s in SKILLS}
    40:def _side_files(skill: Path) -> list[Path]:
    45:def _skill_text(skill: Path) -> str:
    E       assert '--task reask --role' in "---\nname: build\ndescription: Add one change to the factory's supervisor, this session — the spec-writer drafts a Ti...in its own.\n- Editing a review, verification or decision an agent returned, or
    E       AssertionError: | `stop` | `build` | you: fix the cause and rerun, or ship it by hand; a `mend` stop, the run's own `agent --task mend`, shown as `mending` and kept off Needs you until it replies | you; a mend, `AGENT_TIMEOUT` |
    E       assert ['ship', 'rer...eask', 'hand'] == []
    E
    E         Left contains 5 more items, first extra item: 'ship'
    E         Use -v to get more diff

### Call 88

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/build/SKILL.md"); s = p.read_text()
    reps = [
    ('''and `deadline`, the deadline cut to the base branch's `[park] deadline`), with `expired`, whether
    the deadline has passed; null with none. It writes nothing.''',
    '''and `deadline`, the deadline cut to the base branch's `[park] deadline`), with `expired`, whether
    the deadline has passed; null with none. On a run stopped at `stage: build` whose reading names a
    stop with `way` `reask`, it also gives `reask`: its `round` and the `roles` to ask afresh, each one
    fresh session, a paid run, which its `question` and `preview` name; no `reask` field otherwise. It
    writes nothing.'''),
    ('''It refuses a park still within its deadline; a refusal is reported, and the run goes on to step 2,
    which reads the park as it stands. Every `factory.py agent` call below runs with''',
    '''It refuses a park still within its deadline; a refusal is reported, and the run goes on to step 2,
    which reads the park as it stands. **On a rerun whose `start` gave `reask`,** the yes approved
    asking each of its `roles` afresh: after the yes and before step 2, run one for each role, in the
    background, all together, then go to step 2 once each has exited:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task reask --role <a role in reask>
    ```

    Each is a fresh session of that role, told its own task for the round and what the script found
    in its last reply, and its reply is written over the old one. It refuses, running nothing, a role
    `verdicts` no longer names; a refusal or a `problem` is reported, and step 2 reads the run as it
    stands. Never run a reask `start` didn't show. Every `factory.py agent` call below runs with'''),
    ('''     Never write the evidence or the verdict yourself, and never move a verdict to the first line.
         A second reply that still needs a mend is a stop like any other: `agent` records each mend
         in `runs/mended`, `verdicts` then names that stop `rerun`, and a second mend is refused.''',
    '''     Never write the evidence or the verdict yourself, and never move a verdict to the first line.
         `agent` records each mend in `runs/mended`, and a second mend in a round is refused. A role
         whose mended reply still needs one is a stop whose `way` is `reask`, with the roles in
         `reask`: a rerun's yes asks each afresh, once a round, in a fresh session (a paid run, see
         Step 3). This run never does: report it and leave it. Once that is used too, the `way` is
         `hand`: only `/sdlc:ship NNN` moves it. With a role still to mend beside one already
         mended, the way is `mend`, naming only the role still to mend.'''),
    ('''     (`way`: `ship` after a commit, `mend` for evidence the script can't accept or an answer not
         in its shape, `parked` for a park past its deadline, `rerun` otherwise) with its''',
    '''     (`way`: `ship` after a commit, `mend` for evidence the script can't accept or an answer not
         in its shape, `reask` when that mend is used, `hand` when the reask is too, `parked` for a
         park past its deadline, `rerun` otherwise) with its'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 89

Command:
    sed -n 1,9p plugins/factory/skills/land/SKILL.md; grep -n "train --stop\|train --eject\|AskUserQuestion" plugins/factory/skills/land/SKILL.md | head
Exit: 0
Output:
    ---
    name: land
    description: Land a batch of factory changes that are ready to ship as one train — each one shipped with the impact its approver proposed, its acceptance checks and skills' cases run, its undone notes carried or dropped, its agents' nits fi
    argument-hint: "[NNN… — the ready changes to land; every one when none is named]"
    allowed-tools:
      - Read
      - Write
      - Edit
      - AskUserQuestion
    9:  - AskUserQuestion
    141:Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    244:  (`train --eject <NNN>`): its branch goes back to its pre-train commit (`git reset --keep`; the
    301:  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --eject <NNN>
    310:  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --stop

### Call 90

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/land/SKILL.md"); s = p.read_text()
    reps = [
    ('''  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train *)'
    ''',
    '''  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent *)'
    '''),
    ('''- `accept` (checks not cleared: show the person the stop's reason, which names each command), or''',
    '''- `reask`: a landing reply from each role in the reading's `verdict`'s `reask` still won't read
      after its one mend. Show the stop's reason, then ask the person with `AskUserQuestion`, `header`
      the skill's name, three answers in this order: `ask it afresh` (one fresh session of each role,
      a paid run), `leave <NNN> out` and `stop the train`. Nothing is written before the answer, and
      dismissed or empty runs nothing. Then run only the chosen one: `ask it afresh`, once for each
      role, in the background, all together:

      ```bash
      uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task land-reask --role <a role in reask>
      ```

      `leave <NNN> out`, the `train --eject <NNN>` above; `stop the train`, the `train --stop` above,
      then Step 4 without the loop. A reply that still won't read after its reask stops the landing
      round, and the loop leaves the change out, naming `/sdlc:ship` as the way to land it.
    - `accept` (checks not cleared: show the person the stop's reason, which names each command), or'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_skills.py 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -12
Exit: 0
Output:
    E       assert ['Bash(uv run....py train *)'] == ['Bash(uv run....py train *)']
    E
    E         At index 0 diff: 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent *)' != 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)'
    E         Left contains one more item: 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train *)'
    E         Use -v to get more diff
    FAILED tests/test_skills.py::test_land_runs_the_train_unattended - assert ['B...
    1 failed, 507 passed in 1.53s

### Call 91

Command:
    grep -n "def test_land_runs_the_train_unattended" -A30 tests/test_skills.py
Exit: 0
Output:
    1894-    flat = " ".join(step3.split())
    1895-    blocks = [b.split("```")[0] for b in step3.split("```bash")[1:]]
    1896-    assert any("factory.py train --run" in b for b in blocks), blocks
    1897-    assert "run_in_background" in flat
    1898-    assert flat.index("factory.py accept <NNN>") < flat.index("train --begin")
    1899-    assert flat.index("factory.py cases <NNN>") < flat.index("train --begin")
    1900-    assert flat.index("train --begin") < flat.index("train --run")
    1901-    for word in ("train --cancel", "way_on", "`cause`", "train --eject <NNN>", "train --stop"):
    1902-        assert word in flat, word
    1903-    assert "session of its own" not in land["description"]
    1904-    assert "session of its own" not in land.content
    1905-    for doc in (ROOT / "plugins" / "factory" / "README.md", ROOT / "docs" / "REFERENCE.md",
    1906-                ROOT / "AGENTS.md"):  # fmt: skip
    1907-        text = " ".join(doc.read_text(encoding="utf-8").split())
    1908-        for word in ("train --run", "--cancel", "run lock"):
    1909-            assert word in text, (doc.name, word)
    1910-
    1911-
    1912-def test_land_reports_an_ungated_landing() -> None:
    1913-    """217 R8: Step 3 names the loop's `ungated` key, and Step 4 reports it, in the script's

### Call 92

Command:
    grep -n "factory.py accept\|factory.py cases\|harness's prompt" plugins/factory/skills/land/SKILL.md | head; grep -n "harness\|HARNESS\|def _block_commands" -A3 tests/test_skills.py | head -30
Exit: 0
Output:
    109:behind its own prompt: `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases
    165:  `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py accept <NNN>`
    169:  `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases <NNN>`
    329:  a `commit` whose `before` names `accept` or `cases`: run `factory.py accept <NNN>` (or `cases
    330:  <NNN>`) as above, behind the harness's prompt; the cases never run again once run, since each
    352:  `factory.py accept` and `cases`, behind the harness's prompt, or the loop's own `accept` of
    1731:    to `sleep`, which the harness refuses in the foreground, and how to wait instead: the command's
    1732-    own timeout, or a bounded poll in one command."""
    1733-    for name in ("builder", "reviewer-behaviour"):
    1734-        text = (FACTORY / "agents" / f"{name}.md").read_text(encoding="utf-8")
    --
    1828:    """156 R16: no skill's rule runs the skills' cases, or skips them, without the harness's
    1829-    prompt: `factory.py cases` (with or without `--skip`) and `sdlc.py run-cases`, which no
    1830-    pre-approved rule covers either. A skip is the person's word."""
    1831-    root = '"${CLAUDE_PLUGIN_ROOT}"/scripts'
    --
    1885:    behind the harness's prompt (named, never in a rule), begins the train, and starts
    1886-    `train --run` in the background; its rules are cut to the four commands it runs itself, and it
    1887-    no longer asks for a session of its own. The docs say how the loop works."""
    1888-    land = frontmatter.load(BY_ID["sdlc-factory:land"])

### Call 93

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/land/SKILL.md"); s = p.read_text()
    reps = [
    ('''  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent *)'
    ''', ''),
    ('''  dismissed or empty runs nothing. Then run only the chosen one: `ask it afresh`, once for each
      role, in the background, all together:

      ```bash
      uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task land-reask --role <a role in reask>
      ```

      `leave <NNN> out`,''',
    '''  dismissed or empty runs nothing. Then run only the chosen one: `ask it afresh`, once for each
      role, in the background, all together, behind the harness's prompt (a paid run, so no rule
      grants it):
      `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task land-reask --role <a role in reask>`;
      `leave <NNN> out`,'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_skills.py 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -8
Exit: 0
Output:
    508 passed in 1.37s

### Call 94

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md"); s = p.read_text()
    reps = [
    ('''| `stop` | `build` | you: fix the cause and rerun, or ship it by hand; a `mend` stop, the run's own `agent --task mend`, shown as `mending` and kept off Needs you until it replies | you; a mend, `AGENT_TIMEOUT` |''',
    '''| `stop` | `build` | its way: `ship` after an agent's commit, read it and ship it by hand; `mend`, the run's own `agent --task mend`, shown as `mending` and kept off Needs you until it replies; `reask` once that mend is used, your rerun, whose yes asks that agent once more in a fresh session (a paid run); `hand` once the reask is used too, ship it by hand; `parked` past a park's deadline, free what it waits on and rerun; `rerun` otherwise, fix the cause and rerun, or ship it by hand | you; a mend or a reask, `AGENT_TIMEOUT`; one mend and one reask a role a round |'''),
    ('''  runs/stopped.md               while the run is stopped: STOPPED: ship, mend or rerun, the NEXT:''',
    '''  runs/stopped.md               while the run is stopped: STOPPED: ship, mend, reask, hand,
                                    parked or rerun, the NEXT:'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    sed -n 519,528p plugins/factory/README.md; grep -n "runs/mended" plugins/factory/README.md
Exit: 0
Output:
                                    ejections and stops as overrides; a row that can't be written
                                    is a problem in the eject's or stop's output, never a refusal
      runs/stopped.md               while the run is stopped: STOPPED: ship, mend, reask, hand,
                                    parked or rerun, the NEXT:
                                    step in a few words, a longer sentence saying why, each
                                    - PROBLEM: as verdicts worded it, and, for a run that had
                                    stopped early, its - STUCK: and - UNTESTABLE: lines; removed by
                                    the first reading that finds the cause gone
      runs/step.md                  the step the supervisor's last reading named, for the board's
                                    track, the depth it reviews at (DEPTH: full or light), and

### Call 95

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md"); s = p.read_text()
    a = '''  runs/stopped.md               while the run is stopped: STOPPED: ship, mend, reask, hand,
                                    parked or rerun, the NEXT:
                                    step in a few words, a longer sentence saying why, each
                                    - PROBLEM: as verdicts worded it, and, for a run that had'''
    b = '''  runs/stopped.md               while the run is stopped: STOPPED: ship, mend, reask, hand,
                                    parked or rerun, the NEXT: step in a few words, a longer
                                    sentence saying why, each
                                    - PROBLEM: as verdicts worded it, and, for a run that had'''
    assert s.count(a) == 1
    p.write_text(s.replace(a, b))
    EOF
    grep -n "mended" plugins/factory/README.md | head; uv run --group dev pytest -q tests/test_factory_docs.py 2>&1 | tail -1
Exit: 0
Output:
    28 passed in 7.38s

### Call 96

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); s = p.read_text()
    reps = [
    ('''as its own (`agent --task mend` or `--task land-mend`, recorded in `runs/mended`). No agent but the''',
    '''as its own (`agent --task mend` or `--task land-mend`, recorded in `runs/mended`); a reply still
    unread after its mend is a `reask` stop, one fresh session of that role a round, the landing's
    counted apart, run only behind the person's yes (`--task reask` or `--task land-reask`, recorded
    there too, `reasked()`), and after it `hand`, shipped by hand. No agent but the'''),
    ('''`opened_by: autopilot` on an intent; it never upgrades a
    change, moves a requirement, runs cases, or runs a check the read-only list refuses,''',
    '''`opened_by: autopilot` on an intent; it never upgrades a
    change, moves a requirement, runs cases, reasks an agent, or runs a check the read-only list
    refuses,'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    git diff AGENTS.md | head -30
Exit: 0
Output:
     `person` that no reader folds into either, `→ decided by autopilot:` on the ledger
     (`DECIDED_AUTOPILOT`, never `DECIDED`), `opened_by: autopilot` on an intent; it never upgrades a
    -change, moves a requirement, runs cases, or runs a check the read-only list refuses, and it holds
    +change, moves a requirement, runs cases, reasks an agent, or runs a check the read-only list
    +refuses, and it holds
     (`hold_causes()`) what touches `[autopilot] guards` (unset, the docs and `[review] irreversible`
     and `sensitive`), the running plugin's own code whatever `guards` says (`own_paths()`), or a
     reply's `- CONTRACT:`/`- RELAX:` line, ends a run whose own code changes under it
    @@ -375,7 +376,10 @@ an open default it may not carry to the landing (`uncarried()`), an ESCALATE wit
     script reads (`NO_REASON`, `unreasoned()`; a `- ESCALATED:` line in one pair of backticks is read
     unwrapped, `unwrapped()`, copied in `factory_records.py` and pinned), or a `verified.md` the
     script can't read, is the one stop a run mends, once a round for each role, a landing round counting
    -as its own (`agent --task mend` or `--task land-mend`, recorded in `runs/mended`). No agent but the
    +as its own (`agent --task mend` or `--task land-mend`, recorded in `runs/mended`); a reply still
    +unread after its mend is a `reask` stop, one fresh session of that role a round, the landing's
    +counted apart, run only behind the person's yes (`--task reask` or `--task land-reask`, recorded
    +there too, `reasked()`), and after it `hand`, shipped by hand. No agent but the
     builder runs `checks.md` (`test_no_agent_but_the_builder_runs_checks`). Only the current
     `decision.md` is ever a run's decision: an ESCALATE sent back for another build (`restart_state()`,
     `cmd_restart()`) is kept as `decision-<n>.md`, never written over, and its new run counts its

### Call 97

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/264-mend-spent-way-on/plan.md"); s = p.read_text()
    reps = [
    ('''- `plugins/factory/skills/land/SKILL.md`: an `agent *` rule; *Resuming*'s `reask` dialog.''',
    '''- `plugins/factory/skills/land/SKILL.md`: *Resuming*'s `reask` dialog. Built without a new rule:
      the skill's rules are pinned to the four commands it runs itself
      (`test_land_runs_the_train_unattended`), and its paid runs (`accept`, `cases`) run behind the
      harness's prompt, so `agent --task land-reask` is named inline and runs the same way.'''),
    ('''- `plugins/factory/scripts/factory.py`:
      - `reasked(folder)`''', '''- `plugins/factory/scripts/factory.py`:
      - `start --for build` at `stage: build`: `start_reask()` reads `loop_state()` and adds `reask`;
        `build_question()` and `build_preview()` name each role (`reask_roles()`).
      - `reasked(folder)`'''),
    ('''- Tests: `tests/test_factory_agent.py`, `test_factory_decisions.py`, `test_factory_loop.py`,
      `test_land.py`, `test_train.py`, `test_sdlc.py`, `test_board.py`, `test_skills.py`,
      `test_factory_docs.py`, `test_factory_start.py` (or wherever `start`'s tests live).''',
    '''- Tests: `tests/test_factory_agent.py` (`start`'s test included), `test_factory_decisions.py`,
      `test_factory_loop.py`, `test_land.py`, `test_train.py` and `train_driver.py` (the driver takes
      a `reask` as the person's choice to ask afresh), `test_sdlc.py`, `test_board.py`,
      `test_skills.py`, `test_factory_docs.py`.'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    cat > .sdlc/work/264-mend-spent-way-on/notes.md <<'EOF'
    # Notes

    - [ ] An approver's reask sends the `approve` prompt as it would read at the stop: `exhausted` is
      false there (a stop never sets it), so a reask after a run that ran out of rounds isn't told so.
      Its own last reply still holds the reasons; worth a look if approver reasks prove common.
    - [ ] A reviewer's reask sends `review`'s `main` part alone, without the `reworked`, `handed` or
      `earlier` parts its first reply had: those depend on the step being `review`. It is told what
      the script found in its reply, which is what the reask answers.
    EOF
    uv run --group dev ruff format --check . 2>&1 | tail -2
Exit: 0
Output:
    1 file would be reformatted, 362 files already formatted
    [This command modified 1 file you've previously read: .sdlc/work/264-mend-spent-way-on/plan.md. Call Read before editing.]

### Call 98

Command:
    uv run --group dev ruff format . 2>&1 | tail -1 && git status --short
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_factory_agent.py
     M tests/test_factory_decisions.py
     M tests/test_factory_docs.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_sdlc.py
     M tests/test_skills.py
     M tests/test_train.py
     M tests/train_driver.py
    ?? .sdlc/work/264-mend-spent-way-on/
    ?? plugins/factory/prompts/reask.md

### Call 99

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 264
Exit: 0
Output:
    264-mend-spent-way-on: waiting for a gate slot (1 of 1 in use)
    Command did not complete within its 600s timeout and was moved to the background (ID: bqd95tv61). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-264-mend-spent-way-on/471e8712-c

### Call 100

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "spent or mixed or counted_apart or reask or mended or verifier or disagreeing or start_names" tests/test_factory_loop.py -k "every_way or two_lines or no_reason_it_reads or names_its_way or third_red" 2>&1 | tail -2
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed, 262 deselected in 11.44s

### Call 101

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "spent or mixed or counted_apart or reask or mended or verifier or disagreeing or start_names"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ............................                                             [100%]
    28 passed, 101 deselected in 28.36s

### Call 102

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_sdlc.py tests/test_board.py tests/test_modules.py tests/test_skills.py tests/test_factory_docs.py -n 4
Exit: 1
Output:
                stop = sdlc.factory_records.read_stop(folder)
                assert stop, record
                want = factory.stop_text(folder.name, stop["way"], stop["problems"])
    >           assert record.read_text(encoding="utf-8") == want, folder.name
    E           AssertionError: 006-draft-purge
    E           assert 'STOPPED: men...says passed\n' == 'STOPPED: men...says passed\n'
    E
    E             Skipping 242 identical leading characters in diff, use -v to show
    E             - lacks it, a rerun can ask it once more in a fresh session, or ship it by hand with /sdlc:ship 006.
    E             + lacks it, ship it by hand with /sdlc:ship 006.
    E
    E               - PROBLEM: build/round-1.md cites `uv run --group dev pytest -q tests/test_purge.py; uv run --group dev ruff check src/purge.py; uv run --group dev ruff format --check src/purge.py; git diff --stat`, whose last run in the se
    E               - PROBLEM: build/round-1.md ...
    E
    E             ...Full output truncated (2 lines hidden), use '-vv' to show

    tests/test_board.py:1692: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_board_fixture_stops_as_the_factory_writes
    1 failed, 1524 passed, 29 skipped in 94.71s (0:01:34)

### Call 103

Command:
    grep -n "^FIXTURE" tests/test_board.py; ls tests/fixtures | head -30
Exit: 0
Output:
    1678:FIXTURE = ROOT / "tests" / "fixtures" / "board"
    board
    close-output.json
    eval-trace-no-git.jsonl
    evidence-part-behaviour.evidence.md
    evidence-part-behaviour.md
    land-record-cases.json
    opening-cases.json
    plugin-list.json
    stream-bash-calls.jsonl
    stream-two-replies.jsonl
    verified-in-own-words

### Call 104

Command:
    cat > /tmp/regen264.py <<'EOF'
    import sys
    from pathlib import Path
    sys.path.insert(0, "tests")
    from factory_helpers import factory, sdlc
    for record in sorted(Path("tests/fixtures/board/changes").glob(f"*/{factory.STOPPED}")):
        folder = record.parent.parent
        stop = sdlc.factory_records.read_stop(folder)
        want = factory.stop_text(folder.name, stop["way"], stop["problems"])
        if record.read_text(encoding="utf-8") != want:
            record.write_text(want, encoding="utf-8", newline="\n")
            print("rewrote", record)
    EOF
    uv run --group dev python /tmp/regen264.py && git diff --stat tests/fixtures
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    rewrote tests/fixtures/board/changes/006-draft-purge/runs/stopped.md
    rewrote tests/fixtures/board/changes/013-draft-rename/runs/stopped.md
     tests/fixtures/board/changes/006-draft-purge/runs/stopped.md  | 2 +-
     tests/fixtures/board/changes/013-draft-rename/runs/stopped.md | 2 +-
     2 files changed, 2 insertions(+), 2 deletions(-)

### Call 105

Command:
    uv run --group dev pytest -q tests/test_board.py -n 4
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...................................s.sssssss...................s........ [ 18%]
    ....................s.........................sssssss.............sssss. [ 36%]
    .......s......s.....s....s...s.......................................... [ 54%]
    ..................................ss.................................... [ 72%]
    ........................................................................ [ 90%]
    ....................................                                     [100%]
    367 passed, 29 skipped in 29.98s

### Call 106

Command:
    uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_factory_park.py tests/test_factory_agent.py -n 4
Exit: 1
Output:
                "land {change} --by {by}", "resolve {change} --onto {onto}",
                "agent {change} --task train-resolve", "resolve {change} --continue",
                "gate {change} --land", "train --eject {change}",
                "agent {change} --task land-review --role {role}", "agent {change} --task land-arbitrate",
                "agent {change} --task land-mend --role {role}", "land-fix {change} --ask {ask}",
                "agent {change} --task land-fix", "land-fix {change} --commit", "land {change} --close",
                "accept {change}", "agent {change} --task land-checks", "gate {change} --land --build",
            }, commands  # fmt: skip
            assert factory.landing.RUN_EJECTS == ("gate",)
    >       assert set(factory.landing.RUN_STOPS) == {"accept", "stop"}
    E       AssertionError: assert {'accept', 'reask', 'stop'} == {'accept', 'stop'}
    E
    E         Extra items in the left set:
    E         'reask'
    E         Use -v to get more diff

    tests/test_train.py:1637: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_the_loop_runs_only_its_named_commands - Asse...
    1 failed, 463 passed, 1 skipped in 586.85s (0:09:46)

### Call 107

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py"); s = p.read_text()
    a = '''    assert set(factory.landing.RUN_STOPS) == {"accept", "stop"}'''
    b = '''    # 264 R9: a landing `reask` is a paid session, the person's: a stop, never a run step.
        assert set(factory.landing.RUN_STOPS) == {"accept", "stop", "reask"}'''
    assert s.count(a) == 1
    p.write_text(s.replace(a, b))
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "only_its_named_commands or reask or every_step_a_reading or unreadable_after_its_mend"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....                                                                     [100%]
    4 passed, 184 deselected in 57.05s

### Call 108

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --group dev pytest -q -m portable -n 4
Exit: 1
Output:
    [gw1] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/264-mend-spent-way-on/.venv/bin/python

    test_file = PosixPath('<path-to-clone>/.claude/worktrees/264-mend-spent-way-on/tests/test_factory_agent.py')

        @pytest.mark.parametrize("test_file", TESTS, ids=lambda p: p.name)
        def test_every_portable_test_names_its_encoding(test_file: Path) -> None:
            """214: a portable test runs on Windows, where text with no `encoding=` is cp1252: a template's
            `—` copied that way is the byte 0x97, which the script's UTF-8 read then refuses."""
            bad = _unencoded(test_file.read_text(encoding="utf-8"))
    >       assert bad == [], f"{test_file.name}: text read or written with no encoding at {bad}"
    E       AssertionError: test_factory_agent.py: text read or written with no encoding at [1494]
    E       assert [1494] == []
    E
    E         Left contains one more item: 1494
    E         Use -v to get more diff

    tests/test_windows.py:309: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_windows.py::test_every_portable_test_names_its_encoding[test_factory_agent.py]
    1 failed, 1268 passed, 30 skipped in 154.13s (0:02:34)

### Call 109

Command:
    sed -n 1492,1496p tests/test_factory_agent.py
Exit: 0
Output:
        report = folder / "build" / "round-1.md"
        assert report.read_text(encoding="utf-8").startswith("Built it.\n\n## Evidence"), "written over"
        [row] = [json.loads(x) for x in (folder / factory.COSTS).read_text().splitlines()]
        assert (row["purpose"], row["task"], row["round"]) == ("rerun", "reask", 1), row
        assert out["evidence"]["record"] == f".sdlc/work/{NAME}/build/round-1.evidence.md", out

### Call 110

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_agent.py"); s = p.read_text()
    a = '''    [row] = [json.loads(x) for x in (folder / factory.COSTS).read_text().splitlines()]'''
    b = '''    costs = (folder / factory.COSTS).read_text(encoding="utf-8")
        [row] = [json.loads(x) for x in costs.splitlines()]'''
    assert s.count(a) == 1
    p.write_text(s.replace(a, b))
    EOF
    uv run --group dev pytest -q tests/test_windows.py tests/test_factory_agent.py -k "encoding or reask_runs"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 84%]
    .............                                                            [100%]
    85 passed, 163 deselected in 7.94s

### Call 111

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --group dev pytest -q -m portable -n 4
Exit: 0
Output:
    ..ssssssssssssss...........................s.s.s.s..ss................s. [  5%]
    ............s.........s..........s.......ss............................. [ 11%]
    ........................................................................ [ 16%]
    ...................................................................ss... [ 22%]
    ................................s....................................... [ 27%]
    ........................................................................ [ 33%]
    ........................................................................ [ 38%]
    ........................................................................ [ 44%]
    ........................................................................ [ 49%]
    ........................................................................ [ 55%]
    ........................................................................ [ 60%]
    ........................................................................ [ 66%]
    ........................................................................ [ 72%]
    ........................................................................ [ 77%]
    ....................s................................................... [ 83%]
    ........................................................................ [ 88%]
    ........................................................................ [ 94%]
    ........................................................................ [ 99%]
    ...                                                                      [100%]
    1269 passed, 30 skipped in 120.86s (0:02:00)

### Call 112

Command:
    claude plugin validate --strict . 2>&1 | tail -3 && git status --short
Exit: 0
Output:
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/fixtures/board/changes/006-draft-purge/runs/stopped.md
     M tests/fixtures/board/changes/013-draft-rename/runs/stopped.md
     M tests/test_board.py
     M tests/test_factory_agent.py
     M tests/test_factory_decisions.py
     M tests/test_factory_docs.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_sdlc.py
     M tests/test_skills.py
     M tests/test_train.py
     M tests/train_driver.py
    ?? .sdlc/work/264-mend-spent-way-on/
    ?? plugins/factory/prompts/reask.md

### Call 113

Command:
    uv run --group dev pytest -q tests/test_land.py -k "reasks_once or mend_is_once or mend_writes_into or missing_an_exit or disagrees_is_mended or names_its_mend"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    6 passed, 111 deselected in 55.64s

## Run 2

Session: 471e8712-cf96-42a6-935e-284cc1028df2
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q tests/test_train.py -k "only_its_named_commands or reask or every_step_a_reading or unreadable_after_its_mend"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....                                                                     [100%]
    4 passed, 184 deselected in 34.24s

### Call 2

Command:
    uv run --group dev pytest -q tests/test_windows.py tests/test_factory_agent.py -k "encoding or reask_runs"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 84%]
    .............                                                            [100%]
    85 passed, 163 deselected in 4.99s

### Call 3

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "spent or mixed or counted_apart or reask or mended or verifier or disagreeing or start_names"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ............................                                             [100%]
    28 passed, 101 deselected in 25.09s

### Call 4

Command:
    uv run --group dev pytest -q tests/test_board.py -n 4
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...................................s.sssssss...................s........ [ 18%]
    ....................s.........................sssssss.............sssss. [ 36%]
    .......s......s.....s....s...s.......................................... [ 54%]
    .................................ss..................................... [ 72%]
    ........................................................................ [ 90%]
    ....................................                                     [100%]
    367 passed, 29 skipped in 49.09s

## Run 3

Session: 471e8712-cf96-42a6-935e-284cc1028df2
Task: fix

### Call 1

Command:
    grep -nE "FAILED|Error|error|failed|passed" .sdlc/work/264-mend-spent-way-on/build/round-1.gate.md | head -30
Exit: 0
Output:
    85:    E       AssertionError: assert {('reask', 'builder')} == set()
    91:    tests/test_prompts.py:495: AssertionError
    93:    FAILED tests/test_prompts.py::test_every_prompt_part_is_rendered - AssertionE...
    94:    1 failed, 4594 passed, 30 skipped in 322.46s (0:05:22)

### Call 2

Command:
    sed -n 60,92p .sdlc/work/264-mend-spent-way-on/build/round-1.gate.md; grep -n "def test_every_prompt_part_is_rendered" -B5 -A40 tests/test_prompts.py
Exit: 0
Output:
    502-    """A copy of the prompts folder with `old` in `name`'s file replaced by `new`, read in place
    503-    of the plugin's own."""
    504-    copy = tmp_path / "prompts"
    505-    shutil.copytree(PROMPTS, copy)
    506-    path = copy / f"{name}.md"
    507-    text = path.read_text(encoding="utf-8")
    508-    assert old in text, old
    509-    path.write_text(text.replace(old, new), encoding="utf-8", newline="\n")
    510-    monkeypatch.setattr(factory, "PROMPTS_DIR", copy)
    511-
    512-
    513-FAKE_CLAUDE = """\
    514-#!/usr/bin/env python3
    515-import json, os, sys
    516-with open(os.environ["FAKE_CLAUDE_LOG"], "a", encoding="utf-8") as f:
    517-    f.write(json.dumps(sys.argv[1:]) + "\\n")
    518-print(json.dumps({"type": "result", "is_error": False, "result": "ok"}))
    519-"""
    520-
    521-

### Call 3

Command:
    grep -n "^CASES\|^def _render\|^GOLDEN\|^def _setup\|mend-builder\|\"mend" tests/test_prompts.py | head -30
Exit: 0
Output:
    95:        self.verdict = {"next": "mend", "mend": [], "problems": []}
    151:        "untestable": [], "mend": [],
    244:    return c.task(state, "mend", "approver")
    250:    return c.task(state, "mend", "approver")
    258:    return c.task(state, "mend", role)
    309:    c.verdict = {"next": "mend", "mend": [role], "problems": problems}
    321:CASES: dict[str, Callable[[Case], str]] = {
    373:    "mend-approver": lambda c: _mend(c, "approver"),
    374:    "mend-confirm": _mend_confirm,
    375:    "mend-reason": _mend_reason,
    376:    "mend-arbiter": lambda c: _mend(c, "arbiter"),
    377:    "mend-verdict": lambda c: _mend(c, "code"),
    378:    "mend-builder": lambda c: _mend(c, "builder"),
    379:    "mend-behaviour": lambda c: _mend(c, "behaviour"),
    415:def _render(name: str, tmp_path: Path, monkeypatch) -> str:
    571:@pytest.mark.parametrize("name", ["mend", "land-review"])
    576:    part = "## evidence\n" if name == "mend" else "## clean\n"

### Call 4

Command:
    sed -n 80,170p tests/test_prompts.py; sed -n 236,330p tests/test_prompts.py; sed -n 370,475p tests/test_prompts.py
Exit: 0
Output:
        "The script couldn't read your answers",
        "Your draft is missing one of these",
        "A landing train stacks",
        "The person asked for a fix while landing",
        "Review landing round",
        "Verify landing round",
        "from the commit this round rebased the change onto",
        "Weigh each open default",
        "These have no options yet",
        "Change folder: ",
        "You are autopilot's planner",
        "You are autopilot's intent-writer",
        "never break or relax one yourself",
        "Your review covers what that answer changed",
    )


    @needs_files
    def test_no_prompt_prose_in_the_script() -> None:
        """164 R1: no sentence a prompt sends is left in `factory.py`."""

### Call 5

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_prompts.py"); s = p.read_text()
    reps = [
    ('''def _train_resolve_deleted(c: Case) -> str:''',
    '''def _reask(c: Case, role: str) -> str:
        """264 R5: a role whose reply still won't read after its mend, asked afresh: its own task's
        prompt for the round, then what the script found, as its mend words it."""
        problems = ["build/round-1.md: no evidence",
                    "reviews/round-1/behaviour.md: `npm test` has no `exit:` line"]  # fmt: skip
        c.preamble = role == "code"
        state = _reviewed(1, next="stop", way="reask", reask=[role], problems=problems)
        return c.task(state, "reask", role)


    def _land_reask(c: Case, role: str) -> str:
        """264 R8: a landing reply still unread after its mend, asked afresh in a fresh session."""
        c.preamble = role == "code"
        problems = ["reviews/land-1/behaviour.md: `npm test` has no `exit:` line"]
        c.verdict = {"next": "reask", "reask": [role], "mend": [], "problems": problems}
        return c.land("land-reask", role)


    def _train_resolve_deleted(c: Case) -> str:'''),
    ('''    "mend-behaviour": lambda c: _mend(c, "behaviour"),
    ''', '''    "mend-behaviour": lambda c: _mend(c, "behaviour"),
        "reask-builder": lambda c: _reask(c, "builder"),
        "reask-verdict": lambda c: _reask(c, "code"),
        "land-reask-evidence": lambda c: _land_reask(c, "behaviour"),
    '''),
    ('''    "Your review covers what that answer changed",
    )''', '''    "Your review covers what that answer changed",
        "so you are asked once more, in a fresh session",
    )'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_prompts.py -k "reask or every_prompt_part_is_rendered or recorded_copy_is_a_case"
Exit: 1
Output:
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
    ______________________ test_every_recorded_copy_is_a_case ______________________

        def test_every_recorded_copy_is_a_case() -> None:
            """A recorded copy no case renders is a branch the golden test no longer covers."""
    >       assert sorted(p.stem for p in RECORDED.glob("*.txt")) == sorted(CASES)
    E       AssertionError: assert ['approve', '...nsitive', ...] == ['approve', '...nsitive', ...]
    E
    E         At index 31 diff: 'land-review' != 'land-reask-evidence'
    E         Right contains 3 more items, first extra item: 'spec-upgraded'
    E         Use -v to get more diff

    tests/test_prompts.py:454: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[land-reask-evidence]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[reask-builder]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[reask-verdict]
    FAILED tests/test_prompts.py::test_every_recorded_copy_is_a_case - AssertionE...
    4 failed, 1 passed, 75 deselected in 46.27s

### Call 6

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k "reask" 2>&1 | tail -1; for f in reask-builder reask-verdict land-reask-evidence; do echo "== $f"; cat tests/prompts/$f.txt; echo; done
Exit: 0
Output:
    3 passed, 77 deselected in 0.05s
    == reask-builder
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Your report for round 1, .sdlc/work/008-reopen-drafts/build/round-1.md, won't read even after you were asked once to give it again, so you are asked once more, in a fresh sessio

    A full run of the suite, when you want one, is `uv run --quiet --script <factory-script> check 008`: it waits for a gate slot.
    == reask-verdict
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Review round 1. Your reply holds VERDICT: lines that disagree, so the script can't read your verdict. Reply again, the whole reply, with one VERDICT: line as the first line and
    == land-reask-evidence
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Review landing round 1: the change was rebased onto main, with no conflict. Review its whole diff: `git diff f0f0f0f...HEAD`, from the commit this round rebased the change onto.

### Call 7

Command:
    uv run --group dev pytest -q tests/test_prompts.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 90%]
    ........                                                                 [100%]
    80 passed in 3.65s

### Call 8

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    367 files already formatted

