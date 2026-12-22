# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ac21afbf-7168-4282-b0c9-e52f6e4a1640
Task: build

### Call 1

Command:
    cd .sdlc/work/519-patch-round-lifecycle && ls -la && cat intent.md spec.md && cat plan.md && ls -R . | head -50; cat decisions.md notes.md 2>/dev/null; git status --short; git log --oneline | head -5
Exit: 0
Output:
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    intent.md
    plan.md
    runs
    spec.md

    ./runs:
    builder.sessions
    costs.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    ?? ./
    59484b03 File 2026-12-22-7
    353608c3 Close 518-ready-wait-has-a-cause
    e9b09bf6 A ready change's wait before its landing starts gets a timed cause of its own
    9ecec81d Close 516-cards-say-whats-happening
    fab31461 The board's cards say what is really happening: a patch round in progress, and a deploy handed to the person

### Call 2

Command:
    wc -l plugins/factory/scripts/*.py scripts/run_records.py tests/*patch* && cat plugins/factory/scripts/patch_round.py
Exit: 1
Output:
    (eval):1: no matches found: plugins/factory/scripts/*.py

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/519-patch-round-lifecycle; wc -l plugins/factory/scripts/*.py scripts/run_records.py tests/*patch* tests/test_land.py; cat plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    A patch round is another build round at `stage: test`, or on a change a train put back, opened only
    by the person's yes to the build skill's question: `start` offers it (`patch_offer()`, its question
    `patch_question()` and preview `patch_preview()`), and `patch` (`cmd_patch()`) opens it by writing
    its ask record, `build/patch-<k>.ask.md`, vouched before it is written: the answers the build
    doesn't follow, the landing's kept lines, the direction (the person's words or a carried fix), the
    worktree's tree as the round opens and the untracked paths outside the folder. It writes nothing
    else, and is refused in an agent's session, under autopilot (`NO_PATCH_AUTOPILOT`), while a round
    runs, and wherever `start` offers none.

    The round's next step is `patch-verdicts`' (`patch_verdicts()`), one of `PATCH_STEPS`, read from
    its records alone: the builder resumed on the round's ask (`_patch_task()`), the base branch's
    round check on the round's own paths, a red gate back to the builder up to `PATCH_FIXES` times, a
    review only when due (`patch_review_due()`: full depth on a sensitive path, or past the round's
    line limit), one mend of a reply, and a `.done.md` or `.stop.md` record, which `--record` writes
    and autopilot never does. `decision.md`, `spec.md` and the stage are never touched, and no
    approver runs.

    ...
    </persisted-output>

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/519-patch-round-lifecycle; git grep -nE "patch_state|patch_reading|patch_rounds|done_patches|patch_kept|patch_unamended|_patch_item|unbuilt_signals|_unreviewed_at_test|_unlanded|land_unreviewed|kept_at_landing|\"patch\"" -- '*.py' '*.md' | cut -c1-220
Exit: 0
Output:
    tests/test_retro.py:485:    assert out["impacts"] == {"patch": 1}
    tests/test_retro.py:720:    _close(root, "001-reopen-drafts", tier=1, impact="patch")
    tests/test_retro.py:725:    assert out["impacts"] == {"patch": 1, "minor": 2}
    tests/test_retro.py:1576:        INTENT.format(id=nid, slug=slug, tier=2, impact="patch", created="2026-10-01",
    tests/test_retro.py:1611:            INTENT.format(id=nid, slug=slug, tier=2, impact="patch", created="2026-10-01",
    tests/test_retro.py:1726:        id=nid, slug=slug, tier=1, impact="patch", created="2026-10-01", title=slug
    tests/test_retro.py:3334:    _close(root, "008-small", impact="patch")
    tests/test_retro.py:3357:    _close(root, "002-small", impact="patch")
    tests/test_retro.py:4357:        text = INTENT.format(id=nid, slug=slug, tier=2, impact="patch", created="2026-10-01",
    tests/test_retro.py:7362:        id=nid, slug=slug, tier=1, impact="patch", created="2026-10-01", title=slug
    tests/test_sdlc.py:622:    d = _change(tmp_path, "001-x", _fm(stage="build", impact="patch"))
    tests/test_sdlc.py:719:    d = _change(tmp_path, "001-x", _fm(stage="build", impact="patch"), {"notes.md": NOTES})
    tests/test_sdlc.py:740:    _change(tmp_path, "001-x", _fm(stage="build", impact="patch"), {"notes.md": NOTES})
    tests/test_sdlc.py:2493:    d = _change(root, "001-reopen-drafts", _fm(stage="build", impact="patch", idea=idea))
    tests/test_short_questions.py:121:    "patch": lambda: _patch(PATCH),
    tests/test_short_questions.py:289:    ("patch", ["patch round 1", "D1, D3"]),
    tests/test_skills.py:2127:    for cmd in ("patch", "patch-verdicts"):
    tests/test_surface.py:73:def _close(root: Path, name: str, *trailers: str, impact: str = "patch") -> None:
    tests/test_surface.py:745:    _close(root, "002-keep-one-draft", impact="patch")
    tests/test_train.py:4586:            assert code == 0 and out["patch"]["kept"], out

### Call 5

Command:
    sed -n 25,573p plugins/factory/scripts/patch_round.py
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

### Call 6

Command:
    sed -n 1095,1175p plugins/factory/scripts/landing.py; echo =======; sed -n 1480,1660p plugins/factory/scripts/landing.py; echo ======; sed -n 2335,2362p plugins/factory/scripts/landing.py; echo =====; sed -n 2975,3095p plugins/factory/scripts/landing.py; echo ====; sed -n 3690,3714p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def kept_at_landing(folder: Path) -> dict | None:
        """What the newest landing round with a reply kept (311 R1), for a patch round to build (456
        R9): `{round, lines}`, each line `<role>: <change>` as the reviewer asked it
        (`read_verified()`). None when that round kept nothing, or its `verified.md` is missing or
        doesn't read (the mend's business). An empty round a stack opened is passed over."""
        found = [p for p in (folder / "reviews").glob("land-*") if p.is_dir() and p.name[5:].isdigit()]
        for path in sorted(found, key=lambda p: int(p.name[5:]), reverse=True):
            roles = sorted(p.stem for p in path.glob("*.md") if p.name != factory.run_records.VERIFIED)
            if not roles:
                continue
            k = int(path.name[5:])
            reviews = land_reviews(path, roles)
            verified, wrong = factory.read_verified(path / factory.run_records.VERIFIED, k, reviews)
            if wrong or not verified or not verified["kept"]:
                return None
            lines = [" ".join(f"{a['role']}: {a['change']}".split()) for a in verified["kept"]]
            return {"round": k, "lines": lines}
        return None

### Call 7

Command:
    sed -n 4110,4235p plugins/factory/scripts/factory.py; echo =====; sed -n 1195,1220p scripts/run_records.py; sed -n 1270,1400p scripts/run_records.py; echo =====; sed -n 6700,6760p plugins/factory/scripts/factory.py
Exit: 0
Output:
            # a hit is red with nothing run, so no reuse or remainder is looked for.
            leaks = [] if build else train.leak_lines(root, folder)
            found = train.reusable_gate(named[0], folder.name) if named and not leaks else None
            if ran := train.land_rest_for(root, base, found):
                # 484 R4: what the round check left out, on the tree it passed, told the same paths.
                (command, extra), scope = ran, "land_rest"
                rest = {
                    "from": f"{found['from']} attempt {found['attempt']}, tree {found['tree'][:16]}"
                }
            path = (land_build_path if build else land_gate_path)(folder, n)
            if why := _unvouched_refusal(root, folder, path):
                return emit({"change": folder.name, "refusals": [why]}, 1)
            built = landed_build(root)
            # Before the tree is hashed, so the gate finds it as the record leaves it. The slow gate
            # is a step of its own (470), and in a train the changes under this one show it too.
            _record_land(root, folder, "build" if build else "gate")
            train.train_gating(root, folder, "build" if build else "gate")
        elif not patch:
            n = build_round(folder)
            if n == 0:

### Call 8

Command:
    cat tests/test_patch_round.py
Exit: 0
Output:
        round's `DIRECTION:` and the builder is told its words; once that round is done the landing's
        `unbuilt` signal for it is gone."""
        root = _ready(tmp_path, "# Decisions\n\n- [x] R1 (person, fix): say it louder\n")
        folder = _folder(root)
        assert factory.train._carry_fix(root, folder, {"ask": "R1"}) is None
        code, out = _start(root, capsys)
        assert out["patch"]["carried"] == {"ask": "R1", "words": "say it louder"}, out["patch"]
        assert not out["patch"]["words_required"] and "the carried fix R1" in out["details"]
        signals = factory.landing.unbuilt_signals(root, folder)
        assert any("a fix asked at an earlier landing is carried, R1" in s for s in signals), signals
        assert _patch(root, capsys)[0] == 0
        assert factory.read_patch_ask(folder, 1)["directions"] == ["R1"]
        prompt = factory._task(root, folder, {"round": None}, "patch", "builder", None)[0]
        assert "R1: say it louder" in prompt, prompt
        _report(root, 1)
        _run(capsys, factory.cmd_gate, root, "008", False, False, True)
        assert _verdicts(root, capsys, record=True)["next"] == "done"
        assert not any("carried" in s for s in factory.landing.unbuilt_signals(root, folder))
        code, out = _start(root, capsys)
        assert out["patch"]["carried"] is None, "done with"

### Call 9

Command:
    sed -n 1700,1960p plugins/factory/scripts/landing.py; echo =====; sed -n 2600,2860p plugins/factory/scripts/landing.py
Exit: 0
Output:
                strays
            )
            return [], why, UNSNAPPED
        # Each path joined to its flag, so a name that starts with `-` is never read as an option.
        return [*leave, *(f"--add={p}" for p in found)], None, None


    def _stage(root: Path, *paths: str) -> str | None:
        """Stage `paths` in `root`, each a literal pathspec (`--literal-pathspecs`), never a glob or
        a `:(magic)` git would expand to other paths (456): git's stdout, or None when it refuses."""
        return factory._git(root, "--literal-pathspecs", "add", "--", *paths)


    def _git_run(
        root: Path,
        args: list[str],
        *,
        input: str | None = None,
        env: dict | None = None,
        binary: bool = False,

### Call 10

Command:
    sed -n 6900,6940p scripts/sdlc.py; echo ====; sed -n 7640,8130p scripts/sdlc.py
Exit: 0
Output:
        uv = shutil.which("uv")
        return [uv, "run", "--quiet", "--script"] if uv else [sys.executable]


    def landing_reach(paths: list[str]) -> dict:
        """What a landed change to this plugin asks of the sessions and hosts running it from a clone:
        `scripts` are live in every session at once, and so are the guides, read in place at each
        stage; `skills` and the `agents`, sdlc's and the factory's (by namespaced name), are read
        when a session starts, so need `/reload-plugins`, as does `settings` (the shared
        `.claude/settings.json`, its `enabledPlugins`; a new session for the rest), and `hosts`
        (setup's defaults and templates) need `/sdlc:setup` in each host. Only the kinds the paths
        touch."""
        scripts, skills, agents, hosts, settings = False, set(), set(), [], []
        for path in paths:
            parts = path.split("/")
            if parts[0] in ("scripts", "guide") or parts[:3] == ["plugins", "factory", "scripts"]:
                scripts = True
            elif parts[0] == "skills" and len(parts) > 2:
                skills.add(f"sdlc:{parts[1]}")
            elif parts[:3] == ["plugins", "factory", "skills"] and len(parts) > 4:

### Call 11

Command:
    sed -n 1180,1480p scripts/board.py; grep -n "_unreviewed_at_test\|\[\"unreviewed\"\]\|'unreviewed'\|\"unreviewed\"" plugins/factory/scripts/*.py scripts/*.py
Exit: 0
Output:
            found = file_at(root, q.get("change", [""])[0], q.get("path", [""])[0])
            if found is not None:
                return 200, found.read_bytes(), "text/plain"
        if url.path == "/autopilot":
    plugins/factory/scripts/autopilot.py:71:                "unreviewed": 2, "issue": 2}  # fmt: skip
    plugins/factory/scripts/landing.py:1182:    "assumed", "settled", "resolved", "unbuilt", "unreviewed", "auto_off", "undone", "checks",
    plugins/factory/scripts/landing.py:1629:        add("unreviewed", UNREVIEWED_UNKNOWN)
    plugins/factory/scripts/landing.py:1631:        add("unreviewed", f"changed since its last review: {', '.join(unreviewed)}")
    plugins/factory/scripts/landing.py:1891:        unreviewed = _unreviewed_at_test(worktree, folder, cfg)
    plugins/factory/scripts/landing.py:2345:def _unreviewed_at_test(root: Path, folder: Path, cfg: dict) -> list[str] | None:
    plugins/factory/scripts/landing.py:2632:    out: dict = {"refusal": None, "before": [], "pre": None, "unreviewed": (), "impact": None}
    plugins/factory/scripts/landing.py:2660:    out["unreviewed"] = unreviewed = _unreviewed_at_test(root, folder, cfg)
    plugins/factory/scripts/landing.py:2708:    meta, impact, pre, unreviewed = (ready_[k] for k in ("meta", "impact", "pre", "unreviewed"))
    scripts/metrics.py:2250:    value = landed.get("unreviewed")
    scripts/metrics.py:2252:        summary["totals"]["unreviewed"] = value
    scripts/retro.py:1797:        value = (c["rec"].get("landed") or {}).get("unreviewed")
    scripts/retro.py:1805:    said = [c["rec"]["landed"]["unreviewed"] for c in landings if recorded(c)]
    scripts/retro.py:1869:        "unreviewed": {
    scripts/retro.py:1892:                "unreviewed": (c["rec"].get("landed") or {}).get("unreviewed"),
    scripts/retro.py:3187:    red, depth, unread = pipeline["red_gate"], pipeline["depth"], pipeline["unreviewed"]

### Call 12

Command:
    grep -n "_close_line\|CLOSED\b\|def cmd_status\|to_close\|\"put_back\"\|patch_reading\|records_ledger\|RECORDS_LEDGER\|factory_reading\|def _change_rec\|run_records.reading(" scripts/sdlc.py scripts/board.py | head -60; grep -n "land_signals\|unbuilt_signals\|_land_readiness" plugins/factory/scripts/*.py; grep -n "def ready" -A75 plugins/factory/scripts/parking.py
Exit: 0
Output:
    397-        decision, _ = factory.read_decision(folder)
    398-        # `shipped` with its worktree still open: a landing stopped after its commit, to finish.
    399-        if meta.get("stage") not in ("test", "shipped") or decision is None:
    400-            continue
    401-        ready.append({
    402-            "change": branch, "worktree": str(path), "decision": decision,
    403-            "depends_on": re.findall(r"\d{3,}", meta.get("depends_on", "")),
    404-            "cost": factory.run_cost(folder),
    405-            "paths": set(factory._changed_paths(path, base)) if base else set(),
    406-        })  # fmt: skip
    407-    for r in ready:
    408-        r["overlaps"] = sorted(o["change"] for o in ready if o is not r and r["paths"] & o["paths"])
    409-    order, left = [], sorted(ready, key=lambda r: r["change"])
    410-    while left:
    411-        names = [o["change"] for o in left]
    412-        free = [r for r in left if not _waits(r, names)]
    413-        pick = free[0] if free else left[0]  # a cycle: by id, and the overlaps say why
    414-        order.append(pick)
    415-        left.remove(pick)
    416-    return order

### Call 13

Command:
    grep -n "put_back\|patching" tests/test_board.py | head -80; sed -n 5440,5620p tests/test_land.py; grep -n "test_land_check_signals_or_excludes_a_kept_change" -B3 -A75 tests/test_land.py
Exit: 0
Output:
    6592-    assert entry["signals"] == [said] and entry["signal_kinds"] == ["unbuilt"], entry
    6593-    assert out["clear"] is False, out
    6594-
    6595-
    6596-def test_only_a_kept_change_goes_back_to_the_factory(tmp_path, capsys, monkeypatch) -> None:
    6597-    """311 R6: every other landing stop still ships by hand, worded as before: a red gate as
    6598-    rebased, acceptance checks failing as stacked, a record the ledger doesn't vouch for, a reply
    6599-    unread after its mend and reask, a second conflict, and land-check's exclusions. None names
    6600-    `yes, with a change`."""
    6601-    import inspect
    6602-
    6603-    L = factory.landing
    6604-    _verdict_alone(monkeypatch)
    6605-
    6606-    def stop(folder: Path) -> str:
    6607-        out = L.land_verdict(tmp_path, folder, {}, 1)
    6608-        assert out["next"] == "stop", out
    6609-        return "; ".join(out["problems"])
    6610-
    6611-    said = {}

### Call 14

Command:
    sed -n 1985,2110p tests/test_land.py; sed -n 1000,1095p scripts/run_records.py; sed -n 3040,3110p tests/test_modules.py; sed -n 215,260p tests/test_modules.py; sed -n 640,680p tests/test_modules.py
Exit: 0
Output:
        assert [spec[1] for spec in patch.specs] == [("id",), ("--words",)]
        assert [spec[1] for spec in verdicts.specs] == [("id",), ("--record",)]


    def test_patch_round_defines_no_constant() -> None:
        """500 R5: every constant, regex and record path the patch round reads stays in `factory.py`,
        or, a record's, in `run_records.py` (495); the module's one top-level assignment is its
        binding."""
        assigned = [
            ast.unparse(node)
            for node in _tree(PATCH_PY).body
            if isinstance(node, ast.Assign | ast.AnnAssign | ast.AugAssign)
        ]
        assert assigned == ["factory = None"], assigned


    def _reached_in(tree: ast.AST, via: str) -> set[str]:
        """The names `tree` reads as `factory.<via>.<name>`."""
        return {
            node.attr

### Call 15

Command:
    sed -n 6866,6900p scripts/sdlc.py; echo ----; sed -n 14060,14110p scripts/sdlc.py; echo ----; sed -n 14365,14560p scripts/sdlc.py
Exit: 0
Output:
        _utf8_streams()
        ap = _parser(
            "Track the change artifacts under .sdlc/work/ (see the repo's process doc).", False
        )
        # Before parsing: the change's own script may take a flag this copy doesn't know.
        if len(sys.argv) > 1 and sys.argv[1] in OWN_SCRIPT_CMDS and (own := _own_script(repo_root())):
            code = _run_own(own, sys.argv[1:])
            if code is not None:
                return code
        args = ap.parse_args()
        root = repo_root()
        # State, the lock and the worktree list belong to the main checkout; change folders are found
        # from here in every checkout (`change_dirs`). `config` reads this checkout's .sdlc/, which a
        # change's branch may be editing.
        home = main_root(root)
        run = COMMANDS[args.cmd].run if args.cmd else cli_status
        try:
            return run(root, home, args)
        except UsageError as e:
            ap.error(str(e))

### Call 16

Command:
    sed -n 425,640p scripts/board.py; sed -n 3820,3960p tests/test_board.py; sed -n 7270,7430p tests/test_board.py
Exit: 0
Output:
    def test_a_stopped_landing_being_patched_says_wait_from_its_files(repo) -> None:
        """516, patch round 1, read through `_cards()`: a landing's own stop record beside a patch
        round's ask record gives the waiting row, and the round's end the asking one."""
        folder = _landing_at(repo, "stop", "test", after="gate", problems=("the gate was red",))
        _patch_at(repo, folder, 1)
        card = _cards(repo)[folder.name]
        assert card["land_stop"] and card["patching"], (card["land_stop"], card["patching"])
        assert card["yours"]["words"] == "Landing stopped at gate · patch round 1 is fixing it, wait"
        _patch_at(repo, folder, 1, report=True, gate=GREEN, end="done")
        words = _cards(repo)[folder.name]["yours"]["words"]
        assert words == "Landing stopped at gate · fix it, then land again", words


    def _cells(row) -> tuple[str, list[str]]:
        """A round row's label and each step cell's text, in order."""
        spans = [n for n in row["kids"] if isinstance(n, dict) and n.get("tag") == "span"]
        return _text(spans[0]), [_text(s) for s in spans[1:]]


    @needs_node

### Call 17

Command:
    grep -n "_patched_put_back\|put back\|put_back\|_amend_patch\|Patched (patch" tests/test_land.py tests/test_train.py tests/test_patch_round.py tests/test_autopilot.py | head -50; grep -n "^def _ready\|^def _repo\|^def _checked_alone\|^def _land_round\|^def _folder\|^KEPT_ONE" -A32 tests/test_land.py | head -260
Exit: 0
Output:
    6485-    )
    6486-    ready = [{"change": folder.name, "worktree": str(root), "decision": "READY", "overlaps": []}]
    6487-    monkeypatch.setattr(factory.parking, "ready", lambda root: ready)
    6488-    monkeypatch.setattr(L, "_preflight", lambda folder, tree: ({}, ""))
    6489-    monkeypatch.setattr(L, "_unreviewed_at_test", lambda root, folder, cfg: [])
    6490-    monkeypatch.setattr(L, "resolution_signals", lambda root, folder, cfg: [])
    6491-    parts = {"checks": [], "person": [], "cases": {}, "undone": [], "assumed": [], "recover": [],
    6492-             "nits": []}  # fmt: skip
    6493-    monkeypatch.setattr(L, "land_parts", lambda folder, pre, root=None, cfg=None: parts)
    6494-    return root, folder
    6495-
    6496-
    6497-# The words of the person's fix a change carries from an earlier landing (400 R3).
    6498-CARRIED_WORDS = "add the fixed file"
    6499-
    6500-
    6501-def _carrying(folder: Path, monkeypatch, vouch: bool = True, ticked: bool = True) -> None:
    6502-    """Change `folder` carries fix `R1` (`runs/land-fix-carried`), the ledger vouching for it
    6503-    as `vouch` says, its ticked `(person, fix)` line in `decisions.md`, or unticked."""
    6504-    L = factory.train

### Call 18

Command:
    git grep -nE "patch round|kept line|unbuilt" -- plugins/factory/README.md plugins/factory/skills docs README.md .sdlc/PRODUCT.md .sdlc/SDLC.md .sdlc/REVIEW.md skills guide | cut -c1-260
Exit: 0
Output:
    plugins/factory/skills/build/patch-round.md:28:> `Patch NNN-<slug> in patch round <k>: the builder, resumed, builds the answers D4, D6, the base
    plugins/factory/skills/build/patch-round.md:43:It writes `build/patch-<k>.ask.md`, vouched (each answer, kept line and direction, the worktree's
    plugins/factory/skills/build/patch-round.md:54:- `build`: the builder, resumed on the answers, kept lines and direction,
    plugins/factory/skills/build/patch-round.md:65:  always). No arbiter runs: a `CHANGES` stops the round, and the next patch round is offered them
    plugins/factory/skills/build/patch-round.md:66:  as kept lines.
    plugins/factory/skills/build/patch-round.md:76:`decision.md`, `spec.md` or the stage. Report `NNN-slug: patch round <k> done, ready to land` or
    plugins/factory/skills/build/patch-round.md:79:landing commit when it lands again. Autopilot never opens or steps a patch round.
    plugins/factory/skills/decide/SKILL.md:101:    so `ask --answered` says `rebuild`, and a patch round builds it.
    plugins/factory/skills/decide/SKILL.md:171:  built (`unbuilt`, each by its id, source and question): confirming it chose something the code
    plugins/factory/skills/decide/SKILL.md:172:  doesn't do yet. Name each `unbuilt` line, and say so.
    plugins/factory/skills/decide/SKILL.md:173:  Run `then`, `/sdlc-factory:build NNN`, for a READY and an ESCALATE alike: its patch round builds
    plugins/factory/skills/decide/SKILL.md:177:  it sends the change back for another build from its spec, never a patch round.
    plugins/factory/skills/land/SKILL.md:151:the build doesn't follow yet (`unbuilt`: an answer no build round built, changes its last landing
    plugins/factory/skills/land/SKILL.md:152:review kept, a fix carried from a landing before the patch round, or a patch round that stopped,
    plugins/factory/skills/land/SKILL.md:153:each naming `/sdlc-factory:build <NNN>`, whose patch round builds them; the landing never edits
    plugins/factory/skills/land/SKILL.md:213:`/sdlc-factory:build <NNN>`'s patch round. Take each change and its impact (`major`, `minor`,
    plugins/factory/skills/land/SKILL.md:328:  records, and a patch round built since the change's own commit is amended into it at its next
    plugins/factory/skills/land/SKILL.md:366:changes its landing review kept, `/sdlc-factory:build <NNN>`, whose patch round builds them,
    plugins/factory/skills/land/resume.md:17:and its own last line, and `sdlc.py status` shows its kept lines, stdout's then stderr's, as
    plugins/factory/skills/land/resume.md:41:  changes its landing review kept goes back to `/sdlc-factory:build <NNN>`, whose patch round

### Call 19

Command:
    sed -n 4540,4750p tests/test_train.py; grep -n "_landing_commit" -A22 plugins/factory/scripts/train.py | head -40; sed -n 690,740p plugins/factory/scripts/train.py
Exit: 0
Output:
        # 2. Each stacked on the one before it. A fix a state from before 456 stored is never made: the
        # reading stops on it once its change sits there, before any gate (R21).
        for name in live:
            mine, tree = state["changes"][name], trees[name]
            if factory._rebasing(tree):
                n = factory.land_round(tree / factory.work_rel(tree) / name)
                # `retried`: a refused `--continue` whose cause was removed in this same rebase, whose
                # resolution is already written (400 R10).
                return done("resolve", name, files=factory._conflicted(tree), round=n,
                            replayed=bool(mine.get("replayed")),
                            retried=bool(mine.get("retried")))  # fmt: skip
            onto = train_onto(state, name)
            head = factory._git(tree, "rev-parse", f"refs/heads/{name}") or ""
            if not _stacked(state, name):
                if mine.get("on") == onto and not mine.get("stacked"):
                    _fresh_round(tree / factory.work_rel(tree) / name, mine)
                    mine["stacked"] = head  # already there: it never moved
                else:
                    return done("stack", name, onto=onto)
            elif head != mine["stacked"] and _tree_changed(tree, mine["stacked"], head, name):

### Call 20

Command:
    sed -n 145,160p plugins/factory/skills/land/SKILL.md; for r in 30,45 245,290 770,812 1200,1215 1518,1535 1680,1695; do echo "--- $r"; sed -n ${r}p plugins/factory/README.md; done; echo; sed -n 1005,1040p docs/REFERENCE.md; echo ---; sed -n 325,375p docs/CONTRIBUTING.md; grep -n "^## \|^### " docs/CONTRIBUTING.md; sed -n 1236,1250p docs/REFERENCE.md
Exit: 0
Output:
    263:## How a change is made here
    299:## Design philosophy
    331:## Layout
    363:## Writing a tracker
    439:## Releasing
    (`landing stopped at <step>`), its reasons in the drawer's Yours section, and names the way
    on: fix what it names, then `/sdlc-factory:land`, or by hand `/sdlc:ship` before its commit and
    `/sdlc:close` after. After the landing's yes no session acts on it: `factory.py train --run`,
    started in the background by `/sdlc-factory:land`, takes each step itself, ejects a change the gate
    found at fault and lands the rest, and stops at any other ejection, a train stop, checks to run
    again as stacked or a refused push, recording the stop and the way on in the change's
    `runs/land-step.md`. The landing never edits code: a change whose landing review kept changes, or
    whose build doesn't follow an answer yet (the card's `Answers not built` row, an `unbuilt` signal at the
    landing), goes back to `/sdlc-factory:build NNN`, whose patch round builds them on its branch
    behind the person's yes, its decision standing, and lands after. One loop runs at a time, under a run lock in the git common dir
    (`sdlc-factory-train-run.lock`), and `train --cancel` stops it after the step in flight. While
    a loop holds that lock, each train card not stopped says `running unattended: train --run takes
    each step`; the board reads the lock only while a train card is under way, opening it read-only
    and never creating it, and `runs/land-step.md` alone never claims a live loop: a train card
    whose step is in flight while no loop holds the lock is under Needs you, in `/sdlc:status` too,

### Call 21

Command:
    sed -n 1,140p tests/test_modules.py | head -200; grep -n "KEPT_APART" -A40 tests/test_modules.py | head -80; cat tests/factory_helpers.py | head -330; grep -n "def _status\|def _cards\|def _worktree\|def _vouch\|def repo\b\|def repo(" -A28 tests/test_board.py | head -200
Exit: 0
Output:
    PATCH_PY = ROOT / "plugins" / "factory" / "scripts" / "patch_round.py"

    # R1's named entries: the lock family, close and its own helpers, and the push.
    CLOSING_NAMES = {
        "_msvcrt_lock",
        "_msvcrt_unlock",
        "_flock_lock",
        "_flock_unlock",
        "_lock",
        "_unlock",
        "_lock_path",
        "_LOCK_DEPTH",
        "LOCK_HELD_ENV",
        "LOCK_RELEASE_ENV",
        "RELEASE_LINE",
        "_inherited",
        "_hand_back",
        "_lock_depth",
    ...
    </persisted-output>

### Call 22

Command:
    sed -n 10195,10300p plugins/factory/scripts/factory.py; sed -n 7870,7900p plugins/factory/scripts/factory.py; grep -n "def cmd_agent" -A75 plugins/factory/scripts/factory.py; grep -n "^COMMANDS\|class Command\|^def command" -A14 plugins/factory/scripts/factory.py | head -60
Exit: 0
Output:
    8858-    a settings file's `env` (`prefix_settings()`, 374 R11); with the base branch's `mode` neither
    8859-    `bypassPermissions` nor `auto`; with a `claude` whose version won't read or is older than
    8860-    `COMMAND_SLOTS_FROM`; with a settings file the session reads whose Bash permission rules a
    8861-    prefix could change the answer to (`bash_rules()`, `rules_fall_back()`, D6, 376): Bash
    8862-    permission rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346
    8863-    (`RULES_MATCH`), so from that `claude` on only a file with a `deny` or `ask` Bash rule, or
    8864-    whose rules can't be known, falls back (D1); or with a
    8865-    `claude` `COMMAND_SLOTS_OFF` names. The plan names the session's checkout, change, level and
    8866-    change folder, the git common dir and the version."""
    8867-    if _windows() or SHELL_PREFIX_ENV in os.environ:
    8868-        return None
    --
    8898:def command_prefix(plan: dict, log: Path) -> str:
    8899-    """The wrapper a per-command session's `CLAUDE_CODE_SHELL_PREFIX` names (R3): a `sh` script
    8900-    that hands the script Claude Code gives it to this very file's `command-run`, for the plan's
    8901-    change, its level, its folder and the session's `log`, so the wrapper, `command-run` and the
    8902-    session's launcher are always one version's code. Claude Code runs the prefix as one path,
    8903-    never split into words, so the arguments live here. Pure but for finding `uv` on PATH."""
    8904-    words = [shutil.which("uv") or "uv", "run", "--quiet", "--script", str(FACTORY_SCRIPT),
    8905-             "command-run", "--root", str(plan["root"]), "--change", plan["change"],

### Call 23

Command:
    sed -n 1,60p tests/factory_helpers.py; grep -n "^def \|^[A-Z_]* = " tests/factory_helpers.py; grep -n "def _change\b" -A45 tests/factory_helpers.py; grep -n "def _gate_config" -A15 tests/factory_helpers.py; grep -n "def as_the_person" -B3 -A12 tests/conftest.py; ls tests | head -120
Exit: 0
Output:
    test_setup_lifecycle.py
    test_ship_ledger.py
    test_ship_marker.py
    test_ship_rounds.py
    test_short_questions.py
    test_skills.py
    test_spawn_git.py
    test_stalled.py
    test_status.py
    test_suite_shape.py
    test_supervisor.py
    test_surface.py
    test_train.py
    test_unrun.py
    test_update.py
    test_upstream.py
    test_windows.py
    test_work_folder.py
    train_driver.py
    uv_run.py

### Call 24

Command:
    sed -n 1,120p tests/test_board.py; grep -n "^def _status\|^def _cards\|^def _worktree\|^def _vouch\|^def repo" -A26 tests/test_board.py | head -170
Exit: 0
Output:
    6791-
    6792-def _unbuilt_ready(repo: Path, name: str) -> Path:
    6793-    """A READY at `test` whose reviewer's default the person answered otherwise at decide."""
    6794-    folder = _worktree(repo, name, 2, "test", commit=["src/ready.py"], factory=True)
    6795-    _write(folder / "build" / "round-1.md", "Built.\n\n## Evidence\n\n$ ./check.sh\nexit: 0\n")
    6796-    _write(folder / "reviews" / "round-1" / "code.md", "VERDICT: PASS\n")
    6797-    _write(folder / "decision.md", "DECISION: READY\n\nIt does what the spec says.\n")
    6798-    _write(folder / "decisions.md", "# Decisions\n\n"
    6799-           "- [x] D1 (code round 1, default): page at 50 → decided: 100\n")  # fmt: skip
    6800-    return folder
    6801-
    6802-
    6803-@pytest.mark.portable
    6804-def test_unbuilt_answers_send_a_ready_and_an_escalate_to_needs_you(
    6805-    repo, monkeypatch, capsys
    6806-) -> None:
    6807-    """456 R5: at `test`, an answer the build doesn't follow is `build answers D<n>` for a READY
    6808-    and an ESCALATE alike, so neither is Ready nor answered; a patch round running silences it
    6809-    and makes the column Building; a stopped one is `patch round <k> stopped: <why>`. `status`
    6810-    reads the same needs."""

### Call 25

Command:
    sed -n 13560,13673p plugins/factory/scripts/factory.py; sed -n 267,300p plugins/factory/scripts/factory.py; grep -n "def cli_patch" -B12 -A3 plugins/factory/scripts/factory.py; grep -rn "_claude\"" tests/test_factory_agent*.py | head; grep -n "KEPT_APART = " -A25 tests/test_modules.py; grep -n "def cmd_gate" -A12 plugins/factory/scripts/factory.py; grep -n "def cli_gate" -A8 plugins/factory/scripts/factory.py
Exit: 0
Output:
    6894-) -> int:
    6895-    """Run the base branch's `[commands] check` in the change's worktree on its newest build, and
    6896-    add the attempt to `build/round-<N>.gate.md`; with `land`, on the change as a landing rebased
    6897-    it, into `build/land-<n>.gate.md`. With `land` and `build`, its `[commands] build` instead,
    6898-    once at a landing train's tip (`landing._train_build()`), into `build/land-<n>.build.md`,
    6899-    first line `BUILD:`; never in a build round. A build round runs `[commands] round_check` in
    6900-    `check`'s place when the base branch names both (`_round_command()`, 321), its attempt marked
    6901-    `Scope: round`, and the output names the `scope` (and `why`, when the round fell back to
    6902-    `check`). A round attempt records the tree it ran on (`Worktree:`) and a round-scope one its
    6903-    changed paths' digest (`Changed:`, 484 R1). With `land`, in a train, on a change whose round
    6904-    gate a landing may stand on with its remainder (`landing.land_rest_for()`), the base branch's
    6922:def cli_gate(root: Path, args) -> int:
    6923-    return cmd_gate(root, args.id, args.land, args.build, args.patch)
    6924-
    6925-
    6926-# How often `park --wait` reads the record again, in seconds.
    6927-PARK_POLL = 5
    6928-
    6929-
    6930-@command(

### Call 26

Command:
    cat > .sdlc/work/519-patch-round-lifecycle/plan.md <<'EOF'
    ---
    id: 519
    slug: patch-round-lifecycle
    kind: plan
    created: 2026-12-22
    updated: 2026-12-22
    ---

    # 519 — A patch round's states are declared once, and every reader of them, the landing first, handles each · plan

    > Written by the builder from the approved spec, after reading the code it changes.

    ## Files to change

    - `scripts/run_records.py`: `PATCH_LIFECYCLE`, a plain constant above `patch_reading()`.
    - `plugins/factory/scripts/landing.py`: `unbuilt_signals()` reads its guard from the declaration
      and clears kept lines by done rounds alone (reusing `factory.done_patches()`);
      `_unreviewed_at_test()` gives a put-back change's unreviewed patch paths through a new
      `patch_unreviewed()`, which reuses `patch_unamended()`, `_patch_item()` and `_unlanded()`; the
      `REVIEWED:` reading comes out of `patch_snapshot()` as `_patch_reviewed()`, so both share it.
    - `plugins/factory/scripts/patch_round.py`: `patch_kept()` counts only done rounds' ask records.
    - `scripts/sdlc.py`: `patching_step()` beside `decide_step()`; `_close_line()` says it; `status`'s
      ready loop reads `patch` for a put-back change with the records ledger.
    - `scripts/board.py`: `next_action()` takes the words from `sdlc.patching_step()`.
    - `tests/test_patch_lifecycle.py` (new): the declaration, its transitions, the reader table, the
      finder and the landing guard.
    - `tests/test_land.py`: R1, R2, R3 (the last step of
      `test_land_check_signals_or_excludes_a_kept_change` replaced by the walk) and R5.
    - `tests/test_patch_round.py`: R4. `tests/test_board.py`: R7 and R8.
    - `plugins/factory/README.md`, `plugins/factory/skills/land/SKILL.md` (Step 1),
      `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`: R15, with
      `.sdlc/work/519-patch-round-lifecycle/checks.md` as its check.

    Not changed: `autopilot.py` (it already holds and weighs `unbuilt`), `patch_state()`,
    `patch_reading()`, `SIGNAL_KINDS`, and what `patch` and `patch-verdicts` write.

    ## Work order

    1. **The landing's guard**: the declaration, then `unbuilt_signals()` reading it: a running round's
       signal first, a stopped one's as it was, any other state named. Kept lines clear on a done round.
    2. **The lines are offered again**: `patch_kept()` by done rounds, without which slice 1's signal
       could never clear after a stop.
    3. **A put-back change's unreviewed patch**: `patch_unreviewed()`.
    4. **`status` and the board**: `patching_step()`, both callers, and the `patch` reading in `status`.
    5. **What holds the readers to it**: `tests/test_patch_lifecycle.py`.
    6. **The docs**, and `checks.md`.

    ## Tests

    - R1: `test_land.py::test_a_running_patch_round_is_a_wait_at_the_landing`.
    - R2: `test_land.py::test_auto_never_lands_a_change_being_patched`.
    - R3: `test_land.py::test_land_check_signals_or_excludes_a_kept_change`, its walk.
    - R4: `test_patch_round.py::test_a_kept_line_is_offered_until_a_done_round_names_it`, and
      `::test_a_stopped_rounds_changes_outlive_the_round_sent_to_build_them`.
    - R5: `test_land.py::test_a_put_back_changes_unreviewed_patch_is_a_signal`.
    - R6: the existing signal tests, unedited but for R3's step.
    - R7, R8: `test_board.py::test_a_put_back_changes_landing_line_follows_its_patch_round`.
    - R9 to R13: `test_patch_lifecycle.py`, a test or two each.
    - R14: the gate. R15: `checks.md`, `The docs name a running patch round`.

    ## Rollback

    `git revert` undoes all of it: no record's shape changes and nothing new is stored. An ask record
    written after this change may name a landing round an earlier stopped one also named; the code
    before it reads that as it reads any ask record.
    EOF
    grep -n "PATCH_ASK_RE\b\|PATCH_RECORDS\b" scripts/run_records.py | head -3; sed -n 1300,1316p scripts/run_records.py; time uv run --group dev pytest -q tests/test_patch_round.py 2>&1 | tail -4
Exit: 0
Output:
    def _done_patches(folder: Path, ledger: Path | None) -> set[int]:
        """The patch rounds `ledger` vouches ended `done`: `factory.py`'s `done_patches()`."""
        found = [PATCH_ASK_RE.match(p.name) for p in (folder / "build").glob("patch-*.ask.md")]
        done = set()
        for k in (int(m.group(1)) for m in found if m):
            name = {key: rel.format(k=k) for key, rel in PATCH_RECORDS.items()}
            if all(_vouched_record(folder, name[r], ledger) is not None for r in ("ask", "done")):
                done.add(k)
        return done


    def patch_reading(folder: Path, ledger: Path | None = None) -> dict | None:
    Creating virtual environment at: .venv
    Installed 12 packages in 20ms
    .............                                                            [100%]
    13 passed in 7.87s
    uv run --group dev pytest -q tests/test_patch_round.py 2>&1  4.25s user 3.44s system 87% cpu 8.766 total
    tail -4  0.00s user 0.00s system 0% cpu 8.766 total

### Call 27

Command:
    cat > /tmp/e519.py <<'EOF'
    from pathlib import Path
    p=Path("tests/test_land.py"); s=p.read_text()
    old=s[s.index('''    ask = factory.patch_path(folder, 1, "ask")
        ask.parent.mkdir(parents=True, exist_ok=True)
        kept = f"KEPT: land-1: behaviour: {KEPT_ONE}\\nBASE-TREE: {'b' * 40}\\n"
    '''):s.index("def test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself(")]
    new='''    # A round that names it clears it only once it is done (519 R3): running or stopped, it stays.
        vouch = _patch_records(folder, monkeypatch)
        names = f"KEPT: land-1: behaviour: {KEPT_ONE}\\n"
        vouch(1, ask=names)
        signals = _run(capsys, L.cmd_land_check, root, [])[1]["batch"][0]["signals"]
        assert said in signals, ("running", signals)
        vouch(1, stop="STOP\\nWHY: red\\n")
        signals = _run(capsys, L.cmd_land_check, root, [])[1]["batch"][0]["signals"]
        assert said in signals, ("stopped", signals)
        vouch(2, ask=names, done="DONE\\nREVIEWED: no\\n")
        code, out = _run(capsys, L.cmd_land_check, root, [])
        assert out["batch"][0]["signals"] == [] and out["clear"] is True, out


    def _patch_records(folder: Path, monkeypatch):
        """A writer of patch round `k`'s records in change `folder`, `write(k, ask=…, stop=…, done=…)`,
        each one the ledger vouches for; an ask record's `BASE-TREE:` line is added to it."""
        written, real = set(), factory.vouched

        def write(k: int, **records: str) -> None:
            for kind, text in records.items():
                path = factory.patch_path(folder, k, kind)
                path.parent.mkdir(parents=True, exist_ok=True)
                text += f"BASE-TREE: {'b' * 40}\\n" if kind == "ask" else ""
                path.write_text(text, encoding="utf-8", newline="\\n")
                written.add(path)

        monkeypatch.setattr(factory, "vouched", lambda r, f, p: p in written or real(r, f, p))
        return write


    def test_a_running_patch_round_is_a_wait_at_the_landing(tmp_path, capsys, monkeypatch) -> None:
        """519 R1: while a change's newest patch round runs, `land-check` gives it an `unbuilt` signal
        that says to wait, ahead of its other `unbuilt` ones, so a batch with nothing else to signal is
        never clear; the change is in the batch, never excluded, and the question holds the words."""
        L = factory.landing
        root, folder = _checked_alone(tmp_path, monkeypatch)
        vouch = _patch_records(folder, monkeypatch)
        vouch(1, ask="DIRECTION: R1\\n")
        code, out = _run(capsys, L.cmd_land_check, root, [])
        said = ("patch round 1 is running: wait for it, or /sdlc-factory:build 001 if its session "
                "ended")  # fmt: skip
        assert code == 0 and [c["change"] for c in out["batch"]] == ["001-kept"], out
        entry = out["batch"][0]
        assert (entry["signals"], entry["signal_kinds"]) == ([said], ["unbuilt"]), entry
        assert out["clear"] is False and not out["excluded"], out
        assert said in out["question"], out["question"]
        _land_round(folder, 1, (KEPT_ONE,), kept=(f"behaviour: {KEPT_ONE}",))
        (folder / "decisions.md").write_text(
            "# Decisions\\n\\n- [x] D1 (code round 1, default): Page at 50? → decided: 100\\n",
            encoding="utf-8",
        )
        entry = _run(capsys, L.cmd_land_check, root, [])[1]["batch"][0]
        assert entry["signals"][0] == said and len(entry["signals"]) == 3, entry
        assert entry["signal_kinds"] == ["unbuilt"] * 3, entry


    @needs_uv
    def test_auto_never_lands_a_change_being_patched(tmp_path, capsys) -> None:
        """519 R2: `land --by auto` on a change whose patch round runs, with no other signal, is
        refused with the round's, and nothing is committed or written."""
        root = _repo(tmp_path)
        tree = _ready(root, "patching", "patching's one")
        folder = _folder(tree)
        ask = factory.patch_path(folder, 1, "ask")
        text = f"DIRECTION: R1\\nBASE-TREE: {factory.worktree_tree(tree)}\\n"
        factory._vouch(tree, folder, ask, text)
        ask.write_text(text, encoding="utf-8", newline="\\n")

        def held() -> tuple:
            files = {p: p.read_bytes() for p in folder.rglob("*") if p.is_file()}
            return _git(tree, "rev-parse", "HEAD"), _git(tree, "status", "--porcelain"), files

        before = held()
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
        assert (code, out["state"], out["refusals"]) == (1, "refused", [
            "the gate is the person's: patch round 1 is running: wait for it, or "
            "/sdlc-factory:build 001 if its session ended"
        ]), out  # fmt: skip
        assert held() == before


    '''
    s=s.replace(old,new)
    s=s.replace('''never clear, until a patch round opened since names that round; never an exclusion."""''','''never clear, until a patch round that names that round is done; never an exclusion."""''')
    p.write_text(s)
    EOF
    python3 /tmp/e519.py; git diff --stat; uv run --group dev pytest -q tests/test_land.py -k "running_patch_round or auto_never_lands or signals_or_excludes_a_kept" 2>&1 | grep -E "^E  |passed|failed" | cut -c1-250
Exit: 0
Output:
     tests/test_land.py | 86 +++++++++++++++++++++++++++++++++++++++++++++++++-----
     1 file changed, 79 insertions(+), 7 deletions(-)
    E       AssertionError: ('running', [])
    E       assert 'the landing review kept 1 change(s) in land-1: /sdlc-factory:build 001 builds them' in []
    E       AssertionError: {'change': '001-kept', 'worktree': '<tmp>/pytest-of-<user>/pytest-4028/test_a_running_patch_round_is_0/host', 'decision': 'READY', 'impact': 'minor', ...}
    E       assert ([], []) == (['patch roun..., ['unbuilt'])
    E
    E         At index 0 diff: [] != ['patch round 1 is running: wait for it, or /sdlc-factory:build 001 if its session ended']
    E         Use -v to get more diff
    E       AssertionError: {'change': '001-patching', 'state': 'committed', 'refusals': [], 'filed_nits': [], ...}
    E       assert (0, 'committed', []) == (1, 'refused'...ssion ended'])
    E
    E         At index 0 diff: 0 != 1
    E         Use -v to get more diff
    3 failed, 309 deselected in 1.74s

### Call 28

Command:
    cat > /tmp/e519b.py <<'EOF'
    from pathlib import Path
    p=Path("scripts/run_records.py"); s=p.read_text()
    s=s.replace('''def patch_reading(folder: Path, ledger: Path | None = None) -> dict | None:
    ''','''# A patch round's lifecycle (519), declared here once: its states, what moves it from one to the
    # next (from, to, the factory command), and the states a landing may take. `None` is no round, as
    # both readers of the state, `patch_reading()` and `factory.py`'s `patch_state()`, give it, so it is
    # no state of its own. Nothing stores the state: it is worked out from the vouched records on every
    # read. Every function that reads it answers for each state in `tests/test_patch_lifecycle.py`'s
    # table.
    PATCH_LIFECYCLE = {
        "states": ("running", "done", "stopped"),
        "transitions": (
            (None, "running", "patch"),
            ("done", "running", "patch"),
            ("stopped", "running", "patch"),
            ("running", "done", "patch-verdicts --record"),
            ("running", "stopped", "patch-verdicts --record"),
        ),
        "lands": (None, "done"),
    }


    def patch_reading(folder: Path, ledger: Path | None = None) -> dict | None:
    ''',1)
    p.write_text(s)
    p=Path("plugins/factory/scripts/landing.py"); s=p.read_text()
    a=s.index("def unbuilt_signals("); b=s.index("def land_signals(")
    s=s[:a]+'''def unbuilt_signals(root: Path, folder: Path) -> list[str]:
        """What the build doesn't follow yet, each an `unbuilt` signal (456 R7), so a batch holding
        one never passes itself: a newest patch round in a state `run_records.PATCH_LIFECYCLE` doesn't
        let land (519), one running a wait, first, since autopilot's hold quotes the first alone; the
        answers `unbuilt_answers()` returns; the newest landing round's kept lines (`kept_at_landing()`)
        and a fix carried from an earlier landing (`carried_fix()`), each until a done patch round's ask
        record names it; and, last, a newest patch round that stopped. Each names the patch round as
        the way on."""
        build = f"/sdlc-factory:build {folder.name.split('-', 1)[0]}"
        out = []
        if found := factory.unbuilt_answers(root, folder):
            ids = ", ".join(u["id"] for u in found)
            out.append(f"answers the build doesn't follow: {ids}: {build} builds them")
        asks, done = factory.patch_asks(root, folder), factory.done_patches(root, folder)
        built = [ask for k, ask in asks.items() if k in done]
        if kept := kept_at_landing(folder):
            if f"land-{kept['round']}" not in {k["round"] for ask in built for k in ask["kept"]}:
                out.append(f"the landing review kept {len(kept['lines'])} change(s) in "
                           f"land-{kept['round']}: {build} builds them")  # fmt: skip
        if carried := carried_fix(root, folder):
            if not any(carried["ask"] in ask["directions"] for ask in built):
                out.append(f"a fix asked at an earlier landing is carried, {carried['ask']}: {build} "
                           "builds it")  # fmt: skip
        state = factory.patch_state(root, folder)
        if state and state["state"] not in factory.run_records.PATCH_LIFECYCLE["lands"]:
            said = f"patch round {state['round']}"
            if state["state"] == "stopped":
                out.append(f"{said} stopped: {state['why']}: {build} again")
            elif state["state"] == "running":
                out.insert(0, f"{said} is running: wait for it, or {build} if its session ended")
            else:
                out.insert(0, f"{said} is {state['state']}: {build}")
        return out


    '''+s[b:]
    p.write_text(s)
    EOF
    python3 /tmp/e519b.py; uv run --group dev pytest -q tests/test_land.py tests/test_patch_round.py -k "kept or patch or unbuilt or unreviewed or carr or auto_never" -n 4 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...............................................                          [100%]
    47 passed in 8.42s

### Call 29

Command:
    uv run --group dev pytest -q tests/test_land.py -k "running_patch_round or auto_never_lands or signals_or_excludes_a_kept" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-200
Exit: 0
Output:
    E       AssertionError: ('running', ['patch round 1 is running: wait for it, or /sdlc-factory:build 001 if its session ended'])
    E       assert 'the landing review kept 1 change(s) in land-1: /sdlc-factory:build 001 builds them' in ['patch round 1 is running: wait for it, or /sdlc-factory:build 001 if its session ended']
    FAILED tests/test_land.py::test_land_check_signals_or_excludes_a_kept_change
    1 failed, 2 passed, 309 deselected in 0.97s

### Call 30

Command:
    uv run --group dev pytest -q tests/test_land.py -k "running_patch_round or auto_never_lands or signals_or_excludes_a_kept" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-200
Exit: 0
Output:
    E       AssertionError: {'change': '001-kept', 'worktree': '<tmp>/pytest-of-<user>/pytest-4031/test_a_running_patch_round_is_0/host', 'decision':
    E       assert ([], []) == (['patch roun..., ['unbuilt'])
    E
    E         At index 0 diff: [] != ['patch round 1 is running: wait for it, or /sdlc-factory:build 001 if its session ended']
    E         Use -v to get more diff
    E       AssertionError: {'change': '001-patching', 'state': 'committed', 'refusals': [], 'filed_nits': [], ...}
    E       assert (0, 'committed', []) == (1, 'refused'...ssion ended'])
    E
    E         At index 0 diff: 0 != 1
    E         Use -v to get more diff
    FAILED tests/test_land.py::test_a_running_patch_round_is_a_wait_at_the_landing
    FAILED tests/test_land.py::test_auto_never_lands_a_change_being_patched - Ass...
    2 failed, 1 passed, 309 deselected in 1.17s

### Call 31

Command:
    cat > /tmp/e519c.py <<'EOF'
    from pathlib import Path
    p=Path("tests/test_patch_round.py"); s=p.read_text()
    mark='''@pytest.mark.portable
    def test_every_patch_step_has_a_readme_row() -> None:
    '''
    new='''def _stop_on_a_red_gate(root: Path, capsys, k: int) -> None:
        """Patch round `k`, just opened, through its builder's report and three red gates to its stop
        record; the base branch's gate passes again after."""
        _gate_config(root, "false")
        _report(root, k)
        for _ in range(8):
            out = _verdicts(root, capsys, record=True)
            if out["next"] == "gate":
                _run(capsys, factory.cmd_gate, root, "008", False, False, True)
            elif out["next"] == "fix":
                with factory.patch_path(_folder(root), k, "fixes").open("a") as f:
                    f.write("fix\\n")
            else:
                break
        assert (out["next"], out["recorded"]) == ("stop", True), out
        _gate_config(root, "true")


    def _to_done(root: Path, capsys, k: int) -> None:
        """Patch round `k`, just opened, through its report and a green gate to its done record."""
        _report(root, k)
        assert _run(capsys, factory.cmd_gate, root, "008", False, False, True)[0] == 0
        assert _verdicts(root, capsys, record=True)["next"] == "done"


    def test_a_kept_line_is_offered_until_a_done_round_names_it(
        tmp_path, capsys, no_evidence_check
    ) -> None:
        """519 R4: a landing's kept line whose patch round stopped on a red gate is offered to the next
        round, which writes it in its ask record; once that one is done, neither `start` nor the
        landing's signals name it. While a round runs, `start` still lists what it builds."""
        root = _ready(tmp_path)
        folder = _folder(root)
        kept = folder / "reviews" / "land-1"
        kept.mkdir(parents=True)
        (kept / "behaviour.md").write_text("VERDICT: CHANGES\\n- CHANGE: a.py:1: say more\\n", "utf-8")
        (kept / "verified.md").write_text("- KEPT: behaviour: a.py:1: say more\\n", encoding="utf-8")
        line = "land-1: behaviour: a.py:1: say more"
        signal = "the landing review kept 1 change(s) in land-1"
        assert _patch(root, capsys)[1]["kept"] == [line]
        assert _start(root, capsys)[1]["patch"]["kept"] == [line], "while it runs"
        _stop_on_a_red_gate(root, capsys, 1)
        assert _start(root, capsys)[1]["patch"]["kept"] == [line], "after it stopped"
        assert _patch(root, capsys)[1]["round"] == 2
        ask = factory.patch_path(folder, 2, "ask").read_text(encoding="utf-8")
        assert f"KEPT: {line}\\n" in ask, ask
        assert any(signal in s for s in factory.landing.unbuilt_signals(root, folder)), "not done yet"
        _to_done(root, capsys, 2)
        assert not any(signal in s for s in factory.landing.unbuilt_signals(root, folder))
        assert _start(root, capsys)[1]["patch"]["kept"] == [], "a done round built it"


    def test_a_stopped_rounds_changes_outlive_the_round_sent_to_build_them(
        tmp_path, capsys, no_evidence_check
    ) -> None:
        """519 R4: the changes a stopped patch round's review asked for are offered again when the
        round sent to build them stopped too, on a red gate that leaves no review of its own; once a
        round that names them is done, no more."""
        root = _ready(tmp_path)
        folder = _folder(root)
        assert _patch(root, capsys)[0] == 0
        where = factory.patch_path(folder, 1, "reviews")
        where.mkdir(parents=True)
        (where / "code.md").write_text("VERDICT: CHANGES\\n- CHANGE: a.py:1: say more\\n", "utf-8")
        ended = {"round": 1, "next": "stop", "why": "the review asked for 1 change(s)"}
        assert factory.patch_round._record_patch_end(root, folder, ended) is None
        line = "patch-1: code: a.py:1: say more"
        assert _patch(root, capsys)[1]["kept"] == [line]
        _stop_on_a_red_gate(root, capsys, 2)
        assert _start(root, capsys)[1]["patch"]["kept"] == [line]
        assert _patch(root, capsys)[1]["kept"] == [line]
        _to_done(root, capsys, 3)
        assert _start(root, capsys)[1]["patch"]["kept"] == []


    '''
    assert mark in s
    s=s.replace(mark,new+mark); p.write_text(s)
    EOF
    python3 /tmp/e519c.py; uv run --group dev pytest -q tests/test_patch_round.py -k "kept_line_is_offered or outlive" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-200
Exit: 0
Output:
    E       AssertionError: while it runs
    E       assert [] == ['land-1: beh...:1: say more']
    E
    E         Right contains one more item: 'land-1: behaviour: a.py:1: say more'
    E         Use -v to get more diff
    E       AssertionError: assert [] == ['patch-1: co...:1: say more']
    E
    E         Right contains one more item: 'patch-1: code: a.py:1: say more'
    E         Use -v to get more diff
    FAILED tests/test_patch_round.py::test_a_kept_line_is_offered_until_a_done_round_names_it
    FAILED tests/test_patch_round.py::test_a_stopped_rounds_changes_outlive_the_round_sent_to_build_them
    2 failed, 13 deselected in 1.68s

### Call 32

Command:
    cat > /tmp/e519d.py <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/patch_round.py"); s=p.read_text()
    a=s.index("def patch_kept("); b=s.index("def _unlanded_shipped(")
    s=s[:a]+'''def patch_kept(root: Path, folder: Path, asks: dict[int, dict]) -> list[str]:
        """The kept lines a patch round is offered (R9), `<round>: <role>: <change>`: the newest
        landing round's kept lines (`landing.kept_at_landing()`), then the changes each stopped patch
        round's review asked for, newest first, each until a done round's ask names that round (519
        R4): a round that stopped, or still runs, built nothing yet, so its lines are offered again."""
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


    '''+s[b:]
    p.write_text(s)
    EOF
    python3 /tmp/e519d.py; uv run --group dev pytest -q tests/test_patch_round.py tests/test_train.py -k "patch or kept" -n 4 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-200
Exit: 0
Output:
    22 passed in 15.78s

### Call 33

Command:
    uv run --group dev pytest -q tests/test_patch_round.py -k "kept_line_is_offered or outlive" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-200
Exit: 0
Output:
    E       AssertionError: while it runs
    E       assert [] == ['land-1: beh...:1: say more']
    E
    E         Right contains one more item: 'land-1: behaviour: a.py:1: say more'
    E         Use -v to get more diff
    E       AssertionError: assert [] == ['patch-1: co...:1: say more']
    E
    E         Right contains one more item: 'patch-1: code: a.py:1: say more'
    E         Use -v to get more diff
    FAILED tests/test_patch_round.py::test_a_kept_line_is_offered_until_a_done_round_names_it
    FAILED tests/test_patch_round.py::test_a_stopped_rounds_changes_outlive_the_round_sent_to_build_them
    2 failed, 13 deselected in 1.35s

### Call 34

Command:
    cat > /tmp/e519e.py <<'EOF'
    from pathlib import Path
    p=Path("tests/test_land.py"); s=p.read_text()
    mark='''@needs_uv
    def test_a_hand_edit_after_the_approver_is_a_signal_and_recorded('''
    new='''@needs_uv
    def test_a_put_back_changes_unreviewed_patch_is_a_signal(tmp_path, capsys) -> None:
        """519 R5: on a change whose landing commit is made, as a train that put it back leaves it, a
        done patch round that ran no review gives `changed since its last review:` for its own paths,
        never one that can't land, until `land` amends it in. A reviewed round gives none, nor does an
        unreviewed one before it; a round whose ask record won't read gives `no snapshot`."""
        root = _repo(tmp_path)
        tree = _ready(root, "patched", "patched's one")
        folder = _folder(tree)
        assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[1]["state"] == "committed"
        (root / ".gitignore").write_text(".claude/worktrees/\\nout/\\n", encoding="utf-8", newline="\\n")
        _git(root, "commit", "-q", "-am", "main ignores out/")

        def patched(k: int, text: str, reviewed: bool) -> None:
            ask = f"DIRECTION: R1\\nBASE-TREE: {factory.worktree_tree(tree)}\\n"
            factory._vouch(tree, folder, factory.patch_path(folder, k, "ask"), ask)
            factory.patch_path(folder, k, "ask").write_text(ask, encoding="utf-8", newline="\\n")
            (tree / "patched.txt").write_text(text, encoding="utf-8", newline="\\n")
            (tree / "out").mkdir(exist_ok=True)
            (tree / "out" / "gate.log").write_text(text, encoding="utf-8")
            ended = {"round": k, "next": "done", "review": {"due": reviewed}}
            assert factory.patch_round._record_patch_end(tree, folder, ended) is None

        def unreviewed() -> list[str]:
            entry = _run(capsys, factory.landing.cmd_land_check, root, [])[1]["batch"][0]
            kinds = zip(entry["signals"], entry["signal_kinds"], strict=True)
            return [s for s, kind in kinds if kind == "unreviewed"]

        assert unreviewed() == [], "landed, no patch round"
        patched(1, "said more\\n", reviewed=False)
        assert unreviewed() == ["changed since its last review: patched.txt"]
        ask = factory.patch_path(folder, 1, "ask")
        kept = ask.read_text(encoding="utf-8")
        garbled = kept + "not a line it holds\\n"
        factory._vouch(tree, folder, ask, garbled)
        ask.write_text(garbled, encoding="utf-8", newline="\\n")
        assert unreviewed() == ["no snapshot of its last review"], "a round that won't read asks"
        factory._vouch(tree, folder, ask, kept)
        ask.write_text(kept, encoding="utf-8", newline="\\n")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
        assert code == 1 and "changed since its last review: patched.txt" in out["refusals"][0], out

        (tree / "out" / "gate.log").unlink()
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        assert "patched.txt" in _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()
        assert unreviewed() == [], "amended in"

        patched(2, "said again\\n", reviewed=False)
        assert unreviewed() == ["changed since its last review: patched.txt"]
        patched(3, "said it better\\n", reviewed=True)
        assert unreviewed() == [], "a reviewed round, and what came before it"


    '''
    assert mark in s
    s=s.replace(mark,new+mark,1); p.write_text(s)
    EOF
    python3 /tmp/e519e.py; uv run --group dev pytest -q tests/test_land.py -k "put_back_changes_unreviewed" 2>&1 | grep -E "^E  |^FAILED|passed|failed|^tests.*Error" | cut -c1-200
Exit: 0
Output:
    E       AssertionError: assert [] == ['changed sin... patched.txt']
    E
    E         Right contains one more item: 'changed since its last review: patched.txt'
    E         Use -v to get more diff
    tests/test_land.py:5533: AssertionError
    FAILED tests/test_land.py::test_a_put_back_changes_unreviewed_patch_is_a_signal
    1 failed, 312 deselected in 2.24s

### Call 35

Command:
    cat > /tmp/e519f.py <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/scripts/landing.py"); s=p.read_text()
    old=s[s.index("def patch_snapshot("):s.index("def land_unreviewed(")]
    new='''def _patch_reviewed(folder: Path, k: int) -> bool:
        """Whether done patch round `k` was reviewed: its done record's `REVIEWED: yes`."""
        lines = factory.patch_path(folder, k, "done").read_text(encoding="utf-8").splitlines()
        said = next((m.group(1) for x in lines if (m := factory.PATCH_REVIEWED_RE.match(x))), "no")
        return said == "yes"


    def patch_snapshot(root: Path, folder: Path, reviewed: bool = False) -> dict[str, str] | None:
        """The newest done patch round's snapshot (`build/patch-<k>.snapshot`, vouched), or with
        `reviewed` the newest whose done record says `REVIEWED: yes` (456 R17); None with none."""
        for k in sorted(factory.done_patches(root, folder), reverse=True):
            if reviewed and not _patch_reviewed(folder, k):
                continue
            path = factory.patch_path(folder, k, "snapshot")
            if factory.vouched(root, folder, path):
                return factory.read_snapshot_file(path)
        return None


    def patch_unreviewed(root: Path, folder: Path) -> list[str] | None:
        """The paths of a landed change's done patch rounds that no reviewer read and its landing
        commit doesn't hold yet (519 R5): each round in `patch_unamended()` that ran no review and is
        newer than the newest reviewed one, the precedence `patch_snapshot()` gives at `stage: test`,
        its paths as the amend itself reads them (`_patch_item()`) less what can never land
        (`_unlanded()`). None when a round won't read, so the landing asks."""
        done = factory.done_patches(root, folder)
        read = max((k for k in done if _patch_reviewed(folder, k)), default=0)
        asks, paths = factory.patch_asks(root, folder), set()
        for k in factory.patch_round.patch_unamended(root, folder):
            if k < read or _patch_reviewed(folder, k):
                continue
            item, why = _patch_item(root, folder, k, asks.get(k))
            if why:
                return None
            paths.update(item["paths"])
        base = factory._base(root) if paths else None
        never = _unlanded(root, base, sorted(paths)) if base else set()
        return sorted(paths - never)


    '''
    s=s.replace(old,new)
    old=s[s.index("def _unreviewed_at_test("):s.index("def land_message(")]
    new='''def _unreviewed_at_test(root: Path, folder: Path, cfg: dict) -> list[str] | None:
        """`land_unreviewed()` for a change at `stage: test`, before any landing rebase can move a
        file, or one `sdlc.py ship` stamped `shipped` before its commit failed (277): with no commit
        made, no rebase has moved anything either, so a rerun reads what the first attempt read.
        For one already landed, its commit made, only what its patch rounds since changed unreviewed
        (`patch_unreviewed()`, 519), never the snapshot, which a rebase may have left behind."""
        stage = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8")).get(
            "stage"
        )
        if stage == "test" or (stage == "shipped" and factory._commit_failed(root, folder)):
            return land_unreviewed(root, folder, cfg)
        return patch_unreviewed(root, folder)


    '''
    s=s.replace(old,new)
    p.write_text(s)
    EOF
    python3 /tmp/e519f.py; uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_autopilot.py -k "put_back or unreviewed or patch or no_review_read or hand_edit or kept" -n 4 2>&1 | grep -E "^E  |^FAILED|passed|failed|^tests.*Error" | cut -c1-200
Exit: 0
Output:
    23 passed in 17.10s

### Call 36

Command:
    uv run --group dev pytest -q tests/test_land.py -k "put_back_changes_unreviewed" 2>&1 | grep -E "^E  |^FAILED|passed|failed|^tests.*Error" | cut -c1-200
Exit: 0
Output:
    E       AssertionError: a reviewed round, and what came before it
    E       assert ['changed sin... patched.txt'] == []
    E
    E         Left contains one more item: 'changed since its last review: patched.txt'
    E         Use -v to get more diff
    tests/test_land.py:5554: AssertionError
    FAILED tests/test_land.py::test_a_put_back_changes_unreviewed_patch_is_a_signal
    1 failed, 312 deselected in 3.83s

### Call 37

Command:
    uv run --group dev pytest -q tests/test_land.py -k "put_back_changes_unreviewed" 2>&1 | grep -E "^E  |^FAILED|passed|failed|^tests.*Error" | cut -c1-200
Exit: 0
Output:
    E       AssertionError: assert ['changed sin... patched.txt'] == ['changed sin... patched.txt']
    E
    E         At index 0 diff: 'changed since its last review: out/gate.log, patched.txt' != 'changed since its last review: patched.txt'
    E         Use -v to get more diff
    tests/test_land.py:5533: AssertionError
    FAILED tests/test_land.py::test_a_put_back_changes_unreviewed_patch_is_a_signal
    1 failed, 312 deselected in 1.64s

### Call 38

Command:
    uv run --group dev pytest -q tests/test_land.py -k "put_back_changes_unreviewed" 2>&1 | grep -E "^E  |^FAILED|passed|failed|^tests.*Error" | cut -c1-200
Exit: 0
Output:
    1 passed, 312 deselected in 3.77s

### Call 39

Command:
    cat > /tmp/e519g.py <<'EOF'
    from pathlib import Path
    p=Path("tests/test_board.py"); s=p.read_text()
    mark='''def _cells(row) -> tuple[str, list[str]]:
    '''
    new='''@pytest.mark.portable
    def test_a_put_back_changes_landing_line_follows_its_patch_round(repo, monkeypatch, capsys) -> None:
        """519 R7, R8: `status`'s Landing line for a change a train put back, behind the base branch,
        waits for its patch round while one runs, in the words the board's `next` says, with no mark to
        rebase and ship again; with none, or a done or a stopped one, it names the factory's landing. A
        change shipped by hand keeps its own line."""
        folder = _worktree(repo, "033-draft-back", 1, "shipped", commit=["src/back.py"], factory=True)
        _git(sdlc.checkout_of(folder), "commit", "-q", "--allow-empty", "-m", "Draft back",
             "-m", f"{factory.run_records.LANDED}: by=person")  # fmt: skip
        hand = _hand_at_state(repo, "landing")
        _patch_at(repo, sdlc.checkout_of(folder).parent / hand / ".sdlc" / "work" / hand, 1)
        _git(repo, "commit", "-q", "--allow-empty", "-m", "main moves")

        def line(ident: str = "033") -> str:
            landing = _sections(_status(repo, monkeypatch, capsys)[0])["Landing"]
            [found] = [ln for ln in landing if ln.startswith(f"    {ident}  ")]
            return found.split(" → ", 1)[1]

        lands = "/sdlc-factory:land 033  (behind main by 1: rebase and ship again)"
        assert line() == lands, "no round"
        for k, end in ((1, "done"), (2, "stop"), (3, None)):
            _patch_at(repo, folder, k)
            waits = (f"the factory is patching it, in patch round {k}: wait for it, or "
                     "/sdlc-factory:build 033 if its session ended")  # fmt: skip
            assert line() == waits == _cards(repo)["033-draft-back"]["next"], "running"
            if end:
                _patch_at(repo, folder, k, report=True, gate=GREEN, end=end)
                assert line() == lands, end
                assert _cards(repo)["033-draft-back"]["next"] == "/sdlc-factory:land 033", end
        assert line("067").startswith("/sdlc:close 067"), "never put back"


    '''
    assert s.count(mark)==1
    s=s.replace(mark,new+mark); p.write_text(s)
    EOF
    python3 /tmp/e519g.py; grep -n "def _hand_at_state" -A30 tests/test_board.py | head -45; uv run --group dev pytest -q tests/test_board.py -k "landing_line_follows" 2>&1 | grep -E "^E  |^FAILED|passed|failed|^tests.*Error" | cut -c1-250
Exit: 0
Output:
    3495-    cards = _cards(repo)
    3496-    assert cards[factory_name]["column"] == cards[hand_name]["column"] == state, (
    3497-        cards[factory_name]["column"], cards[hand_name]["column"],
    3498-    )  # fmt: skip
    3499-
    3500-
    3501-@pytest.mark.portable
    3502-def test_a_factory_landing_is_landing_before_and_after_its_commit(repo) -> None:
    3503-    """145 R15: a landing in flight is Landing at `test` (before its commit) and `shipped`."""
    3504-    _landing_at(repo, "checks", stage="test", rnd=None, moves=0)
    3505-    _landing_at(repo, "gate", name="031-draft-after")
    3506-    cards = _cards(repo)
    3507-    assert cards["030-draft-land"]["column"] == cards["031-draft-after"]["column"] == "landing"
    E           AssertionError: running
    E           assert '/sdlc-factor...d ship again)' == 'the factory ...session ended'
    E
    E             - the factory is patching it, in patch round 1: wait for it, or /sdlc-factory:build 033 if its session ended
    E             + /sdlc-factory:land 033  (behind main by 1: rebase and ship again)
    FAILED tests/test_board.py::test_a_put_back_changes_landing_line_follows_its_patch_round
    1 failed, 703 deselected in 1.57s

### Call 40

Command:
    cat > /tmp/e519h.py <<'EOF'
    from pathlib import Path
    p=Path("scripts/sdlc.py"); s=p.read_text()
    s=s.replace('''def answered(rec: dict) -> bool:
    ''','''def patching_step(rec: dict) -> str | None:
        """The wait for a patch round under way (456 R5, 516 R16, 519), from `patch`
        (`run_records.patch_reading()`), at `test` or on a change a train put back at `shipped`
        (`put_back`): the factory's step, ahead of the landing it stopped; None with none running.
        `status`'s Landing line and the board's next step both say it."""
        patch, stage = rec.get("patch") or {}, rec.get("stage")
        if patch.get("state") != "running":
            return None
        if not (stage == "test" or stage == "shipped" and rec.get("put_back")):
            return None
        return (
            f"the factory is patching it, in patch round {patch['round']}: wait for it, "
            f"or /sdlc-factory:build {rec['id']} if its session ended"
        )


    def answered(rec: dict) -> bool:
    ''',1)
    s=s.replace('''    """A shipped or dropped change's line, naming `/sdlc:close`, or `/sdlc-factory:land` for one a
        stopped train put back (`put_back()`, 487): marked dropped, or behind the base branch while its
        landing hasn't stopped (a stopped one says so on its `needs you:` line)."""
    ''','''    """A shipped or dropped change's line, naming `/sdlc:close`, or `/sdlc-factory:land` for one a
        stopped train put back (`put_back()`, 487), or the wait while a patch round runs on that one
        (`patching_step()`, 519), unmarked: marked dropped, or behind the base branch while its
        landing hasn't stopped (a stopped one says so on its `needs you:` line)."""
        if wait := patching_step(rec | {"stage": rec.get("kind")}):
            return f"    {rec['id']}  {rec['slug']:<28} → {wait}"
    ''',1)
    s=s.replace('''        rec["put_back"] = rec["kind"] == "shipped" and put_back(home, rec["branch"], a["trunk"])
    ''','''        rec["put_back"] = rec["kind"] == "shipped" and put_back(home, rec["branch"], a["trunk"])
            # And whether a patch round runs on it (519), read as the board reads it: with no records
            # ledger, none.
            where = _ledger_dir(home) if rec["put_back"] else None
            rec["patch"] = where and run_records.patch_reading(
                folder, where / run_records.RECORDS_LEDGER
            )
    ''',1)
    p.write_text(s)
    p=Path("scripts/board.py"); s=p.read_text()
    a=s.index('''    patching = (entry.get("patch") or {}).get("state") == "running"
    '''); b=s.index('''    # A landing under way is the factory's, before its commit and after: never the hand-run
    ''')
    s=s[:a]+'''    # A patch round under way, at `test` or on a change a train put back, in `status`'s words (519):
        # the factory's, ahead of the landing it stopped and of `shipped`'s own step.
        if step := sdlc.patching_step(entry):
            return step
    '''+s[b:]
    p.write_text(s)
    EOF
    python3 /tmp/e519h.py; git diff scripts/sdlc.py scripts/board.py | grep "^[+-]"; uv run --group dev pytest -q tests/test_board.py -n 4 -k "landing_line_follows or patch or put_back or next or precedence or status" 2>&1 | grep -E "^E  |^FAILED|passed|failed|^tests.*Error" | cut -c1-250; grep -n "def _ledger_dir" -A8 scripts/sdlc.py
Exit: 0
Output:
    +    stopped train put back (`put_back()`, 487), or the wait while a patch round runs on that one
    +    (`patching_step()`, 519), unmarked: marked dropped, or behind the base branch while its
    +    if wait := patching_step(rec | {"stage": rec.get("kind")}):
    +        return f"    {rec['id']}  {rec['slug']:<28} → {wait}"
    +        # And whether a patch round runs on it (519), read as the board reads it: with no records
    +        # ledger, none.
    +        where = _ledger_dir(home) if rec["put_back"] else None
    +        rec["patch"] = where and run_records.patch_reading(
    +            folder, where / run_records.RECORDS_LEDGER
    +        )
    69 passed, 19 skipped in 7.56s
    4823:def _ledger_dir(root: Path) -> Path | None:
    4824-    """The git common dir, where the factory's records ledger lives; None outside a repo."""
    4825-    return git_common_dir(root)
    4826-
    4827-
    4828-# A landed change's deploy until it is done (448, 488): `{<change>: {state, command, at,
    4829-# started?, exit?, line?, tail?, why?, person_command?}}` in the git common dir, state like the
    4830-# caches, never in a tree. `state` is `deploying`, `stopped` or `waiting`, facts alone: close
    4831-# writes `deploying` under `_main_lock()` with its `Close` commit, `started` just before it starts

### Call 41

Command:
    grep -n "wait := patching_step" -B8 -A3 scripts/sdlc.py
Exit: 0
Output:
    14083-    return line
    14084-
    14085-
    14086-def _close_line(rec: dict, a: dict) -> str:
    14087-    """A shipped or dropped change's line, naming `/sdlc:close`, or `/sdlc-factory:land` for one a
    14088-    stopped train put back (`put_back()`, 487), or the wait while a patch round runs on that one
    14089-    (`patching_step()`, 519), unmarked: marked dropped, or behind the base branch while its
    14090-    landing hasn't stopped (a stopped one says so on its `needs you:` line)."""
    14091:    if wait := patching_step(rec | {"stage": rec.get("kind")}):
    14092-        return f"    {rec['id']}  {rec['slug']:<28} → {wait}"
    14093-    mark = "  (dropped)" if rec.get("kind") == "dropped" else ""
    14094-    if not mark and rec.get("behind") and not rec.get("needs"):

### Call 42

Command:
    uv run --group dev pytest -q tests/test_board.py -k "landing_line_follows" 2>&1 | grep -E "^E  |^FAILED|passed|failed|^tests.*Error" | cut -c1-250
Exit: 0
Output:
    E           AssertionError: running
    E           assert '/sdlc-factor...d ship again)' == 'the factory ...session ended'
    E
    E             - the factory is patching it, in patch round 1: wait for it, or /sdlc-factory:build 033 if its session ended
    E             + /sdlc-factory:land 033  (behind main by 1: rebase and ship again)
    FAILED tests/test_board.py::test_a_put_back_changes_landing_line_follows_its_patch_round
    1 failed, 703 deselected in 1.21s

### Call 43

Command:
    uv run --group dev pytest -q tests/test_board.py -k "landing_line_follows" 2>&1 | tail -1; which node
Exit: 0
Output:
    1 passed, 703 deselected in 3.34s
    <home>/.nvm/versions/node/v20.0.0/bin/node

### Call 44

Command:
    cat > /tmp/find519.py <<'EOF'
    import ast
    from pathlib import Path
    KEYS={"patch","patch_rounds"}
    for p in [*sorted(Path("scripts").glob("*.py")),*sorted(Path("plugins/factory/scripts").glob("*.py"))]:
        for f in ast.parse(p.read_text()).body:
            if not isinstance(f,(ast.FunctionDef,ast.ClassDef)): continue
            for n in ast.walk(f):
                if isinstance(n,ast.Call):
                    name=getattr(n.func,"attr",getattr(n.func,"id",None))
                    if name in("patch_state","patch_reading"): print(p.name,f.name,"call",name)
                    if name=="get" and n.args and isinstance(n.args[0],ast.Constant) and n.args[0].value in KEYS: print(p.name,f.name,"get",n.args[0].value)
                if isinstance(n,ast.Subscript) and isinstance(n.slice,ast.Constant) and n.slice.value in KEYS: print(p.name,f.name,type(n.ctx).__name__,n.slice.value)
    EOF
    python3 /tmp/find519.py; sed -n 6640,6662p plugins/factory/scripts/factory.py; sed -n 1070,1125p tests/test_factory_agent.py; grep -n "def patch_builds\|def patch_short" -A14 plugins/factory/scripts/factory.py
Exit: 0
Output:
    7943-    if patch["carried"]:
    7944-        what.append(f"the carried fix {patch['carried']['ask']}")
    7945-    return " and ".join(what) or "your words"
    7946-
    7947-
    7948:def patch_short(name: str, patch: dict, check: str | None) -> tuple[str, list[str]]:
    7949-    """A patch round's short form (499 R4): the opening line naming the round and what it builds,
    7950-    its answer ids among them, and `⚠ ` no gate when the base names no round check."""
    7951-    if patch["running"]:
    7952-        return f"Yes goes on with patch round {patch['round']} on {name}, where it stopped.", []
    7953-    opening = (
    7954-        f"Yes opens patch round {patch['round']} on {name}: the builder, resumed, builds "
    7955-        f"{patch_builds(patch)}, left uncommitted with the decision and stage as they stand."
    7956-    )
    7957-    return opening, [] if check else [NO_GATE_EYE]
    7958-
    7959-
    7960-@command(
    7961-    "patch",
    7962-    "open a patch round on a change at stage test, after the person's yes",

### Call 45

Command:
    cat > tests/test_patch_lifecycle.py <<'EOF'
    """The patch round's lifecycle (519): `run_records.PATCH_LIFECYCLE` declares its states, what moves
    it from one to the next and which of them a landing may take, and these hold the code to it. A state
    added there and left out of a reader fails here: give it its records in `RECORDS`, and each reader
    its cell in `READERS`."""

    from __future__ import annotations

    import ast
    from pathlib import Path

    import pytest
    from factory_helpers import NAME, ROOT, _change, _gate_config, _run, factory, sdlc

    # A patch round is the person's: this suite may run inside a builder's own session.
    pytestmark = pytest.mark.usefixtures("as_the_person")
    board = sdlc._load_board()
    LIFECYCLE = factory.run_records.PATCH_LIFECYCLE
    STATES = (None, *LIFECYCLE["states"])
    COMMANDS = sorted({command for _, _, command in LIFECYCLE["transitions"]})

    # The records that put patch round 1 in each state, each one the ledger vouches for.
    RECORDS = {
        None: {},
        "running": {"ask": "ANSWER: D1\nBASE-TREE: {tree}\n"},
        "done": {"ask": "ANSWER: D1\nBASE-TREE: {tree}\n", "done": "DONE\nREVIEWED: no\n"},
        "stopped": {"ask": "ANSWER: D1\nBASE-TREE: {tree}\n", "stop": "STOP\nWHY: red\n"},
    }


    def _at(where: Path, state: str | None) -> tuple[Path, Path]:
        """Change 008 at `stage: test`, READY, with an answer its build doesn't follow and a gate that
        passes, its patch round in `state`: its root and its folder."""
        assert state in RECORDS, f"give {state!r} its records in RECORDS"
        root = _change(where, 2, "test")
        _gate_config(root, "true")
        folder = root / ".sdlc" / "work" / NAME
        (folder / "decision.md").write_text("DECISION: READY\n\nIt does.\n", encoding="utf-8")
        (folder / "decisions.md").write_text(
            "# Decisions\n\n- [x] D1 (code round 1, default): Page at 50? → decided: 100\n",
            encoding="utf-8",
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
        return mine and mine["state"]


    # ---------------------------------------------------------------- the declaration (R9, R10)


    @pytest.mark.parametrize("state", STATES)
    def test_both_readers_give_each_declared_state(tmp_path, state) -> None:
        """R9: a change whose records put its patch round in a declared state reads as that state, by
        `factory.py`'s reader and `run_records.py`'s alike."""
        assert _state(*_at(tmp_path, state)) == state


    @pytest.mark.portable
    def test_every_transition_names_declared_states_and_a_real_command() -> None:
        """R9: each transition goes between declared states (from none only to open), by a command
        `factory.py` registers with the flags it names; and a landing takes only declared states."""
        for source, to, command in LIFECYCLE["transitions"]:
            assert source in STATES and to in LIFECYCLE["states"], (source, to, command)
            name, *flags = command.split()
            assert name in factory.COMMANDS, command
            taken = {n for spec in factory.COMMANDS[name].specs for n in spec[1]}
            assert set(flags) <= taken, command
        assert set(LIFECYCLE["lands"]) <= set(STATES)


    def _green(root: Path, folder: Path, capsys) -> None:
        factory.patch_path(folder, 1, "report").write_text("Patched.\n", encoding="utf-8")
        assert _run(capsys, factory.cmd_gate, root, "008", False, False, True)[0] == 0


    def _forged(root: Path, folder: Path, capsys) -> None:
        factory.patch_path(folder, 1, "report").write_text("Patched.\n", encoding="utf-8")
        factory.patch_path(folder, 1, "gate").write_text("GATE: PASS\n", encoding="utf-8")


    # A running round ends one way or the other by what its records hold: a gate that passed, or a gate
    # record the script never wrote. Every other pair runs on the state's own records.
    WAYS = {("running", "patch-verdicts --record"): (_green, _forged)}


    def test_each_command_makes_its_declared_transitions_and_no_other(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """R10: each declared command, run on a change in each state, ends in a state declared for that
        pair, and leaves the state as it was where none is; every declared transition is reached."""
        monkeypatch.setattr(factory.evidence, "evidence_problems", lambda *a, **k: [])
        reached = set()
        for i, state in enumerate(STATES):
            for command in COMMANDS:
                declared = {to for source, to, by in LIFECYCLE["transitions"]
                            if (source, by) == (state, command)}  # fmt: skip
                for j, way in enumerate(WAYS.get((state, command), (None,))):
                    root, folder = _at(tmp_path / f"{i}-{command.split()[0]}-{j}", state)
                    if way:
                        way(root, folder, capsys)
                    name, *flags = command.split()
                    args = factory._parser("", True).parse_args([name, "008", *flags])
                    _run(capsys, factory.COMMANDS[name].run, root, args)
                    now = _state(root, folder)
                    assert now in (declared or {state}), (state, command, now)
                    if declared:
                        reached.add((state, now, command))
        assert reached == set(LIFECYCLE["transitions"])


    # ---------------------------------------------------------------- the readers (R11, R12)


    def _reading(root: Path, folder: Path) -> dict:
        """The change as `status` and the board read it: a factory run at `test`."""
        read = sdlc.run_records.reading(folder, _ledger(root))
        return {**read, "id": "008", "stage": "test", "mode": "factory"}


    def _signals(root: Path, folder: Path, run) -> list[str]:
        found = factory.landing.unbuilt_signals(root, folder)
        return [s for s in found if s.startswith("patch round")]


    def _offer(root: Path, folder: Path, run) -> tuple:
        offer = factory.patch_round.patch_offer(root, folder, "test")[0]
        return offer["round"], offer["running"]


    def _next(root: Path, folder: Path, run) -> tuple:
        out = factory.patch_round.patch_verdicts(root, folder, factory.load_config(root)[0])
        return out["next"], out["recorded"]


    def _gate(root: Path, folder: Path, run) -> str:
        out = run(factory.cmd_gate, root, "008", False, False, True)[1]
        return out.get("verdict") or out["refusals"][0]


    def _agent(root: Path, folder: Path, run) -> str:
        out = run(factory.cmd_agent, root, "008", "patch", None, None)[1]
        return out.get("problem") or out["refusals"][0]


    def _needs(root: Path, folder: Path, run) -> list[str]:
        return sdlc.needs_of(_reading(root, folder))


    def _column(root: Path, folder: Path, run) -> str:
        rec = {**_reading(root, folder), "unbuilt": []}
        return sdlc.column({**rec, "needs": sdlc.needs_of(rec)})


    def _step(root: Path, folder: Path, run) -> str | None:
        return sdlc.patching_step({**_reading(root, folder), "stage": "shipped", "put_back": True})


    def _live(root: Path, folder: Path, run) -> str | None:
        rows = sdlc.run_records.patch_round_rows(folder, _ledger(root))
        got = board._patching({"stage": "shipped", "put_back": True, "patch_rounds": rows})
        return got and got["step"]


    NO_ROUND = "no patch round is running: patch opens one"
    STUB = "the stand-in session ran"
    WAIT = "wait for it, or /sdlc-factory:build 008 if its session ended"
    # What each function that decides by a patch round's state says of it in each state (R11): the
    # function, as `<module>.<name>`, how it is asked, and its answer by state.
    READERS = {
        "landing.unbuilt_signals": (_signals, {
            None: [], "done": [], "running": [f"patch round 1 is running: {WAIT}"],
            "stopped": ["patch round 1 stopped: red: /sdlc-factory:build 008 again"],
        }),
        "patch_round.patch_offer": (_offer, {
            None: (1, False), "running": (1, True), "done": (2, False), "stopped": (2, False),
        }),
        "patch_round.patch_verdicts": (_next, {
            None: ("stop", False), "running": ("build", False), "done": ("done", True),
            "stopped": ("stop", True),
        }),
        "factory._gate_step": (_gate, {
            None: NO_ROUND, "running": "PASS", "done": NO_ROUND, "stopped": NO_ROUND,
        }),
        "factory.cmd_agent": (_agent, {
            None: "patch-verdicts says 'stop', not 'build'", "running": STUB,
            "done": "patch-verdicts says 'done', not 'build'",
            "stopped": "patch-verdicts says 'stop', not 'build'",
        }),
        "sdlc.needs_of": (_needs, {
            None: ["build answers D1"], "running": [], "done": ["build answers D1"],
            "stopped": ["patch round 1 stopped: red", "build answers D1"],
        }),
        "sdlc.column": (_column, {
            None: "ready", "running": "building", "done": "ready", "stopped": "needs-you",
        }),
        "sdlc.patching_step": (_step, {
            None: None, "running": f"the factory is patching it, in patch round 1: {WAIT}",
            "done": None, "stopped": None,
        }),
        "board._patching": (_live, {None: None, "running": "build", "done": None, "stopped": None}),
    }  # fmt: skip
    # The functions that read a patch round's state and pass it on, deciding nothing by it, each why.
    PASSES_ON = {
        "run_records.reading": "puts the reading in what `needs_of()` and the card are given",
        "sdlc.cli_status": "puts the reading on a put-back change's record, for `patching_step()`",
    }


    def _missing(lifecycle: dict, readers: dict) -> list[tuple]:
        """Each reader and state, none included, with no cell."""
        states = (None, *lifecycle["states"])
        return [(name, s) for name, (_, cells) in readers.items() for s in states if s not in cells]


    @pytest.mark.portable
    def test_every_reader_has_a_cell_for_every_state() -> None:
        """R11: a state declared and left out of a reader is named, as a sample with one more is."""
        more = {**LIFECYCLE, "states": (*LIFECYCLE["states"], "sampled")}
        assert _missing(more, READERS) == [(name, "sampled") for name in READERS]
        assert _missing(LIFECYCLE, READERS) == []


    @pytest.mark.parametrize("state", STATES)
    def test_every_reader_says_what_its_cell_does(tmp_path, capsys, monkeypatch, state) -> None:
        """R11: each reader, asked of a change whose patch round is in `state`, says its cell."""
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], STUB, None))
        root, folder = _at(tmp_path, state)
        said = {name: ask(root, folder, lambda fn, *args: _run(capsys, fn, *args))
                for name, (ask, _) in READERS.items()}  # fmt: skip
        assert said == {name: cells.get(state, "no cell") for name, (_, cells) in READERS.items()}


    def _reads_the_state(module: str, source: str) -> set[str]:
        """Each top-level function of script `module` that reads a patch round's state: it calls
        `patch_state()` or `patch_reading()`, or, in `sdlc.py` and `board.py`, which are handed the
        reading, takes a `patch` or `patch_rounds` key."""
        keys = {"patch", "patch_rounds"} if module in ("sdlc", "board") else set()

        def reads(node: ast.AST) -> bool:
            if isinstance(node, ast.Subscript) and isinstance(node.ctx, ast.Load):
                return isinstance(node.slice, ast.Constant) and node.slice.value in keys
            if not isinstance(node, ast.Call):
                return False
            name = getattr(node.func, "attr", getattr(node.func, "id", None))
            if name == "get" and node.args and isinstance(node.args[0], ast.Constant):
                return node.args[0].value in keys
            return name in ("patch_state", "patch_reading")

        return {
            f"{module}.{fn.name}"
            for fn in ast.parse(source).body
            if isinstance(fn, ast.FunctionDef | ast.AsyncFunctionDef) and any(map(reads, ast.walk(fn)))
        }


    @pytest.mark.portable
    def test_no_reader_of_the_state_is_left_out_of_the_table() -> None:
        """R12: every function in the scripts that reads a patch round's state is in the table or passes
        it on, and neither names one that no longer does. The finder is shown to catch a sample."""
        sample = (
            "def called(r, f):\n    return factory.patch_state(r, f)\n"
            "def got(rec):\n    return (rec.get('patch') or {}).get('state')\n"
            "def taken(rec):\n    return [r['state'] for r in rec['patch_rounds']]\n"
            "def written(rec):\n    rec['patch'] = None\n"
            "def other(rec):\n    return rec['stage']\n"
        )
        assert _reads_the_state("board", sample) == {"board.called", "board.got", "board.taken"}
        assert _reads_the_state("landing", sample) == {"landing.called"}, "a config's `patch` is none"
        scripts = [*(ROOT / "scripts").rglob("*.py"), *(ROOT / "plugins/factory/scripts").glob("*.py")]
        found = set().union(*(_reads_the_state(p.stem, p.read_text("utf-8")) for p in scripts))
        assert found == set(READERS) | set(PASSES_ON), "give each reader its cells in READERS"


    # ---------------------------------------------------------------- the landing's guard (R13)


    def test_the_landing_takes_only_the_states_the_declaration_lets_land(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """R13: `land-check` gives a change a patch-round signal in exactly the states the declaration
        doesn't let land, a state it has no words for named; and the declaration is what it reads."""
        monkeypatch.setattr(factory.landing, "_preflight", lambda folder, tree: ({}, ""))

        def signals(root: Path) -> list[str]:
            out = _run(capsys, factory.landing.cmd_land_check, root, [])[1]
            [entry] = out["batch"]
            found = [s for s in entry["signals"] if s.startswith("patch round")]
            kinds = dict(zip(entry["signals"], entry["signal_kinds"], strict=True))
            assert all(kinds[s] == "unbuilt" for s in found) and not (found and out["clear"]), out
            return found

        for state in STATES:
            root, _ = _at(tmp_path / str(state), state)
            assert bool(signals(root)) == (state not in LIFECYCLE["lands"]), state
        held = {"round": 2, "state": "sampled", "why": None}
        monkeypatch.setattr(factory, "patch_state", lambda root, folder: held)
        assert signals(root) == ["patch round 2 is sampled: /sdlc-factory:build 008"]
        monkeypatch.setitem(LIFECYCLE, "lands", (*LIFECYCLE["lands"], "sampled"))
        assert signals(root) == []
    EOF
    uv run --group dev pytest -q tests/test_patch_lifecycle.py -n 4 2>&1 | grep -E "^E  |^FAILED|passed|failed|^tests.*Error" | cut -c1-300
Exit: 0
Output:
    13 passed in 2.47s

### Call 46

Command:
    uv run --group dev pytest -q tests/test_patch_lifecycle.py -n 4 2>&1 | grep -E "^E  |^FAILED|passed|failed|^tests.*Error" | cut -c1-260
Exit: 0
Output:
    E       assert 'paused' in {None: {}, 'running': {'ask': 'ANSWER: D1\nBASE-TREE: {tree}\n'}, 'done': {'ask': 'ANSWER: D1\nBASE-TREE: {tree}\n', 'done': 'DONE\nREVIEWED: no\n'}, 'stopped': {'ask': 'ANSWER: D1\nBASE-TREE: {tree}\n', 'stop': '
    tests/test_patch_lifecycle.py:33: AssertionError
    E       AssertionError: give 'paused' its records in RECORDS
    E       assert 'paused' in {None: {}, 'running': {'ask': 'ANSWER: D1\nBASE-TREE: {tree}\n'}, 'done': {'ask': 'ANSWER: D1\nBASE-TREE: {tree}\n', 'done': 'DONE\nREVIEWED: no\n'}, 'stopped': {'ask': 'ANSWER: D1\nBASE-TREE: {tree}\n', 'stop': '
    tests/test_patch_lifecycle.py:33: AssertionError
    E       AssertionError: give 'paused' its records in RECORDS
    E       assert 'paused' in {None: {}, 'running': {'ask': 'ANSWER: D1\nBASE-TREE: {tree}\n'}, 'done': {'ask': 'ANSWER: D1\nBASE-TREE: {tree}\n', 'done': 'DONE\nREVIEWED: no\n'}, 'stopped': {'ask': 'ANSWER: D1\nBASE-TREE: {tree}\n', 'stop': '
    tests/test_patch_lifecycle.py:33: AssertionError
    E       AssertionError: assert [('landing.un...ampled'), ...] == [('landing.un...ampled'), ...]
    E
    E         At index 0 diff: ('landing.unbuilt_signals', 'paused') != ('landing.unbuilt_signals', 'sampled')
    E         Left contains 9 more items, first extra item: ('factory.cmd_agent', 'sampled')
    E         Use -v to get more diff
    tests/test_patch_lifecycle.py:235: AssertionError
    FAILED tests/test_patch_lifecycle.py::test_both_readers_give_each_declared_state[paused]
    FAILED tests/test_patch_lifecycle.py::test_every_reader_says_what_its_cell_does[paused]
    FAILED tests/test_patch_lifecycle.py::test_each_command_makes_its_declared_transitions_and_no_other
    FAILED tests/test_patch_lifecycle.py::test_the_landing_takes_only_the_states_the_declaration_lets_land
    FAILED tests/test_patch_lifecycle.py::test_every_reader_has_a_cell_for_every_state
    5 failed, 10 passed in 2.30s

### Call 47

Command:
    uv run --group dev pytest -q tests/test_patch_lifecycle.py -n 4 -k "both_readers" 2>&1 | grep -E "^E  |^FAILED|passed|failed|^tests.*Error" | cut -c1-260
Exit: 0
Output:
    E       AssertionError: assert {'round': 1, ... 'why': 'red'} == {'round': 1, ... 'why': 'red'}
    E
    E         Omitting 2 identical items, use -vv to show
    E         Differing items:
    E         {'state': 'running'} != {'state': 'stopped'}
    E         Use -v to get more diff
    tests/test_patch_lifecycle.py:60: AssertionError
    FAILED tests/test_patch_lifecycle.py::test_both_readers_give_each_declared_state[stopped]
    1 failed, 3 passed in 1.36s

### Call 48

Command:
    cat > /tmp/e519i.py <<'EOF'
    from pathlib import Path
    p=Path("tests/test_patch_lifecycle.py"); s=p.read_text()
    s=s.replace('''    more = {**LIFECYCLE, "states": (*LIFECYCLE["states"], "sampled")}
        assert _missing(more, READERS) == [(name, "sampled") for name in READERS]
        assert _missing(LIFECYCLE, READERS) == []
    ''','''    sample = {"one": (None, {None: "", "running": ""}), "two": (None, {None: "", "sampled": ""})}
        states = {"states": ("running", "sampled")}
        assert _missing(states, sample) == [("one", "sampled"), ("two", "running")]
        gone = _missing(LIFECYCLE, READERS)
        assert not gone, "no cell for " + ", ".join(f"{state} in {name}" for name, state in gone)
    ''')
    p.write_text(s)
    EOF
    python3 /tmp/e519i.py; sed -i.bak 's/("running", "done", "stopped"),/("running", "done", "stopped", "paused"),/' /dev/null 2>/dev/null; rm -f /dev/null.bak; true
Exit: 75
Output:
    519-patch-round-lifecycle: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 49

Command:
    uv run --group dev pytest -q tests/test_patch_lifecycle.py -n 4 -k "every_state" 2>&1 | grep -E "^E  |^FAILED|passed|failed|^tests.*Error" | cut -c1-560
Exit: 0
Output:
    E       AssertionError: assert [('landing.un...ampled'), ...] == [('landing.un...ampled'), ...]
    E
    E         At index 0 diff: ('landing.unbuilt_signals', 'paused') != ('landing.unbuilt_signals', 'sampled')
    E         Left contains 9 more items, first extra item: ('factory.cmd_agent', 'sampled')
    E         Use -v to get more diff
    tests/test_patch_lifecycle.py:235: AssertionError
    FAILED tests/test_patch_lifecycle.py::test_every_reader_has_a_cell_for_every_state
    1 failed in 0.58s

### Call 50

Command:
    ls -la /dev/null; grep -n 'if record and out\["next"\] in' plugins/factory/scripts/patch_round.py; grep -n 'and patch.get("state") != "running":' scripts/sdlc.py; git status --short
Exit: 0
Output:
    crw-rw-rw-  1 root  wheel  0x3000002 Dec 22 07:10 /dev/null
    488:    if record and out["next"] in ("done", "stop") and not out["recorded"] and out["round"]:
    7887:        if (unbuilt := rec.get("unbuilt")) and patch.get("state") != "running":
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/patch_round.py
     M scripts/board.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_land.py
     M tests/test_patch_round.py
    ?? .sdlc/work/519-patch-round-lifecycle/
    ?? tests/test_patch_lifecycle.py

### Call 51

Command:
    python3 /tmp/e519i.py; grep -n "no cell for" tests/test_patch_lifecycle.py
Exit: 0
Output:
    python3: can't open file '/tmp/e519i.py': [Errno 2] No such file or directory

### Call 52

Command:
    uv run --group dev pytest -q tests/test_patch_lifecycle.py -k "every_state" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-560
Exit: 0
Output:
    E       AssertionError: assert [('landing.un...ampled'), ...] == [('landing.un...ampled'), ...]
    E
    E         At index 0 diff: ('landing.unbuilt_signals', 'paused') != ('landing.unbuilt_signals', 'sampled')
    E         Left contains 9 more items, first extra item: ('factory.cmd_agent', 'sampled')
    E         Use -v to get more diff
    FAILED tests/test_patch_lifecycle.py::test_every_reader_has_a_cell_for_every_state
    1 failed, 14 deselected in 0.14s

### Call 53

Command:
    uv run --group dev pytest -q tests/test_patch_lifecycle.py -k "every_state" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-560
Exit: 0
Output:
    E       AssertionError: no cell for paused in landing.unbuilt_signals, paused in patch_round.patch_offer, paused in patch_round.patch_verdicts, paused in factory._gate_step, paused in factory.cmd_agent, paused in sdlc.needs_of, paused in sd
    E       assert not [('landing.unbuilt_signals', 'paused'), ('patch_round.patch_offer', 'paused'), ('patch_round.patch_verdicts', 'paused'), ('factory._gate_step', 'paused'), ('factory.cmd_agent', 'paused'), ('sdlc.needs_of', 'paused'), ...]
    FAILED tests/test_patch_lifecycle.py::test_every_reader_has_a_cell_for_every_state
    1 failed, 14 deselected in 0.11s

### Call 54

Command:
    uv run --group dev pytest -q tests/test_patch_lifecycle.py tests/test_board.py -k "lifecycle or landing_line_follows" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-330
Exit: 0
Output:
    E       assert {'board._patc...h_offer', ...} == {'board._patc...erdicts', ...}
    E
    E         Extra items in the left set:
    E         'board.next_action'
    E         Use -v to get more diff
    E           AssertionError: running
    E           assert False == ('running' not in (None, 'done'))
    E            +  where False = bool([])
    E            +    where [] = <function test_the_landing_takes_only_the_states_the_declaration_lets_land.<locals>.signals at 0x1082a4300>(PosixPath('<tmp>/pytest-of-<user>/pytest-4060/tes
    E           AssertionError: running
    E           assert 'the factory ...session ended' == 'the factory is patching it'
    E
    E             - the factory is patching it
    E             + the factory is patching it, in patch round 1: wait for it, or /sdlc-factory:build 033 if its session ended
    FAILED tests/test_patch_lifecycle.py::test_each_command_makes_its_declared_transitions_and_no_other
    FAILED tests/test_patch_lifecycle.py::test_every_reader_says_what_its_cell_does[running]
    FAILED tests/test_patch_lifecycle.py::test_no_reader_of_the_state_is_left_out_of_the_table
    FAILED tests/test_patch_lifecycle.py::test_the_landing_takes_only_the_states_the_declaration_lets_land
    FAILED tests/test_board.py::test_a_put_back_changes_landing_line_follows_its_patch_round
    5 failed, 9 passed, 703 deselected in 9.07s

### Call 55

Command:
    git diff scripts plugins; grep -n "patch round\|kept line" scripts/sdlc.py plugins/factory/scripts/landing.py plugins/factory/scripts/patch_round.py plugins/factory/scripts/autopilot.py scripts/run_records.py | cut -c1-190
Exit: 0
Output:
    plugins/factory/scripts/patch_round.py:496:    """A patch round's prompts (R11), each only at the step `patch-verdicts` names: the builder
    plugins/factory/scripts/patch_round.py:497:    resumed on the round's answers, kept lines and direction (`patch`), on its red gate
    plugins/factory/scripts/patch_round.py:553:    """The done patch rounds (`done_patches()`) of change `folder` whose paths no vouched
    plugins/factory/scripts/patch_round.py:565:    """The done patch rounds of change `folder` whose vouched `build/patch-<k>.amended` says they
    plugins/factory/scripts/autopilot.py:1399:    """The scaffold `new` wrote, its frontmatter kept line for line (`id:` as it is, never through
    plugins/factory/scripts/autopilot.py:1529:            # What the build doesn't follow yet (456 R27): only the person's patch round builds it.
    plugins/factory/scripts/autopilot.py:1531:                f"an answer, kept change or patch round the build doesn't follow yet: "
    plugins/factory/scripts/autopilot.py:1532:                f"{unbuilt[0]}; only the person's patch round builds it"
    scripts/run_records.py:135:# register (held in `entries.md` at the landing, R7), or sent back for a fix a patch round builds
    scripts/run_records.py:1012:    (`unbuilt()`), and `patch`, the newest patch round (`patch_reading()`), each read with the
    scripts/run_records.py:1013:    records `ledger` (456 R4): with none, no directed record or patch round counts. The
    scripts/run_records.py:1119:# A patch round (456): another build round at `stage: test`, or on a change a train put back,
    scripts/run_records.py:1200:    that its directed and answered records, and a patch round's ask and done records, count only
    scripts/run_records.py:1306:    """The patch rounds `ledger` vouches ended `done`: `factory.py`'s `done_patches()`."""
    scripts/run_records.py:1316:# A patch round's lifecycle (519), declared here once: its states, what moves it from one to the
    scripts/run_records.py:1336:    """The newest patch round whose ask record `ledger` vouches for, `{round, state, why}`: a copy
    scripts/run_records.py:1347:    """Every patch round an ask record names, in order, vouched or not."""
    scripts/run_records.py:1353:    """How a patch round whose records are `name` stands, `{state, why}`: `done` with a vouched
    scripts/run_records.py:1388:    """Each patch round whose ask record `ledger` vouches for, in order, as a card's row (516
    scripts/run_records.py:1529:    """What a factory run left, as a board card shows it: its rounds, its patch rounds' rows

### Call 56

Command:
    git grep -nE "stopped patch round|patch round (that|opened|has|which)|carried fix|as unreviewed|\`unreviewed\`|unreviewed=|put[- ]back change|train put back" -- '*.md' ':!.sdlc/work' | cut -c1-230; sed -n 180,222p docs/CONTRIBUTING.md; grep -n "run_records" docs/CONTRIBUTING.md docs/REFERENCE.md | cut -c1-200
Exit: 0
Output:
    inverted, and ask whether the test would still pass. If it would, the test is tautological: rewrite
    it to fail there, or delete it, naming the test that already fails when that rule breaks.

    To look across many tests, run the cheap syntactic flags first, then read only the hits: an
    assert whose two sides call the same function, an assert reachable only under a branch, a source
    or file read (`inspect.getsource`, a `.py`, `board.html` or `SKILL.md` read) in a test whose name
    claims behaviour, a monkeypatched name that reappears in an assert. For a source-text test, follow
    the callees: a rule is often broken one call below the function the test greps, as release's
    reading of the register was, through `unreleased()` and `analyze()` (502). A substring is no call,
    either: `_terms(` also matches `_main_terms(`. When in doubt, a mutation
    check settles it: delete or invert the protected line, run the one test, see it fail on its
    assertion, then put the line back.

    The pinned-copy tests are not tautological: they assert two copies of a parsing rule are the
    same (AGENTS.md, *The factory*), and each side is a separate definition in its own file, so a
    change to one copy alone fails them.

    ## The skills' cases

    docs/REFERENCE.md:2581:  `scripts/run_records.py`, the one reader of a run's records, which both scripts load, the

### Call 57

Command:
    sed -n 50,62p skills/status/SKILL.md; sed -n 178,192p skills/status/SKILL.md; sed -n 52,82p plugins/factory/skills/build/patch-round.md; grep -n "patching\|put back\|put_back" tests/test_skills.py tests/test_status.py | head; sed -n 2515,2532p docs/REFERENCE.md
Exit: 0
Output:
    the stop's why and `/sdlc-factory:build NNN` as the way on; a round no review read stays an
    `unreviewed` signal at the landing, and a change a train put back takes the round's paths into its
    landing commit when it lands again. Autopilot never opens or steps a patch round.
    `auto=`, and its ship and close read `autopilot`: three values, never read as one another, and
    an intent autopilot opened says `opened_by: autopilot`, which `vet` reads and `status` shows. A
    change landed with paths that changed after its
    last review round (a hand edit after the approver) says how many on the same line,
    `Sdlc-Landed: by=person unreviewed=<n>`, or `unreviewed=unknown` when the run left no snapshot to
    compare, with the paths in the commit's body, never in a trailer. A change whose impact the
    person changed at the landing (`yes, with a change`) says so on the same line,
    `Sdlc-Landed: by=person impact=<part> proposed=<part|unset>`, the person's and the approver's,
    before any `unreviewed=`; a landing without them shipped the approver's impact. Its last field
    says how the landing was gated, `gate=<kind>`, written by `land --close` from the passing gate
    that covered the change: `full` (`check` ran on its own stacked commit), `reused` (its round gate
    passed on the tree that lands, and nothing ran), `rest` (`commands.land_rest` ran what its round
    check left out), `train` (an earlier gate at the train's tip, on a later change's commit) or
    `none` (the base names no `commands.check`); a line without it, every landing from before, is
    unknown, never a gate. Close carries
    the unreviewed count to `Sdlc-Totals` as `unreviewed=`, beside `auto=`, on a landed change whose
    commit has it; no other change has the field.

### Call 58

Command:
    cat > /tmp/docs519.py <<'EOF'
    from pathlib import Path
    def sub(path, *pairs):
        p=Path(path); s=p.read_text()
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s)
    sub("plugins/factory/README.md",
    ('''  a patch round (below): `/sdlc-factory:build NNN` offers the kept lines, and its next landing is
      never clear until a patch round opened since names them (an `unbuilt` signal). The same holds
      for an answer the build doesn't follow, a fix an earlier landing carried
      (`runs/land-fix-carried`), and a patch round that stopped. A train that ejects or stops a
    ''','''  a patch round (below): `/sdlc-factory:build NNN` offers the kept lines, and its next landing is
      never clear until a done patch round names them (an `unbuilt` signal). The same holds
      for an answer the build doesn't follow, a fix an earlier landing carried
      (`runs/land-fix-carried`), a running patch round, whose signal says to wait for it, and one that
      stopped. A train that ejects or stops a
    '''),
    ('''  landing review kept, a carried fix, a stopped patch round), acceptance checks not already
    ''','''  landing review kept, a carried fix, a running or a stopped patch round), acceptance checks not already
    '''),
    ('''in the loop), a kept landing line no patch round has named since, a carried fix no done patch round
    made. `ask`,''','''in the loop), a kept landing line no done patch round has named, a carried fix no done patch round
    made. `ask`,'''),
    ('''`Answers not built · build it first`), the landing gives an `unbuilt` signal for each, so a batch
    holding one never approves itself, and the way on is `/sdlc-factory:build NNN`.
    ''','''`Answers not built · build it first`), the landing gives an `unbuilt` signal for each, so a batch
    holding one never approves itself, and the way on is `/sdlc-factory:build NNN`.

    A patch round is `running` from `patch` until `patch-verdicts --record` ends it `done` or
    `stopped`, and a change lands clear only with none, or a done one. While it runs the landing's
    first `unbuilt` signal is `patch round <k> is running: wait for it, or /sdlc-factory:build NNN if
    its session ended`, a wait and never a stop, so no batch holding it approves itself.
    '''),
    ('''`patch-verdicts --record` ends it, `done` or `stop`. No arbiter runs: changes a reviewer asks for
    stop the round, and the next one offers them as kept. No approver''','''`patch-verdicts --record` ends it, `done` or `stop`. No arbiter runs: changes a reviewer asks for
    stop the round, and the next one offers them as kept. A kept line is offered to every round until
    one that names it is done, so the round after one that stopped may find some already built, and
    its report says so. No approver'''),
    ('''its paths in the landing's `unreviewed` signal. The landing then commits''','''its paths in the landing's `unreviewed` signal, on a change a train put back too, until its landing
    commit takes them in. The landing then commits'''),
    ('''answer, kept change, carried fix or stopped patch round the build doesn't follow yet), held as
    ''','''answer, kept change or carried fix the build doesn't follow yet, or a running or stopped patch
    round), held as
    '''),
    ('''`scripts/patch_round.py`, loaded and bound the same way, its constants and record readers left in
    `factory.py`, but for its records' names, read in `run_records.py`.''','''`scripts/patch_round.py`, loaded and bound the same way, its constants and record readers left in
    `factory.py`, but for its records' names and its lifecycle (`PATCH_LIFECYCLE`), read in
    `run_records.py`.'''),
    )
    sub("plugins/factory/skills/land/SKILL.md",
    ('''the build doesn't follow yet (`unbuilt`: an answer no build round built, changes its last landing
    review kept, a fix carried from a landing before the patch round, or a patch round that stopped,
    each naming `/sdlc-factory:build <NNN>`, whose patch round builds them; the landing never edits
    code),''','''the build doesn't follow yet (`unbuilt`: an answer no build round built, changes its last landing
    review kept that no done patch round names, a fix carried from a landing before the patch round, or
    a patch round that stopped, each naming `/sdlc-factory:build <NNN>`, whose patch round builds them,
    or a running patch round, which says to wait for it, never a stop; the landing never edits
    code),'''),
    )
    sub("docs/REFERENCE.md",
    ('''train's gate, and a factory landing in flight on its change's line. The board's next step says the
    same, but on a put-back change whose patch round runs, where it waits for the round (`the factory
    is patching it, in patch round <k>: …`), as it does at `test`.
    ''','''train's gate, and a factory landing in flight on its change's line. While a patch round runs on a
    put-back change, its line is the wait instead, `→ the factory is patching it, in patch round <k>:
    wait for it, or /sdlc-factory:build NNN if its session ended`, with no mark to rebase, and names
    the landing again once the round is done or stopped. The board's next step says the same, and
    waits for a patch round at `test` too.
    '''),
    ('''runs/land-step.md`. The landing never edits code: a change whose landing review kept changes, or
    whose build doesn't follow an answer yet (the card's `Answers not built` row, an `unbuilt` signal at the
    landing), goes back to''','''runs/land-step.md`. The landing never edits code: a change whose landing review kept changes, or
    whose build doesn't follow an answer yet (the card's `Answers not built` row, an `unbuilt` signal at the
    landing, as a patch round still running is), goes back to''') if "runs/land-step.md`. The landing never edits code: a change whose" in Path("docs/REFERENCE.md").read_text() else ('''landing), goes back to `/sdlc-factory:build NNN`, whose patch''','''landing, as a patch round still running is), goes back to `/sdlc-factory:build NNN`, whose patch'''),
    )
    sub("docs/CONTRIBUTING.md",
    ('''## The skills' cases

    ''','''### A patch round's states

    `PATCH_LIFECYCLE` in `scripts/run_records.py` declares them once: the states, each transition as
    from, to and the command that makes it, and the states a landing may take. The state itself is
    stored nowhere: `patch_state()` in `factory.py` and `patch_reading()` in `run_records.py` work it
    out from the vouched records on every read. To add a state, edit the declaration, then follow the
    tests it fails in `tests/test_patch_lifecycle.py`: give the state its records in `RECORDS`, and
    each function in `READERS` its cell, what it says of a round in that state. A new function that
    reads the state goes in `READERS` too, or in `PASSES_ON` with why, if it only hands the reading on.

    ## The skills' cases

    '''),
    )
    EOF
    python3 /tmp/docs519.py; git diff --stat; uv run --group dev pytest -q tests/test_factory_docs.py tests/test_skills.py tests/test_nothing_local.py tests/test_defaults.py tests/test_feature_map.py -n 4 2>&1 | tail -5
Exit: 0
Output:
     docs/CONTRIBUTING.md                   |  10 +++
     docs/REFERENCE.md                      |  10 ++-
     plugins/factory/README.md              |  27 +++++--
     plugins/factory/scripts/landing.py     |  68 +++++++++++-----
     plugins/factory/scripts/patch_round.py |  20 +++--
     plugins/factory/skills/land/SKILL.md   |   5 +-
     scripts/board.py                       |  12 +--
     scripts/run_records.py                 |  19 +++++
     scripts/sdlc.py                        |  27 ++++++-
     tests/test_board.py                    |  32 ++++++++
     tests/test_land.py                     | 140 +++++++++++++++++++++++++++++++--
     tests/test_patch_round.py              |  75 ++++++++++++++++++
     12 files changed, 386 insertions(+), 59 deletions(-)

    tests/test_skills.py:1429: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    1 failed, 751 passed in 28.28s

### Call 59

Command:
    sed -n 1385,1432p tests/test_skills.py; wc plugins/factory/skills/land/SKILL.md; git show HEAD:plugins/factory/skills/land/SKILL.md | wc; git diff plugins/factory/skills docs/REFERENCE.md
Exit: 0
Output:
    +landing, as a patch round still running is), goes back to `/sdlc-factory:build NNN`, whose patch round builds them on its branch
     behind the person's yes, its decision standing, and lands after. One loop runs at a time, under a run lock in the git common dir
     (`sdlc-factory-train-run.lock`), and `train --cancel` stops it after the step in flight. While
     a loop holds that lock, each train card not stopped says `running unattended: train --run takes
    diff --git a/plugins/factory/skills/land/SKILL.md b/plugins/factory/skills/land/SKILL.md
    index eeaf23e7..00c78632 100644
    --- a/plugins/factory/skills/land/SKILL.md
    +++ b/plugins/factory/skills/land/SKILL.md
    @@ -149,8 +149,9 @@ up to date on the base at `train --begin`, before its first stack, and leaves ou
     conflict git can't settle, for the person), a resolved conflict no
     reviewer has seen, a path changed since the last review round's snapshot (or no snapshot), what
     the build doesn't follow yet (`unbuilt`: an answer no build round built, changes its last landing
    -review kept, a fix carried from a landing before the patch round, or a patch round that stopped,
    -each naming `/sdlc-factory:build <NNN>`, whose patch round builds them; the landing never edits
    +review kept that no done patch round names, a fix carried from a landing before the patch round, or
    +a patch round that stopped, each naming `/sdlc-factory:build <NNN>`, whose patch round builds them,
    +or a running patch round, which says to wait for it, never a stop; the landing never edits
     code), acceptance checks not yet `passed` on the build as it stands, a person's step (`person`, which autopilot never lands),
     skills' cases in scope (and any that failed, hit the
     environment, were inconclusive or skipped, or a host scope that didn't read), the host's probe

### Call 60

Command:
    cat > /tmp/d2.py <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/skills/land/SKILL.md"); s=p.read_text()
    a='''the build doesn't follow yet (`unbuilt`: an answer no build round built, changes its last landing
    review kept that no done patch round names, a fix carried from a landing before the patch round, or
    a patch round that stopped, each naming `/sdlc-factory:build <NNN>`, whose patch round builds them,
    or a running patch round, which says to wait for it, never a stop; the landing never edits
    code),'''
    b='''the build doesn't follow yet (`unbuilt`: an answer no build round built, changes its last landing
    review kept or a carried fix, until a done patch round names it, or a patch round that stopped,
    each naming `/sdlc-factory:build <NNN>`, whose patch round builds them; or a running patch round,
    a wait, never a stop; the landing never edits
    code),'''
    assert a in s; p.write_text(s.replace(a,b))
    p=Path("docs/REFERENCE.md"); s=p.read_text()
    a='''landing, as a patch round still running is), goes back to `/sdlc-factory:build NNN`, whose patch round builds them on its branch
    behind the person's yes,'''
    b='''landing, as a running patch round is), goes back to `/sdlc-factory:build NNN`, whose patch round
    builds them on its branch behind the person's yes,'''
    assert a in s; p.write_text(s.replace(a,b))
    EOF
    python3 /tmp/d2.py; wc -c plugins/factory/skills/land/SKILL.md
    cat > .sdlc/work/519-patch-round-lifecycle/checks.md <<'EOF'
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
    > it. `sdlc.py` reads each section's name and that block, nothing else.

    ## The docs name a running patch round

    The four docs say what the landing and `status` now do with a running round, that a kept line
    waits for a done one, and where the lifecycle is declared: only an edit taking the words out could
    fail it.

    ```sh
    flat() { tr -s '[:space:]' ' ' < "$1"; }
    flat plugins/factory/README.md | grep -qF 'patch round <k> is running: wait for it' &&
    flat plugins/factory/README.md | grep -qF 'never clear until a done patch round names them' &&
    flat plugins/factory/README.md | grep -qF 'signal, on a change a train put back too' &&
    flat plugins/factory/skills/land/SKILL.md | grep -qF 'or a running patch round' &&
    flat plugins/factory/skills/land/SKILL.md | grep -qF 'until a done patch round names it' &&
    flat docs/REFERENCE.md | grep -qF '→ the factory is patching it, in patch round <k>: wait for it' &&
    flat docs/CONTRIBUTING.md | grep -qF '`PATCH_LIFECYCLE` in `scripts/run_records.py` declares them once' &&
    flat docs/CONTRIBUTING.md | grep -qF 'tests/test_patch_lifecycle.py'
    ```
    EOF
    cat > .sdlc/work/519-patch-round-lifecycle/notes.md <<'EOF'
    # Notes

    - [ ] `skills/status/SKILL.md` still says a put-back change's Landing line is always `→
      /sdlc-factory:land NNN`; while a patch round runs it is now the wait for that round. Left out:
      the spec names the land skill's prose alone, and an edit there puts `/sdlc:status`'s paid cases
      in scope.
    EOF
    ls .sdlc/work/*/notes.md; head -12 templates/notes.md
    grep -n "accept\"" scripts/sdlc.py | head -4
