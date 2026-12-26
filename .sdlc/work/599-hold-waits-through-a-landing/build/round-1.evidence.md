# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 677d5bd3-1ecc-4513-a246-e77dd3728017
Task: build

### Call 1

Command:
    ls .sdlc/work/599-hold-waits-through-a-landing/ && cat .sdlc/work/599-hold-waits-through-a-landing/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      reads `unknown`, as a second guard? Recommended: no; with both readings fixed, `unknown` means the
      id names nothing, which is the person's to see.

    ## Approach

    In `holding.py`, beside `_change_trees()`, read `git worktree list --porcelain` entries that are
    `detached` and, for each, the branch named in its git dir's `rebase-merge/head-name` or
    `rebase-apply/head-name` (`refs/heads/<branch>`); count such a worktree as that branch's, its stage
    read from its `intent.md` as now. In `dep_states()`, before reading `unknown`, an id that names a
    live member of the train under way (read through the train's state in the git common dir, as
    `factory.py train` reads it: neither `landed` nor `ejected`) reads `waits`. Tests: one builds a
    dependency worktree, starts a rebase that stops on a conflict so its HEAD is detached with
    `rebase-merge/head-name` set, and asserts `dep_states()` gives `waits` and `release_state()`'s `why`
    is only the still-waits line; one writes a train state naming the dependency as live with no
    worktree branch out and asserts `waits`. The factory README's hold paragraph says a change being
    landed still holds its waiters.
    ?? .sdlc/work/599-hold-waits-through-a-landing/
    3166bee0 File 2026-12-26-28, 2026-12-26-29
    96132dc0 Close 588-robustness-nits
    5aa5019a Pay down the robustness nits

### Call 2

Command:
    wc -l plugins/factory/scripts/holding.py && grep -n "def \|_change_trees\|worktrees()" plugins/factory/scripts/holding.py | head -80
