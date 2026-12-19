# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5d546ee1-5101-4453-9b5e-32cdee1e62e3
Task: rework

### Call 1

Command:
    cat .sdlc/work/456-answers-built-before-landing/reviews/round-1/verified.md | head -40; grep -n "unbuilt" tests/test_land.py | head -30
Exit: 0
Output:
    - KEPT: test: C1: tests/test_land.py: the spec's R7 check `test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself` has no test. Nothing under `tests/` asserts the "answers the build doesn't follow" signal. The landing review's

    ## Notes
    I read `landing.py`'s `unbuilt_signals()`, `spec.md` R7 and a grep of `tests/`. I ran no tests. `spec.md` names the missing test as R7's check, and no `checks.md` section proves it.
    5929:    `(person, fix)` line, is no carry: no `unbuilt` signal, and the batch clear."""
    5944:    """456 R7: a change whose landing review kept changes is an `unbuilt` signal, so the batch is
    5954:    assert entry["signals"] == [said] and entry["signal_kinds"] == ["unbuilt"], entry

### Call 2

Command:
    sed -n 5895,5975p tests/test_land.py
Exit: 0
Output:
        ask = factory.patch_path(folder, 1, "ask")
        ask.parent.mkdir(parents=True, exist_ok=True)
        ask.write_text(f"KEPT: land-1: behaviour: {KEPT_ONE}\n", encoding="utf-8", newline="\n")
        real = factory.vouched
        monkeypatch.setattr(factory, "vouched", lambda r, f, p: p == ask or real(r, f, p))
        code, out = _run(capsys, L.cmd_land_check, root, [])
        assert out["batch"][0]["signals"] == [] and out["clear"] is True, out


    def test_only_a_kept_change_goes_back_to_the_factory(tmp_path, capsys, monkeypatch) -> None:
        """311 R6: every other landing stop still ships by hand, worded as before: a red gate as
        rebased, acceptance checks failing as stacked, a record the ledger doesn't vouch for, a reply
        unread after its mend and reask, a second conflict, and land-check's exclusions. None names
        `yes, with a change`."""
        import inspect

        L = factory.landing
        _verdict_alone(monkeypatch)

        def stop(folder: Path) -> str:

### Call 3

Command:
    uv run --group dev pytest -q tests/test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    E           OSError: no git common dir to keep the records ledger in
    1 failed in 1.42s

### Call 4

Command:
    uv run --group dev pytest -q tests/test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    1 passed in 1.02s

### Call 5

Command:
    grep -n "^def read_patch_ask" -A32 plugins/factory/scripts/factory.py; grep -n "PATCH_BASE_RE\|def _patch_ask\|patch_ask" scripts/factory_records.py | head
Exit: 0
Output:
    4101-        elif m := PATCH_DIRECTION_RE.match(line):
    4102-            out["directions"].append(m.group(1))
    4103-        elif m := PATCH_BASE_RE.match(line):
    4104-            out["base"] = m.group(1)
    4105-        elif m := PATCH_UNTRACKED_RE.match(line):
    4106-            out["untracked"].append(m.group(1))
    4107-        else:
    4108-            return None
    4109-    return out
    4110-
    4111-
    4112-def patch_asks(root: Path, folder: Path) -> dict[int, dict]:
    4113-    """Every patch round's ask record the records ledger vouches for, by round."""
    4114-    found = {}
    4115-    for k in patch_rounds(folder):
    4116-        if vouched(root, folder, patch_path(folder, k, "ask")) and (
    4117-            ask := read_patch_ask(folder, k)
    4118-        ):
    4119-            found[k] = ask
    4120-    return found

### Call 6

Command:
    grep -n "def test_patch_records_what_the_round_is_sent_and_nothing_else" -A60 tests/test_patch_round.py | tail -25