Exit: 0
Output:
       33032 plugins/factory/skills/land/SKILL.md
    .sdlc/work/519-patch-round-lifecycle/notes.md
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.
    141:    "findings", "accept", "gate", "cases", "run-cases", "drop", "upgrade", "base", "resolve",
    3958:    "accept",

### Call 61

Command:
    uv run --quiet --script scripts/sdlc.py accept 519 | tail -15; git status --short; uv run ruff check . ; uv run ruff format --check . | tail -4
Exit: 0
Output:
    1528 |               out.append(f"the landing review kept {len(kept['lines'])} change(s) in "
    1529 |                          f"land-{kept['round']}: {build} builds them")  # fmt: skip
         |
    help: Combine `if` statements using `and`

    SIM102 Use a single `if` statement instead of nested `if` statements
        --> plugins/factory/scripts/landing.py:1530:5
         |
    1528 |               out.append(f"the landing review kept {len(kept['lines'])} change(s) in "
    1529 |                          f"land-{kept['round']}: {build} builds them")  # fmt: skip
    1530 | /     if carried := carried_fix(root, folder):
    1531 | |         if not any(carried["ask"] in ask["directions"] for ask in built):
         | |_________________________________________________________________________^
    1532 |               out.append(f"a fix asked at an earlier landing is carried, {carried['ask']}: {build} "
    1533 |                          "builds it")  # fmt: skip
         |
    help: Combine `if` statements using `and`

    Found 2 errors.
    444 files already formatted

