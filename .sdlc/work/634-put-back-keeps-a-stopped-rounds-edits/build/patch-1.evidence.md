# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 46f0ab59-b1f2-4db1-ac32-01601ad1e649
Task: patch

### Call 1

Command:
    grep -n "_status_entries(" plugins/factory/scripts/*.py && sed -n 3271,3300p plugins/factory/scripts/landing.py && cat .sdlc/work/634-put-back-keeps-a-stopped-rounds-edits/decisions.md | head -60; ls .sdlc/work/634-put-back-keeps-a-stopped-rounds-edits/build/
Exit: 0
Output:
    def _counted_dirty(root: Path, folder: Path, entries: list[tuple[str, str]]) -> list[str]:
        """The paths `entries` (`_status_entries()`) name as uncommitted in worktree `root`, but an
    # Decisions

    - [x] D1 (builder round 1, default): Should `_amend_record(leave=…)` unstage a `leave` path that is already staged before it amends? Going ahead with unstaging unless told otherwise. OPTION: unstage it first: no edit left outside the folder
      - WHY: R9 says a `leave` path is "neither refused nor staged", and R4 forbids committing a left edit. Unstaging is the only option that holds both.
      - REASON: spec
    - [x] D2 (approver round 1, look): plugins/factory/scripts/train.py `_stray_paths()` and landing.py `_amend_record(leave=…)`. After `git mv a b`, only `b` counts as a left path, so `a`'s staged deletion goes into the `kept` commit. That put
      - RISK: medium: an unapproved deletion is committed on the change's landing commit, and a later refused step leaves it there.
    - [x] D3 (approver round 1, look): plugins/factory/scripts/train.py `_clear()` and `_give_back()`. `unlink` can follow a symlinked parent and delete outside the worktree. It raises a traceback instead of returning a `why` when a path has be
      - RISK: low: a stray delete outside the worktree in an odd symlink case, or a traceback where a refusal is expected.
    land-accept.md
    patch-1.ask.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md

### Call 2

Command:
    grep -n "^def _git(" -A12 tests/test_train.py && grep -n "def test_an_eject_carries_a_stopped_round_s_edits" tests/test_train.py
Exit: 0
Output:
    83:def _git(root: Path, *args: str) -> str:
    84-    out = subprocess.run(
    85-        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    86-    )
    87-    return out.stdout.strip()
    88-
    89-
    90-def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    91-    capsys.readouterr()
    92-    code = fn(*args, **kwargs)
    93-    return code, json.loads(capsys.readouterr().out)
    94-
    95-
    7616:def test_an_eject_carries_a_stopped_round_s_edits(tmp_path, capsys) -> None:

### Call 3

Command:
    sed -n 7638,7646p tests/test_train.py
Exit: 0
Output:
            assert f"{rel}/runs/{record}" in held, (record, held)
        assert out["edits"]["paths"] == ["bb.txt"], out
        assert _git(bb, "show", f"{out['edits']['tree']}:bb.txt") == "bb\nhalf-made"


    def _fixing_then_more(tree: Path, folder: Path, k: int, reading: dict) -> str:
        """Round 1 adds a line to the change's own file and leaves what the gate refuses."""
        (tree / "bb.txt").write_text("bb\nfixed\n", encoding="utf-8")
        return None

### Call 4

Command:
    uv run --group dev pytest -q tests/test_train.py::test_an_eject_never_commits_a_renamed_path_s_deletion 2>&1 | grep -E "^(E  |[0-9]+ (passed|failed))" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: never committed
    E       assert 'bb.txt' in ['.gitignore', '.sdlc', 'README.md', 'aa.txt', 'bad.txt']
    E        +  where ['.gitignore', '.sdlc', 'README.md', 'aa.txt', 'bad.txt'] = <built-in method splitlines of str object at 0x10b670d50>()
    E        +    where <built-in method splitlines of str object at 0x10b670d50> = '.gitignore\n.sdlc\nREADME.md\naa.txt\nbad.txt'.splitlines
    E        +      where '.gitignore\n.sdlc\nREADME.md\naa.txt\nbad.txt' = _git(PosixPath('<tmp>/pytest-of-<user>/pytest-2367/test_an_eject_never_commits_a_0/host/.claude/worktrees/002-bb')
    1 failed in 6.67s

### Call 5

Command:
    sed -n 3312,3335p plugins/factory/scripts/landing.py; sed -n 490,503p plugins/factory/scripts/train.py
Exit: 0
Output:
            return "git status couldn't be read"
        dirty = [p for p in _counted_dirty(root, folder, entries) if p not in leave]
        rel = folder.relative_to(root).as_posix() + "/"
        stray = [p for p in dirty if not p.startswith(rel) and p not in also]
        if stray:
            return f"uncommitted outside the change's folder: {', '.join(stray)}"

    def _stray_paths(tree: Path, folder: Path) -> list[str] | None:
        """Each path uncommitted outside change `folder` in worktree `tree`, sorted, counted as
        `landing._amend_record()` counts the ones it refuses (`_counted_dirty()`): what a put-back
        finds a train round, or anyone, left there (634). None when git status can't be read."""
        entries = factory.landing._status_entries(tree)
        if entries is None:
            return None
        rel = folder.relative_to(tree).as_posix() + "/"
        counted = factory.landing._counted_dirty(tree, folder, entries)
        return sorted(p for p in counted if not p.startswith(rel))


    def _left_diff(

### Call 6

Command:
    uv run --group dev pytest -q tests/test_train.py::test_an_eject_never_commits_a_renamed_path_s_deletion 2>&1 | grep -E "^(E  |[0-9]+ (passed|failed))" | head -8
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 6.12s

### Call 7

Command:
    uv run --group dev pytest -q tests/test_train.py::test_an_eject_never_commits_a_renamed_path_s_deletion 2>&1 | grep -E "^(E  |[0-9]+ (passed|failed))" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '002-bb', 'state': 'refused', 'reason': "002-bb's patch round 1 stopped: the gate was red 3 times; 1 patch round in this train (patch-1): /sdlc-factory:build 002", 'cause': 'patch', ...}
    E       assert (1, 'refused') == (0, 'ejected')
    E
    E         At index 0 diff: 1 != 0

### Call 8

Command:
    uv run --group dev pytest -q tests/test_train.py::test_an_eject_never_commits_a_renamed_path_s_deletion 2>&1 | grep -E "^(E  |[0-9]+ (passed|failed))" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: never committed
    E       assert 'bb.txt' in ['.gitignore', '.sdlc', 'README.md', 'aa.txt', 'bad.txt']
    E        +  where ['.gitignore', '.sdlc', 'README.md', 'aa.txt', 'bad.txt'] = <built-in method splitlines of str object at 0x10ca08f30>()
    E        +    where <built-in method splitlines of str object at 0x10ca08f30> = '.gitignore\n.sdlc\nREADME.md\naa.txt\nbad.txt'.splitlines

### Call 9

Command:
    uv run --group dev ruff check plugins/factory/scripts/ tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/ tests/test_train.py && uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_train.py -k "renamed_path or step_memos_change_no_step or put_back or left_edits or amend_record_leaves or refused_reset or reads_the_record or carries_a_stopped or done_and_left or cannot_carry or pair_ends_on_every_way_out"
Exit: 0
Output:
    All checks passed!
    12 files already formatted
    bringing up nodes...
    bringing up nodes...

    ................                                                         [100%]
    16 passed in 100.97s (0:01:40)

### Call 10

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 634
Exit: 1
Output:
    1 failed, 1062 passed, 1 skipped in 459.69s (0:07:39)
    remote-gate-time 3.376 tests/test_base_ci.py
    remote-gate-time 1.164 tests/test_defaults.py
    remote-gate-time 2.080 tests/test_deprecations.py
    remote-gate-time 0.058 tests/test_evidence.py
    remote-gate-time 0.945 tests/test_factory_eval.py
    remote-gate-time 0.529 tests/test_groups.py
    remote-gate-time 0.173 tests/test_lifecycles.py
    remote-gate-time 0.933 tests/test_nothing_local.py
    remote-gate-time 4.852 tests/test_push.py
    remote-gate-time 4.615 tests/test_register_edits.py
    remote-gate-time 5.129 tests/test_setup_lifecycle.py
    remote-gate-time 1.299 tests/test_ship_ledger.py
    remote-gate-time 4.275 tests/test_status.py
    remote-gate-time 870.477 tests/test_train.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_train.py::test_resolve_continue_reads_status_once - TypeError: test_resolve_continue_reads_status_once.<locals>.counted() got an unexpected keyword argument 'olds'
    Remote gate red (red at gate (1): pytest): run 52119220824
    634-put-back-keeps-a-stopped-rounds-edits: the remote gate warns: the gate mirror's Actions budget runs out in about 0.1 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $163 would carry it there

### Call 11

Command:
    grep -rn "\"_status_entries\"" tests/ && grep -n "def counted(root: Path):" -A3 tests/test_train.py
Exit: 0
Output:
    tests/test_train.py:2258:    monkeypatch.setattr(factory.landing, "_status_entries", counted)
    tests/test_train.py:2287:    monkeypatch.setattr(factory.landing, "_status_entries", lambda root: None)
    tests/test_train.py:3560:    monkeypatch.setattr(factory.landing, "_status_entries", lambda root: entries)
    tests/test_modules.py:212:    "_status_entries",
    2254:    def counted(root: Path):
    2255-        calls.append(root)
    2256-        return real(root)
    2257-

### Call 12

Command:
    sed -n 2283,2290p tests/test_train.py && sed -n 3556,3562p tests/test_train.py
Exit: 0
Output:
        _begin(root, capsys)
        drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
        tree = trees[1]
        _resolving(tree, ["README.md"])
        monkeypatch.setattr(factory.landing, "_status_entries", lambda root: None)
        code, out = _run(capsys, factory.train.cmd_resolve, tree, "002", True)
        assert code == 1 and out["refusals"][0] == "git status failed in the change's worktree", out
        assert factory._rebasing(tree), "the rebase was never continued"
        """538: an untracked file git listed that can't be read leaves nothing to compare (400 R11)."""
        root = _repo(tmp_path, "true")
        tree = _ready(root, "lone", {"lone.txt": "lone\n"})
        entries = [*factory.landing._status_entries(tree), ("??", "gone.txt")]
        monkeypatch.setattr(factory.landing, "_status_entries", lambda root: entries)
        assert factory.train._worktree_print(tree, _folder(tree)) is None

### Call 13

Command:
    grep -rn "_status_entries" tests/ plugins/factory/scripts/factory.py | grep -v "test_train.py:225[0-9]\|test_train.py:2287\|test_train.py:356[0-9]" | head; uv run --group dev ruff check tests/test_train.py && uv run --group dev ruff format --check tests/test_train.py
Exit: 0
Output:
    tests/test_train.py:3534:    assert ("??", "nested/") in factory.landing._status_entries(tree), "listed as a directory"
    tests/test_train.py:3559:    entries = [*factory.landing._status_entries(tree), ("??", "gone.txt")]
    tests/test_modules.py:212:    "_status_entries",
    tests/test_land.py:6336:    entries = factory.landing._status_entries(tree)
    tests/test_land.py:6361:    every = factory.landing.untracked_outside(factory.landing._status_entries(tree), tree, folder)
    plugins/factory/scripts/factory.py:6227:    entries = landing._status_entries(root)
    All checks passed!
    1 file already formatted

### Call 14

Command:
    grep -n "^def test_" tests/test_train.py | awk -F: '$1>2240 && $1<2295 || $1>3550 && $1<3560 {print $3}' | sed 's/def \(test_[a-z_0-9]*\).*/\1/'
