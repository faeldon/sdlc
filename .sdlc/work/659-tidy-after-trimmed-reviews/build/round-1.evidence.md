# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5f8f7315-d7f0-4b67-93e8-a7e8b3c2b368
Task: build

### Call 1

Command:
    ls .sdlc/work/659-tidy-after-trimmed-reviews && cat .sdlc/work/659-tidy-after-trimmed-reviews/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Open questions

    - Should the closed card read the left-out names from the landing's own round record, rather than
      from `runs/step.md`, which `land --close` overwrites?

    ## Approach

    Three small edits, one per seed. For the card, keep the landing round's `LEFT-OUT:` lines where the
    closed landing's record is read (the round's review record, or carried into the step `land --close`
    writes), so `board.py`'s `review` row finds them after the close as it does before. For the
    fixtures, make `light=True` the default of `_three()` and `_repo()` in `tests/test_train.py`, and
    pass `light=False` to each test that needs a full-depth landing review. For the wording, have
    `skips_clause()` and `run_clauses()` name one skippable reviewer as `skip_part()` does ("the
    behaviour reviewer, if its builder's first report skips it") and keep "any of …" for several, and
    update `skills/build/SKILL.md`'s quoted form to match. Each with a test that fails without it.
    ?? .sdlc/work/659-tidy-after-trimmed-reviews/
    10b21abf Refresh the sdlc setup for 2.3.0
    023abb11 Release 2.3.0
    2ede8b5f File 2026-12-28-29

### Call 2

Command:
    grep -n "def skips_clause\|def run_clauses\|def skip_part\|skips_clause(\|less any of" plugins/factory/scripts/*.py plugins/factory/skills/build/*.md tests/*.py | head -40
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:2313:def skips_clause(light: dict) -> str:
    plugins/factory/scripts/factory.py:2319:    return f", less any of {_listed(skippable)} its builder's first report skips with a reason"
    plugins/factory/scripts/factory.py:2322:def run_clauses(start: dict, check: str | None, sensitive: list[str]) -> str:
    plugins/factory/scripts/factory.py:2346:        skips = skips_clause(light)
    plugins/factory/scripts/factory.py:2390:    less = f", less any of {_listed(skippable)} its builder skips" if skippable else ""
    plugins/factory/scripts/factory.py:9777:def skip_part(root: Path, folder: Path) -> str:
    plugins/factory/skills/build/SKILL.md:208:> <rounds> rounds (or <light reviewers> in up to <light rounds>, less any of <skippable> its
    tests/test_factory_depth.py:418:        "to 2 rounds, less any of behaviour its builder's first report skips with a reason, plus "
    tests/test_factory_depth.py:478:        "to 2 rounds, less any of behaviour its builder's first report skips with a "
    tests/test_factory_depth.py:523:        "(code and behaviour, less any of behaviour its builder skips), plus one docs-only "
    tests/test_factory_depth.py:920:        "(or code and behaviour in up to 2 rounds, less any of behaviour its builder's first "
    tests/test_factory_depth.py:1209:        "(or code and behaviour in up to 2 rounds, less any of behaviour its builder's first "
    tests/test_factory_depth.py:1216:    assert "less any of" not in said and "less any of" not in _preview(root, capsys)["preview"]
    tests/test_factory_depth.py:1275:        assert "(or code and behaviour in up to 2 rounds, less any of behaviour its" in said, said
    tests/test_skills.py:2421:        "<light rounds>, less any of <skippable> its builder's first report skips with a reason, "

### Call 3

Command:
    sed -n 2295,2400p plugins/factory/scripts/factory.py; sed -n 9777,9810p plugins/factory/scripts/factory.py; sed -n 200,220p plugins/factory/skills/build/SKILL.md; sed -n 2405,2435p tests/test_skills.py
Exit: 0
Output:
        assert "## Reconsider the approach" in step3
        wait = build.split("## Step 2")[1].split("## Step 3")[0]
        question = " ".join(w for w in wait.split() if w != ">")  # the quoted question, unwrapped
        assert (
            "<reviewers> review it in up to <rounds> rounds (or <light reviewers> in up to "
            "<light rounds>, less any of <skippable> its builder's first report skips with a reason, "
            "plus one docs-only round when the last keeps only doc changes, when the "
            "diff touches no sensitive path), and, on a diff touching "
            "<ui paths>, the ui and ux reviewers, which start <serve>, each left out of a round "
            "whose screenshots match the base's, an arbiter weighs each "
            "round's findings, the approver decides, its acceptance checks run before stage: test "
            "when every command is on the read-only list, at most <max_runs> agent runs" in question
        )
        assert "Ask `start`'s `question` literally, as printed; never word your own." in question
        builder = (FACTORY / "agents" / "builder.md").read_text(encoding="utf-8")
        assert "build/round-N.gate.md" in builder and "## A red gate" in builder
        assert "- KEPT:" in builder and "`- DROPPED:` line is not yours" in builder
        for role in ("code", "security", "test", "ui", "ux"):
            text = (FACTORY / "agents" / f"reviewer-{role}.md").read_text(encoding="utf-8")
            assert "- PREEXISTING:" in text and "never raise a settled point again" in text, role

### Call 4

Command:
    for l in 400 470 515 910 1200 1265; do echo "=== $l"; sed -n "$l,$((l+25))p" tests/test_factory_depth.py; done; grep -n "def skippable_reviewers" -A25 plugins/factory/scripts/factory.py
Exit: 0
Output:
    1515-
    1516-
    1517-def light_fields(cfg: dict, tier: int | None) -> dict:
    1518-    """`start`'s `light` for a change at `tier`: `[light]` as `cfg` resolves it, its `reviewers`
    1519-    as `depth()` will expect them and the `skippable` ones (569 R13), which the run's digest
    1520-    hashes with the rest of `RUN_KEYS`."""
    1521-    return {**cfg["light"], "reviewers": light_reviewers(cfg, tier),
    1522-            "skippable": skippable_reviewers(cfg, tier)}  # fmt: skip
    1523-
    1524-
    1525-def base_config(root: Path) -> dict:
    1526-    """`factory.toml` as the base branch holds it, over the defaults, so a change's own copy never
    1527-    sets what its run approves or lightens: `_run_fields()`' reading, and the light panel's floor
    1528-    (`panel_reading()`, 569). The defaults with no base branch or no file there."""
    1529-    base = _base(root)
    1530-    text = (_git(root, "show", f"{base}:{CONFIG_FILE.as_posix()}") if base else None) or ""
    1531-    return load_config(root, text=text)[0]
    1532-
    1533-
    1534-def change_tier(folder: Path) -> int | None:

### Call 5

Command:
    grep -n "left_out\|LEFT-OUT" scripts/*.py plugins/factory/scripts/*.py | head -60
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:675:    reviewers its last round left out (`left_out_reviewers()`, 651 R14), and the
    plugins/factory/scripts/landing.py:751:        "left_out": left_out_reviewers(folder),
    plugins/factory/scripts/landing.py:927:        if left := c.get("left_out"):
    plugins/factory/scripts/landing.py:2196:    batch, left_out, over = [], [], []
    plugins/factory/scripts/landing.py:2200:            left_out.append({**entry, "excluded": excluded})
    plugins/factory/scripts/landing.py:2230:        "batch": batch, "excluded": left_out, "over_limit": over, "clear": clear,
    plugins/factory/scripts/landing.py:4256:    named in `left_out` with why, where a full-depth behaviour review already passed the code and
    plugins/factory/scripts/landing.py:4268:    (`left_out`, 651 R3) its `review` step naming it. git's answers are kept for this call
    plugins/factory/scripts/landing.py:4285:    if record and out["next"] == "pass" and out["left_out"]:
    plugins/factory/scripts/landing.py:4286:        record_left_out(root, folder, out["left_out"])
    plugins/factory/scripts/landing.py:4370:def record_left_out(root: Path, folder: Path, left_out: list[dict]) -> None:
    plugins/factory/scripts/landing.py:4378:    if old and (old["left_out"] == left_out or old["step"] in ("stop", "eject")):
    plugins/factory/scripts/landing.py:4380:    factory._record_land(root, folder, "review", left_out=left_out)
    plugins/factory/scripts/landing.py:4399:    wanted, left_out = landing_reviewers(root, folder, run, rounds, resolved, gate)
    plugins/factory/scripts/landing.py:4485:           "left_out": left_out}  # fmt: skip
    plugins/factory/scripts/run_state.py:481:        gone = {s["role"] for s in factory.left_out_of(root, folder, built)}
    plugins/factory/scripts/run_state.py:488:        gone = {s["role"] for s in factory.left_out_of(root, folder, last["round"])}
    plugins/factory/scripts/run_state.py:507:    out["panel"]["left_out"] = factory.left_out_of(root, folder, out["round"])
    plugins/factory/scripts/train.py:938:        out["left_out"] = [{"change": n, "reason": why} for n, why in said.items()]
    plugins/factory/scripts/train.py:947:    if problems := _record_left_out(state, left, ways):

### Call 6

Command:
    sed -n 5130,5215p plugins/factory/scripts/factory.py; sed -n 2425,2475p scripts/run_records.py; sed -n 1070,1100p scripts/board.py; sed -n 1215,1250p scripts/board.py; sed -n 4365,4385p plugins/factory/scripts/landing.py
Exit: 0
Output:
            return ["behaviour"], []
        return [], [{"role": "behaviour", "why": TRIMMED_WHY.format(n=n)}]


    def record_left_out(root: Path, folder: Path, left_out: list[dict]) -> None:
        """The reviewers a passed landing round left out (651 R3), on its step record as the landing's
        `review` step, for the board: once, a record already naming them, or a stop, left as it is."""
        try:
            text = (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
        except OSError:
            text = ""
        old = factory.run_records.read_land_step(text)
        if old and (old["left_out"] == left_out or old["step"] in ("stop", "eject")):
            return
        factory._record_land(root, folder, "review", left_out=left_out)


    def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:
        """Landing round `n`'s verdicts and the step it takes next, as `land-verdicts` emits them for
        the round under way: the one reading of whether a landing review passed, which

### Call 7

Command:
    grep -n "_record_land(root, folder, \"close\|\"closed\"\|_record_land(.*close\|def land_round" -n plugins/factory/scripts/*.py | head; grep -n "def _land_card\|land_step\b\|LAND_STEP" scripts/board.py | head -20
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:75:they take to `runs/land-step.md` (`_record_land()`), for the board's landing track; `land --close`
    plugins/factory/scripts/factory.py:9287:    return emit({"closed": ident, "refusals": []})
    plugins/factory/scripts/factory.py:13569:def land_round(folder: Path) -> int:
    plugins/factory/scripts/factory.py:15661:        "answer": "discard" if discard else "keep", "at": _utc_now(), "closed": closed,
    plugins/factory/scripts/factory.py:15782:    out["why"] = ending.get("closed")
    plugins/factory/scripts/factory.py:15786:    if not ending.get("closed"):
    plugins/factory/scripts/holding.py:330:            out.append((ident, "closed", name))
    plugins/factory/scripts/holding.py:902:            what = {"closed": f"{name} has closed", "dropped": f"{name} was dropped"}.get(
    plugins/factory/scripts/landing.py:3608:    factory._record_land(root, folder, "close")
    plugins/factory/scripts/landing.py:3894:    if stand == "closed":
    118:# names sits (`factory.py`'s `LAND_STEPS`, pinned by a test), labelled `acceptance` where the
    1023:    if entry["stage"] in ("test", "shipped") and (folder / sdlc.run_records.LAND_STEP).is_file():
    1214:    path = folder / sdlc.run_records.LAND_STEP
    1215:    rec = sdlc.run_records.read_land_step(path.read_text(encoding="utf-8", errors="replace"))
    1217:        problems.append(f"{sdlc.run_records.LAND_STEP.as_posix()} doesn't open with STEP:")

### Call 8

Command:
    sed -n 13569,13590p plugins/factory/scripts/factory.py; sed -n 3570,3615p plugins/factory/scripts/landing.py; grep -n "\"ship\"\|_record_land(" plugins/factory/scripts/landing.py | head -40
Exit: 0
Stages: 0 0
Output:
        factory._record_land(root, folder, "close")
        # A batch that passed itself closes a change resolved while landing only once its review
        # passed: the script's rule, never only the skill's. Read before the amend moves `HEAD`. Only
        # the landing's signal: `land` read the rest before it committed, and its own rebase can move
        # the files `conflicts.md` names with nothing resolved.
        num = folder.name.split("-")[0]
        if why := _relanded_by_person(root, folder):
            return _close_stopped(root, folder, why)
    23:record (`_record_land()`, `read_land_step()`, which the board's copies follow) and the review's
    162:    factory._record_land(root, folder, "stop", [plain, why] if plain and plain != why else [why])
    3132:        factory._record_land(root, folder, "ship")
    3133:        code, _, said = factory._sdlc(["ship", folder.name, *flags], root, pinned=True)
    3156:        factory._record_land(root, folder, "ship")
    3157:        code, _, said = factory._sdlc(["ship", folder.name, *flags], root, pinned=True)
    3529:    factory._record_land(root, folder, "stop", [plain, why] if plain and plain != why else [why])
    3553:    factory._record_land(root, folder, "stack")
    3608:    factory._record_land(root, folder, "close")
    3717:        factory._record_land(root, folder, "stop", plain)
    4284:        factory._record_land(root, folder, "stop", out["problems"])
    4380:    factory._record_land(root, folder, "review", left_out=left_out)

### Call 9

Command:
    sed -n 4250,4295p plugins/factory/scripts/landing.py; sed -n 1010,1035p scripts/board.py; grep -n "def _land_track\|def land_track\|_land_track(\|land_track(" scripts/board.py
Exit: 0
Output:
            (folder / sdlc.run_records.STOPPED).is_file() and entry["stage"] == "build"
        ):
            return None
        if answer := entry.get("answering"):
            return _answer_progress(answer, now)
        # A landing's record is the track from its first step, before its commit, until close removes
        # the folder: at any other stage it is history, and read past.
        if entry["stage"] in ("test", "shipped") and (folder / sdlc.run_records.LAND_STEP).is_file():
            return _land_progress(entry, folder, problems, history, now)
        if spec := _spec_progress(entry, folder, now):
            return spec
        path = folder / sdlc.run_records.STEP
        # The approver's decision is the run's end only at the stages it belongs to, as in `column()`:
        # a change put back to `build` is building again, whatever `decision.md` still says.
        blank = {"round": None, "limit": None, "reviewers": [], "since": None, "stuck": [],
                 "untestable": []}  # fmt: skip
        if entry.get("decision") and entry["stage"] in ("test", *CLOSED):
            rec = {**blank, "step": "done"}
        elif path.is_file():
            rec = sdlc.run_records.read_step(path.read_text(encoding="utf-8", errors="replace"))

### Call 10

Command:
    sed -n 4386,4490p plugins/factory/scripts/landing.py; grep -n '"review"' plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py | head -30
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:9626:TASK_STEP = {"build": "build", "fix": "fix", "review": "review", "arbitrate": "arbitrate",
    plugins/factory/scripts/factory.py:9658:        "review": {"main": "round", "upgraded": "decision", "reworked": "reworked kept settled",
    plugins/factory/scripts/factory.py:9703:    "land-mend": ("mend", "land-review"), "mend": ("mend", "review"), "direct": ("decided",),
    plugins/factory/scripts/factory.py:9704:    "reask": ("reask", "mend", "review", "approve", "arbitrate"),
    plugins/factory/scripts/factory.py:9708:    **{t: (t,) for t in ("spec", "build", "fix", "review", "arbitrate", "rework", "approve",
    plugins/factory/scripts/factory.py:11599:    if task == "review":
    plugins/factory/scripts/factory.py:11602:        prompt = head + prompt_part("review", "main", round=rnd)
    plugins/factory/scripts/factory.py:11604:            prompt += " " + prompt_part("review", "upgraded", decision=upgrade["decision"])
    plugins/factory/scripts/factory.py:11616:                "review", "answered", round=rnd, before=rnd - 1, answers="; ".join(answers),
    plugins/factory/scripts/factory.py:11624:                "review", "reworked",
    plugins/factory/scripts/factory.py:11630:                prompt += " " + prompt_part("review", "raise-again")
    plugins/factory/scripts/factory.py:11633:            prompt += " " + prompt_part("review", "handed", handed="; ".join(handed))
    plugins/factory/scripts/factory.py:11635:            prompt += " " + prompt_part("review", "directed", directions=directions)
    plugins/factory/scripts/factory.py:11638:            prompt += " " + prompt_part("review", "earlier", before=before, nits="; ".join(nits))
    plugins/factory/scripts/factory.py:11653:                prompt += " " + prompt_part("review", "versions", mismatches="; ".join(said))
    plugins/factory/scripts/factory.py:11812:            head + prompt_part("review", "main", round=reviewed) + " "
    plugins/factory/scripts/factory.py:12193:    if task == "review" and role not in run_records.REVIEWERS:
    plugins/factory/scripts/factory.py:12266:    shooting = role in UI_REVIEWERS and task in ("review", "land-review", REASK, "land-reask")
    plugins/factory/scripts/factory.py:12270:    reviewing = ("review", "land-review", REASK, "land-reask")
    plugins/factory/scripts/factory.py:12295:                     "arbiter": "arbitrate"}.get(role, "review")  # fmt: skip

### Call 11

Command:
    grep -rn "left out\|left_out\|LEFT-OUT" tests/*.py | grep -v "^tests/test_pull\|upstream" | head -40
Exit: 0
Stages: 0 0 0
Output:
    tests/remote_gate.py:999:        files left out, its one parent `HEAD`, made through a copy of the index outside the tree,
    tests/test_deploy_lifecycle.py:336:    """R5: a state declared and left out of a reader is named."""
    tests/test_deploy_lifecycle.py:356:def test_no_reader_of_the_state_is_left_out() -> None:
    tests/test_board.py:744:    # 455 R2: the count is what can start now, the waiting seed left out.
    tests/test_board.py:996:def test_the_review_step_names_the_ui_reviewers_left_out(repo) -> None:
    tests/test_board.py:997:    """651 R14: a round whose UI reviewers were left out, their shots the base's, labels its review
    tests/test_board.py:998:    step `left out <roles>` as it names a builder's skip, each reason in its title."""
    tests/test_board.py:1004:           "panel": {"skipped": skipped, "left_out": left}}  # fmt: skip
    tests/test_board.py:1008:    assert step["label"] == "reviews 0/1, builder skipped behaviour, left out ui, ux", step
    tests/test_board.py:2231:    # 455 R2: what can start now: the waiting idea is left out of the count.
    tests/test_board.py:3333:def test_a_landing_card_names_the_review_it_left_out(repo) -> None:
    tests/test_board.py:3335:    `review, left out <roles>`, the reasons its title, as a builder's skip is named; without one
    tests/test_board.py:3343:           "left_out": [{"role": "behaviour", "why": why}]}  # fmt: skip
    tests/test_board.py:3349:        "review, left out behaviour",
    tests/test_board.py:3724:def test_a_change_left_out_at_begin_needs_you(repo, monkeypatch, capsys, stage) -> None:
    tests/test_board.py:3725:    """583: a change `train --begin` left out, its record the `eject` after `begin` begin writes,
    tests/test_board.py:3728:    said = ("left out of the train: couldn't be brought up to date on main: sdlc.py base refused: "
    tests/test_board.py:3755:def test_a_change_left_out_at_begin_names_its_own_way_on(repo, stage) -> None:
    tests/test_board.py:3756:    """601: the next step of a change `train --begin` left out names no close or ship by hand,
    tests/test_board.py:3760:    said = ("left out of the train: couldn't be brought up to date on main: sdlc.py base refused: "

### Call 12

Command:
    git log --oneline -3 -- scripts/board.py; git log --all --oneline | grep -i "651\|trimmed" | head
Exit: 0
Stages: 0 0 0
Output:
    168fd0b7 Reviews run where they can catch something
    060a0f02 The board shows a decide after a mend, and a builder acting on an answer
    781dc719 The retrospective times patch-round gates, slow gates and acceptance checks
    65bb80b5 Close 651-reviews-run-where-they-catch
    5d65179e Retire 2026-12-13-1
    d6651f9f File 2026-12-04-32
    2bc9651f Close 155-agent-test-runs-share-the-slot
    6651fdaf Close 098-board-fixes

### Call 13

Command:
    sed -n 3325,3365p tests/test_board.py; git show 65bb80b5^2 --stat 2>/dev/null | head -3; git show "65bb80b5^1:.sdlc/work/651-reviews-run-where-they-catch/runs/land-step.md" 2>&1 | head; git show "65bb80b5^1:.sdlc/work/651-reviews-run-where-they-catch/runs/land-times.jsonl" 2>&1|tail -5
Exit: 0
Stages: 0 0
Output:
        _landing_at(repo, "ship", stage="test", rnd=None, moves=0)
        card = _cards(repo)["030-draft-land"]
        assert card["column"] == "landing" and card["progress"]["kind"] == "land"
        assert card["progress"]["round"] is None and LANDS["ship"] == [
            s["state"] for s in card["progress"]["steps"]
        ]


    @pytest.mark.portable
    STEP: close
    ROUND: 1
    MOVES: 0
    LIMIT: 3
    SINCE: 2026-12-28T08:12:44Z
    TRAIN: 2 of 2
    {"step": "gate", "round": 1, "seconds": 859.0, "since": "2026-12-28T07:50:43Z"}
    {"step": "wait", "round": 1, "seconds": 38.0, "since": "2026-12-28T08:05:02Z"}
    {"step": "recheck", "round": 1, "seconds": 1.0, "since": "2026-12-28T08:05:40Z"}
    {"step": "review", "round": 1, "seconds": 396.0, "since": "2026-12-28T08:05:41Z"}
    {"step": "wait", "round": 1, "seconds": 27.0, "since": "2026-12-28T08:12:17Z"}

### Call 14

Command:
    grep -n "LAND_STEP\|land_step_text\|_record_land" plugins/factory/scripts/*.py | grep -v "def \|^.*#" | head -40
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/scripts/landing.py:3717:        factory._record_land(root, folder, "stop", plain)
    plugins/factory/scripts/landing.py:4284:        factory._record_land(root, folder, "stop", out["problems"])
    plugins/factory/scripts/landing.py:4374:        text = (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    plugins/factory/scripts/landing.py:4380:    factory._record_land(root, folder, "review", left_out=left_out)
    plugins/factory/scripts/patch_round.py:893:    factory._record_land(root, folder, "patch")
    plugins/factory/scripts/train.py:1001:        factory._record_land(
    plugins/factory/scripts/train.py:1266:                factory._record_land(tree, folder, "patch")
    plugins/factory/scripts/train.py:1269:                    factory._record_land(other, other / factory.work_rel(other) / beside["change"],
    plugins/factory/scripts/train.py:1810:    `wait` (`_record_land()`), naming the live change before it: `stack on` it while it isn't
    plugins/factory/scripts/train.py:1823:                (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    plugins/factory/scripts/train.py:1830:        factory._record_land(tree, folder, "wait", waits=f"{verb} {live[i - 1]}")
    plugins/factory/scripts/train.py:1835:    `root`, each live change before it in the train records the same step (`_record_land()`,
    plugins/factory/scripts/train.py:1841:    those after it. Each is written from `root`: what `_record_land()` reads there, the train's
    plugins/factory/scripts/train.py:1857:                (mine / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    plugins/factory/scripts/train.py:1863:        factory._record_land(root, mine, step)
    plugins/factory/scripts/train.py:2641:        factory._record_land(tree, folder, "eject", [f"ejected from the train: {reason}"])
    plugins/factory/scripts/train.py:2713:            factory._record_land(tree, folder, "stop", [f"the train stopped: {reason}"])
    plugins/factory/scripts/train.py:3942:            factory._record_land(tree, folder, "stop", [stopped["reason"], stopped["way_on"]])
    plugins/factory/scripts/train.py:4338:            factory._record_land(root, folder, "stack")
    plugins/factory/scripts/train.py:4342:        factory._record_land(root, folder, "stack")

### Call 15

Command:
    grep -n "land-{n}\|\"land-\" *\|f\"land-{" plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py | grep -i "mkdir\|reviews" | head; grep -n "def landing_reviewers" -A40 plugins/factory/scripts/landing.py | head -50
Exit: 0
Stages: 0 0
Output:
    4375-    except OSError:
    4376-        text = ""
    4377-    old = factory.run_records.read_land_step(text)
    4378-    if old and (old["left_out"] == left_out or old["step"] in ("stop", "eject")):
    4379-        return
    4380-    factory._record_land(root, folder, "review", left_out=left_out)
    4381-
    4382-
    4383-def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:
    4384-    """Landing round `n`'s verdicts and the step it takes next, as `land-verdicts` emits them for
    4385-    the round under way: the one reading of whether a landing review passed, which
    4386-    `resolution_signals()` asks too, `settled` (see `_land_gate_state()`). Its `timed_out` names
    4387-    the acceptance checks that ran out of time when nothing else failed among them, else None: a
    4388-    problem still, worded apart from a failure, since running them again may be all it needs
    4389-    (529 R11)."""
    4390-    path = folder / "reviews" / f"land-{n}"
    4391-    # Every reviewer at the run's depth only for a resolved conflict (456 R19): an old fix's ask
    4392-    # file is read as none, since the landing never edits code.
    4393-    resolved = (folder / "runs" / "land-resolved").is_file()
    4394-    rounds, _, run = factory._rounds_at_depth(root, folder, cfg)

### Call 16

Command:
    sed -n 11915,11935p plugins/factory/scripts/factory.py; grep -n "land-verdicts\|land --close\|land-close\|--record" plugins/factory/skills/land/*.md | head -30
Exit: 0
Stages: 0 0
Output:
        n = land_round(folder)
        if not n:
            return "no landing round is under way: run land first"
        rel = folder.relative_to(root).as_posix()
        head = prompt_part("common", "head", rel=rel, root=root) + " "
        where = folder / "reviews" / f"land-{n}"
        base = _base(root) or "the base branch"
        if task == "resolve":
            files = _conflicted(root)
            if not files:
                return "no conflicted file: run resolve first"
            prompt = prompt_part("resolve", "main", files=", ".join(files))
            if INBOX.as_posix() in files:
                text = (folder / "intent.md").read_text(encoding="utf-8")
                ids = [*frontmatter_ids(text, "idea"), *frontmatter_ids(text, "fixes")]
                gone = [*ids, *named_nits(root, folder)]
                if gone:
                    prompt += " " + prompt_part(
                        "resolve", "gone", gone=", ".join(dict.fromkeys(gone)), inbox=INBOX.as_posix()
    plugins/factory/skills/land/steps.md:79:- **`review`**, **`arbitrate`**, **`mend`**: the change's landing round, as `land-verdicts` reads it:

### Call 17

Command:
    sed -n 70,100p plugins/factory/skills/land/steps.md; sed -n 990,1010p plugins/factory/scripts/train.py; grep -n "land_verdict\|record_left_out\|land-verdicts" plugins/factory/scripts/train.py | head
Exit: 0
Stages: 0 0
Output:
            way = (ways or {}).get(name) or _bring_up_way(name)
            factory._record_land(
                tree, folder, "eject", [f"left out of the train: {reason}: {way}"],
                after=factory.run_records.BEGIN_AFTER,
            )  # fmt: skip
            if problem := _record_ejection(folder, "refusal", state.get("began")):
                problems.append(f"{name}: {problem}")
        return problems


    def _bring_up_behind(
    215:# ejected (`train --eject`), each moved change's landing round reviewed as today (`land-verdicts`),
    774:    `mend` (as `land-verdicts` names them, in `verdict`), `close` (`land <NNN> --close`), `wait`
    947:    if problems := _record_left_out(state, left, ways):
    985:def _record_left_out(
    1363:    write_train(main, state)  # the gates read, for `_land_gate_state()` under `land_verdict()`
    1387:    # 4. Each moved change's landing round, as `land-verdicts` reads it.
    1394:        verdict = factory.landing.land_verdict(tree, folder, cfg, n)
    1398:                factory.landing.record_left_out(tree, folder, verdict["left_out"])
    2651:        out["problems"] += _record_left_out(state, {name: reason}, {name: way})

### Call 18

Command:
    grep -rn "TRIMMED_WHY\|record_left_out\|left_out\"\]" tests/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    tests/test_factory_eval.py:348:    assert out["paths"] == ["other.md"] and out["left_out"] == ["README.md"]
    tests/test_factory_ui.py:671:        assert code == 0 and out["left_out"] == {"role": role, "why": MATCHED}, out
    tests/test_factory_ui.py:680:    assert [s["role"] for s in out["panel"]["left_out"]] == ["ui", "ux"], out["panel"]
    tests/test_factory_ui.py:681:    assert out["panel"]["left_out"][0]["why"] == MATCHED
    tests/test_factory_ui.py:691:    assert [s["role"] for s in step["left_out"]] == ["ui", "ux"], step
    tests/test_factory_ui.py:783:    assert "ui" in out["missing"] and out["panel"]["left_out"] == [], out
    tests/test_land.py:5480:    assert code == 0 and out["state"] == "begun" and out["left_out"] == [], out
    tests/test_land.py:5537:    assert out["brought_up"] == {} and out["left_out"] == [], out
    tests/test_land.py:5629:    assert [o["change"] for o in out["left_out"]] == [stale.name], out
    tests/test_land.py:5691:    assert code == 0 and [o["change"] for o in out["left_out"]] == [stale.name], out
    tests/test_land.py:8952:    assert (out["next"], out["missing"], out["left_out"]) == ("gate", ["behaviour"], []), out
    tests/test_land.py:8957:    assert out["left_out"] == [{"role": "behaviour", "why": TRIMMED}], out
    tests/test_land.py:8962:    assert step["left_out"] == [{"role": "behaviour", "why": TRIMMED}], step
    tests/test_land.py:8967:    assert step["left_out"] == [{"role": "behaviour", "why": TRIMMED}], "kept while the round is"
    tests/test_land.py:9025:    assert out["left_out"] == [], out
    tests/test_pull_review.py:890:    assert "I couldn't confirm it" in out["left_out"]
    tests/test_train.py:9934:        assert out["left_out"] == [], out
    tests/test_train.py:9936:    assert [o["change"] for o in out["left_out"]] == [cased.name], out
    tests/test_train.py:9937:    reason = out["left_out"][0]["reason"]
    tests/test_train.py:10075:    assert [o["change"] for o in out["left_out"]] == [left.name], out

### Call 19

Command:
    sed -n 8925,8975p tests/test_land.py
Exit: 0
Output:
        assert (out["next"], out["missing"]) == ("pass", []), out
        assert out["left_out"] == [{"role": "behaviour", "why": TRIMMED}], out
        assert not (folder / "reviews" / "land-1" / "behaviour.md").exists()
        step = factory.run_records.read_land_step(
            (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
        )
        assert step["left_out"] == [{"role": "behaviour", "why": TRIMMED}], step
        factory._record_land(tree, folder, "close")
        step = factory.run_records.read_land_step(
            (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
        )
        assert step["left_out"] == [{"role": "behaviour", "why": TRIMMED}], "kept while the round is"


    def _break(case: str, root: Path, tree: Path, folder: Path) -> None:
        """Break one of 651 R1's conditions in a landing stacked and not yet gated."""
        rnd = folder / "reviews" / "round-1"
        base = "a" * 40
        if case == "resolved":
            (folder / "runs").mkdir(exist_ok=True)

### Call 20

Command:
    git show "65bb80b5^1:.sdlc/work/651-reviews-run-where-they-catch/notes.md" 2>&1 | grep -n -i -B2 -A6 "card\|closed" | head -50; uv run --quiet --script scripts/sdlc.py entries 2>/dev/null | grep -A8 "2026-12-28-25" | head -20
Exit: 0
Stages: 0 0 0
Output:
    3-## Left for later
    4-
    5:- [x] The board's landing card names the review it left out only while the step record carries → seed: 2026-12-28-25
    6-  `LEFT-OUT:`; once `land --close` writes its own step, the past row shows plain `review`. A later
    7:  change could keep the left-out names on the closed card too.
    8-- [x] `tests/test_train.py` drives most landing reviews on full-depth fixtures; after R1 those → seed: 2026-12-28-26
    9-  that need a landing review opt into the light depth (`_three(..., light=True)`,
    10-  `LIGHT_PATH`). A fixture default of light would read closer to most real runs, at the cost of
    11-  touching every train test at once.
    12-
    13-- [x] The build question and preview say "less any of behaviour its builder's first report → seed: 2026-12-28-27
    ## [2026-12-28-25] [idea] Keep left-out review names on the board's closed landing card

    Left undone by 651-reviews-run-where-they-catch, carried forward when it landed: The board's landing card names the review it left out only while the step record carries `LEFT-OUT:`; once `land --close` writes its own step, the past row sho
    See .sdlc/work/651-reviews-run-where-they-catch/notes.md in its commit.
    Raised 2026-12-28.

    ## [2026-12-28-26] [idea] Default test_train fixtures to the light review depth

    Left undone by 651-reviews-run-where-they-catch, carried forward when it landed: `tests/test_train.py` drives most landing reviews on full-depth fixtures; after R1 those that need a landing review opt into the light depth (`_three(..., ligh

### Call 21

Command:
    grep -n "CLOSED\b\|CLOSED =\|def _closed\|landed" scripts/board.py | head -40
Exit: 0
Stages: 0 0
Output:
    57:`deploys` is each landed change's open deploy, as `status` lists them (`sdlc.deploys_of()`, 448,
    99:CLOSED = ("shipped", "dropped")
    229:        # Each landed change's open deploy (448 R11), as `status` lists them: a card under Needs
    466:    the wave under way, what it opened, built, landed and parked, and the calls it made."""
    488:            "built": sum(p in ("ready", "landed") for p in places),
    489:            "landed": places.count("landed"),
    540:    return [f for f in sdlc.change_dirs(root) if sdlc._stage(f) not in CLOSED or f.name in closing]
    619:    # A shipped change a stopped train put back (487), as `status` reads it: landed again through
    1032:    if entry.get("decision") and entry["stage"] in ("test", *CLOSED):
    1522:        hand = f"/sdlc:close {ident}" if stage in CLOSED else f"/sdlc:ship {ident}"
    1551:    if stage in CLOSED and entry.get("proposal"):
    1554:    if stage in CLOSED:

### Call 22

Command:
    sed -n 525,545p scripts/board.py; grep -n "def _land_progress" -A40 scripts/board.py | head -60
Exit: 0
Stages: 0 0
Output:
    1225-        return None
    1226-    named = rec["after"] if stopped else step
    1227-    steps = []
    1228-    for i, name in enumerate(LAND_TRACK):
    1229-        state = "done" if i < at else "todo" if i > at else "stopped" if stopped else "current"
    1230-        label = LAND_LABEL.get(named or "", name) if i == at else name
    1231-        row = {"name": name, "state": state, "label": label}
    1232-        # The reviewers the landing round left out by the script's reading (651 R3), named as a
    1233-        # builder's skip is, their reasons the step's title.
    1234-        if name == "review" and (out := rec.get("left_out")):
    1235-            row["label"] = f"{label}, left out {', '.join(s['role'] for s in out)}"
    1236-            row["title"] = "; ".join(f"{s['role']}: {s['why']}" for s in out)
    1237-        steps.append(row)
    1238-    start = _since(rec["since"])
    1239-    elapsed = max(0, round(now - start)) if not stopped and start is not None else None
    1240-    timed = step not in LAND_OPEN and not stopped
    1241-    # The run's review depth, from its build's step record (455 R24).
    1242-    record = folder / sdlc.run_records.STEP
    1243-    built = (
    1244-        sdlc.run_records.read_step(record.read_text(encoding="utf-8", errors="replace"))

### Call 23

Command:
    grep -n '"land-{\|f"land-{' plugins/factory/scripts/*.py | head -20; sed -n 1380,1405p plugins/factory/scripts/train.py
Exit: 0
Output:
            })  # fmt: skip
        # 4. Each moved change's landing round, as `land-verdicts` reads it.
        for name in train_live(state):
            tree = trees[name]
            folder = tree / factory.work_rel(tree) / name
            n = factory.land_round(folder)
            if not n:
                continue
            verdict = factory.landing.land_verdict(tree, folder, cfg, n)
            if verdict["next"] == "pass":
                if verdict["left_out"]:
                    # For the board alone (651 R3): the reviewers the round left out, and why.
                    factory.landing.record_left_out(tree, folder, verdict["left_out"])
                continue
            failure = f"review {name} land-{n}"
            if verdict["next"] == "stop" and verdict["kept"]:
                _record_failure(state, failure, "review", name)  # 596 R9
            if verdict["next"] == "stop" and verdict["kept"] and state["by"] in TRAIN_PATCHERS:
                # Kept lines alone, patched in place (581 R2); every other stop still ejects.
                kept = [f"land-{n}: {line}" for line in verdict["kept"]]

### Call 24

Command:
    grep -rn "land-verdicts" plugins/factory/skills/ | head; grep -n "def cmd_land_verdicts" -B2 -A3 plugins/factory/scripts/landing.py; grep -n "land-verdicts" plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/skills/land/steps.md:79:- **`review`**, **`arbitrate`**, **`mend`**: the change's landing round, as `land-verdicts` reads it:
    4246-
    4247-
    4248:def cmd_land_verdicts(root: Path, ident: str, record: bool = False) -> int:
    4249-    """The landing review of round `land-<n>`, and the step it takes next: `gate` (the script's
    4250-    gate on the change as rebased, before any reviewer, while the base branch names one),
    4251-    `accept` (a change with acceptance checks runs them again on its commit as rebased, through
    74:task, `train --eject` and `--stop`, and `land-verdicts --record` on a stop) each write the step
    298:    "agent", "sdlc-path", "land-check", "land", "resolve", "train", "land-verdicts", "accept",
    6161:    `verdicts` and `land-verdicts`: never mended, since only the person restores the file. A
    9619:# reask of a landing reply `land-verdicts` names, and the marshal ruling on a train's step (596).
    11244:    replies `agent` files, never what the reply says: `verdicts` and `land-verdicts` still read
    12015:            return f"land-verdicts says {state['next']!r}, not a mend for {role}"
    12038:            return f"land-verdicts says {state['next']!r}, not a reask for {role}"
    12198:        why = "land-mend needs --role: one `land-verdicts` names in `mend`"
    12216:        named = "verdicts" if task == REASK else "land-verdicts"
    16512:    """`landing.py`, beside this file: land, land --close, land-check and land-verdicts, the

### Call 25

Command:
    sed -n 110,140p plugins/factory/scripts/train.py; grep -n "_next_round\|land-{n + 1}" plugins/factory/scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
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
    plugins/factory/scripts/train.py:136:        (folder / "reviews" / f"land-{n + 1}").mkdir(parents=True, exist_ok=True)

### Call 26

Command:
    grep -n '"reviews" /' plugins/factory/scripts/landing.py plugins/factory/scripts/train.py plugins/factory/scripts/factory.py | grep -i "mkdir\|land" | head
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/scripts/landing.py:4390:    path = folder / "reviews" / f"land-{n}"
    plugins/factory/scripts/train.py:136:        (folder / "reviews" / f"land-{n + 1}").mkdir(parents=True, exist_ok=True)
    plugins/factory/scripts/train.py:4317:        (folder / "reviews" / f"land-{factory.land_round(folder) + 1}").mkdir(
    plugins/factory/scripts/factory.py:11922:    where = folder / "reviews" / f"land-{n}"

### Call 27

Command:
    sed -n 4290,4345p plugins/factory/scripts/train.py
Exit: 0
Output:
                write_train(root, state)
                why = f"git rebase --onto {onto[:12]} failed: {done.stderr.strip()[-300:]}"
                plain = (
                    f"stacking it onto {onto[:12]} failed: run git status in its worktree to see why, "
                    f"then rerun /sdlc-factory:land {num}"
                )
                return factory.landing._land_refused(root, folder, {}, why, plain)
            if files:
                # What each side held, read as the rebase stops, before any agent can stage (289 R3).
                mine["conflict"] = _conflict_stages(root)
                mine["replayed"] = _replay(root, folder, mine)
                write_train(root, state)
                factory._record_land(root, folder, "stack")
                return factory.emit({"change": folder.name, "state": "conflict", "conflicted": files,
                             "onto": onto, "round": factory.land_round(folder)})  # fmt: skip
            _stacked_now(root, folder, state, mine)
            factory._record_land(root, folder, "stack")
            return factory.emit({"change": folder.name, "state": "stacked", "onto": onto,
                         "head": (factory._git(root, "rev-parse", "HEAD") or "")[:12],
                         "round": factory.land_round(folder)})  # fmt: skip

### Call 28

Command:
    grep -n "register.*only\|only the register\|register_only" plugins/factory/scripts/landing.py plugins/factory/scripts/train.py | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:1974:        f"landing, up to {moves} times (a move that touches only the register rebased as each "
    plugins/factory/scripts/landing.py:3535:    """A move of the register alone (`register_only()`), followed without a re-stack: the train
    plugins/factory/scripts/landing.py:3567:    and past a move of the register alone (`register_only()`, counted as `register_moves`, nothing
    plugins/factory/scripts/landing.py:3569:    `register_only`, and the next reading closes the same change),
    plugins/factory/scripts/landing.py:3665:            if not register_only(root, state["expected"], tip, live):
    plugins/factory/scripts/landing.py:3706:            if not register_only(main, state["expected"], tip, live):
    plugins/factory/scripts/landing.py:3709:            return factory.emit({"change": folder.name, "state": "moved", "register_only": True,
    plugins/factory/scripts/landing.py:3960:    of the register alone (`register_only()`); else the base moved under it, counted against
    plugins/factory/scripts/landing.py:3969:    if on and on == state["expected"] and (tip == close or register_only(main, close, tip, live)):
    plugins/factory/scripts/landing.py:4206:def register_only(root: Path, old: str, new: str, live: list[dict]) -> bool:

### Call 29

Command:
    grep -n "closed_changes\|\"landed\"\|recently\|def _done" scripts/board.py | head
Exit: 0
Stages: 0 0
Output:
    488:            "built": sum(p in ("ready", "landed") for p in places),
    489:            "landed": places.count("landed"),

### Call 30

Command:
    grep -n "def _landing_at" -A30 tests/test_board.py; grep -n "^import\|^from\|^factory\|^def _cards\|^def _write" tests/test_board.py | head -20
Exit: 0
Stages: 0 0
Output:
    8:from __future__ import annotations
    10:import argparse
    11:import importlib.util
    12:import json
    13:import os
    14:import re
    15:import shutil
    16:import subprocess
    17:import sys
    18:import threading
    19:import time
    20:import urllib.error
    21:import urllib.parse
    22:import urllib.request
    23:from datetime import UTC, date, datetime
    24:from html.parser import HTMLParser
    25:from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
    26:from pathlib import Path
    28:import pytest
    41:factory = _load("factory_board_pins", ROOT / "plugins" / "factory" / "scripts" / "factory.py")

### Call 31

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_closed_landing_card_keeps_the_review_it_left_out 2>&1 | tail -20
Exit: 0
Stages: 0 0
Output:
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 16ms
    .                                                                        [100%]
    1 passed in 1.30s

### Call 32

Command:
    uv run --group dev pytest -q tests/test_board.py::test_a_closed_landing_card_keeps_the_review_it_left_out 2>&1 | grep -E "assert|Error|passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
            why = "a full-depth behaviour review passed round 1, the rebase was clean and the gate green"
    >       assert (steps["030-draft-land"]["label"], steps["030-draft-land"].get("title")) == (
    E       AssertionError: assert ('review', None) == ('review, lef...e gate green')
    tests/test_board.py:3369: AssertionError
    1 failed in 0.97s

### Call 33

Command:
    sed -n 1,40p tests/test_factory_depth.py | grep -n "import\|factory =" 
Exit: 0
Stages: 0 0
Output:
    12:from __future__ import annotations
    14:import json
    15:from pathlib import Path
    17:import pytest
    18:from factory_helpers import (

### Call 34

Command:
    uv run --group dev pytest -q tests/test_factory_depth.py::test_the_build_question_names_one_skippable_reviewer_singly 2>&1 | grep -E "^E|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: Run the factory on 008-reopen-drafts: the builder plans and builds it, the base branch's gate ./check.sh runs on each build before any reviewer (up to 2 fixes a round), code, security, test and behaviour review it in
    E       assert "(or code and behaviour in up to 2 rounds, less the behaviour reviewer, if its builder's first report skips it with a reason, plus one docs-only round" in "Run the factory on 008-reopen-drafts: the builder plans and builds it
    1 failed in 0.31s

### Call 35

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''def skips_clause(light: dict) -> str:
        """What the build question's light parenthesis adds after its rounds where the run's builder
        may skip any of the light panel (569 R13): which, and on what word; nothing with none."""
        skippable = light.get("skippable") or []
        if not skippable:
            return ""
        return f", less any of {_listed(skippable)} its builder's first report skips with a reason"
    '''
    new='''def skips_clause(light: dict) -> str:
        """What the build question's light parenthesis adds after its rounds where the run's builder
        may skip any of the light panel (569 R13): which, and on what word, one reviewer named singly
        as `skip_part()` names it (659); nothing with none."""
        skippable = light.get("skippable") or []
        if len(skippable) == 1:
            return f", less the {skippable[0]} reviewer, if its builder's first report skips it with a reason"
        if not skippable:
            return ""
        return f", less any of {_listed(skippable)} its builder's first report skips with a reason"


    def skips_less(skippable: list[str]) -> str:
        """The build preview's light reviewers' tail where the builder may skip any of them, worded
        for one or for several as `skips_clause()` is; nothing with none."""
        if len(skippable) == 1:
            return f", less the {skippable[0]} reviewer, if its builder skips it"
        return f", less any of {_listed(skippable)} its builder skips" if skippable else ""
    '''
    assert old in s; s=s.replace(old,new)
    old2='''    less = f", less any of {_listed(skippable)} its builder skips" if skippable else ""
    '''
    assert old2 in s; s=s.replace(old2,'''    less = skips_less(skippable)
    ''')
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py tests/test_board.py tests/test_factory_depth.py && sed -n 2313,2335p plugins/factory/scripts/factory.py && uv run --group dev pytest -q tests/test_factory_depth.py::test_the_build_question_names_one_skippable_reviewer_singly 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
        if len(skippable) == 1:
            return f", less the {skippable[0]} reviewer, if its builder's first report skips it with a reason"
        if not skippable:
            return ""
        return f", less any of {_listed(skippable)} its builder's first report skips with a reason"


    def skips_less(skippable: list[str]) -> str:
        """The build preview's light reviewers' tail where the builder may skip any of them, worded
        for one or for several as `skips_clause()` is; nothing with none."""
        if len(skippable) == 1:
            return f", less the {skippable[0]} reviewer, if its builder skips it"
        return f", less any of {_listed(skippable)} its builder skips" if skippable else ""


    def run_clauses(start: dict, check: str | None, sensitive: list[str]) -> str:
        """The build gate's run clauses, from the gate to `stage: test`, as `build_question()` and
        `seed_question()` both ask them: each starts `, `, and the last ends with the `?`."""
    1 passed in 0.33s
    [This command modified 2 files you've previously read: tests/test_factory_depth.py, plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 36

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''    if len(skippable) == 1:
            return f", less the {skippable[0]} reviewer, if its builder's first report skips it with a reason"
        if not skippable:
            return ""
        return f", less any of {_listed(skippable)} its builder's first report skips with a reason"


    def skips_less(skippable: list[str]) -> str:
        """The build preview's light reviewers' tail where the builder may skip any of them, worded
        for one or for several as `skips_clause()` is; nothing with none."""
        if len(skippable) == 1:
            return f", less the {skippable[0]} reviewer, if its builder skips it"
        return f", less any of {_listed(skippable)} its builder skips" if skippable else ""
    '''
    new='''    if not skippable:
            return ""
        said = "its builder's first report skips"
        if len(skippable) == 1:
            return f", less the {skippable[0]} reviewer, if {said} it with a reason"
        return f", less any of {_listed(skippable)} {said} with a reason"
    '''
    assert old in s; s=s.replace(old,new)
    old2='''    less = skips_less(skippable)
    '''
    new2='''    less = (
            f", less the {skippable[0]} reviewer, if its builder skips it"
            if len(skippable) == 1
            else f", less any of {_listed(skippable)} its builder skips"
            if skippable
            else ""
        )
    '''
    assert old2 in s; s=s.replace(old2,new2)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py && uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_board.py tests/test_factory_depth.py && grep -n "less = (" -A8 plugins/factory/scripts/factory.py && uv run --group dev pytest -q tests/test_factory_depth.py::test_the_build_question_names_one_skippable_reviewer_singly 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 file left unchanged
    All checks passed!
    2394:    less = (
    2395-        f", less the {skippable[0]} reviewer, if its builder skips it"
    2396-        if len(skippable) == 1
    2397-        else f", less any of {_listed(skippable)} its builder skips"
    2398-        if skippable
    2399-        else ""
    2400-    )
    2401-    rounds = (
    2402-        f"Rounds: full, up to {start['rounds']} ({_listed(start['reviewers'])}); light, up to "
    1 passed in 0.25s
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 37

Command:
    python3 - <<'EOF'
    p='tests/test_factory_depth.py'
    s=open(p).read()
    reps=[
    ('''        "to 2 rounds, less any of behaviour its builder's first report skips with a reason, plus "
            "one docs-only round''','''        "to 2 rounds, less the behaviour reviewer, if its builder's first report skips it with a "
            "reason, plus one docs-only round'''),
    ('''        "to 2 rounds, less any of behaviour its builder's first report skips with a "
            "reason, plus''','''        "to 2 rounds, less the behaviour reviewer, if its builder's first report skips it "
            "with a reason, plus'''),
    ('''        "(code and behaviour, less any of behaviour its builder skips), plus one docs-only "''',
     '''        "(code and behaviour, less the behaviour reviewer, if its builder skips it), plus one "
            "docs-only "'''),
    ('''        "(or code and behaviour in up to 2 rounds, less any of behaviour its builder's first "
            "report skips with a reason, when the diff touches no" in out["details"]''',
     '''        "(or code and behaviour in up to 2 rounds, less the behaviour reviewer, if its builder's "
            "first report skips it with a reason, when the diff touches no" in out["details"]'''),
    ('''        "(or code and behaviour in up to 2 rounds, less any of behaviour its builder's first "
            "report skips with a reason, plus one docs-only round" in _question(root, capsys)''',
     '''        "(or code and behaviour in up to 2 rounds, less the behaviour reviewer, if its builder's "
            "first report skips it with a reason, plus one docs-only round" in _question(root, capsys)'''),
    ('''    assert "less any of" not in said and "less any of" not in _preview(root, capsys)["preview"]''',
     '''    assert ", less " not in said and ", less " not in _preview(root, capsys)["preview"]'''),
    ('''        assert "(or code and behaviour in up to 2 rounds, less any of behaviour its" in said, said''',
     '''        assert "(or code and behaviour in up to 2 rounds, less the behaviour reviewer" in said, said'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    sed -n 515,530p tests/test_factory_depth.py
Exit: 0
Output:
        """210 R6: the run the yes approves, from the same `start` output and base-branch check as
        the question: the gate, every role's model at each depth, each depth's rounds, `max_runs`."""
        config = '[commands]\ncheck = "./check.sh"\n\n[review]\nsensitive = ["src/auth/"]\n'
        out = _preview(_change(tmp_path, 1, "plan", config=config), capsys)
        lines = out["preview"].splitlines()
        assert lines[0] == "Gate: ./check.sh, on each build before any reviewer (up to 2 fixes a round)"
        assert lines[1] == (
            "Rounds: full, up to 3 (code, security, test and behaviour); light, up to 2 "
            "(code and behaviour, less the behaviour reviewer, if its builder skips it), plus one "
            "docs-only "
            "round; at most 29 agent runs"
        )
        for at, level in ((2, "full"), (3, "light")):
            assert lines[at] == _models_line(level, out)
        assert set(out["models_at"]["full"]) == set(factory.ROLES)
        assert len(lines) == 4

### Call 38

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/build/SKILL.md'
    s=open(p).read()
    old='''> <rounds> rounds (or <light reviewers> in up to <light rounds>, less any of <skippable> its
    > builder's first report skips with a reason, plus one docs-only round when the last keeps only doc
    > changes, when the diff touches no sensitive path), and, on a diff touching <ui paths>, the ui and'''
    new='''> <rounds> rounds (or <light reviewers> in up to <light rounds>, less the <skippable> reviewer, if
    > its builder's first report skips it with a reason, plus one docs-only round when the last keeps
    > only doc changes, when the diff touches no sensitive path), and, on a diff touching <ui paths>, the ui and'''
    assert old in s; s=s.replace(old,new)
    old2='''
    With a spec draft, or `upgraded`, it opens'''
    new2='''
    With several skippable reviewers, the light parenthesis says `less any of <skippable> its
    builder's first report skips with a reason` instead.

    With a spec draft, or `upgraded`, it opens'''
    assert s.count(old2)==1; s=s.replace(old2,new2)
    open(p,'w').write(s)
    p='tests/test_skills.py'
    s=open(p).read()
    old='''        "<light rounds>, less any of <skippable> its builder's first report skips with a reason, "
            "plus one'''
    new='''        "<light rounds>, less the <skippable> reviewer, if its builder's first report skips it "
            "with a reason, plus one'''
    assert old in s; s=s.replace(old,new)
    old='''    assert "Ask `start`'s `question` literally, as printed; never word your own." in question'''
    new='''    assert (
            "With several skippable reviewers, the light parenthesis says `less any of <skippable> its "
            "builder's first report skips with a reason` instead." in question
        )
        assert "Ask `start`'s `question` literally, as printed; never word your own." in question'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    sed -n 200,222p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    config names it (a `[commands] check`, `[review] sensitive` paths, a `[ui]` with `serve`, `shoot`
    and `paths`):

    > `Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command>
    > runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it in up to
    > <rounds> rounds (or <light reviewers> in up to <light rounds>, less the <skippable> reviewer, if
    > its builder's first report skips it with a reason, plus one docs-only round when the last keeps
    > only doc changes, when the diff touches no sensitive path), and, on a diff touching <ui paths>, the ui and
    > ux reviewers, which start <serve>, each left out of a round whose screenshots match the base's,
    > an arbiter weighs each round's findings, the approver decides,
    > its acceptance checks run before stage: test when every command is on the read-only list, at most
    > <max_runs> agent runs, agents in <mode>, all left uncommitted at stage: test?`

    With several skippable reviewers, the light parenthesis says `less any of <skippable> its
    builder's first report skips with a reason` instead.

    With a spec draft, or `upgraded`, it opens by asking to write the spec and offers `revise a
    requirement` too; with a `restart`, it sends the change back and names the archive and the round.
    For a seed group it opens the change first, every id, its tier, what it serves and where it came
    from, the GitHub issue a yes opens with `ids_from: github`, the worktree and the repo's

### Call 39

Command:
    uv run --group dev ruff format tests/ && uv run --group dev pytest -q tests/test_skills.py::test_the_build_verifies_before_rework_and_states_its_depths tests/test_factory_depth.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    218 files left unchanged
    ........................................................................ [ 75%]
    ........................                                                 [100%]
    96 passed in 15.90s

### Call 40

Command:
    grep -n 'if len(skippable) == 1:' plugins/factory/scripts/factory.py
Exit: 0
Output:
    2321:    if len(skippable) == 1:

### Call 41

Command:
    uv run --group dev pytest -q tests/test_factory_depth.py::test_the_build_question_names_one_skippable_reviewer_singly 2>&1 | grep -E "^E +Assert|failed|passed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: Run the factory on 008-reopen-drafts: the builder plans and builds it, the base branch's gate ./check.sh runs on each build before any reviewer (up to 2 fixes a round), code, security, test and behaviour review it in
    1 failed in 0.28s

### Call 42

Command:
    grep -n 'if len(skippable) == 1$' plugins/factory/scripts/factory.py
Exit: 0
Output:
    2396:        if len(skippable) == 1

### Call 43

Command:
    uv run --group dev pytest -q tests/test_factory_depth.py::test_the_build_question_names_one_skippable_reviewer_singly 2>&1 | grep -E "^E +Assert|failed|passed" | cut -c1-200 | head -3
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: Gate: ./check.sh, on each build before any reviewer (up to 2 fixes a round)
    1 failed in 0.26s

### Call 44

Command:
    uv run --group dev pytest -q tests/test_factory_depth.py::test_the_build_question_names_one_skippable_reviewer_singly 2>&1 | tail -1; grep -n "def _three\|def _repo\|light: bool\|light=" tests/test_train.py | head -30; grep -c "light=True" tests/test_train.py; grep -c "_three(" tests/test_train.py
Exit: 0
Output:
    1692:    root, trees = _three(tmp_path, check="true", n=2, light=True)
    1734:    root, trees = _three(tmp_path, check="true", n=2, light=True)
    2756:    root = _repo(tmp_path, check="true", light=True)
    2852:    root = _repo(tmp_path, check="true", light=True)
    3110:    root = _repo(tmp_path, check="true", light=True)
    3389:    root, trees = _three(tmp_path, check="true", n=2, light=True)
    3612:        root, trees = _three(tmp_path, check="true", light=True)
    3839:    root, trees = _three(tmp_path, check="true", n=2, light=True)
    3904:    root, trees = _three(tmp_path, check="true", light=True)
    7036:    root, trees = _three(tmp_path, check="true", light=True)
    7053:    root, trees = _three(other, check="true", n=2, light=True)
    7086:    root, trees = _three(other, check="true", light=True)
    7379:    root, trees = _three(b, check="true", n=2, light=True)
    7389:    root, trees = _three(b2, check="true", n=2, light=True)
    7449:    root = _repo(tmp_path, "true", light=True)
    8353:    root, trees = _three(tmp_path, check="true", n=n, light=True)
    8561:        root, trees = _three(where, check="true", n=2, light=True)
    8922:    root, trees = _three(other, check="true", light=True)
    21
    59

### Call 45

Command:
    sed -n 820,1060p tests/test_train.py; grep -n "LIGHT_PATH" tests/test_train.py | head
Exit: 0
Stages: 0 0
Output:
        return _git(root, "log", "--first-parent", "--format=%s", "main").splitlines()


    def _state_file(root: Path) -> Path:
        common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
        return Path(common) / factory.run_records.TRAIN_STATE


    # ---------------------------------------------------------- stacking and closing (R1, R9, R11, R19)


    @needs_uv
    def test_a_train_stacks_each_change_on_the_one_before(tmp_path, capsys, monkeypatch) -> None:
        """R1: change 1 goes onto the base branch's tip and change k onto stacked commit k−1, each
        rebased in its own worktree; `<trunk>..<k>` holds exactly changes 1..k's commits.
    896:    _reviewed(folder, light=config.exists() and LIGHT_PATH in config.read_text("utf-8"))
    902:LIGHT_PATH = "vault/**"
    903:LIGHT_LISTED = f"\n[review]\nsensitive = {json.dumps([LIGHT_PATH])}\n"
    4945:        tmp_path, build="true", when=when, sensitive=[*(sensitive or []), LIGHT_PATH]
    4976:    root = _build_repo(tmp_path, build=None, sensitive=[LIGHT_PATH])

### Call 46

Command:
    echo "SDLC_CPUS=$SDLC_CPUS"; grep -n "_repo(\|_three(" tests/*.py | grep -v "^tests/test_train.py" | grep -i "test_train\|from test_train\|import" | head; grep -rn "from test_train\|test_train import" tests/ | head
Exit: 0
Stages: 0 0
Output:
    SDLC_CPUS=1
    tests/test_train_lifecycle.py:52:    ready = _three(where, n=2)[0]
    tests/test_train_lifecycle.py:53:    begun = lifecycles.copy_repo(ready, where / "begun")
    tests/test_train_lifecycle.py:106:    root = lifecycles.copy_repo(made["begun" if state else "ready"], tmp_path / "host")
    tests/test_train_lifecycle.py:120:    root = lifecycles.copy_repo(made["begun"], tmp_path / "host")
    tests/test_train_lifecycle.py:194:        lifecycles.copy_repo(made["begun" if state else "ready"], root)
    tests/test_train_lifecycle.py:231:        lifecycles.copy_repo(made["ready" if begins else "begun"], root)
    tests/test_train_lifecycle.py:368:        lifecycles.copy_repo(made["begun" if state else "ready"], root)
    tests/test_train_lifecycle.py:33:from test_train import _three

### Call 47

Command:
    python3 - <<'EOF'
    import re
    p='tests/test_train.py'
    s=open(p).read()
    old='''def _repo(tmp_path: Path, check: str | None = None, light: bool = False) -> Path:
        """A scratch host on `main`; with `check`, its base branch names that `[commands] check`; with
        `light`, it lists a sensitive path no change here touches, so a run reviews at the light depth
        (`LIGHT_LISTED`)."""'''
    new='''def _repo(tmp_path: Path, check: str | None = None, light: bool = True) -> Path:
        """A scratch host on `main`; with `check`, its base branch names that `[commands] check`; with
        `light`, as most real runs are, it lists a sensitive path no change here touches, so a run
        reviews at the light depth (`LIGHT_LISTED`); a test that needs the full depth passes
        `light=False`."""'''
    assert old in s; s=s.replace(old,new)
    old='''    tmp_path: Path, check: str | None = None, n: int = 3, light: bool = False
    ) -> tuple[Path, list[Path]]:
        """A host with three ready changes (or the first `n`), each editing a file of its own; with
        `light`, each reviewed at the light depth (`_repo()`)."""'''
    new='''    tmp_path: Path, check: str | None = None, n: int = 3, light: bool = True
    ) -> tuple[Path, list[Path]]:
        """A host with three ready changes (or the first `n`), each editing a file of its own; with
        `light`, the default, each reviewed at the light depth (`_repo()`)."""'''
    assert old in s; s=s.replace(old,new)
    n0=s.count('light=True')
    s=s.replace(', light=True)',')')
    print(n0, s.count('light=True'))
    open(p,'w').write(s)
    EOF
    grep -n "light=True\|light" tests/test_train.py | head -20; grep -n "def \(test_\)" tests/test_train.py | wc -l
Exit: 0
Stages: 0 0
Output:
    831:    `light`, as most real runs are, it lists a sensitive path no change here touches, so a run
    832:    reviews at the light depth (`LIGHT_LISTED`); a test that needs the full depth passes
    833:    `light=False`."""
    841:    config += LIGHT_LISTED if light else ""
    897:    _reviewed(folder, light=config.exists() and LIGHT_PATH in config.read_text("utf-8"))
    901:# A sensitive path no change here touches: a run on a base branch listing it reviews at the light
    907:def _reviewed(folder: Path, light: bool = False) -> None:
    909:    `light`, the light depth's panel and those beside it, no security reviewer."""
    911:    for role in [r for r in REVIEWED if not (light and r == "security")]:
    1036:    tmp_path: Path, check: str | None = None, n: int = 3, light: bool = True
    1039:    `light`, the default, each reviewed at the light depth (`_repo()`)."""
    1040:    root = _repo(tmp_path, check, light)
    3838:    train under way; a rerun lands the batch. Two changes are enough for a step in flight and a
    3855:    assert ran == [trees[1].name], "the step in flight finished"
    4340:    with none) and its `checks`, each name and command as `sdlc.py preflight` gives them."""
    4465:    which `sdlc.py preflight` is stood in for to give; its train entry approved `APPROVED`."""
    4472:        factory.landing, "_preflight", lambda folder, tree: ({"checks": {"checks": current}}, "")
    7448:    behaviour reviewer reads it (651 R6); reviewed at the light depth, so the landing runs its own
    9869:    """`sdlc.py` as it is, but for `preflight`'s cases part, which says the diff of each change
         295

### Call 48

Command:
    time uv run --group dev pytest -q -n 1 tests/test_train.py tests/test_train_lifecycle.py -p no:cacheprovider 2>&1 | tail -40 > /tmp/659-train.log; tail -40 /tmp/659-train.log
Exit: 0
Output:
    Command did not complete within its 900s timeout and was moved to the background (ID: blliu4fbt). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-659-tidy-after-trimmed-reviews/5

### Call 49

Command:
    git grep -n "less any of\|its builder skips\|first report skips" -- ':!tests' ':!.sdlc/work' | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:2320:    said = "its builder's first report skips"
    plugins/factory/scripts/factory.py:2323:    return f", less any of {_listed(skippable)} {said} with a reason"
    plugins/factory/scripts/factory.py:2395:        f", less the {skippable[0]} reviewer, if its builder skips it"
    plugins/factory/scripts/factory.py:2397:        else f", less any of {_listed(skippable)} its builder skips"
    plugins/factory/skills/build/SKILL.md:209:> its builder's first report skips it with a reason, plus one docs-only round when the last keeps
    plugins/factory/skills/build/SKILL.md:217:With several skippable reviewers, the light parenthesis says `less any of <skippable> its
    plugins/factory/skills/build/SKILL.md:218:builder's first report skips with a reason` instead.

### Call 50

Command:
    git grep -n "less any of\|skips with a reason" -- tests evals plugins/factory/evals 2>/dev/null | grep -v "test_factory_depth\|test_skills" | head
Exit: 0
Stages: 0 1 0
Output:
    (Bash completed with no output)

### Call 51

Command:
    for i in $(seq 120); do test -s /tmp/659-train.log && break; sleep 5; done; cat /tmp/659-train.log
Exit: 0
Output:
    >       assert not [r for r in readings if r["next"] == "eject"], "no loop halt"
    E       AssertionError: no loop halt
    E       assert not [{'under_way': True, 'next': 'eject', 'change': '003-cc', 'worktree': '<tmp>/pytest-of-<user>/pytest-3683/popen-gw0/test_a_red_tip_after_a_pair_ru0/host/.claude/worktr

    tests/test_train.py:9755: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_train_resolution_is_reviewed_before_it_closes
    FAILED tests/test_train.py::test_a_gate_ejected_resolution_is_replayed_on_the_next_stack
    FAILED tests/test_train.py::test_train_run_starts_a_rounds_reviewers_together
    FAILED tests/test_train.py::test_train_patch_opens_only_what_the_reading_names
    FAILED tests/test_train.py::test_an_empty_gate_round_gates_again - AssertionE...
    FAILED tests/test_train.py::test_a_fourth_round_stops_the_train - AssertionEr...
    FAILED tests/test_train.py::test_each_loop_stops_the_train - AssertionError: ...
    FAILED tests/test_train.py::test_a_put_back_that_cannot_carry_them_refuses - ...
    FAILED tests/test_train.py::test_a_put_back_carries_done_and_left_rounds_together
    FAILED tests/test_train.py::test_the_same_evidence_red_after_the_round_bisects
    FAILED tests/test_train.py::test_an_addition_with_a_signal_is_proposed_for_the_next_landing
    FAILED tests/test_train.py::test_a_joined_change_refused_at_its_commit_leaves_the_train
    FAILED tests/test_train.py::test_a_red_tip_after_a_pair_runs_the_upper_round_again
    13 failed, 530 passed, 1 skipped in 946.67s (0:15:46)

### Call 52

Command:
    for t in test_a_train_resolution_is_reviewed_before_it_closes test_a_gate_ejected_resolution_is_replayed_on_the_next_stack test_train_run_starts_a_rounds_reviewers_together test_train_patch_opens_only_what_the_reading_names test_an_empty_gate_round_gates_again test_a_fourth_round_stops_the_train test_each_loop_stops_the_train test_a_put_back_that_cannot_carry_them_refuses test_a_put_back_carries_done_and_left_rounds_together test_the_same_evidence_red_after_the_round_bisects test_an_addition_with_a_signal_is_proposed_for_the_next_landing test_a_joined_change_refused_at_its_commit_leaves_the_train test_a_red_tip_after_a_pair_runs_the_upper_round_again; do s=$(grep -n "^def $t" tests/test_train.py | cut -d: -f1); echo "== $t $s"; awk -v s=$s 'NR>s && /^def |^@/ {exit} NR>s && /_repo\(|_three\(|_[a-z_]+\(tmp_path|\(root, capsys\)/ {print NR": "$0}' tests/test_train.py | head -6; done
Exit: 0
Output:
    7260:     root = _narrow(tmp_path, f"test ! -f bad.txt || test -f {flag.as_posix()}")
    == test_a_fourth_round_stops_the_train 7304
    7309:     root = _narrow(tmp_path, "test ! -f bad.txt")
    == test_each_loop_stops_the_train 7363
    7380:     root, trees = _three(b, check="true", n=2)
    7390:     root, trees = _three(b2, check="true", n=2)
    == test_a_put_back_that_cannot_carry_them_refuses 7561
    7566:     root = _narrow(tmp_path, SAYS_FAIL)
    == test_a_put_back_carries_done_and_left_rounds_together 7729
    7733:     root = _narrow(tmp_path, "test ! -f bad.txt")
    == test_the_same_evidence_red_after_the_round_bisects 8852
    8855:     root, trees = _red_saying(tmp_path)
    == test_an_addition_with_a_signal_is_proposed_for_the_next_landing 9058
    9065:     root, trees, names = _of_two(tmp_path, capsys, config='\n[review]\nsensitive = ["cc.txt"]\n')
    9066:     fake_claude(tmp_path, monkeypatch, {"marshal": {"reply": _ruling_adding("003")}})
    9067:     code, out, err = _loop(root, capsys)
    == test_a_joined_change_refused_at_its_commit_leaves_the_train 9204
    9209:     root, trees, names = _of_two(tmp_path, capsys, config='\n[review]\nsensitive = ["dd.txt"]\n')
    == test_a_red_tip_after_a_pair_runs_the_upper_round_again 9722
    9727:     root, trees = _two_faults(tmp_path)

### Call 53

Command:
    for h in _conflicting _sensitive_bad _narrow _red_saying _of_two _two_faults; do s=$(grep -n "^def $h(" tests/test_train.py | cut -d: -f1); echo "== $h $s uses: $(grep -c "$h(" tests/test_train.py)"; sed -n "${s},$((s+14))p" tests/test_train.py | grep -n "def \|_repo(\|_three(\|\"\"\"\|light" ; done
Exit: 0
Output:
    15:    """581 R10: a round opened for a red that ends `done` changing nothing outside the change
    == _red_saying 8672 uses: 6
    1:def _red_saying(where: Path, cc: dict | None = None) -> tuple[Path, list[Path]]:
    2:    """`_red_middle()` with a check that says what it refuses (`FAIL bad.txt`), the red tip's
    3:    output the marshal quotes; `cc` is what change 3 writes."""
    4:    root = _repo(where, SAYS_FAIL)
    == _of_two 8944 uses: 10
    1:def _of_two(tmp_path: Path, capsys, by: str = "person", config: str | None = None) -> tuple:
    2:    """A train of two begun `by`, with the base branch's `config` appended to its own first,
    3:    then a third change, 003, become ready since: the root, the three worktrees, their names."""
    4:    root, trees = _three(tmp_path, check="true", n=2)
    14:def _adds(readings: list[dict]) -> list[dict]:
    15:    """Every addition the readings settled, as `{change, outcome}`."""
    == _two_faults 9272 uses: 17
    1:def _two_faults(where: Path, check: str = SAYS_EACH, **edits) -> tuple[Path, list[Path]]:
    2:    """Three ready changes: 001-aa adds bad-a.txt and 003-cc bad-b.txt, each a file the check
    3:    refuses on a line of its own; 002-bb touches neither. `edits` replaces a slug's files."""
    4:    root = _repo(where, check)
    13:def _own_fix(tree: Path, folder: Path, k: int, reading: dict) -> str:
    14:    """A builder that removes the one file its own change added, and says it fixed it."""

### Call 54

Command:
    sed -n 1755,1760p tests/test_train.py; sed -n 7096,7112p tests/test_train.py; sed -n 7240,7252p tests/test_train.py; sed -n 8672,8676p tests/test_train.py; sed -n 8944,8956p tests/test_train.py; sed -n 9272,9276p tests/test_train.py
Exit: 0
Output:
        root = _repo(where, SAYS_FAIL)
        trees = [
    def _of_two(tmp_path: Path, capsys, by: str = "person", config: str | None = None) -> tuple:
        """A train of two begun `by`, with the base branch's `config` appended to its own first,
        then a third change, 003, become ready since: the root, the three worktrees, their names."""
        root, trees = _three(tmp_path, check="true", n=2)
        if config:
            path = root / ".sdlc" / "config.toml"
            path.write_text(path.read_text(encoding="utf-8") + config, encoding="utf-8")
            _git(root, "commit", "-qam", "the base's config")
        _begin(root, capsys, by)
        trees.append(_ready(root, "cc", {"cc.txt": "cc\n"}))
        return root, trees, [t.name for t in trees]


    def _two_faults(where: Path, check: str = SAYS_EACH, **edits) -> tuple[Path, list[Path]]:
        """Three ready changes: 001-aa adds bad-a.txt and 003-cc bad-b.txt, each a file the check
        refuses on a line of its own; 002-bb touches neither. `edits` replaces a slug's files."""
        root = _repo(where, check)
        files = {

### Call 55

Command:
    grep -n "_of_two(" tests/test_train.py; grep -n "config.toml" tests/test_train.py | head -40
Exit: 0
Stages: 0 0
Output:
    4694:    config = tree / ".sdlc" / "config.toml"
    5274:        _commit(root, {".sdlc/config.toml": '[commands]\ncheck = "true"\nbuild = "true"\n'},
    5407:    _commit(root, {".sdlc/config.toml": config}, "the gates")
    5463:    _commit(root, {".sdlc/config.toml": config}, "the gates")
    5491:    _commit(root, {".sdlc/config.toml": config, "aa.txt": "before\n"}, "the gates")
    5630:    _commit(root, {".sdlc/config.toml": config, ".gitignore": ignore}, "the gates")
    5724:    _commit(root, {".sdlc/config.toml": config}, "the gates")
    5760:    aa = _ready(root, "aa", {"aa.txt": "aa\n", ".sdlc/config.toml": own})
    5795:    _commit(root, {".sdlc/config.toml": config}, "the gates")
    5820:    _commit(root, {".sdlc/config.toml": config}, "the gates")
    5853:    _commit(root, {".sdlc/config.toml": config}, "the gates")
    5855:    aa = _ready(root, "aa", {"aa.txt": "aa\n", ".sdlc/config.toml": own})
    6183:    why = "main's .sdlc/config.toml names no [commands] check"
    6964:    (root / ".sdlc" / "config.toml").write_text('[git]\nland = "pr"\n', encoding="utf-8")
    7100:    config = root / ".sdlc" / "config.toml"
    7244:    config = root / ".sdlc" / "config.toml"
    8263:    (root / ".sdlc" / "config.toml").write_text(
    8856:    config = root / ".sdlc" / "config.toml"
    8949:        path = root / ".sdlc" / "config.toml"
    9728:    config = root / ".sdlc" / "config.toml"

### Call 56

Command:
    sed -n 8852,8866p tests/test_train.py; sed -n 9722,9736p tests/test_train.py; sed -n 3866,3880p tests/test_train.py
Exit: 0
Output:
        def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
            if tree.name == names[2] and k == 1:
                return _claiming(tree, folder, k, reading).replace("bad.txt", "bad-b.txt")
            if tree.name == names[2]:  # the rerun claims nothing, so a loop can't halt what follows
    def test_train_run_starts_a_rounds_reviewers_together(tmp_path, capsys, monkeypatch) -> None:
        """147 R10: a resolved conflict's landing round needs every reviewer at the run's depth; the
        loop starts their sessions together, so each starts before any ends. Its pool fits them all
        (355: a pool of 24 keeps 7 slots for agents), whatever this machine's cores."""
        root = _repo(tmp_path, "true")
        (root / ".sdlc" / "factory.toml").write_text("[machine]\nslots = 24\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "machine.slots = 24")
        trees = [_ready(root, "first", {"README.md": "first's one\ntwo\nthree\n"}),
                 _ready(root, "second", {"README.md": "second's one\ntwo\nthree\n"})]  # fmt: skip
        second = trees[1].name
        resolved = {"README.md": "first's one, and second's\ntwo\nthree\n"}
        plan = {f"{second}:resolver": {"write": resolved}}
        for role in REVIEWED:
            plan[f"{second}:reviewer-{role}"] = {"sleep": 1}

### Call 57

Command:
    grep -n "_sensitive_bad(" tests/test_train.py; uv run --group dev pytest -q -n 1 -p no:cacheprovider tests/test_train.py -k "test_a_train_resolution_is_reviewed_before_it_closes or test_a_gate_ejected_resolution_is_replayed_on_the_next_stack or test_train_run_starts_a_rounds_reviewers_together or test_train_patch_opens_only_what_the_reading_names or test_an_empty_gate_round_gates_again or test_a_fourth_round_stops_the_train or test_each_loop_stops_the_train or test_a_put_back_that_cannot_carry_them_refuses or test_a_put_back_carries_done_and_left_rounds_together or test_the_same_evidence_red_after_the_round_bisects or test_an_addition_with_a_signal_is_proposed_for_the_next_landing or test_a_joined_change_refused_at_its_commit_leaves_the_train or test_a_red_tip_after_a_pair_runs_the_upper_round_again" 2>&1 | grep -E "^FAILED|passed|failed"
Exit: 0
Stages: 1 0
Output:
    7097:def _sensitive_bad(tmp_path: Path) -> tuple[Path, list[Path]]:
    7121:    root, trees = _sensitive_bad(tmp_path)
    FAILED tests/test_train.py::test_a_train_resolution_is_reviewed_before_it_closes
    FAILED tests/test_train.py::test_a_gate_ejected_resolution_is_replayed_on_the_next_stack
    FAILED tests/test_train.py::test_train_run_starts_a_rounds_reviewers_together
    FAILED tests/test_train.py::test_train_patch_opens_only_what_the_reading_names
    FAILED tests/test_train.py::test_an_addition_with_a_signal_is_proposed_for_the_next_landing
    FAILED tests/test_train.py::test_a_joined_change_refused_at_its_commit_leaves_the_train
    6 failed, 7 passed in 82.61s (0:01:22)

### Call 58

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    reps=[
    ('''    """`_red_middle()`, its base branch naming `bad.txt` a sensitive path, so the terms the
        landing shows hold one."""
        root = _repo(tmp_path, "test ! -f bad.txt")''',
    '''    """`_red_middle()`, its base branch naming `bad.txt` a sensitive path, so the terms the
        landing shows hold one: its own `[review]` list, in place of the light listing."""
        root = _repo(tmp_path, "test ! -f bad.txt", light=False)'''),
    ('''def _of_two(tmp_path: Path, capsys, by: str = "person", config: str | None = None) -> tuple:
        """A train of two begun `by`, with the base branch's `config` appended to its own first,
        then a third change, 003, become ready since: the root, the three worktrees, their names."""
        root, trees = _three(tmp_path, check="true", n=2)''',
    '''def _of_two(
        tmp_path: Path, capsys, by: str = "person", config: str | None = None, light: bool = True
    ) -> tuple:
        """A train of two begun `by`, with the base branch's `config` appended to its own first,
        then a third change, 003, become ready since: the root, the three worktrees, their names; a
        `config` with a `[review]` table of its own passes `light=False`."""
        root, trees = _three(tmp_path, check="true", n=2, light=light)'''),
    ('''_of_two(tmp_path, capsys, config='\\n[review]\\nsensitive = ["cc.txt"]\\n')''',
     '''_of_two(
            tmp_path, capsys, config='\\n[review]\\nsensitive = ["cc.txt"]\\n', light=False
        )'''),
    ('''_of_two(tmp_path, capsys, config='\\n[review]\\nsensitive = ["dd.txt"]\\n')''',
     '''_of_two(
            tmp_path, capsys, config='\\n[review]\\nsensitive = ["dd.txt"]\\n', light=False
        )'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    grep -n "def test_a_train_resolution_is_reviewed_before_it_closes\|def test_a_gate_ejected_resolution_is_replayed" -A14 tests/test_train.py | grep -n "\"\"\"\|_conflicting\|REVIEWED\|security\|missing"
Exit: 0
Stages: 0 0
Output:
    2:1779-    """R4: a stack conflict resolved in change 2 is reviewed by every reviewer at its depth after
    3:1780-    the tip's gate passes; `land --close` refuses it while that review is missing."""
    4:1781-    root, trees = _conflicting(tmp_path)
    10:1787-    assert last["change"] == trees[1].name and set(last["verdict"]["missing"]) == set(REVIEWED), (
    18:1890-    """289 R6, R7: a change the gate ejected lands again over the same conflict: its kept
    21:1893-    missing resolver's report.
    24:1896-    status clean (folded in by 416)."""
    27:1899-    root, trees = _conflicting(tmp_path, check=_red_while(flag))

### Call 59

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    reps=[
    ('''def _conflicting(
        tmp_path: Path, check: str | None = "true", tier2: bool = False, extra: dict | None = None
    ) -> tuple[Path, list[Path]]:
        """Two ready changes that edit README's first line: stacking the second conflicts. `extra` is
        more the second writes, which merges without a conflict."""
        root = _repo(tmp_path, check)''',
    '''def _conflicting(
        tmp_path: Path,
        check: str | None = "true",
        tier2: bool = False,
        extra: dict | None = None,
        light: bool = True,
    ) -> tuple[Path, list[Path]]:
        """Two ready changes that edit README's first line: stacking the second conflicts. `extra` is
        more the second writes, which merges without a conflict; `light` as `_repo()` takes it."""
        root = _repo(tmp_path, check, light)'''),
    ('''    the tip's gate passes; `land --close` refuses it while that review is missing."""
        root, trees = _conflicting(tmp_path)''',
    '''    the tip's gate passes; `land --close` refuses it while that review is missing."""
        root, trees = _conflicting(tmp_path, light=False)'''),
    ('''    root, trees = _conflicting(tmp_path, check=_red_while(flag))''',
    '''    root, trees = _conflicting(tmp_path, check=_red_while(flag), light=False)'''),
    ('''    (355: a pool of 24 keeps 7 slots for agents), whatever this machine's cores."""
        root = _repo(tmp_path, "true")''',
    '''    (355: a pool of 24 keeps 7 slots for agents), whatever this machine's cores."""
        root = _repo(tmp_path, "true", light=False)'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format tests/test_train.py && uv run --group dev ruff check tests/test_train.py && uv run --group dev pytest -q -n 1 -p no:cacheprovider tests/test_train.py -k "test_a_train_resolution_is_reviewed_before_it_closes or test_a_gate_ejected_resolution_is_replayed_on_the_next_stack or test_train_run_starts_a_rounds_reviewers_together or test_train_patch_opens_only_what_the_reading_names or test_an_addition_with_a_signal_is_proposed_for_the_next_landing or test_a_joined_change_refused_at_its_commit_leaves_the_train" 2>&1 | grep -E "^FAILED|^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 32, in <module>
    AssertionError:     root, trees = _conflicting(tmp_path, check=_red_while(flag))
    1 file left unchanged
    All checks passed!
    E       AssertionError: {'under_way': True, 'next': 'review', 'change': '002-second', 'worktree': '/private/var/folders/77/7hp7dyv131s3j_27813...gn/T/pytest-of-<term>/pytest-3755/popen-gw0/test_a_train_resolution_is_rev0/host/.claude/wor
    E       assert ('002-second' == '002-second'
    E
    E           002-second and {'behaviour', 'code', 'docs'} == {'behaviour',...rity', 'test'}
    E
    E         Extra items in the right set:
    E         'test'
    E         'security'
    E         Use -v to get more diff)
    E       AssertionError: {'change': '002-second', 'round': 2, 'reviews': {}, 'missing': ['code', 'behaviour', 'docs'], ...}

### Call 60

Command:
    grep -n "_conflicting(tmp_path, check=_red_while(flag))\|^def _conflicting\|root = _repo(tmp_path, \"true\")$" tests/test_train.py
Exit: 75
Output:
    659-tidy-after-trimmed-reviews: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 61

Command:
    grep -n "_conflicting(tmp_path, check=_red_while(flag))\|^def _conflicting\|root = _repo(tmp_path, \"true\")$" tests/test_train.py
Exit: 0
Output:
    1937:    root, trees = _conflicting(tmp_path, check=_red_while(flag))
    1970:    root, trees = _conflicting(tmp_path, check=_red_while(flag))
    2094:    root = _repo(tmp_path, "true")
    2385:    root = _repo(tmp_path, "true")
    2407:    root = _repo(tmp_path, "true")
    2663:    root = _repo(tmp_path, "true")
    3455:    root = _repo(tmp_path, "true")
    3477:    root = _repo(tmp_path, "true")
    3495:    root = _repo(tmp_path, "true")
    3515:    root = _repo(tmp_path, "true")
    3541:    root = _repo(tmp_path, "true")
    3574:    root = _repo(tmp_path, "true")
    3586:    root = _repo(tmp_path, "true")
    3662:    root = _repo(tmp_path, "true")
    3871:    root = _repo(tmp_path, "true")
    7451:    root = _repo(tmp_path, "true")
    8263:    root = _repo(tmp_path, "true")
    9015:    root = _repo(tmp_path, "true")
    9054:    root = _repo(tmp_path, "true")
    9239:    root = _repo(tmp_path, "true")

### Call 62

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    lines=open(p).read().split('\n')
    assert lines[1898].strip()=="root, trees = _conflicting(tmp_path, check=_red_while(flag))"
    lines[1898]=lines[1898].replace("_red_while(flag))","_red_while(flag), light=False)")
    assert lines[3870].strip()=='root = _repo(tmp_path, "true")'
    lines[3870]=lines[3870].replace('"true")','"true", light=False)')
    s='\n'.join(lines)
    reps=[
    ('''def _conflicting(
        tmp_path: Path, check: str | None = "true", tier2: bool = False, extra: dict | None = None
    ) -> tuple[Path, list[Path]]:
        """Two ready changes that edit README's first line: stacking the second conflicts. `extra` is
        more the second writes, which merges without a conflict."""
        root = _repo(tmp_path, check)''',
    '''def _conflicting(
        tmp_path: Path,
        check: str | None = "true",
        tier2: bool = False,
        extra: dict | None = None,
        light: bool = True,
    ) -> tuple[Path, list[Path]]:
        """Two ready changes that edit README's first line: stacking the second conflicts. `extra` is
        more the second writes, which merges without a conflict; `light` as `_repo()` takes it."""
        root = _repo(tmp_path, check, light)'''),
    ('''    the tip's gate passes; `land --close` refuses it while that review is missing."""
        root, trees = _conflicting(tmp_path)''',
    '''    the tip's gate passes; `land --close` refuses it while that review is missing."""
        root, trees = _conflicting(tmp_path, light=False)'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format tests/test_train.py && uv run --group dev ruff check tests/test_train.py && git diff --stat
Exit: 0
Output:
    1 file left unchanged
    All checks passed!
     plugins/factory/scripts/factory.py    | 16 ++++--
     plugins/factory/skills/build/SKILL.md | 12 +++--
     tests/test_board.py                   | 22 ++++++++
     tests/test_factory_depth.py           | 48 +++++++++++++-----
     tests/test_skills.py                  |  8 ++-
     tests/test_train.py                   | 95 ++++++++++++++++++++---------------
     6 files changed, 139 insertions(+), 62 deletions(-)
    [This command modified 1 file you've previously read: tests/test_train.py. Call Read before editing.]

### Call 63

Command:
    uv run --group dev pytest -q -n 1 -p no:cacheprovider tests/test_train.py -k "test_a_train_resolution_is_reviewed_before_it_closes or test_a_gate_ejected_resolution_is_replayed_on_the_next_stack or test_train_run_starts_a_rounds_reviewers_together or test_train_patch_opens_only_what_the_reading_names or test_an_addition_with_a_signal_is_proposed_for_the_next_landing or test_a_joined_change_refused_at_its_commit_leaves_the_train" 2>&1 | grep -E "^FAILED|^E  |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    6 passed in 31.65s

### Call 64

Command:
    sh -ec "$(awk '/^```sh/{f=1;next}/^```/{f=0}f' .sdlc/work/659-tidy-after-trimmed-reviews/checks.md)"; echo exit=$?
Exit: 0
Output:
    exit=0

### Call 65

Command:
    grep -n "^def _repo" tests/test_train.py
Exit: 0
Output:
    829:def _repo(tmp_path: Path, check: str | None = None, light: bool = True) -> Path:

### Call 66

Command:
    sh -ec "$(awk '/^```sh/{f=1;next}/^```/{f=0}f' .sdlc/work/659-tidy-after-trimmed-reviews/checks.md)"; echo exit=$?
Exit: 0
Output:
    exit=1

### Call 67

Command:
    sh -ec "$(awk '/^```sh/{f=1;next}/^```/{f=0}f' .sdlc/work/659-tidy-after-trimmed-reviews/checks.md)"; echo exit=$?; git diff --quiet HEAD -- tests/test_train.py; git status --short
Exit: 0
Output:
    exit=0
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M tests/test_board.py
     M tests/test_factory_depth.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/659-tidy-after-trimmed-reviews/

### Call 68

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 659 > /tmp/659-check.log 2>&1; echo exit=$? >> /tmp/659-check.log; tail -30 /tmp/659-check.log
Exit: none (it ran in the background)
Output:
    Command running in background with ID: b09iuhzp4. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-659-tidy-after-trimmed-reviews/5f8f7315-d7f0-4b67-93e8-a7e8b3c2b368/tasks/b09iuh

### Call 69

Command:
    for i in $(seq 170); do grep -q "^exit=" /tmp/659-check.log 2>/dev/null && break; sleep 5; done; tail -30 /tmp/659-check.log
Exit: 0
Output:
    tests/test_skills.py:1904: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    1 failed, 7 passed, 724 deselected in 1.51s
    The remote gate couldn't run: the static tests are red here, so the remote wasn't started. The gate to run here: ./check.sh --round.
    659-tidy-after-trimmed-reviews: [commands] round_remote couldn't run (exit 75), so [commands] check runs here
    E501 Line too long (106 > 100)
       --> tests/test_factory_depth.py:419:101
        |
    417 |         "security, test and behaviour review it in up to 3 rounds (or code and behaviour in up "
    418 |         "to 2 rounds, less the behaviour reviewer, if its builder's first report skips it with a "
    419 |         "reason, plus one docs-only round when the last keeps only doc changes, when the diff touches no "
        |                                                                                                     ^^^^^^
    420 |         "sensitive path), " + TAIL
    421 |     )
        |

    Found 1 error.
    exit=1

### Call 70

Command:
    git show HEAD:plugins/factory/skills/build/SKILL.md | wc -c; wc -c < plugins/factory/skills/build/SKILL.md; git diff plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
     > runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it in up to
    -> <rounds> rounds (or <light reviewers> in up to <light rounds>, less any of <skippable> its
    -> builder's first report skips with a reason, plus one docs-only round when the last keeps only doc
    -> changes, when the diff touches no sensitive path), and, on a diff touching <ui paths>, the ui and
    -> ux reviewers, which start <serve>, each left out of a round whose screenshots match the base's,
    +> <rounds> rounds (or <light reviewers> in up to <light rounds>, less the <skippable> reviewer, if
    +> its builder's first report skips it with a reason, plus one docs-only round when the last keeps
    +> only doc changes, when the diff touches no sensitive path), and, on a diff touching <ui paths>,
    +> the ui and ux reviewers, which start <serve>, each left out of a round whose screenshots match the
    +> base's,
     > an arbiter weighs each round's findings, the approver decides,
     > its acceptance checks run before stage: test when every command is on the read-only list, at most
     > <max_runs> agent runs, agents in <mode>, all left uncommitted at stage: test?`

    +With several skippable reviewers, the light parenthesis says `less any of <skippable> its
    +builder's first report skips with a reason` instead.
    +
     With a spec draft, or `upgraded`, it opens by asking to write the spec and offers `revise a
     requirement` too; with a `restart`, it sends the change back and names the archive and the round.
     For a seed group it opens the change first, every id, its tier, what it serves and where it came

### Call 71

Command:
    grep -n "def light_reviewers" -A22 plugins/factory/scripts/factory.py
Exit: 0
Output:
    1500-    only when the full depth runs it too, in `REVIEWERS` order. No test reviewer at either tier
    1501-    (651 R9): it caught nothing at the light depth."""
    1502-    light = cfg["light"]
    1503-    if light.get("chosen"):
    1504-        return list(light["reviewers"])
    1505-    wanted = {*light["reviewers"], *({"behaviour"} & set(cfg["reviewers"]))}
    1506-    return [r for r in run_records.REVIEWERS if r in wanted]
    1507-
    1508-
    1509-def skippable_reviewers(cfg: dict, tier: int | None) -> list[str]:
    1510-    """The light panel's reviewers a run's builder may leave out (569): `light_reviewers()` less
    1511-    its floor, `[light] reviewers` as `cfg` resolves it, so none once a host set the list, and
    1512-    never a reviewer that joins by its own rule (`JOINING`), which neither list holds."""
    1513-    floor = set(cfg["light"]["reviewers"])
    1514-    return [r for r in light_reviewers(cfg, tier) if r not in floor]
    1515-
    1516-
    1517-def light_fields(cfg: dict, tier: int | None) -> dict:
    1518-    """`start`'s `light` for a change at `tier`: `[light]` as `cfg` resolves it, its `reviewers`
    1519-    as `depth()` will expect them and the `skippable` ones (569 R13), which the run's digest

### Call 72

Command:
    python3 - <<'EOF'
    p='tests/test_skills.py'
    s=open(p).read()
    old='''    assert (
            "With several skippable reviewers, the light parenthesis says `less any of <skippable> its "
            "builder's first report skips with a reason` instead." in question
        )
    '''
    assert old in s; s=s.replace(old,''); open(p,'w').write(s)
    p='tests/test_factory_depth.py'
    s=open(p).read()
    old='''        "to 2 rounds, less the behaviour reviewer, if its builder's first report skips it with a "
            "reason, plus one docs-only round when the last keeps only doc changes, when the diff touches no "
            "sensitive path), " + TAIL'''
    new='''        "to 2 rounds, less the behaviour reviewer, if its builder's first report skips it with a "
            "reason, plus one docs-only round when the last keeps only doc changes, when the diff "
            "touches no sensitive path), " + TAIL'''
    assert old in s; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    wc -c < plugins/factory/skills/build/SKILL.md; uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1; uv run --group dev pytest -q -p no:cacheprovider tests/test_skills.py tests/test_factory_depth.py tests/test_board.py::test_a_closed_landing_card_keeps_the_review_it_left_out 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
       31774
    All checks passed!
    523 files already formatted
    .............                                                            [100%]
    805 passed in 31.13s
    [This command modified 2 files you've previously read: tests/test_factory_depth.py, tests/test_skills.py. Call Read before editing.]

### Call 73

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 659 > /tmp/659-check.log 2>&1; echo exit=$? >> /tmp/659-check.log; tail -15 /tmp/659-check.log
Exit: 75
Output:
    659-tidy-after-trimmed-reviews: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 74

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 659 > /tmp/659-check.log 2>&1; echo exit=$? >> /tmp/659-check.log; tail -15 /tmp/659-check.log
Exit: none (it ran in the background)
Output:
    Command running in background with ID: beo9zzllp. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-659-tidy-after-trimmed-reviews/5f8f7315-d7f0-4b67-93e8-a7e8b3c2b368/tasks/beo9zz

### Call 75

Command:
    for i in $(seq 170); do grep -q "^exit=" /tmp/659-check.log 2>/dev/null && break; sleep 5; done; tail -15 /tmp/659-check.log
Exit: 0
Output:
    The remote gate couldn't run: the static tests are red here, so the remote wasn't started. The gate to run here: ./check.sh --round.
    659-tidy-after-trimmed-reviews: [commands] round_remote couldn't run (exit 75), so [commands] check runs here
    E501 Line too long (106 > 100)
       --> tests/test_factory_depth.py:419:101
        |
    417 |         "security, test and behaviour review it in up to 3 rounds (or code and behaviour in up "
    418 |         "to 2 rounds, less the behaviour reviewer, if its builder's first report skips it with a "
    419 |         "reason, plus one docs-only round when the last keeps only doc changes, when the diff touches no "
        |                                                                                                     ^^^^^^
    420 |         "sensitive path), " + TAIL
    421 |     )
        |

    Found 1 error.
    exit=1

### Call 76

Command:
    sed -n 417,421p tests/test_factory_depth.py; ls -la /tmp/659-check.log; date
Exit: 0
Output:
            "security, test and behaviour review it in up to 3 rounds (or code and behaviour in up "
            "to 2 rounds, less the behaviour reviewer, if its builder's first report skips it with a "
            "reason, plus one docs-only round when the last keeps only doc changes, when the diff "
            "touches no sensitive path), " + TAIL
        )
    -rw-r--r--@ 1 <term>  wheel  98 28 Dec 18:22 /tmp/659-check.log
    Mon 28 Dec 2026 18:22:52 PST

### Call 77

Command:
    for i in $(seq 170); do grep -q "^exit=" /tmp/659-check.log 2>/dev/null && break; sleep 5; done; tail -15 /tmp/659-check.log
Exit: 0
Output:
    Plugin directory checks for <path-to-clone>/.claude/worktrees/659-tidy-after-trimmed-reviews/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    659-tidy-after-trimmed-reviews: the remote gate warns: the gate mirror's Actions budget runs out in about 0.9 days, on 2026-12-29, before the month resets on 2027-01-01: raising it by $116 would carry it there
    exit=0

### Call 78

Command:
    grep -E "passed|failed|remote" /tmp/659-check.log | head
Exit: 0
Stages: 0 0
Output:
    659-tidy-after-trimmed-reviews: weighed check 662.7s here, round_remote 80.9s overhead, so remote
    8 passed, 724 deselected in 1.35s
    Remote gate passed: run 52275077476
    ✔ Validation passed
    ✔ Validation passed
    659-tidy-after-trimmed-reviews: the remote gate warns: the gate mirror's Actions budget runs out in about 0.9 days, on 2026-12-29, before the month resets on 2027-01-01: raising it by $116 would carry it there

