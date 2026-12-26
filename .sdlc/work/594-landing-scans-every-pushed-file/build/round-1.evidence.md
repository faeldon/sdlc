# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5fb7eed8-5a89-4713-9d47-5dfbfdb45c10
Task: build

### Call 1

Command:
    ls .sdlc/work/594-landing-scans-every-pushed-file && cat .sdlc/work/594-landing-scans-every-pushed-file/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - A file that isn't UTF-8 text is skipped, as `forbidden_lines()` skips one today.

    ## Open questions

    - Does the change-number shape (`work/NNN`) apply to code and docs outside change folders, as
      `tests/test_nothing_local.py` applies it to the whole repo? Recommended: yes, the same shapes
      everywhere, matching the test.

    ## Approach

    In `train.leak_lines()`, after the change folders, list the files the stacked tip changes against
    the base branch (`git diff --name-only -z <base>...<tip>`, the paths outside `work_rel()`), and run
    the same shapes over each through a `forbidden_lines()` variant that takes a list of paths. Report
    each hit as `<path>:<line>`. In `_leak_output()`, word a non-folder hit's way on as a fix in the
    change, with no `defuse`. Add the test above, beside 484's leak tests, with a scratch terms file
    in the test repo's main checkout.
    ?? .sdlc/work/594-landing-scans-every-pushed-file/
    ed027a90 File 2026-12-26-24
    e684f423 Update 2026-12-26-19
    f758489e File 2026-12-26-19

### Call 2

Command:
    grep -n "leak_lines\|forbidden_lines\|_leak_output\|_main_terms\|def defuse\|DEFUSE" -r plugins/factory/scripts scripts tests | grep -v "^Binary"
