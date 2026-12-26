# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4b113ca5-41ba-45bb-b6c5-ccbd19a3b89f
Task: build

### Call 1

Command:
    ls .sdlc/work/595-pr-check-covers-a-switch && cat .sdlc/work/595-pr-check-covers-a-switch/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      and leave the fix to the person (open and close placeholder issues, or wait). The plugin never
      files issues to pad the count.
    - Does a repo with no register yet (a fresh setup) pass the register line? Recommended: yes, when
      `backend` is `"issues"`. A file backend with no `inbox.md` is still `unmet`, since the next
      `/sdlc:idea` would create one.

    ## Approach

    In `cmd_pr_check()`, add `_found("register", …)` from `cfg["register"]["backend"]`, its way on
    naming `/sdlc:setup register`. Add `_found("numbers above history", …)`: the highest used number
    is the max of `closed_changes()`, `change_dirs()` and the branches `names_change()` reads, and
    `.sdlc/last-id`. GitHub's next comes from a new GitHub tracker method returning the highest issue
    or pull-request number (`None` when unreadable, giving `unknown`). Put both in `required`, so the
    exit code and `land-check`'s refusal follow with no other change. Update REFERENCE.md's *To switch*
    list, and remove the register line from *Its limits* where the issue register closes it. Test the
    three states of each line with the fake tracker the `pr-check` tests already use.
    ?? .sdlc/work/595-pr-check-covers-a-switch/
    9a073518 Groom the register against the code as it is now
    41dec492 Close 589-register-moves-to-issues
    ad0fb2e4 Move a repo's register to GitHub issues in one approved step

### Call 2