### Call 62

Command:
    cat > /tmp/d3.py <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/skills/land/SKILL.md"); s=p.read_text()
    a='''each naming `/sdlc-factory:build <NNN>`, whose patch round builds them; or a running patch round,
    a wait, never a stop; the landing never edits
    code),'''
    b='''each naming `/sdlc-factory:build <NNN>`, whose patch round builds them; or a running patch round,
    to wait for; the landing never edits
    code),'''
    assert a in s; s=s.replace(a,b)
    a='''review kept or a carried fix, until a done patch round names it, or a patch round that stopped,'''
    b='''review kept or a carried fix, until a done patch round names it, a patch round that stopped,'''
    assert a in s; p.write_text(s.replace(a,b))
    p=Path("plugins/factory/scripts/landing.py"); s=p.read_text()
    a=s[s.index("    if kept := kept_at_landing(folder):\n        if f\"land-"):s.index("    state = factory.patch_state(root, folder)\n    if state and")]
    b='''    kept, carried = kept_at_landing(folder), carried_fix(root, folder)
        if kept and f"land-{kept['round']}" not in {k["round"] for ask in built for k in ask["kept"]}:
            out.append(f"the landing review kept {len(kept['lines'])} change(s) in "
                       f"land-{kept['round']}: {build} builds them")  # fmt: skip
        if carried and not any(carried["ask"] in ask["directions"] for ask in built):
            out.append(f"a fix asked at an earlier landing is carried, {carried['ask']}: {build} "
                       "builds it")  # fmt: skip
    '''
    p.write_text(s.replace(a,b))
    EOF
    python3 /tmp/d3.py; wc -c plugins/factory/skills/land/SKILL.md; sed -n 148,157p plugins/factory/skills/land/SKILL.md; uv run ruff check .; uv run ruff format --check . | tail -1
