# Evidence: reviews/round-3/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 54d5d05d-6924-4751-aa38-2f04422c15b2
Task: review

### Call 1

Command:
    ls .sdlc/work/305-evidence-leftovers .sdlc/work/305-evidence-leftovers/build .sdlc/work/305-evidence-leftovers/reviews/*; git log --oneline -6; git status --short
Exit: 0
Output:
    15c749d6 File 2026-12-07-32
    7deadbbe File 2026-12-07-31
    a85a773a File 2026-12-07-30
    9d94d805 Close 300-evidence-path-placeholder
     M .sdlc/setup.json
     M docs/REFERENCE.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M skills/ship/behaviour.md
     M templates/findings.md
     M tests/fixtures/board/changes/011-draft-preview/findings.md
     M tests/test_board_browser.py
     M tests/test_evidence_record.py
     M tests/test_findings.py
     M tests/test_hand_gate.py
     M tests/test_modules.py
    ?? .sdlc/work/305-evidence-leftovers/

### Call 2

Command:
    grep -n "_through_links\|def _placeholders\|def _linked_main" -r plugins/factory/scripts scripts tests; ls .sdlc/work/305-evidence-leftovers/runs; cat .sdlc/work/305-evidence-leftovers/build/round-3.md
Exit: 0
Output:
    reviewer-ui.sessions
    reviewer-ux.sessions
    step.md
    A path through the symlink now keeps its trailing `/`, so it is marked exactly like the direct path. The 10 test files that cover `_placeholders()` pass (1125 tests) and ruff is clean. I didn't run the full suite; the script's gate runs aft

    **KEPT, behaviour: trailing `/` dropped on a path through the symlink**
    - **Cause:** `PATH_TOKEN_RE` stops at a `*`, so in `ls <link>/repo/*.py` the matched path was `<link>/repo/`. Resolving it lost the `/`, which gave `<path-to-clone>*.py`.
    - **Fix:** `_through_links()` now keeps a trailing `/` when the matched text had one. The same change is in `factory.py` and in its copy in `scripts/factory_records.py`, and both docstrings say so.
    - **Test:** `test_a_main_checkout_through_a_symlink_is_marked` now checks `ls {}/*.py && ls {}/src/ && cd {}/ && cd {}` three ways:
      - The direct path must give `<path-to-clone>/*.py`, `<path-to-clone>/src/`, `<path-to-clone>/` and `<path-to-clone>`.
      - The linked path must give the same result in both copies.
      - Before the fix it failed with `ls <path-to-clone>*.py && ls <path-to-clone>/src && cd <path-to-clone> && cd <path-to-clone>`, as the reviewer found.

    `plan.md` now notes the kept `/`. Nothing was left in `notes.md`. No new decisions this round; the `[default]` on keeping `EXIT_RE` still stands.

    ## Evidence

    $ uv run --group dev pytest -q tests/test_hand_gate.py::test_a_main_checkout_through_a_symlink_is_marked
    $ uv run --group dev ruff check . && uv run --group dev ruff format --check .
    $ uv run --group dev pytest -q -n 6 tests/test_evidence_record.py tests/test_factory_gate.py tests/test_hand_gate.py tests/test_land.py tests/test_modules.py tests/test_sdlc.py tests/test_windows.py tests/test_prompts.py tests/test_factory_

### Call 3

Command:
    ls .sdlc/work/305-evidence-leftovers/checks.md 2>/dev/null; grep -n "def _in_tree\|def test_a_main_checkout_through" -A50 tests/test_hand_gate.py | head -90
Exit: 0
Output:
    314-
    315-
    316-def test_the_placeholders_are_the_factorys(repo, monkeypatch) -> None:
    317-    """R5: the main checkout, then the change's checkout, then home, then the temp directory and
    318-    the login name inside a marked path, from inside a worktree; then the scan's shapes, and the
    319-    terms in the main checkout's `.sdlc/terms.local` (nit 2026-11-18-72)."""
    320-    monkeypatch.setenv("HOME", str(repo.parent))
    321-    temp = repo.parent / "T"
    322-    temp.mkdir()
    323-    monkeypatch.setattr(tempfile, "tempdir", str(temp))
    324-    for name in ("LOGNAME", "USER", "LNAME", "USERNAME"):
    325-        monkeypatch.setenv(name, "drafter")
    326-    tree = repo / ".claude" / "worktrees" / "009-elsewhere"
    327-    _git(repo, "worktree", "add", "-q", "-b", "009-elsewhere", str(tree), "main")
    328-    outside = repo.parent / "cache" / "venv"
    329-    text = (
    330-        f"{repo}/x and {tree}/y and {outside} and {tree.resolve().as_posix()}/z\n"
    331-        f"{repo.resolve()}/w\n"
    332-        f"{temp}/pytest-of-drafter/x, as drafter said, not /var{temp}/q or {temp}foo\n"
    333-        "a fixture's work/"

### Call 4

Command:
    grep -n "_placeholders\|def evidence_problems\|def _home_cd\|def _stayed\|def session_calls\|def _cited\|def evidence_record" -r plugins/factory/scripts/evidence.py; grep -n "_placeholders(" plugins/factory/scripts/factory.py; sed -n 600,760p plugins/factory/scripts/evidence.py; cat .sdlc/work/305-evidence-leftovers/reviews/round-2/behaviour.md
Exit: 0
Output:
    ## Notes

    Both changes kept from round 1 are made, so I don't raise either again:
    - **`cd` to the main checkout:** in a real worktree, both shapes (`cd <main> && pytest -q`, and `cd <main>` followed by `pytest -q`) are now refused.
    - **Symlinked path:** with the resolved root that `repo_root()` gives from a linked directory, `<link>/repo/x` and a linked worktree path are now marked, and both copies agree. The trailing-slash case above is a new gap in that rework.

    The rest of the end-to-end path behaved as the Approach says:
    - A `cd` into the session's own checkout passes in both the main checkout and a worktree, including through the link.
    - A `cd` into another directory is still refused.
    - A red run is still reported as red.
    - `findings_entries()` reads a `$ ` line with no `exit:` line and reports no problem.

    The intent names no command to run, and `factory.py agent` would start a paid model session. So my scratch script called the record writer, `evidence_problems()`, both placeholder functions and `findings_entries()` directly, on a scratch re

    The change has no `checks.md`, so there is nothing to predict. The whole suite's result is this round's gate record, `build/round-2.gate.md`, which passed. I did not run it again. Decision D1 (keep `EXIT_RE`) is already on the ledger as a d

    ## Evidence

    $ PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.TRSZDoYsSu/e2e.py "$PWD" <tmp>/tmp.TRSZDoYsSu
    $ uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py -k "cd_into or cd_elsewhere or through_a_symlink"

### Call 5

Command:
    grep -n "symlink\|def _in_tree\|def _record\|def _reply\|def _problems\|def _call\|^def _" -r tests/test_evidence_record.py | head -60; mktemp -d
Exit: 0
Output:
    tests/test_evidence_record.py:59:def _stream(*calls: tuple[str, object, object]) -> str:
    tests/test_evidence_record.py:148:def _session(monkeypatch, reply: str, stdout: str | None) -> list[list[str]]:
    tests/test_evidence_record.py:166:def _rows(root: Path) -> list[dict]:
    tests/test_evidence_record.py:493:def _call(command: str, exit: int | None, output: str = "", why: str | None = None) -> dict:
    tests/test_evidence_record.py:497:def _judged(tmp_path, rel: str, reply: str, *runs: list[dict], role: str = "builder"):
    tests/test_evidence_record.py:704:def _parted(tmp_path, cited: str, calls: list[dict], role: str = "builder") -> list[str]:
    tests/test_evidence_record.py:1025:def _in_tree(tmp_path, cited: str, calls: list[dict]) -> list[str]:
    <tmp>/tmp.cnofIMlJgt

### Call 6

Command:
    S=<tmp>/tmp.cnofIMlJgt
    cat > $S/e2e.py <<'EOF'
    import sys
    from pathlib import Path

    repo, scratch = Path(sys.argv[1]), Path(sys.argv[2]).resolve()
    sys.path.insert(0, str(repo / "tests"))
    import test_evidence_record as t

    work = scratch / "work"
    work.mkdir()
    link = scratch / "link"
    link.symlink_to(work, target_is_directory=True)
    main, linked = work / "repo", link / "repo"
    tree = f".claude/worktrees/{t.NAME}"


    def judge(label, cited, *calls):
        got = t._in_tree(work, cited, [t._call(c, e) for c, e in calls])
        print(label, "->", [p.split(": ", 1)[1] for p in got] or "accepted")


    judge("glob, linked run", "ls <path-to-clone>/*.py", (f"ls {linked}/*.py", 0))
    judge("dir slash, linked run", "ls <path-to-clone>/src/", (f"ls {linked}/src/", 0))
    judge("linked worktree file", f"ls <path-to-clone>/{tree}/a", (f"ls {linked}/{tree}/a", 0))
    judge("cd own tree, spelled", f"cd <path-to-clone>/{tree} && pytest -q", ("pytest -q", 0))
    judge("cd own tree, linked", f"cd {linked}/{tree} && pytest -q", ("pytest -q", 0))
    judge("cd main (refuse)", "cd <path-to-clone>/other && pytest -q", ("pytest -q", 0))
    judge("red run (refuse)", f"cd <path-to-clone>/{tree} && pytest -q", ("pytest -q", 1))

    # a file in the checkout that is itself a symlink out of it, as a venv's python is
    (scratch / "outside").write_text("x", encoding="utf-8")
    (main / "venv-python").symlink_to(scratch / "outside")
    judge("outward link, direct run", "<path-to-clone>/venv-python -V", (f"{main}/venv-python -V", 0))
    judge("outward link, linked run", "<path-to-clone>/venv-python -V", (f"{linked}/venv-python -V", 0))
    EOF
    cd <path-to-clone>/.claude/worktrees/305-evidence-leftovers && PYTHONDONTWRITEBYTECODE=1 uv run --group dev python $S/e2e.py "$PWD" $S
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    glob, linked run -> accepted
    dir slash, linked run -> accepted
    linked worktree file -> accepted
    cd own tree, spelled -> accepted
    cd own tree, linked -> accepted
    cd main (refuse) -> ['`cd <path-to-clone>/other && pytest -q`: the session never ran it']
    red run (refuse) -> ['`cd <path-to-clone>/.claude/worktrees/008-reopen-drafts && pytest -q`: its last run exited 1']
    outward link, direct run -> accepted
    outward link, linked run -> ['`<path-to-clone>/venv-python -V`: the session never ran it']

### Call 7

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_hand_gate.py::test_a_main_checkout_through_a_symlink_is_marked
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 21.30s

### Call 8

Command:
    mkdir <tmp>/tmp.cnofIMlJgt/run2
Exit: 0
Output:
    (Bash completed with no output)

### Call 9

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.cnofIMlJgt/e2e.py "$PWD" <tmp>/tmp.cnofIMlJgt/run2
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    glob, linked run -> accepted
    dir slash, linked run -> accepted
    linked worktree file -> accepted
    cd own tree, spelled -> accepted
    cd own tree, linked -> accepted
    cd main (refuse) -> ['`cd <path-to-clone>/other && pytest -q`: the session never ran it']
    red run (refuse) -> ['`cd <path-to-clone>/.claude/worktrees/008-reopen-drafts && pytest -q`: its last run exited 1']
    outward link, direct run -> accepted
    outward link, linked run -> ['`<path-to-clone>/venv-python -V`: the session never ran it']

## Run 2

Session: b9ace12c-9e63-4fb9-9e23-b92e5d592366
Task: mend

### Call 1

Command:
    ls .sdlc/work/305-evidence-leftovers .sdlc/work/305-evidence-leftovers/reviews/* .sdlc/work/305-evidence-leftovers/build && git status --short && git log --oneline -5
Exit: 0
Output:
     M docs/REFERENCE.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M scripts/factory_records.py
     M scripts/sdlc.py
     M skills/ship/behaviour.md
     M templates/findings.md
     M tests/fixtures/board/changes/011-draft-preview/findings.md
     M tests/test_board_browser.py
     M tests/test_evidence_record.py
     M tests/test_findings.py
     M tests/test_hand_gate.py
     M tests/test_modules.py
    ?? .sdlc/work/305-evidence-leftovers/
    6b28d3ba Close 301-missing-verdict-mends
    c029e2f6 A reply with no verdict or decision line first is mended, not left to a rerun
    15c749d6 File 2026-12-07-32
    7deadbbe File 2026-12-07-31
    a85a773a File 2026-12-07-30

### Call 2

Command:
    ls -d "${TMPDIR%/}"/tmp.cnofIMlJgt /tmp/tmp.cnofIMlJgt /private/tmp/claude*/tmp.cnofIMlJgt 2>/dev/null; echo "TMPDIR=$TMPDIR"; grep -n "_through_links" -r plugins/factory/scripts scripts
