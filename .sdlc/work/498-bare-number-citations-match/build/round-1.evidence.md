# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 39a4f034-7c08-45b8-990c-ad22a4c9d427
Task: build

### Call 1

Command:
    ls .sdlc/work/498-bare-number-citations-match && cat .sdlc/work/498-bare-number-citations-match/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    It adds nothing: it removes a mismatch, by reading the reply through the same two steps, in the
    same order, that the record is written through. No new rule, field or refusal.

    ## Approach

    In `evidence_problems()`, read the reply as the record is written:
    `cited_commands(factory._placeholders(factory._own_folder(text, folder.name), root))`, so the
    judge and the writer apply `_own_folder()` and `_placeholders()` in one order. Check the module's
    other places that read a reply's text against the record (the printed-output and `_cloned()`
    matches) and give each the same order where it compares a citation with a recorded call. Update
    the module docstring's *Paths (300)* paragraph to say a reply is read through `_own_folder()`
    then `_placeholders()`, as the record was written. Add a test beside the evidence judge's
    existing citation tests: a record holding `ls .sdlc/work/NNN-slug/build` and a reply citing
    `ls .sdlc/work/NNN/build` gives no problem; a reply citing another change's bare number, or a
    command not in the record, still does.
    ?? .sdlc/work/498-bare-number-citations-match/
    292b1bfd File 2026-12-20-37
    e0c937c7 Close 493-escapes-by-approval
    53a473c8 Split the escape rate and rework links by how each change was approved and by plugin version

### Call 2

Command:
    git log --all --oneline | grep -i "bare-number\|498" | head; grep -rn "498\|bare number" .sdlc/work/inbox.md | head
