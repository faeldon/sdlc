# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: aefd3664-b40b-4516-b031-aee2168df50b
Task: build

### Call 1

Command:
    ls .sdlc/work/679-*/ && cat .sdlc/work/679-*/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Open questions

    None.

    ## Approach

    Tell the two cases apart where the base's `land` is read. One way: a small reader beside
    `_config_at()` that returns the config, or a refusal string when the ref exists and its config
    won't parse; `_base_land()` and `_through_pr()` use it. In `_through_pr()` an unparsable config
    appends a refusal and returns True, as an unknown `land` value does today, so close stops in
    `_close_pr()`'s refusals before any write. Each `_base_land()` caller that chooses a route adds the
    refusal to its own list (`cmd_release` already refuses a working-tree config that won't parse;
    this is the committed one). Write the tests first: break the committed TOML on a `pr` repo and
    assert close, `close --check`, release and one record command refuse and move nothing. Then check
    `plugins/factory/scripts/landing.py`'s `through_pr()` for the same fallback and fix it the same
    way if it has it.
    ?? .sdlc/work/679-broken-base-config-refuses-a-landing/
    f4c53204 Status shows its seed counts whenever a seed is in progress
    453adaf5 File 2026-12-30-10
    c1fdf2a6 File 2026-12-30-3, 2026-12-30-4, 2026-12-30-5, 2026-12-30-6, 2026-12-30-7, 2026-12-30-8

### Call 2

