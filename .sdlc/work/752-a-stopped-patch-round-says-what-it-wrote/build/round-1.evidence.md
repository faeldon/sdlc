# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f6d2700e-e239-49b6-b28e-b0bc36591adc
Task: build

### Call 1

Command:
    cd .sdlc/work/752-a-stopped-patch-round-says-what-it-wrote && ls -R && cat *.md
Exit: 0
Output:
    it and the tree its vouched aside record names (`ASIDE-TREE:`) holds it. With no such record, or one
    git can't read, the round didn't write it. `patch_snapshot()` and every other reader still start from
    `done_patches()`, so a stopped round's snapshot is read here alone.

    **One parser for the costs.** `run_records.py` gets the one function that turns the file's bytes into
    its rows and each session's last total. `run_records.cost()` and `factory.costs_of()` both build on it,
    each adding only what it alone reports (the time, and the tokens).

    **One comment order.** A small function in `register_github.py` orders by creation time, then id, a
    comment with no id yet last, and `_newest()` and `view()` both use it. The test
    `test_stopped_notes_are_posted_over_older_ones` gets a date for its older comment that is older.

    **The docstring** names the reads 585 and 737 make.

    Tests drive the real commands: a person's round stopped, then a file added, then a round done and the
    change landed; the same with a train's stopped round and with one set aside; a file the stopped round
    wrote, accepted; a stopped round with its snapshot removed, refused; and that a stopped round with a
    snapshot is in neither `done_patches()` nor `patch_snapshot()`.

    Nits taken in: 2026-12-31-6, 2026-12-31-1.

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/752-a-stopped-patch-round-says-what-it-wrote && grep -n "_record_patch_end\|_landing_hashes\|def done_patches\|def patch_snapshot\|ASIDE-TREE\|_patch_wrote\|_patch_strays\|def stop_train_round" -r plugins/factory/scripts scripts | head -60
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:3545:def _patch_strays(root: Path, folder: Path, built: dict[str, str]) -> set[str]:
    plugins/factory/scripts/landing.py:3554:            if not any(_patch_wrote(root, folder, j, asks[j], p, j in done) for j in asks if j < k):
    plugins/factory/scripts/landing.py:3559:def _patch_wrote(root: Path, folder: Path, k: int, ask: dict, path: str, done: bool) -> bool:
    plugins/factory/scripts/landing.py:3560:    """Whether patch round `k`, its ask record `ask`, wrote `path` (`_patch_strays()`)."""
    plugins/factory/scripts/train.py:1818:    worktree's tree as it was, `ASIDE-TREE:`), then each path the round changed outside the change
    plugins/factory/scripts/train.py:1833:                    f"ASIDE-TREE: {held}\n"])  # fmt: skip
    plugins/factory/scripts/factory.py:4569:def done_patches(root: Path, folder: Path) -> set[int]:
    plugins/factory/scripts/factory.py:5723:    what can never land (`_landing_hashes()`, 422)."""
    plugins/factory/scripts/factory.py:5731:def _landing_hashes(root: Path, base: str) -> dict[str, str]:
    plugins/factory/scripts/factory.py:5759:    lines = [f"{digest}  {p}\n" for p, digest in _landing_hashes(root, base).items()]
    plugins/factory/scripts/factory.py:5861:    (`_landing_hashes()`, the snapshot's rule), never its folder, so a rewritten report or note
    plugins/factory/scripts/factory.py:5867:    for p, h in sorted((_landing_hashes(root, base) if base else {}).items()):
    plugins/factory/scripts/factory.py:7941:                before = _landing_hashes(root, base)
    plugins/factory/scripts/factory.py:7955:                after = _landing_hashes(root, base)
    plugins/factory/scripts/factory.py:8141:    `changed`, hashed (`_landing_hashes()`) right before and after this run alone, so a base that
    plugins/factory/scripts/factory.py:8157:        before = _landing_hashes(root, base)
    plugins/factory/scripts/factory.py:8172:        after = _landing_hashes(root, base)
    plugins/factory/scripts/factory.py:13536:    path it touches outside its folder but what can never land (`_landing_hashes()`, 422) and of
    plugins/factory/scripts/factory.py:13548:    for p, h in sorted((_landing_hashes(root, base) if base else {}).items()):
    scripts/run_records.py:1264:PATCH_ASIDE_TREE_RE = re.compile(r"^ASIDE-TREE: ([0-9a-f]{40,64})\s*$")

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/752-a-stopped-patch-round-says-what-it-wrote && grep -n "def _record_patch_end" -A70 plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    990-        out["recorded"] = True
    991-        if out["next"] == "done" and not out["train"]:
    992-            out["landing"] = factory.landing_facts(root, folder)  # the handback's facts (614 R14)
    993-    return factory.emit(out)
    994-
    995-
    996-def _patch_task(root: Path, folder: Path, task: str, role: str) -> tuple[str, Path, bool] | str:
    997-    """A patch round's prompts (R11), each only at the step `patch-verdicts` names: the builder
    998-    resumed on the round's answers, kept lines and direction (`patch`), on its red gate
    999-    (`patch-fix`, added to its report), a reviewer of the run's full depth reading the round's diff
    1000-    against its `BASE-TREE` (`patch-review`), and one mend of a reply (`patch-mend`)."""
    1001-    cfg, _ = factory.load_config(root)
    1002-    v = patch_verdicts(root, folder, cfg)
    1003-    step = factory.PATCH_TASK_STEP[task]
    1004-    # A train round's reviewer runs beside its gate while its reply for the build is missing,
    1005-    # whatever the gate has said by the time it starts (581 R6).
    1006-    beside = task == "patch-review" and v["train"] and v["next"] in ("check", "fix")
    1007-    if (v["next"] != step and not beside) or v["recorded"]:
    1008-        return f"patch-verdicts says {v['next']!r}, not {step!r}"
    1009-    if task == "patch-review" and role not in v["missing"]:

### Call 4

Command:
    sed -n 3495,3610p plugins/factory/scripts/landing.py; sed -n 1230,1290p plugins/factory/scripts/landing.py; sed -n 4560,4600p plugins/factory/scripts/factory.py; sed -n 1800,1850p plugins/factory/scripts/train.py; sed -n 920,938p plugins/factory/scripts/patch_round.py
Exit: 0
Output:
        problems = []
        back = [p for p in paths if p in had]
        if back and factory._git_call(tree, [LITERAL, "checkout", ask["base"], "--", *back], "text")[0]:
        path.write_text(text, encoding="utf-8", newline="\n")
        factory._record_land(root, folder, "patch")
        rel = path.relative_to(root).as_posix()
        return {"change": folder.name, "round": k, "cause": need["cause"], "to": rel}, ""


    def stop_train_round(root: Path, folder: Path, why: str) -> str | None:
        """A train round still running on change `folder`, recorded `stop` with `why` before the train
        puts the change back (581 R15): its edits are left where they are, for the put-back to carry
        uncommitted (`train._put_back()`, 634). Why it couldn't, or None."""
        state = factory.patch_state(root, folder)
        if not state or state["state"] != "running":
            return None
        ask = factory.patch_asks(root, folder).get(state["round"])
        if not ask or ask["opened"] is None:
            return None
        return _record_patch_end(root, folder, {"round": state["round"], "next": "stop", "why": why})

### Call 5

Command:
    grep -n "def worktree_tree" -A25 plugins/factory/scripts/factory.py; grep -n '"snapshot")' -r plugins/factory/scripts scripts; grep -rn "733" tests plugins/factory/tests 2>/dev/null | head -30
