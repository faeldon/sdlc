# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 92133dc4-99db-4cb0-b763-7486411ab7d3
Task: build

### Call 1

Command:
    ls .sdlc/work/587-pin-what-no-test-proves/ && cat .sdlc/work/587-pin-what-no-test-proves/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    listing, so the test comes first.

    ## Approach

    1. **The digest test,** in the factory's train or gate tests: build a change, take a round gate
       with `round_remote` standing in for `check` before `build/round-1.md` exists, write the report
       and reviews, then read `land_rest_for()` for the landing on a host config that sets
       `commands.land_rest`. Assert the same digest and the `rest` step.
    2. **The lagging-listing test,** in `tests/test_register_github.py`: the fake tracker's listing
       hides each write until a later read. Stop the run after each write and rerun it, as the two
       existing tests do. Run it against `once()` with each skip removed in turn to show it fails. If
       it can't be made to fail, the skips go and the reason is recorded.
    3. **The star-run case,** in `tests/test_pull_request.py`: add the long star run to
       `test_prose_with_no_pair_is_sent_as_it_is`'s cases, under a time bound.

    Nits taken in: 2026-12-24-26.
    ?? .sdlc/work/587-pin-what-no-test-proves/
    5625cd42 Close 583-left-out-at-begin-needs-you
    9bee7630 A change the train leaves out at begin shows under Needs you
    eb2f68f7 Close 580-far-behind-conflict-to-the-resolver

### Call 2

Command:
    grep -n "task box\|\[-+\]\|CLOSING\|_RE = \|re.compile" scripts/trackers/github.py | head -30; grep -n "test_prose_with_no_pair_is_sent_as_it_is" -A40 tests/test_pull_request.py
Exit: 0
Output:
    483-    named, written, called = set(), set(), set()
    484-    for name, function, body in _script_functions():
    485-        texts = [n.value for n in ast.walk(body) if isinstance(n, ast.Constant)]
    486-        texts = [t for t in texts if isinstance(t, str) and t != ast.get_docstring(body, False)]
    487-        if any("/reviews" in t or "PullRequestReview" in t for t in texts):
    488-            named.add((name, function))
    489-            if {"--method", "--input", "-X", "-f", "-F"} & set(texts):
    490-                written.add((name, function))
    491-        if any(isinstance(n, ast.Attribute) and n.attr == "review" for n in ast.walk(body)):
    492-            called.add((name, function))
    493-    assert named == {("github.py", "review"), ("github.py", "reviewed")}, named
    494-    assert written == {("github.py", "review")}, written
    495-    assert called == {("pull_review.py", "review_post")}, called
    496-
    497-
    498-def _script_functions():
    499-    """Every function and method of every script, as (file, name, its tree)."""
    500-    for path in [*(ROOT / "scripts").rglob("*.py"), *(ROOT / "plugins").rglob("scripts/*.py")]:
    501-        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
    502-            if isinstance(node, ast.FunctionDef):

### Call 3

Command:
    sed -n 52,82p scripts/trackers/github.py; sed -n 425,462p tests/test_pull_request.py; grep -n "timeout" pyproject.toml tests/conftest.py | head
Exit: 0
Output:
        task list's box after the marker, and a link whose text is `x` is still a link."""
        defused = sdlc._tracker_module("github").Tracker.defused
        assert defused(text) == sent
        assert defused(sent) == sent


    @pytest.mark.portable
    @pytest.mark.parametrize(
        "text",
        [
            "see #12", "the fix for drafts", "## Fix\n\nA fixed width.\n", "prefixes #12",
            "closing #12", "fixture/repo#12", "fix #12abc", "fixes `#12`", "close it, as #12 says",
            "Fixed: 12 of them", "https://github.com/o/fix/issues/12", "",
            "the fix - #12", "a fix 1. #12", "Fix:\n1.5 #12", "Fix:\n- see #12", "fix & #12",
            "fixes [the bug](#12)", "fixes [the bug](https://example.com) in #12",
            "see\n- [ ] #12", "Fix:\n- [ ] see #12", "Fix:\n- [y] #12", "the fix [ ] #12",
        ],
    )  # fmt: skip
    def test_prose_with_no_pair_is_sent_as_it_is(text) -> None:
    tests/conftest.py:431:    # one killed by a timeout is still counted; then it answers from the state as it is by then.

### Call 4

Command:
    head -30 scripts/trackers/github.py | grep -n import; uv run --group dev python -c "import sys;print(sys.version)"; grep -n "def _tracker_module" -A15 scripts/sdlc.py
Exit: 0
Output:
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 11ms
    3.12.12 (main, Oct 28 2025, 11:52:25) [Clang 20.1.4 ]
    9333:def _tracker_module(name: str):
    9334-    """`scripts/trackers/<name>.py`, loaded by path once."""
    9335-    mod = _TRACKERS.get(name)
    9336-    if mod is None:
    9337-        spec = importlib.util.spec_from_file_location(
    9338-            f"sdlc_tracker_{name}", TRACKER_DIR / f"{name}.py"
    9339-        )
    9340-        mod = importlib.util.module_from_spec(spec)
    9341-        spec.loader.exec_module(mod)
    9342-        _TRACKERS[name] = mod
    9343-    return mod
    9344-
    9345-
    9346-def archive_unavailable(home: Path, cfg: dict) -> str | None:
    9347-    """Why close can't archive here, or None when it can. Reads no network."""
    9348-    target = cfg["archive"]["target"]

### Call 5

Command:
    cat > /tmp/587star.py <<'EOF'
    import importlib.util, re, sys, time
    spec = importlib.util.spec_from_file_location("gh", sys.argv[1])
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    broken = m.CLOSING_PAIR_RE.pattern.replace("(?:(?:[-+]|", "(?:(?:[-+*]|")
    assert broken != m.CLOSING_PAIR_RE.pattern
    for name, rx in (("now", m.CLOSING_PAIR_RE), ("broken", re.compile(broken, re.I))):
        for n in (8, 10, 12, 14, 16):
            t = time.time(); rx.sub(lambda x: x[0], "Fix:\n" + "* " * n + "x"); print(name, n, round(time.time() - t, 4))
    EOF
    uv run --group dev python /tmp/587star.py scripts/trackers/github.py
Exit: 0
Output:
    now 8 0.0
    now 10 0.0
    now 12 0.0
    now 14 0.0
    now 16 0.0
    broken 8 0.0001
    broken 10 0.0005
    broken 12 0.002
    broken 14 0.008
    broken 16 0.0317

### Call 6

Command:
    grep -n "class _Run" -A80 scripts/register_github.py
Exit: 0
Output:
    557-            n, url, why = self.tracker.open_holder(
    558-                entry["title"], labels_of(entry), seed_body(ident, entry)
    559-            )
    560-            return {"number": n, "url": url}, why
    561-
    562-        held, why = self.once(f"open:{ident}", landed, call)
    563-        if why:
    564-            return None, why
    565-        self.view["seeds"][ident] = held["number"]
    566-        self._opened(held, labels_of(entry), seed_body(ident, entry))
    567-        return held["number"], None
    568-
    569-    def _opened(self, held: dict, labels: set[str], body: str) -> None:
    570-        """A holder this run opened, or found a stopped run had, as the listing would hold it."""
    571-        self.view["issues"].setdefault(held["number"], {
    572-            "number": held["number"], "url": held.get("url"), "state": "OPEN",
    573-            "labels": sorted(labels), "body": body, "comments": [],
    574-        })  # fmt: skip
    575-
    576-    def post(self, ident: str, text: str, entry: dict) -> str | None:

### Call 7

Command:
    grep -n "def test_a_stopped_filing_reruns_once\|def test_a_stopped_retirement_reruns_once" tests/test_register_github.py; sed -n 1,120p tests/test_register_github.py