Exit: 0
Output:
    200-    ], lines
    201-    assert factory.vouched(root, folder, ask)
    202-    assert factory._patch_diff(root, base)[1] == [], "the tree as the round opened"
    203-    (root / "src").mkdir()
    204-    (root / "src" / "a.py").write_text("a = 1\n", encoding="utf-8")
    205-    assert factory._patch_diff(root, base)[1] == ["src/a.py"], "a new file is the round's path"
    206-    assert _git(root, "status", "--porcelain", "--", ".git") == "", "the real index untouched"
    207-
    208-    code, out = _patch(root, capsys, "R1")
    209-    assert code == 1 and "is running" in out["refusals"][0], out
    210-
    211-    other = _ready(tmp_path / "bare", "# Decisions\n")
    212-    code, out = _patch(other, capsys)
    213-    assert code == 1 and "nothing to build" in out["refusals"][0], out
    214-    (_folder(other) / "decision.md").write_text(RECONSIDERED, encoding="utf-8")
    215-    code, out = _patch(other, capsys)
    216-    assert code == 1 and out["refusals"], "no patch where start offers none"
    217-
    218-
    219-# ---------------------------------------------------------------- R11: the tasks

### Call 7

Command:
    sed -n 150,195p tests/test_patch_round.py | grep -n "ask =\|folder =" ; uv run --group dev pytest -q tests/test_patch_round.py::test_patch_records_what_the_round_is_sent_and_nothing_else 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    20:    folder = _folder(root)
    41:    ask = factory.patch_path(folder, 1, "ask")
    E           AssertionError: ANSWER: D1
    E             KEPT: land-1: behaviour: a.py:1: say more
    E             DIRECTION: R1
    E             BASE-TREE: c5ad559008924a67bd8431aa95ed202f817e72d5
    E             UNTRACKED: stray.txt
    E             BASE-TREE: cccccccccccccccccccccccccccccccccccccccc
    E
    E           assert {'answers': ['D1'], 'kept': [{'round': 'land-1', 'role': 'behaviour', 'change': 'a.py:1: say more'}], 'directions': ['R1'], 'base': 'cccccccccccccccccccccccccccccccccccccccc', ...} is None
    E            +  where {'answers': ['D1'], 'kept': [{'round': 'land-1', 'role': 'behaviour', 'change': 'a.py:1: say more'}], 'directions': ['R1'], 'base': 'cccccccccccccccccccccccccccccccccccccccc', ...} = <function read_patch_ask at 0x10b5c
    E            +    where <function read_patch_ask at 0x10b5cae80> = factory.read_patch_ask

### Call 8

Command:
    grep -rn "\"ask\")" tests/ | head -20; grep -n "_patch_asks\|BASE-TREE\|PATCH_BASE" scripts/factory_records.py | head
Exit: 0
Output:
    tests/test_patch_round.py:190:    ask = factory.patch_path(folder, 1, "ask")
    tests/test_factory_decisions.py:1187:    factory._vouch(root, folder, factory.patch_path(folder, 2, "ask"), "BASE-TREE: " + "b" * 40)
    tests/test_factory_decisions.py:1188:    factory.patch_path(folder, 2, "ask").write_text("BASE-TREE: " + "b" * 40, encoding="utf-8")
    tests/test_land.py:4949:    ask = factory.patch_path(folder, 1, "ask")
    tests/test_land.py:5956:    ask = factory.patch_path(folder, 1, "ask")
    tests/test_modules.py:2562:    ask = factory.patch_path(folder, 1, "ask")

### Call 9

Command:
    sed -n 4947,4955p tests/test_land.py; sed -n 5955,5960p tests/test_land.py; sed -n 2558,2568p tests/test_modules.py; grep -rn "patch-.*ask.md\|\.ask\.md\"" tests/test_board.py tests/test_train.py | head