Exit: 0
Output:
    plugins/factory/scripts/factory.py:6563:    left = forbidden_lines(folder, root)
    plugins/factory/scripts/factory.py:7468:        leaks = [] if build else train.leak_lines(root, folder)
    plugins/factory/scripts/factory.py:7531:        code, exit_text, output = None, "leak", _leak_output(leaks)
    plugins/factory/scripts/factory.py:11505:    if task == "approve" and (lines := forbidden_lines(folder, root)):
    scripts/trackers/github.py:387:    def defused(text: str) -> str:
    tests/test_train_lifecycle.py:511:    return factory.train.leak_lines(root, _folder(root))
    tests/test_train_lifecycle.py:573:    "train.leak_lines": (
    tests/test_evidence_record.py:449:    assert factory.forbidden_lines(folder, root) == []
    tests/test_evidence_record.py:1856:    match left in a reply (one filed before the pattern) is named by `forbidden_lines()` before
    tests/test_evidence_record.py:1871:    assert factory.forbidden_lines(folder, root) == []
    tests/test_evidence_record.py:1875:    assert factory.forbidden_lines(folder, root) == [f"build/round-1.md:{line}"]
    tests/test_evidence_record.py:1876:    assert factory.forbidden_lines(folder) == [], "the host's patterns only given root"
    tests/test_modules.py:267:    "leak_lines",
    tests/test_modules.py:2056:    "HOME_MARK", "TMP_MARK", "USER_MARK", "TERM_MARK", "DEFUSE", "TERMS_FILE", "DECISION_FILE",
    tests/test_modules.py:2140:    "HAND_DEFUSE", "HAND_TERMS_FILE", "REVIEWER_ROLES", "_factory", "_reviewed", "_timed_rows",
    tests/test_factory_gate.py:826:    monkeypatch.setattr(factory.train, "leak_lines", lambda root, folder: list(leaks))
    tests/test_factory_gate.py:1220:    """`DEFUSE` holds `tests/test_nothing_local.py`'s `PATTERNS`, in order: a shape the scan
    tests/test_factory_gate.py:1223:    assert [shape for shape, _ in factory.run_records.DEFUSE] == scan.PATTERNS
    tests/test_factory_gate.py:1276:    assert factory.forbidden_lines(folder, tree) == ["notes.md:1"]
    tests/test_factory_gate.py:1301:    assert factory.forbidden_lines(folder) == []

### Call 3

Command:
    sed -n 1370,1400p plugins/factory/scripts/train.py; sed -n 940,990p plugins/factory/scripts/train.py; sed -n 6465,6575p plugins/factory/scripts/factory.py
Exit: 0
Output:
        for rel in sorted({line.rsplit(":", 1)[0] for line in forbidden_lines(folder, root)}):
            path = folder / rel
            text = path.read_text(encoding="utf-8")
            new = _defused(_own_folder(text, folder.name), root)
            if evidence.evidence_record(folder, path) is not None:
                new = _host_redacted(new, root)
            if new != text:
                path.write_text(new, encoding="utf-8", newline="\n")
                changed.append(rel)
        left = forbidden_lines(folder, root)
        return emit({"change": folder.name, "changed": changed, "left": left}, 1 if left else 0)


    @command(
        "defuse",
        "rewrite the refused shapes in a change's records",
        arg("id"),
    )
    def cli_defuse(root: Path, args) -> int:
        return cmd_defuse(root, args.id)

### Call 4

Command:
    sed -n 7400,7560p plugins/factory/scripts/factory.py
Exit: 0
Output:
                    held = {**pool, "kind": "agent", "step": "remote-gate"}
                    taught = {"scope": scope, "remote": remote_key}
                    runs.append(_held_run(held, base, remote, share, extra, land, taught))
                    # Exit 75, on time and with the tree as it found it: it couldn't run, so its local
                    # command runs here on a gate's share, admitted as any gate is (R4, R7; 572 R5).
                    if runs[0]["code"] == REMOTE_FALLBACK_EXIT and not runs[0]["changed"]:
                        held = {**pool, "kind": "gate", "step": "gate"}
                        runs.append(_held_run(held, base, command, cpus, extra, land, {"scope": scope}))
                        fallback = (
                            f"[commands] {remote_key} couldn't run (exit {REMOTE_FALLBACK_EXIT}), so "
                            f"[commands] {local_key} ran here"
                        )
                else:
                    held = {**pool, "kind": "gate", "step": "build" if build else "gate"}
                    runs.append(_held_run(held, base, command, cpus, extra, land, {"scope": scope}))
            except SlotWaitExpired as e:
                # The check never ran (or, after a remote's 75, never ran here), so it changed nothing.
                busy = dict(
                    run_records.MEMORY_BUSY
                    if isinstance(e, MemoryWaitExpired)

### Call 5

Command:
    grep -n '"stacked"\]' plugins/factory/scripts/*.py | head -30; grep -n "def train_names\|def train_live\|def landed_build\|def _landing_hashes" -A12 plugins/factory/scripts/*.py | head -80
Exit: 0
Output:
    plugins/factory/scripts/train.py-255-    """What change `name` stacks on: the stacked commit of the live change before it, or, first
    plugins/factory/scripts/train.py-256-    in the train as it stands, `base_tip` (the base's tip at the start, the last landed change's
    plugins/factory/scripts/train.py-257-    stacked commit, or the base's tip after a move)."""
    plugins/factory/scripts/train.py-258-    live = train_live(state)
    plugins/factory/scripts/train.py-259-    before = live[: live.index(name)] if name in live else []
    plugins/factory/scripts/train.py-260-    return state["changes"][before[-1]]["stacked"] if before else state["base_tip"]
    --
    plugins/factory/scripts/train.py:270:def train_names(root: Path, folder: Path) -> tuple[dict, dict] | None:
    plugins/factory/scripts/train.py-271-    """The train under way and change `folder`'s entry in it, while it is live; else None."""
    plugins/factory/scripts/train.py-272-    state = factory.read_train(root)
    plugins/factory/scripts/train.py-273-    if state is None or folder.name not in train_live(state):
    plugins/factory/scripts/train.py-274-        return None
    plugins/factory/scripts/train.py-275-    return state, state["changes"][folder.name]
    plugins/factory/scripts/train.py-276-
    plugins/factory/scripts/train.py-277-
    plugins/factory/scripts/train.py-278-def _worktree_print(tree: Path, folder: Path) -> str | None:
    plugins/factory/scripts/train.py-279-    """A print of change `folder`'s worktree `tree` as a refusal leaves it (400 R7): sha256 over
    plugins/factory/scripts/train.py-280-    its `HEAD`, its `_status_entries()`, `git diff --binary HEAD` and the contents of each
    plugins/factory/scripts/train.py-281-    untracked file, which that diff leaves out: the change's own folder is untracked until the
    plugins/factory/scripts/train.py-282-    train's `commit` (538). A link is read as where it points, a directory (a nested repo) as its

### Call 6

Command:
    sed -n 250,285p tests/test_modules.py; sed -n 810,900p tests/test_factory_gate.py; sed -n 495,620p tests/test_train_lifecycle.py
Exit: 0
Output:
        "landing._land_close_step": (
            _closed, _by_live("moved", f"main moved since {NAME} was gated", f"{NAME} isn't shipped")),
        "factory.accept_base": (
            lambda root, run: factory.accept_base(root, _folder(root)) is not None,
            _by_live(True, False)),
        "factory._land_diff": (
            lambda root, run: _git(root, "rev-parse", "HEAD~1") in factory._land_diff(root, "main"),
            _by_live(True, False)),
        "factory._land_task": (
            _judged, _by_live("the train names no judgement", "no train under way names")),
        "factory._gate_step": (
            lambda root, run: _refused(run, factory.cmd_gate, root, "008", True),
            _by_live("PASS", "no landing round is under way: run land first")),
        "train._train_eject": (
            lambda root, run: _refused(run, factory.train.cmd_train, root, eject="008").split(",")[0],
            _by_live("ejected", "008 isn't a live change of the train",
                     f"{NAME} is proposed as #7")),
        "train._train_stop": (
            lambda root, run: NAME in [
                p["change"] for p in run(factory.train.cmd_train, root, stop=True)[1]["put_back"]],

### Call 7

Command:
    grep -n "def test.*leak\|leak_lines\|_leak_output\|\"leak\"" tests/*.py | head -30
Exit: 0
Output:
    tests/test_factory_gate.py:826:    monkeypatch.setattr(factory.train, "leak_lines", lambda root, folder: list(leaks))
    tests/test_factory_gate.py:844:    "case", ["round", "full round", "land build", "land_rest", "bisect", "leak", "check", "hand"]
    tests/test_factory_gate.py:856:    if case in ("land_rest", "bisect", "leak"):
    tests/test_factory_gate.py:859:                    leaks=["a leak"] if case == "leak" else ())  # fmt: skip
    tests/test_factory_gate.py:875:        assert out["scope"] == {"leak": "full"}.get(case, case), out
    tests/test_factory_gate.py:876:        assert code == (1 if case == "leak" else 0), out
    tests/test_factory_gate.py:972:    "case", ["tip", "land_rest", "leak", "round", "full round", "land build", "patch"]
    tests/test_factory_gate.py:983:    if case in ("tip", "land_rest", "leak"):
    tests/test_factory_gate.py:985:                    leaks=["a leak"] if case == "leak" else ())  # fmt: skip
    tests/test_factory_gate.py:3063:@pytest.mark.parametrize("case", ["leak", "build", "land_rest", "no key"])
    tests/test_factory_gate.py:3089:                        leaks=["a leak"] if case == "leak" else ())  # fmt: skip
    tests/test_factory_gate.py:3093:    assert code == (1 if case == "leak" else 0), out
    tests/test_modules.py:267:    "leak_lines",
    tests/test_train_lifecycle.py:511:    return factory.train.leak_lines(root, _folder(root))
    tests/test_train_lifecycle.py:573:    "train.leak_lines": (
    tests/test_train.py:5414:def test_a_leak_in_the_folder_is_a_red_landing_gate(tmp_path, capsys, ran) -> None:
    tests/test_train.py:5443:def test_a_leak_under_the_tip_ejects_the_change_that_holds_it(tmp_path, capsys) -> None:

### Call 8

Command:
    sed -n 5380,5490p tests/test_train.py; sed -n 3055,3100p tests/test_factory_gate.py
Exit: 0
Output:
                       "seconds": 30.0, "cores": 1.0}  # fmt: skip
                f.write((json.dumps(row) + "\n") * 5)
        folder = root / ".sdlc" / "work" / NAME
        if case == "no key":
            _round_config(root, "echo full-ran", "echo round-ran")
            _build_report(root, 1)
            code, out = _gate(root, capfd)
            name = "round-1.gate.md"
        else:
            extra = 'build = "echo build-ran"\n' if case == "build" else ""
            _land_remote_config(root, "echo remote-ran", extra=extra)
            if case != "build":
                _in_a_train(monkeypatch, rest="echo rest-ran" if case == "land_rest" else None,
                            leaks=["a leak"] if case == "leak" else ())  # fmt: skip
            (folder / "reviews" / "land-1").mkdir(parents=True)
            code, out = _run(capfd, factory.cmd_gate, root, "008", True, case == "build")
            name = "land-1.build.md" if case == "build" else "land-1.gate.md"
        assert code == (1 if case == "leak" else 0), out
        lines = _attempt_lines(folder, name)
        assert not [x for x in lines if x.startswith("Weighed:")] and "weighed" not in out, lines

### Call 9

Command:
    sed -n 180,215p tests/test_modules.py; grep -n "def _base\b\|def _base(" plugins/factory/scripts/factory.py; grep -n "def _z_listing" -A10 plugins/factory/scripts/*.py
Exit: 0
Output:
        "_status_entries",
        # 456 R9, R10, R21: what the patch round reads of a landing: the kept lines it is offered, a
        # fix a landing from before it carried and that fix's words.
        "kept_at_landing",
        "carried_fix",
        "read_fix_words",
        # 560: the acceptance checks' read-only list, its split and its path rule, which `command-run`'s
        # `slot_free()` judges a read by; they stay beside the landing that runs checks unattended.
    1567:def _base(root: Path) -> str | None:
    plugins/factory/scripts/landing.py:3099:def _z_listing(root: Path, *args: str) -> list[str] | None:
    plugins/factory/scripts/landing.py-3100-    """The `\\0`-separated fields a git listing prints in `root`, read as git printed them: never
    plugins/factory/scripts/landing.py-3101-    through `_git()`, whose strip takes a leading space. None when git fails."""
    plugins/factory/scripts/landing.py-3102-    return factory._git_z(root, *args)
    plugins/factory/scripts/landing.py-3103-
    plugins/factory/scripts/landing.py-3104-
    plugins/factory/scripts/landing.py-3105-def _amend_record(
    plugins/factory/scripts/landing.py-3106-    root: Path, folder: Path, also: list[str] = (), message: str | None = None
    plugins/factory/scripts/landing.py-3107-) -> str | None:
    plugins/factory/scripts/landing.py-3108-    """The landing's own record (its gate, its review, a resolved conflict's marker, the run's
    plugins/factory/scripts/landing.py-3109-    costs), written after the change's commit, amended into that commit, so the change lands as

### Call 10

Command:
    sed -n 225,240p tests/test_modules.py; grep -n "def _git_z" -A12 plugins/factory/scripts/factory.py; sed -n 1567,1580p plugins/factory/scripts/factory.py
Exit: 0
Output:
    851-
    852-def _utf8_streams() -> None:
    853-    """Write UTF-8 to stdout and stderr whatever the console's code page, which on Windows has no
    854-    `■` or `→`. A stream that can't be reconfigured (a test's capture) is left as it is."""
    855-    for stream in (sys.stdout, sys.stderr):
    856-        with suppress(AttributeError, ValueError, OSError):
    def _base(root: Path) -> str | None:
        """The branch a change lands on: `[git] base` in the main checkout's `.sdlc/config.toml`
        (`main_checkout()`), never a change's worktree's, which would let a change pick whose policy
        governs it (367); else `main` when it exists. None when neither is a branch here."""
        return _base_tip(root)[0]


    def _base_tip(root: Path) -> tuple[str | None, str | None]:
        """`_base()`'s branch and its tip's commit id, which the same `rev-parse --verify` prints
        (388 R5); `(None, None)` when there is no base branch."""
        try:
            data = tomllib.loads((main_checkout(root) / SDLC_CONFIG).read_text(encoding="utf-8"))
        except (OSError, tomllib.TOMLDecodeError):
            data = {}

### Call 11

Command:
    sed -n 215,226p tests/test_modules.py; grep -n "TRAIN_NAMES" tests/test_modules.py | head
Exit: 0
Output:
        # `slot_free()` judges a read by; they stay beside the landing that runs checks unattended.
        "read_only_command",
        "_simple_commands",
        "_path_refusal",
    }

    # 500 R2: the train: its command, state, reading, tip gate and build, ejection, run loop and
    # resolve, every entry `landing.py` held for them before 500, and the names the spec adds.
    TRAIN_NAMES = {
        "cmd_train",
        "_train_fail",
        "_train_took_part",
    223:TRAIN_NAMES = {
    451:    "train": TRAIN_NAMES,
    610:        pytest.param(FACTORY_PY, TRAIN_PY, TRAIN_NAMES, id="train"),
    842:    test_the_named_code_lives_in_its_module(FACTORY_PY, TRAIN_PY, TRAIN_NAMES)
    843:    in_landing = TRAIN_NAMES & _defined(_tree(LANDING_PY))
    903:        pytest.param(TRAIN_PY, "train", TRAIN_NAMES, id="train"),

### Call 12

Command:
    git grep -n "leak" -- plugins/factory/README.md docs README.md plugins/factory/skills | head -30
Exit: 0
Output:
    docs/REFERENCE.md:813:nothing run (`Exit: leak`). `commands.bisect_check`, when you set it beside `check`, narrows a
    docs/REFERENCE.md:822:full (no reuse, no `land_rest`, no bisect, no leak), `land_remote` runs first, and where a prefix
    plugins/factory/README.md:418:  remainder, no bisect, no leak) runs that remote first when it pays, holding one agent slot at the landing's
    plugins/factory/README.md:443:  own worktree, for what the repo's leak scan refuses (a home path, a change cited by its bare
    plugins/factory/README.md:445:  (`Exit: leak`), naming each file and line, never the text, and `factory.py defuse NNN` rewrites
    plugins/factory/skills/land/SKILL.md:310:  leak`) while a change folder it covers holds a line the leak scan refuses: the record names each

### Call 13

Command:
    sed -n 805,816p docs/REFERENCE.md; sed -n 438,450p plugins/factory/README.md; sed -n 305,316p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
      own worktree, for what the repo's leak scan refuses (a home path, a change cited by its bare
      number, a term in the main checkout's `.sdlc/terms.local`): a hit is a red gate with nothing run
      (`Exit: leak`), naming each file and line, never the text, and `factory.py defuse NNN` rewrites
      them. A red gate, or one that
      changes the tree, starts no reviewer: the builder fixes it, at most twice a round, and a third
      red gate stops the change for you. Light runs are gated like full ones. The gate's command
      can't be changed by the change, but the script it runs (a `check.sh`) is in the change's tree:
      list it in `[review] sensitive` to have an edit to it reviewed at the full depth and named at
      never named for `check`: the train reuses that gate itself (`Exit: reused`, nothing run) and its
      reading says `gate_reused`, or, where the round ran `round_check`, names `gate` with `rest`, and
      `gate <NNN> --land` runs the base branch's `commands.land_rest`, what the round left out, in
      `check`'s place (`Scope: land_rest`). The change's commit then says how it was gated, `gate=` on
      its `Sdlc-Landed:` line. Every landing gate, a reused one too, is red with nothing run (`Exit:
      leak`) while a change folder it covers holds a line the leak scan refuses: the record names each
      file and line, and `factory.py defuse NNN` rewrites them.
    - **`build`**: `gate <NNN> --land --build`, the base branch's `[commands] build`, once at the
      stack's tip after its gate is green, when the base branch sets it and a change calls for it (a
      path matching its `build_when`, `build_when` unset or not a valid regex, or a `[review]
      sensitive` path), as `/sdlc:ship` runs it for a change built by hand; recorded in
      `.sdlc/work/NNN-slug/build/land-<n>.build.md`. Never bisected: a red build stops the train.

### Call 14

Command:
    grep -n "land_remote\|^def _repo\|^def _gated\|^def _ready\|^def _commit\|^def _begin\|^def _closes\|^def _move\|^def _file_an_idea\|TERMS_FILE\|terms.local" tests/test_train.py | head -30; grep -n "TERMS_FILE =" scripts/run_records.py
Exit: 0
Output:
    805:def _repo(tmp_path: Path, check: str | None = None) -> Path:
    823:def _ready(
    874:def _move(root: Path, n: int) -> None:
    947:def _begin(root: Path, capsys, by: str = "auto", *idents: str) -> dict:
    1272:def _closes(root: Path) -> dict[str, str]:
    2668:def _file_an_idea(root: Path, capsys, n: int) -> None:
    2741:def _commit(root: Path, paths: dict[str, str], subject: str) -> str:
    2984:def _committed_step(root: Path, name: str) -> dict:
    5108:def _gated(root: Path, capsys, slug: str = "aa", tracked: bool = True) -> Path:
    5553:    """572 R8: two changes, the base branch naming `land_remote`: the tip is gated once, by the
    5554:    remote, its attempt `Remote: land_remote`; its PASS covers the train, so the tip lands
    5557:    config = '[commands]\ncheck = "true"\nland_remote = "echo remote-said"\n'
    5566:    assert "Command: echo remote-said\nRemote: land_remote\nBuild: " in text, text
    5572:    """572 R8: three changes, `land_remote` red while change 2's file exists: that red is the
    5576:    by `land_remote` again, lands the two."""
    5579:        '[commands]\ncheck = "true"\nland_remote = "test ! -f bb.txt"\n'
    5600:    assert "Verdict: FAIL\nCommand: test ! -f bb.txt\nRemote: land_remote\n" in first, first
    5605:    assert tip.startswith("GATE: PASS") and "Remote: land_remote" in tip, "the new tip, remote"
    5645:               "c": ("FAIL", "", "land_remote")}  # fmt: skip
    3336:TERMS_FILE = Path(".sdlc", "terms.local")

### Call 15

Command:
    sed -n 800,875p tests/test_train.py; sed -n 5545,5575p tests/test_train.py; sed -n 3300,3345p scripts/run_records.py
Exit: 0
Output:
    # number as that number in `<` and `>`, and another machine's home as its placeholder. A record
    # quotes test output, and the tests' fixtures hold these shapes on purpose.
    DEFUSE = (
        (r"\bwork/\d{3,}\b(?!-)", lambda m: f"{m[0][:5]}<{m[0][5:]}>"),
        (r"/Users/[\w.-]+/", "/Users/<name>/"),
        (r"/home/[\w.-]+/", "/home/<name>/"),
        (r"~/[\w-]+/", "~/<dir>/"),
    )
    # The scan's own terms, in the main checkout's gitignored file, and the mark a record writes
    # for one.
    TERMS_FILE = Path(".sdlc", "terms.local")
    TERM_MARK = "<term>"


    # The queue for the slots (309). A step that waits leaves a ticket beside the slot locks: its
    # content in `TICKET_NAME` (change, level, dependents, pid, since, and its `kind` and `weight`, the
    # slots it waits to take, 355 R13) and its liveness in
    # `TICKET_LOCK`, a lock held on an open descriptor as a slot is, taken before the content is
    # written, so a ticket whose lock no process holds is a gate gone. A freed slot goes to the best
    # live ticket by `queue_order()`: level (`QUEUE_LEVELS`), then dependents, then the longest wait.

### Call 16

Command:
    sed -n 1,200p tests/test_nothing_local.py | grep -v "^\s*$" | head -120
Exit: 0
Output:
    def test_a_planted_citation_is_caught(tmp_path: Path) -> None:
        _repo(tmp_path)
        (tmp_path / "README.md").write_text("Moved here by work/<046>.\nSee work/001-x/.\n")
        assert forbidden(tmp_path) == ["README.md:1: Moved here by work/<046>."]
    def test_a_planted_home_path_is_caught_but_not_claude_s_own(tmp_path: Path) -> None:
        _repo(tmp_path)
        (tmp_path / "README.md").write_text(
            "Cloned to /Users/<name>/code/x.\n"
            "Cloned to /home/<name>/code/x.\n"
            "Cloned to ~/<dir>/x.\n"
            "The cache is ~/.claude/plugins/cache/.\n"
            "Say /Users/<name>/ for the reader's own.\n"
        )
        assert forbidden(tmp_path) == [
            "README.md:1: Cloned to /Users/<name>/code/x.",
            "README.md:2: Cloned to /home/<name>/code/x.",
            "README.md:3: Cloned to ~/<dir>/x.",
        ]
    def test_a_term_in_the_local_file_is_caught_and_the_file_is_not_read(tmp_path: Path) -> None:
        _repo(tmp_path)

### Call 17

Command:
    git grep -nIiE '\bwork/[0-9]{3,}\b|/Users/[A-Za-z0-9_.-]+/|/home/[A-Za-z0-9_.-]+/|~/[A-Za-z0-9_-]+/' -- . ':!.sdlc/work' | grep -v '\bwork/[0-9]\{3,\}-' | cut -c1-160 | head -30
Exit: 0
Output:
    tests/test_nothing_local.py:134:        "Cloned to /Users/<name>/code/x.\n"
    tests/test_nothing_local.py:135:        "Cloned to /home/<name>/code/x.\n"
    tests/test_nothing_local.py:136:        "Cloned to ~/<dir>/x.\n"
    tests/test_nothing_local.py:141:        "README.md:1: Cloned to /Users/<name>/code/x.",
    tests/test_nothing_local.py:142:        "README.md:2: Cloned to /home/<name>/code/x.",
    tests/test_nothing_local.py:143:        "README.md:3: Cloned to ~/<dir>/x.",
    tests/test_nothing_local.py:157:    (tmp_path / "README.md").write_text("It began with reopen drafts.\nCloned to ~/<dir>/x.\n")
    tests/test_nothing_local.py:159:    assert forbidden(tmp_path) == ["README.md:2: Cloned to ~/<dir>/x."]
    tests/test_nothing_local.py:169:    (reports / "result.json").write_text('{"cwd": "/Users/<name>/x"}\n', encoding="utf-8")
    tests/test_nothing_local.py:170:    (tmp_path / "new.md").write_text("Cloned to /Users/<name>/x.\n", encoding="utf-8")
    tests/test_nothing_local.py:171:    assert forbidden(tmp_path) == ["new.md:1: Cloned to /Users/<name>/x."]

### Call 18

Command:
    grep -n "538" plugins/factory/scripts/train.py | head -10; grep -n '"next": "' plugins/factory/scripts/train.py | head -30
Exit: 0
Output:
    282:    train's `commit` (538). A link is read as where it points, a directory (a nested repo) as its
    984:            return {"next": "stop", "reason": why}
    1006:        return {"next": "stop", "reason": _forged_reason(forged)}
    1024:        return {"next": "gate", "change": live[m - 1], "prefix": m, "of": m}
    1034:                "next": "stop",
    1040:        return {"next": "eject", "change": fault, "reason": reason, "prefix": red}
    1042:    return {"next": "gate", "change": live[p - 1], "prefix": p, "of": m, "green": green, "red": red}
    1081:        return {"next": "stop", "reason": _forged_reason(forged)}
    1094:            return {"next": "build", "change": tip}
    1096:            return {"next": "stop", "reason": why}
    1102:    return {"next": "stop", "reason": (
    1969:    return {"next": "wait", "change": name, "cause": None, "pr": pr, "reason": reason,
    2083:                "next": "cancel", "change": None, "cause": None,
    2091:                "next": "train", "change": None, "cause": None,

### Call 19

Command:
    grep -n "def work_rel" -A8 plugins/factory/scripts/factory.py; sed -n 320,340p plugins/factory/scripts/train.py
Exit: 0
Output:
        unless that print has changed since, and the rest of the train goes on (R8)."""
        named = train_names(root, folder)
        if named is None:
            return
        state, mine = named
        mine.update(failed=why, failed_print=_worktree_print(root, folder),
                    failed_in_rebase=factory._rebasing(root), retried=None)  # fmt: skip
        write_train(root, state)


    def _stacked_now(root: Path, folder: Path, state: dict, mine: dict) -> None:
        """A stack that finished: the change sits on what it was stacking onto."""
        mine["on"], mine["stacking"] = mine["stacking"], None
        mine["stacked"] = factory._git(root, "rev-parse", "HEAD")
        write_train(root, state)


    def _tree_changed(root: Path, a: str, b: str, name: str | None = None) -> bool:
        """Whether commits `a` and `b` differ outside `.sdlc/work/`: a fix amended into a stacked
        change, which what is above it must re-stack on; never the records, nor the `Close` commits'

### Call 20

Command:
    sed -n 5100,5140p tests/test_train.py; grep -n "^def _landed_gate_text\|^def _gate_field" -A8 tests/test_train.py
Exit: 0
Output:
        return line[len("Worktree: ") :]


    def _gate_named(root: Path, capsys) -> tuple[list[dict], dict]:
        """The train driven up to the first step past committing and stacking: the readings, and the
    5299:def _gate_field(root: Path, name: str) -> str | None:
    5300-    """The `gate=` field on landed change `name`'s `Sdlc-Landed:` line (484 R11)."""
    5301-    body = _git(root, "log", "-1", "--format=%B", _closes(root)[name])
    5302-    return sdlc.metrics.parse_trailers(body)["landed"].get("gate")
    5303-
    5304-
    5305:def _landed_gate_text(root: Path, name: str) -> str:
    5306-    own = _closes(root)[name]
    5307-    return _git(root, "show", f"{own}:.sdlc/work/{name}/build/land-1.gate.md")
    5308-
    5309-
    5310-@needs_uv
    5311-def test_a_round_scope_reuse_runs_land_rest(tmp_path, capsys) -> None:
    5312-    """484 R4, R6: a train of one past an `inbox-commit`, its round gate a round check whose
    5313-    changed paths' digest the landing's own list matches, with `land_rest` set: the train names

### Call 21

Command:
    uv run --group dev pytest -q tests/test_train.py -k test_a_term_in_a_pushed_file 2>&1 | tail -15
Exit: 0
Output:
            tree = _ready(root, "aa", {"docs/guide.md": f"# Guide\n{line}"})
            _begin(root, capsys)
            readings = drive_train(factory, root, capsys)
            if held == "clean":
                assert readings[-1]["landed"] == [tree.name], readings[-1]
                assert "Remote: land_remote" in _landed_gate_text(root, tree.name)
                return
    >       [eject] = [r for r in readings if r["next"] == "eject"]
            ^^^^^^^
    E       ValueError: not enough values to unpack (expected 1, got 0)

    tests/test_train.py:5483: ValueError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_term_in_a_pushed_file_is_a_red_landing_gate[term]
    1 failed, 1 passed, 384 deselected in 3.65s

### Call 22

Command:
    uv run --group dev pytest -q tests/test_train.py -k "test_a_term_in_a_pushed_file or leak" 2>&1 | tail -15
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed, 380 deselected in 9.36s

### Call 23

Command:
    uv run --group dev pytest -q tests/test_modules.py tests/test_factory_gate.py -k "leak or modules or named or module" -n 4 2>&1 | tail -15
Exit: 0
Output:
        def train_live(state: dict) -> list[str]:
            """The changes still in the train, in its order: neither ejected nor landed."""
            member_state = factory.run_records.member_state
    >       return [n for n in state["order"] if member_state(state, n) == "live"]
                               ^^^^^^^^^^^^^^
    E       KeyError: 'order'

    plugins/factory/scripts/train.py:251: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[train]
    FAILED tests/test_factory_gate.py::test_land_remote_runs_only_where_a_landing_runs_check[leak]
    FAILED tests/test_factory_gate.py::test_bisect_remote_runs_only_where_bisect_check_would[leak]
    FAILED tests/test_factory_gate.py::test_nothing_is_weighed_without_a_remote_to_run[leak]
    4 failed, 203 passed in 10.21s

### Call 24

Command:
    python3 - <<'EOF'
    import re,pathlib
    p=pathlib.Path("tests/test_factory_gate.py"); t=p.read_text()
    old='    monkeypatch.setattr(factory.train, "leak_lines", lambda root, folder: list(leaks))\n'
    new='    monkeypatch.setattr(factory.train, "leak_scan", lambda root, folder: (list(leaks), []))\n'
    assert t.count(old)==1; p.write_text(t.replace(old,new))
    p=pathlib.Path("tests/test_modules.py"); t=p.read_text()
    old='    "leak_lines",\n'
    new='    "leak_lines",\n    # 594: the scan apart, the change folders and the files the landing pushes, which `gate\n    # --land` words apart.\n    "leak_scan",\n'
    assert t.count(old)==1; p.write_text(t.replace(old,new))
    EOF
    uv run --group dev pytest -q tests/test_modules.py tests/test_factory_gate.py -k "leak or modules or named or module" -n 4 2>&1 | tail -15
Exit: 0
Output:
            should_move = []
            for name, node in _functions(script_tree).items():
                if name not in called_by_module or name in called_beside:
                    continue
                rest = [n for n in script_tree.body if n is not node]
                if not any(name in _named(n) for n in rest):
                    should_move.append(name)
    >       assert not should_move, f"only {module.name} calls these; they should move: {should_move}"
    E       AssertionError: only train.py calls these; they should move: ['term_lines']
    E       assert not ['term_lines']

    tests/test_modules.py:1349: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[train]
    1 failed, 206 passed in 9.89s

### Call 25

Command:
    grep -n "^import\|^from" plugins/factory/scripts/train.py | head; sed -i '' 's/test_modules.py:x//' /dev/null; python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("plugins/factory/scripts/train.py"); t=p.read_text()
    p.write_text(t)
    EOF
    grep -n "pushed_leaks\|term_lines" plugins/factory/scripts/*.py tests/*.py
Exit: 0
Output:
    52:from __future__ import annotations
    54:import hashlib
    55:import json
    56:import os
    57:import re
    58:import shlex
    59:import subprocess
    60:import sys
    61:import tempfile
    62:import time
    sed: /dev/null: in-place editing only works for regular files
    plugins/factory/scripts/train.py:1394:    outside them (`pushed_leaks()`)."""
    plugins/factory/scripts/train.py:1395:    return _folder_leaks(root, folder), pushed_leaks(root)
    plugins/factory/scripts/train.py:1398:def pushed_leaks(root: Path) -> list[str]:
    [This command modified 1 file you've previously read: plugins/factory/scripts/train.py. Call Read before editing.]

### Call 26

Command:
    uv run --group dev ruff check plugins/factory/scripts/train.py plugins/factory/scripts/factory.py tests/test_train.py tests/test_modules.py tests/test_factory_gate.py && uv run --group dev ruff format --check plugins/factory/scripts/train.py plugins/factory/scripts/factory.py tests/test_train.py tests/test_modules.py tests/test_factory_gate.py; uv run --group dev pytest -q tests/test_modules.py tests/test_factory_gate.py tests/test_train_lifecycle.py tests/test_windows.py -n 6 2>&1 | tail -5; uv run --group dev pytest -q tests/test_train.py -k "test_a_term_in_a_pushed_file or leak" 2>&1 | tail -3
Exit: 0
Output:
    All checks passed!
    5 files already formatted

    tests/test_train_lifecycle.py:869: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train_lifecycle.py::test_no_reader_of_either_state_is_left_out
    1 failed, 846 passed in 26.26s
    ......                                                                   [100%]
    6 passed, 380 deselected in 9.09s

### Call 27

Command:
    uv run --group dev pytest -q tests/test_train_lifecycle.py -k test_no_reader_of_either_state_is_left_out 2>&1 | grep -E "^E" | head; sed -n 830,870p tests/test_train_lifecycle.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_no_reader_of_either_state_is_left_out() -> None:
        """R9: every function in the scripts that reads the train's state or a change's in it is
        listed, and none that no longer does. The finder is shown to catch a sample."""
        sample = (
            "def asked(root):\n    return factory.read_train(root)\n"
            "def carded(card):\n    return card.get('loop_idle')\n"
            "def taken(state):\n    return state['ejected']\n"
            "def other(state):\n    return state['order']\n"
        )
        assert lifecycles.found_in("train", sample, _reads) == {
            "train.asked", "train.carded", "train.taken"
        }  # fmt: skip
        assert "landing.taken" not in lifecycles.found_in("landing", sample, _reads)
        left = lifecycles.unlisted(
            lifecycles.found_in_scripts(_reads), TRAIN_READERS, MEMBER_READERS, PASSES_ON, SCHEDULES
        )
        assert not left, left

### Call 28

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("plugins/factory/scripts/train.py"); t=p.read_text()
    old_call='''    outside them (`pushed_leaks()`)."""
        return _folder_leaks(root, folder), pushed_leaks(root)
    '''
    body_start=t.index('def _folder_leaks(')
    body_end=t.index('factory.forbidden_lines(f, root)]\n', body_start)+len('factory.forbidden_lines(f, root)]\n')
    body=t[body_start:body_end]
    inner=body.split('"""`leak_scan()`\'s change-folder half."""\n',1)[1]
    inner=inner.replace('    return [f"{f.name}/{line}" for f in folders for line in factory.forbidden_lines(f, root)]\n',
     '    in_folders = [f"{f.name}/{line}" for f in folders for line in factory.forbidden_lines(f, root)]\n    return in_folders, pushed_leaks(root)\n')
    new_call='    outside them (`pushed_leaks()`)."""\n'+inner
    assert t.count(old_call)==1
    t=t.replace(old_call,new_call)
    t=t.replace("\n\n"+body,"\n")
    p.write_text(t)
    p=pathlib.Path("tests/test_train_lifecycle.py"); t=p.read_text()
    old='''    return factory.train.leak_lines(root, _folder(root))'''
    new='''    return factory.train.leak_scan(root, _folder(root))[0]'''
    assert t.count(old)==1; t=t.replace(old,new)
    old='''    "train.leak_lines": ('''
    assert t.count(old)==1; t=t.replace(old,'''    "train.leak_scan": (''')
    p.write_text(t)
    EOF
    sed -n 1380,1440p plugins/factory/scripts/train.py; git diff --stat
Exit: 0
Output:
        for rel in sorted(paths):
            try:
                lines = (root / rel).read_text(encoding="utf-8").splitlines()
            except (OSError, UnicodeDecodeError):
                continue
            found += [f"{rel}:{n}" for n, line in enumerate(lines, 1) if pattern.search(line)]
        return found



    def _reuse_gate(tree: Path, name: str, stacked: str, found: dict) -> str | None:
        """Append a reused PASS to change `name`'s landing gate record, on its stacked commit, naming
        the round attempt it stands on (484 R3), vouched before it is written, as `_reuse_build()`
     plugins/factory/scripts/factory.py | 39 ++++++++++++++++++---------
     plugins/factory/scripts/train.py   | 54 +++++++++++++++++++++++++++++++++-----
     tests/test_factory_gate.py         |  2 +-
     tests/test_modules.py              |  3 +++
     tests/test_train.py                | 35 ++++++++++++++++++++++++
     tests/test_train_lifecycle.py      |  4 +--
     6 files changed, 114 insertions(+), 23 deletions(-)

### Call 29

Command:
    uv run --group dev ruff format plugins/factory/scripts/train.py && uv run --group dev ruff check plugins/factory/scripts tests && uv run --group dev pytest -q tests/test_modules.py tests/test_factory_gate.py tests/test_train_lifecycle.py tests/test_windows.py tests/test_evidence_record.py -n 6 2>&1 | tail -3; uv run --group dev pytest -q tests/test_train.py -k "test_a_term_in_a_pushed_file or leak" 2>&1 | tail -3
Exit: 0
Output:
    1 file reformatted
    All checks passed!
    ........................................................................ [ 96%]
    .............................                                            [100%]
    965 passed in 29.64s
    ......                                                                   [100%]
    6 passed, 380 deselected in 9.13s
    [This command modified 1 file you've previously read: plugins/factory/scripts/train.py. Call Read before editing.]

### Call 30

Command:
    uv run --group dev pytest -q "tests/test_train.py::test_a_term_in_a_pushed_file_is_a_red_landing_gate[term]" 2>&1 | grep -E "^E|passed|failed" | head -5
Exit: 0
Output:
    E       ValueError: not enough values to unpack (expected 1, got 0)
    1 failed in 1.49s

### Call 31

Command:
    uv run --group dev pytest -q "tests/test_train.py::test_a_term_in_a_pushed_file_is_a_red_landing_gate[term]" 2>&1 | grep -E "^E|passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: [{'under_way': True, 'next': 'commit', 'change': '001-aa', 'worktree': '/private/var/folders/77/7hp7dyv131s3j_278136t8...le_i0/host/.claude/worktrees/001-aa', ...}, {'under_way': True, 'next': 'done', 'change': None,
    E       assert [] == ['001-aa']
    E

### Call 32

Command:
    uv run --group dev pytest -q "tests/test_train.py::test_a_term_in_a_pushed_file_is_a_red_landing_gate[term]" 2>&1 | grep -E "^E|passed|failed" | head -3 | cut -c1-200
Exit: 0
Output:
    E       AssertionError: GATE: FAIL
    E
    E         ## Attempt 1

### Call 33

Command:
    uv run --group dev pytest -q "tests/test_train.py::test_a_term_in_a_pushed_file_is_a_red_landing_gate" 2>&1 | tail -1; git diff --stat
Exit: 0
Output:
    2 passed in 2.54s
     plugins/factory/scripts/factory.py | 39 ++++++++++++++++++----------
     plugins/factory/scripts/train.py   | 53 +++++++++++++++++++++++++++++++++-----
     tests/test_factory_gate.py         |  2 +-
     tests/test_modules.py              |  3 +++
     tests/test_train.py                | 36 ++++++++++++++++++++++++++
     tests/test_train_lifecycle.py      |  4 +--
     6 files changed, 114 insertions(+), 23 deletions(-)

### Call 34

Command:
    python3 - <<'EOF'
    import pathlib
    def rep(path, old, new):
        p=pathlib.Path(path); t=p.read_text(); assert t.count(old)==1,(path,old); p.write_text(t.replace(old,new))
    rep("docs/REFERENCE.md",
    """its bare number and a term in the main checkout's `.sdlc/terms.local`, and is red on a hit, with
    nothing run (`Exit: leak`).""",
    """its bare number and a term in the main checkout's `.sdlc/terms.local`, and every tracked file
    the landing adds or changes outside them for a term, so a gate run where the terms aren't (a
    remote one) can't push one, and is red on a hit, with nothing run (`Exit: leak`).""")
    rep("plugins/factory/README.md",
    """  number, a term in the main checkout's `.sdlc/terms.local`): a hit is a red gate with nothing run
      (`Exit: leak`), naming each file and line, never the text, and `factory.py defuse NNN` rewrites
      them.""",
    """  number, a term in the main checkout's `.sdlc/terms.local`), and every tracked file the landing
      adds or changes outside the folders for a term, since a remote gate runs where the terms
      aren't: a hit is a red gate with nothing run (`Exit: leak`), naming each file and line, never
      the text. `factory.py defuse NNN` rewrites a folder's lines; a term in the change's code or
      docs is its builder's to take out.""")
    rep("plugins/factory/skills/land/SKILL.md",
    """  leak`) while a change folder it covers holds a line the leak scan refuses: the record names each
      file and line, and `factory.py defuse NNN` rewrites them.""",
    """  leak`) while a change folder it covers holds a line the leak scan refuses, or a file it pushes
      outside them holds a term of `.sdlc/terms.local`: the record names each file and line, and
      `factory.py defuse NNN` rewrites a folder's; a term in the code or docs is the builder's to fix.""")
    EOF
    git diff docs plugins/factory/README.md plugins/factory/skills | head -60
Exit: 0
Output:
    +  docs is its builder's to take out. A red gate, or one that
       changes the tree, starts no reviewer: the builder fixes it, at most twice a round, and a third
       red gate stops the change for you. Light runs are gated like full ones. The gate's command
       can't be changed by the change, but the script it runs (a `check.sh`) is in the change's tree:
    diff --git a/plugins/factory/skills/land/SKILL.md b/plugins/factory/skills/land/SKILL.md
    index 88099c95..dbfa3cf6 100644
    --- a/plugins/factory/skills/land/SKILL.md
    +++ b/plugins/factory/skills/land/SKILL.md
    @@ -307,8 +307,9 @@ commands, and only one loop runs at a time (the run lock). The steps:
       `gate <NNN> --land` runs the base branch's `commands.land_rest`, what the round left out, in
       `check`'s place (`Scope: land_rest`). The change's commit then says how it was gated, `gate=` on
       its `Sdlc-Landed:` line. Every landing gate, a reused one too, is red with nothing run (`Exit:
    -  leak`) while a change folder it covers holds a line the leak scan refuses: the record names each
    -  file and line, and `factory.py defuse NNN` rewrites them.
    +  leak`) while a change folder it covers holds a line the leak scan refuses, or a file it pushes
    +  outside them holds a term of `.sdlc/terms.local`: the record names each file and line, and
    +  `factory.py defuse NNN` rewrites a folder's; a term in the code or docs is the builder's to fix.
     - **`build`**: `gate <NNN> --land --build`, the base branch's `[commands] build`, once at the
       stack's tip after its gate is green, when the base branch sets it and a change calls for it (a
       path matching its `build_when`, `build_when` unset or not a valid regex, or a `[review]

### Call 35

Command:
    git grep -n "leak_lines\|close would push\|leak scan" -- docs README.md plugins scripts tests .sdlc/*.md AGENTS.md | grep -v "^tests/test_train.py:54" | cut -c1-170
Exit: 0
Output:
    plugins/factory/README.md:443:  own worktree, for what the repo's leak scan refuses (a home path, a change cited by its bare
    plugins/factory/scripts/factory.py:6533:    """A landing gate's output for the lines the leak scan refuses (`train.leak_scan()`, 484 D6,
    plugins/factory/scripts/factory.py:6537:    parts = ["gate: not run: the leak scan refuses lines the landing would push\n"]
    plugins/factory/scripts/factory.py:6541:            "in the change folders close would push (a home path, a change cited by its bare "
    plugins/factory/scripts/train.py:957:    in `check`'s place. Each reuse settles a prefix, so the loop ends. A folder the leak scan
    plugins/factory/scripts/train.py:958:    refuses (`leak_lines()`, 484 D6) is never reused: its `gate` is named, and is red. A prefix
    plugins/factory/scripts/train.py:976:        if found["scope"] == "full" and leak_lines(tree, tree / factory.work_rel(tree) / name):
    plugins/factory/scripts/train.py:1380:def leak_lines(root: Path, folder: Path) -> list[str]:
    plugins/factory/scripts/train.py:1389:    """The lines the repo's leak scan refuses at a landing gate in checkout `root`, apart, the
    plugins/factory/skills/land/SKILL.md:310:  leak`) while a change folder it covers holds a line the leak scan refuses, or a file it pushes
    tests/test_modules.py:267:    "leak_lines",

### Call 36

Command:
    sed -n 955,960p plugins/factory/scripts/train.py
Exit: 0
Output:
        (`_reuse_gate()`), read back as the prefix's verdict, and the step named again; a round-scope
        one, when `land_rest_for()` gives one, names it in the step's `rest`, which `gate --land` runs
        in `check`'s place. Each reuse settles a prefix, so the loop ends. A folder the leak scan
        refuses (`leak_lines()`, 484 D6) is never reused: its `gate` is named, and is red. A prefix
        the reuse rules leave to run, below a red tip, names in `bisect` the `bisect_check` that
        `gate --land` runs there in `check`'s place, when `bisect_for()` gives one (564 R3)."""

### Call 37

Command:
    uv run --group dev ruff format --check . && uv run --group dev ruff check .
Exit: 0
Output:
    490 files already formatted
    All checks passed!

### Call 38

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 594 2>&1 | tail -15
Exit: 0
Output:
    remote-gate-time 86.036 tests/test_record_pull_request.py
    remote-gate-time 3.978 tests/test_registry.py
    remote-gate-time 16.221 tests/test_remote_gate.py
    remote-gate-time 12.096 tests/test_retro_hosts.py
    remote-gate-time 3.687 tests/test_setup_lifecycle.py
    remote-gate-time 0.742 tests/test_ship_ledger.py
    remote-gate-time 0.783 tests/test_short_questions.py
    remote-gate-time 19.117 tests/test_skills.py
    remote-gate-time 2.349 tests/test_status.py
    remote-gate-time 7.704 tests/test_surface.py
    remote-gate-time 10.151 tests/test_train_lifecycle.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets - AssertionError: sdlc-factory:land's SKILL.md is 33103 bytes, past its 33000
    Remote gate red (red at gate (4): pytest): run 51896531601

### Call 39

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("plugins/factory/skills/land/SKILL.md"); t=p.read_text()
    old="""  leak`) while a change folder it covers holds a line the leak scan refuses, or a file it pushes
      outside them holds a term of `.sdlc/terms.local`: the record names each file and line, and
      `factory.py defuse NNN` rewrites a folder's; a term in the code or docs is the builder's to fix."""
    new="""  leak`) while a change folder it covers, or a file it pushes, holds a line the leak scan refuses:
      the record names each file and line, and `factory.py defuse NNN` rewrites a folder's."""
    assert t.count(old)==1; t=t.replace(old,new); p.write_text(t); print(len(t.encode()))
    EOF
    git diff plugins/factory/skills
Exit: 0
Output:
    33001
    diff --git a/plugins/factory/skills/land/SKILL.md b/plugins/factory/skills/land/SKILL.md
    index 88099c95..19d6e0d8 100644
    --- a/plugins/factory/skills/land/SKILL.md
    +++ b/plugins/factory/skills/land/SKILL.md
    @@ -307,8 +307,8 @@ commands, and only one loop runs at a time (the run lock). The steps:
       `gate <NNN> --land` runs the base branch's `commands.land_rest`, what the round left out, in
       `check`'s place (`Scope: land_rest`). The change's commit then says how it was gated, `gate=` on
       its `Sdlc-Landed:` line. Every landing gate, a reused one too, is red with nothing run (`Exit:
    -  leak`) while a change folder it covers holds a line the leak scan refuses: the record names each
    -  file and line, and `factory.py defuse NNN` rewrites them.
    +  leak`) while a change folder it covers, or a file it pushes, holds a line the leak scan refuses:
    +  the record names each file and line, and `factory.py defuse NNN` rewrites a folder's.
     - **`build`**: `gate <NNN> --land --build`, the base branch's `[commands] build`, once at the
       stack's tip after its gate is green, when the base branch sets it and a change calls for it (a
       path matching its `build_when`, `build_when` unset or not a valid regex, or a `[review]

### Call 40

Command:
    wc -c plugins/factory/skills/land/SKILL.md && uv run --group dev pytest -q tests/test_skills.py -k budgets
Exit: 0
Output:
       32999 plugins/factory/skills/land/SKILL.md
    ..                                                                       [100%]
    2 passed, 642 deselected in 40.12s

### Call 41

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 594 > /tmp/594-check.log 2>&1; echo "exit $?"; tail -4 /tmp/594-check.log
Exit: 0
Output:
    exit 0

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 42

Command:
    uv run --group dev pytest -q tests/test_train.py -k "test_a_term_in_a_pushed_file or leak"
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed, 380 deselected in 8.89s

### Call 43

Command:
    git grep -n "leak scan" -- docs README.md plugins/factory/README.md plugins/factory/skills
Exit: 0
Output:
    plugins/factory/README.md:443:  own worktree, for what the repo's leak scan refuses (a home path, a change cited by its bare
    plugins/factory/skills/land/SKILL.md:310:  leak`) while a change folder it covers or a file it pushes holds a line the leak scan refuses:

### Call 44

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 594
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/594-landing-scans-every-pushed-file/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