Command:
    grep -n "_config_at\|_base_land\|def _through_pr\|through_pr" scripts/*.py plugins/factory/scripts/*.py | grep -v "^.*#" | head -80
Exit: 0
Stages: 0 0 0
Output:
    scripts/sdlc.py:2376:    cfg = (_config_at(home, f"refs/heads/{trunk}") if trunk else None) or CONFIG_KEYS
    scripts/sdlc.py:3879:    base = _config_at(home, f"refs/heads/{cfg['git']['base']}")
    scripts/sdlc.py:5070:    commands = (_config_at(home, f"refs/heads/{trunk}") or {}).get("commands", {})
    scripts/sdlc.py:6374:    cfg = _config_at(home, f"refs/heads/{trunk}")
    scripts/sdlc.py:6941:    (`_config_at()`), so a change can't add, drop or reword its own (313 R4), and the `commit`
    scripts/sdlc.py:6946:    cfg = _config_at(home, commit) if commit else None
    scripts/sdlc.py:11358:    land, in_flight = _base_land(home, cfg), release_proposal(home) is not None
    scripts/sdlc.py:11547:    through_pr = bool(trunk) and _base_land(home, cfg) == "pr"
    scripts/sdlc.py:11548:    return through_pr and _pushed(home, cfg["release"]["remote"], f"refs/heads/{trunk}")
    scripts/sdlc.py:11885:    """The settings the base branch's commit holds (`_config_at()`), over the defaults; the
    scripts/sdlc.py:12231:    land = report["land"] = _base_land(home, cfg)
    scripts/sdlc.py:16418:    land, in_flight = _base_land(home, cfg), "setup" in record_proposals(home)
    plugins/factory/scripts/autopilot.py:2276:    pr = factory.landing.through_pr(main)
    plugins/factory/scripts/landing.py:51:Where the base branch's committed `[git] land` is `"pr"` (`through_pr()`, 555), `land-check` and
    plugins/factory/scripts/landing.py:1327:def through_pr(root: Path) -> bool:
    plugins/factory/scripts/landing.py:1346:    """Where the base branch lands through pull requests (`through_pr()`), each prerequisite
    plugins/factory/scripts/landing.py:1350:    if not through_pr(root):
    plugins/factory/scripts/landing.py:1898:    requests, `through_pr()`), it opens `Propose` and ends with each change proposed one at a
    plugins/factory/scripts/landing.py:2219:        pr = through_pr(root)
    plugins/factory/scripts/landing.py:3593:    pr = through_pr(root)

### Call 3

Command:
    sed -n 770,815p scripts/sdlc.py; sed -n 2200,2245p scripts/closing.py; sed -n 3560,3580p scripts/closing.py; sed -n 1315,1345p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def through_pr(root: Path) -> bool:
        """Whether the base branch's committed config says `[git] land = "pr"` (555): read at the
        branch, as close reads it, so neither the main checkout's own edit nor a change decides it; a
        config that won't parse is every other reading's to say. A change's own close may still go
        the other way (R17): `land --close` follows close's report."""
        base = factory._base(root)
        text = factory._git(root, "show", f"{base}:{factory.SDLC_CONFIG.as_posix()}") if base else None
        try:
            git = tomllib.loads(text or "").get("git")
        except tomllib.TOMLDecodeError:
            return False
        return isinstance(git, dict) and git.get("land") == "pr"


    # What a prerequisite `sdlc.py pr-check` doesn't find `met` refuses (555 R2, R8), with its way on.
    PR_UNMET = "pr-check: {name} is {state}: {do}"


    def pr_refusals(root: Path) -> list[str]:

### Call 4

Command:
    sed -n 11335,11400p scripts/sdlc.py; echo ----; sed -n 11530,11552p scripts/sdlc.py; echo ----; sed -n 12200,12260p scripts/sdlc.py; echo ----; sed -n 16395,16440p scripts/sdlc.py; echo ---; sed -n 8545,8590p scripts/retro.py
Exit: 0
Output:
            read = ((draft_at, answers), (felt_at, experience))
            r.drafts = [p for p, said in read if said is not None]
            # --from's register is written as a hand edit would be, so the report counts its entries
            # and the commit takes it; the record puts it back once its commit is kept, as it does
            # the direction doc, and removes the edit file with the drafts.
            put_back = None
            if source is not None and not check_only and not refusals:
                put_back, why = register.write(home, plan)
                if why:
                    refusals.append(f"the register wasn't written: {why}")
                    return emit(1)
                r.seeds = _seeds_line(register, plan, source)
                r.paths = sorted({*r.paths, *held})
                edits = (home / sdlc.REGISTER_EDITS).resolve()
                if source.resolve().is_relative_to(edits):
                    r.drafts.append(source.resolve().relative_to(home.resolve()).as_posix())
            unfit = refusals[len(here) :]
            report.update(refusals=[], paths=[*r.paths, report_at] if r.paths else [])
            try:
                code = sdlc.closing._record_pr(r, here, unfit)

### Call 5

Command:
    sed -n 11880,11900p scripts/sdlc.py; grep -n "_drops_apart\|_tag_may_trail\|def cmd_publish\|def _close_pr\b\|def _close_pr(" scripts/*.py; grep -n "def cmd_setup_commit\|def cmd_register_move\|def cmd_retro_commit" scripts/*.py
Exit: 0
Output:
        key = (home.resolve(), trunk)
        if key not in _BASE_CONFIGS:
            cfg = {section: dict(keys) for section, keys in CONFIG_KEYS.items()}
            # One `show`: no branch and no config there are both the defaults, as `_config_at()` has.
            text = _git(home, "show", f"refs/heads/{trunk}:{HOST_DIR}/config.toml") if trunk else None
            try:
                _apply_config(cfg, tomllib.loads(text or ""))
    scripts/closing.py:1345:        self.apart = False  # a drop with no commit on the base branch (554), `_drops_apart()`'s
    scripts/closing.py:2218:    c.apart = c.kind == "dropped" and _drops_apart(main, c.cfg, branch)
    scripts/closing.py:2246:def _close_pr(c: _Close) -> int:
    scripts/closing.py:3570:def _drops_apart(main: Path, cfg: dict, branch: str) -> bool:
    scripts/sdlc.py:8272:    if closing._drops_apart(home, cfg, name):
    scripts/sdlc.py:11542:def _tag_may_trail(home: Path, cfg: dict) -> bool:
    scripts/sdlc.py:11558:    `may_trail` (`_tag_may_trail()`)."""
    scripts/sdlc.py:11591:def cmd_publish(root: Path, check_only: bool = False) -> int:
    scripts/sdlc.py:11597:    land through a pull request and the remote's is there too (`_tag_may_trail()`). With no
    scripts/sdlc.py:11625:    may_trail = versioned and _tag_may_trail(home, cfg)
    scripts/retro.py:8447:def cmd_retro_commit(
    scripts/sdlc.py:12179:def cmd_register_move(
    scripts/sdlc.py:16357:def cmd_setup_commit(

### Call 6

Command:
    sed -n 8255,8290p scripts/sdlc.py; echo ----; sed -n 11591,11640p scripts/sdlc.py; echo ---; sed -n 2246,2300p scripts/closing.py
Exit: 0
Output:
        if c.state == "stale" and not shifted:
            # Stale only because close's own push or text was left unfinished (588): what a rerun
            # finishes as the yes already saw it, which a resuming landing train may go on to.
            c.report["unfinished"] = True
        if c.answer:
            c.report["pr"] = {k: v for k, v in c.answer.items() if k not in ("state", "head", "sha")}
        if c.tidy and c.state != "merged":
            return _refuse(c, f"--unrecorded: {c.branch}'s pull request is {c.state}, not merged")
        if c.check_only:
            return _check_pr(c)
        table = sdlc.run_records.PROPOSAL_LIFECYCLE
        if c.state is None or c.state in table["refreshes"]:
            return _propose(c)
        if c.state in table["finishes"]:
            return _finish(c)
        return _wait(c) if c.state == "proposed" else _say_closed(c)


    def _refuse(c: _Close, *why: str) -> int:
        """Close's report with each `why` refused, and exit 1."""

### Call 7

Command:
    sed -n 11640,11720p scripts/sdlc.py | grep -n "land\|may_trail\|refus" ; grep -n "def _config_refusal\|BASE_REF =" scripts/sdlc.py
Exit: 0
Output:
    5:            refusals.append(problem)
    12:            refusals.append(f"no tag {tag}: run /sdlc:release first")
    14:              and not (may_trail and _holds(home, trunk, tagged))
    16:            # Once the tag is on the remote, what follows it is landed work, pushed alone.
    17:            refusals.append(
    22:        refusals.append(f"no remote {remote!r}: set release.remote")
    26:            refusals.append(problem)
    30:    if refusals:
    10240:BASE_REF = "refs/sdlc/base/"

### Call 8

Command:
    grep -n "won't parse\|TOMLDecodeError" plugins/factory/scripts/*.py | head -30; grep -rn "through_pr" tests/ plugins/factory/tests 2>/dev/null | head
Exit: 0
Stages: 2 0
Output:
    plugins/factory/scripts/landing.py:1330:    config that won't parse is every other reading's to say. A change's own close may still go
    plugins/factory/scripts/landing.py:1336:    except tomllib.TOMLDecodeError:
    plugins/factory/scripts/landing.py:1396:    change's (R2). The second value is where a config that won't parse is (`the fork`, the base
    plugins/factory/scripts/landing.py:1421:        except tomllib.TOMLDecodeError:
    plugins/factory/scripts/landing.py:1689:    config sets (`close_keys_set()`, 452 R1) are one `commands` signal, a config that won't parse
    plugins/factory/scripts/machine_pool.py:1012:    (`/proc/meminfo`) or `win32` (the memory load, as text). None for anything that won't parse,
    plugins/factory/scripts/machine_pool.py:1088:    None for text that won't parse, a has of 0, and any other `system`. Pure."""
    plugins/factory/scripts/machine_pool.py:1183:    control characters dropped, cut to `PROCESS_NAME_CUT`. A line that won't parse is skipped;
    plugins/factory/scripts/machine_pool.py:1286:    more. None for text that won't parse. Pure."""
    plugins/factory/scripts/run_state.py:557:    [] with no record, or one the ledger doesn't vouch for; a line that won't parse is skipped."""
    plugins/factory/scripts/tuning.py:106:    won't parse: no value read from it could be trusted."""
    tests/test_train_lifecycle.py:255:                _through_pr(root, patched, way)
    tests/test_train_lifecycle.py:263:def _through_pr(root: Path, patched, way: str) -> None:
    tests/test_train_lifecycle.py:267:    patched.setattr(factory.landing, "through_pr", lambda root: True)
    tests/test_land_pr.py:581:    assert factory.landing.through_pr(root)
    tests/test_proposal_lifecycle.py:216:        return closing._through_pr(c)
    tests/test_proposal_lifecycle.py:306:    "closing._through_pr": (_by_record, {
    tests/test_proposal_lifecycle.py:339:    "closing.cmd_close": "sends a change to `_close_pr()` or `_close_here()` by `_through_pr()`",
    tests/test_proposal_lifecycle.py:348:ASKED = {"proposals", "proposal_state", "proposal_said", "_undroppable", "_through_pr"}
    tests/test_stage_lifecycle.py:817:        "closing._close_preview closing._through_pr sdlc._open_change_names sdlc.cmd_groups "

### Call 9

Command:
    sed -n 1680,1700p plugins/factory/scripts/landing.py; sed -n 1344,1360p plugins/factory/scripts/landing.py; sed -n 2210,2230p plugins/factory/scripts/landing.py; sed -n 3585,3600p plugins/factory/scripts/landing.py
Exit: 0
Output:
        shown = "\n\n".join(blocks) if batch else None
        record, said = read_shown(root)
        changed = shown_changes(names, blocks, record) if batch else None
        text = shown if changed is None else f"{changed}\n\n{shown}"
        """`cmd_land_close()`'s body, under the memo it opens."""
        folder, refusal = factory.find_change(root, ident)
        if refusal:
            return factory.emit({"refusals": [refusal]}, 1)
        state = factory.read_train(root)
        member = factory.run_records.member_state(state, folder.name)
        if member == "proposed":
            return _pr_waiting(root, folder, state)
        pr = through_pr(root)
        resuming = False
        if pr:
            if (code := _pr_first(root, folder, state, member)) is not None:
                return code
            resuming = bool(state["changes"][folder.name].get("proposing"))
        if not resuming and (code := _close_guards(root, folder)) is not None:
            return code

### Call 10

Command:
    grep -n "pr_refusals" plugins/factory/scripts/*.py; grep -n "def test.*through_pr\|def test.*pr_refusals" -r tests | head; sed -n 560,590p tests/test_land_pr.py
Exit: 0
Output:
        named = [c["key"] for c in out["batch"][0].get("commands") or []]
        assert "git.land" in named, out["batch"][0]
        assert _begin(root, capsys)[0] == 0
        code, out = _close(_to(root, capsys), capsys)
        assert code == 0 and "state" not in out and f"Close {sets.name}" in _first_parent(root), out
        assert not fake()["prs"]
        code, out = _close(_to(root, capsys), capsys)
        assert code == 0 and out["state"] == "proposed", out
        assert [p["headRefName"] for p in fake()["prs"]] == ["002-bb"]
        assert factory.read_train(root)["changes"]["002-bb"]["proposed"]["number"], "the train's own"
        assert factory.landing.through_pr(root)


    # ---------------------------------------------------------------- R10, R11, R14–R16: waiting


    def _clocked(monkeypatch, on_pause=None) -> list[float]:
        """The loop's clock and its sleep stood in for: each pause moves the clock on by its seconds,
        then calls `on_pause(n)`, `n` the pauses so far. The pauses, as they come."""
        now = [datetime(2027, 1, 5, 9, 0, tzinfo=UTC)]

### Call 11

Command:
    grep -n "^def \|^PR\b\|^[A-Z_]* = " tests/test_pull_request.py | head -60
Exit: 0
Stages: 0 0
Output:
    483:def _defused_in_time(text: str, seconds: float = 30) -> str:
    497:def test_the_plugin_never_names_a_merge_or_a_review() -> None:
    529:def _script_trees() -> list[tuple[Path, ast.Module]]:
    535:def _script_functions(trees: list[tuple[Path, ast.Module]]):
    546:ENTRY = """## [{id}] [nit] {title}
    559:def remote(tmp_path, monkeypatch) -> Path:
    565:def _shipped(
    590:def _close(root: Path, ident: str, capsys, monkeypatch, **flags) -> tuple[int, dict]:
    597:def _yes(root: Path, ident: str, capsys, monkeypatch, **flags) -> tuple[int, dict]:
    604:def _refs(repo: Path) -> str:
    608:def _record(root: Path) -> dict:
    613:def _line(repo: Path, ref: str) -> list[str]:
    617:def test_the_first_run_proposes_the_change(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    642:def test_its_close_commit_says_what_a_local_one_does(
    673:def test_the_pull_request_says_what_check_showed(
    701:def _filed(fake, *numbers: int) -> None:
    709:def _says(tree: Path, branch: str, file: str, text: str) -> None:
    718:def _states(fake) -> dict[int, str]:
    730:def test_the_prose_closes_nothing(tmp_path, fake, remote, capsys, monkeypatch, file, text) -> None:
    745:def test_what_the_change_closes_still_closes(tmp_path, fake, remote, capsys, monkeypatch) -> None:

### Call 12

Command:
    sed -n 20,195p tests/test_pull_request.py; sed -n 555,620p tests/test_pull_request.py
Exit: 0
Output:
        return _close(root, ident, capsys, monkeypatch, **flags, **named)


    def _refs(repo: Path) -> str:
        return _git(repo, "for-each-ref", "--format=%(refname) %(objectname)")


    def _record(root: Path) -> dict:
        path = root / ".git" / "sdlc-proposals.json"
        return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


    def _line(repo: Path, ref: str) -> list[str]:
        return _git(repo, "log", "--first-parent", "--format=%s", ref).splitlines()


    def test_the_first_run_proposes_the_change(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R7: the change's commit then its `Close` on its own remote branch, the folder gone, the
        register edited, the base branch where it was, one PR with auto-merge, and the record."""
        root = _repo(tmp_path)

### Call 13

Command:
    grep -n "^def cmd_drop" -A12 scripts/sdlc.py | head -20
Exit: 0
Stages: 0 0
Output:
    8202:def cmd_drop(root: Path, ident: str | None, check_only: bool = False) -> int:
    8203-    """Record a change as dropped on its own branch: stamp `stage: dropped` and `dropped_at:` in
    8204-    place, and commit its folder with the state `new` wrote beside it. Close then lands the record
    8205-    on main, or, with `[git] land = "pr"` there, leaves it on the change's issue alone, which the
    8206-    report's `question` then says (`closing.drop_clause()`). The reason is the human's prose,
    8207-    written by /sdlc:drop before this runs: refused without it, and refused while anything else in
    8208-    the worktree is uncommitted, which is the human's to commit or discard. A shipped change is
    8209-    refused too, unless it waits on a pull request that never merged (`_undroppable()`), and so
    8210-    is one whose `entries.md` holds an entry, which a drop would never file. Before the
    8211-    stamp, the change's design notes go back to each seed it names that the register still holds
    8212-    (`notes_to_return()`, 545), whose ids are the report's `notes`, under `check_only` too."""
    8213-    if ident is None:
    8214-        here = _git(root, "branch", "--show-current") or ""

### Call 14

Command:
    grep -rn "def _dropped\|cmd_drop(" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_archive.py:1133:def _dropped(
    tests/test_archive.py:1150:    assert sdlc.cmd_drop(sdlc.checkout_of(folder), None) == 0
    tests/test_archive.py:1228:    assert sdlc.cmd_drop(sdlc.checkout_of(folder), None) == 0
    tests/test_archive.py:1306:    assert sdlc.cmd_drop(sdlc.checkout_of(folder), None) == 0
    tests/test_archive.py:1378:    assert sdlc.cmd_drop(tree, None) == 0
    tests/test_archive.py:1388:    assert sdlc.cmd_drop(tree, None) == 1
    tests/test_archive.py:2021:    assert sdlc.cmd_drop(sdlc.checkout_of(folder), None) == 0
    tests/test_archive.py:3498:    assert sdlc.cmd_drop(sdlc.checkout_of(folder), None) == 0
    tests/test_bugs.py:1657:    code = sdlc.cmd_drop(root, "001", check)
    tests/test_deploy_lifecycle.py:68:    assert sdlc.cmd_drop(gone, "002") == 0

### Call 15

Command:
    sed -n 1125,1160p tests/test_archive.py; grep -n "drop" tests/test_pull_request.py | head -20
Exit: 0
Stages: 0 0
Output:
    161:def test_an_unparsable_base_config_refuses_a_drop(
    164:    """679: a drop's close is refused too, rather than recording a `Drop` merge on the base."""
    169:    code = sdlc.cmd_drop(tree, branch[:3], "not needed")
    306:    out = _tracker(tmp_path).propose({**CHANGE, "withdraw": "dropped"})
    1838:        assert "/sdlc:drop 001" in out["next"] and "reopen" in out["next"]
    1844:def _dropped(root: Path, tree: Path, branch: str, capsys) -> tuple[int, dict]:
    1850:    code = sdlc.cmd_drop(root, branch[:3])
    1855:def test_a_proposed_change_can_be_dropped(
    1858:    """R21: shipped and never merged: closing the drop withdraws an open PR with the reason, then
    1864:    code, out = _dropped(root, tree, branch, capsys)
    1875:    assert _line(root, "main") == ["init"] and sdlc.kept_drops(root) == [branch]
    1877:    assert "refs/sdlc/" not in _refs(root).replace("refs/sdlc/dropped/", "")
    1881:def test_a_merged_or_unproposed_change_is_never_dropped(
    1884:    """R21: `drop` refuses a shipped change with no PR, one whose PR merged, and one it can't
    1885:    read; and a drop whose PR merged since is refused at its close."""
    1888:    code, out = _dropped(root, tree, branch, capsys)
    1894:        code, out = _dropped(root, tree, branch, capsys)
    1898:    code, out = _dropped(root, tree, branch, capsys)
    1901:    assert _dropped(root, tree, branch, capsys)[0] == 0
    1904:    assert code == 1 and "isn't a drop" in " ".join(out["refusals"])

### Call 16

Command:
    sed -n 1844,1880p tests/test_pull_request.py
Exit: 0
Output:
        records it on its issue with no commit (554), leaving the remote's branch."""
        root = _repo(tmp_path)
        tree, branch = _proposed(root, capsys, monkeypatch)
        n = fake()["prs"][0]["number"]
        fake.pr(n, state=state)
        code, out = _dropped(root, tree, branch, capsys)
        assert code == 0 and out["reached"] == "shipped", out
        assert out["pull_request"] == fake()["prs"][0]["url"]
        _, shown = _close(root, "001", capsys, monkeypatch, check_only=True)
        assert shown["asks"] is True and f"withdraw #{n}" in shown["question"], shown
        assert fake()["prs"][0]["state"] == state
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0, out
        assert fake()["prs"][0]["state"] == "CLOSED"
        said = fake()["prs"][0]["comments"]
        assert ["The problem went away." in c for c in said] == ([True] if state == "OPEN" else [])
        assert _line(root, "main") == ["init"] and sdlc.kept_drops(root) == [branch]
        assert not tree.exists() and _record(root) == {}
        assert "refs/sdlc/" not in _refs(root).replace("refs/sdlc/dropped/", "")
        assert branch in _refs(remote) and f"--delete {branch}" in out["branch_left"]

### Call 17

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "unparsable or no_config" 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
        def test_an_unparsable_base_config_refuses_a_drop(
            tmp_path, fake, remote, capsys, monkeypatch
        ) -> None:
            """679: `drop` refuses rather than say a `Drop` merge lands on the base, and a drop made
            before the config broke is refused at its close, the base left where it was."""
            root = _repo(tmp_path)
            assert sdlc.cmd_new(root, "thing", 1, None, worktree=True) == 0
            branch = next(b for _, b in sdlc.worktrees(root) if b.endswith("-thing"))
            tree = root / ".claude" / "worktrees" / branch
            _break_base(root)
            code, out = _dropped(root, tree, branch, capsys)
    >       assert code == 1 and [r for r in out["refusals"] if "main" in r and "parse" in r], out
    E       AssertionError: {'change': '001-thing', 'reached': 'plan', 'paths': ['.sdlc/work/001-thing/intent.md'], 'refusals': [], ...}
    E       assert (0 == 1)

    tests/test_pull_request.py:172: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_pull_request.py::test_an_unparsable_base_config_refuses_the_close
    FAILED tests/test_pull_request.py::test_an_unparsable_base_config_refuses_a_drop
    2 failed, 1 passed, 539 deselected in 1.50s

### Call 18

Command:
    python3 - <<'EOF'
    p='scripts/closing.py'
    s=open(p).read()
    old='''    know, or `--unrecorded` with nothing proposed, is a refusal, and says so by going this way. A
        drop never proposed goes this way only to make no commit (`c.apart`)."""'''
    new='''    know, a base config that won't parse (`sdlc._land_unread()`, 679), or `--unrecorded` with
        nothing proposed, is a refusal, and says so by going this way. A drop never proposed goes this
        way only to make no commit (`c.apart`)."""'''
    assert old in s
    open(p,'w').write(s.replace(old,new))
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 19

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "unparsable or no_config" 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    ...                                                                      [100%]
    3 passed, 539 deselected in 1.25s

### Call 20

Command:
    grep -n "^def \|^[A-Z_]* = " tests/test_release_pull_request.py | head -40; grep -n "^def \|^[A-Z_]* = " tests/test_record_pull_request.py | head -50
Exit: 0
Stages: 0 0
Output:
    280:def test_a_closing_keyword_in_the_report_closes_nothing(
    292:def test_the_leased_push_reaches_a_record_s_branch_and_no_other(tmp_path) -> None:
    317:def test_the_checkout_is_as_it_was_after_a_proposal(tmp_path, fake, remote, capsys, kind) -> None:
    344:STOPS = {
    356:def _killed(monkeypatch, name: str, before: bool, when) -> None:
    373:def test_a_proposal_stopped_anywhere_loses_nothing_and_goes_on(
    402:def _ahead(root, fake, monkeypatch) -> None:
    406:def _no_rebase(root, fake, monkeypatch) -> None:
    410:def _no_tracker(root, fake, monkeypatch) -> None:
    416:def _no_remote(root, fake, monkeypatch) -> None:
    423:def _unread(root, fake, monkeypatch) -> None:
    427:UNREADY = {
    438:def test_what_can_t_be_proposed_is_refused_first(
    460:def test_check_writes_and_fetches_nothing(tmp_path, fake, remote, capsys, kind, state) -> None:
    485:def test_the_clause_names_all_its_yes_does(tmp_path, fake, remote, capsys, kind) -> None:
    500:def _rekey(entry: dict, root: Path, what: str) -> None:
    521:def test_a_yes_covers_what_it_named_and_no_more(tmp_path, fake, remote, capsys, kind, what) -> None:
    537:def test_a_new_one_needs_its_yes(tmp_path, fake, remote, capsys, kind) -> None:
    552:def test_a_second_one_is_refused_while_one_waits(tmp_path, fake, remote, capsys, kind) -> None:
    567:def test_each_kind_waits_apart(tmp_path, fake, remote, capsys, kind) -> None:

### Call 21

Command:
    sed -n 40,195p tests/test_release_pull_request.py; echo =====; sed -n 40,210p tests/test_record_pull_request.py
Exit: 0
Output:
        root = _repo(tmp_path)
        entry = _proposed(root, kind, capsys)
        _theirs(tmp_path, remote, {".sdlc/config.toml": LOCAL}, "Back to local")
        _git(root, "pull", "-q", "--ff-only", "origin", "main")
        assert sdlc._base_land(root, sdlc.load_config(root)[0]) == "local"
        head = _git(root, "rev-parse", "HEAD")
        code, out = _run(root, kind, capsys)
        assert code == 0 and out["state"] == "proposed" and _git(root, "rev-parse", "HEAD") == head, out
        sha = _merge(tmp_path, remote, fake, entry["branch"])
        code, out = _run(root, kind, capsys)
        assert code == 0 and _git(root, "rev-parse", "HEAD") == sha, out
        assert _record(root) == {}


    # ---------------------------------------------------------------- proposing


    @both
    def test_the_first_run_proposes_it(tmp_path, fake, remote, capsys, kind) -> None:
        """R2, R3: the commit a local run makes, on a branch of its own named by it, one pull request

### Call 22

Command:
    sed -n 1,20p tests/test_record_pull_request.py; sed -n 1,20p tests/test_release_pull_request.py; grep -n "^both\|^def both" tests/test_record_pull_request.py; grep -n "def _state" -A8 tests/test_release.py | head -12
Exit: 0
Stages: 0 0
Output:
    import subprocess
    from pathlib import Path

    import pytest
    import test_pull_request as pr
    import test_release as rel

    sdlc, closing = pr.sdlc, pr.sdlc.closing
    fake, remote = pr.fake, pr.remote
    _git, _merge, _refs = pr._git, pr._merge, pr._refs
    23:both = pytest.mark.parametrize("kind", KINDS)
    104:def _state(root: Path) -> tuple[str, str, str]:
    105-    return _git(root, "status", "--porcelain"), _git(root, "tag"), _git(root, "rev-parse", "HEAD")
    106-
    107-
    108-# ---------------------------------------------------------------- the listing
    109-
    110-
    111-def _measured(root: Path, name: str) -> None:
    112-    """A closed change whose `Close` commit carries close's measured numbers."""

### Call 23

Command:
    python3 - <<'EOF'
    p='tests/test_pull_request.py'
    s=open(p).read()
    old='''def _break_base(root: Path) -> str:
        """A commit on `main` that leaves its `.sdlc/config.toml` unparsable; `main`'s new tip."""
        (root / ".sdlc" / "config.toml").write_text(PR + "[git\\n", encoding="utf-8")
        _git(root, "commit", "-q", "-am", "break the config")
        return _git(root, "rev-parse", "main")
    '''
    new='''def _break_base(root: Path, keep: bool = False) -> str:
        """A commit on `main` that leaves its `.sdlc/config.toml` unparsable; `main`'s new tip. With
        `keep`, the checkout's own file goes back as it was, hidden from git, so only the commit is
        broken."""
        path = root / ".sdlc" / "config.toml"
        was = path.read_text(encoding="utf-8")
        path.write_text(was + "[git\\n", encoding="utf-8")
        _git(root, "commit", "-q", "-am", "break the config")
        if keep:
            path.write_text(was, encoding="utf-8")
            _git(root, "update-index", "--assume-unchanged", ".sdlc/config.toml")
        return _git(root, "rev-parse", "main")
    '''
    assert old in s
    open(p,'w').write(s.replace(old,new))

    p='tests/test_release_pull_request.py'
    s=open(p).read()
    old='''def test_a_proposed_release_finishes_after_the_key_goes_back('''
    new='''def test_an_unparsable_base_config_refuses_the_release(tmp_path, fake, remote, capsys) -> None:
        """679: a committed config that won't parse never reads as `local`: release refuses, naming
        the base branch, with nothing committed, tagged, pushed or recorded."""
        root = _repo(tmp_path)
        pr._break_base(root, keep=True)
        before = rel._state(root), _refs(remote)
        for flags in ({"check_only": True}, {}):
            _refused(root, capsys, "on main won't parse", **flags)
        assert (rel._state(root), _refs(remote)) == before and _record(root) is None
        assert not fake()["prs"]


    def test_a_proposed_release_finishes_after_the_key_goes_back('''
    assert old in s
    open(p,'w').write(s.replace(old,new,1))

    p='tests/test_record_pull_request.py'
    s=open(p).read()
    old='''@both
    def test_one_in_flight_finishes_after_the_key_goes_back('''
    new='''@both
    def test_an_unparsable_base_config_is_refused(tmp_path, fake, remote, capsys, kind) -> None:
        """679: a committed config that won't parse never reads as `local`: the commit is refused,
        naming the base branch, with nothing committed, pushed or recorded."""
        root = _repo(tmp_path)
        pr._break_base(root, keep=True)
        _draft(root, kind)
        before = _kept(root), _refs(remote)
        for flags in ({"check_only": True}, {}):
            _refused(root, kind, capsys, "on main won't parse", **flags)
        assert (_kept(root), _refs(remote)) == before and not fake()["prs"]


    @both
    def test_one_in_flight_finishes_after_the_key_goes_back('''
    assert old in s
    open(p,'w').write(s.replace(old,new,1))
    EOF
    uv run --group dev pytest -q tests/test_release_pull_request.py tests/test_record_pull_request.py -k unparsable 2>&1 | grep -E "Error|passed|failed|^E " | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'version': '0.4.2', 'next': '0.5.0', 'tag': 'v0.5.0', 'files': ['pkg.json'], ...}
    E       assert (0 == 1)
    tests/test_release_pull_request.py:104: AssertionError
    E       AssertionError: {'commit': 'Retrospective 2026-12-10', 'paths': ['.sdlc/DIRECTION.md', '.sdlc/work/inbox.md', '.sdlc/retros/2026-12-10.md'], 'refusals': [], 'done': [], ...}
    E       assert (0 == 1)
    tests/test_record_pull_request.py:120: AssertionError
    E       AssertionError: {'subject': 'Refresh the sdlc setup for 2.3.0', 'commit': ['.sdlc/HEALTH.md', '.sdlc/templates/plan.md', '.sdlc/setup....00644
    E         --- a/.sdlc/setup.json
    E         +++ b/.sdlc/setup.json
    E         @@ -1 +1 @@
    E         -{"version": "0.1.0"}
    E         +{"version": "New."}'}, ...}
    E       assert (0 == 1)
    tests/test_record_pull_request.py:120: AssertionError
    3 failed, 312 deselected in 1.55s

### Call 24

Command:
    python3 - <<'EOF'
    import re
    def rep(p, old, new):
        s=open(p).read(); assert s.count(old)==1, (p, old); open(p,'w').write(s.replace(old,new))
    rep('scripts/sdlc.py', '''    land, in_flight = _base_land(home, cfg), release_proposal(home) is not None
        if land != LAND_MODES[0] or in_flight:
    ''', '''    land, in_flight = _base_land(home, cfg), release_proposal(home) is not None
        if not in_flight and (why := _base_land_refusal(home, cfg)):
            refused.append(why)
        if land != LAND_MODES[0] or in_flight:
    ''')
    rep('scripts/sdlc.py', '''    land, in_flight = _base_land(home, cfg), "setup" in record_proposals(home)
    ''', '''    land, in_flight = _base_land(home, cfg), "setup" in record_proposals(home)
        if not in_flight and (why := _base_land_refusal(home, cfg)):
            refusals.append(why)
    ''')
    rep('scripts/sdlc.py', '''    land = report["land"] = _base_land(home, cfg)
        if refusals:
    ''', '''    land = report["land"] = _base_land(home, cfg)
        if not in_flight and (why := _base_land_refusal(home, cfg)):
            refusals.append(why)
        if refusals:
    ''')
    rep('scripts/retro.py', '''    land, in_flight = sdlc._base_land(home, cfg), "retro" in sdlc.record_proposals(home)
    ''', '''    land, in_flight = sdlc._base_land(home, cfg), "retro" in sdlc.record_proposals(home)
        if not in_flight and (why := sdlc._base_land_refusal(home, cfg)):
            refusals.append(why)
    ''')
    EOF
    uv run --group dev pytest -q tests/test_release_pull_request.py tests/test_record_pull_request.py -k unparsable 2>&1 | grep -E "Error|passed|failed|^E " | head -20
Exit: 0
Stages: 0 0 0
Output:
    3 passed, 312 deselected in 1.10s

### Call 25

Command:
    grep -n "here = \|here\b" scripts/retro.py | sed -n 1,20p | grep -n "" | head; sed -n 8560,8572p scripts/retro.py; grep -n "    here = " scripts/sdlc.py
Exit: 0
Output:
        if check_only:
            report["land"] = land
            if not changed and source is None:  # before its files are written, nothing is wrong yet
                refusals = report["refusals"] = list(here)
        if land != sdlc.LAND_MODES[0] or in_flight:
            r = sdlc.closing._RecordPr(home, cfg, "retro", land, check_only, approved, report)
            r.subject, r.paths = report["commit"], [p for p in changed if p in allowed]
            r.build = lambda: {report_at: retro_report(home, cfg, day, answers, experience)}
    3500:    here = Path(_git(root, "rev-parse", "--show-toplevel") or root)
    3662:    here = [f"{n}-{slug}" for n, slug in _used(home)] + [b for _, b in _change_trees(home)]
    3745:    here = {branch for _, branch in _change_trees(home, listed)}
    3771:        here = {d.name for d in change_dirs(root)}
    4250:        here = _git(root, "branch", "--show-current") or ""
    8238:        here = _git(root, "branch", "--show-current") or ""
    8530:        here = _git(root, "branch", "--show-current") or ""
    8802:        here = _git(root, "branch", "--show-current") or _rebase_branch(root) or ""
    9058:            here = _git(root, "branch", "--show-current") or _rebase_branch(root) or ""
    16423:    here = list(refusals)
    17020:    here = home.resolve().as_posix()
    17084:    here = [i for i in installs if i["applies"] and i["plugin"] == plugin]

### Call 26

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    old='''    if not in_flight and (why := sdlc._base_land_refusal(home, cfg)):
            refusals.append(why)
        if check_only:
            report["land"] = land
            if not changed and source is None:  # before its files are written, nothing is wrong yet
                refusals = report["refusals"] = list(here)
    '''
    new='''    if check_only:
            report["land"] = land
            if not changed and source is None:  # before its files are written, nothing is wrong yet
                refusals = report["refusals"] = list(here)
        if not in_flight and (why := sdlc._base_land_refusal(home, cfg)):
            refusals.append(why)
    '''
    assert old in s; open(p,'w').write(s.replace(old,new))
    EOF
    uv run --group dev pytest -q tests/test_record_pull_request.py -k unparsable 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    2 passed, 166 deselected in 0.64s

### Call 27

Command:
    grep -ln "cmd_register_move" tests/*.py; grep -n "land.*pr\|def _move\|def _repo\|def test.*land" $(grep -ln "cmd_register_move" tests/*.py | head -1) | head -30
Exit: 0
Output:
    tests/test_modules.py
    tests/test_record_lifecycle.py
    tests/test_register_move.py
    tests/test_skills.py
    204:    # 529 R15: a check's own limit in the landing's words, which the approver's prompt gives too.
    886:def test_the_landing_lives_in_landing() -> None:
    959:def test_the_line_between_landing_and_its_modules_holds(
    1599:# `_kill_group` runs `taskkill` on Windows, a fixed tool, to end the landing probe's tree (365);
    1891:    # 365: the landing probe's copy of `sdlc.py`'s, pinned in `tests/test_windows.py`.
    2895:def test_land_ask_re_reads_the_factorys_path(tmp_path) -> None:
    2986:def test_landed_tip_reads_a_put_back_tip() -> None:
    3229:    assert sdlc.held_step(rec) == "waits on 288 to land, then builds on its approved run"
    3398:        _cost("land", "approver", "12:40", "12:45", None),   # a landing's, no round

### Call 28

Command:
    grep -n "^def \|^[A-Z_]* = \|land" tests/test_register_move.py | head -50
Exit: 0
Stages: 0 0
Output:
    259:def test_a_move_files_every_entry_and_commits_once(tmp_path, gh, capsys) -> None:
    285:def test_entries_after_a_move_read_as_the_file_did(tmp_path, gh, capsys) -> None:
    304:def _claiming(root: Path) -> None:
    315:def test_a_claimed_entry_stays_claimed_after_a_move(tmp_path, gh, capsys) -> None:
    336:def test_next_entry_never_reuses_a_moved_id(tmp_path, gh, capsys) -> None:
    349:def test_a_move_with_no_entries_only_sets_the_key(tmp_path, gh, capsys, text) -> None:
    360:def test_no_leftover_is_named_after_a_move(tmp_path, gh, capsys, monkeypatch) -> None:
    369:def test_local_notes_stay_and_are_read_after_a_move(tmp_path, gh, capsys) -> None:
    388:def test_a_move_never_renames_an_entry(tmp_path, gh, capsys, monkeypatch) -> None:
    422:def test_a_stopped_move_finishes_on_a_rerun_filing_nothing_twice(
    425:    """R9: a write that lands and loses its answer stops the move, exit 1 and no commit, the file
    444:def test_a_rerun_from_another_clone_files_nothing_twice(
    466:def _proposing(tmp_path: Path) -> Path:
    467:    """A repo landing through pull requests, its register a file on `main` and on its remote,
    469:    root = pr._repo(tmp_path, pr.GITHUB + '[git]\nland = "pr"\n')
    478:def _record(root: Path) -> dict:
    482:def test_a_move_is_proposed_on_its_own_branch(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    488:    assert shown["land"] == "pr" and "pull request" in shown["question"], shown
    512:def test_a_merged_move_finishes_with_no_commit(tmp_path, fake, remote, capsys) -> None:
    531:def test_a_proposed_move_follows_the_register_on_its_base(tmp_path, fake, remote, capsys) -> None:

### Call 29

Command:
    sed -n 93,135p tests/test_register_move.py; sed -n 466,512p tests/test_register_move.py
Exit: 0
Output:
        assert _markers(fake()) == IDS
        assert rg._git(root, "rev-parse", "HEAD") == head and (root / REGISTER).exists()
        assert rg._git(root, "status", "--porcelain") == ""
        entry = _record(root)
        assert sdlc.RECORD_BRANCH_RE.fullmatch(entry["branch"]), entry
        assert entry["branch"].startswith("sdlc-register-")
        commit = rg._git(remote, "rev-parse", f"refs/heads/{entry['branch']}")
        said = rg._git(remote, "log", "-1", "--format=%s%x00%P", commit)
        assert said == f"{sdlc.MOVE_SUBJECT}\0{head}"
        names = rg._git(remote, "show", "--name-status", "--format=", commit).splitlines()
        assert sorted(names) == [f"D\t{REGISTER}", f"M\t{CONFIG}"]
        (opened,) = fake()["prs"]
        assert opened["headRefName"] == entry["branch"] and opened["baseRefName"] == "main"
        said = sdlc.record_said(root, "main", "register")
        assert said["state"] == "proposed" and "/sdlc:setup register" in said["said"]
        assert f"■ Register move: {sdlc.MOVE_SUBJECT}" in rg._status(root, capsys, monkeypatch)
        assert sdlc.register_of(root) is sdlc.register_file


    def test_a_merged_move_finishes_with_no_commit(tmp_path, fake, remote, capsys) -> None:

### Call 30

Command:
    uv run --group dev pytest -q tests/test_register_move.py -k unparsable 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed, 34 deselected in 0.44s

### Call 31

Command:
    grep -n "cmd_publish\|def _publish\|may_trail\|trail" tests/test_release_pull_request.py | head -20
Exit: 0
Stages: 0 0
Output:
    1068:    assert sdlc.cmd_publish(root, True) == 0
    1870:    code = sdlc.cmd_publish(root)
    1880:    assert sdlc.cmd_publish(root) == 1

### Call 32

Command:
    sed -n 1855,1890p tests/test_release_pull_request.py
Exit: 0
Output:
        kept here still goes, but only once the remote's base is where this one is; a local repo
        refuses it as before."""
        root = _units(tmp_path) if units else _repo(tmp_path, _config(land))
        if units and land == "local":
            _set_config(root, _config("local", UNITS))
        _tagged_here(root, units)
        tag = "reader/v0.5.0" if units else "v0.5.0"
        capsys.readouterr()
        code = sdlc.cmd_publish(root)
        out = json.loads(capsys.readouterr().out)
        if land == "local":
            assert code == 1 and "has moved past" in " ".join(out["refusals"])
            assert tag not in _tags(remote)
            return
        assert code == 0 and _tags(remote)[tag] == _tags(root)[tag], out
        _git(remote, "tag", "-d", tag)
        _git(root, "commit", "-q", "--allow-empty", "-m", "Only here")
        capsys.readouterr()
        assert sdlc.cmd_publish(root) == 1
        assert "has moved past" in capsys.readouterr().out and tag not in _tags(remote)

### Call 33

Command:
    python3 - <<'EOF'
    p='tests/test_release_pull_request.py'
    s=open(p).read()
    old='''@pytest.mark.parametrize("units", [False, True])
    @pytest.mark.parametrize("land", ["pr", "local"])
    def test_publish_pushes_a_tag_the_base_moved_past('''
    new='''def test_publish_refuses_on_an_unparsable_base_config(tmp_path, fake, remote, capsys) -> None:
        """679: the tag rule never reads a committed config that won't parse as `local`: publish
        refuses, naming the base branch, and pushes nothing."""
        root = _repo(tmp_path)
        _tagged_here(root, False)
        pr._break_base(root, keep=True)
        before = _refs(remote)
        for check in (True, False):
            capsys.readouterr()
            code = sdlc.cmd_publish(root, check)
            out = json.loads(capsys.readouterr().out)
            assert code == 1 and "on main won't parse" in " ".join(out["refusals"]), out
        assert _refs(remote) == before


    @pytest.mark.parametrize("units", [False, True])
    @pytest.mark.parametrize("land", ["pr", "local"])
    def test_publish_pushes_a_tag_the_base_moved_past('''
    assert old in s; open(p,'w').write(s.replace(old,new,1))
    EOF
    uv run --group dev pytest -q tests/test_release_pull_request.py -k "publish_refuses_on" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: {'version': '0.5.0', 'tag': 'v0.5.0', 'remote': 'origin', 'command': None, ...}
    E           assert (1 == 1 and "on main won't parse" in 'main has moved past v0.5.0: publish a release before closing more changes onto it, or release again')
    E            +  where 'main has moved past v0.5.0: publish a release before closing more changes onto it, or release again' = <built-in method join of str object at 0x10249ec88>(['main has moved past v0.5.0: publish a release before closing
    E            +    where <built-in method join of str object at 0x10249ec88> = ' '.join
    1 failed, 147 deselected in 0.52s

### Call 34

Command:
    uv run --group dev pytest -q tests/test_release_pull_request.py -k "publish_refuses_on" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed, 147 deselected in 0.61s

### Call 35

Command:
    grep -n "pr_refusals\|^def _repo\|^def _ready\|^def _run\|^def _begin\|^PR\b\|^GITHUB\|def test.*refus" tests/test_land_pr.py | head -20
Exit: 0
Stages: 0 0
Output:
    38:GITHUB = '[archive]\ntarget = "github"\n'
    40:PR = GITHUB + '[register]\nbackend = "issues"\n[git]\nland = "pr"\n'
    95:def _repo(tmp_path: Path, config: str = PR, check: str | None = "true") -> Path:
    118:def _ready(root: Path, slug: str, edit: dict[str, str] | None = None) -> Path:
    201:def _begin(root: Path, capsys, by: str = "person", *idents: str) -> tuple[int, dict]:
    235:def test_an_unmet_prerequisite_refuses_before_the_question(
    617:def _run_train(root: Path, capsys) -> tuple[int, dict]:

### Call 36

Command:
    sed -n 95,130p tests/test_land_pr.py; sed -n 195,275p tests/test_land_pr.py
Exit: 0
Output:
    # ---------------------------------------------------------------- R3, R4: the question


    def _entry(name: str, **parts) -> dict:
        base = {"change": name, "checks": [], "cases": {}, "undone": [], "assumed": [], "recover": [],
                "signals": []}  # fmt: skip
        return {**base, **parts}


    def test_the_question_says_each_change_is_proposed(tmp_path, fake, remote, capsys) -> None:
        """R3: in this mode the question and its short form say the batch is proposed, one pull request
        at a time in order, each finished as GitHub merges it, never merged by the plugin and the base
        never pushed; neither says `pushed as git.push says`. R4: without it, both are today's."""
        batch = [_entry("001-a"), _entry("002-b")]
        local = factory.landing.land_question(batch, "main", 4)
        assert local.endswith("and closed in order, pushed as git.push says? "
                              "(yes / yes, with a change / leave one out / no)")  # fmt: skip
        assert factory.landing.land_question(batch, "main", 4, pr=False) == local
        asked = factory.landing.land_question(batch, "main", 4, pr=True)

### Call 37

Command:
    python3 - <<'EOF'
    p='tests/test_land_pr.py'
    s=open(p).read()
    old='''@pytest.mark.parametrize(
        "broken, name",
        [
            (_rebase_off, "rebase merging"),
            (_behind_theirs, "base branch"),
            (_file_register, "register"),
        ],
    )'''
    new='''def _unparsable(root: Path, fake) -> None:
        """679: the base branch's config committed so it won't parse, the checkout's file as it was."""
        config = root / ".sdlc" / "config.toml"
        was = config.read_text(encoding="utf-8")
        config.write_text(was + "[git\\n", encoding="utf-8", newline="\\n")
        _git(root, "commit", "-q", "-am", "Break the config")
        config.write_text(was, encoding="utf-8", newline="\\n")
        _git(root, "update-index", "--assume-unchanged", ".sdlc/config.toml")


    @pytest.mark.parametrize(
        "broken, name",
        [
            (_rebase_off, "rebase merging"),
            (_behind_theirs, "base branch"),
            (_file_register, "register"),
            (_unparsable, "on main won't parse"),
        ],
    )'''
    assert old in s; open(p,'w').write(s.replace(old,new,1))
    EOF
    uv run --group dev pytest -q tests/test_land_pr.py -k "unmet_prerequisite" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'batch': [{'change': '001-aa', 'worktree': '<tmp>/pytest-of-jafael...worktrees/001-aa', 'decision': 'READY', 'impact': 'minor', ...}], 'excluded': [], 'over_limit':
    E       assert (0 == 1)
    1 failed, 3 passed, 25 deselected in 3.31s

### Call 38

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''def through_pr(root: Path) -> bool:
        """Whether the base branch's committed config says `[git] land = "pr"` (555): read at the
        branch, as close reads it, so neither the main checkout's own edit nor a change decides it; a
        config that won't parse is every other reading's to say. A change's own close may still go
        the other way (R17): `land --close` follows close's report."""
        base = factory._base(root)
        text = factory._git(root, "show", f"{base}:{factory.SDLC_CONFIG.as_posix()}") if base else None
        try:
            git = tomllib.loads(text or "").get("git")
        except tomllib.TOMLDecodeError:
            return False
        return isinstance(git, dict) and git.get("land") == "pr"
    '''
    new='''def _base_land(root: Path) -> tuple[str | None, str | None]:
        """The base branch's committed `[git] land`, or None, and why it can't be read: its config is
        there and won't parse (679), a copy of `sdlc._land_unread()`'s words. None for both with no
        base branch or no config, which read as `local`."""
        base = factory._base(root)
        text = factory._git(root, "show", f"{base}:{factory.SDLC_CONFIG.as_posix()}") if base else None
        try:
            git = tomllib.loads(text or "").get("git")
        except tomllib.TOMLDecodeError as e:
            return None, (
                f"{factory.SDLC_CONFIG.as_posix()} on {base} won't parse ({e}), so where a change "
                f"lands can't be read: fix it, commit it on {base}, and run again"
            )
        return (git.get("land") if isinstance(git, dict) else None), None


    def through_pr(root: Path) -> bool:
        """Whether the base branch's committed config says `[git] land = "pr"` (555): read at the
        branch, as close reads it, so neither the main checkout's own edit nor a change decides it; a
        config that won't parse is False here and a refusal in `pr_refusals()` (679), as close refuses
        it. A change's own close may still go the other way (R17): `land --close` follows close's
        report."""
        return _base_land(root)[0] == "pr"
    '''
    assert old in s; s=s.replace(old,new)
    old='''    GitHub and changes neither, nor anything here; one that can't be read is a refusal too."""
        if not through_pr(root):
            return []
    '''
    new='''    GitHub and changes neither, nor anything here; one that can't be read is a refusal too, and
        so is a base config that won't parse (679), whose way can't be told."""
        land, unread = _base_land(root)
        if unread:
            return [unread]
        if land != "pr":
            return []
    '''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "SDLC_CONFIG =" plugins/factory/scripts/factory.py; uv run --group dev pytest -q tests/test_land_pr.py -k "unmet_prerequisite" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1579:SDLC_CONFIG = Path(".sdlc") / "config.toml"
    4 passed, 25 deselected in 2.88s

### Call 39

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "unparsable" 2>&1 | grep -E "^E  |passed|failed|^tests.*Error" | head
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...oved past 001-thing's base, so it can't fast-forward; rebase 001-thing onto main in its wor
    E           assert (1 == 1 and [])
    E       AssertionError: {'change': '001-thing', 'reached': 'plan', 'paths': ['.sdlc/work/001-thing/intent.md'], 'refusals': [], ...}
    E       assert (0 == 1)
    tests/test_pull_request.py:179: AssertionError
    2 failed, 540 deselected in 0.70s

### Call 40

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "refuses_a_drop" 2>&1 | grep -E "^E  |passed|failed|^tests.*Error" | head
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>.../repo', 'archive': {'target': 'none', 'location': None, 'kept_because': 'archive.target is
    E           assert (0 == 1)
    1 failed, 541 deselected in 0.51s

### Call 41

Command:
    uv run --group dev pytest -q tests/test_pull_request.py tests/test_release_pull_request.py tests/test_record_pull_request.py tests/test_register_move.py -k "unparsable or publish_refuses_on" 2>&1 | grep -E "^E   *assert|passed|failed|^FAILED" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       assert (0 == 1)
    E       assert (0 == 1)
    E           assert (1 == 1 and "on main won't parse" in 'main has moved past v0.5.0: publish a release before closing more changes onto it, or release again')
    E       assert (0 == 1)
    E       assert (0 == 1)
    E           assert (1 == 1 and [])
    FAILED tests/test_pull_request.py::test_an_unparsable_base_config_refuses_a_drop
    FAILED tests/test_release_pull_request.py::test_an_unparsable_base_config_refuses_the_release
    FAILED tests/test_release_pull_request.py::test_publish_refuses_on_an_unparsable_base_config
    FAILED tests/test_record_pull_request.py::test_an_unparsable_base_config_is_refused[retro]
    FAILED tests/test_record_pull_request.py::test_an_unparsable_base_config_is_refused[setup]
    FAILED tests/test_register_move.py::test_an_unparsable_base_config_refuses_the_move
    6 failed, 1 passed, 886 deselected in 1.87s

### Call 42

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "no_config" 2>&1 | grep -E "^E   *assert|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert (1 == 0)
    1 failed, 541 deselected in 0.48s

### Call 43

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "unmet_prerequisite and unparsable" 2>&1 | grep -E "^E   *assert|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert (0 == 1)
    1 failed, 28 deselected in 0.97s

### Call 44

Command:
    git diff --stat && uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" tests/test_pull_request.py tests/test_release_pull_request.py tests/test_record_pull_request.py tests/test_register_move.py tests/test_land_pr.py tests/test_proposal_lifecycle.py tests/test_archive.py tests/test_adoption.py 2>&1 | tail -3; uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests | tail -2
Exit: 0
Stages: 0 0
Output:
     plugins/factory/scripts/landing.py | 35 +++++++++++++++------
     scripts/closing.py                 | 16 ++++++++--
     scripts/retro.py                   |  2 ++
     scripts/sdlc.py                    | 38 ++++++++++++++++++++--
     tests/test_land_pr.py              | 11 +++++++
     tests/test_pull_request.py         | 64 ++++++++++++++++++++++++++++++++++++++
     tests/test_record_pull_request.py  | 13 ++++++++
     tests/test_register_move.py        | 12 +++++++
     tests/test_release_pull_request.py | 27 ++++++++++++++++
     9 files changed, 203 insertions(+), 15 deletions(-)
    ........................................................................ [ 96%]
    .....................................                                    [100%]
    1185 passed, 4 skipped in 685.38s (0:11:25)
    All checks passed!
    308 files already formatted

### Call 45

Command:
    git grep -n "won't parse\|won’t parse" -- README.md docs AGENTS.md plugins/factory/README.md | grep -i "land\|base\|close\|release" | head; git grep -n "_base_land\|through_pr\|_land_unread" -- docs AGENTS.md plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:326:  change forked, so a key only the base moved is never its; a config that won't parse is the same
    AGENTS.md:162:(`_through_pr()`, read as the deploy is). Close pushes the change's own branch and opens a pull

### Call 46

Command:
    sed -n 320,330p plugins/factory/README.md; git grep -n "Landing through a pull request" docs/REFERENCE.md | head -3
Exit: 0
Stages: 0 0
Output:
      a change whose own `.sdlc/config.toml` sets, changes or removes `land_deploy`,
      `land_deploy_handover` (how its deploy's exit is read), `close_cleanup`, `close_cleanup_runs`,
      `archive.target`, `archive.command`, `git.push`, `release.remote` (where a close pushes) or
      `git.land` (whether a close lands here at all) carries
      a `commands` signal naming each key with its value on the base and once it lands
      (`What a close runs, as it sets it:` under the change), measured against where the
      change forked, so a key only the base moved is never its; a config that won't parse is the same
      signal, never an exclusion. The
      question then says your yes covers what its changes set taking effect, so such a batch never
      passes itself, and autopilot holds the change for you. A
      step that fails on git's lock (another git process holding `index.lock`) is tried again after a
    docs/REFERENCE.md:361:### Landing through a pull request: `[git] land`
    docs/REFERENCE.md:972:changes land through pull requests (*Landing through a pull request*, To switch), so that repo's
    docs/REFERENCE.md:986:   `[git] land` is `"pr"`, through a pull request of its own (*Landing through a pull request*,

### Call 47

Command:
    sed -n 361,385p docs/REFERENCE.md
Exit: 0
Output:
    1. **The first run proposes the change.** It brings the local base branch to the remote's, rebases
       the change if that moved, makes the `Close NNN-slug` commit on top of it, pushes both as the
       change's own branch and opens a pull request from the change's intent, ship's findings and a
       `Closes #N` for each issue. It turns on GitHub's auto-merge, by rebase, and stops there: the
       worktree, the branch and the folder stay, since the change hasn't landed.
    2. **GitHub merges it** once the rules you set there pass. The plugin never merges a pull request,
       and close never approves or reviews one: a teammate does, with `/sdlc:review-pr` if they like
       (below). Where GitHub refuses auto-merge, close gives its reason, and a person uses *Rebase and
       merge*.
    3. **A later run goes on from where it stands.** Still open, it says how: approvals, checks,
       auto-merge. With the base branch moved, or the change shipped again, it rebases the change, makes
       its `Close` commit anew and updates the same pull request. With a teammate's commits on the
       change's branch, it asks to fold them in (*A teammate's commits*, below). Merged, it checks what
       landed, brings the local base branch up to it, archives the change, runs its deploy and cleanup,
       and removes the worktree and the branch. It makes no commit then, and pushes nothing. Closed
       unmerged, it names the two ways on: `/sdlc:drop`, which withdraws a pull request still open, or
       reopening it.

    One yes covers all of that for the change. Close asks again only when what it named has changed: the

### Call 48

Command:
    sed -n 385,420p docs/REFERENCE.md | grep -n "base branch\|commit\b\|its commit\|read" | head
Exit: 0
Stages: 0 0 0
Output:
    15:date, merge it by hand, wait. GitHub says a branch is behind only where the base branch requires it
    18:They read it through the tracker: `status` and a running board each ask for a pull request at most
    20:and as often for one list of the pull requests open into the base branch, the newest 100, for the
    21:teammates' changes among them (`■ On the remote`, *`.sdlc/work/` and worktrees*). `status` gives all its reads ten seconds together and keeps them in
    23:that cache, or its own reading in memory when newer, which it refreshes in the background, so a page
    24:never waits for GitHub. A pull request that couldn't be read keeps what close last saw, with
    25:`(GitHub couldn't be read: <why>)` after it, or `(not read yet)`. Close never uses these readings:
    26:it makes its own. With `land = "local"`, or a tracker that reads no pull requests, none is made.
    31:issue and those on its `closes:` line. Your `intent.md` isn't edited, and a commit's message goes as

### Call 49

Command:
    awk 'NR>=361 && NR<=520' docs/REFERENCE.md | grep -n "To switch\|as the base branch\|committed" | head
Exit: 0
Stages: 0 0 0
Output:
    145:The files it wrote go back as the base branch has them, and `refs/sdlc/proposed/<branch>` keeps the

### Call 50

Command:
    grep -n "\*\*To switch\*\*\|To switch" docs/REFERENCE.md | head -3
Exit: 0
Stages: 0 0
Output:
    542:**To switch,** answer `pr` to `/sdlc:setup`'s landing question. On a repo tracked on GitHub, setup
    972:changes land through pull requests (*Landing through a pull request*, To switch), so that repo's
    1059:(*Landing through a pull request*, To switch): the same rule that makes `readiness` say `complete:

### Call 51

Command:
    sed -n 542,560p docs/REFERENCE.md
Exit: 0
Output:
    **To switch,** answer `pr` to `/sdlc:setup`'s landing question. On a repo tracked on GitHub, setup
    asks it once, on a first setup or the next one after an update while `[git] land` is unset:
    whether changes land through pull requests. With it, the facts `sdlc.py pr-check --setup` reads
    from GitHub: whether the base branch requires pull requests, whether an organisation owns the repo,
    and how many people committed to the base branch in the last 90 days, each `unknown` where GitHub
    won't say, and a recommendation only when they settle it. Either answer is written, `land =
    "local"` included, so it is never asked again. A `pr` that `pr-check` refuses writes nothing, and
    setup says each prerequisite unmet with what to do. On an update whose register is still a file,
    the register moves first: `/sdlc:setup register`, then `/sdlc:setup` asks again. On a first setup
    a `pr` puts the register on issues from the start. `sdlc.py pr-check` itself changes nothing and
    lists each of these as `met`, `unmet` or `unknown`, with what to do:

    - the GitHub tracker, changes numbered by its issues, a remote, and `gh` signed in;
    - GitHub's next issue number above every change number the repo has used (`.sdlc/last-id`, the
      change folders, open changes' worktrees, and each `Close` or `Drop` commit), or a change would
      take a number twice. When it isn't, it says how many issues short GitHub is: open and close that
      many, or wait. It files none itself;
    - the register on GitHub's issues (`[register] backend = "issues"`), since `/sdlc:idea`,
      `/sdlc:bug` and `/sdlc:triage` would otherwise commit to a base branch no pull request carries:

### Call 52

Command:
    uv run --group dev pytest -q --static 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........                                                                 [100%]
    8 passed, 724 deselected in 9.37s

### Call 53

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 679 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 6.255 tests/test_release_lifecycle.py
    remote-gate-time 65.672 tests/test_release_pull_request.py
    remote-gate-time 7.083 tests/test_resolve.py
    remote-gate-time 5.016 tests/test_setup_lifecycle.py
    remote-gate-time 2.326 tests/test_ship_rounds.py
    remote-gate-time 17.526 tests/test_stage_lifecycle.py
    remote-gate-time 2.215 tests/test_stalled.py
    remote-gate-time 2.502 tests/test_tune.py
    remote-gate-time 0.972 tests/test_upstream.py
    remote-gate-time 14.254 tests/test_windows.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_land.py::test_an_unparsable_config_is_a_commands_signal - KeyError: 'batch'
    Remote gate red (red at gate (3): pytest): run 52642396544
    679-broken-base-config-refuses-a-landing: the remote gate warns: the gate mirror's Actions budget runs out in about 2.0 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $1 would carry it there

### Call 54

Command:
    grep -n "def test_an_unparsable_config_is_a_commands_signal" -A30 tests/test_land.py
Exit: 0
Output:
    8255-        "run can't be read"
    8256-    )
    8257-    assert entry["signal_kinds"][entry["signals"].index(said)] == "commands", entry
    8258-    assert entry["commands"] == [], "a signal, with nothing to list"
    8259-    assert SETS_CLAUSE not in out["details"] and "What a close runs" not in out["shown"]
    8260-    _config(root, "[commands\n")
    8261-    _sets(tree, "[commands]\nland_deploy = 'x'\n")
    8262-    _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    8263-    [entry] = out["batch"]
    8264-    assert out["excluded"] == [] and entry["signals"] == [said.replace("the change", "main")]
    8265-
    8266-
    8267-@needs_uv
    8268-def test_land_by_auto_refuses_a_change_that_sets_a_close_key(tmp_path) -> None:
    8269-    """452 R7: `land --by auto`'s recheck refuses a change that sets `land_deploy`, naming the
    8270-    signal, since the gate is the person's."""
    8271-    root = _repo(tmp_path)
    8272-    tree = _ready(root, "sets", "sets'")
    8273-    _sets(tree, "[commands]\nland_deploy = 'make deploy {id}'\n")
    8274-    got = factory.landing._land_readiness(tree, _folder(tree), "auto")

### Call 55

Command:
    grep -n "^def _config\b\|^def _config(" -A10 tests/test_land.py | head -14; grep -n "^def _run(" -A8 tests/test_land.py
Exit: 0
Output:
    852:def _config(root: Path, text: str) -> None:
    853-    """The base branch's `.sdlc/config.toml`, committed on main before any change is made."""
    854-    (root / ".sdlc").mkdir(exist_ok=True)
    855-    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
    856-    _git(root, "add", "-A")
    857-    _git(root, "commit", "-q", "-m", "config")
    858-
    859-
    860-def _with_cases(monkeypatch, scope: list[str]) -> None:
    861-    """`sdlc.py` as it is, but for `preflight`, which says the diff reaches skills' cases: a
    862-    scratch repo has none (`_cases_report()` is `available: false` outside this plugin's repo)."""
    64:def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    65-    code = fn(*args, **kwargs)
    66-    return code, json.loads(capsys.readouterr().out)
    67-
    68-
    69-# ---------------------------------------------------------------- finding its own sdlc
    70-
    71-
    72-def _plugin(root: Path, name: str, version: str) -> None:

### Call 56

Command:
    uv run --group dev pytest -q tests/test_land.py -k "unparsable_config_is_a_commands_signal" 2>&1 | tail -2; grep -rn "doesn't parse at\|won't parse" tests/test_land*.py tests/test_autopilot*.py tests/test_train*.py 2>/dev/null | grep -v "679" | head
Exit: 0
Stages: 0 0 0
Output:
    .                                                                        [100%]
    1 passed, 366 deselected in 1.95s
    tests/test_land.py:8245:    """452 R3: a change whose config won't parse is a `commands` signal saying where, never an
    tests/test_land.py:8255:        "sets what a close runs: .sdlc/config.toml doesn't parse at the change: what its closes "
    tests/test_land.py:8265:    assert [r for r in out["refusals"] if "on main won't parse" in r], out
    tests/test_land_pr.py:243:        (_unparsable, "on main won't parse"),

### Call 57

Command:
    uv run --group dev pytest -q --static 2>&1 | tail -1 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 679 2>&1 | grep -vE "^remote-gate-time" | tail -8
Exit: 0
Stages: 0 0 0
Output:
    8 passed, 724 deselected in 2.20s
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    679-broken-base-config-refuses-a-landing: the remote gate warns: the gate mirror's Actions budget runs out in about 2.0 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $1 would carry it there

### Call 58

Command:
    git status --short
Exit: 0
Output:
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M scripts/closing.py
     M scripts/retro.py
     M scripts/sdlc.py
     M tests/test_land.py
     M tests/test_land_pr.py
     M tests/test_pull_request.py
     M tests/test_record_pull_request.py
     M tests/test_register_move.py
     M tests/test_release_pull_request.py
    ?? .sdlc/work/679-broken-base-config-refuses-a-landing/