Exit: 0
Output:
        assert out["clear"] is False and not out["excluded"], out
        ask = factory.patch_path(folder, 1, "ask")
        ask.parent.mkdir(parents=True, exist_ok=True)
        ask.write_text(f"KEPT: land-1: behaviour: {KEPT_ONE}\n", encoding="utf-8", newline="\n")
        real = factory.vouched
        monkeypatch.setattr(factory, "vouched", lambda r, f, p: p == ask or real(r, f, p))
        ledger = Path(factory._slot_dir(root)) / factory.RECORDS_LEDGER
        assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
        assert [u["id"] for u in records.unbuilt(folder, ledger)] == ["D3"]

        ask = factory.patch_path(folder, 1, "ask")
        ask.write_text("ANSWER: D3\n", encoding="utf-8", newline="\n")
        assert records.patch_reading(folder, ledger) is factory.patch_state(root, folder) is None
        factory._vouch(root, folder, ask, "ANSWER: D3\n")
        assert records.patch_reading(folder, ledger) == factory.patch_state(root, folder)
        assert factory.patch_state(root, folder)["state"] == "running"
        assert records.patch_reading(folder) is None, "no ledger: no patch round counts"
    tests/test_board.py:1419:    _vouch(root, folder, f"build/patch-{k}.ask.md", "BASE-TREE: " + "a" * 40 + "\n")
    tests/test_board.py:5242:    _vouch(repo, ready, "build/patch-1.ask.md", "ANSWER: D1\nBASE-TREE: " + "a" * 40 + "\n")
    tests/test_board.py:5246:    unvouched = "build/patch-2.ask.md"

### Call 10

Command:
    uv run --group dev pytest -q tests/test_patch_round.py tests/test_land.py -k "patch or kept or unbuilt or carried" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    35 passed, 253 deselected in 13.92s

### Call 11