Exit: 0
Output:
       33020 plugins/factory/skills/land/SKILL.md
    up to date on the base at `train --begin`, before its first stack, and leaves out one whose
    conflict git can't settle, for the person), a resolved conflict no
    reviewer has seen, a path changed since the last review round's snapshot (or no snapshot), what
    the build doesn't follow yet (`unbuilt`: an answer no build round built, changes its last landing
    review kept or a carried fix, until a done patch round names it, a patch round that stopped,
    each naming `/sdlc-factory:build <NNN>`, whose patch round builds them; or a running patch round,
    to wait for; the landing never edits
    code), acceptance checks not yet `passed` on the build as it stands, a person's step (`person`, which autopilot never lands),
    skills' cases in scope (and any that failed, hit the
    environment, were inconclusive or skipped, or a host scope that didn't read), the host's probe
    All checks passed!
    444 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 63

Command:
    cat > /tmp/d4.py <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/skills/land/SKILL.md"); s=p.read_text()
    a='''names it, a patch round that stopped,
    each naming `/sdlc-factory:build <NNN>`, whose patch round builds them; or a running patch round,
    to wait for; the landing never edits
    code),'''
    b='''names it, a stopped patch round,
    each naming `/sdlc-factory:build <NNN>`, which builds them; or a running patch round, a wait; the
    landing never edits code),'''
    assert a in s; p.write_text(s.replace(a,b))
    EOF
    python3 /tmp/d4.py; wc -c plugins/factory/skills/land/SKILL.md; git diff plugins/factory/README.md docs/CONTRIBUTING.md plugins/factory/skills