Exit: 0
Stages: 2 0
Output:
    9599-        for step in steps:
    9600-            _git_forget()
    9601-            try:
    9602-                done = subprocess.run(
    9603-                    ["git", "-C", str(root), *step], capture_output=True, encoding="utf-8",
    9604-                    env=git_env({"GIT_INDEX_FILE": str(temp)}),
    9605-                )  # fmt: skip
    9606-            except OSError:
    9607-                return None
    plugins/factory/scripts/patch_round.py:960:            (factory.patch_path(folder, k, "snapshot"), snap),
    plugins/factory/scripts/landing.py:1245:        path = factory.patch_path(folder, k, "snapshot")
    plugins/factory/scripts/landing.py:3565:    snap = factory.patch_path(folder, k, "snapshot")
    tests/test_train_gate.py:769:                # As `cmd_agent` records a reply, for the build it read (733).
    tests/test_patch_round.py:468:    """733: in a person's patch round each reviewer's reply counts for the build it read, as a
    tests/test_patch_round.py:492:    `cmd_agent` writes and records a reply (`record_review_build()`, 733)."""
    tests/test_patch_lifecycle.py:94:    before the train opens the next (581 R9): its record vouched and in `HEAD` (733)."""
    tests/test_land.py:1976:    `end`, its records as `_record_patch_end()` leaves them (733)."""
    tests/test_land.py:1995:    """733: an untracked file there as a patch round opened, which neither the build nor an
    tests/test_land.py:2017:    """733: a file an earlier patch round wrote, done or stopped, is still the rounds' own though
    tests/test_land.py:2035:    """733: a put-back change's done patch round whose amend git refuses, by a refusing hook or

### Call 6

Command:
    sed -n 1920,2040p tests/test_land.py
Exit: 0
Output:
        _round(tree, 1, {"made.txt": "made\n"}, end=first)
        _round(tree, 2, {"made.txt": "made again\n"})
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        assert _git(tree, "show", "HEAD:made.txt") == "made again"
        assert _git(tree, "status", "--porcelain") == ""


    @needs_uv
    @pytest.mark.parametrize("step", ["land", "patched"])
    @pytest.mark.parametrize("refusal", ["hook", "lock"])
    def test_a_refused_amend_is_made_by_the_next_landing(
        tmp_path, capsys, monkeypatch, step, refusal
    ) -> None:
        """733: a put-back change's done patch round whose amend git refuses, by a refusing hook or
        an `index.lock` held for the first amend alone, is amended by the next `land` or `land
        --patched`: its commit holds the patch and one `Patched (patch-1)` paragraph, and the worktree
        is clean, though the first try had written its `.amended` record."""
        root = _repo(tmp_path)
        tree = _ready(root, "patched", "patched's one")

### Call 7

Command:
    grep -n "opened" plugins/factory/scripts/factory.py | grep -n "def patch_asks\|\"opened\"" | head; grep -n "def patch_asks" -A40 plugins/factory/scripts/factory.py | head -60; grep -n "aside" tests/test_land.py | head; grep -rln "_set_aside\|ASIDE-TREE" tests
Exit: 0
Output:
    4559-            if vouched(root, folder, path):
    4560-                lines = path.read_text(encoding="utf-8").splitlines()
    4561-                why = next(
    4562-                    (m.group(1) for x in lines if (m := run_records.PATCH_WHY_RE.match(x))), None
    4563-                )
    4564-                return {"round": k, "state": state, "why": why or "no WHY: line"}
    4565-        return {"round": k, "state": "running", "why": None}
    4566-    return None
    4567-
    4568-
    4569-def done_patches(root: Path, folder: Path) -> set[int]:
    4570-    """The patch rounds that ended `done`: a vouched ask record and a vouched done record."""
    4571-    return {
    4572-        k
    4573-        for k in patch_rounds(folder)
    4574-        if vouched(root, folder, patch_path(folder, k, "ask"))
    4575-        and vouched(root, folder, patch_path(folder, k, "done"))
    4576-    }
    tests/test_train_marshal.py
    tests/test_patch_lifecycle.py

### Call 8

Command:
    grep -n "snapshot" scripts/run_records.py scripts/board.py scripts/sdlc.py | head -30; sed -n 4485,4510p plugins/factory/scripts/factory.py
Exit: 0
Output:
        try:
            lines = patch_path(folder, k, "ask").read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError):
            return None
        out: dict = {"answers": [], "kept": [], "directions": [], "base": None, "untracked": [],
                     "opened": None, "cause": None, "gate": None, "terms": {},
                     "paired_above": None, "paired_below": None}  # fmt: skip
        for line in filter(None, lines):
            if m := run_records.PATCH_PAIRED_RE.match(line):
                out[f"paired_{m.group(1).lower()}"] = m.group(2)
                continue
            if m := run_records.PATCH_OPENED_RE.match(line):
                out["opened"] = m.group(1)
                continue
            if m := run_records.PATCH_CAUSE_RE.match(line):
                out["cause"] = m.group(1)
                continue
            if m := run_records.PATCH_GATE_RE.match(line):
                out["gate"] = {"file": m.group(1), "attempt": int(m.group(2))}
                continue

### Call 9

Command:
    grep -n "PATCH_OPENED_RE\s*=" -A1 scripts/run_records.py; grep -n "aside" tests/test_patch_lifecycle.py | head -20
Exit: 0
Stages: 0 0
Output:
    22:# Why a paired upper round was set aside (614 R8), as its aside record says.
    23:ASIDE_WHY = "set aside: it shares a.txt with 007-low's round, so it runs again on it"
    30:    "aside": {"ask": "ANSWER: D1\nBASE-TREE: {tree}\n", "aside": f"ASIDE\nWHY: {ASIDE_WHY}\n"},
    134:        if command == "train --aside":
    135:            # And it sets a paired upper round aside through `_set_aside()` (614 R8), the same way.
    137:            factory.train._set_aside(root, folder, ["a.txt"])
    243:def _set_aside(root: Path, folder: Path, run) -> str | None:
    246:    out, _ = factory.train._set_aside(root, folder, ["a.txt"])
    266:        "aside": [f"patch round 1 was {ASIDE_WHY}: /sdlc-factory:build 008 again"],
    270:        "aside": (2, False),
    274:        "stopped": ("stop", True), "aside": ("stop", True),
    278:        "aside": NO_ROUND,
    284:        "aside": "patch-verdicts says 'stop', not 'build'",
    289:        "aside": ["build answers D1"],
    293:        "aside": "ready",
    297:        "done": None, "stopped": None, "aside": None,
    300:        None: None, "running": "build", "done": None, "stopped": None, "aside": None,
    305:        "aside": None,  # not yet stacked on the lower round amended in (614 R8)
    309:        "aside": "aside",
    311:    # A paired upper round set aside (614 R8): only a running one.

### Call 10

Command:
    grep -n "PATCH_PAIRED_RE\s*=\|PATCH_ASIDE_TREE_RE" -r scripts plugins/factory/scripts | head; sed -n 1255,1275p scripts/run_records.py
Exit: 0
Output:
    # One of a pair of train rounds run at once (614 R3): the lower change's ask names the change
    # above it (`ABOVE`), the upper's the change below it (`BELOW`).
    PATCH_PAIRED_RE = re.compile(r"^PAIRED-(ABOVE|BELOW): (\S+)\s*$")
    # A paired upper round's done record (614 R6): gated at the tip, never by a round gate of its own.
    PATCH_GATE_TIP = "GATE: tip"
    # A paired upper round the train set aside (614 R8), `build/patch-<k>.aside.md`: its `WHY:`, each
    # path it shared with the lower round, and the worktree's tree as it was set aside.
    PATCH_SHARED_RE = re.compile(r"^SHARED: (.+?)\s*$")
    PATCH_ASIDE_TREE_RE = re.compile(r"^ASIDE-TREE: ([0-9a-f]{40,64})\s*$")
    PATCH_RECORDS = {
        "ask": "build/patch-{k}.ask.md", "report": "build/patch-{k}.md",
        "gate": "build/patch-{k}.gate.md", "done": "build/patch-{k}.done.md",
        "stop": "build/patch-{k}.stop.md", "snapshot": "build/patch-{k}.snapshot",
        "amended": "build/patch-{k}.amended", "fixes": "build/patch-{k}.fixes",
        "aside": "build/patch-{k}.aside.md", "reviews": "reviews/patch-{k}",
    }  # fmt: skip


    def unfenced_lines(text: str) -> Iterator[str]:
        """Each line of `text` outside a fenced code block."""

### Call 11

Command:
    cat > /tmp/752_edit.py <<'EOF'
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    s = p.read_text()
    old = '''def _round(tree: Path, k: int, writes: dict[str, str], end: str = "done") -> None:
        """Patch round `k` on change `tree` at `stage: test`: its ask record as `cmd_patch` writes it,
        every untracked path outside the folder listed, then `writes` written and the round ended
        `end`, its records as `_record_patch_end()` leaves them (733)."""
        folder = _folder(tree)
        work = factory.work_rel(tree) + "/"
        there = factory._git_z(tree, "ls-files", "-z", "--others", "--exclude-standard") or []
        text = f"DIRECTION: R1\\nBASE-TREE: {factory.worktree_tree(tree)}\\n"
        text += "".join(f"UNTRACKED: {p}\\n" for p in sorted(there) if not p.startswith(work))
    '''
    new = '''def _round(tree: Path, k: int, writes: dict[str, str], end: str = "done") -> None:
        """Patch round `k` on change `tree` at `stage: test`: its ask record as `cmd_patch` writes it,
        every untracked path outside the folder listed, then `writes` written and the round ended
        `end`, its records as `_record_patch_end()` leaves them (733): a person's `done` or `stop`, a
        train's `train-stop` (`stop_train_round()`), or a paired upper round set `aside`
        (`train._set_aside()`, 752)."""
        folder = _folder(tree)
        work = factory.work_rel(tree) + "/"
        there = factory._git_z(tree, "ls-files", "-z", "--others", "--exclude-standard") or []
        text = f"DIRECTION: R1\\nBASE-TREE: {factory.worktree_tree(tree)}\\n"
        text += "".join(f"UNTRACKED: {p}\\n" for p in sorted(there) if not p.startswith(work))
        if end in ("train-stop", "aside"):
            text += "OPENED-BY: train 2026-12-31T00:00Z\\n"
        if end == "aside":
            text += "PAIRED-BELOW: 009-low\\n"
    '''
    assert old in s
    s = s.replace(old, new)
    old2 = '''    ended = {"round": k, "next": end, "why": "red", "review": {"due": False}}
        assert factory.patch_round._record_patch_end(tree, folder, ended) is None
    '''
    new2 = '''    if end == "train-stop":
            assert factory.patch_round.stop_train_round(tree, folder, "put back") is None
            assert factory.patch_state(tree, folder)["state"] == "stopped"
            return
        if end == "aside":
            out, why = factory.train._set_aside(tree, folder, ["a.txt"])
            assert out is not None, why
            return
        ended = {"round": k, "next": end, "why": "red", "review": {"due": False}}
        assert factory.patch_round._record_patch_end(tree, folder, ended) is None
    '''
    assert old2 in s
    s = s.replace(old2, new2)
    old3 = '''@needs_uv
    @pytest.mark.parametrize("first", ["done", "stop"])
    def test_a_file_an_earlier_patch_round_wrote_lands(tmp_path, capsys, first) -> None:
        """733: a file an earlier patch round wrote, done or stopped, is still the rounds' own though
        it is untracked as the next round opens: the landing commits it."""'''
    new3 = '''@needs_uv
    @pytest.mark.parametrize("first", ["done", "stop", "train-stop"])
    def test_a_file_an_earlier_patch_round_wrote_lands(tmp_path, capsys, first) -> None:
        """733: a file an earlier patch round wrote, done or stopped, a person's round or a train's
        (752), is still the rounds' own though it is untracked as the next round opens: the landing
        commits it."""'''
    assert old3 in s
    s = s.replace(old3, new3)
    anchor = '''@needs_uv
    @pytest.mark.parametrize("step", ["land", "patched"])
    @pytest.mark.parametrize("refusal", ["hook", "lock"])
    def test_a_refused_amend_is_made_by_the_next_landing('''
    add = '''@needs_uv
    @pytest.mark.parametrize("first", ["stop", "train-stop", "aside"])
    def test_a_file_added_after_a_round_ended_unfinished_is_refused(tmp_path, capsys, first) -> None:
        """752: a file added to the worktree after a patch round stopped, a person's or a train's, or
        was set aside, and before the next round opened, is refused by name at the landing once that
        next round is done, in the words used for any other stray; what the stopped round wrote is
        not."""
        root = _repo(tmp_path)
        tree = _ready(root, "later", "later's one")
        _round(tree, 1, {"made.txt": "made\\n"}, end=first)
        (tree / "scratch.txt").write_text("mine\\n", encoding="utf-8")
        _round(tree, 2, {"patched.txt": "said more\\n"})
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (1, "refused"), out
        said = "untracked outside the change's folder, not in the build's snapshot: scratch.txt"
        assert out["refusals"][0] == said, out


    @needs_uv
    def test_a_stopped_round_with_no_snapshot_wrote_nothing(tmp_path, capsys) -> None:
        """752: a round that stopped with no snapshot of its own, as one before this change did,
        counts as having written nothing the landing can prove: its file is refused by name."""
        root = _repo(tmp_path)
        tree = _ready(root, "unsnapped", "unsnapped's one")
        _round(tree, 1, {"made.txt": "made\\n"}, end="stop")
        factory.patch_path(_folder(tree), 1, "snapshot").unlink()
        _round(tree, 2, {"patched.txt": "said more\\n"})
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (1, "refused"), out
        said = "untracked outside the change's folder, not in the build's snapshot: made.txt"
        assert out["refusals"][0] == said, out


    @pytest.mark.parametrize("first", ["stop", "train-stop"])
    def test_a_stopped_rounds_snapshot_makes_it_no_done_round(tmp_path, first) -> None:
        """752: a stopped round's snapshot is written and vouched, yet the round reads as stopped,
        in neither `done_patches()` nor `patch_snapshot()`."""
        root = _repo(tmp_path)
        tree = _ready(root, "stopped", "stopped's one")
        folder = _folder(tree)
        _round(tree, 1, {"made.txt": "made\\n"}, end=first)
        snap = factory.patch_path(folder, 1, "snapshot")
        assert factory.vouched(tree, folder, snap), snap
        assert "made.txt" in (factory.read_snapshot_file(snap) or {})
        assert factory.patch_state(tree, folder)["state"] == "stopped"
        assert factory.done_patches(tree, folder) == set()
        assert factory.landing.patch_snapshot(tree, folder) is None


    '''
    assert anchor in s
    s = s.replace(anchor, add + anchor)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "earlier_patch_round or added_after or no_snapshot_wrote or makes_it_no_done or stray_there" -n 4 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
            root = _repo(tmp_path)
            tree = _ready(root, "stopped", "stopped's one")
            folder = _folder(tree)
            _round(tree, 1, {"made.txt": "made\n"}, end=first)
            snap = factory.patch_path(folder, 1, "snapshot")
    >       assert factory.vouched(tree, folder, snap), snap
    E       AssertionError: PosixPath('<tmp>/pytest-of-<user>/pytest-6507/popen-gw3/test_a_stopped_rounds_snapshot0/host/.claude/worktrees/001-stopped/.sdlc/work/001-stopped/build/patch-1.sn
    E       assert False
    E        +  where False = <function vouched at 0x108bc8040>(PosixPath('<tmp>/pytest-of-<user>/pytest-6507/popen-gw3/test_a_stopped_rounds_snapshot0/host/.claude/worktrees/001-stopped'),
    E        +    where <function vouched at 0x108bc8040> = factory.vouched

    tests/test_land.py:2086: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_file_added_after_a_round_ended_unfinished_is_refused[train-stop]
    FAILED tests/test_land.py::test_a_stopped_round_with_no_snapshot_wrote_nothing
    FAILED tests/test_land.py::test_a_file_added_after_a_round_ended_unfinished_is_refused[stop]
    FAILED tests/test_land.py::test_a_file_added_after_a_round_ended_unfinished_is_refused[aside]
    FAILED tests/test_land.py::test_a_stopped_rounds_snapshot_makes_it_no_done_round[stop]
    FAILED tests/test_land.py::test_a_stopped_rounds_snapshot_makes_it_no_done_round[train-stop]
    6 failed, 5 passed in 2.57s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_land.py -k "added_after or no_snapshot_wrote" -n 4 2>&1 | grep -E "^E " | head -20
Exit: 0
Stages: 1 0 0
Output:
    E           FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-6508/popen-gw3/test_a_stopped_round_with_no_s0/host/.claude/worktrees/001-unsnapped/.sd
    E       AssertionError: {'change': '001-later', 'state': 'committed', 'refusals': [], 'filed_nits': [], ...}
    E       assert (0, 'committed') == (1, 'refused')
    E
    E         At index 0 diff: 0 != 1
    E         Use -v to get more diff
    E       AssertionError: {'change': '001-later', 'state': 'committed', 'refusals': [], 'filed_nits': [], ...}
    E       assert (0, 'committed') == (1, 'refused')
    E
    E         At index 0 diff: 0 != 1
    E         Use -v to get more diff
    E       AssertionError: {'change': '001-later', 'state': 'committed', 'refusals': [], 'filed_nits': [], ...}
    E       assert (0, 'committed') == (1, 'refused')
    E
    E         At index 0 diff: 0 != 1
    E         Use -v to get more diff

### Call 13

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/patch_round.py")
    s = p.read_text()
    old = '''    """`patch-verdicts --record`'s writes (R14), each vouched before it is written: on `done`, the
        round's snapshot (`build/patch-<k>.snapshot`, `_landing_hashes()`, a build round's shape) and
        `build/patch-<k>.done.md` saying whether it was reviewed, and for a paired upper round that its
        gate is the tip's (`GATE: tip`, 614 R6); on `stop`,
        `build/patch-<k>.stop.md` with its `WHY:`. Why not, or None."""
        k = out["round"]
        base = factory._base(root)
        if out["next"] == "done":
            if base is None:
                return "no base branch: set [git] base in .sdlc/config.toml"
            snap = "".join(f"{d}  {p}\\n" for p, d in factory._landing_hashes(root, base).items())
    '''
    new = '''    """`patch-verdicts --record`'s writes (R14), and a train's stop's (`stop_train_round()`), each
        vouched before it is written: on `done`, the round's snapshot (`build/patch-<k>.snapshot`,
        `_landing_hashes()`, a build round's shape) and `build/patch-<k>.done.md` saying whether it was
        reviewed, and for a paired upper round that its gate is the tip's (`GATE: tip`, 614 R6); on
        `stop`, the same snapshot, for the landing to read what the round wrote (`_patch_wrote()`,
        752), and `build/patch-<k>.stop.md` with its `WHY:`, alone when there is no base branch or git
        can't read the tree, since a stop is always recorded. Why not, or None."""
        k = out["round"]
        base = factory._base(root)
        if out["next"] == "done":
            if base is None:
                return "no base branch: set [git] base in .sdlc/config.toml"
            snap = "".join(f"{d}  {p}\\n" for p, d in factory._landing_hashes(root, base).items())
    '''
    assert old in s; s = s.replace(old, new)
    old = '''        why = " ".join((out["why"] or "stopped").split())
            writes = [(factory.patch_path(folder, k, "stop"), f"{factory.PATCH_STOP}\\nWHY: {why}\\n")]
    '''
    new = '''        why = " ".join((out["why"] or "stopped").split())
            writes = [(factory.patch_path(folder, k, "stop"), f"{factory.PATCH_STOP}\\nWHY: {why}\\n")]
            if base is not None and (hashes := _stop_hashes(root, base)) is not None:
                snap = "".join(f"{d}  {p}\\n" for p, d in hashes.items())
                writes.insert(0, (factory.patch_path(folder, k, "snapshot"), snap))
    '''
    assert old in s; s = s.replace(old, new)
    old = '''def cmd_patch_verdicts(root: Path, ident: str, record: bool) -> int:'''
    new = '''def _stop_hashes(root: Path, base: str) -> dict[str, str] | None:
        """A stopped round's snapshot (`_landing_hashes()`), or None when git can't read the tree, so
        the stop is recorded alone and the landing refuses rather than guesses (752)."""
        try:
            return factory._landing_hashes(root, base)
        except (OSError, subprocess.SubprocessError, ValueError):
            return None


    def cmd_patch_verdicts(root: Path, ident: str, record: bool) -> int:'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "^import\|^from" plugins/factory/scripts/patch_round.py; sed -n 5715,5760p plugins/factory/scripts/factory.py; grep -n "def _tree_hashes" -A30 plugins/factory/scripts/factory.py
