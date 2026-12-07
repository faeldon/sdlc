# Evidence: build/round-4.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6a2225f2-8c53-4790-b8f0-1b47fe560641
Task: rework

### Call 1

Command:
    grep -n "def accept_build" -A40 plugins/factory/scripts/factory.py | head -60; grep -n "def _accept_state" -A30 plugins/factory/scripts/landing.py; grep -n "def _commit_failed" -A15 plugins/factory/scripts/landing.py
Exit: 0
Output:
    1355-    if meta.get("stage") != "build":
    1356-        why = f"{folder.name} is at stage: {meta.get('stage')}: precheck runs only at stage: build"
    1357-    elif factory.read_decision(folder)[0] is None:
    1358-        why = f"{folder.name} has no decision the script reads yet"
    1791:def _commit_failed(root: Path, folder: Path) -> bool:
    1792-    """Whether a landing stopped after `sdlc.py ship` and before its commit: `HEAD`'s message has
    1793-    no `Sdlc-Landed:` line and `HEAD`'s `intent.md` isn't shipped. One a person shipped and
    1794-    committed by hand says `stage: shipped` in `HEAD`, and is never committed again."""
    1795-    if f"\n{factory.LANDED}: " in "\n" + (factory._git(root, "log", "-1", "--format=%B") or ""):
    1796-        return False
    1797-    rel = (folder / "intent.md").relative_to(root).as_posix()
    1798-    return (
    1799-        factory.frontmatter(factory._git(root, "show", f"HEAD:{rel}") or "").get("stage")
    1800-        != "shipped"
    1801-    )
    1802-
    1803-
    1804-def _status_entries(root: Path) -> list[tuple[str, str]] | None:
    1805-    """Each entry `git status --porcelain -z --untracked-files=all` prints for `root`, as its
    1806-    two-letter `XY` code and its path, read as git printed it: never through `_git()`, whose strip

### Call 2

Command:
    grep -n "def _land_readiness" -A70 plugins/factory/scripts/landing.py
Exit: 0
Output:
    1634-def cmd_land(root: Path, ident: str, by: str) -> int:
    1635-    """Land change `ident`'s first half, in its worktree: the impact on `intent.md` (the one the
    1636-    person gave at `train --begin`, else the approver's, 275 R4),
    1637-    `sdlc.py ship` (stamped, the change's own paths staged; the seed is retired at close) and the
    1638-    commit with `land_message()`; `filed_nits`, the `[nit]` entries the person's yes filed
    1639-    (`_dispose()`). It stops there, `state: committed`, the commit the train's pre-train commit:
    1640-    bringing the change up to date is the train's (`cmd_train()`, `resolve --onto`), never a
    1641-    rebase here. A change landed before, its commit made, is `committed` again with nothing
    1642-    written. Or `refused`, with why."""
    1643-    folder, refusal = factory.find_change(root, ident)
    1644-    out: dict = {"change": None, "state": "refused", "refusals": [], "filed_nits": []}
    1645-    refusal = factory.by_refusal(root, by) or refusal
    1646-    if refusal:
    1647-        return factory.emit({**out, "refusals": [refusal]}, 1)
    1648-    out["change"] = folder.name
    1649-    nits: list[str] = []
    1650-    ready_ = _land_readiness(root, folder, by)
    1651-    if ready_["refusal"]:
    1652-        return factory.emit({**out, "refusals": [ready_["refusal"]]}, 1)
    1653-    meta, impact, pre, unreviewed = (ready_[k] for k in ("meta", "impact", "pre", "unreviewed"))

### Call 3

Command:
    sed -n 1653,1760p plugins/factory/scripts/landing.py
Exit: 0
Output:
        entries = _status_entries(root)
        if entries is None:
            return [], "git status failed in the change's worktree", STATUS_FAILED
        found = _untracked_outside(entries, folder, root)
        if not found:
            return [], None, None
        snap = factory.read_snapshot(folder, factory.build_round(folder))
        if snap is None:
            why = (
                f"untracked outside the change's folder, with no snapshot of build round "
                f"{factory.build_round(folder)} to say whether the build wrote them: "
                + ", ".join(found)
            )
            return [], why, UNSNAPPED
        if strays := [p for p in found if p not in snap]:
            why = "untracked outside the change's folder, not in the build's snapshot: " + ", ".join(
                strays
            )
            return [], why, UNSNAPPED
        # Each path joined to its flag, so a name that starts with `-` is never read as an option.

### Call 4

Command:
    grep -n "def vouched\|def _unvouched_refusal\|def forged_records" -A14 plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py | head -70; grep -n "commit-msg\|pre-commit\|hooks" tests/test_land.py | head
Exit: 0
Output:
    plugins/factory/scripts/factory.py-4521-    return (_git(root, "rev-parse", "HEAD") or "")[:16]
    plugins/factory/scripts/factory.py-4522-
    plugins/factory/scripts/factory.py-4523-
    plugins/factory/scripts/landing.py:145:def forged_records(root: Path, folder: Path) -> list[str]:
    plugins/factory/scripts/landing.py-146-    """The records in change `folder` (`factory.RECORD_GLOBS`) the script didn't write
    plugins/factory/scripts/landing.py-147-    (`factory.vouched()`), as paths from the folder, sorted: what `land` refuses (199)."""
    plugins/factory/scripts/landing.py-148-    found = {p for pattern in factory.RECORD_GLOBS for p in folder.glob(pattern) if p.is_file()}
    plugins/factory/scripts/landing.py-149-    return sorted(
    plugins/factory/scripts/landing.py-150-        p.relative_to(folder).as_posix() for p in found if not factory.vouched(root, folder, p)
    plugins/factory/scripts/landing.py-151-    )
    plugins/factory/scripts/landing.py-152-
    plugins/factory/scripts/landing.py-153-
    plugins/factory/scripts/landing.py-154-def _land_gate_state(root: Path, folder: Path, n: int, settled: bool = False) -> dict | None:
    plugins/factory/scripts/landing.py-155-    """The gate on landing round `n`'s rebased change, as `_gate_state` reads a build's: None when
    plugins/factory/scripts/landing.py-156-    the base branch names no check. `settled` reads a round already reviewed: its last attempt's
    plugins/factory/scripts/landing.py-157-    verdict stands whatever `HEAD` is now, which the landing's own record and later rebases move.
    plugins/factory/scripts/landing.py-158-    In a train, the tip's PASS covers every change stacked under it (`train_names()`)."""
    plugins/factory/scripts/landing.py-159-    base = factory._base(root)
    1254:    """A `commit-msg` hook in the scratch repo, shared by its worktrees, that prints `says` and
    1257:    hook = (hook if hook.is_absolute() else root / hook) / "hooks" / "commit-msg"

### Call 5

Command:
    sed -n 1245,1330p tests/test_land.py
Exit: 0
Output:
    @needs_uv
    def test_a_rerun_after_a_failed_commit_keeps_the_persons_impact(tmp_path, capsys) -> None:
        """275 R4, R5: the rerun after a failed commit (`_commit_failed()`) writes the trailer the
        first run would have, `impact=` and `proposed=` included, on the impact the first run set."""
        root = _repo(tmp_path)
        tree = _ready(root, "retried", "retried's one", impact="major")
        code, out = _run(capsys, factory.landing.cmd_train, root, begin=[tree.name], by="person",
                         impacts=["001=minor"])  # fmt: skip
        assert code == 0, out
        _hook(root, "hook says no")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert code == 1 and "hook says no" in out["refusals"][0], out
        _hook(root, None)
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        message = _git(tree, "log", "-1", "--format=%B")
        assert message.splitlines()[-1] == "Sdlc-Landed: by=person impact=minor proposed=major"
        assert _landed_impact(tree) == "minor"

### Call 6

Command:
    uv run --group dev pytest -q tests/test_land.py -k "test_an_auto_landing_with_passed_checks_commits_on_rerun or test_an_unvouched_pass_is_not_passed" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Output:
    ___________ test_an_auto_landing_with_passed_checks_commits_on_rerun ___________
        def test_an_auto_landing_with_passed_checks_commits_on_rerun(tmp_path, capsys) -> None:
            """308 D3, round 3: an `auto` landing whose checks passed on the build, its commit refused
            after ship stamped it, commits on its rerun as `by=auto`: the checks it passed before ship
    E       AssertionError: {'change': '001-retried', 'state': 'refused', 'refusals': ["the gate is the person's: acceptance checks to run: 1"], 'filed_nits': []}
    E       assert (1, 'refused') == (0, 'committed')
    E
    E         At index 0 diff: 1 != 0
    E         Use -v to get more diff
    _____________________ test_an_unvouched_pass_is_not_passed _____________________
        def test_an_unvouched_pass_is_not_passed(tmp_path, capsys) -> None:
            check `passed`, so the batch keeps its checks signal and isn't `clear`."""
    >       assert entry["checks"][0]["passed"] is False, entry["checks"]
    E       AssertionError: [{'name': 'It runs', 'command': 'true', 'passed': True}]
    E       assert True is False
    FAILED tests/test_land.py::test_an_auto_landing_with_passed_checks_commits_on_rerun
    FAILED tests/test_land.py::test_an_unvouched_pass_is_not_passed - AssertionEr...
    2 failed, 161 deselected in 4.06s

### Call 7

Command:
    uv run --group dev pytest -q tests/test_land.py -k "test_an_auto_landing_with_passed_checks_commits_on_rerun or test_an_unvouched_pass_is_not_passed" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Output:
    2 passed, 161 deselected in 53.99s

### Call 8

Command:
    sed -n 172,182p plugins/factory/README.md
Exit: 0
Output:
      approver's `impact: major` is still a signal, whatever you give. A path changed after
      the last review round any other way is a signal, and the commit says so (`unreviewed=<n>`).
      One approval covers the batch, and it **passes itself when no change in it carries a risk
      signal** (a sensitive or irreversible path, `impact: major`, an ESCALATE, an open or assumed
      decision, a default the approver settled, an issue someone filed, a resolved conflict no reviewer
      has seen, a path no review read, a fix made while landing, acceptance checks, skills' cases in
      scope (and any that failed, hit the sandbox or were skipped), undone notes, nits to file, a
      hold autopilot recorded in its `runs/autopilot.md`),
      recorded as `Sdlc-Landed: by=auto` on the change's commit and never as your review. Otherwise
      its one question shows what your yes approves, for each change: each acceptance check's name
      and command, each one not already passed (shown as passed otherwise) run then through

### Call 9

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (107 > 100)
       --> plugins/factory/scripts/landing.py:512:101
        |
    510 |     acceptance checks, each `passed` when its accept record is a vouched, current `PASS`
    511 |     (`_accept_state()`, 308 R11), or the change is shipped with its commit failed
    512 |     (`_commit_failed()`, 308 D3), its person's steps (`factory.person_steps()`, never a check), its skills'
        |                                                                                                     ^^^^^^^
    513 |     cases with the cap, its undone notes, each with its whole text
    514 |     (`note_items()`) and the disposition the approver proposed for its first line or its whole
        |

    Found 1 error.

### Call 10

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted

### Call 11

Command:
    uv run --group dev pytest -q -n 8 tests/test_land.py tests/test_factory_docs.py tests/test_autopilot.py::test_every_signal_has_a_kind
Exit: 1
Output:
    self = PosixPath('<tmp>/pytest-of-<user>/pytest-3349/popen-gw2/test_an_unproposed_seed_is_tit0/001-noted/intent.md')
    mode = 'r', buffering = -1, encoding = 'utf-8', errors = None, newline = None

        def open(self, mode='r', buffering=-1, encoding=None,
                 errors=None, newline=None):
            """
            Open the file pointed to by this path and return a file object, as
            the built-in open() function does.
            """
            if "b" not in mode:
                encoding = io.text_encoding(encoding)
    >       return io.open(self, mode, buffering, encoding, errors, newline)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-3349/popen-gw2/test_an_unproposed_seed_is_tit0/001-noted/intent.md'

    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_the_approver_may_propose_a_preexisting_item_as_a_bug
    FAILED tests/test_land.py::test_an_unproposed_seed_is_titled_from_its_first_sentence
    2 failed, 192 passed in 137.73s (0:02:17)

### Call 12

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev pytest -q -n 8 tests/test_land.py tests/test_factory_docs.py tests/test_modules.py tests/test_autopilot.py::test_every_signal_has_a_kind
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 24%]
    ........................................................................ [ 49%]
    ........................................................................ [ 74%]
    ........................................................................ [ 98%]
    ...                                                                      [100%]
    291 passed in 145.69s (0:02:25)