Command:
    grep -n "literal-pathspecs\|literal_pathspecs" plugins/factory/scripts/*.py scripts/*.py | head; grep -n '"add"' plugins/factory/scripts/landing.py
Exit: 0
Output:
    scripts/sdlc.py:12630:            ["git", "-C", str(home), "--literal-pathspecs", *args],
    scripts/sdlc.py:12635:            _git(home, "--literal-pathspecs", "reset", "-q", "--", *paths)
    2352:            factory._git(root, "add", "--", (folder / ENTRIES).relative_to(root).as_posix())
    2376:            factory._git(root, "add", "--", (folder / ENTRIES).relative_to(root).as_posix())
    2598:        factory._git(root, "add", "--", rel, *also)
    2666:        if factory._git(root, "add", "--", rel, *paths) is None:
    4575:    factory._git(root, "add", "--", factory.COUNTER)
    4917:        factory._git(root, "add", "--", f)
    4934:            factory._git(root, "add", "--", (folder / record).relative_to(root).as_posix())

### Call 12

Command:
    sed -n 2585,2605p plugins/factory/scripts/landing.py; sed -n 2658,2672p plugins/factory/scripts/landing.py; grep -n "_amend_record(" tests/test_train.py tests/test_land.py | head -5
Exit: 0
Output:
    def patch_unamended(root: Path, folder: Path) -> list[int]:
        """The done patch rounds (`done_patches()`) of a change a train put back whose paths no vouched
                message = "\n\n".join(parts) + "\n"
            record = factory.patch_path(folder, k, "amended")
            text = "".join(f"{p}\n" for p in paths) or "none\n"
            try:
                factory._vouch(root, folder, record, text)
            except OSError as e:
                return f"couldn't vouch for {record.relative_to(folder).as_posix()}: {e}"
            record.write_text(text, encoding="utf-8", newline="\n")
            if factory._git(root, "add", "--", rel, *paths) is None:
                return f"git couldn't stage patch round {k}'s paths"
            done = _git_run(root, ["commit", "-q", "--amend", "-F", "-"], input=message)
            if done.returncode:
                return (
                    f"patch round {k} couldn't be amended into the landing commit: "
                    + (done.stderr or done.stdout).strip()[-300:]
    tests/test_land.py:2157:    assert factory.landing._amend_record(tree, folder) is None
    tests/test_land.py:5164:    `_amend_record()`'s whys has one, naming the way on and none of git's words; a stop at the

### Call 13

Command:
    grep -n "^def _git_class" -A30 plugins/factory/scripts/factory.py
Exit: 0
Output:
    689-        args = args[2:]
    690-    if not args:
    691-        return "write"
    692-    verb, rest = args[0], args[1:]
    693-    if verb in ("show", "rev-parse", "cat-file") and any(a.startswith(":") for a in rest):
    694-        return "pass"  # `:<path>` and `:<n>:<path>` name the index's entry
    695-    if verb in _GIT_KEPT:
    696-        return "keep"
    697-    if verb in _GIT_PASSED:
    698-        return "pass"
    699-    if verb == "diff":
    700-        named = rest[: rest.index("--")] if "--" in rest else rest
    701-        revisions = [a for a in named if not a.startswith("-")]
    702-        two = len(revisions) == 2 and not any(".." in r for r in revisions)
    703-        return "keep" if two and "--cached" not in named else "pass"
    704-    if (verb, *rest) in (("branch", "--show-current"), ("worktree", "list", "--porcelain")):
    705-        return "keep"
    706-    if verb == "tag":
    707-        return "keep" if _tag_lists(rest) else "write"
    708-    if verb == "grep":

### Call 14

Command:
    sed -n 2125,2165p tests/test_land.py; grep -n "def test_a_put_back_change_takes_its_patch_into_its_landing_commit" -A50 tests/test_train.py | head -70
Exit: 0
Output:
    4466-    amended = factory.patch_path(folder, 1, "amended")
    4467-    assert amended.read_text(encoding="utf-8") == "bb.txt\n"
    4468-    assert factory.vouched(bb, folder, amended)
    4469-    head = _git(bb, "rev-parse", "HEAD")
    4470-    assert _run(capsys, factory.landing.cmd_land, bb, "001", "person")[0] == 0
    4471-    assert _git(bb, "rev-parse", "HEAD") == head and body.count("Patched (patch-1)") == 1
    4472-    assert _git(bb, "status", "--porcelain") == ""
    4473-
    4474-    last = drive_train(factory, root, capsys)[-1]
    4475-    assert last["next"] == "done" and last["landed"] == [bb.name], last
    4476-    assert _git(root, "show", "main:bb.txt") == "said more"
    4477-
    4478-
    4479-def _newest_build_record(tree: Path) -> tuple[str, str]:
    4480-    """The newest `build/land-<n>.build.md` in change `tree`'s landed commit: its path from the
    4481-    change's folder, and its text."""
    4482-    root = tree.parents[2]
    4483-    own, rel = _closes(root)[tree.name], f".sdlc/work/{tree.name}"
    4484-    listed = _git(root, "ls-tree", "--name-only", f"{own}:{rel}/build").splitlines()
    4485-    newest = max((n for n in listed if re.fullmatch(r"land-\d+\.build\.md", n)),

### Call 15

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: [('add', '--', '.sdlc/work/001-bb', 'bb.txt')]
    E       assert ([('add', '--', '.sdlc/work/001-bb', 'bb.txt')] and False)
    E        +  where False = all(<generator object test_a_put_back_change_takes_its_patch_into_its_landing_commit.<locals>.<genexpr> at 0x10da13ac0>)
    1 failed in 3.96s

### Call 16

Command:
    grep -n '_git(root, "add"' plugins/factory/scripts/landing.py
Exit: 0
Output:
    2352:            factory._git(root, "add", "--", (folder / ENTRIES).relative_to(root).as_posix())
    2376:            factory._git(root, "add", "--", (folder / ENTRIES).relative_to(root).as_posix())
    2598:        factory._git(root, "add", "--", rel, *also)
    2666:        if factory._git(root, "add", "--", rel, *paths) is None:
    4575:    factory._git(root, "add", "--", factory.COUNTER)
    4917:        factory._git(root, "add", "--", f)
    4934:            factory._git(root, "add", "--", (folder / record).relative_to(root).as_posix())

### Call 17

Command:
    grep -n "^def _git_run" plugins/factory/scripts/landing.py; grep -n '"add"' plugins/factory/scripts/landing.py
Exit: 0
Output:
    2434:def _git_run(

### Call 18

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    1 passed in 5.01s

### Call 19

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --group dev pytest -q -n 2 tests/test_land.py tests/test_modules.py tests/test_git_reads.py tests/test_patch_round.py 2>&1 | tail -4
Exit: 0
Output:
    All checks passed!
    441 files already formatted
    ........................................................................ [ 78%]
    ........................................................................ [ 93%]
    .............................                                            [100%]
    461 passed in 127.21s (0:02:07)

### Call 20

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 456
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/456-answers-built-before-landing/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 21

Command:
    uv run --group dev pytest -q tests/test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself tests/test_land.py::test_land_check_signals_or_excludes_a_kept_change tests/test_patch_round.py::test_patch_records_what_the_round_is_sent_and_nothing_else tests/test_train.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 5.60s