Exit: 0
Output:
    5731-def _landing_hashes(root: Path, base: str) -> dict[str, str]:
    5732-    """`_tree_hashes()` of every path the change touches but those that can never land
    5733-    (`landing._unlanded()`, 415), a gate's output the base ignores, left out before any is read
    5734-    (693 R20): the one rule a round's snapshot, the gate's before/after compare and
    5735-    `accept_build()`'s digest share, so ignored output never moves any of them (422). Nothing is
    5736-    deleted: such a path is only not counted."""
    5737-    paths = _changed_paths(root, base)
    5738-    never = landing._unlanded(root, base, paths)
    5739-    return _tree_hashes(root, base, [p for p in paths if p not in never])
    5740-
    5741-
    5742-@memo_call
    5743-def cmd_snapshot(root: Path, ident: str, n: int) -> int:
    5744-    """Write `build/round-<N>.files`: a hash of every path the change touches as round `n`'s build
    5745-    left it, so the next round's reviewers read what the rework changed, but a path that can never
    5746-    land (`landing._unlanded()`, 415), a gate's output the base ignores. A file in the change's
    5747-    folder, never a commit, a stash or anything under `.git/`. The build is whole once this is
    5748-    written, so a green `check` that ran on it is then taken as the round's gate attempt, `gate`
    5749-    in what it prints saying so, or why not (`take_check()`, 559); and the round's checks off the
    5750-    read-only list are recorded then, named in `off_list` (`record_off_list()`, 652 R4)."""

### Call 14

Command:
    grep -n "def _changed_paths" -A25 plugins/factory/scripts/factory.py
Exit: 0
Output:
    1775-    """What a build round's gate runs (321): the base branch's `[commands] round_check`, told the
    1776-    round's changed paths and fork in `ROUND_ENV`, as `(command, "round", None, env)`; else
    1777-    `check`, as `(check, "full", why, None)`, `why` None when no `round_check` is set, and saying
    1778-    which rule sent it back when a path holds a newline, the list is over `CHANGED_MAX` bytes or
    1779-    there is no merge base."""
    1780-    fast = _base_command(root, base, "round_check")
    1781-    if fast is None:
    1782-        return check, "full", None, None
    1783-    fork, paths = _changed_with_fork(root, base)
    1784-    joined = "\n".join(paths)
    1785-    if fork is None:
    1786-        why = "no merge base with the base branch"
    1787-    elif any("\n" in p for p in paths):
    1788-        why = "a changed path holds a newline"
    1789-    elif len(joined.encode("utf-8")) > CHANGED_MAX:
    1790-        why = f"the changed paths are longer than {CHANGED_MAX} bytes"
    1791-    else:
    1792-        return fast, "round", None, dict(zip(ROUND_ENV, (joined, fork), strict=True))
    1793-    return check, "full", f"ran [commands] check: {why}", None
    1794-

### Call 15

Command:
    grep -n "def _changed_with_fork" -A30 plugins/factory/scripts/factory.py
Exit: 0
Output:
    1762-
    1763-def changed_digest(changed: str) -> str:
    1764-    """The sha256 of a round check's exact `SDLC_CHANGED` text (484 R1): what its attempt's
    1765-    `Changed:` line holds, and what a landing's own list must match to run `land_rest` (R4)."""
    1766-    return hashlib.sha256(changed.encode("utf-8")).hexdigest()
    1767-
    1768-
    1769-def _changed_paths(root: Path, base: str) -> list[str]:
    1770-    """The paths `_changed_with_fork()` gives."""
    1771-    return _changed_with_fork(root, base)[1]
    1772-
    1773-
    1774-def _round_command(root: Path, base: str, check: str) -> tuple[str, str, str | None, dict | None]:
    1775-    """What a build round's gate runs (321): the base branch's `[commands] round_check`, told the
    1776-    round's changed paths and fork in `ROUND_ENV`, as `(command, "round", None, env)`; else
    1777-    `check`, as `(check, "full", why, None)`, `why` None when no `round_check` is set, and saying
    1778-    which rule sent it back when a path holds a newline, the list is over `CHANGED_MAX` bytes or
    1779-    there is no merge base."""
    1780-    fast = _base_command(root, base, "round_check")
    1781-    if fast is None:

### Call 16

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/patch_round.py")
    s = p.read_text()
    old='''    """A stopped round's snapshot (`_landing_hashes()`), or None when git can't read the tree, so
        the stop is recorded alone and the landing refuses rather than guesses (752)."""
        try:
            return factory._landing_hashes(root, base)
        except (OSError, subprocess.SubprocessError, ValueError):
            return None
    '''
    new='''    """A stopped round's snapshot (`_landing_hashes()`), or None when a file can't be read, so the
        stop is recorded alone and the landing refuses rather than guesses (752). A git call that
        fails names fewer paths, which the landing refuses as unwritten too."""
        try:
            return factory._landing_hashes(root, base)
        except OSError:
            return None
    '''
    assert old in s; s=s.replace(old,new); p.write_text(s)

    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    old = '''    """The paths a patch round's ask record lists as untracked as it opened (`UNTRACKED:`) that the
        newest build round's snapshot `built` doesn't name and no earlier round wrote (733): a round
        wrote one when its own ask record doesn't list it and, for a done round, its vouched snapshot
        names it; a round that stopped or was set aside leaves no snapshot, so its ask alone says."""
        asks, done = factory.patch_asks(root, folder), factory.done_patches(root, folder)
        strays: set[str] = set()
        for k in sorted(asks):
            for p in set(asks[k]["untracked"]) - set(built):
                if not any(_patch_wrote(root, folder, j, asks[j], p, j in done) for j in asks if j < k):
                    strays.add(p)
        return strays


    def _patch_wrote(root: Path, folder: Path, k: int, ask: dict, path: str, done: bool) -> bool:
        """Whether patch round `k`, its ask record `ask`, wrote `path` (`_patch_strays()`)."""
        if path in ask["untracked"]:
            return False
        if not done:
            return True
        snap = factory.patch_path(folder, k, "snapshot")
        return factory.vouched(root, folder, snap) and path in (factory.read_snapshot_file(snap) or {})
    '''
    new = '''    """The paths a patch round's ask record lists as untracked as it opened (`UNTRACKED:`) that the
        newest build round's snapshot `built` doesn't name and no earlier round wrote (733,
        `_patch_wrote()`)."""
        asks = factory.patch_asks(root, folder)
        strays: set[str] = set()
        for k in sorted(asks):
            for p in set(asks[k]["untracked"]) - set(built):
                if not any(_patch_wrote(root, folder, j, asks[j], p) for j in asks if j < k):
                    strays.add(p)
        return strays


    def _patch_wrote(root: Path, folder: Path, k: int, ask: dict, path: str) -> bool:
        """Whether patch round `k`, its ask record `ask`, wrote `path` (`_patch_strays()`), from the
        round's own record alone (752): its ask doesn't list `path` and either its vouched snapshot
        names it, which a done or stopped round writes, or the tree its vouched aside record names
        (`ASIDE-TREE:`) holds it. With neither, or one git can't read, it didn't. The snapshot of a
        round that stopped is read here alone: every other reader starts from `done_patches()`."""
        if path in ask["untracked"]:
            return False
        snap = factory.patch_path(folder, k, "snapshot")
        if factory.vouched(root, folder, snap) and path in (factory.read_snapshot_file(snap) or {}):
            return True
        aside = factory.patch_path(folder, k, "aside")
        if not factory.vouched(root, folder, aside):
            return False
        lines = aside.read_text(encoding="utf-8", errors="replace").splitlines()
        tree = next((m.group(1) for x in lines if (m := run_records.PATCH_ASIDE_TREE_RE.match(x))), None)
        if tree is None:
            return False
        held = factory._git_z(root, "--literal-pathspecs", "ls-tree", "-z", "--name-only", tree, "--", path)
        return bool(held) and path in held
    '''
    assert old in s; s=s.replace(old,new); p.write_text(s)
    EOF
    grep -n "^run_records\|run_records =\|factory.run_records" plugins/factory/scripts/landing.py | head -3
Exit: 0
Stages: 0 0
Output:
    220:    path = folder / factory.run_records.MENDED
    224:        factory.run_records.RENAMED.get(r, r) for r, _, rnd in pairs if rnd.strip() == f"land-{n}"
    231:    path = folder / factory.run_records.MENDED