Exit: 0
Output:
     rules: change a rule
     there, not here.

    diff --git a/plugins/factory/skills/land/SKILL.md b/plugins/factory/skills/land/SKILL.md
    index eeaf23e7..fc8dd3d9 100644
    --- a/plugins/factory/skills/land/SKILL.md
    +++ b/plugins/factory/skills/land/SKILL.md
    @@ -149,9 +149,9 @@ up to date on the base at `train --begin`, before its first stack, and leaves ou
     conflict git can't settle, for the person), a resolved conflict no
     reviewer has seen, a path changed since the last review round's snapshot (or no snapshot), what
     the build doesn't follow yet (`unbuilt`: an answer no build round built, changes its last landing
    -review kept, a fix carried from a landing before the patch round, or a patch round that stopped,
    -each naming `/sdlc-factory:build <NNN>`, whose patch round builds them; the landing never edits
    -code), acceptance checks not yet `passed` on the build as it stands, a person's step (`person`, which autopilot never lands),
    +review kept or a carried fix, until a done patch round names it, a stopped patch round,
    +each naming `/sdlc-factory:build <NNN>`, which builds them; or a running patch round, a wait; the
    +landing never edits code), acceptance checks not yet `passed` on the build as it stands, a person's step (`person`, which autopilot never lands),
     skills' cases in scope (and any that failed, hit the
     environment, were inconclusive or skipped, or a host scope that didn't read), the host's probe
     refusing it or not reading (`probe`: the base branch's `[land] probe`, run by `land-check` for

### Call 64

Command:
    uv run --group dev pytest -q tests/test_patch_lifecycle.py tests/test_patch_round.py tests/test_land.py -n 4
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 21%]
    ........................................................................ [ 42%]
    ........................................................................ [ 63%]
    ........................................................................ [ 84%]
    .....................................................                    [100%]
    341 passed in 67.74s (0:01:07)