Exit: 0
Output:
    924988ad File 2026-11-21-2
    .sdlc/work/inbox.md:172:Left undone by 490-never-ran-stops-split-and-cut, carried forward when it landed: The judge reads a reply through `_placeholders()` alone, while the evidence record is written through `_own_folder()` then `_placehold

### Call 3

Command:
    grep -n "_own_folder\|_placeholders\|_cloned\|_defused\|Paths (300)" plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py | head -60
Exit: 0
Output:
    plugins/factory/scripts/factory.py:6167:    the repo's scan refuses, its local terms included, is its placeholder (`_defused()`). Git
    plugins/factory/scripts/factory.py:6180:    return _defused(text, root)
    plugins/factory/scripts/factory.py:6265:def _defused(text: str, root: Path | None = None) -> str:
    plugins/factory/scripts/factory.py:6328:    `_own_folder()` and `_defused()`, and a reply with an evidence record through
    plugins/factory/scripts/factory.py:6339:        new = _defused(_own_folder(text, folder.name), root)
    plugins/factory/scripts/factory.py:6358:def _own_folder(text: str, name: str) -> str:
    plugins/factory/scripts/factory.py:8360:    output = _placeholders(output, root)
    plugins/factory/scripts/factory.py:8362:    python = _placeholders(python_found(child_env()), root)
    plugins/factory/scripts/factory.py:8431:    this machine's (`_placeholders()`): the record is committed with the change. git's answers
    plugins/factory/scripts/factory.py:11470:    quoting it is filed through `_placeholders()`)."""
    plugins/factory/scripts/factory.py:11903:    or can't be read. The reply was filed through `_placeholders()`, and, given `root`, each
    plugins/factory/scripts/factory.py:11934:    through `_own_folder()` and `_placeholders()`, each credential shape and each match of the
    plugins/factory/scripts/factory.py:11940:        return _placeholders(_own_folder(redacted, folder.name), root)
    plugins/factory/scripts/factory.py:12521:    # this machine's paths, only the marks (`_placeholders()`), cites its own change's folder by
    plugins/factory/scripts/factory.py:12522:    # its full name (`_own_folder()`), and holds no shape the repo's scan refuses (`_defused()`),
    plugins/factory/scripts/factory.py:12524:    reply = _host_redacted(_placeholders(_own_folder(reply, folder.name), root), root)
    plugins/factory/scripts/factory.py:12715:    reply = _host_redacted(_placeholders(reply, main), main)
    plugins/factory/scripts/factory.py:13279:        output = _placeholders(str(check.get("output") or ""), root).rstrip().splitlines()
    plugins/factory/scripts/factory.py:13281:    lines += [f"- problem: {_placeholders(str(w), root)}\n" for w in found.get("problems") or []]
    plugins/factory/scripts/factory.py:14367:    reply = _host_redacted(_placeholders(reply, main), main)

### Call 4

Command:
    sed -n 30,60p plugins/factory/scripts/evidence.py && sed -n 1380,1440p plugins/factory/scripts/evidence.py && sed -n 6320,6400p plugins/factory/scripts/factory.py
Exit: 0
Output:
    SLOT_GRACE = 0.25
    SLOT_GRACE_POLL = 0.01


    # A checkout's git common dir, by the checkout resolved: it can't change while a process runs, so
    # it is asked once a process (385 R7). A failed read is never kept: `git init` can still make it a
    # repo.
    _COMMON_DIRS: dict[Path, Path] = {}


    def _slot_dir(root: Path) -> Path | None:
        """`root`'s git common dir, where the slot locks, the queue and the ledgers live; None outside
        git. Kept in `_COMMON_DIRS` once read."""
        key = root.resolve()
        if key in _COMMON_DIRS:
            return _COMMON_DIRS[key]
        common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
        if not common:
            return None
        _COMMON_DIRS[key] = Path(common)

### Call 5

Command:
    sed -n 1440,1560p plugins/factory/scripts/evidence.py; grep -n "def _copied" -A40 plugins/factory/scripts/evidence.py | head -60
Exit: 0
Output:
    1330-    """Each citation of the reply at `reply` that `_judged()` refused as never ran (490 R1, R5),
    1331-    as `{"cited", "shape", "named"}`: the citation and the calls its refusal names, as the refusal
    1332-    quotes them, and its shape (`_never_ran_shape()`). None for a file read cited (`read-cited`)
    1333-    or a copied reply's refusal (`copied`), whose refusals say other words."""
    1334-    return [item["never_ran"] for item in _judged(root, folder, reply, role) if item["never_ran"]]
    1335-
    1336-
    1337-# A never-ran citation's shapes (490 R6), the first that holds: `factory.py`'s
    1338-# `NEVER_RAN_SHAPES`, in its order, pinned by `tests/test_evidence_record.py`.
    1339-SHAPE_INSIDE = "inside"
    1340-SHAPE_PIPE = "pipe"
    1341-SHAPE_CHAIN = "chain"
    1342-SHAPE_CD = "cd"
    1343-SHAPE_ALIKE = "alike"
    1344-SHAPE_UNSEEN = "unseen"
    1345-
    1346-
    1347-def _ran_as_cited(calls: list[dict], text: str, own: str, name: str) -> bool:
    1348-    """Whether `calls` ran `text` (`_ran_in()`), or it with each `2>&1`, which only merges its
    1349-    output, left out (490 R6)."""

### Call 6

Command:
    grep -n "citations_digest\|cited_commands(" plugins/factory/scripts/*.py scripts/*.py | head -30
Exit: 0
Output:
    plugins/factory/scripts/evidence.py:5:cited as `$ <command>`, exactly as it ran it (`cited_commands()`). The agent never copies an exit
    plugins/factory/scripts/evidence.py:71:digest (`citations_digest()`) on the new run's header line, `Replaced: <digest>` after `Task:`,
    plugins/factory/scripts/evidence.py:305:    `replaced` is the digest of the reply this run wrote over (`citations_digest()`, 337 R6)."""
    plugins/factory/scripts/evidence.py:486:def citations_digest(cited: list[str]) -> str:
    plugins/factory/scripts/evidence.py:832:def cited_commands(text: str) -> list[str] | None:
    plugins/factory/scripts/evidence.py:1312:    citations (`citations_digest()`), and no call of a run of that run's session ran any of them.
    plugins/factory/scripts/evidence.py:1315:    if not cited or not runs or runs[-1]["replaced"] != citations_digest(cited):
    plugins/factory/scripts/evidence.py:1417:    cited = cited_commands(factory._placeholders(text, root))
    plugins/factory/scripts/factory.py:11901:    """The digest of the citations of the reply at `target` (`evidence.citations_digest()`),
    plugins/factory/scripts/factory.py:11907:        cited = evidence.cited_commands(target.read_text(encoding="utf-8"))
    plugins/factory/scripts/factory.py:11913:    return evidence.citations_digest([evidence._redacted(c, shapes) for c in cited])

### Call 7

Command:
    sed -n 11895,11945p plugins/factory/scripts/factory.py
Exit: 0
Output:
        } or {"other"}
        return [c for c in MEND_CAUSE_NAMES if c in found]


    def never_ran_line(root: Path, folder: Path, mend: str, target: Path, finding: dict) -> str:
        """One line of the never-ran record (490 R1, R3) for `finding`, a citation of the reply at
        `target` its mend `mend` (its `runs/mended` line) answers (`evidence.never_ran_findings()`):
        JSON on one line, the citation and each call named as the evidence record writes them,
        through `_own_folder()` and `_placeholders()`, each credential shape and each match of the
        base branch's `[evidence] redact` as `<redacted>`. Pure but for the base branch's config."""
        shapes = evidence_redact(root)

        def recorded(text: str) -> str:
            redacted = evidence._redacted(text, shapes)
            return _placeholders(_own_folder(redacted, folder.name), root)

        row = {
            "mend": mend,
            "reply": target.relative_to(folder).as_posix(),
            "cited": recorded(finding["cited"]),

### Call 8

Command:
    ls tests | grep -i evid; grep -n "path-to-clone\|_cloned\|def _record\|def _judge\|^def _" tests/test_evidence_record.py | head -60
Exit: 0
Output:
    1620:def _streamed(tmp_path, reply: str, *streams: str, role: str = "builder") -> tuple[list, Path]:
    1718:def _hooked(tmp_path, *cited: str, role: str = "builder") -> list[str]:
    1805:def _tree_runs(tmp_path, cited: str, *runs: list[dict]) -> list[str]:
    1829:    home = f"cd <path-to-clone> && {PYTEST}"
    1830:    spelled = f"cd <path-to-clone>/.claude/worktrees/{NAME} && {PYTEST}"
    1875:    cited = f"cd <path-to-clone> && {SCRATCH}"
    1880:    spelled = f"cd <path-to-clone>/.claude/worktrees/{NAME} && {SCRATCH}"
    1884:    negated = f"! cd <path-to-clone> && {SCRATCH}"
    1897:    part = f"cd <path-to-clone> && {SCRATCH_TAIL}"
    1902:    found = _parted(tmp_path, f"cd <path-to-clone> && {SCRATCH}", away)
    1905:    found = _parted(tmp_path, f"cd <path-to-clone> && {PYTEST}", after, "behaviour")
    1922:READ = f"cd <path-to-clone>/.sdlc/work/{NAME} && cat intent.md; ls spec.md"
    1925:def _replied(
    1953:    cited = [f"cd <path-to-clone> && {PYTEST}", "uv run python3 .sdlc/round-tests.py"]
    1997:        ([f"cd <path-to-clone> && {PYTEST}", cited[1]], PYTEST),
    2034:    home = f"cd <path-to-clone> && {PYTEST}"
    2035:    for into in (f"{tree}/.sdlc/work/{NAME}", f"<path-to-clone>/.claude/worktrees/{NAME}/plugins",
    2049:    found = _tree_runs(tmp_path, "cd <path-to-clone> && cat intent.md", [_call(moving, 1)])
    2063:    home = f"cd <path-to-clone> && {PYTEST}"
    2078:    tree = f"<path-to-clone>/.claude/worktrees/{NAME}"

### Call 9

Command:
    grep -n "^NAME\|^PYTEST" tests/test_evidence_record.py; sed -n 655,700p tests/test_evidence_record.py; sed -n 1040,1070p tests/test_evidence_record.py; sed -n 1280,1320p tests/test_evidence_record.py
Exit: 0
Output:
        by_main = _call(script.format(root), 0)
        for cited in (script.format("<path-to-clone>"), script.format(root)):
            assert _parted(tmp_path, cited, [by_main]) == [], cited
        red = _parted(tmp_path, script.format("<path-to-clone>"), [{**by_tree, "exit": 1}])
        assert red == [
            f"build/round-1.md: `{script.format('<path-to-clone>')}`: its last run exited 1"
        ], "judged on that run"
        chained = _call(f"cd {tree} && uv run --group dev pytest -q tests/test_a.py", 0)
        cited = "cd <path-to-clone> && uv run --group dev pytest -q tests/test_a.py"
        assert _parted(tmp_path, cited, [chained]) == []
        listed = _call(f"ls {tree}/build && ls", 0)
        assert _parted(tmp_path, "ls <path-to-clone>/build", [listed]) == []
        for elsewhere in (Path("/opt/elsewhere"), Path.home() / "elsewhere", root.parent / "other"):
            found = _parted(tmp_path, script.format("<path-to-clone>"),
                            [_call(script.format(elsewhere), 0)], "behaviour")  # fmt: skip
            assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], elsewhere


    def test_a_worktree_citation_borrows_no_other_checkouts_run(tmp_path) -> None:
        """300, round 1: the match is one way. A citation that spells out a worktree's path matches

### Call 10

Command:
    grep -n "^NAME\|NAME =" tests/test_evidence_record.py tests/conftest.py 2>/dev/null | head; grep -n "^from\|^import\|NAME" tests/test_evidence_record.py | head -20
Exit: 0
Output:
    9:from __future__ import annotations
    11:import json
    12:import re
    13:from pathlib import Path
    15:import pytest
    16:from factory_helpers import NAME, _build_report, _change, _git, _run, factory, sdlc
    17:from test_prompts import Case, _reviewed
    18:from test_prompts import factory as prompted
    236:    folder = root / ".sdlc" / "work" / NAME
    241:    assert out["evidence"] == {"record": f".sdlc/work/{NAME}/build/round-1.evidence.md",
    265:    folder = Path("w") / NAME
    420:    folder = root / ".sdlc" / "work" / NAME
    432:    assert f"<path-to-clone>/.sdlc/work/{NAME} <home>/x" in text
    439:    folder = root / ".sdlc" / "work" / NAME
    464:    folder = root / ".sdlc" / "work" / NAME
    510:    folder = root / ".sdlc" / "work" / NAME
    532:    folder = root / ".sdlc" / "work" / NAME
    558:    folder = root / ".sdlc" / "work" / NAME
    580:    folder = root / ".sdlc" / "work" / NAME
    613:    folder = tmp_path / NAME

### Call 11

Command:
    grep -n "^NAME" tests/factory_helpers.py; sed -n 1320,1346p tests/test_evidence_record.py
Exit: 0
Output:
        tree, other = (root / ".claude" / "worktrees" / name for name in (NAME, "999-other"))
        script = "uv run --quiet --script {}/scripts/sdlc.py config"
        spelled = script.format(f"<path-to-clone>/.claude/worktrees/{NAME}")
        red, green = _call(script.format(tree), 1), _call(script.format(root), 0)
        for cited in (spelled, script.format(tree)):
            assert _parted(tmp_path, cited, [red, green]) == [
                f"build/round-1.md: `{spelled}`: its last run exited 1"
            ], cited
        check = "cd {} && ./check.sh"
        gate = check.format(f"<path-to-clone>/.claude/worktrees/{NAME}")
        runs = [_call(check.format(tree), 1), _call(check.format(root), 0)]
        assert _parted(tmp_path, gate, runs) == [f"build/round-1.md: `{gate}`: its last run exited 1"]
        assert _parted(tmp_path, "./check.sh", runs) == [], "a part's own run, as before"
        for cited in (spelled, script.format("<path-to-clone>")):
            found = _parted(tmp_path, cited, [_call(script.format(other), 0)], "behaviour")
            assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], cited
        found = _parted(tmp_path, spelled, [green], "behaviour")
        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], "main's isn't its"
        theirs = script.format("<path-to-clone>/.claude/worktrees/999-other")
        assert _parted(tmp_path, theirs, [_call(script.format(other), 0)]) == [], "as it ran"

### Call 12

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_a_bare_number_citation_of_its_own_folder_matches_its_run 2>&1 | tail -15
Exit: 0
Output:
            for ran, cited in ((f"ls .sdlc/work/{NAME}/build", f"ls .sdlc/work/{number}/build"),
                               (f"ls .sdlc/work/{NAME}/build", f"ls .sdlc/work/{NAME}/build"),
                               (f"ls .sdlc/work/{number}", f"ls .sdlc/work/{number}"),
                               (f"ls -d .sdlc/work/{number}*", f"ls -d .sdlc/work/{number}*")):  # fmt: skip
    >           assert _parted(tmp_path, cited, [_call(ran, 0)]) == [], cited
    E           AssertionError: ls .sdlc/work/<008>/build
    E           assert ['build/round...rafts/build`'] == []
    E
    E             Left contains one more item: 'build/round-1.md: `ls .sdlc/work/<008>/build`: the session never ran it; it ran `ls .sdlc/work/008-reopen-drafts/build`'
    E             Use -v to get more diff

    tests/test_evidence_record.py:1358: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_bare_number_citation_of_its_own_folder_matches_its_run
    1 failed in 1.16s