### Call 17

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    s = s.replace('''    tree = next((m.group(1) for x in lines if (m := run_records.PATCH_ASIDE_TREE_RE.match(x))), None)
        if tree is None:
            return False
        held = factory._git_z(root, "--literal-pathspecs", "ls-tree", "-z", "--name-only", tree, "--", path)
        return bool(held) and path in held
    ''','''    said = factory.run_records.PATCH_ASIDE_TREE_RE
        tree = next((m.group(1) for x in lines if (m := said.match(x))), None)
        if tree is None:
            return False
        held = factory._git_z(
            root, "--literal-pathspecs", "ls-tree", "-r", "-z", "--name-only", tree, "--", path
        )
        return path in (held or [])
    ''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "earlier_patch_round or added_after or no_snapshot_wrote or makes_it_no_done or stray_there" -n 4 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...........                                                              [100%]
    11 passed in 11.24s

### Call 18

Command:
    sed -n 1850,1880p plugins/factory/scripts/train.py
Exit: 0
Output:
        if gone := sorted(set(back) - kept):
            undo.append(f"rm -f -- {' '.join(shlex.quote(p) for p in gone)}")
        return {
            "change": folder.name,
            "round": k,
            "state": "aside",
            "shared": shared,
            "aside_tree": held,
            "undo": " && ".join(undo) or None,
            "problems": problems,
        }, ""


    def _train_patch(main: Path, state: dict, ident: str) -> int:
        """`train --patch <NNN>` (581 R4): open the round the train's last reading named on a live
        change (`patching`), through `patch_round.open_train_round()`, which refuses while one of its
        rounds is open; refused, writing nothing, for any other change and under autopilot. A pair's
        (`with`, 614 R3) opens both rounds, or neither when either is refused: each checked first
        (`check_only`), then each ask written with its `PAIRED-ABOVE:` or `PAIRED-BELOW:` line."""
        if state["by"] not in TRAIN_PATCHERS:

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    s = p.read_text()
    old = '''@pytest.mark.parametrize("first", ["done", "stop", "train-stop"])
    def test_a_file_an_earlier_patch_round_wrote_lands(tmp_path, capsys, first) -> None:
        """733: a file an earlier patch round wrote, done or stopped, a person's round or a train's
        (752), is still the rounds' own though it is untracked as the next round opens: the landing
        commits it."""
        root = _repo(tmp_path)
        tree = _ready(root, "rounds", "rounds' one")
        _round(tree, 1, {"made.txt": "made\\n"}, end=first)
    '''
    new = '''@pytest.mark.parametrize("first", ["done", "stop", "train-stop", "aside"])
    def test_a_file_an_earlier_patch_round_wrote_lands(tmp_path, capsys, first) -> None:
        """733: a file an earlier patch round wrote, done or stopped, a person's round or a train's
        (752), is still the rounds' own though it is untracked as the next round opens: the landing
        commits it. A round set aside wrote it when the tree its aside record names holds it, though
        the set-aside removed it and it was put back by hand."""
        root = _repo(tmp_path)
        tree = _ready(root, "rounds", "rounds' one")
        _round(tree, 1, {"made.txt": "made\\n"}, end=first)
        if first == "aside":
            assert not (tree / "made.txt").exists()
            (tree / "made.txt").write_text("made\\n", encoding="utf-8")
    '''
    assert old in s; s=s.replace(old,new); p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "earlier_patch_round" -n 4 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ....                                                                     [100%]
    4 passed in 1.37s

### Call 20

Command:
    uv run --group dev pytest -q tests/test_land.py -k "earlier_patch_round or added_after or no_snapshot_wrote or makes_it_no_done" -n 4 2>&1 | grep -E "FAILED|passed|failed|^E  +(assert|Assert)" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-rounds', 'state': 'refused', 'refusals': ["untracked outside the change's folder, not in the build's snapshot: made.txt"], 'filed_nits': []}
    E       assert (1, 'refused') == (0, 'committed')
    E       AssertionError: {'change': '001-later', 'state': 'refused', 'refusals': ["untracked outside the change's folder, not in the build's snapshot: made.txt, scratch.txt"], 'filed_nits': []}
    E       assert 'untracked ou..., scratch.txt' == 'untracked ou...: scratch.txt'
    E       AssertionError: PosixPath('<tmp>/pytest-of-<user>/pytest-6512/popen-gw3/test_a_stopped_rounds_snapshot0/host/.claude/worktrees/001-stopped/.sdlc/work/001-stopped/build/patch-1.sn
    E       assert False
    E       AssertionError: {'change': '001-rounds', 'state': 'refused', 'refusals': ["untracked outside the change's folder, not in the build's snapshot: made.txt"], 'filed_nits': []}
    E       assert (1, 'refused') == (0, 'committed')
    E       AssertionError: {'change': '001-later', 'state': 'refused', 'refusals': ["untracked outside the change's folder, not in the build's snapshot: made.txt, scratch.txt"], 'filed_nits': []}
    E       assert 'untracked ou..., scratch.txt' == 'untracked ou...: scratch.txt'
    E       AssertionError: PosixPath('<tmp>/pytest-of-<user>/pytest-6512/popen-gw1/test_a_stopped_rounds_snapshot0/host/.claude/worktrees/001-stopped/.sdlc/work/001-stopped/build/patch-1.sn
    E       assert False
    E       AssertionError: {'change': '001-rounds', 'state': 'refused', 'refusals': ["untracked outside the change's folder, not in the build's snapshot: made.txt"], 'filed_nits': []}
    E       assert (1, 'refused') == (0, 'committed')
    FAILED tests/test_land.py::test_a_file_an_earlier_patch_round_wrote_lands[train-stop]
    FAILED tests/test_land.py::test_a_file_added_after_a_round_ended_unfinished_is_refused[stop]
    FAILED tests/test_land.py::test_a_stopped_round_with_no_snapshot_wrote_nothing
    FAILED tests/test_land.py::test_a_stopped_rounds_snapshot_makes_it_no_done_round[stop]
    FAILED tests/test_land.py::test_a_file_an_earlier_patch_round_wrote_lands[aside]
    FAILED tests/test_land.py::test_a_file_added_after_a_round_ended_unfinished_is_refused[train-stop]

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    s = p.read_text()
    anchor = '''@needs_uv
    @pytest.mark.parametrize("step", ["land", "patched"])
    @pytest.mark.parametrize("refusal", ["hook", "lock"])
    def test_a_refused_amend_is_made_by_the_next_landing('''
    add = '''def test_a_stop_with_no_base_branch_is_recorded_alone(tmp_path, monkeypatch) -> None:
        """752: with no base branch to snapshot against, a stop is still recorded, with no snapshot,
        so the landing refuses what the round wrote rather than guesses."""
        root = _repo(tmp_path)
        tree = _ready(root, "baseless", "baseless' one")
        folder = _folder(tree)
        monkeypatch.setattr(factory, "_base", lambda root: None)
        _round(tree, 1, {"made.txt": "made\\n"}, end="stop")
        assert factory.patch_state(tree, folder)["state"] == "stopped"
        assert not factory.patch_path(folder, 1, "snapshot").exists()


    '''
    s = s.replace(anchor, add + anchor); p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "no_base_branch_is_recorded" 2>&1 | tail -2
    grep -n "costs.jsonl\|def cost\b\|def cost(" scripts/run_records.py | head; grep -n "def costs_of" -A40 plugins/factory/scripts/factory.py
Exit: 0
Output:
    11630-        cost = row.get("cost_usd")
    11631-        if not isinstance(cost, int | float):
    11632-            unknown += 1
    11633-            continue
    11634-        usd += cost
    11635-        for split, key in ((by_role, "role"), (by_model, "model")):
    11636-            name = str(row.get(key) or "unknown")
    11637-            split[name] = round(split.get(name, 0.0) + cost, 4)
    11638-    return {
    11639-        "usd": round(usd, 4), "by_role": by_role, "by_model": by_model,
    11640-        "runs": runs, "unknown": unknown, "tokens": tokens,
    11641-    }  # fmt: skip
    11642-
    11643-
    11644-def check_line(folder: Path) -> str:
    11645-    """The sentence that tells the builder and the resolver how to run the whole suite in a gate
    11646-    slot: this factory's own `check`, by its absolute path, which is never committed (a reply
    11647-    quoting it is filed through `_placeholders()`)."""
    11648-    script = shlex.quote(FACTORY_SCRIPT.as_posix())
    11649-    return prompt_part("common", "check", script=script, ident=folder.name.split("-", 1)[0])

### Call 22

Command:
    sed -n 2590,2660p scripts/run_records.py; grep -rn "costs_of\|run_records.cost\b\|\.cost(" tests plugins/factory/scripts scripts --include=*.py | grep -v "def " | head -20
Exit: 0
Output:
        (no `decision.md`)."""
        decision = show(DECISION_FILE)
        if decision is None:
            return None
        answer = opening(decision.splitlines(), DECISION_RE)
        m = answer[1] if answer else None
        listed = listing("reviews") or ""
        rounds: set[str] = set()
        reviews: dict[str, dict] = {}
        for path in listed.splitlines():
            parts = path.split("/")  # reviews, round-N, role.md
            if len(parts) != 3 or not parts[1].startswith("round-") or not parts[2].endswith(".md"):
                continue
    tests/test_retro.py:5573:    assert round(total, 4) == fr.cost(folder)["usd"] == 1.75
    tests/test_board.py:376:    mine, theirs = sdlc.run_records.cost(folder), factory.run_cost(folder)
    tests/test_board.py:392:    mine, theirs = sdlc.run_records.cost(folder), factory.run_cost(folder)
    tests/test_modules.py:3237:    ours = round(sum((records.cost(f) or {"usd": 0.0})["usd"] for f in folders), 4) + 4.0
    plugins/factory/scripts/autopilot.py:766:    return factory.costs_of(text.encode("utf-8"))["usd"] if text else 0.0
    scripts/board.py:489:        return (records.cost(folder) or {"usd": 0.0})["usd"] if folder.is_dir() else 0.0
    plugins/factory/scripts/factory.py:11606:    return costs_of(path.read_bytes() if path.is_file() else b"")

### Call 23

Command:
    sed -n 360,400p tests/test_board.py; grep -n "^run_records\|run_records = " plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
    @pytest.mark.portable
    def test_a_cost_file_with_a_byte_that_wont_decode_reads(repo) -> None:
        """401 (2026-12-08-32): a line holding a byte that won't decode is an unknown line, in the
        board's copy and the factory's alike, and the card still reads."""
        folder = repo / ".sdlc" / "work" / "003-draft-export"
        good = json.dumps({"session": "s-1", "role": "builder", "cost_usd": 0.5}).encode()
        bad = b'{"session": "s-\xff2", "role": "code", "cost_usd": 9}'
        path = folder / "runs" / "costs.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(good + b"\n" + bad + b"\n")
        mine, theirs = sdlc.run_records.cost(folder), factory.run_cost(folder)
        for key in ("usd", "by_role", "by_model", "runs", "unknown"):
            assert mine[key] == theirs[key], key
        assert mine["usd"] == 0.5 and mine["runs"] == 1 and mine["unknown"] == 1, mine
        assert _cards(repo)["003-draft-export"]["problems"] == []


    # 078's round 1, as its run left it on 2026-11-17 (each long line cut at `…`): the reviewer asked
    # for one change, and the arbiter dropped it in other words than the reviewer's, so `verdicts`
    216:run_records = _load_run_records()

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    anchor = '''@pytest.mark.portable
    def test_a_cost_file_with_a_byte_that_wont_decode_reads(repo) -> None:'''
    add = '''@pytest.mark.portable
    def test_the_costs_file_is_parsed_in_one_place(repo, monkeypatch) -> None:
        """752 (2026-12-31-6): `runs/costs.jsonl` is parsed by `run_records.cost_rows()` alone, and
        the board's `cost()` and the factory's `costs_of()` each build on it, adding only the time
        and the tokens."""
        data = b"".join(
            json.dumps(r).encode() + b"\\n"
            for r in [
                {"session": "s-1", "role": "builder", "cost_usd": 0.5, "duration_ms": 10, "input_tokens": 3},
                {"session": "s-1", "role": "builder", "cost_usd": 0.75, "duration_ms": 20, "input_tokens": 4},
                {"session": "s-2", "role": "code", "model": "haiku"},
            ]
        ) + b"{bad\\n"
        parsed = sdlc.run_records.cost_rows(data)
        assert {k: parsed[k] for k in ("usd", "by_role", "by_model", "runs", "unknown")} == {
            "usd": 0.75, "by_role": {"builder": 0.75}, "by_model": {"unknown": 0.75},
            "runs": 3, "unknown": 2,
        }  # fmt: skip
        assert [r["session"] for r in parsed["rows"]] == ["s-1", "s-1", "s-2"]
        folder = repo / ".sdlc" / "work" / "003-draft-export"
        _write(folder / "runs" / "costs.jsonl", data.decode())
        said = {"usd": 9.0, "by_role": {}, "by_model": {}, "runs": 1, "unknown": 0,
                "rows": [{"session": "s", "duration_ms": 7, "input_tokens": 5}]}  # fmt: skip
        for records in (sdlc.run_records, factory.run_records):
            monkeypatch.setattr(records, "cost_rows", lambda data: dict(said))
        mine, theirs = sdlc.run_records.cost(folder), factory.costs_of(data)
        assert (mine["usd"], mine["duration_ms"]) == (9.0, 7), mine
        assert (theirs["usd"], theirs["tokens"]["input_tokens"]) == (9.0, 5), theirs


    '''
    assert anchor in s; s = s.replace(anchor, add + anchor); p.write_text(s)
    EOF
    grep -n "USAGE_FIELDS\s*=" -A3 plugins/factory/scripts/factory.py scripts/run_records.py
    uv run --group dev pytest -q tests/test_board.py -k "parsed_in_one_place" 2>&1 | grep -E "^E " | head -3
Exit: 0
Stages: 1 0 0
Output:
    plugins/factory/scripts/factory.py:9752:USAGE_FIELDS = {
    plugins/factory/scripts/factory.py-9753-    "in": "input_tokens", "out": "output_tokens",
    plugins/factory/scripts/factory.py-9754-    "cache_create": "cache_creation_input_tokens", "cache_read": "cache_read_input_tokens",
    plugins/factory/scripts/factory.py-9755-}  # fmt: skip
    E       AttributeError: module 'sdlc_run_records' has no attribute 'cost_rows'

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    s = s.replace('"duration_ms": 10, "input_tokens": 3}', '"duration_ms": 10, "in": 3}')
    s = s.replace('"duration_ms": 20, "input_tokens": 4}', '"duration_ms": 20, "in": 4}')
    s = s.replace('"rows": [{"session": "s", "duration_ms": 7, "input_tokens": 5}]}', '"rows": [{"session": "s", "duration_ms": 7, "in": 5}]}')
    s = s.replace('(theirs["usd"], theirs["tokens"]["input_tokens"]) == (9.0, 5)', '(theirs["usd"], theirs["tokens"]["in"]) == (9.0, 5)')
    p.write_text(s)

    p = Path("scripts/run_records.py")
    s = p.read_text()
    old = s[s.index("def cost(folder: Path) -> dict | None:"):s.index("# ---------------------------------------------------------------- a run's files in history")]
    new = '''def cost_rows(data: bytes) -> dict:
        """`runs/costs.jsonl` held as `data`, parsed: its `rows` (each a dict naming its `session`, in
        order), the `usd` of each session's last reported total, split `by_role` and `by_model`, the
        `runs` and the `unknown` lines, one that won't parse or decode or a session with no total.
        The one parser of the file: `cost()` and `factory.py`'s `costs_of()` each build on it (752).
        Each line is parsed by `json.loads()` from bytes, so a byte that won't decode is a
        `ValueError`, counted unknown like a line that won't parse (401)."""
        rows: list[dict] = []
        last: dict[str, dict] = {}
        unknown = 0
        for line in data.splitlines():
            try:
                row = json.loads(line)
            except ValueError:
                row = None
            if not isinstance(row, dict) or not isinstance(row.get("session"), str):
                unknown += 1 if line.strip() else 0
                continue
            rows.append(row)
            if isinstance(row.get("cost_usd"), int | float) or row["session"] not in last:
                last[row["session"]] = row
        usd, by_role, by_model = 0.0, {}, {}
        for row in last.values():
            value = row.get("cost_usd")
            if not isinstance(value, int | float):
                unknown += 1
                continue
            usd += value
            for split, key in ((by_role, "role"), (by_model, "model")):
                name = str(row.get(key) or "unknown")
                split[name] = round(split.get(name, 0.0) + value, 4)
        return {
            "rows": rows, "usd": round(usd, 4), "by_role": by_role, "by_model": by_model,
            "runs": len(rows), "unknown": unknown,
        }  # fmt: skip


    def cost(folder: Path) -> dict | None:
        """What the run's agents cost, from `runs/costs.jsonl` (`cost_rows()`), plus their time: None
        without the file."""
        path = folder / COSTS
        if not path.is_file():
            return None
        out = cost_rows(path.read_bytes())
        rows = out.pop("rows")
        out["duration_ms"] = sum(
            r["duration_ms"] for r in rows if isinstance(r.get("duration_ms"), int)
        )
        return out


    '''
    s = s.replace(old, new); p.write_text(s)

    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    start = s.index("def costs_of(data: bytes) -> dict:")
    end = s.index("def check_line(folder: Path) -> str:")
    new = '''def costs_of(data: bytes) -> dict:
        """`run_cost()` of a `runs/costs.jsonl` held as `data`, wherever it was read from: a folder,
        or a commit's copy of one (729), as `run_records.cost_rows()` parses it, plus its tokens."""
        out = run_records.cost_rows(data)
        rows = out.pop("rows")
        out["tokens"] = {
            key: sum(r[key] for r in rows if isinstance(r.get(key), int)) for key in USAGE_FIELDS
        }
        return out


    '''
    s = s[:start] + new + s[end:]
    p.write_text(s)
    EOF
    uv run --group dev ruff format scripts/run_records.py plugins/factory/scripts/factory.py tests/test_board.py tests/test_land.py plugins/factory/scripts/landing.py plugins/factory/scripts/patch_round.py; uv run --group dev pytest -q tests/test_board.py -k "cost" -n 4 2>&1 | tail -3; grep -rn "costs_of\|run_cost(" tests | head
Exit: 0
Stages: 0 0
Output:
    1 file reformatted, 5 files left unchanged

    ....                                                                     [100%]
    4 passed in 1.02s
    tests/test_factory_stop.py:347:    assert factory.run_cost(folder)["unknown"] >= 1
    tests/test_factory_agent.py:587:    cost = factory.run_cost(folder)
    tests/test_factory_agent.py:599:    cost = factory.run_cost(folder)
    tests/test_factory_agent.py:608:    assert factory.run_cost(folder)["usd"] == 0.2
    tests/test_factory_agent.py:613:    assert factory.run_cost(folder)["unknown"] == 2
    tests/test_factory_agent.py:855:def test_the_hand_back_says_what_the_run_cost(tmp_path, capsys) -> None:
    tests/test_board.py:376:    mine, theirs = sdlc.run_records.cost(folder), factory.run_cost(folder)
    tests/test_board.py:385:    the board's `cost()` and the factory's `costs_of()` each build on it, adding only the time
    tests/test_board.py:410:    mine, theirs = sdlc.run_records.cost(folder), factory.costs_of(data)
    tests/test_board.py:425:    mine, theirs = sdlc.run_records.cost(folder), factory.run_cost(folder)
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 26

Command:
    grep -n '"rows": rows, "usd": round(usd, 4)' scripts/run_records.py
Exit: 0
Output:
    2628:        "rows": rows, "usd": round(usd, 4), "by_role": by_role, "by_model": by_model,

### Call 27

Command:
    uv run --group dev pytest -q tests/test_board.py -k "parsed_in_one_place" 2>&1 | grep -E "^E " | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ['s-1', 's-2'] == ['s-1', 's-1', 's-2']
    E
    E         At index 1 diff: 's-2' != 's-1'

### Call 28

Command:
    grep -n "def _newest\|def view" -A30 scripts/register_github.py | head -90; grep -n "test_stopped_notes_are_posted_over_older_ones" -A40 tests/*.py | head -60
Exit: 0
Stages: 0 0
Output:
    tests/test_register_github.py-1337-    root = _repo(tmp_path)
    tests/test_register_github.py-1338-    rg = sdlc.register_github
    tests/test_register_github.py-1339-    mark = "<!-- sdlc:notes:2026-12-01-1 -->\n"
    tests/test_register_github.py-1340-    holders = _holders()
    tests/test_register_github.py-1341-    holders[0]["comments"] += [
    tests/test_register_github.py-1342-        _comment(1, 7, mark + "Old notes.\n"),
    tests/test_register_github.py-1343-        _comment(1, 8, mark + "New notes.\n"),
    tests/test_register_github.py-1344-        _comment(1, 9, mark + "Not theirs.\n", "NONE", "stranger"),
    tests/test_register_github.py-1345-    ]
    tests/test_register_github.py-1346-    _seeded(tmp_path, holders)
    tests/test_register_github.py-1347-    assert rg.notes_of(root, "2026-12-01-1") == "New notes.\n"
    tests/test_register_github.py-1348-
    tests/test_register_github.py-1349-
    tests/test_register_github.py-1350-# ---------------------------------------------------------------- 585: the filed issue adopted
    tests/test_register_github.py-1351-
    tests/test_register_github.py-1352-FILED_BODY = "They vanish.\r\n\r\nSteps: pin one, reload.\n"
    tests/test_register_github.py-1353-FILED_BUG = ("## [2026-12-02-1] [bug] Pinned drafts vanish\nSeverity: med\nPriority: high\n"
    tests/test_register_github.py-1354-             "Issue: #10\n\nA pinned draft is gone after a reload.\n")  # fmt: skip
    tests/test_register_github.py-1355-
    tests/test_register_github.py-1356-

### Call 29

Command:
    grep -n "def _comment" -A12 tests/test_register_github.py; grep -n "createdAt\|\"created\"" tests/test_register_github.py | head; grep -n "created" scripts/trackers/github.py | head
Exit: 0
Stages: 0 0
Output:
    98-def _issue(n: int, title: str, labels: list[str], body: str, comments: list[dict]) -> dict:
    99-    return {
    100-        "number": n, "title": title, "url": f"https://github.com/o/r/issues/{n}",
    101-        "state": "OPEN", "labels": [{"name": x} for x in labels], "body": body,
    102-        "comments": comments, "reason": None, "assignees": [], "blockedBy": [],
    93:        "createdAt": f"2026-12-01T00:{cid:04d}",
    262:               "author": "me", "created": "2026-12-01T00:00"}  # fmt: skip
    1005:            older = {**_comment(3, 7, entry), "createdAt": "2026-01-01T00:0007"}
    1290:        "createdAt": "2026-10-26T00:0005",
    1610:                   "author": "me", "created": f"2026-12-01T00:0{n}"}  # fmt: skip
    1629:            "author": "me", "created": "2026-12-01T00:01"}  # fmt: skip
    1871:    return {**_comment(n, cid, body, assoc, who), "createdAt": made, "updatedAt": edited or made}
    994:    INTAKE_FIELDS = "number,url,title,body,labels,author,createdAt,comments"
    1048:                    "created": i.get("createdAt"),
    1074:                "body": c.get("body") or "", "created": c.get("createdAt") or "",
    1129:    DROPPED_FIELDS = "number,title,body,labels,stateReason,createdAt,closedAt,comments"
    1134:        `stateReason`, `createdAt`, `closedAt` and `comments`, each comment its `association` and
    1162:        `author`, `association`, `body`, `created` and `updated`; (comments, None), or (None,
    1187:                "body": c.get("body") or "", "created": c.get("created_at") or "",
    1188:                "updated": c.get("updated_at") or c.get("created_at") or "",

### Call 30

Command:
    grep -n '"id"' scripts/trackers/github.py scripts/register_github.py | head -20
Exit: 0
Stages: 0 0
Output:
    scripts/trackers/github.py:614:        """Why issue `change["id"]` isn't the one this change was numbered from, or None when it
    scripts/trackers/github.py:698:        if not pr.get("id"):
    scripts/trackers/github.py:881:        issue = self._view(str(int(change["id"])))
    scripts/trackers/github.py:1071:                "id": int(m.group(1)) if m else None, "url": c.get("url"),
    scripts/trackers/github.py:1184:                "issue": int(m.group(1)), "id": c.get("id"),
    scripts/trackers/github.py:1554:        number = int(change["id"])
    scripts/trackers/github.py:1693:        issue = self._view(str(int(change["id"])))
    scripts/register_github.py:310:    out["retired"].setdefault(ident, {"issue": holder["number"], "comment": comment["id"]})
    scripts/register_github.py:340:        ordered = sorted(h["comments"], key=lambda c: (c.get("created") or "", c.get("id") or 0))
    scripts/register_github.py:350:                        "comment": c["id"],
    scripts/register_github.py:362:                    {"issue": h["number"], "comment": c.get("id"), "text": text})  # fmt: skip
    scripts/register_github.py:370:                    "comment": c.get("id"),
    scripts/register_github.py:678:        found = next((c for c in issue["comments"] if c.get("id") == comment), None)
    scripts/register_github.py:690:        order = lambda c: (c.get("created") or "", c.get("id") or 0)  # noqa: E731
    scripts/register_github.py:694:                return {"number": issue["number"], "comment": c.get("id"), "url": c.get("url")}
    scripts/register_github.py:926:        self.done.append({"id": ident, "action": "File", "issue": number,
    scripts/register_github.py:1019:    after = {e["id"]: e for e in plan["after"]}
    scripts/register_github.py:1020:    before = {e["id"]: e for e in plan["before"]}
    scripts/register_github.py:1091:    run.done.append({"id": ident, "action": "Update", "issue": found["issue"],
    scripts/register_github.py:1158:    run.done.append({"id": ident, "action": "Retire", "issue": number, "url": run._url(number)})

### Call 31

Command:
    sed -n 675,700p scripts/register_github.py; sed -n 1060,1078p scripts/trackers/github.py
Exit: 0
Output:
    def _labelled(wanted: set[str]):
        HOLDER_FIELDS = "number,url,state,title,body,labels,comments"
        ISSUE_COMMENT_RE = re.compile(r"#issuecomment-(\d+)$")

        @classmethod
        def _holder(cls, issue: dict) -> dict:
            """An issue as core reads a holder: its labels as names, each comment's database `id`
            (from its URL), author, `association` and creation time."""
            comments = []
            for c in issue.get("comments") or []:
                m = cls.ISSUE_COMMENT_RE.search(c.get("url") or "")
                comments.append({
                    "id": int(m.group(1)) if m else None, "url": c.get("url"),
                    "author": (c.get("author") or {}).get("login"),
                    "association": c.get("authorAssociation") or "NONE",
                    "body": c.get("body") or "", "created": c.get("createdAt") or "",
                })  # fmt: skip
            return {
                "number": issue.get("number"), "url": issue.get("url"),
                "state": issue.get("state"), "title": issue.get("title") or "",

### Call 32

Command:
    sed -n 1290,1316p tests/test_register_github.py; grep -n "def notes_of" -A25 scripts/register_github.py | head -40
Exit: 0
Stages: 0 0
Output:
    439-def ids_used(home: Path, day: str) -> list[int]:
    440-    """Every `n` an entry marker dated `day` holds on GitHub, on open and closed holders, and on
    441-    retired and moved comments alike, and each id a close recorded as given (`give()`, 739), so
    442-    none is given twice; raises `OSError` when GitHub can't answer."""
    443-    labels = (*KIND_LABELS.values(), RETIRED_LABEL)
    444-    found, why = _tracker(sdlc.main_root(home)).holders(labels, every=True)
    445-    if found is None:
    446-        raise OSError(f"GitHub couldn't be read: {why}")
    447-    used = []
    448-    for h in found:
    449-        for text in [h.get("body") or "", *(c.get("body") or "" for c in h["comments"])]:
    450-            for ident in [*ANY_MARK_RE.findall(text), *SEED_RE.findall(text)]:
    451-                if ident.rpartition("-")[0] == day:
    452-                    used.append(int(ident.rpartition("-")[2]))
    453-    for key, held in sends(home).items():
    454-        on, _, n = str(held.get("to") or "").rpartition("-")
    455-        if key.startswith("given:") and on == day and n.isdigit():
    456-            used.append(int(n))
    457-    return used
    458-

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_github.py")
    s = p.read_text()
    anchor = '''def test_an_entrys_newest_notes_are_read(tmp_path, gh) -> None:'''
    add = '''def test_newest_and_view_order_comments_alike() -> None:
        """752 (2026-12-31-1): `_newest()` and `view()` order an issue's comments by one function,
        `comment_order()`: by creation time, then id, a comment with no id yet last among its time.
        Where ids and dates disagree, the later dated is the newer for both."""
        rg = sdlc.register_github
        mark = "<!-- sdlc:notes:2026-12-01-1 -->"
        comments = [
            {"id": 9, "created": "2026-12-01T00:01", "association": "OWNER", "body": f"{mark}\\nOld.\\n"},
            {"id": 8, "created": "2026-12-01T00:02", "association": "OWNER", "body": f"{mark}\\nNew.\\n"},
            {"id": None, "created": "2026-12-01T00:01", "association": "OWNER", "body": "x"},
        ]
        ordered = sorted(comments, key=rg.comment_order)
        assert [c["id"] for c in ordered] == [9, None, 8]
        assert rg._newest({"comments": comments}, mark) == "New.\\n"


    '''
    assert anchor in s; s = s.replace(anchor, add + anchor); p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -k "order_comments_alike" 2>&1 | grep -E "^E " | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AttributeError: module 'sdlc_register_github' has no attribute 'comment_order'. Did you mean: '_comment_holds'?

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_github.py")
    s = p.read_text()
    s = s.replace("`comment_order()`: by creation", "`_comment_order()`: by creation").replace("key=rg.comment_order", "key=rg._comment_order")
    p.write_text(s)
    p = Path("scripts/register_github.py")
    s = p.read_text()
    old1 = '''        ordered = sorted(h["comments"], key=lambda c: (c.get("created") or "", c.get("id") or 0))
    '''
    new1 = '''        ordered = sorted(h["comments"], key=_comment_order)
    '''
    assert old1 in s; s = s.replace(old1, new1)
    old2 = '''        order = lambda c: (c.get("created") or "", c.get("id") or 0)  # noqa: E731
            for c in sorted(issue["comments"], key=order):
                found = _entry_of(issue, c)'''
    new2 = '''        for c in sorted(issue["comments"], key=_comment_order):
                found = _entry_of(issue, c)'''
    assert old2 in s; s = s.replace(old2, new2)
    old3 = '''    `mark`, CRLF read as LF; None with none. Newest by comment id, which GitHub hands out in the
        order comments are made, then by creation time."""
        found = None
        order = lambda c: (c.get("id") is None, c.get("id") or 0, c.get("created") or "")  # noqa: E731
        for c in sorted(issue["comments"], key=order):'''
    new3 = '''    `mark`, CRLF read as LF; None with none. Newest by `_comment_order()`."""
        found = None
        for c in sorted(issue["comments"], key=_comment_order):'''
    assert old3 in s; s = s.replace(old3, new3)
    old4 = '''def _newest(issue: dict, mark: str) -> str | None:'''
    new4 = '''def _comment_order(comment: dict) -> tuple:
        """The one order of an issue's comments, oldest first: by creation time, then by id, which
        GitHub hands out in the order comments are made, a comment with no id yet last among its
        time. `view()`, `_posted()` and `_newest()` all read by it (752)."""
        return (comment.get("created") or "", comment.get("id") is None, comment.get("id") or 0)


    def _newest(issue: dict, mark: str) -> str | None:'''
    s = s.replace(old4, new4); p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -n 4 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    tests/test_register_github.py:1331: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_register_github.py::test_stopped_notes_are_posted_over_older_ones
    1 failed, 146 passed in 138.74s (0:02:18)

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_github.py")
    s = p.read_text()
    old = '''    holders[0]["comments"].append(_comment(1, 7, mark + "Old notes.\\n"))
        _seeded(tmp_path, holders)
        text = "New notes.\\n"'''
    new = '''    old = {**_comment(1, 7, mark + "Old notes.\\n"), "createdAt": "2026-10-26T00:0007"}
        holders[0]["comments"].append(old)  # before the fake's clock, as an older one is (752)
        _seeded(tmp_path, holders)
        text = "New notes.\\n"'''
    assert old in s; s = s.replace(old, new); p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -k "stopped_notes_are_posted or order_comments_alike or newest_notes" -n 3 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ...                                                                      [100%]
    3 passed in 0.69s

### Call 36

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "order_comments_alike" 2>&1 | grep -E "^E " | head -2
Exit: 0
Stages: 1 0 0
Output:
    E       assert [8, 9, None] == [9, None, 8]
    E

### Call 37

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "order_comments_alike" 2>&1 | tail -1; grep -n "def issue" -A14 scripts/trackers/github.py
Exit: 0
Output:
    783-        # git 2.50 leaves the remote's `HEAD` alone on a fetch that names its refspecs, with
    784-        # `followRemoteHEAD` or without: it is said for a git that doesn't.
    785-        try:
    786-            out = subprocess.run(
    --
    1105:    def issue(self, number: int) -> tuple[dict | None, str | None]:
    1106-        """Issue `number` as GitHub has it now, in any state, as `_holder()` gives one: (issue,
    1107-        None), or (None, why). Read-only: what the register reads of an issue someone filed before
    1108-        it holds an entry there (585)."""
    1109-        seen = self._view(str(int(number)), self.HOLDER_FIELDS)
    1110-        if seen is None:
    1111-            return None, f"gh issue view failed on #{int(number)}"
    1112-        return self._holder(seen), None
    1113-
    1114-    def verdict_comments(self, limit: int = 500) -> tuple[list[dict] | None, str | None]:
    1115-        """Where triage's verdicts are, as `_holder()` gives each issue: every open one, and every
    1116-        one labelled `triaged`, closed or not; (issues, None), or (None, why)."""
    1117-        found, why = self.holders((TRIAGED,), every=True, limit=limit)
    1118-        if found is None:
    1119-            return None, why

### Call 38

Command:
    grep -rn "\.issue(" scripts plugins --include=*.py | grep -v "def issue" | head
Exit: 0
Output:
    scripts/register_github.py:798:            issue, why = self.tracker.issue(number)
    scripts/register_github.py:864:            found, why = self.tracker.issue(first)
    scripts/register_github.py:887:            found, why = self.tracker.issue(first)
    scripts/register_github.py:1528:            issue, why = _tracker(home).issue(number)

### Call 39

Command:
    for l in 785 855 880; do sed -n "${l},$((l+15))p" scripts/register_github.py; echo ----; done; grep -n "def _post_once\|def _sent_or\|^def \|    def " scripts/register_github.py | awk -F: '$1>760 && $1<900'
Exit: 0
Output:
            found = found or self.view["issues"].get(first)
            if found is None:
                found, why = self.tracker.issue(first)
                if found is None:
                    return None, f"#{first}, {ident}'s Issue:, can't be read: {why}"
            self.view["seeds"][ident] = first
            self.view["issues"][first] = {
                **found,
                "state": "OPEN",
                "labels": sorted(set(found["labels"]) | labels),
            }
    ----
    762:    def once(self, key: str, call, number: int | None = None,
    792:    def _shown(self, number: int, shows) -> tuple[dict | None, str | None]:
    805:    def holder(self, ident: str, entry: dict) -> tuple[int | None, str | None]:
    814:            def call():
    835:        def call():
    850:    def filed(self, ident: str, entry: dict) -> tuple[int | None, str | None]:
    878:        def call():
    898:    def _opened(self, held: dict, labels: set[str], body: str) -> None:

### Call 40

Command:
    git log --oneline -S"newest(issue)" -- scripts/register_github.py | tail -3; grep -n "Outcome\|readers" .sdlc/work/752-*/intent.md | head -3
Exit: 0
Stages: 0 0
Output:
    fc08cb8d A register write is skipped only when its GitHub issue already shows it
    45:## Outcome
    58:- `issue()`'s docstring names its three readers.

### Call 41

Command:
    git log -1 --format=%B fc08cb8d | head -5; git log --oneline -S"_tracker(home).issue(number)" -- scripts/register_github.py | tail -2
Exit: 0
Stages: 0 0
Output:
    A register write is skipped only when its GitHub issue already shows it

    With the register on GitHub issues, `inbox-commit` can exit 0 with the register not as the person approved it. See .sdlc/work/737-register-writes-check-the-issue-before-they-skip/.

    Carried forward:
    fc08cb8d A register write is skipped only when its GitHub issue already shows it

### Call 42

Command:
    grep -n "snapshot" plugins/factory/README.md | head -20; git grep -n "stopped or was set aside\|leaves no snapshot\|patch-<k>.snapshot\|stop.md" -- README.md docs plugins/factory/README.md plugins/factory/skills | head
Exit: 0
Stages: 0 0
Output:
    500:  code is not gated again, and any edit to a landable path is, snapshotted or not. A red
    518:  since: `factory.py snapshot`, run after every builder report, takes it as the attempt, vouched as
    525:  the base branch, and the gate then runs as it would have. What `snapshot` prints says which
    901:- **Checks written to run unattended.** After every builder report, `factory.py snapshot` also
    906:- **Later rounds read the rework.** After every builder report, `factory.py snapshot` hashes what
    928:  the answer changed since round `N-1`'s snapshot call it in, and the UI reviewers when they touch
    931:  longer matches the report (a gate fix or a mend added to it), a snapshot is missing, round
    1138:| `done` | nothing: `patch-verdicts --record` wrote its done record and snapshot (a train's round, its arbiter's kept lines and `DONE-TREE:` too, and a pair's upper round `GATE: tip`, never gated but at the tip) | terminal |
    1517:                                command and why, none naming "$SDLC_BASE": written by snapshot,
    1667:  build/patch-<k>.done.md       DONE and REVIEWED: yes or no, with build/patch-<k>.snapshot, the
    2150:which `snapshot` may take as the round's attempt (`check`, `take_check()`),
    plugins/factory/README.md:1139:| `stop` | your next `/sdlc-factory:build NNN`: a third red gate, changes a review asked for (a person's round), a reply still unread after its mend, a report still missing a `- BUILT:` line after its mend, an
    plugins/factory/README.md:1667:  build/patch-<k>.done.md       DONE and REVIEWED: yes or no, with build/patch-<k>.snapshot, the
    plugins/factory/README.md:1669:                                build/patch-<k>.stop.md, STOP and WHY:

### Call 43

Command:
    sed -n 1660,1680p plugins/factory/README.md; git grep -n "733" -- plugins/factory/README.md | head
Exit: 0
Stages: 1 0
Output:
                                    opened on> and UNTRACKED: <path>, a line each; one of a pair,
                                    PAIRED-ABOVE: or PAIRED-BELOW: <the change beside it>
      build/patch-<k>.md            its builder's report, with a BUILT: line for each answer built
                                    and its ## Evidence; build/patch-<k>.evidence.md its record
      build/patch-<k>.gate.md       its gate's attempts, in a build round's shape; .fixes, one line
                                    for each time its red gate went back to the builder
      build/patch-<k>.done.md       DONE and REVIEWED: yes or no, with build/patch-<k>.snapshot, the
                                    round's hashes, and GATE: tip for a pair's upper round; or
                                    build/patch-<k>.stop.md, STOP and WHY:
      build/patch-<k>.aside.md      a pair's upper round set aside, vouched: ASIDE, WHY:, SHARED:
                                    <path> a line each and ASIDE-TREE: <its tree as set aside>
      build/patch-<k>.amended       the paths a landing took into the change's commit: its first
                                    commit, or an amend of a put-back change's
      reviews/patch-<k>/<role>.md   each reviewer's reply, when the round's review was due, with
                                    <role>.build, the build it read and the reply's hash
      runs/stopped.md               while the run is stopped: STOPPED: ship, mend, reask, hand,
                                    parked or rerun, the NEXT: step in a few words, a longer
                                    sentence saying why, each
                                    - PROBLEM: as verdicts worded it, and, for a run that had
                                    stopped early, its - STUCK: and - UNTESTABLE: lines; removed by

### Call 44

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    old = '''  build/patch-<k>.done.md       DONE and REVIEWED: yes or no, with build/patch-<k>.snapshot, the
                                    round's hashes, and GATE: tip for a pair's upper round; or
                                    build/patch-<k>.stop.md, STOP and WHY:
    '''
    new = '''  build/patch-<k>.done.md       DONE and REVIEWED: yes or no, with build/patch-<k>.snapshot, the
                                    round's hashes, and GATE: tip for a pair's upper round; or
                                    build/patch-<k>.stop.md, STOP and WHY:, with the same snapshot
                                    when it could be taken, which only the landing reads, for what
                                    the stopped round wrote
    '''
    assert old in s; s = s.replace(old, new); p.write_text(s)
    EOF
    sed -n 1136,1140p plugins/factory/README.md | cut -c1-200
Exit: 0
Stages: 0 0
Output:
    | `arbitrate` | a train's round alone: the arbiter's `reviews/patch-<k>/verified.md` (`agent --task patch-arbitrate`), when a reviewer asks for changes, weighed only for the build it read and as `agen
    | `mend` | one mend of a reply whose session ran nothing, whose record can't be trusted or whose verdict won't read, of a builder's report naming no `- BUILT:` line for an answer the round was given,
    | `done` | nothing: `patch-verdicts --record` wrote its done record and snapshot (a train's round, its arbiter's kept lines and `DONE-TREE:` too, and a pair's upper round `GATE: tip`, never gated but
    | `stop` | your next `/sdlc-factory:build NNN`: a third red gate, changes a review asked for (a person's round), a reply still unread after its mend, a report still missing a `- BUILT:` line after its

### Call 45

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    old = "a loop or a term the landing didn't show; written as `build/patch-<k>.stop.md` | you |"
    new = "a loop or a term the landing didn't show; written as `build/patch-<k>.stop.md`, with the round's snapshot when it can be taken, for the landing to tell what the round wrote from a file added after it | you |"
    assert old in s; s = s.replace(old, new); p.write_text(s)
    EOF
    uv run --group dev ruff format plugins scripts tests >/dev/null; uv run --group dev ruff check plugins scripts tests | tail -3
    uv run --group dev pytest -q -n 8 --dist worksteal tests/test_land.py tests/test_board.py tests/test_patch_round.py tests/test_patch_lifecycle.py tests/test_train_marshal.py tests/test_modules.py tests/test_factory_agent.py tests/test_factory_stop.py tests/test_retro.py 2>&1 | tail -4
Exit: 0
Stages: 1 0
Output:
    All checks passed!
    tests/test_modules.py:2620: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_no_record_reader_is_defined_twice - Assert...
    1 failed, 1837 passed, 87 skipped in 149.27s (0:02:29)

### Call 46

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_no_record_reader_is_defined_twice 2>&1 | grep -E "^E " | head; sed -n 2580,2625p tests/test_modules.py
Exit: 0
Output:
            for name in set(_definitions(tree)) & ours
        }


    def test_no_record_reader_is_defined_twice() -> None:
        """495 R5: no factory script defines a name the module defines, but the pairs `KEPT_APART`
        lists, each still defined on both sides and still differing once both are read bare; the
        checker is shown to catch a sample first, and an import to be no definition."""
        records = _tree(RECORDS_PY)
        sample = {"sample.py": ast.parse('LEDGER_RE = re.compile("x")\nfrom x import VERDICT_RE\n')}
        assert _defined_twice(records, sample) == {("sample.py", "LEDGER_RE")}
        scripts = {p.name: _tree(p) for p in FACTORY_SIDE}
        twice = _defined_twice(records, scripts)
        unlisted = sorted(twice - set(KEPT_APART))
        assert not unlisted, f"defined in run_records.py and again in a factory script: {unlisted}"
        gone = sorted(set(KEPT_APART) - twice)
        assert not gone, f"KEPT_APART lists a pair one side no longer defines: {gone}"
        ours = _definitions(records)
        same = sorted(
            (script, name)

### Call 47

Command:
    grep -n "cost_rows" plugins/factory/scripts/factory.py
Exit: 0
Output:
    11562:def cost_rows(folder: Path) -> list[dict]:
    11611:    or a commit's copy of one (729), as `run_records.cost_rows()` parses it, plus its tokens."""
    11612:    out = run_records.cost_rows(data)
    12670:        purpose = purpose_of(task, role, rnd, first, land, cost_rows(folder))
    14855:        tagged = {"purpose": purpose_of("spec", role, None, 1, None, cost_rows(folder)),

### Call 48

Command:
    sed -n 11560,11580p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def cost_rows(folder: Path) -> list[dict]:
        """The rows of the change's `runs/costs.jsonl` so far, each a dict; a line that isn't one is
        skipped, as `run_cost()` skips it."""
        path = folder / run_records.COSTS
        rows = []
        for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if isinstance(row, dict):
                rows.append(row)
        return rows


    def record_cost(
        folder: Path, session: str, role: str, model: str, figures: dict,
        started: str | None = None, ended: str | None = None, tagged: dict | None = None,
        *, effort: str | None = None, model_from: str = "config",

### Call 49

Command:
    grep -n "def purpose_of" -A25 plugins/factory/scripts/factory.py | grep -n "rows\|session" ; grep -n '"session"' plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
    22:11562-def cost_rows(folder: Path) -> list[dict]:
    23:11563-    """The rows of the change's `runs/costs.jsonl` so far, each a dict; a line that isn't one is
    26:11566-    rows = []
    6684:        if isinstance(row, dict) and row.get("session") == session:
    7416:    out = {"change": folder.name, "role": who, "task": task, "session": chosen.get("session")}
    11592:    row = {"session": session, "role": role, "model": model, "effort": passed,
    12644:            row = {"session": session, "role": role, "model": model, "effort": effort,
    12701:            root, folder, {"role": role, "task": task, "round": rnd, "session": session,
    12729:    out = {"change": folder.name, "task": task, "role": role, "model": model, "session": session}
    12947:            row = {"session": session, "role": role, "model": AUTOPILOT_MODEL, "effort": effort,
    12969:    out = {"task": task, "role": role, "model": AUTOPILOT_MODEL, "session": session,
    13113:            "session": session, **({"why": why} if session is None else {}),
    14839:            row = {"session": session, "role": role, "model": model, "effort": effort,

### Call 50

Command:
    sed -i '' 's/cost_rows(data)/parse_costs(data)/g; s/def cost_rows(data: bytes)/def parse_costs(data: bytes)/; s/run_records\.cost_rows()/run_records.parse_costs()/g; s/(`cost_rows()`)/(`parse_costs()`)/g' scripts/run_records.py plugins/factory/scripts/factory.py tests/test_board.py
    sed -i '' 's/sdlc\.run_records\.cost_rows(data)/sdlc.run_records.parse_costs(data)/; s/"cost_rows", lambda/"parse_costs", lambda/; s/`run_records\.cost_rows()` alone/`run_records.parse_costs()` alone/' tests/test_board.py
    grep -rn "cost_rows\|parse_costs" scripts tests plugins --include=*.py | grep -v "cost_rows(folder)\|def cost_rows(folder"; ls *-E scripts/*-E 2>/dev/null
Exit: 1
Output:
    (eval):3: no matches found: --include=*.py
    (eval):3: no matches found: *-E

### Call 51

Command:
    grep -rn "cost_rows\|parse_costs" scripts tests plugins | grep -v "cost_rows(folder)\|def cost_rows(folder"; git status --short
Exit: 0
Output:
    scripts/run_records.py:2596:def parse_costs(data: bytes) -> dict:
    scripts/run_records.py:2634:    """What the run's agents cost, from `runs/costs.jsonl` (`parse_costs()`), plus their time: None
    scripts/run_records.py:2639:    out = cost_rows(path.read_bytes())
    tests/test_factory_stop.py:235:def _cost_rows(folder: Path) -> list[dict]:
    tests/test_board.py:384:    """752 (2026-12-31-6): `runs/costs.jsonl` is parsed by `run_records.parse_costs()` alone, and
    tests/test_board.py:398:    parsed = sdlc.run_records.parse_costs(data)
    tests/test_board.py:409:        monkeypatch.setattr(records, "parse_costs", lambda data: dict(said))
    plugins/factory/scripts/factory.py:11611:    or a commit's copy of one (729), as `run_records.parse_costs()` parses it, plus its tokens."""
    plugins/factory/scripts/factory.py:11612:    out = run_records.parse_costs(data)
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/patch_round.py
     M scripts/register_github.py
     M scripts/run_records.py
     M scripts/trackers/github.py
     M tests/test_board.py
     M tests/test_land.py
     M tests/test_register_github.py
    ?? .sdlc/work/

### Call 52

Command:
    sed -n 2594,2600p scripts/run_records.py; grep -n "parse_costs\|cost_rows" tests/test_board.py | head -3; uv run --group dev ruff format --check scripts plugins tests | tail -1; uv run --group dev pytest -q -n 6 tests/test_board.py tests/test_modules.py -k "cost or record_reader or defined" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    def parse_costs(data: bytes) -> dict:
        """`runs/costs.jsonl` held as `data`, parsed: its `rows` (each a dict naming its `session`, in
        order), the `usd` of each session's last reported total, split `by_role` and `by_model`, the
        `runs` and the `unknown` lines, one that won't parse or decode or a session with no total.
        The one parser of the file: `cost()` and `factory.py`'s `costs_of()` each build on it (752).
    384:    """752 (2026-12-31-6): `runs/costs.jsonl` is parsed by `run_records.parse_costs()` alone, and
    398:    parsed = sdlc.run_records.parse_costs(data)
    409:        monkeypatch.setattr(records, "parse_costs", lambda data: dict(said))
    326 files already formatted
    ..........                                                               [100%]
    10 passed in 8.43s

### Call 53

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/run_records.py"); s = p.read_text()
    s = s.replace("""    The one parser of the file: `cost()` and `factory.py`'s `costs_of()` each build on it (752).""","""    The one parser of its totals: `cost()` and `factory.py`'s `costs_of()` each build on it (752).""")
    p.write_text(s)
    p = Path("tests/test_board.py"); s = p.read_text()
    s = s.replace("""`runs/costs.jsonl` is parsed by `run_records.parse_costs()` alone, and""","""`runs/costs.jsonl`'s totals are parsed by `run_records.parse_costs()`, and""")
    p.write_text(s)
    EOF
    mkdir -p .sdlc/work/752-a-stopped-patch-round-says-what-it-wrote
    cat > .sdlc/work/752-a-stopped-patch-round-says-what-it-wrote/notes.md <<'EOF'
    # Notes

    - [ ] `factory.cost_rows()` still reads `runs/costs.jsonl` itself, as text, keeping every dict row,
      one with no string `session` included, for `purpose_of()`. Folding it into
      `run_records.parse_costs()` would drop such rows and change what `purpose_of()` counts, so it is
      left for a change that settles whether a row with no session should count there.
    EOF
    uv run --group dev ruff format --check scripts plugins tests | tail -1
Exit: 0
Stages: 0 0
Output:
    326 files already formatted
    [This command modified 1 file you've previously read: scripts/run_records.py. Call Read before editing.]

### Call 54

Command:
    git grep -n "leaves no snapshot\|no snapshot of its files\|ask record alone\|ordered by comment id\|Newest by comment id" -- README.md docs plugins/factory/README.md scripts plugins | head
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 55

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 752 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
      REF: 9d707169d6ca0b39ff854d439773ba35cb1b0eaa
      SHARD: 1
      CHANGED: plugins/factory/scripts/landing.py
    scripts/register_github.py
    tests/test_land.py
      CHANGED_SET: true
      UV_PYTHON_INSTALL_DIR: /home/<name>/work/_temp/uv-python-dir
      UV_CACHE_DIR: /home/<name>/work/_temp/setup-uv-cache
    ##[endgroup]
    tests/test_board.py:384:101: E501 Line too long (101 > 100)
    Found 1 error.
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    tests/test_board.py:384:101: E501 Line too long (101 > 100)
    Remote gate red (red at gate (1): ruff check): run 52816673360

### Call 56

Command:
    sed -n 383,387p tests/test_board.py
Exit: 0
Output:
    def test_the_costs_file_is_parsed_in_one_place(repo, monkeypatch) -> None:
        """752 (2026-12-31-6): `runs/costs.jsonl`'s totals are parsed by `run_records.parse_costs()`, and
        the board's `cost()` and the factory's `costs_of()` each build on it, adding only the time
        and the tokens."""
        data = (

### Call 57

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py"); s = p.read_text()
    s = s.replace('''    """752 (2026-12-31-6): `runs/costs.jsonl`'s totals are parsed by `run_records.parse_costs()`, and
        the board's `cost()` and the factory's `costs_of()` each build on it, adding only the time
        and the tokens."""''','''    """752 (2026-12-31-6): `runs/costs.jsonl`'s totals are parsed by `run_records.parse_costs()`,
        and the board's `cost()` and the factory's `costs_of()` each build on it, adding only the
        time and the tokens."""''')
    p.write_text(s)
    EOF
    uv run --group dev ruff check scripts plugins tests | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!

### Call 58

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 752 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 59

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 752 2>&1 | grep -E "passed|failed|green|red|Remote" | head
Exit: 0
Stages: 0 0 0
Output:
    752-a-stopped-patch-round-says-what-it-wrote: this code already passed an earlier check (2026-12-30T19:03:56Z), which the round's snapshot takes as its gate; nothing ran

### Call 60

Command:
    git diff | grep -nE "pass  # writes|rows\[1:\]|tree is not None|id\"\) is None, comment.get\(\"id\"\) or 0, comment.get\(\"created" ; git diff --stat
Exit: 0
Output:
     plugins/factory/README.md              |  6 ++-
     plugins/factory/scripts/factory.py     | 38 +++------------
     plugins/factory/scripts/landing.py     | 34 +++++++++----
     plugins/factory/scripts/patch_round.py | 25 ++++++++--
     scripts/register_github.py             | 18 ++++---
     scripts/run_records.py                 | 41 ++++++++++------
     scripts/trackers/github.py             |  6 ++-
     tests/test_board.py                    | 33 +++++++++++++
     tests/test_land.py                     | 88 ++++++++++++++++++++++++++++++++--
     tests/test_register_github.py          | 19 +++++++-
     10 files changed, 232 insertions(+), 76 deletions(-)