Exit: 0
Output:
            "state": "OPEN", "labels": [{"name": x} for x in labels], "body": body,
            "comments": comments, "reason": None, "assignees": [], "blockedBy": [],
        }  # fmt: skip


    def _seeded(tmp_path: Path, issues: list[dict]) -> None:
        """The fake GitHub holding `issues`, its clock past every comment they hold."""
        (tmp_path / "gh.json").write_text(
            json.dumps({"issues": issues, "calls": [], "clock": 100}), encoding="utf-8"
        )


    def _holders() -> list[dict]:
        """The register of ENTRIES as issues: the idea and the bug each on its own, the nits on one
        theme's issue."""
        entry = lambda n, cid, text: _comment(n, cid, sdlc.register_github.entry_comment(  # noqa: E731
            sdlc.ENTRY_RE.match(text.splitlines()[0]).group(1) + "-"
            + sdlc.ENTRY_RE.match(text.splitlines()[0]).group(2), text))  # fmt: skip
        return [
            _issue(1, "Reopen drafts", ["sdlc:idea", "theme:drafts", "priority:high"],

### Call 8

Command:
    sed -n 380,480p tests/test_register_github.py; grep -n "once(\|def landed\|def plan\|def write\|def sends\|def _record\|def _read_view\|def _view\|search\|lag" scripts/register_github.py | head -60
Exit: 0
Output:
    507:    def once(self, key: str, landed, call) -> tuple[dict, str | None]:
    532:            def landed():
    543:            held, why = self.once(key, landed, call)
    552:        def landed():
    562:        held, why = self.once(f"open:{ident}", landed, call)
    583:        def landed():
    591:        held, why = self.once(key, landed, call)
    616:        held, why = self.once(
    629:        _, why = self.once(key, lambda: None,
    644:            _, why = self.once(f"block:{number}:{by}", lambda: None,
    650:        _, why = self.once(f"close:{number}", lambda: None,
    655:def write(home: Path, plan: dict):
    720:        _, why = run.once(f"move:{ident}:{new}", lambda: None,
    761:        _, why = run.once(
    790:        _, why = run.once(
    818:        _, why = run.once(
    856:    if (m := SEED_RE.search(holder.get("body") or "")) is None or m.group(1) != ident:
    907:def _post_once(
    929:        return _post_once(home, f"verdict:{number}:{_digest(body)}", number, body,
    966:        return _post_once(

### Call 9

Command:
    sed -n 395,495p scripts/register_github.py; sed -n 576,830p scripts/register_github.py
Exit: 0
Output:
            first = seen["entries"].get(i)
            if comment is None or first is None or first.get("comment") == comment:
                continue
            day = i.rpartition("-")[0]
            new = sdlc.next_entry_ids(run.home, day)[0]
            text = _chunks(plan["text"])[i].replace(f"[{i}]", f"[{new}]", 1)
            body = entry_comment(new, text)
            _, why = run.once(
                f"rename:{i}:{comment}",
                lambda: None,
                lambda c=comment, body=body: (None, run.tracker.edit_comment(c, body)),
            )
            if why:
                return why
            renamed[i] = new
        plan["renamed"] = renamed
        return None


    # ------------------------------------------------------------ a seed's issue, a change's (R12, R13)

### Call 10

Command:
    grep -n "FAKE_GH\|def gh\b\|def gh(" tests/conftest.py | head -30; grep -n "^def fresh" -A30 scripts/register_github.py
Exit: 0
Output:
    163-            _save(home, REGISTER_CACHE, {**kept, "tried": sdlc._checked_now(), "why": why})
    164-        raise OSError(f"GitHub couldn't be read: {why}")
    165-    now = sdlc._checked_now()
    166-    with suppress(OSError):
    167-        _save(home, REGISTER_CACHE, {"checked": now, "tried": now, "why": None, "holders": found})
    168-    return found
    169-
    170-
    171-def cached(home: Path) -> dict:
    172-    """What `REGISTER_CACHE` holds: `checked`, when GitHub last answered, `tried`, when it was
    173-    last asked, `why` it didn't answer then, or None, and `holders`; {} with none."""
    174-    return _load(sdlc.main_root(home), REGISTER_CACHE)
    175-
    176-
    177-def _holders(home: Path) -> list[dict]:
    178-    """The holders a reader that only shows reads: the copy while it is younger than
    179-    `REGISTER_EVERY` seconds (or while the last ask is, when that failed), else GitHub, falling
    180-    back to the copy; raises `OSError` with neither."""
    181-    home = sdlc.main_root(home)
    182-    kept = cached(home)

### Call 11

Command:
    sed -n 335,420p tests/conftest.py; sed -n 480,680p tests/conftest.py | grep -n "issue\|search\|list\|label\|close\|edit\|comment" | head -80
Exit: 0
Output:
    94:        "comments": [], "reason": None, "assignees": every("--assignee"), "blockedBy": [],
    97:if args[:2] == ["issue", "edit"]:
    103:    names = [lb["name"] for lb in i["labels"]]
    104:    names = [x for x in names if x not in every("--remove-label")] + every("--add-label")
    105:    i["labels"] = [{"name": x} for x in names]
    113:            print("issue already has a parent", file=sys.stderr)
    129:    if args[1] == "list":
    134:            # Newest first, as gh lists them, of the one base asked for.
    150:            "headRefOid": None, "mergeCommit": None, "latestReviews": [], "comments": [],
    161:    if args[1] == "edit":
    165:    if args[1] == "close":
    167:        one["comments"].append(args[args.index("--comment") + 1])
    169:if args[:2] == ["issue", "comment"]:
    171:    i["comments"].append(said(sys.stdin.read(), i["url"]))
    172:    done(out=i["comments"][-1]["url"])
    173:if args[:2] == ["issue", "close"]:
    176:    if "--comment" in args:
    177:        i["comments"].append(said(args[args.index("--comment") + 1]))
    179:if args[:2] == ["issue", "view"]:
    186:        # As gh gives it: a GraphQL connection, not a list.

### Call 12

Command:
    sed -n 520,575p tests/conftest.py; sed -n 640,700p tests/conftest.py; grep -n "def holders\|def open_holder\|def edit_holder\|def close_holder\|def post\b\|def post(\|def block\|def edit_comment" -A25 scripts/trackers/github.py | head -200
Exit: 0
Output:
    954-
    955-    def dangling(
    956-        self, recorded: set[int], limit: int = 200
    957-    ) -> tuple[list[dict] | None, str | None]:
    958-        """The open issues labelled `triaged` that `recorded`, the numbers the repo records, doesn't
    959-        name: (issues, None), or (None, why). The core says what the repo records."""
    960-        items, err = self._issues("--label", TRIAGED, fields="number,url,title", limit=limit)
    961-        if items is None:
    962-            return None, err
    963-        return [i for i in items if i.get("number") not in recorded], None
    964-
    965-    def open_numbers(self, limit: int = 1000) -> set[int] | None:
    966-        """The numbers of the repo's open issues, or None when they can't be listed."""
    967-        items, _ = self._issues(fields="number", limit=limit)
    968-        return None if items is None else {i["number"] for i in items if "number" in i}
    969-
    970-    def open_marks(self, limit: int = 1000) -> dict[int, dict] | None:
    971-        """Each open issue's number, whether it is `triaged` and `needs_info`, and its comments'
    972-        bodies, in one listing, or None when they can't be listed: what `mark()` would view one
    973-        issue at a time, so core can pass over an issue already marked."""

### Call 13

Command:
    grep -n "def plan_text" -A70 scripts/register_file.py | grep -n "resumed\|skipped\|file\b\|\"file\"" 
Exit: 0
Output:
    6:92-    resumed: frozenset = frozenset(),
    9:95-    issues backend (`register_github.py`) runs on the text it renders. `resumed` names the ids a
    11:97-    for word is `skipped`, updated already or retired already is done, never refused."""
    13:99-    if was is None and edits["file"] and not landing:
    15:101-    out: dict = {"file": [], "update": [], "retire": [], "gone": [], "skipped": [], "clash": [],
    24:110-        elif i in resumed:
    31:117-            _changed(out, i, lines != made or i in resumed, f"{i}: the update changes nothing: "
    39:125-            _changed(out, i, lines != made or i in resumed, f"{i}: `Set` changes nothing: its "
    45:131-    for i in edits["file"]:
    49:135-            out["file"].append(i)
    50:136-        elif (landing or i in resumed) and _plain("".join(lines[slice(*left[i])])) == chunk:
    51:137-            out["skipped"].append(i)

### Call 14

Command:
    grep -n "landed\|sending" scripts/register_github.py; sed -n 900,930p scripts/register_github.py; grep -n "def _writes" -A8 tests/test_register_github.py; grep -n "sensitive" -A12 .sdlc/config.toml | head -30
Exit: 0
Output:
    145-    verbs = (["issue", "create"], ["issue", "edit"], ["issue", "comment"], ["issue", "close"])
    146-    return [c for c in state["calls"] if c[:2] in verbs or (c[:1] == ["api"] and "--method" in c)]
    147-
    148-
    149-def _labels(issue: dict) -> set[str]:
    150-    return {lb["name"] for lb in issue["labels"]}
    151-
    55:sensitive = [
    56-  ".claude-plugin/",
    57-  ".claude/settings.json",
    58-  "scripts/trackers/",
    59-  "check.sh",
    60-  ".github/workflows/",
    61-  "tests/remote_gate.py",
    62-  "scripts/closing.py",
    63-  "scripts/register_file.py",
    64-  "scripts/register_github.py",
    65-  "plugins/factory/scripts/landing.py",
    66-  "plugins/factory/scripts/autopilot.py",
    67-  "plugins/factory/scripts/train.py",

### Call 15

Command:
    grep -n "_changed_with_fork\|def land_rest_for\|land_rest\|round_remote\|Changed:" plugins/factory/scripts/*.py | head -60
Exit: 0
Output:
    plugins/factory/scripts/factory.py:10075:    `remote`, the base branch naming `round_remote`, is set; else `small`. Pure."""
    plugins/factory/scripts/factory.py:10137:        size = command_kind(command, remote=_round_remote(root))
    plugins/factory/scripts/factory.py:11357:                f"Changed: {', '.join(changed) or 'nothing'}."
    plugins/factory/scripts/landing.py:3788:    a `land_rest` run, else `full` (484 R11)."""
    plugins/factory/scripts/landing.py:3789:    return "reused" if exit_ == "reused" else "rest" if scope == "land_rest" else "full"
    plugins/factory/scripts/landing.py:3843:    folder as `SDLC_CHANGED` does (`_changed_with_fork()`)."""
    plugins/factory/scripts/train.py:23:`[commands] land_rest`, what its round check left out (`reusable_gate()`, the one rule, 484), and
    plugins/factory/scripts/train.py:956:    one, when `land_rest_for()` gives one, names it in the step's `rest`, which `gate --land` runs
    plugins/factory/scripts/train.py:979:            if rest := land_rest_for(trees[name], state["base"], found):
    plugins/factory/scripts/train.py:1254:    branch's current `check` (scope `full`) or `round_check` or `round_remote` (scope `round`,
    plugins/factory/scripts/train.py:1275:    # 567 R11: a round attempt may have run the round check off this machine, `round_remote`.
    plugins/factory/scripts/train.py:1276:    keys = ("check",) if found["scope"] == "full" else ("round_check", "round_remote")
    plugins/factory/scripts/train.py:1309:def land_rest_for(tree: Path, base: str, found: dict | None) -> tuple[str, dict] | None:
    plugins/factory/scripts/train.py:1311:    `reusable_gate()`, is a round-scope attempt (484 R4): the base branch's `[commands] land_rest`
    plugins/factory/scripts/train.py:1313:    (`_changed_with_fork()`), only when those paths' digest is the attempt's `Changed:`, so it is
    plugins/factory/scripts/train.py:1317:    command = factory._base_command(tree, base, "land_rest")
    plugins/factory/scripts/train.py:1320:    fork, paths = factory._changed_with_fork(tree, base)
    plugins/factory/scripts/train.py:1385:    while one is left, a reused or `land_rest` one too: either may never run the scan `check`
    plugins/factory/scripts/train.py:1499:    attempt (its `Reused:` line), `{change, from, attempt, tree, ran}`, `ran` the `land_rest`
    plugins/factory/scripts/train.py:1504:    ran = gate.get("command") if gate.get("scope") == "land_rest" else None

### Call 16

Command:
    sed -n 1705,1770p plugins/factory/scripts/factory.py; sed -n 1240,1335p plugins/factory/scripts/train.py; sed -n 7100,7160p plugins/factory/scripts/factory.py
Exit: 0
Output:
            "tree": ran["ran_on"], "untracked": ran["unseen"], "seconds": ran["seconds"],
        })  # fmt: skip
        return 1 if code is None else code


    @memo_call
    def cmd_check(root: Path, ident: str) -> int:
        """Run the base branch's `[commands] check` in the change's worktree, as `gate` does, holding
        a gate's weight in the machine's pool while it runs, less what the agent session that runs it
        already holds (`MACHINE_HELD`, 355 R7), its output straight through and its exit code
        the command's: an agent's full run of the suite, waiting its turn with the gates. Writes
        the machine's own records (its wait's and use's rows, 359, 360, into a factory run's
        `runs/`) and, once the command ends, one row in the records ledger: its verdict by the gate's
        own rule, and the tree it ran on (`_record_check()`, 559). No gate record: `snapshot` takes a
        green one as the round's gate attempt, only while nothing has changed since (`take_check()`).
        With the base branch's `[park] exit` set, the output is caught and printed once the command
        ends, so a busy answer's lines can be read: its code is returned unchanged, with one
        `busy:` line on stderr (222 R14). A wait for a slot past `SLOT_WAIT` exits 1 (R12). Where a
        round gate would run `round_check` and the base branch names `round_remote`, that runs first
        (`_remote_check()`, 571), and runs alone but on its clean `REMOTE_FALLBACK_EXIT`; only when it

### Call 17

Command:
    grep -rn "land_rest_for\|_changed_with_fork\|round_remote" tests/ plugins/factory/tests 2>/dev/null | cut -c1-200 | head -40
Exit: 0
Output:
    tests/test_config_resolution.py:349:    assert not [w for w in out["warnings"] if "round_remote" in w], out["warnings"]
    tests/test_factory_gate.py:274:@pytest.mark.parametrize("key", ["round_remote", "land_remote", "bisect_remote"])
    tests/test_factory_gate.py:422:    """The base branch's `check`, `round_check` and `round_remote`, in a pool of 6 slots: a gate
    tests/test_factory_gate.py:424:    extra = f"round_check = {json.dumps(fast)}\nround_remote = {json.dumps(remote)}\n"
    tests/test_factory_gate.py:450:    `round_remote`, the remote runs first, holding one agent slot (`step: remote-gate`, weight 1)
    tests/test_factory_gate.py:467:    """567 R3: any exit of `round_remote` but 75 decides the attempt, `round_check` never running:
    tests/test_factory_gate.py:487:    assert lines[build - 1] == "Remote: round_remote", lines
    tests/test_factory_gate.py:488:    assert lines.count("Remote: round_remote") == 1 and out["remote"] == "round_remote", out
    tests/test_factory_gate.py:538:    assert "round_remote" in out["why"] and "75" in out["why"] and "round_check" in out["why"]
    tests/test_factory_gate.py:577:                 f"round_remote = {json.dumps(busy)}\n")  # fmt: skip
    tests/test_factory_gate.py:639:                 'round_remote = "echo remote-ran; exit 75"\n')  # fmt: skip
    tests/test_factory_gate.py:645:def test_round_remote_never_runs_outside_a_round_check(tmp_path, capsys, monkeypatch, case):
    tests/test_factory_gate.py:646:    """567 R10: `round_remote` runs only where `round_check` would: never at a landing, nor in a
    tests/test_factory_gate.py:830:        "land_rest_for",
    tests/test_factory_gate.py:2339:def test_a_check_runs_round_remote_first_and_is_taken_as_a_round_gate(
    tests/test_factory_gate.py:2342:    """571: where the base branch names `round_check` and `round_remote`, `check` runs the remote
    tests/test_factory_gate.py:2431:    `round_remote` is the command it ran; a new `check` alone leaves it good."""
    tests/test_factory_gate.py:2440:        extra = f'round_check = "true"\nround_remote = {json.dumps(remote)}\n'
    tests/test_factory_gate.py:2448:    assert {"tree": "README.md", "remote": "round_remote"}[since] in gate["why"], gate
    tests/test_factory_gate.py:2836:        how, ("round_remote", "normal", "round")

### Call 18

Command:
    sed -n 2335,2430p tests/test_factory_gate.py; sed -n 5335,5420p tests/test_train.py
Exit: 0
Output:
    # A line the repo's leak scan refuses, split so this file holds none.
    LEAK = "Seen at /Users/" + "someone/x first.\n"


    def _leaked(tree: Path) -> None:
        """A refused line written in change `tree`'s folder after its round gate, as the person's
        `tell` or a hand edit writes one."""
        with (_folder(tree) / "notes.md").open("a", encoding="utf-8", newline="\n") as f:
            f.write(LEAK)


    @needs_uv
    @pytest.mark.parametrize("ran", ["reused", "land_rest", "check"])
    def test_a_leak_in_the_folder_is_a_red_landing_gate(tmp_path, capsys, ran) -> None:
        """484 D6: a line the leak scan refuses, written in the change's folder after its round gate,
        makes its landing gate red whatever it would have run (a reused PASS, `land_rest`, or
        `check`), with nothing run: the record says `Exit: leak` and names the file and line, never
        the text, and the change is ejected, never closed."""
        if ran == "land_rest":
            root = _round_scoped(tmp_path, "echo rest-ran")

### Call 19

Command:
    grep -n "^def _gated\|^def _round_scoped\|^def _landed_gate_text\|^def _gate_field\|^def _folder\|^def _repo\|^def _commit\|^def _begin\|^def _file_an_idea" tests/test_train.py
Exit: 0
Output:
    805:def _repo(tmp_path: Path, check: str | None = None) -> Path:
    870:def _folder(tree: Path) -> Path:
    947:def _begin(root: Path, capsys, by: str = "auto", *idents: str) -> dict:
    2668:def _file_an_idea(root: Path, capsys, n: int) -> None:
    2741:def _commit(root: Path, paths: dict[str, str], subject: str) -> str:
    2984:def _committed_step(root: Path, name: str) -> dict:
    5108:def _gated(root: Path, capsys, slug: str = "aa", tracked: bool = True) -> Path:
    5290:def _round_scoped(tmp_path: Path, rest: str | None) -> Path:
    5299:def _gate_field(root: Path, name: str) -> str | None:
    5305:def _landed_gate_text(root: Path, name: str) -> str:

### Call 20

Command:
    sed -n 5100,5160p tests/test_train.py; sed -n 5285,5335p tests/test_train.py; sed -n 805,880p tests/test_train.py
Exit: 0
Output:
            "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8", newline="\n"
        )
        (folder / "reviews" / "round-1").mkdir(parents=True)
        for role in REVIEWED:
            (folder / "reviews" / "round-1" / f"{role}.md").write_text(
                verdict(factory, role), "utf-8", newline="\n"
            )
            _recorded(folder / "reviews" / "round-1" / f"{role}.md")
        return tree


    def _folder(tree: Path) -> Path:
        return tree / ".sdlc" / "work" / tree.name


    def _move(root: Path, n: int) -> None:
        """The base branch moves on, touching nothing a change does."""
        (root / f"elsewhere-{n}.txt").write_text("moved on\n", encoding="utf-8")
        _git(root, "add", f"elsewhere-{n}.txt")
        _git(root, "commit", "-q", "-m", f"main moves on, {n}")

### Call 21

Command:
    for f in _change _remote_config _build_report _snapped _attempts _check_rows; do grep -n "^def $f\b" -A22 tests/test_factory_gate.py; done
Exit: 0
Output:
    2035-    return [row for row in map(json.loads, lines) if "check" in row]
    2036-
    2037-
    2038-def _attempts(root: Path, name: str = "round-1.gate.md") -> list[dict]:
    2039-    path = root / ".sdlc" / "work" / NAME / "build" / name
    2040-    return (factory.read_gate_file(path) or {"attempts": []})["attempts"]
    2041-
    2042-
    2043-def test_a_check_records_what_it_ran_in_the_ledger(tmp_path, capfd) -> None:
    2044-    """559 R1: a green and a red `check` each append one ledger row, with what it ran, on which
    2045-    tree and for how long, that vouches for no record and is no person's or `closes:` row."""
    2046-    root = _change(tmp_path)
    2047-    folder = root / ".sdlc" / "work" / NAME
    2048-    red = tmp_path / "red"
    2049-    command = f'test ! -e "{red.as_posix()}"'
    2050-    _gate_config(root, command)
    2051-    (root / "new.txt").write_text("new\n", encoding="utf-8")
    2052-    _checked(root, capfd)
    2053-    tree = factory.worktree_tree(root)
    2054-    red.touch()

### Call 22

Command:
    grep -n "^def _change\b\|^def _build_report\|^def _gate_config\|^def _on_main" -A25 tests/test_factory_gate.py | head -120; grep -n "def cmd_snapshot" -A40 plugins/factory/scripts/factory.py | head -60
Exit: 0
Output:
    5472-    if (gate := take_check(root, folder, n, base)) is not None:
    5473-        out["gate"] = gate
    5474-    return emit(out)
    5475-
    5476-
    5477-@command(
    5478-    "snapshot",
    5479-    "hash what a round's build left, for the next",
    5480-    arg("id"),
    5481-    arg("--round", dest="round", type=int, required=True),
    5482-)
    5483-def cli_snapshot(root: Path, args) -> int:
    5484-    return cmd_snapshot(root, args.id, args.round)
    5485-
    5486-
    5487-def gate_path(folder: Path, n: int) -> Path:
    5488-    return folder / "build" / f"round-{n}.gate.md"
    5489-
    5490-
    5491-def build_hash(folder: Path, n: int) -> str:

### Call 23

Command:
    grep -n "_change\b\|_build_report\|_gate_config\|_on_main" tests/test_factory_gate.py | grep "def \|import" | head; grep -rn "^def _build_report\|^def _change(\|^def _gate_config" tests/ | head
Exit: 0
Output:
    1659:def _second_change(root: Path, tmp_path: Path) -> Path:
    tests/test_git_reads.py:61:def _change(root: Path, name: str, files: dict[str, str] | None = None) -> Path:
    tests/factory_helpers.py:104:def _change(
    tests/factory_helpers.py:155:def _build_report(root: Path, n: int, *lines: str) -> None:
    tests/factory_helpers.py:306:def _gate_config(root: Path, command: str, extra: str = "") -> None:
    tests/test_decision_alternatives.py:28:def _change(tmp_path: Path) -> Path:
    tests/test_output_checks.py:94:def _change(tmp_path: Path, tier: int = 1, stage: str = "build", product: bool = True) -> Path:
    tests/test_intake.py:64:def _change(root: Path, name: str, closes: str) -> Path:
    tests/test_board.py:84:def _change(root: Path, name: str, tier: int, stage: str, title: str, depends: str = "") -> Path:
    tests/test_indicators.py:364:def _change(*paths: str) -> list:
    tests/test_setup_lifecycle.py:776:def _change(root: Path, ident: str, slug: str, stage: str, worktree: bool) -> None:

### Call 24

Command:
    sed -n 100,175p tests/factory_helpers.py; sed -n 300,330p tests/factory_helpers.py; grep -n "def _cores" -A8 tests/*.py | head -12; head -60 tests/test_train.py | grep -n "import\|from"
Exit: 0
Output:
    16:import io
    17:import json
    18:import os
    19:import re
    20:import shutil
    21:import signal
    22:import subprocess
    23:import sys
    24:import threading
    25:import time
    26:from datetime import UTC, datetime
    27:from pathlib import Path
    29:import in_process
    30:import intents
    31:import pytest
    32:from factory_helpers import _recorded, git_calls, said_calls
    33:from train_driver import asked, drive_train, fake_claude, verdict, verified
    34:from uv_run import uv_script
    40:    spec = importlib.util.spec_from_file_location(name, path)
    41:    mod = importlib.util.module_from_spec(spec)

### Call 25

Command:
    sed -n 7600,7620p plugins/factory/scripts/factory.py; grep -n "^def _run\b\|^def _run(" -A5 tests/test_train.py; grep -n "def take_check" -A30 plugins/factory/scripts/factory.py | head -45
Exit: 0
Output:
    6098-    try:
    6099-        why = _check_stale(root, folder, n, base, row, gated)
    6100-    except OSError as e:
    6101-        why = f"the worktree couldn't be compared with the check's: {e}"
    6102-    if why:
    6103-        return {"taken": False, "why": why}
    6104-    unseen = f"Untracked: {row['untracked']}\n" if row["untracked"] else ""
    6105-    # 571: a remote run's attempt is a round one, its scope and told paths' digest as `gate`'s.
    6106-    scope = "Scope: round\n" if row.get("scope") == "round" else ""
    6107-    if scope and row.get("changed"):
    6108-        unseen += f"Changed: {row['changed']}\n"
    6109-    lines = (
    6110-        f"Command: {row['command']}\n{scope}Worktree: {row['tree']}\n{unseen}"
    6111-        f"Build: {build_hash(folder, n)}\nExit: {row['exit']}\nPython: {row['python']}\n"
    6112-        f"From: check, {row['seconds']}s, ended {row['at']}\nTree: unchanged\n"
    6113-    )
    6114-    tail = "    its output went to the session that ran the check\n"
    6115-    path = gate_path(folder, n)
    6116-    try:
    6117-        attempt, why = _add_attempt(root, folder, path, "GATE", "PASS", lines, tail)

### Call 26

Command:
    sed -n 1,40p tests/test_pull_request.py | grep -n "import\|^ROOT\|sdlc ="
Exit: 0
Output:
    5:from __future__ import annotations
    7:import ast
    8:import importlib.util
    9:import json
    10:import os
    11:import re
    12:import subprocess
    13:from datetime import date
    14:from pathlib import Path
    16:import intents
    17:import pytest
    19:ROOT = Path(__file__).resolve().parents[1]
    23:    spec = importlib.util.spec_from_file_location("sdlc_pr", ROOT / "scripts" / "sdlc.py")
    24:    mod = importlib.util.module_from_spec(spec)
    29:sdlc = _load()

### Call 27

Command:
    python3 - <<'EOF'
    p = "tests/test_pull_request.py"
    s = open(p, encoding="utf-8").read()
    old = '''        "see\\n- [ ] #12", "Fix:\\n- [ ] see #12", "Fix:\\n- [y] #12", "the fix [ ] #12",
        ],
    )  # fmt: skip
    def test_prose_with_no_pair_is_sent_as_it_is(text) -> None:
        """532 R4: byte for byte, where no keyword stands right before a reference."""
        assert sdlc._tracker_module("github").Tracker.defused(text) == text
    '''
    new = '''        "see\\n- [ ] #12", "Fix:\\n- [ ] see #12", "Fix:\\n- [y] #12", "the fix [ ] #12",
            "Fix:\\n" + "* " * 40 + "x",
        ],
    )  # fmt: skip
    def test_prose_with_no_pair_is_sent_as_it_is(text) -> None:
        """532 R4: byte for byte, where no keyword stands right before a reference. 587: within a
        time limit, so a long run of `* ` (which a `*` marker named without its box would match in
        ways that grow fourfold per two stars) fails the case rather than hanging the gate."""
        assert _defused_in_time(text) == text


    # A child Python that loads the GitHub tracker by path and prints `defused()` of the JSON text on
    # its stdin: a regex can't be stopped from the process running it, but a child can be killed.
    DEFUSE = (
        "import importlib.util, json, sys\\n"
        "spec = importlib.util.spec_from_file_location('github_tracker', sys.argv[1])\\n"
        "mod = importlib.util.module_from_spec(spec)\\n"
        "spec.loader.exec_module(mod)\\n"
        "print(json.dumps(mod.Tracker.defused(json.load(sys.stdin))))\\n"
    )


    def _defused_in_time(text: str, seconds: float = 30) -> str:
        """`Tracker.defused(text)`, run in a child killed after `seconds`, which fails the test."""
        path = ROOT / "scripts" / "trackers" / "github.py"
        try:
            done = subprocess.run(
                [sys.executable, "-c", DEFUSE, str(path)], input=json.dumps(text),
                capture_output=True, text=True, encoding="utf-8", timeout=seconds,
            )  # fmt: skip
        except subprocess.TimeoutExpired:
            pytest.fail(f"defused() took over {seconds}s on {text[:40]!r}…")
        assert done.returncode == 0, done.stderr
        return json.loads(done.stdout)
    '''
    assert s.count(old) == 1
    s = s.replace(old, new).replace("import subprocess\nfrom datetime", "import subprocess\nimport sys\nfrom datetime")
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_pull_request.py -k test_prose_with_no_pair_is_sent_as_it_is 2>&1 | tail -3
Exit: 0
Output:
    ........................                                                 [100%]
    24 passed, 454 deselected in 1.15s

### Call 28

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_pull_request.py -k test_prose_with_no_pair_is_sent_as_it_is 2>&1 | grep -E "Failed|passed|failed" | tail -4
Exit: 0
Output:
    E           Failed: defused() took over 30s on 'Fix:\n* * * * * * * * * * * * * * * * * *'…
    tests/test_pull_request.py:491: Failed
    1 failed, 23 passed, 454 deselected in 30.69s

### Call 29

Command:
    git diff --stat scripts/trackers/ && uv run --group dev pytest -q tests/test_pull_request.py -k test_prose_with_no_pair_is_sent_as_it_is
Exit: 0
Output:
    ........................                                                 [100%]
    24 passed, 454 deselected in 0.71s

### Call 30

Command:
    python3 - <<'EOF'
    p = "tests/conftest.py"
    s = open(p, encoding="utf-8").read()
    old = '''    every_state = "--state" not in args or args[args.index("--state") + 1] == "all"
        found = [i for i in st["issues"] if every_state or i["state"] == "OPEN"]
    '''
    new = '''    every_state = "--state" not in args or args[args.index("--state") + 1] == "all"
        # FAKE_GH_LAG: a listing that lags every write, as GitHub's search index can (587): while it
        # is set, the issues as the first listing under it found them.
        issues = st["issues"]
        if os.environ.get("FAKE_GH_LAG"):
            issues = st.setdefault("lagged", json.loads(json.dumps(st["issues"])))
        found = [i for i in issues if every_state or i["state"] == "OPEN"]
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old2 = '''    monkeypatch.delenv("FAKE_GH_FAIL_AFTER", raising=False)
    '''
    assert s.count(old2) == 1
    s = s.replace(old2, old2 + '''    monkeypatch.delenv("FAKE_GH_LAG", raising=False)
    ''')
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    sed -n 696,712p tests/conftest.py
Exit: 0
Output:
        monkeypatch.delenv("FAKE_GH_FAIL", raising=False)
        monkeypatch.delenv("FAKE_GH_FAIL_FLAG", raising=False)
        monkeypatch.delenv("FAKE_GH_START", raising=False)
        monkeypatch.delenv("FAKE_GH_DEFAULT", raising=False)
        monkeypatch.delenv("FAKE_GH_NOAUTH", raising=False)
        monkeypatch.delenv("FAKE_GH_SLEEP", raising=False)
        monkeypatch.delenv("FAKE_GH_FAIL_PR", raising=False)
        monkeypatch.delenv("FAKE_GH_HOLD_PR", raising=False)
        monkeypatch.delenv("FAKE_GH_REMOTE", raising=False)
        monkeypatch.delenv("FAKE_GH_FAIL_AFTER", raising=False)
        monkeypatch.delenv("FAKE_GH_LAG", raising=False)
        monkeypatch.delenv("FAKE_GH_ASSOC", raising=False)
        return lambda: (
            json.loads(state.read_text(encoding="utf-8"))
            if state.exists()
            else {"issues": [], "calls": []}
        )

### Call 31

Command:
    grep -n "^def _commit\|^def _edit" -A12 tests/test_register_github.py
Exit: 0
Output:
    130:def _edit(root: Path, text: str) -> Path:
    131-    path = Path(sdlc.main_root(root)) / sdlc.REGISTER_EDITS / "edit.md"
    132-    path.parent.mkdir(parents=True, exist_ok=True)
    133-    path.write_text(text, encoding="utf-8", newline="\n")
    134-    return path
    135-
    136-
    137:def _commit(root: Path, capsys, source: Path, **more) -> tuple[int, dict]:
    138-    capsys.readouterr()
    139-    code = sdlc.cmd_inbox_commit(root, source=source, **more)
    140-    return code, json.loads(capsys.readouterr().out)
    141-
    142-
    143-def _writes(state: dict) -> list[list[str]]:
    144-    """Every call the fake GitHub took that writes."""
    145-    verbs = (["issue", "create"], ["issue", "edit"], ["issue", "comment"], ["issue", "close"])
    146-    return [c for c in state["calls"] if c[:2] in verbs or (c[:1] == ["api"] and "--method" in c)]
    147-
    148-
    149-def _labels(issue: dict) -> set[str]:

### Call 32

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k test_a_lagging_listing_reruns_no_landed_write 2>&1 | tail -15
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 36 deselected in 8.69s

### Call 33

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "test_a_lagging_listing_reruns_no_landed_write or reruns_once" 2>&1 | grep -E "^(FAILED|E  +AssertionError)|passed|failed" | head
Exit: 0
Output:
    E           AssertionError: (2, [['issue', 'create', '--title', 'Reopen drafts', '--body-file', '-', ...], ['issue', 'comment', '1', '--body-file'...sue', 'create', '--title', 'Nits: docs', '--body-file', '-', ...], ['issue', 'comment', '4'
    E           AssertionError: (2, [['api', '--method', 'PATCH', 'repos/{owner}/{repo}/issues/comments/1', '--input', '-'], ['issue', 'edit', '1', '-...thod', 'PATCH', 'repos/{owner}/{repo}/issues/comments/2', '--input', '-'], ['issue', 'edit'
    FAILED tests/test_register_github.py::test_a_lagging_listing_reruns_no_landed_write[filing]
    FAILED tests/test_register_github.py::test_a_lagging_listing_reruns_no_landed_write[retirement]
    2 failed, 2 passed, 34 deselected in 11.31s

### Call 34

Command:
    files=$(git grep -l "register_github\|backend = \\\\\?\"issues\|FAKE_GH_FAIL_AFTER" -- tests | tr '\n' ' '); echo $files; uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" $files 2>&1 | grep -E "PROBE587|passed|failed" | tail -5
Exit: 0
Output:
    tests/conftest.py tests/test_autopilot.py tests/test_board.py tests/test_factory_seed.py tests/test_intake.py tests/test_modules.py tests/test_register_github.py tests/test_windows.py

### Call 35

Command:
    echo "cpus=$SDLC_CPUS"; uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" tests/test_register_github.py tests/test_intake.py tests/test_board.py tests/test_factory_seed.py tests/test_autopilot.py tests/test_modules.py tests/test_windows.py > /tmp/587probe.log 2>&1; echo exit=$?; grep -c PROBE587 /tmp/587probe.log; tail -3 /tmp/587probe.log
Exit: 0
Output:
    cpus=1
    exit=0
    0
    ........................................................................ [ 96%]
    ................................................................         [100%]
    1561 passed, 87 skipped in 332.96s (0:05:32)

### Call 36

Command:
    git diff --stat; sed -n 28,50p scripts/register_github.py
Exit: 0
Output:
      reading, it never asks GitHub.
    - `plan(home, edits, at=None, landing=False)`: GitHub read fresh (`fresh()`, raising when it can't
      answer), then `register_file.plan_text()` on the rendered text, so `file`, `update`, `retire`,
      `gone`, `skipped`, `clash` and `refusals` are the file's; an edit the record says a stopped run
      already sent is read as a rerun (`resumed`).
    - `write(home, plan)`: the GitHub writes that make `before` into `after`, each keyed in
      `REGISTER_SENDS`, `sdlc-register-sends.json` in the git common dir, written only behind a yes
      (`sending` before the call, `done` after), so a rerun writes nothing twice: one
      `done` is skipped, and one left `sending` is looked for on GitHub first. A caller may name, by
      id, why each retired entry went: `plan["reasons"]` (a `RETIRE_REASONS` word, closed as not
      planned) or `plan["taken"]` (the change's issue number, closed as completed). It sets
      `plan["issues"]`, what it wrote with each URL, `plan["unlinked"]`, each "blocked by" link it
      couldn't set, and `plan["renamed"]`, R9's. `undo` does nothing: a filed issue isn't unfiled.
    - `files(plan)`: always `{}`: no commit holds a register.

    `sdlc.py` loads this file by path and binds `sdlc` here to a live view of its own names, as it does
    `register_file.py`; `tests/test_modules.py` holds the line between the two. The tracker
    (`scripts/trackers/github.py`) gets dicts and calls `gh`. This repo lists the file in `[review]
    sensitive`.
    """

### Call 37

Command:
    python3 - <<'EOF'
    p = "scripts/register_github.py"
    s = open(p, encoding="utf-8").read()
    reps = [
    ('''  (`sending` before the call, `done` after), so a rerun writes nothing twice: one
      `done` is skipped, and one left `sending` is looked for on GitHub first. A caller''',
    '''  (`sending` before the call, `done` after), so a rerun writes nothing twice: one
      `done` is skipped, even while GitHub's listing lags it, and one left `sending` is sent again
      unless `plan()`'s fresh read shows it landed, which each step reads before it writes. A caller'''),
    ('''    def once(self, key: str, landed, call) -> tuple[dict, str | None]:
            """Run `call` unless the record says it is `done`, or it was left `sending` and `landed()`
            finds it on GitHub: (what the record holds of it, why it failed)."""
            held = sends(self.home).get(key) or {}
            if held.get("state") == "done":
                return held, None
            if held.get("state") == "sending" and (found := landed()):
                _record(self.home, key, state="done", **found)
                return sends(self.home)[key], None
            _record''',
    '''    def once(self, key: str, call) -> tuple[dict, str | None]:
            """Run `call` unless the record says it is `done`: (what the record holds of it, why it
            failed). One left `sending` runs again: a step that could find it landed has looked in
            the fresh read already, before it got here (587)."""
            held = sends(self.home).get(key) or {}
            if held.get("state") == "done":
                return held, None
            _record'''),
    ('''            key = f"open-nits:{theme}:{ident}"

                def landed():
                    n = (self.view["nits"].get(theme) or [None])[0]
                    return {"number": n} if n else None

                def call():''', '''            key = f"open-nits:{theme}:{ident}"

                def call():'''),
    ('''            held, why = self.once(key, landed, call)
                if why:
                    return None, why
                self.view["nits"]''', '''            held, why = self.once(key, call)
                if why:
                    return None, why
                self.view["nits"]'''),
    ('''            return self.view["seeds"][ident], None

            def landed():
                n = self.view["seeds"].get(ident)
                return {"number": n} if n else None

            def call():''', '''            return self.view["seeds"][ident], None

            def call():'''),
    ('''        held, why = self.once(f"open:{ident}", landed, call)''', '''        held, why = self.once(f"open:{ident}", call)'''),
    ('''        key = f"post:{ident}:{_digest(text)}"

            def landed():
                found = self.view["entries"].get(ident)
                return {"number": found["issue"], "comment": found["comment"]} if found else None

            def call():''', '''        key = f"post:{ident}:{_digest(text)}"

            def call():'''),
    ('''        held, why = self.once(key, landed, call)
            if why:
                return why
            self.view["entries"]''', '''        held, why = self.once(key, call)
            if why:
                return why
            self.view["entries"]'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a[:60]
        s = s.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    grep -n "once(" scripts/register_github.py
Exit: 0
Output:
    508:    def once(self, key: str, call) -> tuple[dict, str | None]:
    538:            held, why = self.once(key, call)
    553:        held, why = self.once(f"open:{ident}", call)
    578:        held, why = self.once(key, call)
    603:        held, why = self.once(
    616:        _, why = self.once(key, lambda: None,
    631:            _, why = self.once(f"block:{number}:{by}", lambda: None,
    637:        _, why = self.once(f"close:{number}", lambda: None,
    707:        _, why = run.once(f"move:{ident}:{new}", lambda: None,
    748:        _, why = run.once(
    777:        _, why = run.once(
    805:        _, why = run.once(
    894:def _post_once(
    916:        return _post_once(home, f"verdict:{number}:{_digest(body)}", number, body,
    953:        return _post_once(

### Call 38

Command:
    sed -n 600,640p scripts/register_github.py; sed -n 704,710p scripts/register_github.py; sed -n 745,812p scripts/register_github.py | grep -n "once\|lambda" 
Exit: 0
Output:
                               lambda: (None, self.tracker.close_holder(number, reason)))  # fmt: skip
            return why

            new = run.view["entries"][ident]["issue"]
            body = retired_comment(ident, found["text"], f"→ moved to #{new}", "moved")
            comment = found.get("comment")
            _, why = run.once(f"move:{ident}:{new}", lambda: None,
                              lambda: (None, run.tracker.edit_comment(comment, body)))  # fmt: skip
            # Only a theme's holder is settled; a seed's own issue keeps its body.
            touched.update(n for n, k in ((old, was_kind), (new, kind)) if k == "nit")
    4:        _, why = run.once(
    6:            lambda: None,
    7:            lambda: (None, run.tracker.edit_holder(number, {RETIRED_LABEL}, gone)),
    18:    closed once it holds none."""
    33:        _, why = run.once(
    35:            lambda: None,
    36:            lambda n=number, body=body: (None, run.tracker.edit_holder(n, body=body)),
    61:        _, why = run.once(
    63:            lambda: None,
    64:            lambda c=comment, body=body: (None, run.tracker.edit_comment(c, body)),

### Call 39

Command:
    python3 - <<'EOF'
    import re
    p = "scripts/register_github.py"
    s = open(p, encoding="utf-8").read()
    n0 = s.count("lambda: None")
    s = s.replace("            key, lambda: None, lambda: (None, self.tracker.edit_holder(number, add, remove))\n",
                  "            key, lambda: (None, self.tracker.edit_holder(number, add, remove))\n")
    s = re.sub(r"once\(([^\n]*?), lambda: None,\n", r"once(\1,\n", s)
    s = s.replace("            lambda: None,\n", "")
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    print(n0, s.count("lambda: None"))
    EOF
    uv run --group dev ruff format scripts/register_github.py && uv run --group dev ruff check scripts/register_github.py && git diff scripts/register_github.py
Exit: 0
Output:
    9 1
    1 file reformatted
    E501 Line too long (109 > 100)
      --> scripts/register_github.py:40:101
       |
    38 |   (`sending` before the call, `done` after), so a rerun writes nothing twice: one
    39 |   `done` is skipped, even while GitHub's listing lags it, and one left `sending` is sent again
    40 |   unless `plan()`'s fresh read shows it landed, which each step reads before it writes. A caller may name, by
       |                                                                                                     ^^^^^^^^^
    41 |   id, why each retired entry went: `plan["reasons"]` (a `RETIRE_REASONS` word, closed as not
    42 |   planned) or `plan["taken"]` (the change's issue number, closed as completed). It sets
       |

    Found 1 error.
    [This command modified 1 file you've previously read: scripts/register_github.py. Call Read before editing.]

### Call 40

Command:
    grep -n "lambda: None" scripts/register_github.py; sed -n 36,46p scripts/register_github.py
Exit: 0
Output:
    680:    return (None, why) if why else ((lambda: None), None)
    - `write(home, plan)`: the GitHub writes that make `before` into `after`, each keyed in
      `REGISTER_SENDS`, `sdlc-register-sends.json` in the git common dir, written only behind a yes
      (`sending` before the call, `done` after), so a rerun writes nothing twice: one
      `done` is skipped, even while GitHub's listing lags it, and one left `sending` is sent again
      unless `plan()`'s fresh read shows it landed, which each step reads before it writes. A caller may name, by
      id, why each retired entry went: `plan["reasons"]` (a `RETIRE_REASONS` word, closed as not
      planned) or `plan["taken"]` (the change's issue number, closed as completed). It sets
      `plan["issues"]`, what it wrote with each URL, `plan["unlinked"]`, each "blocked by" link it
      couldn't set, and `plan["renamed"]`, R9's. `undo` does nothing: a filed issue isn't unfiled.
    - `files(plan)`: always `{}`: no commit holds a register.

### Call 41

Command:
    uv run --group dev ruff format --check scripts/register_github.py tests/ && uv run --group dev ruff check scripts/register_github.py tests/conftest.py tests/test_register_github.py tests/test_pull_request.py && git diff scripts/register_github.py | head -150
Exit: 1
Output:
    210 files already formatted
    E501 Line too long (105 > 100)
      --> scripts/register_github.py:41:101
       |
    39 |   skipped, even while GitHub's listing lags it, and one left `sending` is sent again unless
    40 |   `plan()`'s fresh read shows it landed, which each step reads before it writes (587). A caller
    41 |   may name, by id, why each retired entry went: `plan["reasons"]` (a `RETIRE_REASONS` word, closed as not
       |                                                                                                     ^^^^^
    42 |   planned) or `plan["taken"]` (the change's issue number, closed as completed). It sets
    43 |   `plan["issues"]`, what it wrote with each URL, `plan["unlinked"]`, each "blocked by" link it
       |

    Found 1 error.

### Call 42

Command:
    uv run --group dev ruff check scripts/register_github.py && uv run --group dev ruff format --check scripts/register_github.py && git diff scripts/register_github.py | grep "^[-+]" | head -120
Exit: 0
Output:
    -            found = self.view["entries"].get(ident)
    -            return {"number": found["issue"], "comment": found["comment"]} if found else None
    -
    -        held, why = self.once(key, landed, call)
    +        held, why = self.once(key, call)
    -        held, why = self.once(
    -            key, lambda: None, lambda: (None, self.tracker.edit_holder(number, add, remove))
    -        )
    +        held, why = self.once(key, lambda: (None, self.tracker.edit_holder(number, add, remove)))
    -        _, why = self.once(key, lambda: None,
    +        _, why = self.once(key,
    -            _, why = self.once(f"block:{number}:{by}", lambda: None,
    +            _, why = self.once(f"block:{number}:{by}",
    -        _, why = self.once(f"close:{number}", lambda: None,
    +        _, why = self.once(f"close:{number}",
    -        _, why = run.once(f"move:{ident}:{new}", lambda: None,
    +        _, why = run.once(f"move:{ident}:{new}",
    -            lambda: None,
    -            lambda: None,
    -            lambda: None,

### Call 43

Command:
    grep -n -A1 "once(key,$\|once(f\"block:{number}:{by}\",$\|once(f\"close:{number}\",$\|once(f\"move:{ident}:{new}\",$" scripts/register_github.py
Exit: 0
Output:
    614:        _, why = self.once(key,
    615-                           lambda: (None, self.tracker.edit_comment(comment, body)))  # fmt: skip
    --
    629:            _, why = self.once(f"block:{number}:{by}",
    630-                               lambda by=by: (None, self.tracker.block(number, by)))  # fmt: skip
    --
    635:        _, why = self.once(f"close:{number}",
    636-                           lambda: (None, self.tracker.close_holder(number, reason)))  # fmt: skip
    --
    705:        _, why = run.once(f"move:{ident}:{new}",
    706-                          lambda: (None, run.tracker.edit_comment(comment, body)))  # fmt: skip

### Call 44

Command:
    uv run --group dev pytest -q tests/test_register_github.py
Exit: 0
Output:
    ......................................                                   [100%]
    38 passed in 70.78s (0:01:10)

### Call 45

Command:
    python3 - <<'EOF'
    p = "tests/test_train.py"
    s = open(p, encoding="utf-8").read()
    old_sig = '''def _ready(
        root: Path, slug: str, edit: dict[str, str], tier: int = 1, gone: tuple[str, ...] = ()
    ) -> Path:
        """A change made by `sdlc.py new`, in process (`uv`'s path is `test_adoption.py`'s and the
        `train --run` tests'), built (each path in `edit` written, each in `gone` deleted), at `stage:
        test` with the approver's READY and a minor impact, one build round every reviewer passed, as a
        factory run leaves one. Returns its worktree."""'''
    new_sig = '''def _ready(
        root: Path,
        slug: str,
        edit: dict[str, str],
        tier: int = 1,
        gone: tuple[str, ...] = (),
        reported: bool = True,
    ) -> Path:
        """A change made by `sdlc.py new`, in process (`uv`'s path is `test_adoption.py`'s and the
        `train --run` tests'), built (each path in `edit` written, each in `gone` deleted), at `stage:
        test` with the approver's READY and a minor impact, one build round every reviewer passed, as a
        factory run leaves one. Returns its worktree. With `reported` false the round is built but
        holds no report, snapshot or review yet, as when the builder's `check` runs (587)."""'''
    assert s.count(old_sig) == 1
    s = s.replace(old_sig, new_sig)
    old_body = '''    for path in gone:
            (tree / path).unlink()
        (folder / "build").mkdir()
        (folder / "build" / "round-1.md").write_text("Built.\\n", encoding="utf-8", newline="\\n")
        hashes = factory._tree_hashes(tree, "main")
        factory.snapshot_path(folder, 1).write_text(
            "".join(f"{digest}  {p}\\n" for p, digest in hashes.items()), encoding="utf-8", newline="\\n"
        )
        (folder / "reviews" / "round-1").mkdir(parents=True)
        for role in REVIEWED:
            (folder / "reviews" / "round-1" / f"{role}.md").write_text(
                verdict(factory, role), "utf-8", newline="\\n"
            )
            _recorded(folder / "reviews" / "round-1" / f"{role}.md")
        return tree
    '''
    new_body = '''    for path in gone:
            (tree / path).unlink()
        if not reported:
            return tree
        (folder / "build").mkdir()
        (folder / "build" / "round-1.md").write_text("Built.\\n", encoding="utf-8", newline="\\n")
        hashes = factory._tree_hashes(tree, "main")
        factory.snapshot_path(folder, 1).write_text(
            "".join(f"{digest}  {p}\\n" for p, digest in hashes.items()), encoding="utf-8", newline="\\n"
        )
        _reviewed(folder)
        return tree


    def _reviewed(folder: Path) -> None:
        """Round 1's reviews, every reviewer passing it, each vouched as a factory run leaves it."""
        (folder / "reviews" / "round-1").mkdir(parents=True)
        for role in REVIEWED:
            (folder / "reviews" / "round-1" / f"{role}.md").write_text(
                verdict(factory, role), "utf-8", newline="\\n"
            )
            _recorded(folder / "reviews" / "round-1" / f"{role}.md")
    '''
    assert s.count(old_body) == 1
    s = s.replace(old_body, new_body)

    anchor = '''@needs_uv
    @pytest.mark.parametrize("case", ["unset", "other-digest"])
    def test_a_round_scope_gate_runs_check_without_its_remainder('''
    test = '''@needs_uv
    def test_a_remote_round_gate_taken_before_the_report_runs_land_rest(tmp_path, capfd) -> None:
        """587: a builder's `check` runs `round_remote` before the round's report exists, and the
        snapshot takes it as the round's gate; the report and the reviews are written after it. With
        `land_rest` set, the landing's own changed paths are the ones the round check was told, so
        their digests match and `land_rest` runs in `check`'s place: the change folder, which the
        round wrote into after its gate, is in neither list (`_changed_with_fork()`)."""
        round_told, land_told = tmp_path / "round-told", tmp_path / "land-told"
        remote = f'printf %s "$SDLC_CHANGED" > {shlex.quote(str(round_told))}'
        rest = f'printf %s "$SDLC_CHANGED" > {shlex.quote(str(land_told))}'
        root = _repo(tmp_path)
        config = (
            '[commands]\\ncheck = "echo full-ran"\\nround_check = "echo round-ran"\\n'
            f"round_remote = {json.dumps(remote)}\\nland_rest = {json.dumps(rest)}\\n"
        )
        _commit(root, {".sdlc/config.toml": config, "aa.txt": "before\\n"}, "the gates")
        tree = _ready(root, "aa", {"aa.txt": "aa\\n"}, reported=False)
        folder, ident = _folder(tree), tree.name.split("-")[0]
        assert not (folder / "build" / "round-1.md").exists()
        assert factory.cmd_check(tree, ident) == 0
        (folder / "build").mkdir(exist_ok=True)
        (folder / "build" / "round-1.md").write_text("Built.\\n", encoding="utf-8", newline="\\n")
        capfd.readouterr()
        assert factory.cmd_snapshot(tree, ident, 1) == 0
        assert json.loads(capfd.readouterr().out)["gate"]["taken"] is True
        _reviewed(folder)
        text = factory.gate_path(folder, 1).read_text(encoding="utf-8")
        assert f"Command: {remote}\\nScope: round\\n" in text and "From: check" in text, text
        [changed] = [x[len("Changed: ") :] for x in text.splitlines() if x.startswith("Changed: ")]
        _file_an_idea(root, capfd, 1)
        _begin(root, capfd)
        readings = drive_train(factory, root, capfd)
        assert readings[-1]["next"] == "done" and readings[-1]["landed"] == [tree.name], readings[-1]
        [gate] = [r for r in readings if r["next"] == "gate"]
        assert gate.get("rest") == rest, gate
        assert f"Command: {rest}\\nScope: land_rest\\n" in _landed_gate_text(root, tree.name)
        told = land_told.read_text(encoding="utf-8")
        assert told == round_told.read_text(encoding="utf-8") == "aa.txt", told
        assert factory.changed_digest(told) == changed


    '''
    assert s.count(anchor) == 1
    s = s.replace(anchor, test + anchor)
    if "\nimport shlex\n" not in s:
        s = s.replace("import shutil\n", "import shlex\nimport shutil\n", 1)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    uv run --group dev ruff format tests/test_train.py && uv run --group dev ruff check tests/test_train.py && uv run --group dev pytest -q tests/test_train.py -k "test_a_remote_round_gate_taken_before_the_report_runs_land_rest" 2>&1 | tail -30
Exit: 0
Output:
            _begin(root, capfd)
            readings = drive_train(factory, root, capfd)
            assert readings[-1]["next"] == "done" and readings[-1]["landed"] == [tree.name], readings[-1]
            [gate] = [r for r in readings if r["next"] == "gate"]
            assert gate.get("rest") == rest, gate
            assert f"Command: {rest}\nScope: land_rest\n" in _landed_gate_text(root, tree.name)
            told = land_told.read_text(encoding="utf-8")
    >       assert told == round_told.read_text(encoding="utf-8") == "aa.txt", told
    E       AssertionError: .sdlc/last-id
    E         aa.txt
    E       assert '.sdlc/last-id\naa.txt' == 'aa.txt'
    E
    E         + .sdlc/last-id
    E           aa.txt

    tests/test_train.py:5415: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_remote_round_gate_taken_before_the_report_runs_land_rest
    1 failed, 384 deselected in 2.44s
    [This command modified 1 file you've previously read: tests/test_train.py. Call Read before editing.]

### Call 46

Command:
    uv run --group dev pytest -q tests/test_train.py -k "test_a_remote_round_gate_taken_before_the_report_runs_land_rest" 2>&1 | tail -3
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 384 deselected in 2.95s

### Call 47

Command:
    uv run --group dev pytest -q tests/test_train.py -k "test_a_remote_round_gate_taken_before_the_report_runs_land_rest" 2>&1 | grep -E "^E |^>|passed|failed" | head -8
Exit: 0
Output:
    >       assert readings[-1]["next"] == "done" and readings[-1]["landed"] == [tree.name], readings[-1]
    E       AssertionError: {'under_way': True, 'next': 'done', 'change': None, 'worktree': None, ...}
    E       assert ('done' == 'done'
    E
    E           done and [] == ['001-aa']
    E
    E         Right contains one more item: '001-aa'
    E         Use -v to get more diff)

### Call 48

Command:
    uv run --group dev pytest -q tests/test_train.py -k "test_a_remote_round_gate_taken_before_the_report_runs_land_rest" 2>&1 | grep -E "^E |^>|passed|failed" | head -6
Exit: 0
Output:
    >       assert gate.get("rest") == rest, gate
    E       AssertionError: {'under_way': True, 'next': 'gate', 'change': '001-aa', 'worktree': '<tmp>/pytest-of-<user>/pytest-360/test_a_remote_round_gate_taken0/host/.claude/worktrees/001-
    E       assert None == 'printf %s "$SDLC_CHANGED" > <tmp>/pytest-of-<user>/pytest-360/test_a_remote_round_gate_taken0/land-told'
    E        +  where None = <built-in method get of dict object at 0x108044500>('rest')
    E        +    where <built-in method get of dict object at 0x108044500> = {'under_way': True, 'next': 'gate', 'change': '001-aa', 'worktree': '<tmp>/pytest-of-<user>/pytest-360/test_a_re
    1 failed, 384 deselected in 2.11s

### Call 49

Command:
    uv run --group dev pytest -q tests/test_train.py -k "test_a_remote_round_gate_taken_before_the_report_runs_land_rest" 2>&1 | grep -E "^E |^>|passed|failed" | head -4
Exit: 0
Output:
    >       assert gate.get("rest") == rest, gate
    E       AssertionError: {'under_way': True, 'next': 'gate', 'change': '001-aa', 'worktree': '<tmp>/pytest-of-<user>/pytest-363/test_a_remote_round_gate_taken0/host/.claude/worktrees/001-
    E       assert None == 'printf %s "$SDLC_CHANGED" > <tmp>/pytest-of-<user>/pytest-363/test_a_remote_round_gate_taken0/land-told'
    E        +  where None = <built-in method get of dict object at 0x107f58680>('rest')

### Call 50

Command:
    git status --short && git diff --stat && uv run --group dev pytest -q tests/test_train.py -k "test_a_remote_round_gate_taken_before_the_report_runs_land_rest or test_a_remote_round_pass_is_reusable or test_a_round_scope_reuse_runs_land_rest or test_a_round_scope_gate_runs_check_without_its_remainder"
Exit: 0
Output:
     M scripts/register_github.py
     M tests/conftest.py
     M tests/test_pull_request.py
     M tests/test_register_github.py
     M tests/test_train.py
    ?? .sdlc/work/587-pin-what-no-test-proves/
     scripts/register_github.py    | 56 +++++++++++++-------------------------
     tests/conftest.py             |  8 +++++-
     tests/test_pull_request.py    | 33 +++++++++++++++++++++--
     tests/test_register_github.py | 38 ++++++++++++++++++++++++++
     tests/test_train.py           | 62 ++++++++++++++++++++++++++++++++++++++++---
     5 files changed, 154 insertions(+), 43 deletions(-)
    .....                                                                    [100%]
    5 passed, 380 deselected in 9.90s

### Call 51

Command:
    git grep -n "looked for on GitHub\|landed()\|FAKE_GH_FAIL_AFTER\|left .sending." -- README.md docs plugins/factory/README.md scripts AGENTS.md .sdlc/*.md | grep -v "^scripts/register_github.py" | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 52

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 587 > /tmp/587check.log 2>&1; echo exit=$?; tail -8 /tmp/587check.log
Exit: 0
Output:
    exit=0
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 53

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k test_prose_with_no_pair_is_sent_as_it_is
Exit: 0
Output:
    ........................                                                 [100%]
    24 passed, 454 deselected in 6.14s

### Call 54

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "lagging_listing or reruns_once"
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed, 34 deselected in 15.79s

### Call 55

Command:
    uv run --group dev pytest -q tests/test_train.py -k "test_a_remote_round_gate_taken_before_the_report_runs_land_rest"
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is un)
Output:
    The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is unsafe. The hook produced th

### Call 56

Command:
    uv run --group dev pytest -q tests/test_train.py -k "test_a_remote_round_gate_taken_before_the_report_runs_land_rest"
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 384 deselected in 1.91s

## Run 2

Session: 92133dc4-99db-4cb0-b763-7486411ab7d3
Task: mend
Replaced: e65eea239663a4aa

### Call 1

Command:
    uv run --group dev ruff check scripts/register_github.py tests/conftest.py tests/test_register_github.py tests/test_pull_request.py tests/test_train.py
Exit: 0
Output:
    All checks passed!

### Call 2

Command:
    uv run --group dev pytest -q tests/test_register_github.py
Exit: 0
Output:
    ......................................                                   [100%]
    38 passed in 75.93s (0:01:15)

### Call 3

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 587
Exit: 0
Output:
    ........................................................................ [ 44%]
    ........................................................................ [ 44%]
    ........................................................................ [ 45%]
    ........................................................................ [ 46%]
    ........................................................................ [ 46%]
    ........................................................................ [ 47%]
    ........................................................................ [ 48%]
    ........................................................................ [ 48%]
    ........................................................................ [ 49%]
    ........................................................................ [ 50%]
    ........................................................................ [ 51%]
    ........................................................................ [ 51%]
    ........................................................................ [ 52%]
    ........................................................................ [ 53%]
    ........................................................................ [ 53%]
    ........................................................................ [ 54%]
    ........................................................................ [ 55%]
    ........................................................................ [ 55%]
    ...........................
    Command did not complete within its 900s timeout and was moved to the background (ID: bp5c6nsjh). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-587-pin-what-no-test-proves/9213

### Call 4

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-587-pin-what-no-test-proves/92133dc4-99db-4cb0-b763-7486411ab7d3/tasks/bp5c6nsjh.output; for i in $(seq 60); do grep -q "Validation passed\|failed\|error" "$f" && break; sleep 10; done; tail -4 "$f"
Exit: 0
Output:
    ✔ Validation passed

    [exited with code 0]