### Call 13

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_a_bare_number_citation_of_its_own_folder_matches_its_run 2>&1 | tail -15
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.37s

### Call 14

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_a_bare_number_citation_of_its_own_folder_matches_its_run 2>&1 | grep -E "AssertionError|passed|failed"
Exit: 0
Output:
    E           AssertionError: ls .sdlc/work/<008>/build
    tests/test_evidence_record.py:1358: AssertionError
    1 failed in 0.22s

### Call 15

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_a_bare_number_citation_of_its_own_folder_matches_its_run
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.37s

### Call 16

Command:
    sed -n 12700,12720p plugins/factory/scripts/factory.py; sed -n 14355,14370p plugins/factory/scripts/factory.py; grep -n "replaced_digest(" plugins/factory/scripts/*.py
Exit: 0
Output:
        return emit(out)

            record_cost(folder, session, role, model, figures, started, _utc_now(), tagged,
                        effort=effort, model_from=model_from)  # fmt: skip
        out = {"seed": seed, "task": "spec", "role": role, "model": model, "session": session,
               "to": (folder / SPEC_DRAFT).relative_to(main).as_posix(), "exit": code}  # fmt: skip
        # The notes the prompt named, if any (486 R5): never on a recheck.
        sent = (folder / SEED_NOTES).is_file() and (bool(revise) or not recheck)
        out["notes"] = (folder / SEED_NOTES).relative_to(main).as_posix() if sent else None
        if note:
            out["note"] = note
        if problem:
            return emit({**out, "problem": problem}, 1)
        reply = next((r for r in reversed(replies) if holds(role, r)), replies[-1])
        reply = _host_redacted(_placeholders(reply, main), main)
        return emit({**out, **_file_draft(main, folder, reply)})


    plugins/factory/scripts/factory.py:11900:def replaced_digest(target: Path, root: Path | None = None) -> str | None:
    plugins/factory/scripts/factory.py:12292:    replaced = replaced_digest(target, root) if mending else None

### Call 17

Command:
    git grep -n "read through \`_placeholders()\`" -- docs README.md plugins AGENTS.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 18

Command:
    ! git grep -n "read through \`_placeholders()\`" -- docs README.md plugins AGENTS.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 19

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py tests/test_evidence.py tests/test_nothing_local.py -n 4
Exit: 1
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 53%]
    ............................................................F.           [100%]
    =================================== FAILURES ===================================
    ____________________ test_nothing_in_the_repo_is_forbidden _____________________
    [gw0] darwin -- Python 3.12.10 <path-to-clone>/.claude/worktrees/498-bare-number-citations-match/.venv/bin/python

        def test_nothing_in_the_repo_is_forbidden() -> None:
    >       assert forbidden(ROOT, main_checkout() / LOCAL) == []
    E       assert ['tests/test_...ber}/spec"):'] == []
    E
    E         Left contains one more item: 'tests/test_evidence_record.py:1360: for cited in ("ls .sdlc/work/<999>/build", f"ls .sdlc/work/{number}/spec"):'
    E         Use -v to get more diff

    tests/test_nothing_local.py:112: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_nothing_local.py::test_nothing_in_the_repo_is_forbidden - a...
    1 failed, 133 passed in 7.99s

### Call 20

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 21

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py tests/test_evidence.py tests/test_nothing_local.py -n 4
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 53%]
    ..............................................................           [100%]
    134 passed in 8.00s

### Call 22

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 23

Command:
    git status --short
Exit: 0
Output:
     M plugins/factory/scripts/evidence.py
     M tests/test_evidence_record.py
    ?? .sdlc/work/498-bare-number-citations-match/