Exit: 0
Output:
    (eval):1: no matches found: /private/tmp/claude*/tmp.cnofIMlJgt
    TMPDIR=<tmp>/
    plugins/factory/scripts/factory.py:4344:    that resolves under it, through a symlink, is marked too (`_through_links()`, 305)."""
    plugins/factory/scripts/factory.py:4347:    text = _through_links(_marked(text, main, CLONE_MARK), main)
    plugins/factory/scripts/factory.py:4367:# An absolute path in a text, not one a mark already begins: what `_through_links()` resolves.
    plugins/factory/scripts/factory.py:4371:def _through_links(text: str, main: Path) -> str:
    scripts/factory_records.py:1378:    absolute path that resolves under it, through a symlink, is marked too (`_through_links()`,
    scripts/factory_records.py:1381:    text = _through_links(_marked(text, main, CLONE_MARK), main)
    scripts/factory_records.py:1405:# An absolute path in a text, not one a mark already begins: what `_through_links()` resolves.
    scripts/factory_records.py:1410:def _through_links(text: str, main: Path) -> str:

### Call 3

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_hand_gate.py::test_a_main_checkout_through_a_symlink_is_marked
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 1.38s

### Call 4

Command:
    find "${TMPDIR%/}" /tmp/ /private/tmp -maxdepth 3 -name e2e.py -path '*tmp.cnofIMlJgt*' 2>/dev/null; grep -n "def _in_tree" -A30 tests/test_evidence_record.py tests/test_hand_gate.py
Exit: 0
Output:
    tests/test_evidence_record.py-1036-    path.write_text(f"Done.\n\n## Evidence\n\n$ {cited}\n", encoding="utf-8")
    tests/test_evidence_record.py-1037-    record = factory.evidence.evidence_record(folder, path)
    tests/test_evidence_record.py-1038-    if record.exists():
    tests/test_evidence_record.py-1039-        record.unlink()
    tests/test_evidence_record.py-1040-    factory.evidence.write_evidence_record(tree, folder, path, "s-1", "build", calls)
    tests/test_evidence_record.py-1041-    return factory.evidence.evidence_problems(tree, folder, path, "builder")
    tests/test_evidence_record.py-1042-
    tests/test_evidence_record.py-1043-
    tests/test_evidence_record.py-1044-def test_a_cd_into_the_worktree_the_session_ran_in_is_satisfied(tmp_path) -> None:
    tests/test_evidence_record.py-1045-    """305: in a change's own worktree, a `cd` into it, spelled out, raw or as the bare
    tests/test_evidence_record.py-1046-    `<path-to-clone>` (300's one-way rule), is satisfied; one into another change's worktree
    tests/test_evidence_record.py-1047-    still has to have run."""
    tests/test_evidence_record.py-1048-    tree = tmp_path / "repo" / ".claude" / "worktrees" / NAME
    tests/test_evidence_record.py-1049-    for dir in (f"<path-to-clone>/.claude/worktrees/{NAME}", "<path-to-clone>", tree):
    tests/test_evidence_record.py-1050-        cited = f"cd {dir} && {PYTEST}"
    tests/test_evidence_record.py-1051-        assert _in_tree(tmp_path, cited, [_call(PYTEST, 0)]) == [], cited
    tests/test_evidence_record.py-1052-    theirs = f"cd <path-to-clone>/.claude/worktrees/999-other && {PYTEST}"
    tests/test_evidence_record.py-1053-    found = _in_tree(tmp_path, theirs, [_call(PYTEST, 0)])
    tests/test_evidence_record.py-1054-    assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found
    tests/test_evidence_record.py-1055-    home = f"cd <path-to-clone>/.claude/worktrees/{NAME} && {PYTEST}"

### Call 5

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python "${TMPDIR%/}"/tmp.cnofIMlJgt/e2e.py "$PWD" "$(mktemp -d)"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    glob, linked run -> accepted
    dir slash, linked run -> accepted
    linked worktree file -> accepted
    cd own tree, spelled -> accepted
    cd own tree, linked -> accepted
    cd main (refuse) -> ['`cd <path-to-clone>/other && pytest -q`: the session never ran it']
    red run (refuse) -> ['`cd <path-to-clone>/.claude/worktrees/008-reopen-drafts && pytest -q`: its last run exited 1']
    outward link, direct run -> accepted
    outward link, linked run -> ['`<path-to-clone>/venv-python -V`: the session never ran it']

