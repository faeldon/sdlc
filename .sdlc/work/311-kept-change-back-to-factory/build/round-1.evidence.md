# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9cc6ec4f-ff7c-413a-a557-04c93662a796
Task: build

### Call 1

Command:
    ls .sdlc/work/311-kept-change-back-to-factory && cat .sdlc/work/311-kept-change-back-to-factory/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      - `test_a_kept_landing_round_points_back_to_the_factory`
      - `test_only_a_kept_change_goes_back_to_the_factory`
      - `test_a_kept_change_lands_through_a_fix_at_its_next_landing`
      - `test_a_landing_fix_is_said_in_the_commit`
      - `test_land_sends_a_kept_change_back_to_its_builder`
    - `uv run --group dev pytest -q -m portable` passes (the Windows job's share).
    - The person's checks, which need paid agent sessions:
      1. In a host or a scratch repo, land a factory change whose landing review keeps a small change. Check that the loop's stop and the board say to rerun `/sdlc-factory:land NNN` and answer `yes, with a change`.
      2. Rerun the landing and check that the question is asked, not passed by itself, and that the preview shows the kept lines and the offer.
      3. Accept the offer and check that the builder makes the fix, the tip is gated, every reviewer reads it, the change lands, and `git log` shows the `Fixed while landing` paragraph above `Sdlc-Landed:`.

    Boundaries:
    - **Always:** the kept stop names the factory's way on unless a fix was already tried; the offer comes from `verified.md` through the script; a fix goes through the full gate and review.
    - **Ask first:** every fix. Only the person's `yes, with a change` sends kept lines to the builder, and they see the words before Step 3 writes them.
    - **Never:** reword another stop; add a WAIT, a command or a rule to the land skill; change `Sdlc-Landed:`; let autopilot make a fix; put a person's or a reviewer's words on a command line.

    ?? .sdlc/work/311-kept-change-back-to-factory/
    b7b6a5cc Close 308-ready-wait-cleared
    3075c8cb A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready
    c4dd1542 Close 309-gate-slot-queue

### Call 2

Command:
    wc -l plugins/factory/scripts/*.py && grep -n "^def \|^SIGNAL_KINDS\|ship it by hand" plugins/factory/scripts/landing.py | head -300
Exit: 0
Output:
    3259:def _run_group(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    3288:def _run_plan(main: Path, reading: dict) -> tuple[list | None, dict | None]:
    3355:def _clearance_now(main: Path, reading: dict) -> dict:
    3365:def _run_end(
    3402:def _met_lock(result: dict) -> bool:
    3412:def _run_retried(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    3433:def _run_loop(main: Path) -> int:
    3519:def _settle_counter(root: Path) -> None:
    3533:def _rebase_settling(
    3569:def _conflict_stages(root: Path) -> dict[str, list[str]]:
    3583:def _write_resolution(root: Path, folder: Path, n: int, kept: dict[str, list[str]]) -> None:
    3603:def _replay(root: Path, folder: Path, mine: dict) -> bool:
    3645:def cmd_resolve(root: Path, ident: str, cont: bool, onto: str | None = None) -> int:
    3902:        why = "a second conflict: the rebase was aborted, ship it by hand"
    3918:def cmd_land_verdicts(root: Path, ident: str, record: bool = False) -> int:
    3949:def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:
    4014:            f"build/land-{n}.gate.md: ship it by hand"
    4022:            f"{factory.accept_path(folder).relative_to(folder).as_posix()}: ship it by hand"
    4038:            f"ship it by hand with /sdlc:ship {num}"
    4053:            [f"the landing review kept {len(verified['kept'])} change(s): ship it by hand"],

### Call 3

Command:
    sed -n 3918,4057p plugins/factory/scripts/landing.py && sed -n 620,890p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def _cases_signals(cases: dict) -> list[str]:
        """What a change's note says its skills' cases did that only the person accepts: cases that
        failed (with their graders, and the run), hit the environment, or were skipped."""
        out = []
        if cases.get("failed"):
            each = [f["case"] + (f" ({', '.join(f['graders'])})" if f["graders"] else "")
                    for f in cases["failed"]]  # fmt: skip
            where = f", trace in {cases['run']}" if cases.get("run") else ""
            out.append(f"skills' cases failed: {', '.join(each)}{where}")
        if cases.get("environment"):
            out.append(f"skills' cases hit the environment: {', '.join(cases['environment'])}")
        if cases.get("skipped"):
            out.append(f"skills' cases skipped: {cases['skipped']}")
        return out


    def land_question(
        batch: list[dict], base: str, moves: int | None = None, gated: bool = True
    ) -> str:
        """The batch's question, worded here so the skill never words its own: each change shipped

### Call 4

Command:
    sed -n 255,275p plugins/factory/scripts/landing.py && sed -n 976,1044p plugins/factory/scripts/landing.py && sed -n 1895,1925p plugins/factory/scripts/landing.py && sed -n 2134,2305p plugins/factory/scripts/landing.py
Exit: 0
Output:
    # ---------------------------------------------------------------- the landing train
    #
    # `/sdlc-factory:land` lands its batch as a train: each change committed in its worktree (`land`),
    # then stacked on the one before it in `land-check`'s order (`resolve --onto`), the base branch's
    # gate run once at the tip (`gate --land`), a red tip bisected by prefix and the change at fault
    # ejected (`train --eject`), each moved change's landing round reviewed as today (`land-verdicts`),
    # and the changes closed in order (`land --close`, which rebases each onto the base past the
    # `Close` commits before it and runs `sdlc.py close`). `train` is the one reader of the train's
    # state, `TRAIN_STATE` in the git common dir, never in a tree: each reading names the next step and
    # writes the state file alone, with what it derived (a change's pre-train commit, a gate's record,
    # a stacked tree that changed). Branches move only by `resolve --onto`, `land --close`, `--eject`
    # and `--stop`, each printing its undo.


    TRAIN_STATE = "sdlc-factory-train.json"


    def train_path(root: Path) -> Path | None:

### Call 5

Command:
    sed -n 1488,1497p plugins/factory/scripts/landing.py && sed -n 2484,2720p plugins/factory/scripts/landing.py
Exit: 0
Output:
        for name, part in given.items():
            tree = Path(next(r["worktree"] for r in picked if r["change"] == name))
            if read_impact(tree / factory.work_rel(tree) / name) != part:
                out[name] = part
        return out, None


    def _change_checkouts(main: Path) -> dict[str, Path]:
        """Each change's checkout by its branch, one mid-rebase included (its HEAD detached, its
        branch read from the rebase's own state, `current_branch()`), which `worktrees()` leaves out."""
        found = {}
        for path in factory._all_checkouts(main):
            branch = factory.current_branch(path)
            if factory.DIR_RE.match(branch):
                found[branch] = path
        return found


    def _train_reading(main: Path, cfg: dict, state: dict) -> int:
        base = state["base"]

### Call 6

Command:
    sed -n 2719,2840p plugins/factory/scripts/landing.py && grep -n "def read_verified\|^KEPT_RE\|def land_ask\b\|def land_ask(\|def land_round\|def land_ask_path\|^LANDING_FIXED\|LANDING_FIXED =" plugins/factory/scripts/*.py
Exit: 0
Output:
            if verdict["next"] == "accept":
                # Run again as stacked: by the loop itself only while cleared (185 R2–R8).
                cleared = checks_clearance(tree, folder, state["changes"][name])
                shown = {"clear": cleared["clear"], "why": cleared["why"]}
                return done(cleared["step"], name, verdict=verdict, checks=shown)
            return done(verdict["next"], name, verdict=verdict)
        # 5. Closed in order.
        return done("close", train_live(state)[0])


    def _train_waits(state: dict, trees: dict[str, Path], name: str) -> None:
        """As the train turns to change `name`, each committed live change after it records the step
        `wait` (`_record_land()`), naming the live change before it: `stack on` it while it isn't
        stacked, `close after` it once it is. A change mid-rebase, or whose record is a stop, is left
    plugins/factory/scripts/landing.py:253:LANDING_FIXED = "a fix was made while landing"
    plugins/factory/scripts/factory.py:333:KEPT_RE = re.compile(r"^\s*- KEPT:\s*([a-z]+):\s*(.+?)\s*$")
    plugins/factory/scripts/factory.py:2585:def read_verified(
    plugins/factory/scripts/factory.py:8284:def land_ask_path(folder: Path, n: int) -> Path:
    plugins/factory/scripts/factory.py:8290:def land_ask(folder: Path, n: int) -> str | None:
    plugins/factory/scripts/factory.py:8592:def land_round(folder: Path) -> int:

### Call 7

Command:
    sed -n 2585,2680p plugins/factory/scripts/factory.py && sed -n 8280,8300p plugins/factory/scripts/factory.py && sed -n 8590,8605p plugins/factory/scripts/factory.py && sed -n 320,340p plugins/factory/scripts/factory.py
Exit: 0
Output:
    NIT_WEIGHT_RE = re.compile(r"^(.*?)\s*\{([a-z][a-z0-9-]*)\s+(S|M|L)\s+(high|med|low)\}$")
    NIT_COSTS = ("S", "M")
    NIT_VALUES = ("med", "low")
    # The pass a finding opens with, `[context] docs/a.md:3: …`: one of the four `sdlc.py` counts
    # (`FINDING_PASSES`). Without one, or with another word, its role's pass (`ROLE_PASS`, else
    # correctness), and an unknown tag stays in the text.
    PASSES = ("correctness", "contract", "cost", "context")
    PASS_TAG_RE = re.compile(r"^\[([a-z]+)\]\s*(.*)$")
    ROLE_PASS = {"security": "contract", "docs": "context"}
    # The arbiter's answer to each `CHANGE:` of a round, in `reviews/round-<N>/verified.md`: kept for
    # the builder, or dropped with why (after the last ` — `).
    VERIFIED = "verified.md"
    KEPT_RE = re.compile(r"^\s*- KEPT:\s*([a-z]+):\s*(.+?)\s*$")
    # A builder report's requirement no test the repo can run could show, `<requirement>: <why>`: once
    # its round is reviewed and verified, the run goes to the approver, never to another rework. An
    # empty answer (`none`, `n/a`, any case, a period or not) is no requirement, so it never matches.
    UNTESTABLE_RE = re.compile(r"^\s*- UNTESTABLE:\s*(?!\s*(?i:none|n/?a)\.?\s*$)(.+?)\s*$")
    # A builder report's step for a person at the landing, `<what, who runs it>` (250): it sends the
    # run nowhere, and the landing shows it for the person to run or confirm (`person_steps()`). An
    # empty answer is no step, as for `UNTESTABLE_RE`.

### Call 8

Command:
    wc -l tests/test_land.py tests/test_train.py && grep -n "kept\|KEPT" tests/test_land.py tests/test_train.py | head -60
Exit: 0
Output:
    tests/test_land.py:1179:    paths = [ROOT / "README.md", *(p for p in factory_files if p.is_file() and p.suffix in kept)]
    tests/test_land.py:1775:    `pass`: missing a reviewer, or with a change the arbiter kept, it still asks. Once passed it
    tests/test_land.py:1808:        f"- KEPT: {roles[0]}: README.md:1: keep both\n", encoding="utf-8"
    tests/test_land.py:1810:    assert asks(), "with a change the arbiter kept"
    tests/test_land.py:3243:    the landing deleted kept."""
    tests/test_land.py:3277:    deleted it, and the builder's resolution kept it. `resolve --continue` deletes every entry the
    tests/test_land.py:3293:    """109 R13: the base branch edited a nit the landing retired, and the builder kept it; the
    tests/test_land.py:3606:    (reviews / "verified.md").write_text("- KEPT: behaviour: C9: made up\n", encoding="utf-8")
    tests/test_land.py:3610:    (reviews / "verified.md").write_text("- **KEPT:** behaviour: C1: keep both\n", encoding="utf-8")
    tests/test_land.py:3618:    assert calls[0][-2:] == ["--resume", "s-v"] and "- KEPT: <role>: C<n>:" in calls[0][2]
    tests/test_land.py:3799:    kept change `fixed`, a dropped one `wrong` with the arbiter's why, a pre-existing problem
    tests/test_land.py:3821:    kept, dropped, pre = "README.md:1: says late", "README.md:2: two is wrong", "README.md:9: slow"
    tests/test_land.py:3824:        _verdict("behaviour", "CHANGES", (kept, dropped))
    tests/test_land.py:3830:        f"- KEPT: behaviour: {kept}\n- DROPPED: behaviour: {dropped} — not in the code\n",
    tests/test_land.py:3851:    before = [s.replace("Disposition: recorded", "Disposition: fixed") if kept in s else s
    tests/test_land.py:3855:        f"{kept}\n\nEvidence: README.md:1\nClass: behaviour review, landing round 1\n"
    tests/test_land.py:3858:    assert ship in landed, "ship's own section is kept as written"
    tests/test_land.py:3870:    for text in (kept, dropped, pre, old):
    tests/test_land.py:3914:    """Another session files an idea: `inbox-commit`'s `File` commit, its JSON kept off stdout."""
    tests/test_land.py:4931:    tree = _ready(root, "kept", "kept's one")

### Call 9

Command:
    sed -n 1,140p tests/test_train.py && sed -n 400,520p tests/test_train.py && sed -n 830,920p tests/test_train.py && sed -n 2520,2570p tests/test_train.py
Exit: 0
Output:
        stopped = out["stopped"]
        assert (stopped["next"], stopped["cause"], stopped["change"]) == ("eject", "review", two), out
        assert "kept 1 change" in stopped["reason"], stopped
        assert "/sdlc-factory:land" in stopped["way_on"] and "train --stop" in stopped["way_on"]
        reading = _run(capsys, factory.landing.cmd_train, root)[1]
        assert _git(trees[1], "rev-parse", "HEAD") == reading["changes"][two]["stacked"]
        assert not [s for s in _first_parent(root) if s.startswith("Close ")], "nothing closed"
        step = factory.read_land_step(
            (_folder(trees[1]) / factory.LAND_STEP).read_text(encoding="utf-8")
        )
        assert step["step"] == "stop" and step["problems"] == [stopped["reason"], stopped["way_on"]]

        # 147 R5, R16: the person's `train --eject <two>` keeps the cause, then `train --run` lands
        # one and three, its exit listing two's ejection with that cause.
        code, ejected = _run(capsys, factory.landing.cmd_train, root, eject=trees[1].name)
        assert code == 0 and ejected["cause"] == "review", ejected
        code, out, _ = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True), out
        assert out["landed"] == [trees[0].name, trees[2].name]
        assert [(e["change"], e["cause"]) for e in out["ejected"]] == [(trees[1].name, "review")]

### Call 10

Command:
    grep -n "LANDING_FIXED\|land-\*.ask\|fresh_round\|land_round(" plugins/factory/scripts/landing.py | head -40 && cat tests/train_driver.py | head -250
Exit: 0
Output:
            elif cmd is not None and m:
                code_, n, ident = int(m.group(1)), n + 1, f"toolu_{tag}_{n}"
                use = {"type": "tool_use", "id": ident, "name": "Bash", "input": {"command": cmd}}
                text = "ok" if code_ == 0 else f"Exit code {code_}\\nfailed"
                result = {"tool_use_id": ident, "type": "tool_result", "content": text,
                          "is_error": code_ != 0}
                print(json.dumps({"type": "assistant", "parent_tool_use_id": None,
                                  "message": {"role": "assistant", "content": [use]}}))
                print(json.dumps({"type": "user", "parent_tool_use_id": None,
                                  "message": {"role": "user", "content": [result]}}))
                cmd = None

    argv = sys.argv[1:]
    agent = argv[argv.index("--agent") + 1].split(":")[-1]
    cwd = Path.cwd()
    plan = json.loads(Path(os.environ["TRAIN_AGENTS"]).read_text(encoding="utf-8"))
    start = time.time()
    entry = plan.get(f"{cwd.name}:{agent}") or plan.get(agent) or {}
    markers = [n for n in ("SDLC_FACTORY_AUTOPILOT_RUN", "SDLC_FACTORY_TRAIN_RUN") if n in os.environ]
    log = Path(os.environ["TRAIN_AGENTS_LOG"])

### Call 11

Command:
    grep -n "fix=\|def _ready\|def _repo\|def _folder\|needs_uv =" tests/test_train.py tests/test_land.py | head -30
Exit: 0
Output:
    tests/test_train.py:311:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    tests/test_train.py:314:def _repo(tmp_path: Path, check: str | None = None) -> Path:
    tests/test_train.py:332:def _ready(
    tests/test_train.py:373:def _folder(tree: Path) -> Path:
    tests/test_train.py:2757:        capsys, factory.landing.cmd_train, root, begin=["1", "2"], by="auto", fix=["1=R1"]
    tests/test_train.py:2761:        capsys, factory.landing.cmd_train, root, begin=["1", "2"], by="person", fix=["1=R9"]
    tests/test_train.py:2765:        capsys, factory.landing.cmd_train, root, begin=["1", "2"], by="person", fix=["1=R1"]
    tests/test_train.py:2798:        capsys, factory.landing.cmd_train, root, begin=["1", "2"], by="person", fix=["1=R1"]
    tests/test_train.py:2851:        capsys, factory.landing.cmd_train, root, begin=["1", "2"], by="person", fix=["1=R1"]
    tests/test_train.py:2909:        capsys, factory.landing.cmd_train, root, begin=["1", "2"], by="person", fix=["1=R1", "2=R1"]
    tests/test_train.py:2941:    code, out = _run(capsys, factory.landing.cmd_train, root, begin=["1", "2"], by=by, fix=fixes)
    tests/test_train.py:2958:    _run(capsys, factory.landing.cmd_train, root, begin=["1", "2"], by="person", fix=["1=R1"])
    tests/test_land.py:41:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    tests/test_land.py:176:def _repo(tmp_path: Path) -> Path:
    tests/test_land.py:187:def _ready(
    tests/test_land.py:449:def _folder(tree: Path) -> Path:
    tests/test_land.py:4379:        capsys, factory.landing.cmd_train, root, begin=[tree.name], by="person", fix=["1=R1"]

### Call 12

Command:
    sed -n 311,380p tests/test_train.py && sed -n 2740,2860p tests/test_train.py
Exit: 0
Output:
        (_folder(trees[0]) / "runs").mkdir()
        (_folder(trees[0]) / "runs" / "builder.sessions").write_text("s-1\n", encoding="utf-8")
        fake_claude(
            tmp_path,
            monkeypatch,
            {
                f"{trees[0].name}:builder": {"write": {"aa.txt": "AA\n"}},
            },
        )
        code, out = _run(
            capsys, factory.landing.cmd_train, root, begin=["1", "2"], by="person", fix=["1=R1"]
        )
        assert code == 0, out
        steps = []
        while (out := _run(capsys, factory.landing.cmd_train, root)[1])["next"] in ("commit", "stack"):
            steps.append((out["next"], out["change"]))
            if out["next"] == "commit":
                code, said = _run(
                    capsys, factory.landing.cmd_land, Path(out["worktree"]), out["change"][:3], "person"
                )

### Call 13

Command:
    wc -l plugins/factory/skills/land/*.md && grep -n "by hand\|with a change\|sdlc:ship\|Resuming\|^#\|eject" plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    231:  name, or any with no snapshot, refuses, naming it, as a ship by hand does), adds a `Retire`
    243:  (`resolve <NNN> --continue`). A change the gate ejected keeps its resolution: when its next
    256:  sensitive` path), as `/sdlc:ship` runs it for a change built by hand; recorded in
    263:- **`eject`** with `cause` `gate`: the change at fault leaves the train, as the yes approved
    264:  (`train --eject <NNN>`): its branch goes back to its pre-train commit (`git reset --keep`; the
    274:  that fails is the landing round's to read, an ejection with `cause` `review`.
    295:**It stops at the first of these**, exits, and changes nothing more: an ejection with any other
    307:otherwise), `ejected` (each with its `reason` and `cause`), the `undos` of the ejections it made (one
    313:### Resuming
    319:- `eject`, any `cause` but `gate`: the person chose to leave the change out and go on:
    322:  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --eject <NNN>
    326:  later, `/sdlc-factory:land <NNN>` once fixed, or `/sdlc:ship` from its worktree.
    342:  `leave <NNN> out`, the `train --eject <NNN>` above; `stop the train`, the `train --stop` above,
    344:  round, and the loop leaves the change out, naming `/sdlc:ship` as the way to land it.
    353:## Step 4 — Report and stop
    357:archived), ejected (why, in the script's words; whether the loop made it on a gate fault, its
    359:`/sdlc-factory:land NNN` once fixed, or `/sdlc:ship NNN` from its worktree), put back by a stop,
    371:## Out of scope
    373:- A change built by hand: `/sdlc:ship` and `/sdlc:close`.
    378:  that needs another goes to `/sdlc:ship`.

### Call 14

Command:
    sed -n 86,200p plugins/factory/skills/land/SKILL.md && sed -n 290,370p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    Then `train --run` with `run_in_background`, as above.

    ## Step 4 — Report and stop

    Say whether the WAIT approved itself or the person approved it, how many times the tip was gated
    and the base branch moved. When `ungated` is set, say that no gate ran and why, in its words. Then each change: landed (its `Close` commit and where it was
    archived), ejected (why, in the script's words; whether the loop made it on a gate fault, its
    `cause` `gate`, with its undo, or the person resumed past it; and what the person does next:
    `/sdlc-factory:land NNN` once fixed, or `/sdlc:ship NNN` from its worktree), put back by a stop,
    excluded, or not reached. For a landed change, each acceptance check and its result (and again as stacked), the
    cases' score or why they were skipped (run before any stack), each undone item's disposition and
    where it went (the seed's id, in the register once it closed), and each decision confirmed. Say
    what was pushed, or that nothing was, and that nothing was tagged.

    Then each hold the landing released, from the loop's `released`, naming the change: each open
    change held on one that closed here, with nothing left to wait on. A plain hold (`approves`
    null): `/sdlc-factory:build NNN` asks. An approving hold whose `starts` is true: its run starts
    in the supervisor session waiting on it, or with `/sdlc-factory:build NNN` and no question. One
    whose `starts` is false: each of its `why`, and that `/sdlc-factory:build NNN` asks.

### Call 15

Command:
    grep -n "with a change\|by hand\|kept" plugins/factory/README.md | head -30; grep -n "def test_the_land_skill_passes_a_fixs_id\|def test_land_runs_the_train_unattended\|def test_every_signal_has_a_kind" -A40 tests/test_skills.py tests/test_autopilot.py | head -120
Exit: 0
Output:
    tests/test_autopilot.py-277-    (folder / "runs" / "autopilot.md").write_text(
    tests/test_autopilot.py-278-        "# Autopilot\n\n- 2026-12-04T07:40:31Z held: touches guarded paths: src/a.py\n", "utf-8"
    tests/test_autopilot.py-279-    )
    tests/test_autopilot.py-280-    pre = {
    tests/test_autopilot.py-281-        "risk": {"sensitive": ["src/a.py"], "irreversible": ["db/1.sql"]},
    tests/test_autopilot.py-282-        "closes": {"closes": "12"},
    tests/test_autopilot.py-283-        "undone": {"items": [{"text": "x"}]},
    tests/test_autopilot.py-284-        "checks": {"checks": [{"name": "c"}]},
    tests/test_autopilot.py-285-        "cases": {"scope": ["skills/x"]},
    tests/test_autopilot.py-286-        "ci": {"state": "red", "branch": "main", "sha": "abcdef1234567890", "url": "https://ci/1"},
    tests/test_autopilot.py-287-    }
    tests/test_autopilot.py-288-    kinds: list[str] = []
    tests/test_autopilot.py-289-    signals, _ = L.land_signals(
    tests/test_autopilot.py-290-        folder,
    tests/test_autopilot.py-291-        root,
    tests/test_autopilot.py-292-        "ESCALATE",
    tests/test_autopilot.py-293-        {"land": {"auto": False}},
    tests/test_autopilot.py-294-        pre,
    tests/test_autopilot.py-295-        unreviewed=None,
    tests/test_autopilot.py-296-        kinds=kinds,

### Call 16

Command:
    sed -n 296,330p tests/test_autopilot.py; sed -n 165,190p plugins/factory/README.md; grep -n "SIGNAL_KINDS\|RISK_OTHER" plugins/factory/scripts/*.py tests/*.py | head
Exit: 0
Output:
      and every reviewer at its depth reads it before it lands; a builder that finds it already made
      edits nothing, answers `FIX: ALREADY MADE` with its evidence, and the train goes on to the gate
      and that review all the same. Your words for it go into the change's
      `decisions.md` as a ticked `(person, fix)` line, never on a command line. Answer
      `yes, with a change` and name a change and one of `major`, `minor`, `patch` or `none`, and it
      ships with that impact in place of its approver's (`train --begin --impact <NNN>=<part>`), its
      commit saying whose it is (`Sdlc-Landed: by=person impact=<yours> proposed=<theirs>`); an
      approver's `impact: major` is still a signal, whatever you give. A path changed after
      the last review round any other way is a signal, and the commit says so (`unreviewed=<n>`).
      One approval covers the batch, and it **passes itself when no change in it carries a risk
    plugins/factory/scripts/autopilot.py:68:RISK_OTHER = 1
    plugins/factory/scripts/autopilot.py:195:    kinds = {*factory.landing.SIGNAL_KINDS, *RISK_FACTORS}
    plugins/factory/scripts/autopilot.py:196:    base_risk = {**{k: RISK_OTHER for k in factory.landing.SIGNAL_KINDS}, **RISK_WEIGHTS}
    plugins/factory/scripts/autopilot.py:541:                total += RISK_OTHER
    plugins/factory/scripts/autopilot.py:543:                total += weights.get(kind, RISK_OTHER)
    plugins/factory/scripts/landing.py:723:SIGNAL_KINDS = (
    plugins/factory/scripts/landing.py:765:    `kinds`, when given, gets each signal's kind (`SIGNAL_KINDS`) added, one for each string, in
    tests/test_autopilot.py:230:    base = {k: ap.RISK_OTHER for k in factory.landing.SIGNAL_KINDS}
    tests/test_autopilot.py:258:    `SIGNAL_KINDS`; and `land-check` prints them as `signal_kinds`."""
    tests/test_autopilot.py:300:    assert set(kinds) <= set(L.SIGNAL_KINDS)

### Call 17

Command:
    grep -rn "auto_off" --include=*.md --include=*.py --include=*.toml . | grep -v "^./.sdlc/work/[0-2]" | grep -v "\.claude/worktrees" | head
Exit: 0
Output:
    (eval):1: no matches found: --include=*.md

### Call 18

Command:
    git grep -n "auto_off" -- ':!.sdlc/work' | head; git grep -n '"fixed", "unreviewed"\|fixed, unreviewed\|`fixed`, `unreviewed`' | head
Exit: 0
Output:
    plugins/factory/scripts/landing.py:725:    "settled", "resolved", "fixed", "unreviewed", "auto_off", "undone", "checks", "person",
    plugins/factory/scripts/landing.py:850:        add("auto_off", "land.auto is off on the base branch")
    plugins/factory/scripts/landing.py:725:    "settled", "resolved", "fixed", "unreviewed", "auto_off", "undone", "checks", "person",

### Call 19

Command:
    sed -n 1589,1640p plugins/factory/scripts/landing.py; grep -n "land_signals(" plugins/factory/scripts/*.py
Exit: 0
Output:
        signals, excluded = land_signals(folder, root, decision, cfg, pre, unreviewed=unreviewed)
        if excluded:
            return {**out, "refusal": f"ship it by hand: {'; '.join(excluded)}"}
        if by == "auto" and signals:
            return {**out, "refusal": f"the gate is the person's: {'; '.join(signals)}"}
        if meta.get("stage") == "test":
            if impact is None:
                return {**out, "refusal": "no impact to set: decision.md has no - IMPACT:"}
            if (pre.get("checks") or {}).get("checks") and _accept_state(root, folder) != "PASS":
                out["before"].append("accept")
            if (pre.get("cases") or {}).get("scope") and not _note_says(folder, factory.CASES_RE):
                out["before"].append("cases")
        return out


    def cmd_land(root: Path, ident: str, by: str) -> int:
    plugins/factory/scripts/landing.py:720:# Each signal's kind (216 R25), in the order `land_signals()` can give them: what autopilot's
    plugins/factory/scripts/landing.py:744:def land_signals(
    plugins/factory/scripts/landing.py:997:        signals, excluded = land_signals(
    plugins/factory/scripts/landing.py:1625:    signals, excluded = land_signals(folder, root, decision, cfg, pre, unreviewed=unreviewed)

### Call 20

Command:
    sed -n 1959,2010p plugins/factory/scripts/landing.py; sed -n 1640,1740p plugins/factory/scripts/landing.py | grep -n "by\b\|LANDED\|shipped" 
Exit: 0
Output:
                return _close_stopped(root, folder, why, plain)
            if list(folder.glob("build/land-*.ask.md")):
                why = f"landed by={by_}, and {LANDING_FIXED}: the gate is the person's"
                plain = (
                    "the landing passed itself, but a fix was made while it landed, which only you "
                    f"may pass: read the fix (build/land-<n>.ask.md says what was asked), then "
                    f"/sdlc:close {num} by hand"
                )
                return _close_stopped(root, folder, why, plain)
        # The base branch moved since the change was gated and reviewed: close would only refuse (it
        # fast-forwards), so the landing goes back to its rebase, `land` again, with the move
        # recorded before the amend so the commit it was found on carries it.
        cfg, _ = factory.load_config(root)
        # The landing's review rounds join carry's record before it is amended in, every rerun
    1:def cmd_land(root: Path, ident: str, by: str) -> int:
    12:    refusal = factory.by_refusal(root, by) or refusal
    17:    ready_ = _land_readiness(root, folder, by)
    49:        if by in ("person", "autopilot"):
    68:        if why := _land_commit(root, folder, by, nits, unreviewed, **whose):
    88:        if why := _land_commit(root, folder, by, nits, unreviewed, **whose):

### Call 21

Command:
    grep -n "ship it by hand\|by hand" tests/test_land.py tests/test_train.py | head -40; grep -n "Sdlc-Landed\|def land_message" -n plugins/factory/scripts/landing.py | head
Exit: 0
Output:
    tests/test_land.py:307:    the change as stacked is a stop, for the person to ship by hand."""
    tests/test_land.py:334:    assert out["next"] == "stop" and "ship it by hand" in out["problems"][0], out
    tests/test_land.py:340:    """199 R4: a green landing gate or accept record on the change as it stands, written by hand,
    tests/test_land.py:1241:    _git(tree, "commit", "-q", "-m", "by hand")
    tests/test_land.py:2334:    `build/round-1.gate.md` on the round's build, written by hand: `land` refuses, naming it,
    tests/test_land.py:2718:    assert code == 1 and out["refusals"][0].startswith("ship it by hand"), out
    tests/test_land.py:2827:    assert said == "decision.md proposes no How to recover for deploy/f.sh: ship it by hand", said
    tests/test_land.py:2940:        assert why in said and "ship it by hand" in said, said
    tests/test_land.py:3430:    _git(tree, "rebase", "-q", "main")  # by hand, outside a train
    tests/test_land.py:3526:    assert any("ship it by hand" in p for p in out["problems"]), out
    tests/test_land.py:4008:    (tree / "README.md").write_text("edited's one, by hand\ntwo\nthree\n", encoding="utf-8")
    tests/test_land.py:4009:    (tree / "added.txt").write_text("by hand\n", encoding="utf-8")
    tests/test_land.py:4010:    # 246: a file added by hand is staged first; an untracked one the landing refuses as a stray.
    tests/test_land.py:4022:    # 246: the file added by hand, staged, is committed, as its body says.
    tests/test_land.py:4046:    (tree / "README.md").write_text("edited's one, by hand\ntwo\nthree\n", encoding="utf-8")
    tests/test_land.py:4331:    (tree / "README.md").write_text("by hand\ntwo\nthree\n", encoding="utf-8")
    tests/test_land.py:4573:    assert bound and "/sdlc:close 012" in bound and "ship it by hand" not in bound, bound
    tests/test_land.py:4676:    assert stop["problems"] == out["problems"] and "ship it by hand" in stop["problems"][0]
    1422:def land_message(
    2485:    """The branch's tip when it is the landing's commit (`Sdlc-Landed:` on it, its intent

### Call 22

Command:
    sed -n 1422,1475p plugins/factory/scripts/landing.py; grep -n "cmd_land_fix" tests/test_land.py | head -20
Exit: 0
Output:
    4101:    assert _run(capsys, factory.landing.cmd_land_fix, tree, "001", _asked(folder), False)[0] == 0
    4133:    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", _asked(folder), False)
    4151:    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", None, True)
    4189:    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", _asked(folder), False)
    4205:    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", None, True)
    4212:    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", None, True)
    4220:    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", None, True)
    4238:    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", _asked(folder), False)
    4246:    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", None, True)
    4270:    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", _asked(folder), False)
    4276:    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", None, True)
    4326:    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", _asked(folder), False)
    4332:    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", None, True)
    4339:    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", None, True)
    4343:    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", _asked(folder), False)
    4346:    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", _asked(folder), False)
    4348:    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", None, True)
    4363:        code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", None, True)
    4384:    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", "R1", False)
    4400:    code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", None, True)

### Call 23

Command:
    sed -n 4070,4160p tests/test_land.py; sed -n 170,260p tests/test_land.py; sed -n 440,460p tests/test_land.py
Exit: 0
Output:
        shown = _git(tree, "show", "--name-only", "--format=")
        assert f".sdlc/work/{tree.name}/findings.md" in shown.splitlines()
        landed = _git(tree, "show", f"HEAD:.sdlc/work/{tree.name}/findings.md")
        assert "By: code" in landed and "Fresh review: skipped" in landed


    CHECKS = "# Checks\n\n> Acceptance checks.\n\n## It runs\n\n```sh\ntrue\n```\n"


    def _folder(tree: Path) -> Path:
        return tree / ".sdlc" / "work" / tree.name


    def _resnap(tree: Path) -> None:
        """Build round 1's snapshot taken again, as the build left the tree: the files it wrote are
        the ones the landing adds (246)."""
        hashes = factory._tree_hashes(tree, "main")
        factory.snapshot_path(_folder(tree), 1).write_text(
            "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8"
        )

### Call 24

Command:
    sed -n 1,60p tests/test_land.py; grep -n "^def _verdict\|^FIX_WORDS\|^def _gated\|^def _asked" -A12 tests/test_land.py | head -60
Exit: 0
Output:
    1774-    """R11: a resolution made while landing is a signal until `land-verdicts` for its round says
    1775-    `pass`: missing a reviewer, or with a change the arbiter kept, it still asks. Once passed it
    1776-    stays passed when the landing's own record moves `HEAD`. A marker with no round, written
    --
    4065:FIX_WORDS = "keep the second line as TWO"
    4066-
    4067-
    4068:def _asked(folder: Path, words: str = FIX_WORDS, ident: str = "R1", kind: str = "fix") -> str:
    4069-    """The person's words for a fix, as the land skill writes them: a ticked line at the end of
    4070-    the change's `decisions.md`, whose id, never the words, reaches the command line."""
    4071-    path = folder / "decisions.md"
    4072-    head = path.read_text(encoding="utf-8") if path.is_file() else "# Decisions\n\n"
    4073-    line = f"- [x] {ident} (person, {kind}): {words}\n"
    4074-    if line not in head:
    4075-        path.write_text(head + line, encoding="utf-8", newline="\n")
    4076-    return ident
    4077-
    4078-
    4079-def _builder_edits(tree: Path, captured: dict):
    4080-    """A stand-in for `claude -p`: the builder's session edits README.md and replies."""

### Call 25

Command:
    tail -30 tests/test_land.py
Exit: 0
Output:
                                    ("dropwait", "006", "001,005", ("build", run))):  # fmt: skip
            code, out = _run(capsys, factory.cmd_hold, held[slug], ident, on, *kw)
            assert code == 0, out
        gone = held["gone"] / ".sdlc" / "work" / held["gone"].name / "intent.md"
        gone.write_text(gone.read_text(encoding="utf-8").replace("stage: plan", "stage: dropped"),
                        encoding="utf-8", newline="\n")  # fmt: skip
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
        assert (code, out["state"]) == (0, "committed"), out
        code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
        assert code == 0 and "merge" in out["done"], out
        assert out["released"] == [
            {"change": "002-held", "approves": "build", "starts": True, "why": []},
            {"change": "003-plain", "approves": None},
            {
                "change": "006-dropwait",
                "approves": "build",
                "starts": False,
                "why": ["005 was dropped, not landed"],
            },
        ], out["released"]

### Call 26

Command:
    cat >> tests/test_land.py <<'EOF'


    # ---------------------------------------------------------------- a kept change at landing (311)


    def _land_round(
        folder: Path, k: int, asks: tuple[str, ...] = (), kept=(), dropped=(), ask: str | None = None
    ) -> Path:
        """Landing round `land-<k>` as its reviewers and arbiter leave it: the behaviour check asking
        for `asks` (passing without any), the code reviewer passing, the arbiter keeping `kept` and
        dropping `dropped` (each `<role>: <change>`; no `verified.md` without either), and with `ask`,
        the person's fix for the round in `build/land-<k>.ask.md`."""
        path = folder / "reviews" / f"land-{k}"
        path.mkdir(parents=True, exist_ok=True)
        says = "CHANGES" if asks else "PASS"
        (path / "behaviour.md").write_text(_verdict("behaviour", says, asks), encoding="utf-8")
        (path / "code.md").write_text(_verdict("code"), encoding="utf-8")
        if kept or dropped:
            lines = [f"- KEPT: {c}" for c in kept] + [f"- DROPPED: {c} — not so" for c in dropped]
            (path / factory.VERIFIED).write_text("\n".join(lines) + "\n", encoding="utf-8")
        if ask is not None:
            factory.land_ask_path(folder, k).parent.mkdir(parents=True, exist_ok=True)
            factory.land_ask_path(folder, k).write_text(ask + "\n", encoding="utf-8")
        return path


    KEPT_ONE, KEPT_TWO = "README.md:1: say more", "README.md:2: and why"


    @pytest.mark.portable
    def test_kept_at_landing_reads_the_newest_answered_round(tmp_path) -> None:
        """311 R1: the newest landing round with a reply, its kept changes as `<role>: <change>`, and
        the offer, one line that reads back through `read_fix_words()` exactly."""
        L, folder = factory.landing, tmp_path / "001-kept"
        folder.mkdir()
        assert L.kept_at_landing(folder) is None, "no landing round"
        _land_round(folder, 1, (KEPT_ONE, KEPT_TWO), kept=(f"behaviour: {KEPT_ONE}",),
                    dropped=(f"behaviour: {KEPT_TWO}",))  # fmt: skip
        got = L.kept_at_landing(folder)
        assert got == {
            "round": 1,
            "lines": [f"behaviour: {KEPT_ONE}"],
            "offer": f"behaviour: {KEPT_ONE}",
            "tried": False,
        }, got
        _land_round(folder, 1, (KEPT_ONE, KEPT_TWO), kept=(f"behaviour: {KEPT_ONE}",
                                                           f"behaviour: {KEPT_TWO}"))  # fmt: skip
        got = L.kept_at_landing(folder)
        assert got["offer"] == f"behaviour: {KEPT_ONE}; behaviour: {KEPT_TWO}", got
        (folder / "decisions.md").write_text(
            f"# Decisions\n\n- [x] R1 (person, fix): {got['offer']}\n", encoding="utf-8"
        )
        assert L.read_fix_words(folder, "R1") == got["offer"], "the offer reads back exactly"
        (folder / "reviews" / "land-2").mkdir()
        assert L.kept_at_landing(folder)["round"] == 1, "an empty round a stack opened is skipped"
        _land_round(folder, 2)
        assert L.kept_at_landing(folder) is None, "a later round that passed"
        drops = tmp_path / "002-drops"
        _land_round(drops, 1, (KEPT_ONE,), dropped=(f"behaviour: {KEPT_ONE}",))
        assert L.kept_at_landing(drops) is None, "a round that only drops"
        unread = tmp_path / "003-unread"
        _land_round(unread, 1, (KEPT_ONE,), kept=("behaviour: nothing it asked",))
        assert L.kept_at_landing(unread) is None, "an arbitration the script can't read"


    @pytest.mark.portable
    def test_a_fix_after_a_kept_round_counts_as_tried(tmp_path) -> None:
        """311 R2: a kept round is tried only when it has its own ask and an earlier landing round
        kept a change."""
        L, folder = factory.landing, tmp_path / "001-tried"
        _land_round(folder, 1, (KEPT_ONE,), kept=(f"behaviour: {KEPT_ONE}",))
        assert L.kept_at_landing(folder)["tried"] is False, "no ask"
        _land_round(folder, 2, (KEPT_ONE,), kept=(f"behaviour: {KEPT_ONE}",), ask="say more")
        assert L.kept_at_landing(folder)["tried"] is True, "a fix after a kept round"
        fresh = tmp_path / "002-fresh"
        _land_round(fresh, 1, (KEPT_ONE,), kept=(f"behaviour: {KEPT_ONE}",), ask="say more")
        assert L.kept_at_landing(fresh)["tried"] is False, "an ask with no kept round before it"
        passed = tmp_path / "003-passed"
        _land_round(passed, 1)
        _land_round(passed, 2, (KEPT_ONE,), kept=(f"behaviour: {KEPT_ONE}",), ask="say more")
        assert L.kept_at_landing(passed)["tried"] is False, "the round before it kept nothing"


    def _verdict_alone(monkeypatch) -> None:
        """`land_verdict()` read on a bare folder: every reviewer at depth is behaviour and code, no
        gate, no agent's edit, and every reply's evidence holds."""
        run = {"reviewers": ["behaviour", "code"]}
        monkeypatch.setattr(factory, "_rounds_at_depth", lambda root, folder, cfg: ([], [], run))
        monkeypatch.setattr(factory, "edit_problems", lambda root, folder: [])
        monkeypatch.setattr(factory.evidence, "evidence_problems", lambda *a: [])
        monkeypatch.setattr(factory.landing, "_land_gate_state", lambda *a, **k: None)


    @pytest.mark.portable
    def test_a_kept_landing_round_points_back_to_the_factory(tmp_path, monkeypatch) -> None:
        """311 R5: a kept landing round names `/sdlc-factory:land <NNN>` and `yes, with a change`,
        never `ship it by hand`; kept again after a fix, it is shipped by hand."""
        _verdict_alone(monkeypatch)
        L, folder = factory.landing, tmp_path / "007-kept"
        _land_round(folder, 1, (KEPT_ONE, KEPT_TWO), kept=(f"behaviour: {KEPT_ONE}",
                                                           f"behaviour: {KEPT_TWO}"))  # fmt: skip
        out = L.land_verdict(tmp_path, folder, {}, 1)
        assert out["next"] == "stop" and out["problems"] == [
            "the landing review kept 2 change(s): rerun /sdlc-factory:land 007 and answer yes, with "
            "a change, which offers them as the fix"
        ], out
        _land_round(folder, 2, (KEPT_ONE,), kept=(f"behaviour: {KEPT_ONE}",), ask="say more")
        out = L.land_verdict(tmp_path, folder, {}, 2)
        assert out["next"] == "stop" and out["problems"] == [
            "the landing review kept 1 change(s) again after a fix: ship it by hand with /sdlc:ship 007"
        ], out
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "kept_at_landing or counts_as_tried or points_back" 2>&1 | tail -8
Exit: 0
Output:
    E       NameError: name 'land_reviews' is not defined

    plugins/factory/scripts/landing.py:3963: NameError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_kept_at_landing_reads_the_newest_answered_round
    FAILED tests/test_land.py::test_a_fix_after_a_kept_round_counts_as_tried - At...
    FAILED tests/test_land.py::test_a_kept_landing_round_points_back_to_the_factory
    3 failed, 166 deselected in 1.79s

### Call 27

Command:
    uv run --group dev pytest -q tests/test_land.py -k "kept_at_landing or counts_as_tried or points_back" 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed, 166 deselected in 0.23s

### Call 28

Command:
    sed -n 1,60p tests/test_autopilot.py | grep -n "def _change\|NAME\|_ledger" ; grep -n "^def _change" -A25 tests/test_autopilot.py; grep -n '"land": {' -A8 plugins/factory/scripts/factory.py | head -12
Exit: 0
Output:
    20:    NAME,
    259:    "land": {"auto": True, "batch": 5, "moves": 3, "behind": 20},
    260-    # A repo's front end: the dev server to start (`{port}`), where it answers, the pages to shoot,
    261-    # the paths that count as UI, the screenshot command (`{url}`, `{width}`, `{height}`, `{out}`),
    262-    # the window sizes, how long the server gets to answer, and the data it serves: a path in the
    263-    # checkout, copied afresh for each shot and passed as `{fixture}`. Unset, no UI review runs.
    264-    "ui": {
    265-        "serve": None, "url": "http://127.0.0.1:{port}", "pages": ["/"], "paths": [],
    266-        "shoot": None, "widths": [[1280, 800], [390, 844]], "timeout": 60, "fixture": None,
    267-    },

### Call 29

Command:
    cat >> tests/test_land.py <<'EOF'


    def _checked_alone(tmp_path: Path, monkeypatch) -> tuple[Path, Path]:
        """A ready change `001-kept` in a bare folder, which `land-check` reads with nothing else to
        signal: its preflight empty, its parts none, its conflicts none, its impact minor."""
        L, root = factory.landing, tmp_path / "host"
        folder = root / ".sdlc" / "work" / "001-kept"
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text(
            "---\nid: 001\nstage: test\n---\n\n# 001 — Kept\n\n## Problem\n\nIt.\n\n## Outcome\n\n"
            "- Done.\n",
            encoding="utf-8",
        )
        (folder / "decision.md").write_text(
            "DECISION: READY\n\nIt does.\n\n- IMPACT: minor — a test\n", encoding="utf-8"
        )
        ready = [{"change": folder.name, "worktree": str(root), "decision": "READY", "overlaps": []}]
        monkeypatch.setattr(factory.parking, "ready", lambda root: ready)
        monkeypatch.setattr(L, "_preflight", lambda folder, tree: ({}, ""))
        monkeypatch.setattr(L, "_unreviewed_at_test", lambda root, folder, cfg: [])
        monkeypatch.setattr(L, "resolution_signals", lambda root, folder, cfg: [])
        parts = {"checks": [], "person": [], "cases": {}, "undone": [], "assumed": [], "recover": [],
                 "nits": []}  # fmt: skip
        monkeypatch.setattr(L, "land_parts", lambda folder, pre, root=None, cfg=None: parts)
        return root, folder


    def test_land_check_signals_or_excludes_a_kept_change(tmp_path, capsys, monkeypatch) -> None:
        """311 R3: a change whose landing review kept changes, no fix tried, is a `kept` signal, so
        the batch is never clear; one kept again after a fix is excluded, for a ship by hand."""
        L = factory.landing
        root, folder = _checked_alone(tmp_path, monkeypatch)
        code, out = _run(capsys, L.cmd_land_check, root, [])
        assert code == 0 and out["clear"] is True, "nothing else signals"
        _land_round(folder, 1, (KEPT_ONE,), kept=(f"behaviour: {KEPT_ONE}",))
        code, out = _run(capsys, L.cmd_land_check, root, [])
        entry = out["batch"][0]
        said = ("the landing review kept 1 change(s) in land-1: answer yes, with a change to send "
                "them to its builder")  # fmt: skip
        assert entry["signals"] == [said] and entry["signal_kinds"] == ["kept"], entry
        assert out["clear"] is False and not out["excluded"], out
        _land_round(folder, 2, (KEPT_ONE,), kept=(f"behaviour: {KEPT_ONE}",), ask="say more")
        code, out = _run(capsys, L.cmd_land_check, root, [])
        assert out["batch"] == [], out
        assert out["excluded"][0]["excluded"] == [
            "the landing review kept 1 change(s) in land-2 after a fix asked for those of land-1: "
            "ship it by hand"
        ], out["excluded"]
        assert "kept" not in out["excluded"][0]["signal_kinds"], "excluded, never a signal too"


    def test_land_shown_offers_the_kept_lines(tmp_path, capsys, monkeypatch) -> None:
        """311 R4: each entry carries `kept`, and the preview lists the kept lines and the offer
        under that change alone."""
        L = factory.landing
        root, folder = _checked_alone(tmp_path, monkeypatch)
        code, out = _run(capsys, L.cmd_land_check, root, [])
        assert out["batch"][0]["kept"] is None and "Kept by" not in out["shown"], out["shown"]
        _land_round(folder, 1, (KEPT_ONE, KEPT_TWO), kept=(f"behaviour: {KEPT_ONE}",
                                                           f"behaviour: {KEPT_TWO}"))  # fmt: skip
        code, out = _run(capsys, L.cmd_land_check, root, [])
        assert out["batch"][0]["kept"] == L.kept_at_landing(folder), out["batch"][0]
        assert (
            "  Kept by the landing review (land-1):\n"
            f"  - behaviour: {KEPT_ONE}\n"
            f"  - behaviour: {KEPT_TWO}\n"
            f"  Offered as the fix: behaviour: {KEPT_ONE}; behaviour: {KEPT_TWO}"
        ) in out["shown"], out["shown"]
        plain = L.land_shown([{**out["batch"][0], "change": "002-plain", "kept": None}])
        assert "Kept by" not in plain and "Offered as the fix" not in plain, plain
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "signals_or_excludes or offers_the_kept" 2>&1 | grep -E "^E |passed|failed" | head -12
Exit: 0
Output:
    E       AssertionError: {'change': '001-kept', 'worktree': '<tmp>/pytest-of-<user>/pytest-3508/test_land_check_signals_or_exc0/host', 'decision': 'READY', 'impact': 'minor', ...}
    E       assert ([] == ['the landing... its builder']
    E
    E         Right contains one more item: 'the landing review kept 1 change(s) in land-1: answer yes, with a change to send them to its builder'
    E         Use -v to get more diff)
    E       KeyError: 'kept'
    2 failed, 169 deselected in 4.06s

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    reps = [
    ('''    "settled", "resolved", "fixed", "unreviewed", "auto_off", "undone", "checks", "person",
        "cases", "nits", "held", "unread",''',
    '''    "settled", "resolved", "fixed", "kept", "unreviewed", "auto_off", "undone", "checks",
        "person", "cases", "nits", "held", "unread",'''),
    ('''    if list(folder.glob("build/land-*.ask.md")):
            add("fixed", LANDING_FIXED)
        if unreviewed is None:''',
    '''    if list(folder.glob("build/land-*.ask.md")):
            add("fixed", LANDING_FIXED)
        # What a landing review kept goes back to its builder at the next landing, the person's
        # `yes, with a change` (311 R3); kept again after that fix, it is shipped by hand.
        if kept := kept_at_landing(folder):
            said = f"the landing review kept {len(kept['lines'])} change(s) in land-{kept['round']}"
            if kept["tried"]:
                j = _fix_tried(folder, kept["round"])
                excluded.append(f"{said} after a fix asked for those of land-{j}: ship it by hand")
            else:
                add("kept", f"{said}: answer yes, with a change to send them to its builder")
        if unreviewed is None:'''),
    ('''            "intent": intent_parts(folder), **land_parts(folder, pre or {}, worktree, cfg),
                "build": bool(base) and build_due(worktree, base),''',
    '''            "intent": intent_parts(folder), **land_parts(folder, pre or {}, worktree, cfg),
                "kept": kept_at_landing(folder),
                "build": bool(base) and build_due(worktree, base),'''),
    ('''        lines += listed("Agents' nits to file", [n["shown"] for n in c.get("nits") or []])
            lines += listed("Escalated", c.get("escalations") or [])''',
    '''        lines += listed("Agents' nits to file", [n["shown"] for n in c.get("nits") or []])
            if kept := c.get("kept"):
                lines += listed(f"Kept by the landing review (land-{kept['round']})", kept["lines"])
                lines.append(f"  Offered as the fix: {kept['offer']}")
            lines += listed("Escalated", c.get("escalations") or [])'''),
    ('''    to file, by their `shown` line, and for an escalation how each of its reasons was cleared."""''',
    '''    to file, by their `shown` line, what its last landing review kept, with the offer of them as
        the fix (`kept_at_landing()`, 311 R4), and for an escalation how each of its reasons was
        cleared."""'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a[:60]
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "signals_or_excludes or offers_the_kept or kept_at_landing or counts_as_tried or points_back" 2>&1 | grep -E "^E |passed|failed" | head -12
Exit: 0
Output:
    5 passed, 166 deselected in 1.07s

### Call 31

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_every_signal_has_a_kind 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    1 passed in 1.82s

### Call 32

Command:
    grep -n "def verdict_unread" -A12 plugins/factory/scripts/factory.py | head -16
Exit: 0
Output:
    2528:def verdict_unread(path: Path) -> bool:
    2529-    """Whether a reviewer's reply has no verdict `opening()` reads and a mend may ask for one:
    2530-    verdict lines that disagree (`preamble()`) or none at all (`unanswered()`)."""
    2531-    return preamble(path) or unanswered(path, VERDICT_RE)
    2532-
    2533-
    2534-def verdict_told(path: Path) -> str:
    2535-    """The mend's words for a reply `verdict_unread()` names, saying which the script found."""
    2536-    return prompt_part("mend", "verdict" if preamble(path) else "no-verdict")
    2537-
    2538-
    2539-def asked_changes(reviews: dict) -> list[tuple[str, str, str]]:
    2540-    """The changes a round's `CHANGES` verdicts ask for, as `(id, role, text)`: each `(role,

### Call 33

Command:
    cat >> tests/test_land.py <<'EOF'


    def test_only_a_kept_change_goes_back_to_the_factory(tmp_path, capsys, monkeypatch) -> None:
        """311 R6: every other landing stop still ships by hand, worded as before: a red gate as
        rebased, acceptance checks failing as stacked, a record the ledger doesn't vouch for, a reply
        unread after its mend and reask, a second conflict, and land-check's exclusions. None names
        `yes, with a change`."""
        import inspect

        L = factory.landing
        _verdict_alone(monkeypatch)

        def stop(folder: Path) -> str:
            out = L.land_verdict(tmp_path, folder, {}, 1)
            assert out["next"] == "stop", out
            return "; ".join(out["problems"])

        said = {}
        red = tmp_path / "001-red"
        _land_round(red, 1)
        monkeypatch.setattr(L, "_land_gate_state", lambda *a, **k: {"current": "FAIL", "exit": 2})
        said["gate"] = stop(red)
        monkeypatch.setattr(L, "_land_gate_state", lambda *a, **k: None)
        checks = tmp_path / "002-checks"
        _land_round(checks, 1)
        (checks / "checks.md").write_text("# Checks\n", encoding="utf-8")
        monkeypatch.setattr(L, "_accept_state", lambda *a, **k: "FAIL")
        said["accept"] = stop(checks)
        forged = tmp_path / "003-forged"
        _land_round(forged, 1)
        factory.land_gate_path(forged, 1).parent.mkdir(parents=True)
        factory.land_gate_path(forged, 1).write_text("GATE: PASS\n", encoding="utf-8")
        monkeypatch.setattr(factory, "vouched", lambda *a: False)
        said["unvouched"] = stop(forged)
        unread = tmp_path / "004-unread"
        _land_round(unread, 1)
        (unread / "reviews" / "land-1" / "behaviour.md").write_text("I ran it.\n", encoding="utf-8")
        monkeypatch.setattr(factory, "verdict_unread", lambda path: True)
        monkeypatch.setattr(L, "land_mended", lambda folder, n: {"behaviour"})
        monkeypatch.setattr(L, "land_reasked", lambda folder, n: {"behaviour"})
        said["reask"] = stop(unread)
        # A second conflict aborts its rebase in `cmd_resolve()`, worded there alone.
        said["conflict"] = next(
            ln for ln in inspect.getsource(L.cmd_resolve).splitlines() if "a second conflict" in ln
        )
        root, folder = _checked_alone(tmp_path / "check", monkeypatch)
        monkeypatch.setattr(L, "_preflight", lambda f, t: ({"risk": {"irreversible": ["db/1.sql"]}}, ""))
        code, out = _run(capsys, L.cmd_land_check, root, [])
        said["excluded"] = "; ".join(out["excluded"][0]["excluded"])
        for why, text in said.items():
            assert "ship it by hand" in text, (why, text)
            assert "yes, with a change" not in text and "/sdlc-factory:land" not in text, (why, text)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "only_a_kept_change" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    E           AssertionError: ('conflict', '    clean; on a second conflict it aborts, which takes the staged marker with it.')
    E           assert 'ship it by hand' in '    clean; on a second conflict it aborts, which takes the staged marker with it.'
    1 failed, 171 deselected in 3.03s

### Call 34

Command:
    uv run --group dev pytest -q tests/test_land.py -k "only_a_kept_change" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    1 passed, 171 deselected in 3.05s

### Call 35

Command:
    grep -n "already_made\"\]\|MADE_REPORT" tests/test_land.py | head; grep -n "def parse_trailers" -A6 scripts/sdlc.py scripts/metrics.py | head
Exit: 0
Output:
    45:MADE_REPORT = (
    4152:    assert (code, out["fixed"], out["already_made"]) == (0, ["README.md"], False), out
    4386:    (folder / "build" / "land-1.md").write_text(MADE_REPORT, encoding="utf-8")
    4402:    assert (out["fixed"], out["already_made"], out["round"]) == ([], True, 1), out
    4415:    assert (code, out["already_made"]) == (0, True), out
    scripts/metrics.py:1982:def parse_trailers(body: str | None) -> dict | None:
    scripts/metrics.py-1983-    """`Sdlc-*` trailers back into a dict, or None when a commit has none."""
    scripts/metrics.py-1984-    out: dict = {"stages": {}, "roles": {}, "blocked": {}}
    scripts/metrics.py-1985-    found = False
    scripts/metrics.py-1986-    for line in (body or "").splitlines():
    scripts/metrics.py-1987-        m = re.match(r"^Sdlc-([A-Za-z]+):\s*(.*)$", line.strip())
    scripts/metrics.py-1988-        if not m:

### Call 36

Command:
    sed -n 4366,4425p tests/test_land.py
Exit: 0
Output:
    @needs_uv
    def test_a_fix_already_made_is_still_a_signal(tmp_path, capsys) -> None:
        """181 R9: a fix already made is a fix made while landing: a signal, `fixed` in the landing
        verdict, and `land --close` refuses a commit that landed by=auto."""
        root = _repo(tmp_path)
        tree, folder, _ = _already_made(root, capsys, "still", by="auto")
        code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", None, True)
        assert (code, out["already_made"]) == (0, True), out
        cfg = factory.load_config(tree)[0]
        said = "a fix was made while landing"
        assert said in factory.landing.land_signals(folder, tree, "READY", cfg)[0]
        assert factory.landing.land_verdict(tree, folder, cfg, 1)["fixed"] is True
        code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
        assert code == 1 and said in " ".join(out["refusals"]), out


    @needs_uv
    def test_a_fix_asked_with_its_land_round_folder_gone_is_not_a_traceback(

### Call 37

Command:
    cat >> tests/test_land.py <<'EOF'


    @needs_uv
    def test_a_landing_fix_is_said_in_the_commit(tmp_path, capsys) -> None:
        """311 R8: `land-fix --commit` says the fix in the change's commit, `Fixed while landing
        (land-<k>): <the ask>`, just before the paragraph holding `Sdlc-Landed:`, which stays last and
        reads as before; never twice, and not at all for a fix already made."""
        L = factory.landing
        root = _repo(tmp_path)
        tree = _ready(root, "said", "said's one")
        folder = _folder(tree)
        assert _run(capsys, L.cmd_land, tree, "001", "person")[0] == 0
        before = _git(tree, "log", "-1", "--format=%B")
        assert _run(capsys, L.cmd_land_fix, tree, "001", _asked(folder), False)[0] == 0
        (tree / "README.md").write_text("said's one\nTWO\nthree\n", encoding="utf-8")
        code, out = _run(capsys, L.cmd_land_fix, tree, "001", None, True)
        assert (code, out["fixed"]) == (0, ["README.md"]), out
        said = f"Fixed while landing (land-1): {FIX_WORDS}"
        message = _git(tree, "log", "-1", "--format=%B")
        paragraphs = message.split("\n\n")
        assert paragraphs[-2] == said and paragraphs[-1] == before.split("\n\n")[-1], message
        assert paragraphs[:-2] == before.split("\n\n")[:-1], "the rest as it was"
        assert sdlc.metrics.parse_trailers(message) == sdlc.metrics.parse_trailers(before)
        assert L._say_fixed(tree, folder, 1, FIX_WORDS) is None
        assert _git(tree, "log", "-1", "--format=%B") == message, "never twice"
        assert _git(tree, "status", "--porcelain") == "" and _git(tree, "rev-list", "--count",
                                                                   "main..HEAD") == "1"  # fmt: skip
        made_root = _repo(tmp_path / "made")
        made, _, _ = _already_made(made_root, capsys, "made")
        code, out = _run(capsys, L.cmd_land_fix, made, "001", None, True)
        assert (code, out["already_made"]) == (0, True), out
        assert "Fixed while landing" not in _git(made, "log", "-1", "--format=%B"), "nothing amended"
    EOF
    grep -n "^metrics\|metrics = \|def _load_module\|metrics" scripts/sdlc.py | head -5; uv run --group dev pytest -q tests/test_land.py -k "said_in_the_commit" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    339:    # What /sdlc:close records about a change, as trailers on its Close commit (scripts/metrics.py).
    340:    "metrics": {
    749:        "metrics": cfg["metrics"],
    2480:    `{"draft": <the approved text>, "writer": False}`, which `metrics.spec_line()` turns into
    6339:        said = metrics.parse_trailers(_git(main, "show", "-s", "--format=%B", close)) or {}
    E       AssertionError: said
    E
    E         <What's wrong or missing today, in the originator's own words. See .sdlc/work/001-said/.
    E
    E         Sdlc-Landed: by=person
    E       assert ("<What's wron...rk/001-said/." == 'Fixed while ...d line as TWO'
    E
    E         - Fixed while landing (land-1): keep the second line as TWO
    E         + <What's wrong or missing today, in the originator's own words. See .sdlc/work/001-said/.)
    1 failed, 172 deselected in 8.20s

### Call 38

Command:
    uv run --group dev pytest -q tests/test_land.py -k "said_in_the_commit" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    E           FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-3520/test_a_landing_fix_is_said_in_0/made/host'
    1 failed, 172 deselected in 6.77s

### Call 39

Command:
    uv run --group dev pytest -q tests/test_land.py -k "said_in_the_commit" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    1 passed, 172 deselected in 12.32s

### Call 40

Command:
    grep -n "def cmd_land_fix" -A20 plugins/factory/scripts/landing.py
Exit: 0
Output:
    2151-    """A fix the person asked for at landing, after the change's commit. `ask`: the id (`R3`) of
    2152-    the person's ticked `(person, fix)` line in `decisions.md`, never their words; on a shipped
    2153-    change whose landing round under way no reviewer has answered, take that round `land-<n>`,
    2154-    or, when it passed or none is open, open round `land-<n+1>`, and copy the line's words to
    2155-    `build/land-<round>.ask.md`, for the builder (`agent --task
    2156-    land-fix`) and then every reviewer at the run's depth. `commit`: amend what the builder
    2157-    changed outside the folder (`fixed`) into the change's commit through `_amend_record()`, so
    2158-    the new `HEAD` is gated again before its review: every tracked path, and each untracked one
    2159-    `--ask` didn't list in `build/land-<round>.untracked` (`_untracked_outside()`, written once,
    2160-    and its message then says the fix, `_say_fixed()`, 311 R8;
    2161-    vouched first, read only while the records ledger vouches for it, 298 R3). An untracked path
    2162-    it listed, or any with no vouched list, is a stray, not the builder's: refused, named, nothing
    2163-    amended (252). With nothing changed, it goes on only when the
    2164-    builder's report answers `FIX: ALREADY MADE` with its evidence (`_not_already_made()`), and
    2165-    amends nothing (`already_made`): the ask file stays, so the fix is still a signal (181)."""
    2166-    folder, refusal = factory.find_change(root, ident)
    2167-    if refusal:
    2168-        return factory.emit({"refusals": [refusal]}, 1)
    2169-    n = factory.land_round(folder)
    2170-    out = {"change": folder.name}

### Call 41

Command:
    cat > /tmp/r7_311.py <<'EOF'


    @needs_uv
    def test_a_kept_change_lands_through_a_fix_at_its_next_landing(tmp_path, capsys) -> None:
        """311 R7: change two's landing review keeps a change, and two is ejected naming the
        factory's way on; `land-check 2` shows what was kept and signals it; the person's
        `yes, with a change` takes the offer as the fix, which its builder makes, the tip is gated,
        every reviewer at the run's depth reads a new round, and two lands, its commit saying so."""
        root, trees = _three(tmp_path, check="true")
        two, folder = trees[1].name, _folder(trees[1])
        _begin(root, capsys, FIRST_BY)
        review, arbitrate = _keeping(two)
        first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)[-1]
        assert [e["change"] for e in first["ejected"]] == [two], first
        reason = first["ejected"][0]["reason"]
        assert "rerun /sdlc-factory:land 002 and answer yes, with a change" in reason, reason
        assert "ship it by hand" not in reason, reason
        kept_round = factory.land_round(folder)

        code, checked = _run(capsys, factory.landing.cmd_land_check, root, ["002"])
        entry = checked["batch"][0]
        assert entry["kept"]["round"] == kept_round and not entry["kept"]["tried"], entry["kept"]
        assert "kept" in entry["signal_kinds"] and checked["clear"] is False, checked
        assert "Offered as the fix: " in checked["shown"], checked["shown"]
        offer = entry["kept"]["offer"]
        decisions = folder / "decisions.md"
        decisions.write_text(f"# Decisions\n\n- [x] R1 (person, fix): {offer}\n", encoding="utf-8")

        def fix(tree: Path) -> None:
            (tree / "bb.txt").write_text("bb, and more\n", encoding="utf-8")

        code, out = _run(
            capsys, factory.landing.cmd_train, root, begin=["2"], by="person", fix=["2=R1"]
        )
        assert code == 0 and out["fixes"] == [{"change": two, "ask": "R1"}], out
        readings = drive_train(factory, root, capsys, fix=fix)
        last = readings[-1]
        assert last["next"] == "done" and last["landed"] == [two] and not last["ejected"], last
        steps = [(r["next"], r.get("change")) for r in readings]
        at = steps.index(("fix", two))
        assert ("gate", two) in steps[at:], steps
        reviews = [r["verdict"] for r in readings if r.get("next") == "review"]
        assert {v["round"] for v in reviews} == {kept_round + 1}, "a new round, never the ejected one"
        assert reviews[0]["fixed"] and set(reviews[0]["missing"]) == set(REVIEWED), reviews[0]
        close = next(c for c in _git(root, "log", "--format=%H %s", "main").splitlines()
                     if c.endswith(f"Close {two}"))  # fmt: skip
        landed = _git(root, "log", "-1", "--format=%B", close.split()[0] + "^2")
        assert f"Fixed while landing (land-{kept_round + 1}): {offer}" in landed, landed
        assert _git(root, "show", f"{close.split()[0]}^2:bb.txt") == "bb, and more"
    EOF
    cat /tmp/r7_311.py >> tests/test_train.py && grep -n "^REVIEWED" tests/test_train.py
Exit: 0
Output:
    47:REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text()
    s = s.replace('close.split()[0] + "^2"', 'close.split()[0] + "^"').replace('f"{close.split()[0]}^2:bb.txt"', 'f"{close.split()[0]}^:bb.txt"')
    s = s.replace("\n\n@needs_uv\ndef test_a_kept_change_lands_through_a_fix_at_its_next_landing", '\n\nFIRST_BY = "auto"\n\n\n@needs_uv\ndef test_a_kept_change_lands_through_a_fix_at_its_next_landing')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "lands_through_a_fix" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Output:
    E               AssertionError: {'refusals': ["landed by=auto, and a fix was made while landing: the gate is the person's"]}
    1 failed, 226 deselected in 66.53s (0:01:06)

### Call 43

Command:
    grep -n 'FIRST_BY' tests/test_train.py
Exit: 0
Output:
    3965:FIRST_BY = "auto"
    3976:    _begin(root, capsys, FIRST_BY)

### Call 44

Command:
    uv run --group dev pytest -q tests/test_train.py -k "lands_through_a_fix" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Output:
    1 passed, 226 deselected in 105.78s (0:01:45)

### Call 45

Command:
    grep -n "WAIT" plugins/factory/skills/land/SKILL.md | head; grep -n "^def test_land_reports_an_ungated_landing" tests/test_skills.py
Exit: 0
Output:
    34:WAIT approved itself, and no `Sdlc-Findings`, so the retrospective never reads a factory review as
    119:**With `clear` true, the WAIT approves itself.** Say so, `the batch is clear: landing without
    136:## Step 2 — WAIT for explicit approval
    355:Say whether the WAIT approved itself or the person approved it, how many times the tip was gated
    1916:def test_land_reports_an_ungated_landing() -> None:

### Call 46

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "kept_change_back" 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: — Show it Show the batch in its order. Open each change with what it is, its `intent` quoted as the script gives it, never summarised: its name and `title`, then its Problem and its Outcome. Then its decision, its im
    E       assert ('`kept`' in "— Show it Show the batch in its order. Open each change with what it is, its `intent` quoted as the script gives it, ...plete build round's reviewers read its files as they now stand. The script decides both; re
    1 failed, 514 deselected in 0.44s

### Call 47

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "kept_change_back" 2>&1 | grep -E "^E  +assert|passed|failed" | head -5
Exit: 0
Output:
    E       assert 'offered as the fix' in '# sdlc-factory — agents for the change loop, optional A companion to the `sdlc` plugin. `sdlc` on its own is **manual...s the idea behind zazencodes\' "Software Factory for Claude Code"; no text of it
    1 failed, 514 deselected in 0.22s

### Call 48

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "kept_change_back" 2>&1 | grep -E "^E  +assert|passed|failed" | head -5
Exit: 0
Output:
    1 passed, 514 deselected in 0.28s

### Call 49

Command:
    uv run --group dev ruff format plugins/factory/scripts/landing.py tests/test_land.py tests/test_train.py tests/test_skills.py tests/test_autopilot.py && uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py tests/test_train.py tests/test_skills.py tests/test_autopilot.py
Exit: 1
Output:
    766 | …
    767 | …r, a bug it proposed that
    768 | … after a fix (`_fix_tried()`). A nit to file is a signal, so no agent's nit is filed without the
        |                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    769 | …
    770 | …aths, or None for no snapshot.
        |

    E501 Line too long (176 > 100)
       --> plugins/factory/scripts/landing.py:994:101
        |
    992 | … at most `land.batch`, each
    993 | …es for it (`land_parts()`),
    994 | …ept`, 311 R4), whether it calls for the base branch's build (`build`, `build_due()`) and why any is left
        |                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    995 | …ows beside it
    996 | …l, so
        |

    Found 2 errors.

### Call 50

Command:
    sed -n 764,770p plugins/factory/scripts/landing.py; sed -n 991,997p plugins/factory/scripts/landing.py
Exit: 0
Output:
        each hold autopilot recorded on it (`autopilot_holds()`), and a red CI on
        the base branch's tip (preflight's `ci`), and the changes its last landing review kept
        (`kept_at_landing()`, 311 R3). The exclusions
        are an irreversible path the approver proposed no way back for, a bug it proposed that
        `bad_bugs()` refuses, and changes a landing review kept again after a fix (`_fix_tried()`). A nit to file is a signal, so no agent's nit is filed without the
        person's yes. `unreviewed` is
        `land_unreviewed()` as the caller read it at `stage: test`: paths, or None for no snapshot.
    def cmd_land_check(root: Path, idents: list[str]) -> int:
        """The batch: the ready changes in `ready`'s order (or those named), at most `land.batch`, each
        with its signals, what it is (`intent_parts()`), what the yes approves for it (`land_parts()`),
        what its last landing review kept and the offer of it as the fix (`kept`, 311 R4), whether it calls for the base branch's build (`build`, `build_due()`) and why any is left
        out, the question to ask (`land_question()`), the text the dialog shows beside it
        (`land_shown()`), and `clear`: true when no change in it has a signal, so
        the gate passes itself. Read-only."""

### Call 51

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py tests/test_train.py tests/test_skills.py tests/test_autopilot.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py tests/test_train.py tests/test_skills.py tests/test_autopilot.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    5 files already formatted

### Call 52

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 311
Exit: 0
Output:
    311-kept-change-back-to-factory: waiting for a gate slot (1 of 1 in use)
    311-kept-change-back-to-factory: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    311-kept-change-back-to-factory: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 263s)
    Command did not complete within its 600s timeout and was moved to the background (ID: bso4x282t). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-311-kept-change-back-to-factory/

### Call 53

Command:
    for i in $(seq 115); do grep -qE "passed|failed|error" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-311-kept-change-back-to-factory/9cc6ec4f-ff7c-413a-a557-04c93662a796/tasks/bso4x282t.output 2>/dev/null && grep -qE "^[0-9]+ (passed|failed)|=+ .*(passed|failed)" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-311-kept-change-back-to-factory/9cc6ec4f-ff7c-413a-a557-04c93662a796/tasks/bso4x282t.output && break; sleep 5; done; tail -15 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-311-kept-change-back-to-factory/9cc6ec4f-ff7c-413a-a557-04c93662a796/tasks/bso4x282t.output
Exit: 0
Output:
    ........................................................................ [ 73%]
    ........................................................................ [ 74%]
    ........................................................................ [ 76%]
    ........................................................................ [ 77%]
    ........................................................................ [ 78%]
    ........................................................................ [ 80%]
    ........................................................................ [ 81%]
    ........................................................................ [ 83%]
    ........................................................................ [ 84%]
    ........................................................................ [ 85%]
    ........................................................................ [ 87%]
    ........................................................................ [ 88%]
    ........................................................................ [ 90%]
    ........................................................................ [ 91%]
    .........................

### Call 54

Command:
    F=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-311-kept-change-back-to-factory/9cc6ec4f-ff7c-413a-a557-04c93662a796/tasks/bso4x282t.output; for i in $(seq 110); do grep -qE " in [0-9.]+s" $F && break; sleep 5; done; grep -vE "^\.+ +\[" $F | tail -20
Exit: 0
Output:
    311-kept-change-back-to-factory: waiting for a gate slot (1 of 1 in use)
    311-kept-change-back-to-factory: place 2 in line for a gate slot (normal; 0 open changes wait on it; waited 0s)
    311-kept-change-back-to-factory: place 1 in line for a gate slot (normal; 0 open changes wait on it; waited 263s)
    All checks passed!
    383 files already formatted
    bringing up nodes...
    bringing up nodes...

    ...s......s...................s........sss...s....s..................... [  1%]
    ........................sssss..........................................s [  2%]
    ...............s..................s......................s...........s.. [  4%]
    ........................s............................................... [  5%]
    ..........................................ss............................ [ 11%]
    ..........s.ssssss.s.................................................... [ 12%]
    ...................................
    [killed]

### Call 55

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_autopilot.py tests/test_skills.py tests/test_modules.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 96%]
    ....................................                                     [100%]
    900 passed in 306.91s (0:05:06)

### Call 56

Command:
    uv run --group dev pytest -q -n 4 tests/test_train.py -k "kept or fix or reviewed_afresh or unreadable" 2>&1 | tail -3
Exit: 0
Output:
    ................                                                         [100%]
    16 passed in 75.56s (0:01:15)

### Call 57

Command:
    git status --short && git rev-parse --abbrev-ref HEAD && git log --oneline -1
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M tests/test_autopilot.py
     M tests/test_land.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/311-kept-change-back-to-factory/
    311-kept-change-back-to-factory
    b7b6a5cc Close 308-ready-wait-cleared

## Run 2

Session: 9cc6ec4f-ff7c-413a-a557-04c93662a796
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_autopilot.py tests/test_skills.py tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  8%]
    ........................................................................ [ 16%]
    ........................................................................ [ 24%]
    ........................................................................ [ 32%]
    ........................................................................ [ 40%]
    ........................................................................ [ 48%]
    ........................................................................ [ 56%]
    ........................................................................ [ 64%]
    ........................................................................ [ 72%]
    ........................................................................ [ 80%]
    ........................................................................ [ 88%]
    ........................................................................ [ 96%]
    ....................................                                     [100%]
    900 passed in 398.64s (0:06:38)

### Call 2

Command:
    uv run --group dev pytest -q -n 4 tests/test_train.py -k "kept or fix or reviewed_afresh or unreadable"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ................                                                         [100%]
    16 passed in 101.00s (0:01:41)