### Call 65

Command:
    uv run --group dev pytest -q tests/test_board.py tests/test_status.py tests/test_modules.py tests/test_skills.py tests/test_autopilot.py tests/test_factory_docs.py tests/test_nothing_local.py tests/test_comment_health.py tests/test_suite_shape.py tests/test_git_reads.py -n 4
Exit: 0
Output:
    ........................................................................ [ 25%]
    ........................................................................ [ 29%]
    ........................................................................ [ 33%]
    ........................................................................ [ 37%]
    ...........................................................sss.......... [ 41%]
    .ss..................................................................... [ 46%]
    ........................................................................ [ 50%]
    ........................................................................ [ 54%]
    ........................................................................ [ 58%]
    ........................................................................ [ 62%]
    ........................................................................ [ 66%]
    ........................................................................ [ 71%]
    ........................................................................ [ 75%]
    ........................................................................ [ 79%]
    ........................................................................ [ 83%]
    ........................................................................ [ 87%]
    ........................................................................ [ 92%]
    ........................................................................ [ 96%]
    .................................................................        [100%]
    1634 passed, 87 skipped in 66.98s (0:01:06)

### Call 66

Command:
    uv run --group dev pytest -q tests/test_train.py tests/test_prompts.py tests/test_short_questions.py tests/test_factory_agent.py -n 4
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    ........................................................................ [ 20%]
    ........................................................................ [ 30%]
    ........................................................................ [ 40%]
    ........s............................................................... [ 51%]
    ........................................................................ [ 61%]
    ........................................................................ [ 71%]
    ........................................................................ [ 81%]
    ........................................................................ [ 92%]
    .......................................................                  [100%]
    702 passed, 1 skipped in 156.42s (0:02:36)