Exit: 0
Output:
    328:def named_symbols(texts: list[str], tracked: list[str]) -> set[str]:
    356:def _md_spans(lines: list[str]) -> list[tuple[str, int, int]]:
    371:def _string_after(line: str, open_quote: str | None) -> str | None:
    395:def _code_spans(lines: list[str]) -> list[tuple[str, int, int]]:
    431:def symbol_spans(path: str, text: str) -> list[tuple[str, int, int]]:
    445:def _hunks(diff: str) -> list[tuple[int, int]]:
    455:def overlap_of(
    513:def _names_span(symbols: set[str], span: str, path: str) -> bool:
    526:def _tracked(root: Path, base: str) -> list[str]:
    530:def change_texts(folder: Path) -> list[str]:
    543:def waits_on(
    578:        for name, t in _change_trees(root).items():
    604:def release_state(root: Path, folder: Path, start: dict) -> dict | None:
    660:def _id_key(ident: str) -> int:
    665:def set_depends(text: str, ids: list[str]) -> str:
    684:def spend_hold(root: Path, folder: Path) -> str:
    698:def hold_release(root: Path, ident: str) -> int:
    723:def _pause(seconds: float) -> None:
    730:def hold_wait(root: Path, ident: str) -> int:
    769:def cmd_hold(

### Call 3

Command:
    sed -n 1,58p plugins/factory/scripts/holding.py && sed -n 230,295p plugins/factory/scripts/holding.py && sed -n 540,770p plugins/factory/scripts/holding.py
Exit: 0
Output:
            tier = int(meta["tier"]) if meta.get("tier", "").isdigit() else None
            if (tier, meta.get("stage")) not in factory.HOLDS:
                break
            if not any(s == "waits" for _, s, _ in dep_states(root, base, record["on"], folder.name)):
                break
            if time.monotonic() >= bound:
                break
            _pause(factory.HOLD_POLL)
        out = {"change": folder.name, "released": None}
        if not (folder / "intent.md").is_file():
            return factory.emit(out)
        start, _ = factory._start_out(root, ident, "build")
        out["released"] = start.get("released")
        if start["refusals"]:
            return factory.emit({**out, "refusals": start["refusals"]}, 1)
        return factory.emit(out)


    def cmd_hold(
        root: Path, ident: str, on: str | None, approves: str | None = None, run: str | None = None,

### Call 4

Command:
    grep -n "^def worktrees" -A25 plugins/factory/scripts/factory.py && grep -n "TRAIN_STATE\|def train_state\|def _train_state\|def read_train\|\"ejected\"\|'ejected'\|\"landed\"" plugins/factory/scripts/*.py scripts/run_records.py | head -50
Exit: 0
Output:
    plugins/factory/scripts/train.py:1583:    out = {"change": name, "state": "ejected", "reason": reason, "cause": cause, "undo": None,
    plugins/factory/scripts/train.py:1993:            "landed": [n for n in state["order"] if state["changes"][n].get("landed")],
    plugins/factory/scripts/train.py:2002:            "ejected": [{"change": e["change"], "reason": e["reason"],
    plugins/factory/scripts/train.py:2006:        keys = ("landed", "live", "moves", "register_moves", "gates", "ungated", "ejected")
    scripts/run_records.py:296:TRAIN_STATE = "sdlc-factory-train.json"
    scripts/run_records.py:347:WASTE = ("rework", "gate-fix", "mend", "rerun", "ejected", "dropped")
    scripts/run_records.py:361:PARTS = (*PURPOSES, "ejected", "dropped", "untagged")
    scripts/run_records.py:605:        why = "said" if close else ("landed" if landed else None)
    scripts/run_records.py:776:    `TRAIN_STATE`."""
    scripts/run_records.py:1497:    "states": ("live", "proposed", "landed", "ejected"),
    scripts/run_records.py:1500:        (None, "ejected", "train --begin"),  # it couldn't be brought up to date
    scripts/run_records.py:1501:        ("live", "landed", "land --close"),
    scripts/run_records.py:1503:        ("proposed", "landed", "land --close"),  # GitHub merged it, and close finished it
    scripts/run_records.py:1504:        ("live", "ejected", "train --eject"),
    scripts/run_records.py:1507:        ("landed", None, "train --stop"),
    scripts/run_records.py:1508:        ("ejected", None, "train --stop"),
    scripts/run_records.py:1509:        ("landed", None, "train"),  # the train ended
    scripts/run_records.py:1510:        ("ejected", None, "train"),
    scripts/run_records.py:1512:    "builds": (None, "landed", "ejected"),
    scripts/run_records.py:1516:def train_state(train: dict | None, held: bool) -> str | None:

### Call 5

Command:
    sed -n 975,1000p plugins/factory/scripts/factory.py && sed -n 12425,12460p plugins/factory/scripts/factory.py && sed -n 760,800p scripts/run_records.py && sed -n 1480,1560p scripts/run_records.py && sed -n 200,225p plugins/factory/scripts/train.py && sed -n 550,595p plugins/factory/scripts/train.py
Exit: 0
Output:
        # Each far-behind change's undo is in the state before its branch moves (422).
        brought, left, kept = _bring_up_behind(main, cfg, state, picked, base)
        if len(left) == len(picked):
            # Nothing moved, and no train began: the provisional state goes, logged as no train.
            if path := train_path(main):
                path.unlink(missing_ok=True)
            return factory.emit({"refusals": list(left.values())}, 1)
        # A far-behind change whose move `fresh` refused other than on a conflict is left out from
        # the start, as ejected on a refusal: nothing was stacked or committed, so there is nothing to
        # put back (415). One whose conflict git couldn't settle stays live, its conflict met at its
        # first stack (580).
        for name, reason in left.items():
            state["changes"][name]["ejected"] = reason
            state["ejections"].append({"change": name, "reason": reason, "cause": "refusal",
                                       "first": False})  # fmt: skip
        write_train(main, state)
        _log_train(main, {"began": state["began"]})
        out = {"state": "begun", "order": state["order"], "by": by, "base": base, "tip": tip}
        if brought or left or kept:
            out["brought_up"] = brought

### Call 6

Command:
    grep -rln "dep_states" tests/ | head; grep -n "def test.*dep_states\|dep_states(" tests/*.py | head -20
Exit: 0
Output:
    tests/test_stage_lifecycle.py
    tests/test_modules.py
    tests/test_modules.py:3132:    fixture set as the factory's `dep_states()` does: the open and the shipped-not-closed wait;
    tests/test_modules.py:3138:    theirs = [i for i, state, _ in factory.holding.dep_states(root, "main", ids,
    tests/test_stage_lifecycle.py:845:    "holding._change_trees": "gives each open change's to `dep_states()` and `waits_on()`",

### Call 7

Command:
    ls tests | grep -i -E "hold|factory" ; grep -n "release_state\|STILL_WAITS" tests/*.py | head -20; sed -n 830,860p tests/test_stage_lifecycle.py
Exit: 0
Output:
        "sdlc.render_issue": "gives it to the issue's template",
        "closing._close_target": "sets the close's `kind`, which `_close_refusals()` asks of",
        "factory._land_task": "git's index stage in a conflict, never a change's",
        "factory.set_stage": "writes the line, for `cmd_stage()` and `cmd_restart()`, which refuse",
        "holding._change_trees": "gives each open change's to `dep_states()` and `waits_on()`",
        "retro._host_safe": "keeps the stage names of a host's figures that are in the plugin's words",
        "retro.retro": "puts each open change's in the report",
        "run_records.in_train": "gives it to `landing()`",
    }


    def _constants(node: ast.AST) -> set[str]:
        return {n.value for n in ast.walk(node) if isinstance(n, ast.Constant)
                and isinstance(n.value, str)}  # fmt: skip


    def _assigned(body: ast.AST) -> dict[str, ast.AST]:
        """Each plain name `body` assigns, wherever in it, with what it was given."""
        return {n.targets[0].id: n.value for n in ast.walk(body)
                if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)}  # fmt: skip

### Call 8

Command:
    grep -n "def in_train" -A25 scripts/run_records.py; grep -n "member_state\|read_train" tests/test_train_lifecycle.py | head -30
Exit: 0
Output:
    122:        assert records.member_state(factory.read_train(root), "009-other") is None
    126:    assert _member_state(root) == state
    246:            return _went(root, patched, _member_state, _command(root, command))
    301:def test_train_members_reads_as_read_train(tmp_path, monkeypatch, text) -> None:
    302:    """524 R7: `train_members()` accepts exactly the texts `read_train()` accepts, and gives each
    303:    change of its order the state `member_state()` gives it."""
    307:    theirs = factory.read_train(tmp_path)
    309:        {"change": n, "state": records.member_state(theirs, n)} for n in theirs["order"]
    315:    """524 R7: a text `read_train()` accepts whose order holds no name, or whose entry is no table:
    336:        before = factory.read_train(root)
    340:        assert code == 0 or factory.read_train(root) == before, "a refusal writes nothing"
    490:    entry = factory.read_train(root)["changes"].get(NAME)
    526:    state = factory.read_train(root)
    536:    "run_records.member_state": (
    537:        lambda root, run: records.member_state(factory.read_train(root), NAME),
    553:        lambda root, run: factory.train.train_live(factory.read_train(root)),
    676:    "factory.read_train": (lambda root, run: factory.read_train(root) is not None, TREE_STATES),
    792:    "read_train", "train_live", "train_names", "train_running", "train_run_held", "_train_order",
    793:    "train_order", "in_train", "train_state", "member_state", "run_lock", "_loop_reading",
    857:        "def asked(root):\n    return factory.read_train(root)\n"

### Call 9

Command:
    sed -n 520,580p tests/test_train_lifecycle.py; sed -n 660,700p tests/test_train_lifecycle.py; sed -n 770,880p tests/test_train_lifecycle.py; grep -n "def train_live" -A15 plugins/factory/scripts/train.py
Exit: 0
Output:
        left = lifecycles.unlisted(
            lifecycles.found_in_scripts(_reads), TRAIN_READERS, MEMBER_READERS, PASSES_ON, SCHEDULES
        )
        assert not left, left
    248:def train_live(state: dict) -> list[str]:
    249-    """The changes still in the train, in its order: neither ejected nor landed."""
    250-    member_state = factory.run_records.member_state
    251-    return [n for n in state["order"] if member_state(state, n) == "live"]
    252-
    253-
    254-def train_onto(state: dict, name: str) -> str | None:
    255-    """What change `name` stacks on: the stacked commit of the live change before it, or, first
    256-    in the train as it stands, `base_tip` (the base's tip at the start, the last landed change's
    257-    stacked commit, or the base's tip after a move)."""
    258-    live = train_live(state)
    259-    before = live[: live.index(name)] if name in live else []
    260-    return state["changes"][before[-1]]["stacked"] if before else state["base_tip"]
    261-
    262-
    263-def _stacked(state: dict, name: str) -> bool:

### Call 10

Command:
    grep -n "def _all_checkouts" -A15 plugins/factory/scripts/factory.py; grep -n "_all_checkouts\|current_branch" tests/test_modules.py | head; grep -n "^def _stands\|^def stood\|^NAME\b\|^NAME =" -A25 tests/test_train_lifecycle.py | head -80
Exit: 0
Output:
    459-    head, on = _git(root, "rev-parse", "HEAD"), _git(root, "rev-parse", "HEAD~1")
    460-    entry = {
    461-        "worktree": str(root), "pre": head, "on": on, "stacked": head, "stacking": None,
    462-        "impact": "major", "findings": ["D1"], "relanded": True, "failed": "it refused",
    463-        "rounds_before": 0, "checks": [], "checks_sha": None,
    464-    }  # fmt: skip
    465-    below = {"worktree": str(root), "pre": on, "on": on, "stacked": on}
    466-    changes = {"007-below": below}
    467-    if member:
    468-        changes[NAME] = {**entry, **ENTRY[member]}
    469-    gate = {"change": "009-tip", "commit": head, "attempt": 1, "verdict": "PASS", "exit": "0",
    470-            "prefix": 3, "file": "x"}  # fmt: skip
    471-    factory.train.write_train(root, {
    472-        "base": "main", "by": "person", "order": list(changes), "changes": changes, "moves": 0,
    473-        "gates": [gate], "ejections": [], "base_tip": on, "expected": "moved", "began": "x",
    474-    })  # fmt: skip
    475-
    476-
    477-def _folder(root: Path) -> Path:
    478-    return root / ".sdlc" / "work" / NAME

### Call 11

Command:
    sed -n 370,395p tests/test_modules.py; grep -n -i "hold" plugins/factory/README.md | head -40
Exit: 0
Output:
    246:  holds a change releases are reported once it is finished, never once it is proposed. The plugin
    292:  passes itself, and autopilot holds the change for you. A
    293:  step that fails on git's lock (another git process holding `index.lock`) is tried again after a
    299:  never clear until a done patch round names them (an `unbuilt` signal). The same holds
    327:  hold autopilot recorded in its `runs/autopilot.md`),
    373:  model: keep the change only if the score holds or rises.
    391:  and shows what moved and the undo, or, for a run it holds, how far behind the base it is. Only the
    401:  a path holding a newline, a list past 16 KB or no merge base runs `check`. With `[commands]
    403:  told the same, holding one agent slot (`step: remote-gate`) while it pushes and waits, and its exit decides the
    435:  remainder, no bisect, no leak) runs that remote first when it pays, holding one agent slot at the landing's
    490:  (a UI reviewer two). Agents hold per command by default: an agent's slot is taken by each Bash
    492:  it thinks (*Per-command slots*, below); only where that can't be relied on does the session hold its slot whole. The weights are the plugin's; no key sets one. A gate on its fixed weight holds
    494:  waits, and an agent left anywhere in the pool never holds a gate back from the rest of it. Agents together never hold more than the pool less a gate's weight plus one, so a
    496:  it) holds, always finds room. A full pool never fails a step: it waits its turn, printing
    498:  `waiting for an agent slot (4 of the 4 slots agents may hold in use; 4 of 10 in the pool)`), and
    501:  once it holds its slots. A step waits at most `SLOT_WAIT` (an hour): past it, a build round's gate
    508:  it runs it keeps a hold in the factory's shape, so the hand gate's hold counts on the board's
    532:  holds declare). Otherwise it waits on the same `SLOT_WAIT` clock, printing `NNN-slug: waiting
    536:  it, holds a slot for it), and the
    543:  agent's session is the exception: no step ahead that waits for cores holds anything back from it,

### Call 12

Command:
    sed -n 80,100p plugins/factory/README.md; grep -n "^def \|^from\|^import" tests/test_holding.py | head -50
Exit: 0
Output:
    558:def test_an_approving_hold_records_its_run_and_is_vouched(tmp_path, capsys, monkeypatch) -> None:
    587:def test_a_hold_from_before_asks_again(tmp_path, capsys) -> None:
    606:def test_named_symbols_reads_spans_and_never_a_path() -> None:
    629:import os
    638:def outer():
    647:def named_fn(x):
    681:def test_symbol_spans_cover_defs_assignments_and_sections() -> None:
    707:def test_a_heading_matches_a_section_or_a_whole_word() -> None:
    720:def test_a_hunk_is_read_at_its_old_lines() -> None:
    734:def _code_host(tmp_path: Path, sensitive: str = "", extra: dict[str, bytes] | None = None) -> Path:
    751:def _wait(
    783:def test_an_edits_wait_carries_its_overlap(tmp_path, capsys) -> None:
    796:def test_a_named_function_the_open_change_edits_is_touched(tmp_path, capsys) -> None:
    806:def test_a_rewrap_is_layout_only(tmp_path, capsys) -> None:
    815:def test_a_hold_is_offered_only_for_depends_on(tmp_path, capsys) -> None:
    836:def _touched(wait: dict) -> tuple[list[str], bool]:
    843:def test_the_diff_is_read_against_the_fork_in_its_old_lines(tmp_path, capsys) -> None:
    860:def test_a_users_diff_config_changes_no_hunk(tmp_path, capsys) -> None:
    868:def test_an_unread_path_holds_and_a_deleted_one_is_measured(tmp_path, capsys) -> None:
    882:def _measure(path: str = "src/run_state.py", **fields) -> dict:

### Call 13

Command:
    sed -n 1,95p tests/test_holding.py; sed -n 1090,1135p tests/test_holding.py
Exit: 0
Output:
            assert out["hold"] is None
            # 460 R8: a new wait that holds (an unread path) is named; one that doesn't is not.
            unread = {"change": "292-unread", "why": "edits x.py", "hold": True,
                      "overlap": [_measure("x.py", unread=True)]}  # fmt: skip
            other = {"change": "293-other", "why": "edits y.py", "hold": False,
                     "overlap": [_measure("y.py", named=["f"], touched=["f"])]}  # fmt: skip
            start = {**out, "waits_on": [unread, other], "hold": {"first": True}}
            why = factory.holding.release_state(tree, folder, start)["why"]
            assert why == ["a new wait the yes didn't weigh: 292-unread (edits x.py: x.py unread)"], why
        elif case in STARTS:
            [wait] = out["waits_on"]
            assert out["preview"].startswith(f"Waits on: {wait['change']} ("), out["preview"]
            if case == "new same-code wait":
                assert wait["overlap"][0]["touched"] == ["named_fn"], wait
        elif case == "released":
            assert state is None, state
        else:
            assert state is not None and state["starts"] is False, state
            assert RELEASE_CASES[case] in " | ".join(state["why"]), state["why"]
        if case == "still waiting":

### Call 14

Command:
    sed -n 441,460p tests/test_holding.py; sed -n 540,560p tests/test_holding.py; sed -n 1040,1090p tests/test_holding.py; sed -n 1135,1150p tests/test_holding.py
Exit: 0
Output:
            _write(root / "src" / "run_state.py", RUN_STATE)
            _git(root, "add", "-A")
            _git(root, "commit", "-qm", "code")
            intent = folder / "intent.md"
        if case == "still waiting":
            assert out["hold"] and out["hold"]["on"] == ["290"], out["hold"]


    def test_a_release_is_spent_once(tmp_path, capsys) -> None:
        """303 R6: `hold --release` refuses while the hold still waits, writing nothing; once it can
        start it adds `RELEASED:`, vouched, and a second release is refused; `start` after it reads a
        plain hold."""
        root, tree, folder, _ = _approved(tmp_path, capsys)
        files = _files(folder)
        code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", None, None, None, True)
        assert code == 1 and "still waits on 288" in out["refusals"], out
        assert _files(folder) == files, "a refused release writes nothing"
        _close(root, "288-open-one")
        code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", None, None, None, True)
        assert code == 0 and out["approves"] == "build" and out["released"], out

### Call 15

Command:
    cat templates/plan.md 2>/dev/null | head -40; ls templates
Exit: 0
Output:
    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    changelog.md
    checks.md
    direction.md
    findings.md
    inbox.md
    intent.md
    issue.md
    notes.md
    plan.md
    retro.md
    spec.md

### Call 16

Command:
    grep -n "def _git" -A15 tests/factory_helpers.py; grep -n "def write_train" -A12 plugins/factory/scripts/train.py
Exit: 0
Output:
    70-    names `factory.FACTORY_SCRIPT` by its path (`check_line()`), so a test asserting one of the
    71-    words absent from a prompt passes here only if it reads the prompt `unpathed()`. The path."""
    72-    slug = "-".join(sdlc.slugify(w) for w in words)
    73-    script = Path("/clone/.claude/worktrees", f"999-{slug}", "plugins/factory/scripts/factory.py")
    74-    monkeypatch.setattr(factory, "FACTORY_SCRIPT", script)
    75-    return script
    76-
    230:def write_train(root: Path, state: dict | None) -> None:
    231-    """Write the train's state, or remove it (None): the train is over, and its end is logged
    232-    (`_log_train()`) with the `began` of the state it removes."""
    233-    path = train_path(root)
    234-    if path is None:
    235-        return
    236-    if state is None:
    237-        try:
    238-            began = json.loads(path.read_text(encoding="utf-8")).get("began")
    239-        except (OSError, ValueError, AttributeError):
    240-            began = None
    241-        path.unlink(missing_ok=True)
    242-        if began:

### Call 17

Command:
    grep -n "^STILL_WAITS\|^def _listed" -A3 plugins/factory/scripts/factory.py; tail -30 tests/test_holding.py; grep -n "^import\|^from" tests/test_holding.py
Exit: 0
Output:
        fields = factory._run_fields(tree, 2, tree / ".sdlc" / "work" / "008-reopen-drafts", True)
        assert fields["fable"] == {"chosen": True, "round": 1, "roles": ["builder"]}
        assert fields["efforts_at"]["full"]["builder"] == "high"
        assert run == factory.run_digest(fields, None, [])
        assert run != _waits(capsys, tree)["hold"]["run"], "a run without Fable is another run"
        code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288", "build", run)
        assert code == 1 and "the run changed since it was shown" in out["refusals"][0], out
        assert _run(capsys, factory.cmd_fable, tree, "008")[0] == 0
        code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", "288", "build", run)
        assert code == 0 and out["approves"] == "build", out
        _close(root, "288-open-one")
        out = _waits(capsys, tree)
        assert out["released"]["starts"] is True and out["released"]["why"] == [], out["released"]
        assert out["models_at"]["full"]["builder"] == "fable"
    9:from __future__ import annotations
    11:from datetime import timedelta
    12:from pathlib import Path
    14:import pytest
    15:from factory_helpers import _git, _run, factory
    629:import os

### Call 18

Command:
    grep -n "^def test_a_release_is_spent_once" -A30 tests/test_holding.py | grep -n "^[0-9]*-def \|^[0-9]*-$" | head -5
Exit: 0
Output:
    21:1159-
    22:1160-
    23:1161-def test_a_stop_that_asks_spends_the_yes(tmp_path, capsys, monkeypatch) -> None:

### Call 19

Command:
    uv run --group dev pytest -q tests/test_holding.py -k "mid_rebase or no_branch_out" 2>&1 | tail -30
Exit: 0
Output:
            detached, no rebase under way); once the train ejects it, it reads as its worktree does."""
            root, tree, folder, _ = _approved(tmp_path, capsys, "290")
            other = root / ".claude" / "worktrees" / "290-open-two"
            _git(other, "checkout", "-q", "--detach")
            member = {"worktree": str(other), "landed": None, "ejected": None}
            state = {"base": "main", "order": ["290-open-two"], "changes": {"290-open-two": member}}
            factory.train.write_train(root, state)
            said = factory.holding.dep_states(root, "main", ["290"], folder.name)
    >       assert said == [("290", "waits", "290-open-two")], said
    E       AssertionError: [('290', 'unknown', None)]
    E       assert [('290', 'unknown', None)] == [('290', 'wai...90-open-two')]
    E
    E         At index 0 diff: ('290', 'unknown', None) != ('290', 'waits', '290-open-two')
    E         Use -v to get more diff

    tests/test_holding.py:1196: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_holding.py::test_a_dependency_mid_rebase_still_waits - Asse...
    FAILED tests/test_holding.py::test_a_train_member_with_no_branch_out_still_waits
    2 failed, 83 deselected in 1.02s

### Call 20

Command:
    sed -n 300,306p plugins/factory/scripts/holding.py && uv run --group dev pytest -q tests/test_holding.py -k "mid_rebase or no_branch_out" 2>&1 | tail -3
Exit: 0
Output:
                out.append((ident, "closed", name))
            elif name := next((n for n in landing if factory.names_change(n, ident)), None):
                out.append((ident, "waits", name))
            elif live :=[n for n, t in trees.items() if factory.names_change(n, ident)
                          and t["stage"] != "dropped"]:  # fmt: skip
                out.append((ident, "waits", live[0]))
            elif gone := [n for n in trees if factory.names_change(n, ident)]:
    ..                                                                       [100%]
    2 passed, 83 deselected in 0.65s

### Call 21

Command:
    uv run --group dev pytest -q tests/test_holding.py -k "mid_rebase or no_branch_out" 2>&1 | grep -E "^E  .*AssertionError|^FAILED|passed|failed"
Exit: 0
Output:
    E       AssertionError: [('288', 'unknown', None)]
    E       AssertionError: [('290', 'unknown', None)]
    FAILED tests/test_holding.py::test_a_dependency_mid_rebase_still_waits - Asse...
    FAILED tests/test_holding.py::test_a_train_member_with_no_branch_out_still_waits
    2 failed, 83 deselected in 0.52s

### Call 22

Command:
    uv run --group dev pytest -q tests/test_holding.py -k "mid_rebase or no_branch_out" 2>&1 | grep -E "^E  .*AssertionError|^FAILED|passed|failed"
Exit: 0
Output:
    E       AssertionError: [('290', 'unknown', None)]
    FAILED tests/test_holding.py::test_a_train_member_with_no_branch_out_still_waits
    1 failed, 1 passed, 83 deselected in 0.60s

### Call 23

Command:
    uv run --group dev pytest -q tests/test_holding.py -k "mid_rebase or no_branch_out" 2>&1 | tail -1
Exit: 0
Output:
    2 passed, 83 deselected in 0.67s

### Call 24

Command:
    uv run --group dev pytest -q -n 4 tests/test_train_lifecycle.py tests/test_modules.py tests/test_holding.py tests/test_stage_lifecycle.py 2>&1 | tail -5
Exit: 0
Output:
    ........................................................................ [ 56%]
    ........................................................................ [ 75%]
    ........................................................................ [ 93%]
    ........................                                                 [100%]
    384 passed in 26.12s

### Call 25

Command:
    git grep -n -i "mid-rebase\|dep_states\|names no open or closed" -- README.md docs plugins/factory/README.md plugins/factory/skills skills | head
Exit: 0
Output:
    docs/REFERENCE.md:1677:A change whose worktree is stopped mid-rebase (by `resolve`, or a landing) keeps its card, shipped
    plugins/factory/README.md:97:is mid-rebase (a train's `stack` or `resolve`), and one the train under way still holds, neither

### Call 26

Command:
    uv run --group dev ruff check plugins/factory/scripts/holding.py tests/test_holding.py tests/test_modules.py tests/test_train_lifecycle.py && uv run --group dev ruff format --check plugins/factory/scripts/holding.py tests/test_holding.py tests/test_modules.py tests/test_train_lifecycle.py && git status --short
Exit: 0
Output:
    All checks passed!
    4 files already formatted
     M plugins/factory/README.md
     M plugins/factory/scripts/holding.py
     M tests/test_holding.py
     M tests/test_modules.py
     M tests/test_train_lifecycle.py
    ?? .sdlc/work/599-hold-waits-through-a-landing/

### Call 27

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 599 2>&1 | tail -15
Exit: 0
Output:
    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/599-hold-waits-through-a-landing/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 28

Command:
    ls .sdlc/work/599-hold-waits-through-a-landing/build/ 2>/dev/null; git status --short
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/holding.py
     M tests/test_holding.py
     M tests/test_modules.py
     M tests/test_train_lifecycle.py
    ?? .sdlc/work/599-hold-waits-through-a-landing/

### Call 29

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 599 > /dev/null 2>&1; echo "exit $?"
Exit: 0
Output:
    exit 0

### Call 30

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 599
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/599-hold-waits-through-a-landing/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 31

Command:
    uv run --group dev pytest -q -n 4 tests/test_holding.py tests/test_train_lifecycle.py tests/test_modules.py tests/test_stage_lifecycle.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 18%]
    ........................................................................ [ 37%]
    ........................................................................ [ 56%]
    ........................................................................ [ 75%]
    ........................................................................ [ 93%]
    ........................                                                 [100%]
    384 passed in 26.19s