Command:
    grep -n "def cmd_pr_check" -A120 scripts/closing.py | head -200; grep -rn "pr_check\|pr-check" tests/*.py | head -40
Exit: 0
Stages: 0 0
Output:
    tests/test_land_pr.py:440:    """R8: a teammate's commit on the remote's base after the gate: `land --close` runs pr-check
    tests/test_modules.py:62:    "cmd_pr_check",
    tests/test_pull_request.py:2866:def _pr_check(root: Path, capsys) -> tuple[int, dict, dict]:
    tests/test_pull_request.py:2867:    """`pr-check`'s exit, its report, and each line of it by name."""
    tests/test_pull_request.py:2869:    code = sdlc.closing.cmd_pr_check(root)
    tests/test_pull_request.py:2874:def test_pr_check_on_a_repo_that_is_ready(tmp_path, fake, remote, capsys) -> None:
    tests/test_pull_request.py:2879:    code, out, _ = _pr_check(root, capsys)
    tests/test_pull_request.py:2888:    assert "pr-check" in sdlc.COMMANDS and "pr-check" not in sdlc.READ_ONLY
    tests/test_pull_request.py:2921:def test_pr_check_names_each_prerequisite_unmet(
    tests/test_pull_request.py:2927:    code, out, by_name = _pr_check(root, capsys)
    tests/test_pull_request.py:2938:def test_pr_check_s_advice_never_fails_it(tmp_path, fake, remote, capsys) -> None:
    tests/test_pull_request.py:2944:    code, _, by_name = _pr_check(root, capsys)
    tests/test_pull_request.py:2952:def test_pr_check_says_what_it_couldn_t_read(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    tests/test_pull_request.py:2956:    code, _, by_name = _pr_check(root, capsys)
    tests/test_train.py:6871:    --begin` refuses before it writes its state while `sdlc.py pr-check` finds a prerequisite
    tests/test_train.py:6879:    assert code == 1 and out["refusals"][0].startswith("pr-check: tracker is unmet"), out
    tests/test_skills.py:1676:def test_setup_never_allows_pr_check() -> None:
    tests/test_skills.py:1677:    """532 R16: setup only names `pr-check`, which reads the network: no rule of its own, or of the
    tests/test_skills.py:1679:    assert not [r for r in _bash_rules(BY_ID["sdlc:setup"]) if "pr-check" in r]
    tests/test_skills.py:1680:    assert not [r for r in sdlc.ALLOW_RULES if "pr-check" in r]

### Call 3

Command:
    sed -n 2780,2990p tests/test_pull_request.py; grep -n "^def fake\b\|^def remote\b\|def fake(\|def remote(" -A40 tests/test_pull_request.py | head -150
Exit: 0
Stages: 0 0
Output:
    572-    (folder / "intent.md").write_text(text, encoding="utf-8")
    573-    if held:
    574-        (folder / "entries.md").write_text(f"# Entries\n\n{held}", encoding="utf-8")
    575-    assert sdlc.cmd_ship(root, branch[:3]) == 0
    576-    (tree / f"{slug}.txt").write_text("the change\n", encoding="utf-8")
    577-    _git(tree, "add", "-A")
    578-    _git(tree, "commit", "-q", "-m", f"ship {branch}")
    579-    return tree, branch
    580-
    581-
    582-def _close(root: Path, ident: str, capsys, monkeypatch, **flags) -> tuple[int, dict]:
    583-    monkeypatch.chdir(root)
    584-    capsys.readouterr()
    585-    code = sdlc.closing.cmd_close(root, ident, **flags)
    586-    return code, json.loads(capsys.readouterr().out)
    587-
    588-
    589-def _yes(root: Path, ident: str, capsys, monkeypatch, **flags) -> tuple[int, dict]:
    590-    """A close as the skill runs it: `--check`, then the run, given what its question named."""
    591-    _, shown = _close(root, ident, capsys, monkeypatch, check_only=True, **flags)

### Call 4

Command:
    grep -n "def \|graphql" scripts/trackers/github.py | head -80; sed -n 1,190p tests/test_pull_request.py | grep -n "GITHUB\|PR =\|def _repo\|def gh\|fake_gh\|conftest" 
Exit: 0
Stages: 0 0
Output:
    1144:    def titles(self, numbers: list[int]) -> list[dict]:
    1153:    def _parent_of(issue: dict) -> int | None:
    1157:    def _set_parent(self, ref: str, parent: int | None, have: int | None) -> str | None:
    1172:    def _comment_once(self, ref: str, seen: dict, comment: str, marker: str) -> str | None:
    1181:    def mark(
    1219:    def unmark(self, number: int, comment: str, marker: str) -> str | None:
    1234:    def needs_info(self, number: int, comment: str) -> str | None:
    1259:    def _wanted(change: dict) -> set[str]:
    1268:    def _managed(change: dict) -> set[str]:
    1273:    def _reconcile(self, url: str, change: dict) -> tuple[list[str], list[str], str | None]:
    1324:    def _sub_issues(self, change: dict, seen: dict, done: list[str], skipped: list[str]) -> None:
    3:`tests/conftest.py`'s fake, which merges a pull request in that repository the way GitHub does."""
    33:GITHUB = '[archive]\ntarget = "github"\n'
    34:PR = GITHUB + '[git]\nland = "pr"\n'
    44:def _repo(tmp_path: Path, config: str = PR, remote: bool = True) -> Path:
    117:    root = _repo(tmp_path, GITHUB + land)
    131:    root = _repo(tmp_path, GITHUB + '[git]\nland = "squash"\n')
    142:    root = _repo(tmp_path, GITHUB)
    158:    root = _repo(tmp_path, GITHUB)
    182:    _push_theirs(clone, "main", {".sdlc/config.toml": GITHUB}, "Back to local")

### Call 5

Command:
    sed -n 319,392p scripts/trackers/github.py; sed -n 670,690p scripts/trackers/github.py; grep -n "next_guess" -r scripts | head; sed -n 30,60p tests/test_pull_request.py
Exit: 0
Output:
        return out.stdout.strip()


    def _repo(tmp_path: Path, config: str = PR, remote: bool = True) -> Path:
        """A repo that ignores its change worktrees, with `origin` a bare repo holding its `main`."""
        root = tmp_path / "repo"
        (root / ".sdlc" / "work").mkdir(parents=True)
        (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
        (root / ".sdlc" / "work" / "inbox.md").write_text("# Register\n", encoding="utf-8")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        if remote:
            bare = _bare(tmp_path)
            bare.parent.mkdir(parents=True)
            _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))
            _git(root, "remote", "add", "origin", str(bare))
            _git(root, "push", "-q", "origin", "main")
        return root

### Call 6

Command:
    sed -n 3130,3200p scripts/sdlc.py; grep -n "def next_id\|def _used\|def used_ids\|def highest\|def claim\b\|def _taken\|def taken" scripts/sdlc.py; grep -n "issues?state=all\|per_page=1\|\.number // 0" tests/conftest.py
Exit: 0
Output:
        for read in readers:
            with suppress(OSError, UnicodeDecodeError):
                texts.append(read())
        return texts


    def next_entry_ids(home: Path, day: str, count: int = 1) -> list[str]:
        """The next `count` register ids for entries dated `day` (`YYYY-MM-DD-n`): one past the highest
        `n` that day in the register of every checkout of the repo, uncommitted edits included, and in
        every commit on any branch that ever added or removed one, so an id deleted since is never
        handed out again; and in every change's `entries.md`, on disk and in any commit, so an id
        held until close is never handed out twice. A space of its own: never a change number, never
        the tracker's. With the register on issues (558), every entry marker on GitHub too, read
        fresh, on open and closed issues alike; it raises `OSError` when GitHub can't answer, and
        never guesses."""
        on_github = register_github.ids_used(home, day) if register_of(home) is register_github else []
    1497:def _used(root: Path) -> list[tuple[str, str]]:
    3148:def next_id(home: Path) -> str:
    3252:def claim(
    13874:def taken_lines(text: str) -> str:

### Call 7

Command:
    grep -n "def _highest\|def _history_highest\|def _number\b\|def _number(" -A22 scripts/sdlc.py | head -90; grep -n "issues?state\|\"api\"" tests/conftest.py | head
Exit: 0
Stages: 0 0
Output:
    9540-
    9541-
    9542-# The issue's placeholders. A host template (`.sdlc/templates/issue.md`) may use any of them; the
    9543-# marker line is the script's, above the template, so no template can lose it.
    9544-ISSUE_FIELDS = (
    9545-    "title", "name", "tier", "stage", "impact", "branch", "commit", "depends_on", "updated",
    9546-    "problem", "outcome", "artifacts",
    9547-)  # fmt: skip
    9548-ARTIFACT_ORDER = {
    9549-    "intent.md": 0, "spec.md": 1, "plan.md": 2, "notes.md": 3, "checks.md": 4, "findings.md": 5,
    9550-}  # fmt: skip
    9551-HEADING_RE = re.compile(r"^(#{1,6}) ")
    9552-
    390:if " ".join(args[:2]) in writes or (args[:1] == ["api"] and "--method" in args):
    486:if args[:2] == ["api", "user"]:
    488:if args[:2] == ["api", "graphql"]:
    514:if args[0] == "api" and asked:
    534:if args[0] == "api" and "--method" in args and "/issues/comments/" in " ".join(args):
    546:if args[0] == "api" and any(a.startswith("repos/") and "/issues/comments?" in a for a in args):
    573:if args[0] == "api":

### Call 8

Command:
    sed -n 1490,1537p scripts/sdlc.py; sed -n 505,600p tests/conftest.py; grep -n "next_guess\|per_page=1" -r tests | head
Exit: 0
Stages: 1 0
Output:
            if fail == "repo":
                print("boom", file=sys.stderr)
                done(1)
            name = os.environ.get("FAKE_GH_DEFAULT", "main")
            done(out=json.dumps({"defaultBranchRef": {"name": name}}))
        done(out="o")
    if args[:2] == ["project", "list"]:
        if fail == "project":
            print("error: your authentication token is missing required scopes [read:project]\n"
                  "To request it, run:  gh auth refresh -s read:project", file=sys.stderr)
            done(1)
        done(out=json.dumps(st.get("projects", [])))
    if args[:2] == ["issue", "list"]:
        keys = ["number", "title", "url", "state"]
        if "--json" in args:
            keys = args[args.index("--json") + 1].split(",")
        wanted = args[args.index("--state") + 1] if "--state" in args else "all"
        # FAKE_GH_LAG: a listing that lags every write, as GitHub's search index can (587): while it
        # is set, the issues as the first listing under it found them.
        issues = st["issues"]

### Call 9

Command:
    grep -n "def top\|^fail\|fail = \|FAKE_GH_FAIL\b\|FAKE_GH_DOWN\|def pr_fails" -A4 tests/conftest.py | head -50
Exit: 0
Stages: 0 0
Output:
    370-
    371-def every(flag):
    --
    425:def pr_fails(what):
    426-    # FAKE_GH_FAIL_PR names the pull request call that fails, as the network or GitHub would.
    427-    if what in os.environ.get("FAKE_GH_FAIL_PR", "").split(","):
    428-        print("boom", file=sys.stderr)
    429-        return True
    --
    464:# FAKE_GH_FAIL=all fails every call, as a signed-out gh or a dead network would (590).
    465-if fail == "all":
    466-    print("boom: gh can't reach GitHub", file=sys.stderr)
    467-    done(1)
    468-# An edit carrying this flag fails, as GitHub refuses one field and not the rest.
    --
    733:    monkeypatch.delenv("FAKE_GH_FAIL", raising=False)
    734-    monkeypatch.delenv("FAKE_GH_FAIL_FLAG", raising=False)
    735-    monkeypatch.delenv("FAKE_GH_START", raising=False)
    736-    monkeypatch.delenv("FAKE_GH_DEFAULT", raising=False)
    737-    monkeypatch.delenv("FAKE_GH_NOAUTH", raising=False)

### Call 10

Command:
    sed -n 1,60p tests/test_modules.py; grep -n '"register"' scripts/sdlc.py | head -5; grep -n "def _found" -A10 scripts/closing.py
Exit: 0
Output:
        "_hand_back",
        "_lock_depth",
        "_main_lock",
        "_inherit_lock",
    446:    "register": {
    523:    backend = cfg["register"]["backend"]
    1043:            "register": str(register_path(work_dir(root))),
    1052:        "register": dict(zip(("backend", "conflict"), register_backend(root), strict=True))
    1053:        | {"groom_after_changes": base_config(root)["register"]["groom_after_changes"]},
    5426:def _found(name: str, state: bool | None, do: str) -> dict:
    5427-    """One line of `pr-check`: `met`, `unmet` or, when it can't be told, `unknown`, with what to do
    5428-    unless it is met."""
    5429-    said = {True: "met", False: "unmet", None: "unknown"}[state]
    5430-    return {"name": name, "state": said, **({} if state else {"do": do})}
    5431-
    5432-
    5433-def _part_closed(main: Path, trunk: str) -> list[str]:
    5434-    """The changes a stopped close left part way: landed on the base branch with their folder still
    5435-    in its tree, or closed there with their worktree still here."""
    5436-    work = f"{trunk}:{sdlc.work_rel(main)}"

### Call 11

Command:
    sed -n 440,455p scripts/sdlc.py; sed -n 515,540p scripts/sdlc.py; grep -n "def register_backend" -A25 scripts/sdlc.py
Exit: 0
Output:
    11599-def register_of(root: Path):
    11600-    """The backend that holds the register of the repo `root` is in, with the four calls
    11601-    `scripts/register_file.py`'s docstring gives: the one place one is chosen. The file, unless
    11602-    the base branch says `issues` with the GitHub tracker; one that says `issues` without it reads
    11603-    nothing and writes nothing (`_Unreadable`)."""
    11604-    backend, why = register_backend(root)
    11605-    if why:
    11606-        return _Unreadable(why)
    11607-    return register_github if backend == "issues" else register_file
    11608-
    11609-
    11610-def leftover_register(root: Path) -> str | None:
    11611-    """With the register on issues, what the base branch's `.sdlc/work/inbox.md` still holds, as
    11612-    one line naming the way on, a move (589 R13); None when it holds no entry (558 R19), as after a
    11613-    move, which removes the file. Never read as the register."""
    11614-    home = main_root(root)
    11615-    trunk = load_config(home)[0]["git"]["base"]
    11616-    try:
    11617-        text = register_file.read(home, f"refs/heads/{trunk}") if trunk else None
    11618-    except (OSError, UnicodeDecodeError):

### Call 12

Command:
    grep -n "def unavailable" -A12 scripts/trackers/github.py; grep -n "pr-check\|pr_check" -B3 -A20 tests/test_land_pr.py | sed -n 1,60p
Exit: 0
Stages: 0 0
Output:
    242-# ---------------------------------------------------------------- R3, R4: the question
    243-
    244-
    --
    402-
    403-def test_a_local_train_runs_close_alone(tmp_path, capsys, monkeypatch) -> None:
    404-    """R4: with `land = "local"`, `land --close` runs `sdlc.py close <NNN>` alone: no `--check`
    405:    and no `pr-check`, and the train lands as it always has."""
    406-    root = _repo(tmp_path, config="")
    407-    _ready(root, "aa"), _ready(root, "bb")
    408-    assert _begin(root, capsys)[0] == 0
    409-    calls = _spy(monkeypatch)
    410-    reading = drive_train(factory, root, capsys, strict=True)[-1]
    411-    assert reading["next"] == "done" and len(reading["landed"]) == 2, reading
    412:    asked = [c for c in calls if c[0] in ("close", "pr-check")]
    413-    assert asked == [["close", "001"], ["close", "002"]], asked
    414-
    415-
    416-def test_another_deploy_than_the_yes_stops_before_the_proposal(
    417-    tmp_path, fake, remote, capsys

### Call 13

Command:
    python3 - <<'EOF'
    p='tests/test_pull_request.py'
    s=open(p).read()
    s=s.replace('''REQUIRED = ["tracker", "numbers", "remote", "gh signed in", "rebase merging", "git",
                "base branch", "closes", "deploys"]  # fmt: skip''','''REQUIRED = ["tracker", "numbers", "numbers above history", "register", "remote", "gh signed in",
                "rebase merging", "git", "base branch", "closes", "deploys"]  # fmt: skip
    # A repo ready for pull requests: GitHub's tracker, and its register on GitHub's issues (595).
    READY = GITHUB + '[register]\\nbackend = "issues"\\n'
    # What pr-check asks GitHub: what the repo allows, then its newest issue's number (595).
    ASKED = [["api", "graphql"], ["api", "repos/{owner}/{repo}/issues?state=all&per_page=1"]]''')
    s=s.replace('''    root = _repo(tmp_path, GITHUB)
        before = _refs(root), _refs(remote), _git(root, "status", "--porcelain"), fake()["prs"]''','''    root = _repo(tmp_path, READY)
        before = _refs(root), _refs(remote), _git(root, "status", "--porcelain"), fake()["prs"]''')
    s=s.replace('''    assert [c[:2] for c in fake()["calls"]] == [["api", "graphql"]]''','''    assert [c[:2] for c in fake()["calls"]] == ASKED''')
    s=s.replace('''    GitHub asked once, for all it is asked (532 R14)."""''','''    GitHub asked once for all it allows (532 R14), and once for its newest number (595)."""''')
    s=s.replace('''    root = _repo(tmp_path, GITHUB + '[commands]\\nland_deploy = "true"\\n')''','''    root = _repo(tmp_path, READY + '[commands]\\nland_deploy = "true"\\n')''')
    s=s.replace('''    """R29: a GitHub that didn't answer is `unknown`, which fails nothing by itself."""
        root = _repo(tmp_path, GITHUB)''','''    """R29: a GitHub that didn't answer is `unknown`, which fails nothing by itself."""
        root = _repo(tmp_path, READY)''')
    s=s.replace('''        ("deploys", lambda r, f, m: _open_deploy(r), "sdlc.py deployed 000"),
        ],''','''        ("deploys", lambda r, f, m: _open_deploy(r), "sdlc.py deployed 000"),
            ("register", lambda r, f, m: _set_config(r, GITHUB), "/sdlc:setup register"),
            ("numbers above history", lambda r, f, m: _last_id(r, 7, m, 5), "open and close 3"),
        ],''')
    s=s.replace('''    root = _repo(tmp_path, GITHUB)
        broken(root, fake, monkeypatch)''','''    root = _repo(tmp_path, READY)
        broken(root, fake, monkeypatch)''')
    s=s.replace('''def test_pr_check_s_advice_never_fails_it(''','''def _last_id(root: Path, used: int, monkeypatch, newest: int) -> None:
        """History has used numbers up to `used`, by `.sdlc/last-id` on the base branch; GitHub's
        newest issue or pull request is `newest`."""
        (root / ".sdlc" / "last-id").write_text(f"{used}\\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "Counter")
        _git(root, "push", "-q", "origin", "main")
        monkeypatch.setenv("FAKE_GH_START", str(newest))


    def _closed_at(root: Path, number: int) -> None:
        _git(root, "commit", "-q", "--allow-empty", "-m", f"Close {number:03d}-earlier")
        _git(root, "push", "-q", "origin", "main")


    def _folder_at(root: Path, number: int) -> None:
        folder = root / ".sdlc" / "work" / f"{number:03d}-open"
        folder.mkdir()
        (folder / "intent.md").write_text("x\\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "A folder")
        _git(root, "push", "-q", "origin", "main")


    def _worktree_at(root: Path, number: int) -> None:
        _git(root, "worktree", "add", "-q", "-b", f"{number:03d}-open",
             str(root / ".claude" / "worktrees" / f"{number:03d}-open"))  # fmt: skip


    @pytest.mark.parametrize("used", [_closed_at, _folder_at, _worktree_at])
    def test_pr_check_s_numbers_stand_above_every_one_history_used(
        tmp_path, fake, remote, capsys, monkeypatch, used
    ) -> None:
        """595: GitHub's next number at or below one a `Close` commit, a change folder or an open
        change's worktree holds is unmet, naming both and how many issues short; above it, met."""
        root = _repo(tmp_path, READY)
        used(root, 12)
        monkeypatch.setenv("FAKE_GH_START", "11")
        code, out, by_name = _pr_check(root, capsys)
        line = by_name["numbers above history"]
        assert code == 1 and line["state"] == "unmet", out
        assert "012" in line["do"] and "#12" in line["do"] and "open and close 1 " in line["do"], line
        monkeypatch.setenv("FAKE_GH_START", "12")
        code, out, by_name = _pr_check(root, capsys)
        assert code == 0 and by_name["numbers above history"]["state"] == "met", out


    def test_pr_check_s_numbers_are_unknown_when_github_can_t_say(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """595: never guessed met: GitHub unread, or no tracker to ask, is `unknown` with why."""
        root = _repo(tmp_path, READY)
        monkeypatch.setenv("FAKE_GH_FAIL", "all")
        _, _, by_name = _pr_check(root, capsys)
        line = by_name["numbers above history"]
        assert line["state"] == "unknown" and "GitHub" in line["do"], line
        monkeypatch.delenv("FAKE_GH_FAIL")
        _set_config(root, '[archive]\\ntarget = "none"\\n')
        _, _, by_name = _pr_check(root, capsys)
        line = by_name["numbers above history"]
        assert line["state"] == "unknown" and "opens no pull requests" in line["do"], line


    def test_pr_check_s_register_is_met_on_issues_alone(tmp_path, fake, remote, capsys) -> None:
        """595: the file register is unmet, its file there or not; issues are met; issues without
        GitHub's tracker say why they can't stand."""
        root = _repo(tmp_path, GITHUB)
        (root / ".sdlc" / "work" / "inbox.md").unlink()
        _, _, by_name = _pr_check(root, capsys)
        assert by_name["register"]["state"] == "unmet" and "/sdlc:setup register" in by_name[
            "register"]["do"]  # fmt: skip
        _set_config(root, READY)
        assert _pr_check(root, capsys)[2]["register"]["state"] == "met"
        _set_config(root, '[register]\\nbackend = "issues"\\n')
        line = _pr_check(root, capsys)[2]["register"]
        assert line["state"] == "unmet" and 'archive.target = "github"' in line["do"], line


    def test_pr_check_s_advice_never_fails_it(''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -x tests/test_pull_request.py -k pr_check 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            before = _refs(root), _refs(remote), _git(root, "status", "--porcelain"), fake()["prs"]
            code, out, _ = _pr_check(root, capsys)
            assert code == 0 and out["land"] == "local"
    >       assert [p["name"] for p in out["prerequisites"]] == REQUIRED
    E       AssertionError: assert ['tracker', '...', 'git', ...] == ['tracker', '...gned in', ...]
    E
    E         At index 2 diff: 'remote' != 'numbers above history'
    E         Right contains 2 more items, first extra item: 'closes'
    E         Use -v to get more diff

    tests/test_pull_request.py:2885: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_pull_request.py::test_pr_check_on_a_repo_that_is_ready - As...
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed, 465 deselected in 0.83s

### Call 14

Command:
    python3 - <<'EOF'
    p='tests/test_pull_request.py'
    s=open(p).read()
    s=s.replace('_last_id(r, 7, m, 5), "open and close 3"','_last_id(r, 7, m, 5), "open and close 2 "')
    open(p,'w').write(s)
    p='scripts/closing.py'
    s=open(p).read()
    s=s.replace('''def _part_closed(main: Path, trunk: str) -> list[str]:''','''def _numbers_line(main: Path, found, unread: str | None) -> dict:
        """`pr-check`'s `numbers above history` (595): met when GitHub's next issue number stands above
        every change number the repo has used, which `ids_from: github` would otherwise hand out again:
        `.sdlc/last-id`, the change folders, the open changes' worktrees, and each `Close` or `Drop`
        commit. Unknown, never guessed, when GitHub can't be read (`unread`, why) or no tracker reads
        it. It names the way on, and files nothing to pad the count."""
        guess = found.next_guess() if not unread and hasattr(found, "next_guess") else None
        if guess is None:
            return _found("numbers above history", None, unread or "GitHub couldn't be read")
        used = max(sdlc.read_last_id(main) or 0, sdlc._highest(main), sdlc._worktree_highest(main),
                   sdlc._history_highest(main))  # fmt: skip
        short = used - guess + 1
        return _found(
            "numbers above history", short <= 0,
            f"GitHub's next issue is #{guess}, but changes have used numbers up to {used:03d}: open "
            f"and close {short} issue{'s' if short > 1 else ''} on GitHub, or wait until its "
            f"numbers pass {used}, so no change takes a number twice",
        )  # fmt: skip


    def _part_closed(main: Path, trunk: str) -> list[str]:''')
    s=s.replace('''        _found("numbers", sdlc.ids_mode(main, cfg) == "github",
                   'number changes by GitHub\\'s issues: set [archive] target = "github"'),
    ''','''        _found("numbers", sdlc.ids_mode(main, cfg) == "github",
                   'number changes by GitHub\\'s issues: set [archive] target = "github"'),
            _numbers_line(main, found, None if opens and not away else unread),
            _found("register", cfg["register"]["backend"] == "issues" and not stands,
                   stands or "move the register to GitHub's issues: /sdlc:setup register"),
    ''')
    s=s.replace('''    signed = allows.get("signed_in")
        if based:''','''    signed = allows.get("signed_in")
        stands = sdlc.backend_problem(cfg)
        if based:''')
    open(p,'w').write(s)
    EOF
    grep -n "Only ever called when the counter is missing" scripts/sdlc.py
Exit: 0
Output:
    9532:    offline; 0 with none, or outside git. Only ever called when the counter is missing."""

### Call 15

Command:
    uv run --group dev pytest -q -n 4 tests/test_pull_request.py -k pr_check 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            monkeypatch.setenv("FAKE_GH_START", "11")
            code, out, by_name = _pr_check(root, capsys)
            line = by_name["numbers above history"]
            assert code == 1 and line["state"] == "unmet", out
            assert "012" in line["do"] and "#12" in line["do"] and "open and close 1 " in line["do"], line
            monkeypatch.setenv("FAKE_GH_START", "12")
            code, out, by_name = _pr_check(root, capsys)
    >       assert code == 0 and by_name["numbers above history"]["state"] == "met", out
    E       AssertionError: {'land': 'local', 'prerequisites': [{'name': 'tracker', 'state': 'met'}, {'name': 'numbers', 'state': 'met'}, {'name':...s off', 'state': 'met'}, {'name': 'merged branches deleted', 'state': 'met'}, {'name': 'land_de
    E       assert (1 == 0)

    tests/test_pull_request.py:2988: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_pull_request.py::test_pr_check_s_numbers_stand_above_every_one_history_used[_folder_at]
    1 failed, 19 passed in 2.19s

### Call 16

Command:
    python3 - <<'EOF'
    p='tests/test_pull_request.py'
    s=open(p).read()
    s=s.replace('''    (folder / "intent.md").write_text("x\\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "A folder")
        _git(root, "push", "-q", "origin", "main")
    ''','''    # Uncommitted: one committed on the base branch is a close stopped part way, `closes`.
        (folder / "intent.md").write_text("x\\n", encoding="utf-8")
    ''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_pull_request.py -k pr_check 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...

    ....................                                                     [100%]
    20 passed in 2.05s

### Call 17

Command:
    uv run --group dev pytest -q -n 4 tests/test_land_pr.py tests/test_train.py -k "pr or begin or land" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_land_pr.py::test_a_merge_onto_a_moved_base_gates_the_next_again
    FAILED tests/test_land_pr.py::test_a_merged_change_is_finished_with_its_own_landed_line[auto]
    FAILED tests/test_land_pr.py::test_a_train_proposes_one_change_at_a_time - as...
    FAILED tests/test_land_pr.py::test_a_merged_change_is_finished_with_its_own_landed_line[autopilot]
    FAILED tests/test_land_pr.py::test_a_proposal_releases_no_hold - assert 1 == 0
    FAILED tests/test_land_pr.py::test_a_repo_that_switches_to_pull_requests_mid_train
    FAILED tests/test_land_pr.py::test_nothing_is_proposed_before_the_gate - asse...
    FAILED tests/test_land_pr.py::test_the_loop_waits_then_stops_at_wait - assert...
    FAILED tests/test_land_pr.py::test_a_stale_proposal_is_never_pushed_again - a...
    FAILED tests/test_land_pr.py::test_a_closed_pull_request_stops_the_train - as...
    FAILED tests/test_land_pr.py::test_stop_leaves_a_proposed_change_proposed - a...
    FAILED tests/test_land_pr.py::test_another_deploy_than_the_yes_stops_before_the_proposal
    FAILED tests/test_land_pr.py::test_a_killed_train_proposes_once[_kill_after_close]
    FAILED tests/test_land_pr.py::test_a_killed_train_proposes_once[_kill_before_close_records]
    24 failed, 92 passed, 1 skipped in 57.47s

### Call 18

Command:
    grep -n "^def _repo\|^GITHUB\|^PR\b\|^PR =\|land = \\\\\"pr\|config=" tests/test_land_pr.py | head -20; grep -n "^def _repo" -A25 tests/test_land_pr.py
Exit: 0
Output:
    100-    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
    101-    (root / ".sdlc" / "work").mkdir(parents=True)
    102-    (root / INBOX).write_text("# Inbox\n\n> The register.\n", encoding="utf-8", newline="\n")
    103-    if check is not None:
    104-        config += f"[commands]\ncheck = {json.dumps(check)}\n"
    105-    (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8", newline="\n")
    106-    _git(root, "init", "-q", "-b", "main")
    107-    _git(root, "add", "-A")
    108-    _git(root, "commit", "-q", "-m", "init")
    109-    bare = _bare(tmp_path)
    110-    bare.parent.mkdir(parents=True)
    111-    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))
    112-    _git(root, "remote", "add", "origin", str(bare))
    113-    _git(root, "push", "-q", "-u", "origin", "main")
    114-    return root
    115-
    116-
    117-def _ready(root: Path, slug: str, edit: dict[str, str] | None = None) -> Path:
    118-    """A change made by `sdlc.py new` at `stage: test`, built (each path in `edit` written, by
    119-    default `<slug>.txt`), with the approver's READY and one build round every reviewer passed, as

### Call 19

Command:
    python3 - <<'EOF'
    p='tests/test_land_pr.py'
    s=open(p).read()
    s=s.replace('''PR = GITHUB + '[git]\\nland = "pr"\\n'
    ''','''# Landing through pull requests, its register on GitHub's issues as pr-check asks (595).
    PR = GITHUB + '[register]\\nbackend = "issues"\\n[git]\\nland = "pr"\\n'
    ''',1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_land_pr.py 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...........................                                              [100%]
    27 passed in 34.30s

### Call 20

Command:
    uv run --group dev pytest -q -n 4 tests/test_train.py tests/test_autopilot.py tests/test_pull_request.py 2>&1 | tail -8; grep -rln "pr-check\|land = \\\\\"pr\\\\\"" tests/ | sort
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 60%]
    ........................................................................ [ 66%]
    ........................................................................ [ 73%]
    ........................................................................ [ 80%]
    ..............s......................................................... [ 86%]
    ........s............................................................... [ 93%]
    .....................................................................    [100%]
    1075 passed, 2 skipped in 231.37s (0:03:51)
    tests/test_autopilot.py
    tests/test_land_pr.py
    tests/test_pull_request.py
    tests/test_skills.py
    tests/test_train.py

### Call 21

Command:
    python3 - <<'EOF'
    p='tests/test_land_pr.py'
    s=open(p).read()
    s=s.replace('''@pytest.mark.parametrize(
        "broken, name", [(_rebase_off, "rebase merging"), (_behind_theirs, "base branch")]
    )''','''def _file_register(root: Path, fake) -> None:
        """595: the register back on the file, committed on the base branch and pushed."""
        config = root / ".sdlc" / "config.toml"
        text = config.read_text(encoding="utf-8").replace('backend = "issues"', 'backend = "file"')
        config.write_text(text, encoding="utf-8", newline="\\n")
        _git(root, "commit", "-q", "-am", "Register on the file")
        _git(root, "push", "-q", "origin", "main")


    @pytest.mark.parametrize(
        "broken, name",
        [(_rebase_off, "rebase merging"), (_behind_theirs, "base branch"), (_file_register, "register")],
    )''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land_pr.py -k unmet_prerequisite 2>&1 | tail -3; grep -n "To switch\|Its limits" docs/REFERENCE.md
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 25 deselected in 4.28s
    539:**To switch,** run `sdlc.py pr-check`, which `/sdlc:setup` offers on a repo tracked on GitHub. It
    552:**Its limits:**
    2133:**Its limits:**

### Call 22

Command:
    sed -n 530,580p docs/REFERENCE.md; git grep -n "pr-check" -- README.md docs plugins/factory/README.md skills | grep -v "^docs/REFERENCE.md:539"
Exit: 0
Stages: 0 0
Output:
    - **A change is numbered before it is proposed,** so two proposed at once can hold the same register
      id. The second is given the next free one, and close says which.

    ### Reviewing a teammate's pull request: `/sdlc:review-pr`

    Where the base branch's `[git] land` is `"pr"`, `/sdlc:review-pr <number or link>`, run from the
    main checkout, has ship's reviewers read a teammate's open pull request, and posts one review under
    your own `gh` login once you say yes. It needs the GitHub tracker and a remote that is the pull
    request's repo. Your own pull request is refused, since `/sdlc:ship` reviewed it.

    - **What it reads.** The pull request's text, its diff from the merge base and the files at its
      head, into `sdlc-review/<n>/` in the git common dir. Nothing is checked out, no branch, index or
      remote-tracking ref moves, and nothing of the pull request's is run. A file that Claude Code would
    docs/FEATURES.md:59:- **`proposed change`**: a shipped change waiting on its pull request, where `[git] land = "pr"`: `sdlc.py close` pushed its branch with its `Close` commit and opened the pull request, GitHub merges it by rebase under th
    docs/REFERENCE.md:468:`land-check` and `train --begin` run `sdlc.py pr-check` first and refuse while a prerequisite isn't
    docs/REFERENCE.md:473:- **Before each proposal,** `pr-check` runs again. A base branch the remote moved stops the train
    plugins/factory/README.md:244:  `land-check` and `train --begin` first run `sdlc.py pr-check` and refuse while a prerequisite
    plugins/factory/README.md:249:  it. `pr-check` runs again before each proposal: a base the remote moved stops the train with
    skills/setup/SKILL.md:61:`pr-check` offer; with `uncommitted` not empty, its refresh commit for those paths.
    skills/setup/SKILL.md:132:`sdlc.py pr-check` (what `[git] land = "pr"` needs), run only if the human asks. End with each

### Call 23

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''- the GitHub tracker, changes numbered by its issues, a remote, and `gh` signed in;
    '''
    new='''- the GitHub tracker, changes numbered by its issues, a remote, and `gh` signed in;
    - GitHub's next issue number above every change number the repo has used (`.sdlc/last-id`, the
      change folders, open changes' worktrees, and each `Close` or `Drop` commit), or a change would
      take a number twice. When it isn't, it says how many issues short GitHub is: open and close that
      many, or wait. It files none itself;
    - the register on GitHub's issues (`[register] backend = "issues"`), since `/sdlc:idea`,
      `/sdlc:bug` and `/sdlc:triage` would otherwise commit to a base branch no pull request carries:
      `/sdlc:setup register` moves it;
    '''
    assert old in s; s=s.replace(old,new,1)
    old='''- **Commits only the local base branch has stop it.** `/sdlc:idea`, `/sdlc:bug` and `/sdlc:triage`
      still commit there, and no pull request carries them. Close and release list them:
      `/sdlc:publish` pushes them where the remote takes a push; where it doesn't, set them aside with
      `git branch <name> <base>`, then `git reset --keep <remote>/<base>`.
      Register entries set aside this way are out of the register until you bring them back.
    '''
    assert old in s; s=s.replace(old,'',1)
    open(p,'w').write(s)
    EOF
    sed -n 462,476p docs/REFERENCE.md; sed -n 240,252p plugins/factory/README.md; git grep -n "Commits only the local base\|local base branch has" -- docs README.md plugins
Exit: 0
Output:
    proposes the changes one at a time, in order, each through close's own path above. Each one after
    the first is proposed only once GitHub has merged the one before and close has finished it:

    - **Before each proposal,** `pr-check` runs again. A base branch the remote moved stops the train
      with `git pull --ff-only`. The next run then treats the new tip as a move: it stacks and gates
      again, counted against `[land] moves`.
    - **While a change waits,** the train's next step is `wait`. The loop reads the pull request through
      never approves itself; autopilot holds such a change for you. Then the
      changes close in order, each by close's fast-forward, so the
      base branch's history reads as a one-at-a-time landing. Where the base branch's
      `.sdlc/config.toml` says `[git] land = "pr"` (REFERENCE.md, *Landing through a pull request*),
      `land-check` and `train --begin` first run `sdlc.py pr-check` and refuse while a prerequisite
      isn't `met`, naming it and its way on. The question says the batch is proposed, not landed. Once
      the tip's gate, acceptance and review have passed, the train proposes the changes one at a
      time, in order, each through `sdlc.py close`'s own pull request into the base branch. Each one
      after the first is proposed only once GitHub has merged the one before and close has finished
      it. `pr-check` runs again before each proposal: a base the remote moved stops the train with
      `git pull --ff-only`, and the next run restacks and gates again, as for any move. A proposed
      change makes the train's next step `wait`. The loop reads its pull request through `close
      --check` every `MERGE_EVERY` (60) seconds for up to `MERGE_WAIT` (3600), writing nothing in its

### Call 24

Command:
    git grep -n "Allow rebase merging\|gh signed in\|prerequisites" -- README.md docs skills plugins/factory/README.md scripts/closing.py | grep -v "^scripts/closing.py:5[45]"
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:550:- *Allow rebase merging* on in the repo's settings;
    scripts/closing.py:2446:            'was committed: turn on "Allow rebase merging" in its settings on GitHub'

### Call 25

Command:
    uv run --group dev pytest -q tests/test_pull_request.py::test_pr_check_s_register_is_met_on_issues_alone tests/test_land_pr.py -k "register" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ('met' == 'unmet'
    E
    E         - unmet
    E         ? --
    E         + met)
    E       AssertionError: {'batch': [{'change': '001-aa', 'worktree': '<tmp>/pytest-of-jafael...worktrees/001-aa', 'decision': 'READY', 'impact': 'minor', ...}], 'excluded': [], 'over_limit':
    E       assert (0 == 1)
    2 failed, 27 deselected in 2.06s

### Call 26

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "numbers_stand or names_each_prerequisite_unmet" 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'land': 'local', 'prerequisites': [{'name': 'tracker', 'state': 'met'}, {'name': 'numbers', 'state': 'met'}, {'name':...s off', 'state': 'met'}, {'name': 'merged branches deleted', 'state': 'met'}, {'name': 'land_de
    E       assert (0 == 1)
    E       AssertionError: {'land': 'local', 'prerequisites': [{'name': 'tracker', 'state': 'met'}, {'name': 'numbers', 'state': 'met'}, {'name':...s off', 'state': 'met'}, {'name': 'merged branches deleted', 'state': 'met'}, {'name': 'land_de
    E       assert (0 == 1)
    E       AssertionError: {'land': 'local', 'prerequisites': [{'name': 'tracker', 'state': 'met'}, {'name': 'numbers', 'state': 'met'}, {'name':...s off', 'state': 'met'}, {'name': 'merged branches deleted', 'state': 'met'}, {'name': 'land_de
    E       assert (0 == 1)
    FAILED tests/test_pull_request.py::test_pr_check_s_numbers_stand_above_every_one_history_used[_closed_at]
    FAILED tests/test_pull_request.py::test_pr_check_s_numbers_stand_above_every_one_history_used[_folder_at]
    FAILED tests/test_pull_request.py::test_pr_check_s_numbers_stand_above_every_one_history_used[_worktree_at]
    3 failed, 12 passed, 470 deselected in 9.42s

### Call 27

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "numbers_stand" 2>&1 | grep -E "passed|failed|^FAILED" | head -6
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_pull_request.py::test_pr_check_s_numbers_stand_above_every_one_history_used[_closed_at]
    1 failed, 2 passed, 482 deselected in 1.03s

### Call 28

Command:
    uv run --group dev pytest -q tests/test_pull_request.py::test_pr_check_s_numbers_are_unknown_when_github_can_t_say 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'name': 'numbers above history', 'state': 'met'}
    E       assert ('met' == 'unknown'
    E
    E         - unknown

### Call 29

Command:
    git diff --stat && uv run --group dev ruff format scripts/closing.py tests/test_pull_request.py tests/test_land_pr.py && uv run --group dev ruff check scripts tests && uv run --group dev pytest -q -n 4 tests/test_pull_request.py tests/test_land_pr.py tests/test_modules.py -k "pr_check or unmet_prerequisite or modules or lives or closing" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
     docs/REFERENCE.md          | 12 +++---
     scripts/closing.py         | 24 ++++++++++++
     scripts/sdlc.py            |  3 +-
     tests/test_land_pr.py      | 15 ++++++-
     tests/test_pull_request.py | 98 ++++++++++++++++++++++++++++++++++++++++++----
     5 files changed, 136 insertions(+), 16 deletions(-)
    1 file reformatted, 2 files left unchanged
    All checks passed!
    ................................................                         [100%]
    336 passed in 11.90s

### Call 30

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 595 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/595-pr-check-covers-a-switch/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 31

Command:
    ls .sdlc/work/595-pr-check-covers-a-switch/build 2>/dev/null; git status --short
Exit: 0
Output:
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/sdlc.py
     M tests/test_land_pr.py
     M tests/test_pull_request.py
    ?? .sdlc/work/595-pr-check-covers-a-switch/

## Run 2

Session: 4b113ca5-41ba-45bb-b6c5-ccbd19a3b89f
Task: mend
Replaced: 740db0ed2c01b3c7

### Call 1

Command:
    uv run --group dev pytest -q -n 4 tests/test_train.py tests/test_autopilot.py tests/test_pull_request.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 13%]
    ........................................................................ [ 20%]
    ........................................................................ [ 26%]
    ........................................................................ [ 33%]
    ........................................................................ [ 40%]
    ........................................................................ [ 46%]
    ........................................................................ [ 53%]
    ........................................................................ [ 60%]
    ........................................................................ [ 66%]
    ........................................................................ [ 73%]
    ........................................................................ [ 80%]
    ...............s........................................................ [ 86%]
    ........s............................................................... [ 93%]
    .....................................................................    [100%]
    1075 passed, 2 skipped in 231.07s (0:03:51)

### Call 2

Command:
    uv run --group dev pytest -q -n 4 tests/test_pull_request.py -k pr_check
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....................                                                     [100%]
    20 passed in 1.75s

### Call 3

Command:
    uv run --group dev pytest -q -n 4 tests/test_land_pr.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ............................                                             [100%]
    28 passed in 34.91s

### Call 4

Command:
    uv run --group dev ruff check scripts tests
Exit: 0
Output:
    All checks passed!

### Call 5

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 595
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/595-pr-check-covers-a-switch/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

