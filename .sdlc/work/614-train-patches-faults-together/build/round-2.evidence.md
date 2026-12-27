# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 99905acd-7f45-4aba-9940-701210a840a5
Task: rework

### Call 1

Command:
    cat .sdlc/work/614-train-patches-faults-together/reviews/round-1/verified.md; grep -n "R8\." -A25 .sdlc/work/614-train-patches-faults-together/spec.md | head -40
Exit: 0
Stages: 0 0
Output:
    81-
    82-Tests: train's `test_rounds_sharing_a_path_set_the_upper_aside_and_run_it_again` and a row for `aside` in lifecycle's table. They fail if the set-aside round's code is amended, or still in the worktree while the new round builds.
    83-
    84-R9. A red tip after a pair runs the upper round again.
    85-- This happens when both hold: the tip's red output contains any `EVIDENCE:` line of the `FAULT` that opened the pair, as a whole line no shorter than `EVIDENCE_MIN`; and the upper change's newest train round is the paired one, already a
    86-- The reading then opens a new round on the upper change for that red, with no marshal call and no bisect.
    87-- `_patch_halt()` still applies. A paired round's `- FIXED:` lines were never gated, though, so they don't make this one rerun a loop.
    88-- A red holding none of those lines takes today's path.
    89-- The rerun happens once: it is a plain round, and the rules for any round apply to it.
    90-
    91-Test: train's `test_a_red_tip_after_a_pair_runs_the_upper_round_again`, which fails on a bisect, a marshal call or a loop halt at that point, or on a second rerun.
    92-
    93-R10. After a pair, a conflict at the upper change's restack goes to `resolve`, as today. The two rounds share no path, so the conflict can only be between the lower round's code and the upper change's own code, a conflict the serial path
    94-
    95-Test: train's `test_a_restack_conflict_after_a_pair_resolves_as_serial`.
    96-
    97-R11. A pair ends on every way out:
    98-- **Either round stops.** Each round is then read alone. The stopped one halts the train, as 581 R13 does. The done one is amended first, by its `patch-end`.
    99-- **Either change is ejected or put back, or the train is stopped.** The other round is read alone, and its gate stays at the tip. `train --stop` records a running round as stopped, as 581 R15 does.
    100-

### Call 2

Command:
    sed -n "$(grep -n '^def _patch_halt' plugins/factory/scripts/train.py | cut -d: -f1),+45p" plugins/factory/scripts/train.py; sed -n "$(grep -n '^def _round_diffs' plugins/factory/scripts/train.py | cut -d: -f1),+30p" plugins/factory/scripts/train.py; grep -n "def patch_unamended" -A20 plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    1001:def patch_unamended(root: Path, folder: Path) -> list[int]:
    1002-    """The done patch rounds (`done_patches()`) of change `folder` whose paths no vouched
    1003-    `build/patch-<k>.amended` says are in its landing commit yet (R18), oldest first: at `stage:
    1004-    test`, those its first landing commit takes in (480), and on a change a train put back, those
    1005-    `_amend_patch()` amends into the commit it kept."""
    1006-    return sorted(
    1007-        k
    1008-        for k in factory.done_patches(root, folder)
    1009-        if not factory.vouched(root, folder, factory.patch_path(folder, k, "amended"))
    1010-    )
    1011-
    1012-
    1013-def patch_amended(root: Path, folder: Path) -> list[int]:
    1014-    """The done patch rounds of change `folder` whose vouched `build/patch-<k>.amended` says they
    1015-    are in its landing commit, oldest first: the rounds `land_message()` names (480)."""
    1016-    return sorted(
    1017-        k
    1018-        for k in factory.done_patches(root, folder)
    1019-        if factory.vouched(root, folder, factory.patch_path(folder, k, "amended"))
    1020-    )

### Call 3

Command:
    grep -n "autopilot_running" tests/test_train.py | head -5; grep -n "^def test_rounds_sharing_a_path" tests/test_train.py; grep -n "^def _state_file\|^def _folder" tests/test_train.py
Exit: 0
Output:
    4959:    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    7047:    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    8537:    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    8756:    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    9158:def test_rounds_sharing_a_path_set_the_upper_aside_and_run_it_again(tmp_path, capsys) -> None:
    907:def _folder(tree: Path) -> Path:
    1034:def _state_file(root: Path) -> Path:

### Call 4

Command:
    sed -n 9158,9215p tests/test_train.py