### Call 67

Command:
    uv run --quiet --script scripts/sdlc.py accept 519
Exit: 0
Output:
    {
      "change": "519-patch-round-lifecycle",
      "checks": [
        {
          "name": "The docs name a running patch round",
          "command": "flat() { tr -s '[:space:]' ' ' < \"$1\"; }\nflat plugins/factory/README.md | grep -qF 'patch round <k> is running: wait for it' &&\nflat plugins/factory/README.md | grep -qF 'never clear until a done patch round names them
          "exit": 0,
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "base": "59484b034ce4d6b42cbe9c012cf60fbab6ef3fa4",
      "problems": [],
      "warnings": []
    }

### Call 68

Command:
    ! git grep -nE "until a patch round opened since|no patch round has named since|, a stopped patch round\)|carried fix or stopped patch round|while no patch round opened" -- docs README.md plugins scripts
Exit: 0
Output:
    (Bash completed with no output)

### Call 69

Command:
    uv run ruff check . && uv run ruff format --check .
Exit: 0
Output:
    All checks passed!
    444 files already formatted

### Call 70

Command:
    git status --short; git rev-parse --short HEAD; ls .sdlc/work/519-patch-round-lifecycle; grep -n "or True\|if k or done\|\"paused\"" scripts/run_records.py plugins/factory/scripts/landing.py plugins/factory/scripts/patch_round.py; ls *.bak /dev/null.bak 2>/dev/null; rm -f /tmp/e519*.py /tmp/d2.py /tmp/d3.py /tmp/d4.py /tmp/docs519.py /tmp/find519.py
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/skills/land/SKILL.md
     M scripts/board.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_land.py
     M tests/test_patch_round.py
    ?? .sdlc/work/519-patch-round-lifecycle/
    ?? tests/test_patch_lifecycle.py
    59484b03
    checks.md
    intent.md
    notes.md
    plan.md
    runs
    spec.md
    (eval):1: no matches found: *.bak