Exit: 0
Stages: 0 0 0
Output:
    (Bash completed with no output)

### Call 15

Command:
    grep -n "^def test_" tests/test_train.py | awk -F: '($1>2230 && $1<2290) || ($1>3540 && $1<3560)'
Exit: 0
Stages: 0 0
Output:
    2246:def test_resolve_continue_reads_status_once(tmp_path, capsys, monkeypatch) -> None:
    2279:def test_resolve_continue_refuses_when_status_cant_be_read(tmp_path, capsys, monkeypatch) -> None:
    3555:def test_the_worktree_print_is_none_when_a_listed_file_is_gone(tmp_path, monkeypatch) -> None:

### Call 16

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_train.py::test_resolve_continue_reads_status_once tests/test_train.py::test_resolve_continue_refuses_when_status_cant_be_read tests/test_train.py::test_the_worktree_print_is_none_when_a_listed_file_is_gone tests/test_train.py::test_an_eject_never_commits_a_renamed_path_s_deletion
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....                                                                     [100%]
    4 passed in 9.51s

### Call 17

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 634
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/634-put-back-keeps-a-stopped-rounds-edits/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    634-put-back-keeps-a-stopped-rounds-edits: the remote gate warns: the gate mirror's Actions budget runs out in about 0.1 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $163 would carry it there