Exit: 0
Output:
        assert seen == {1: True, 2: True}, "the set-aside round's code was gone before round 2 built"
        checks = [r for r in readings[at:] if r["next"] == "patch-check" and r["change"] == names[2]]
        assert checks and checks[0]["gate"] is True, "the new round gated itself"
        assert [r["why"] for r in marshal.seen].count("fault") == 1, "no second marshal call"
        assert not _bisect_gates(readings, len(readings)), "no bisect"
        assert readings[-1]["next"] == "done" and readings[-1]["landed"] == names, readings[-1]
        message = _git(root, "log", "-1", "--format=%B", _closes(root)[names[2]])
        assert "Patched (patch-2): " in message and "(patch-1)" not in message, message


    @needs_uv
    def test_a_red_tip_after_a_pair_runs_the_upper_round_again(tmp_path, capsys) -> None:
        """614 R9: a tip still red with a line the pair's `FAULT` quoted, after both rounds are
        amended, opens a round on the upper change for the new red at once: no marshal call, no
        bisect, and no loop halt for the paired round's ungated `- FIXED:` line; the rerun is a
        plain round, and a red after it holding the same line is bisected, never rerun again."""
        root, trees = _two_faults(tmp_path)
        config = root / ".sdlc" / "config.toml"
        config.write_text(config.read_text("utf-8") + 'round_check = "true"\n', encoding="utf-8")
        _git(root, "commit", "-q", "-am", "a narrow round check: only the train's gate sees the red")

### Call 5

Command:
    grep -n "^def _ruling" -A30 tests/test_train.py | head -40; grep -n "^def _bisect_gates" -A10 tests/test_train.py
Exit: 0
Output:
    --
    8572:def _ruling_adding(*idents: str, ruling: str = "RULING: CONTINUE\nWHY: as planned\n") -> str:
    8573-    """A marshal's reply that takes `ruling` and adds each of `idents`."""
    8574-    return ruling + "".join(f"ADD: {i}\n" for i in idents)
    8575-
    8576-
    8577-def _of_two(tmp_path: Path, capsys, by: str = "person", config: str | None = None) -> tuple:
    8578-    """A train of two begun `by`, with the base branch's `config` appended to its own first,
    8579-    then a third change, 003, become ready since: the root, the three worktrees, their names."""
    8322:def _bisect_gates(readings: list[dict], upto: int) -> list[dict]:
    8323-    """The gates of a prefix below the tip among `readings[:upto]`: the bisect's."""
    8324-    return [
    8325-        r for r in readings[:upto] if r["next"] == "gate" and r.get("prefix", 0) < r.get("of", 0)
    8326-    ]
    8327-
    8328-
    8329-@needs_uv
    8330-def test_a_quoted_fault_skips_the_bisect(tmp_path, capsys) -> None:
    8331-    """596 R24: a red tip with three live changes asks the marshal (`fault`) before any bisect; a
    8332-    `FAULT 002` whose evidence is a line of the red output naming a path only change 2 edits is

### Call 6

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''@needs_uv
    def test_a_red_tip_after_a_pair_runs_the_upper_round_again(tmp_path, capsys) -> None:'''
    new='''def _taking_the_lowers(names: list[str], seen: dict[int, bool] | None = None):
        """A builder whose upper (003) first round also removes the lower's file, `bad-a.txt`, so the
        two rounds share a path; `seen` records, by round, whether its own `bad-b.txt` was there."""

        def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
            if tree.name == names[2]:
                if seen is not None:
                    seen[k] = (tree / "bad-b.txt").is_file()
                if k == 1:
                    (tree / "bad-a.txt").unlink(missing_ok=True)
            return _own_fix(tree, folder, k, reading)

        return builder


    def _set_aside_now(tmp_path: Path, capsys) -> tuple[Path, list[Path], Path]:
        """`_two_faults()` driven until the upper's first round is set aside, the lower's `patch-end`
        next: the root, the worktrees, the upper's folder."""
        root, trees = _two_faults(tmp_path)
        names = [t.name for t in trees]
        marshal = _ruling(fault=FAULT_PAIR)
        _paired_at(root, capsys, marshal)
        readings = drive_train(factory, root, capsys, builder=_taking_the_lowers(names),
                               marshal=marshal, until=lambda r: r["next"] == "patch-end")  # fmt: skip
        assert [r for r in readings if r["next"] == "patch-aside"], readings
        folder = _folder(trees[2])
        assert factory.patch_state(trees[2], folder)["state"] == "aside"
        return root, trees, folder


    @needs_uv
    def test_train_aside_is_refused_unless_the_reading_named_it(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """614 R8: `train --aside` on the upper change of a pair whose rounds still run, with no
        `patch-aside` reading, is refused, writing no aside record and leaving the worktree as it was;
        and under autopilot it is refused even where the reading named it."""
        root, trees = _two_faults(tmp_path)
        names = [t.name for t in trees]
        _paired_at(root, capsys)
        drive_train(factory, root, capsys, builder=_taking_the_lowers(names),
                    until=lambda r: r["next"] == "patch-check")  # fmt: skip
        folder = _folder(trees[2])
        before = (_git(trees[2], "rev-parse", "HEAD"), _git(trees[2], "status", "--porcelain"))
        code, out = _run(capsys, factory.train.cmd_train, root, aside=names[2])
        assert code == 1 and "sets no patch round of 003-cc aside" in out["refusals"][0], out
        assert not factory.patch_path(folder, 1, "aside").exists()
        assert (_git(trees[2], "rev-parse", "HEAD"), _git(trees[2], "status", "--porcelain")) == before
        assert factory.patch_state(trees[2], folder)["state"] == "running"

        state = json.loads(_state_file(root).read_text(encoding="utf-8"))
        state["changes"][names[2]]["aside"] = ["bad-a.txt"]  # as a `patch-aside` reading leaves it
        _state_file(root).write_text(json.dumps(state), encoding="utf-8")
        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        code, out = _run(capsys, factory.train.cmd_train, root, aside=names[2])
        assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT], out
        code, out = _run(capsys, factory.train._train_aside, root, state, names[2])
        assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT], out
        assert not factory.patch_path(folder, 1, "aside").exists()
        assert (_git(trees[2], "rev-parse", "HEAD"), _git(trees[2], "status", "--porcelain")) == before


    @needs_uv
    def test_a_set_aside_round_counts_and_is_never_amended_carried_or_a_stop(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """614 R8: a round set aside counts towards `TRAIN_PATCHES` (`_patch_halt()`), is never a
        done round to amend (`patch_unamended()`) or to carry when its change is put back
        (`_round_diffs()`), and is never read as a stop: no `eject`, and `--stop` leaves it aside."""
        root, trees, folder = _set_aside_now(tmp_path, capsys)
        tree, name = trees[2], trees[2].name
        state = factory.read_train(root)
        need = {"cause": "review", "kept": []}
        assert factory.train._patch_halt(tree, folder, state, need) is None
        monkeypatch.setattr(factory, "TRAIN_PATCHES", 1)
        halt = factory.train._patch_halt(tree, folder, state, need)
        assert halt and "1 patch round in this train (patch-1)" in halt, halt
        monkeypatch.undo()
        assert 1 not in factory.patch_round.patch_unamended(tree, folder)
        rounds = factory.patch_round.train_rounds(tree, folder, state["began"])
        back = factory.train._back_to(state["changes"][name])
        assert factory.train._round_diffs(tree, folder, rounds, back, tmp_path) == ([], None)
        step = factory.train._round_step(tree, folder, state, factory.load_config(tree)[0])
        assert step is None, step  # waiting to restack, never an `eject`
        code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
        assert code == 0, out
        now = factory.patch_state(tree, folder)
        assert (now["round"], now["state"]) == (1, "aside"), now


    @needs_uv
    def test_a_red_tip_after_a_pair_with_none_of_its_lines_takes_todays_path(tmp_path, capsys) -> None:
        """614 R9: after both paired rounds are amended, a tip red with a line the pair's `FAULT`
        never quoted is no rerun: the marshal is asked about it and the tip is bisected."""
        check = SAYS_EACH.replace("bad-b.txt;", "bad-b.txt bad-c.txt;")
        root, trees = _two_faults(tmp_path, check=check)
        names = [t.name for t in trees]

        def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
            if tree.name == names[2] and k == 1:
                (tree / "bad-c.txt").write_text("bad\\n", encoding="utf-8")  # a new red, its own
            return _own_fix(tree, folder, k, reading)

        marshal = _ruling(fault=[FAULT_PAIR, "RULING: CONTINUE\\nWHY: bisect it\\n"])
        patches: list[dict] = []

        def second(r: dict) -> bool:
            patches.extend([r] if r["next"] == "patch" else [])
            return len(patches) == 2 or r["next"] in ("eject", "stop")

        readings = _paired_at(root, capsys, marshal)  # its `patch` is read again, the drive's first
        readings += drive_train(factory, root, capsys, builder=builder, marshal=marshal, until=second)
        ends = [i for i, r in enumerate(readings) if r["next"] == "patch-end"]
        assert len(ends) == 2, [(r["next"], r.get("change")) for r in readings]
        assert len(patches) == 2 and patches[1]["change"] == names[2], patches[-1:]
        at = readings.index(patches[1])
        assert [r["why"] for r in marshal.seen].count("fault") == 2, "asked about the new red"
        assert _bisect_gates(readings[ends[1] :], at - ends[1]), "the new red was bisected"
        assert not [x for x in readings if x is not patches[1] and x["next"] == "eject"]


    @needs_uv
    def test_a_red_tip_after_a_pair_runs_the_upper_round_again(tmp_path, capsys) -> None:'''
    assert old in s
    s=s.replace(old,new,1)
    open(p,'w',newline='\n').write(s)
    EOF
    grep -n "^SAYS_EACH" -A3 tests/test_train.py; grep -n "def _back_to" plugins/factory/scripts/train.py
Exit: 0
Output:
    8885:SAYS_EACH = (
    8886-    'f=0; for x in bad-a.txt bad-b.txt; do if test -f "$x"; then echo "FAIL $x"; f=1; fi; done; '
    8887-    "exit $f"
    8888-)
    797:def _back_to(mine: dict) -> str | None:

### Call 7

Command:
    python3 - <<'EOF'
    p='tests/test_patch_round.py'
    s=open(p).read()
    old='''    """614 R6: the upper round of a pair (`PAIRED-BELOW:`) never names a gate or a fix, even with
        a red check on the base branch and a red attempt on its build; done, its record says `GATE:
        tip`; its builder is told the change below has its own round beside it, gated at the tip."""
        root = _ready(tmp_path, check="false")
        folder = _folder(root)
        need = {"cause": "gate", "kept": [], "paired_below": "007-low",
                "gate": {"file": f"{NAME}/build/land-1.gate.md", "attempt": 1}}  # fmt: skip
        out, why = factory.patch_round.open_train_round(root, folder, BEGAN, need)
        assert out is not None, why
    '''
    new='''    """614 R6: the upper round of a pair (`PAIRED-BELOW:`) never names a gate or a fix, even with
        a red check on the base branch and a red attempt on its build; its reviewers are those of an
        unpaired round on the same red, `test` among them; done, its record says `GATE: tip`; its
        builder is told the change below has its own round beside it, gated at the tip."""
        red = {"file": f"{NAME}/build/land-1.gate.md", "attempt": 1}
        plain = _ready(tmp_path / "plain", check="false")
        out, why = factory.patch_round.open_train_round(
            plain, _folder(plain), BEGAN, {"cause": "gate", "kept": [], "gate": red}
        )
        assert out is not None, why
        (plain / "src").mkdir(exist_ok=True)
        (plain / "src" / "a.py").write_text("NAME = 'keep_drafts'\\n", encoding="utf-8")
        _report(plain, 1)
        unpaired = _verdicts(plain, capsys)["missing"]
        assert "test" in unpaired, unpaired
        root = _ready(tmp_path / "paired", check="false")
        folder = _folder(root)
        need = {"cause": "gate", "kept": [], "paired_below": "007-low", "gate": red}
        out, why = factory.patch_round.open_train_round(root, folder, BEGAN, need)
        assert out is not None, why
    '''
    assert old in s
    s=s.replace(old,new,1)
    old='''    v = _verdicts(root, capsys)
        assert (v["next"], v["gate"]) == ("check", False), v
        assert _run(capsys, factory.cmd_gate, root, "008", False, False, True)[0] != 0'''
    new='''    v = _verdicts(root, capsys)
        assert (v["next"], v["gate"]) == ("check", False), v
        assert v["missing"] == unpaired, (v["missing"], unpaired)
        assert _run(capsys, factory.cmd_gate, root, "008", False, False, True)[0] != 0'''
    assert old in s
    s=s.replace(old,new,1)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --quiet --group dev ruff format tests/test_train.py tests/test_patch_round.py; uv run --quiet --group dev ruff check tests/
Exit: 0
Output:
    1 file reformatted, 1 file left unchanged
    All checks passed!
    [This command modified 2 files you've previously read: tests/test_train.py, tests/test_patch_round.py. Call Read before editing.]

### Call 8

Command:
    timeout 900 uv run --quiet --group dev pytest -q tests/test_patch_round.py -k "paired_below_is_gated" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -5 | cut -c1-300; timeout 900 uv run --quiet --group dev pytest -q tests/test_train.py -k "aside_is_refused or set_aside_round_counts or none_of_its_lines" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -20 | cut -c1-400
Exit: 0
Stages: 1 0 0 0
Output:
    1 passed, 48 deselected in 1.28s
    E       AssertionError: {'next': 'patch', 'aside': True, 'need': {'cause': 'gate', 'gate': {'file': '003-cc/build/land-1.gate.md', 'attempt': 1}}}
    E       assert {'next': 'patch', 'aside': True, 'need': {'cause': 'gate', 'gate': {'file': '003-cc/build/land-1.gate.md', 'attempt': 1}}} is None
    FAILED tests/test_train.py::test_a_set_aside_round_counts_and_is_never_amended_carried_or_a_stop
    1 failed, 2 passed, 462 deselected in 15.76s

### Call 9

Command:
    grep -n 'if now\["state"\] == "aside":' -A10 plugins/factory/scripts/train.py
Exit: 0
Output:
    1188:    if now["state"] == "aside":
    1189-        # Set aside (614 R8): once the change sits on the lower round amended in, a new round for
    1190-        # the same red, never a stop.
    1191-        live = train_live(state)
    1192-        below = live[: live.index(folder.name) + 1] if folder.name in live else [folder.name]
    1193-        if not all(_stacked(state, n) for n in below):
    1194-            return None
    1195-        return {"next": "patch", "aside": True,
    1196-                "need": {"cause": "gate", "gate": dict(ask["gate"] or {})}}  # fmt: skip
    1197-    if now["state"] == "running":
    1198-        v = factory.patch_round.patch_verdicts(tree, folder, cfg)

### Call 10

Command:
    timeout 900 uv run --quiet --group dev pytest -q tests/test_train.py tests/test_patch_lifecycle.py -k "set_aside_round_counts or sharing_a_path or test_every_reader" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -20 | cut -c1-400
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'next': 'patch', 'aside': True, 'need': {'cause': 'gate', 'gate': {'file': '003-cc/build/land-1.gate.md', 'attempt': 1}}}
    E       assert {'next': 'patch', 'aside': True, 'need': {'cause': 'gate', 'gate': {'file': '003-cc/build/land-1.gate.md', 'attempt': 1}}} is None
    FAILED tests/test_train.py::test_a_set_aside_round_counts_and_is_never_amended_carried_or_a_stop
    1 failed, 7 passed, 471 deselected in 17.82s

### Call 11

Command:
    timeout 900 uv run --quiet --group dev pytest -q tests/test_train.py tests/test_patch_lifecycle.py -k "set_aside_round_counts or sharing_a_path or test_every_reader" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -20 | cut -c1-400
Exit: 0
Stages: 0 0 0 0
Output:
    8 passed, 471 deselected in 18.24s

### Call 12

Command:
    grep -n 'if shared is None:' -B2 -A3 plugins/factory/scripts/train.py | head; grep -n 'if state\["by"\] not in TRAIN_PATCHERS or factory.autopilot_running(main):' plugins/factory/scripts/train.py
Exit: 0
Output:
    1415-    mine = state["changes"][name]
    1416-    shared = mine.get("aside")
    1417:    if shared is None:
    1418-        why = f"the train's reading sets no patch round of {name} aside: run train first"
    1419-        return factory.emit({"refusals": [why]}, 1)
    1420-    tree = Path(mine["worktree"])
    1410:    if state["by"] not in TRAIN_PATCHERS or factory.autopilot_running(main):

### Call 13

Command:
    timeout 900 uv run --quiet --group dev pytest -q tests/test_train.py -k "aside_is_refused" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -3 | cut -c1-300
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'change': '003-cc', 'round': 1, 'state': 'aside', 'shared': [], ...}
    E       assert (0 == 1)
    1 failed, 464 deselected in 4.61s

### Call 14

Command:
    timeout 900 uv run --quiet --group dev pytest -q tests/test_train.py -k "aside_is_refused" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -3 | cut -c1-300
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'change': '003-cc', 'round': 1, 'state': 'aside', 'shared': ['bad-a.txt'], ...}
    E       assert (0 == 1)
    1 failed, 464 deselected in 4.54s

### Call 15

Command:
    timeout 900 uv run --quiet --group dev pytest -q tests/test_train.py -k "set_aside_round_counts" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -3 | cut -c1-300
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: None
    E       assert (None)
    1 failed, 464 deselected in 5.42s

### Call 16

Command:
    timeout 900 uv run --quiet --group dev pytest -q tests/test_train.py -k "set_aside_round_counts" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -3 | cut -c1-300
Exit: 0
Stages: 1 0 0 0
Output:
    E       assert ([], 'patch r...ts code from') == ([], None)
    E
    E         At index 1 diff: "patch round 1's done record names no tree to carry its code from" != None

### Call 17

Command:
    grep -n '    if now\["state"\] == "stopped":' plugins/factory/scripts/train.py
Exit: 0
Output:
    1185:    if now["state"] == "stopped":

### Call 18

Command:
    timeout 900 uv run --quiet --group dev pytest -q tests/test_train.py -k "set_aside_round_counts" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -3 | cut -c1-300
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'next': 'eject', 'reason': "003-cc's patch round 1 stopped: set aside: it shares bad-a.txt with 001-aa's round, so it runs again on it; 1 patch round in this train (patch-1): /sdlc-factory:build 003"}
    E       assert {'next': 'eject', 'reason': "003-cc's patch round 1 stopped: set aside: it shares bad-a.txt with 001-aa's round, so it runs again on it; 1 patch round in this train (patch-1): /sdlc-factory:build 003"} is None
    1 failed, 464 deselected in 5.31s

### Call 19

Command:
    timeout 900 uv run --quiet --group dev pytest -q tests/test_patch_round.py -k "paired_below_is_gated" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -3 | cut -c1-300
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: (['code', 'docs'], ['code', 'test', 'docs'])
    E       assert ['code', 'docs'] == ['code', 'test', 'docs']
    E

### Call 20

Command:
    timeout 900 uv run --quiet --group dev pytest -q tests/test_train.py -k "none_of_its_lines" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -3 | cut -c1-300
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: asked about the new red
    E       assert 1 == 2
    E        +  where 1 = <built-in method count of list object at 0x10a5b83c0>('fault')

### Call 21

Command:
    git diff -- plugins scripts | grep -nE '^\+.*(and False|in \("stopped", "aside"\)|sorted\(set\(rounds\)\)|r != "test"|or \[\]\n    if shared|aside"\)\.exists\(\)\]\))'; echo "breaks left: $?"; uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    breaks left: 1
    All checks passed!
    533 files already formatted

### Call 22

Command:
    grep -n 'mine.get("aside") or\|set aside was opened for once the change is stacked again' plugins/factory/scripts/train.py
Exit: 0
Output:
    1175:    set aside was opened for once the change is stacked again (614 R8), and, once, `regate` set on

### Call 23

Command:
    sed -n 1170,1177p plugins/factory/scripts/train.py
Exit: 0
Output:
        """What change `folder`'s newest patch round of this train owes the train (581), from its
        records alone (R14), or None: its next step while it runs (`ROUND_STEPS`, with the round,
        the `roles` it starts and whether its gate runs), `patch-end` while it is done and not yet
        amended in, `eject` with the reason once it stopped (R13's halt), `patch` with the next
        round's need while a done round's arbiter kept lines (R8), or, `aside`, for the red a round
        set aside was opened for once the change is stacked again (614 R8), and, once, `regate` set on
        the change for an empty round on a red (R10), whose second such round halts the train."""
        rounds = factory.patch_round.train_rounds(tree, folder, state.get("began"))

### Call 24

Command:
    timeout 1800 uv run --quiet --group dev pytest -q tests/test_train.py -k "pair or two_change or three_changes or proven_pair or faults_are_patched or aside or red_tip_after or restack_conflict_after or every_way_out or whole_line_of_its_length or only_its_named_commands" -p no:cacheprovider 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    23 passed, 442 deselected in 126.44s (0:02:06)

### Call 25

Command:
    timeout 1800 uv run --quiet --group dev pytest -q tests/test_patch_round.py tests/test_patch_lifecycle.py tests/test_train_lifecycle.py tests/test_modules.py -p no:cacheprovider 2>&1 | tail -1; uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    311 passed in 83.26s (0:01:23)
    All checks passed!
    533 files already formatted

### Call 26

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 614
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/614-train-patches-faults-together/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    614-train-patches-faults-together: the remote gate warns: the gate mirror's Actions budget runs out in about 0.5 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $162 would carry it there

