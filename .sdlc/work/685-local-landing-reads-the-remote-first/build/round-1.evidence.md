# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5abaf768-bcc6-488d-9952-40e7d230f4d9
Task: build

### Call 1

Command:
    ls .sdlc/work/685-local-landing-reads-the-remote-first/ && cat .sdlc/work/685-local-landing-reads-the-remote-first/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Have `--check` fetch.** This gives a full classification at check time, but a fetch writes `refs/remotes/` and objects. `--check` commands are in `READ_ONLY`, and `_close_pr()`'s `--check` set the precedent of asking by `ls-remote` alon
    - **Call `pull_base()` unconditionally and read its report.** It can't tell "the remote has no base branch" (land, and the push creates it) from "the remote can't be read" without parsing git's stderr. It also fetches on every close, where
    - **Give `pull_base()` a `diverged` state or a `tip` key.** That changes the report `new`, `base`, `resolve` and the factory's `open-seed` reading consume, and 681's pins with it. The landing builds its own dict around the call instead.
    - **Refuse whenever the remote can't be read, pushing or not.** This is the rule in the design notes. It isn't taken here, and the reason is in the questions. On a host whose close doesn't push, an offline landing would become impossible, a
    - **Let a release pull and carry on, planning again after the pull.** The version, changelog and files the person approved could then differ from what is committed and tagged. Stopping once the base has moved keeps the yes exact. The altern
    - **Have close rebase the change onto the pulled base itself, as `_close_pr()`'s `_rebased()` does.** The tree that lands would then differ from the one ship gated and reviewed. `/sdlc:ship` again, whose `base` step pulls and rebases and wh
    - **Pull at the factory train's begin under `land = "local"`.** This would gate the train on the tip it lands on and save a re-stack, but it is a factory change, and the train already follows a move found at close (R16). It is left to the p

    ## Verification

    - `./check.sh`: ruff, the format check, the static budgets, the full pytest run and `claude plugin validate --strict`, all green.
    - `uv run --group dev pytest tests/test_base_pull.py tests/test_pull_request.py tests/test_release_pull_request.py tests/test_push.py tests/test_modules.py -q -n auto --dist worksteal`. Healthy output is the R1–R15 tests passing, with no te
    - `uv run --group dev pytest tests/test_land.py -q -n auto --dist worksteal -k "moved or close"`: R16, plus the existing landing tests, unchanged.
    - The change's `checks.md` (`close-skill-shows-the-pull`, `release-skill-shows-the-pull`, `docs-name-the-landing-pull`) exits 0 under `factory.py accept` or ship's rerun.
    - **The person's:** one real close in this repo after pushing an empty commit to `origin/main` from another clone. `/sdlc:close --check` should show `pull.state: behind` and a refusal pointing to `/sdlc:ship`. After ship, the close should l

    ?? .sdlc/work/685-local-landing-reads-the-remote-first/
    313696ed Close 681-early-stages-start-from-the-remote-base
    cc473775 Opening a change and ship's base start from the remote's base
    8c0c0d9a File 2026-12-30-12

### Call 2

Command:
    wc -l scripts/closing.py scripts/sdlc.py tests/test_base_pull.py tests/test_pull_request.py tests/test_release_pull_request.py tests/test_push.py tests/test_modules.py tests/test_land.py && grep -n "def pull_base\|def _ask_remote\|PULL_BASE_TIMEOUT\|def _close_refusals\|def cmd_close\|def _checkout_refusals\|def behind_trunk\|def _remote_tip\|def _base_line\|def _close_target\|def _run_close_steps\|def _handoff\|def _unpushed\|def _step_merge\|def _close_pr\b\|def _close_pr(" scripts/closing.py scripts/sdlc.py
Exit: 0
Output:
        9227 tests/test_land.py
       43037 total
    scripts/closing.py:1096:def _handoff(main: Path, argv: list[str], ran: str, report: dict, release=None) -> int:
    scripts/closing.py:1351:def cmd_close(
    scripts/closing.py:1453:def _close_target(
    scripts/closing.py:1507:def _close_refusals(c: _Close) -> bool:
    scripts/closing.py:1562:def _checkout_refusals(c: _Close) -> bool:
    scripts/closing.py:1674:def _run_close_steps(c: _Close, steps: list[tuple[str, object]]) -> int:
    scripts/closing.py:1731:def _step_merge(c: _Close) -> str | None:
    scripts/closing.py:2256:def _close_pr(c: _Close) -> int:
    scripts/closing.py:2345:def _ask_remote(
    scripts/closing.py:2370:def _remote_tip(c: _Close, branch: str) -> tuple[str | None, str | None]:
    scripts/closing.py:2442:PULL_BASE_TIMEOUT = 30
    scripts/closing.py:2449:def pull_base(main: Path, cfg: dict) -> dict | None:
    scripts/closing.py:2461:    person's is touched. The fetch runs outside `_main_lock()`, bounded by `PULL_BASE_TIMEOUT`;
    scripts/closing.py:2487:    tip, why = _fetch_base(main, remote, trunk, timeout=PULL_BASE_TIMEOUT)
    scripts/closing.py:5657:def _base_line(main: Path, trunk: str, remote: str) -> dict:
    scripts/sdlc.py:8460:def behind_trunk(main: Path, branch: str, trunk: str | None) -> int | None:
    scripts/sdlc.py:11561:def _unpushed(home: Path, cfg: dict) -> dict | None:
    scripts/sdlc.py:15553:def cmd_closes(root: Path, ident: str) -> int:

### Call 3

Command:
    sed -n 1300,1760p scripts/closing.py
Exit: 0
Output:
        at the tip `_step_verify()` read and kept on `c` for every later reader of the run (672 R17),
        or by the branch's name where no verify has run."""
        at = getattr(c, "read_at", None)
        if not at:
            return _read_by_name(c, name)
        if name not in c.texts:
            c.texts[name] = sdlc._git(c.main, "show", f"{at}:{sdlc.work_rel(c.main)}/{c.branch}/{name}")
        return c.texts[name]


    def _read_by_name(c: _Close, name: str) -> str | None:
        """The change's file `name` on its branch, read by the branch's name."""
        return sdlc._git(c.main, "show", f"{c.branch}:{sdlc.work_rel(c.main)}/{c.branch}/{name}")


    def _step_verify(c: _Close) -> str | None:
        # The copy that counts: the change's own commit, in main's history once it lands. Read at the
        # branch's tip as it is now, after the last move this run makes, and kept for the rest.
        intent = f"{sdlc.work_rel(c.main)}/{c.branch}/intent.md"
        c.read_at = sdlc._git(

### Call 4

Command:
    sed -n 2340,2620p scripts/closing.py
Exit: 0
Output:
            f"move {c.trunk} back: `git branch <name> {c.trunk}`, then `git reset --keep "
            f"{c.remote}/{c.trunk}`"
        ]


    def _others_commits(
        c, branch: str, sha: str, pushed: str | None, *ours: str | None
    ) -> tuple[str, str]:
        """(the commits somebody else put on the remote's `branch`, now at `sha`, listed; the command
        that puts it back to what was `pushed` here, or takes it off the remote). What `ours` hold is
        not somebody else's either. `--check` never fetches them, so it may name the tip alone."""
        if not c.check_only and not _held_here(c.main, sha):
            _ask_remote(c.main, "fetch", "-q", c.remote, f"refs/heads/{branch}")
        listed = ""
        if _held_here(c.main, sha):
            known = [s for s in (pushed, c.tip, *ours) if _held_here(c.main, s)]
            listed = sdlc._git(c.main, "log", "--format=%h %an: %s", sha, "--not", *known) or ""
        back = (f"git push --force-with-lease={branch}:{sha} {c.remote} "
                f"{pushed or ''}:refs/heads/{branch}")  # fmt: skip
        return "; ".join(listed.splitlines()) or sha, back

### Call 5

Command:
    cat tests/test_base_pull.py
Exit: 0
Output:
        code, out = _new(root, capsys, worktree=True)
        lines = [ln for ln in out.splitlines() if ln.startswith(want)]
        assert code == 0 and len(lines) == 1 and len(_pull_lines(out)) == 1, out
        assert not factory.CREATED_RE.match(lines[0]) and not factory.ISSUE_OPENED_RE.match(lines[0])
        assert factory.PULL_LINE_RE.match(lines[0]), lines


    def test_the_pull_line_is_read_as_new_writes_it() -> None:
        """R15: `factory.PULL_LINE_RE` is a copy of `sdlc.PULL_LINE_RE`, pinned."""
        assert factory.PULL_LINE_RE.pattern == sdlc.PULL_LINE_RE.pattern


    def test_a_github_remote_in_a_test_is_refused_at_once() -> None:
        """R18: git in the suite refuses every network transport."""
        made = subprocess.run(
            ["git", "ls-remote", "https://github.com/o/r.git"], capture_output=True, encoding="utf-8",
            errors="replace", stdin=subprocess.DEVNULL, env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
            timeout=30,
        )  # fmt: skip
        assert made.returncode != 0 and re.search("not allowed", made.stderr), made.stderr

### Call 6

Command:
    grep -n "def cmd_release\b\|def cmd_release(\|def _release_refusals\|def _base_land_refusal\|def _release_plan\|class _Release\|rel.report\|def _release_pr" scripts/sdlc.py scripts/closing.py | head -30
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:818:def _base_land_refusal(home: Path, cfg: dict) -> str | None:
    scripts/sdlc.py:10935:def _release_refusals(root: Path, home: Path, cfg: dict) -> list[str]:
    scripts/sdlc.py:11114:class _Release:
    scripts/sdlc.py:11151:def _release_plan(
    scripts/sdlc.py:11286:    home, report = rel.home, rel.report
    scripts/sdlc.py:11337:    home, report = rel.home, rel.report
    scripts/sdlc.py:11357:    home, report = rel.home, rel.report
    scripts/sdlc.py:11403:def cmd_release(
    scripts/sdlc.py:11439:    report, refusals = rel.report, rel.report["refusals"]
    scripts/closing.py:3969:class _ReleasePr:
    scripts/closing.py:4005:def _release_pr(r: _ReleasePr, refused: list[str], plan, flags: tuple) -> int | None:

### Call 7

Command:
    sed -n 10935,10990p scripts/sdlc.py && echo ------- && sed -n 11114,11290p scripts/sdlc.py && echo ------ && sed -n 11400,11560p scripts/sdlc.py
Exit: 0
Output:
        made = subprocess.run(
            ["git", "-C", str(home), "fetch", "-q", remote, f"{NOTES_REF}:{NOTES_MIRROR}"],
            capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
            env=git_env({"GIT_TERMINAL_PROMPT": "0"}),
        )  # fmt: skip
        if made.returncode != 0:
            return made.stderr.strip() or made.stdout.strip() or f"exited {made.returncode}"
        return _git_err(
            home, "notes", "--ref", NOTES_REF, "merge", "-q", "-s", "cat_sort_uniq", NOTES_MIRROR
        )


    def _pushed(home: Path, remote: str, ref: str) -> bool:
        """Whether the remote holds `ref` as this repo does: a rerun's push is skipped, not repeated."""
        return _remote_sha(home, remote, ref) == _git(home, "rev-parse", ref)


    def _holds(home: Path, branch: str, sha: str) -> bool:
        """Whether `branch` here holds the commit `sha`."""
        return _git_err(home, "merge-base", "--is-ancestor", sha, branch) is None

### Call 8

Command:
    grep -n "def test_a_local_close_stays_local" -A45 tests/test_pull_request.py; grep -n "def test_a_local_release_is_as_it_was" -A40 tests/test_release_pull_request.py
Exit: 0
Output:
    171-    assert (rel._state(root), _refs(remote)) == before and _record(root) is None
    172-    assert not fake()["prs"]
    173-    # Untracked by git's word for it, so the checkout is clean and the commit still says squash.
    174-    (root / ".sdlc" / "config.toml").write_text(_config("pr"), encoding="utf-8")
    175-    _git(root, "update-index", "--assume-unchanged", ".sdlc/config.toml")
    176-    _refused(root, capsys, "'squash'")
    177-
    178-
    179-def test_an_unparsable_base_config_refuses_the_release(tmp_path, fake, remote, capsys) -> None:
    180-    """679: a committed config that won't parse never reads as `local`: release refuses, naming
    181-    the base branch, with nothing committed, tagged, pushed or recorded."""
    182-    root = _repo(tmp_path)
    183-    pr._break_base(root, keep=True)
    184-    before = rel._state(root), _refs(remote)
    185-    for flags in ({"check_only": True}, {}):
    186-        _refused(root, capsys, "on main won't parse", **flags)
    187-    assert (rel._state(root), _refs(remote)) == before and _record(root) is None
    188-    assert not fake()["prs"]
    189-
    190-

### Call 9

Command:
    grep -n "def _spied" -A20 tests/test_pull_request.py; grep -n "def test_a_refused_push_never_fails_the_close" -B5 -A40 tests/test_push.py
Exit: 0
Output:
    208-    found = sdlc._unpushed(root, sdlc.load_config(root)[0])
    209-    assert found["changes"] == 1 and found["closes"] == want
    210-
    211-
    212-# ---------------------------------------------------------------- release and publish
    213-
    214-RELEASE = '[release]\nversion_files = ["pkg.json"]\n'
    215-PKG = '{\n  "name": "demo",\n  "version": "0.4.2"\n}\n'
    216-
    217-
    218-def _released_repo(tmp_path: Path, config: str) -> Path:
    219-    root = _repo(tmp_path, RELEASE + config)
    220-    (root / "pkg.json").write_text(PKG, encoding="utf-8")
    221-    _git(root, "add", "pkg.json")
    222-    _git(root, "commit", "-q", "-m", "pkg")
    223-    _git(root, "tag", "-a", "v0.4.2", "-m", "v0.4.2")
    224-    _git(root, "push", "-q", "origin", "main", "v0.4.2")
    225-    folder = root / ".sdlc" / "work" / "002-reopen-drafts"
    226-    folder.mkdir(parents=True)
    227-    (folder / "intent.md").write_text(

### Call 10

Command:
    sed -n 1,100p tests/test_pull_request.py; grep -n "def remote\|def fake" -A25 tests/conftest.py | head -80
Exit: 0
Stages: 1 0
Output:
        """R1: unset or `local`, `config` says nothing of the key and warns of nothing."""
        root = _repo(tmp_path, f'[git]\nland = "{value}"\n' if value else "", remote=False)
        out = _config(root, capsys)
        assert "land" not in out["git"]
        assert not [w for w in out["warnings"] if "git.land" in w]
        assert sdlc.load_config(root)[0]["git"]["land"] == "local"


    def test_config_names_pr_mode(tmp_path, capsys) -> None:
        """R1: `pr` is printed and is no warning."""
        out = _config(_repo(tmp_path, '[git]\nland = "pr"\n', remote=False), capsys)
        assert out["git"]["land"] == "pr"
        assert not [w for w in out["warnings"] if "git.land" in w]


    @pytest.mark.parametrize("value, shown", [('"squash"', "squash"), ("true", "True")])
    def test_another_land_is_a_warning(tmp_path, capsys, value, shown) -> None:
        """R1: any other value, a string or not, is a warning that names it."""
        out = _config(_repo(tmp_path, f"[git]\nland = {value}\n", remote=False), capsys)
        assert [w for w in out["warnings"] if "git.land must be local or pr" in w and shown in w]

### Call 11

Command:
    sed -n 1,80p tests/test_push.py; grep -n "def _push_plan" -A30 scripts/closing.py | head -50; grep -n '"push"' scripts/sdlc.py | grep -n "default\|\[\]" | head
Exit: 0
Stages: 0 0 0
Output:
    2192-        plan["unpushed"] = sdlc._unpushed(home, cfg)
    2193-    return plan
    2194-
    2195-
    2196-# ---------------------------------------------------------------- landing through a pull request
    2197-#
    2198-# `[git] land = "pr"` (527). The change's branch here stays at the change's own commit while it
    2199-# waits, so everything that reads its folder still finds it; its `Close` commit is on the remote
    2200-# branch alone, built without a checkout, and `sdlc.PROPOSED_REF` keeps it. Close pushes that branch
    2201-# and no other, never merges or approves, and tidies up only once GitHub has merged the two commits
    2202-# by rebase, one after the other, on the base branch.
    2203-
    2204-LANDED_VIA = "Sdlc-LandedVia"
    2205-# The trailers a new `Close` for a moved base works out again; every other one is the first's, whose
    2206-# numbers were measured when the change was proposed.
    2207-REMADE = ("Sdlc-Base", "Sdlc-Fixes", "Sdlc-Origin", LANDED_VIA)
    2208-
    2209-
    2210-def _through_pr(c: _Close) -> bool:
    4:844:        cfg["git"]["push"] = list(PUSH_POINTS) if cfg["archive"]["target"] == "github" else []

### Call 12

Command:
    grep -n "def _close_here" -A70 plugins/factory/scripts/landing.py
Exit: 0
Output:
    3764-# pushes, and never merges, approves or reviews a pull request. Once a change is proposed, nothing
    3765-# here writes in its worktree or moves its branch (R9): its waiting is in the train's state alone.
    3766-
    3767-
    3768-def _way_on(num: str) -> str:
    3769-    return f"/sdlc:close {num} by hand, or train --stop, which leaves a proposed change as it is"
    3770-
    3771-
    3772-def _pr_first(root: Path, folder: Path, state: dict | None, member: str | None) -> int | None:
    3773-    """What refuses a proposal before anything is written, or None: a change outside a train (the
    3774-    train is what proposes, one at a time), one while another waits, one that isn't next, and,
    3775-    before each proposal, any prerequisite `sdlc.py pr-check` doesn't find met (R8): recorded as a
    3776-    stop on a change not yet handed to close, never written on one that was (`proposing`)."""
    3777-    name, num = folder.name, folder.name.split("-")[0]
    3778-    if state is None or member != "live":
    3779-        why = (
    3780-            'the base branch lands through pull requests ([git] land = "pr"), which a landing '
    3781-            f"train proposes: run /sdlc-factory:land {num}, or /sdlc:close {num} by hand"
    3782-        )
    3783-        return factory.emit({"change": name, "refusals": [why]}, 1)

### Call 13

Command:
    grep -n "def _train_moved" -A30 plugins/factory/scripts/landing.py; grep -n "racing\|_train_moved\|def test_.*moved" tests/test_land.py | head -20
Exit: 0
Stages: 0 0
Output:
    3581-    """Land change `ident`'s second half: `sdlc.py close` run from the main checkout (from inside
    3582-    the change's worktree it would keep the worktree), which merges, archives, removes the folder,
    3583-    the worktree and the branch, and pushes as `git.push` says. Its JSON passes through. In a
    3584-    train (`train_names()`), only the next change to close: the base's tip is checked against the
    3585-    tip the train expects (another tip is a move: counted once for the train, every change not
    3586-    landed unstacked to stack on the base anew, `state: moved`, nothing closed), the change's own
    3587-    commits are rebased onto the base past the `Close` commits before it (`--onto <base> <on>`),
    3588-    and past a move of the register alone (`register_only()`, counted as `register_moves`, nothing
    3589-    re-stacked or gated again; in the race after a refused close, `state: moved` with
    3590-    `register_only`, and the next reading closes the same change),
    3591-    its `runs/land-train.md` and record amended in, and after the close the train records it
    3592-    landed and the new tip it expects. Outside a train a base that moved is a stop: the train is
    3593-    what brings a change up to date. A change an earlier train committed, taken again by a train
    5829:def test_a_put_back_returns_a_moved_change_to_before_its_move(tmp_path, capsys) -> None:
    6050:def test_a_move_racing_close_reads_as_moved(tmp_path, capsys, monkeypatch) -> None:
    6059:    def racing(args: list[str], cwd: Path):
    6065:    monkeypatch.setattr(factory, "_sdlc", racing)
    6099:def test_a_register_only_move_racing_close_closes_next(tmp_path, capsys, monkeypatch) -> None:
    6110:    def racing(args: list[str], cwd: Path):
    6116:    monkeypatch.setattr(factory, "_sdlc", racing)

### Call 14

Command:
    sed -n 5990,6135p tests/test_land.py
Exit: 0
Output:
        monkeypatch.setattr(factory, "_sdlc", racing)
        code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
        assert (code, out) == (
            0, {"change": tree.name, "state": "moved", "register_only": True, "moves": 0}
        ), out  # fmt: skip
        monkeypatch.setattr(factory, "_sdlc", real)
        reading = _run(capsys, factory.train.cmd_train, root)[1]
        assert (reading["next"], reading["change"]) == ("close", tree.name), reading
        assert (reading["moves"], reading["register_moves"]) == (0, 1), reading
        code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
        assert code == 0 and "merge" in out["done"], out
        assert "Late 1" in register.read_text(encoding="utf-8")


    @needs_uv
    def test_a_register_only_move_outside_a_train_still_stops(tmp_path, capsys) -> None:
        """270 R8: outside a train, a base that moved by the register alone still stops the close:
        the train is what brings a change up to date."""
        root = _repo(tmp_path)
        register = _registered(root)

### Call 15

Command:
    grep -n "^def _repo\|^def _move\|^def _ready\|^def _stack\|^def _run\b\|^def _run(" -A22 tests/test_land.py | head -130
Exit: 0
Stages: 0 0
Output:
    5500-    _git(root, "add", f"elsewhere-{n}.txt")
    5501-    _git(root, "commit", "-q", "-m", f"main moves on, {n}")
    5502-
    5503-
    5504-def _bound(root: Path, moves: int) -> None:
    5505-    (root / ".sdlc").mkdir(exist_ok=True)
    5506-    (root / ".sdlc" / "factory.toml").write_text(f"[land]\nmoves = {moves}\n", encoding="utf-8")
    5507-    _git(root, "add", "-A")
    5508-    _git(root, "commit", "-q", "-m", f"land.moves = {moves}")
    5509-
    5510-
    5511-def _behind_by(root: Path, n: int, start: int = 0) -> None:
    5512-    """The base branch moves on by `n` commits, the first of them editing README.md's last line,
    5513-    which the change's first line leaves alone."""
    5514-    for k in range(start, start + n):
    5515-        if k == 0:
    5516-            (root / "README.md").write_text("one\ntwo\nthree, said main\n", encoding="utf-8")
    5517-            _git(root, "commit", "-q", "-am", "main edits README")
    5518-        else:
    5519-            _move(root, k)

### Call 16

Command:
    grep -n "def test_pull_base_never_forces" -B30 -A30 tests/test_modules.py
Exit: 0
Output:
    3623-                n.value for n in ast.walk(call)
    3624-                if isinstance(n, ast.Constant) and isinstance(n.value, str)
    3625-            }  # fmt: skip
    3626-            if hit := words & banned:
    3627-                wrong.append(f"{name}: {sorted(hit)}")
    3628-            if "merge" in words and "--ff-only" not in words:
    3629-                wrong.append(f"{name}: a merge without --ff-only")
    3630-    assert not wrong, wrong
    3631-
    3632-
    3633-NETWORK_GIT = {"fetch", "pull", "ls-remote", "push", "clone"}
    3634-
    3635-
    3636-def test_the_factory_makes_no_network_git_call() -> None:
    3637-    """681 R16: the factory reaches the remote only through `sdlc.py`'s commands: no git call in
    3638-    `plugins/factory/scripts/`, an argv list or a `_git`-like helper's arguments, names a verb
    3639-    that reaches the network."""
    3640-    found = []
    3641-    for path in sorted((ROOT / "plugins" / "factory" / "scripts").glob("*.py")):
    3642-        for call in (n for n in ast.walk(_tree(path)) if isinstance(n, ast.Call)):

### Call 17

Command:
    sed -n 212,300p tests/test_push.py; grep -n "^PUSH_CLOSE\|^PUSH" tests/test_push.py; sed -n 1,40p tests/intents.py
Exit: 0
Output:
        if text.startswith("---\n") and (end := text.find("\n---", 4)) != -1:
            head, body = text[: end + 1], text[end + 1 :]
            if not re.search(r"^origin:", head, re.M):
                head += f"origin: {origin}\n"
        body = PROMPT_RE.sub("Written.", body)
        tier = re.search(r"^tier:\s*(\S+)", head, re.M)
        wanted = [*SECTIONS, *(["Approach"] if tier and tier.group(1) == "1" else [])]
        for name in wanted:
            heading = f"## {name}"
            lines = body.splitlines()
            if heading not in (ln.rstrip() for ln in lines):
                body = body.rstrip("\n") + f"\n\n{heading}\n\nWritten.\n"
                continue
            at = next(i for i, ln in enumerate(lines) if ln.rstrip() == heading)
            rest = lines[at + 1 :]
            end = next((i for i, ln in enumerate(rest) if ln.startswith("## ")), len(rest))
            if not any(ln.strip() for ln in rest[:end]):
                lines[at + 1 : at + 1] = ["", "Written."]
                body = "\n".join(lines) + ("\n" if body.endswith("\n") else "")
        return head + body

### Call 18

Command:
    grep -n "def _push\b\|def _push(" -A15 scripts/closing.py | head -25; grep -rn "cmd_drop(" tests/*.py | head -5; grep -n "def cmd_drop" -A5 scripts/sdlc.py
Exit: 0
Output:
    2172-        ["git", "-C", str(home), "push", "-q", remote, ref], capture_output=True, encoding="utf-8",
    2173-        errors="replace", stdin=subprocess.DEVNULL, env=sdlc.git_env({"GIT_TERMINAL_PROMPT": "0"}),
    2174-    )  # fmt: skip
    2175-    if made.returncode == 0:
    2176-        return None
    2177-    return made.stderr.strip() or made.stdout.strip() or f"exited {made.returncode}"
    2178-
    2179-
    2180-def _push_plan(home: Path, cfg: dict, point: str) -> dict:
    tests/test_archive.py:1150:    assert sdlc.cmd_drop(sdlc.checkout_of(folder), None) == 0
    tests/test_archive.py:1228:    assert sdlc.cmd_drop(sdlc.checkout_of(folder), None) == 0
    tests/test_archive.py:1306:    assert sdlc.cmd_drop(sdlc.checkout_of(folder), None) == 0
    tests/test_archive.py:1378:    assert sdlc.cmd_drop(tree, None) == 0
    tests/test_archive.py:1388:    assert sdlc.cmd_drop(tree, None) == 1
    8257:def cmd_drop(root: Path, ident: str | None, check_only: bool = False) -> int:
    8258-    """Record a change as dropped on its own branch: stamp `stage: dropped` and `dropped_at:` in
    8259-    place, and commit its folder with the state `new` wrote beside it. Close then lands the record
    8260-    on main, or, with `[git] land = "pr"` there, leaves it on the change's issue alone, which the
    8261-    report's `question` then says (`closing.drop_clause()`). The reason is the human's prose,
    8262-    written by /sdlc:drop before this runs: refused without it, and refused while anything else in

### Call 19

Command:
    sed -n 1360,1385p tests/test_archive.py; grep -n "DROPPED =" scripts/sdlc.py
Exit: 0
Output:
    def test_dropping_a_change_set_to_dropped_by_hand_finds_how_far_it_got(tmp_path, gh) -> None:
        root = _repo(tmp_path)
        folder = _open(root)
        tree = sdlc.checkout_of(folder)
        intent = folder / "intent.md"
        intent.write_text(intent.read_text().replace("stage: plan\n", "stage: test\n", 1))
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "-m", "work")
        intent.write_text(
            intent.read_text().replace("stage: test\n", "stage: dropped\n", 1) + "\n## Dropped\n\nNo.\n"
        )
        assert sdlc.cmd_drop(tree, None) == 0
        assert "dropped_at: test" in intent.read_text()


    def test_drop_refuses_without_a_reason_or_with_other_work_uncommitted(tmp_path, gh, capsys) -> None:
        root = _repo(tmp_path)
        folder = _open(root)
        tree = sdlc.checkout_of(folder)
    8170:DROPPED = "Dropped"

### Call 20

Command:
    cat >> tests/test_base_pull.py <<'EOF'


    # ---------------------------------------------------------------- 685: a local landing pulls first

    LANDING_KEYS = {"remote", "branch", "state", "tip", "commits", "why", "command"}
    QUIET = ("current", "ahead", "behind", "pulled")
    PUSH_CLOSE = '[git]\npush = ["close"]\n'
    PUSH_RELEASE = '[git]\npush = ["release"]\n'
    RELEASE = '[release]\nversion_files = ["pkg.json"]\n'
    PKG = '{\n  "name": "demo",\n  "version": "0.4.2"\n}\n'


    def _host(tmp_path: Path, config: str = "", remote: bool = True, extra=None) -> Path:
        return _repo(tmp_path, remote, {".sdlc/config.toml": config, **(extra or {})})


    def _shipped(root: Path, capsys) -> Path:
        """Change 001 opened in its worktree, shipped and committed there, as /sdlc:ship leaves it."""
        tree = _opened(root, capsys)
        intent = tree / ".sdlc" / "work" / tree.name / "intent.md"
        text = intents.written(intent.read_text(encoding="utf-8"))
        _write(intent, text.replace("impact:\n", "impact: none\n", 1))
        assert sdlc.cmd_ship(root, "001") == 0
        _write(tree / "thing.txt", "the change\n")
        _git(tree, "add", "thing.txt", ".sdlc")
        _git(tree, "commit", "-q", "-m", f"ship {tree.name}")
        capsys.readouterr()
        return tree


    def _close(root: Path, capsys, monkeypatch, check_only: bool = False) -> tuple[int, dict]:
        monkeypatch.chdir(root)
        capsys.readouterr()
        code = closing.cmd_close(root, "001", check_only)
        return code, json.loads(capsys.readouterr().out)


    def _releasable(tmp_path: Path, config: str = "") -> Path:
        """A host with version files, released at v0.4.2, one change closed since, all pushed."""
        root = _host(tmp_path, RELEASE + config, extra={"pkg.json": PKG})
        _git(root, "tag", "-a", "v0.4.2", "-m", "v0.4.2")
        folder = ".sdlc/work/002-reopen-drafts"
        _write(root / folder / "intent.md",
               "---\nid: 002\nslug: reopen-drafts\ntier: 1\nimpact: patch\nstage: shipped\n---\n\n"
               "# 002 — Reopen drafts\n")  # fmt: skip
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "Reopen drafts")
        _git(root, "rm", "-r", "-q", folder)
        _git(root, "commit", "-q", "-m", "Close 002-reopen-drafts")
        _git(root, "push", "-q", "origin", "main", "v0.4.2")
        return root


    def _release(root: Path, capsys, check_only: bool = False) -> tuple[int, dict]:
        capsys.readouterr()
        code = sdlc.cmd_release(root, check_only)
        return code, json.loads(capsys.readouterr().out)


    def _held(root: Path, tmp_path: Path) -> None:
        """The remote's tip brought into this clone's objects, the base left where it is."""
        _git(root, "fetch", "-q", "origin")


    def _unreadable(root: Path, tmp_path: Path) -> None:
        _git(root, "remote", "set-url", "origin", str(tmp_path / "nowhere.git"))


    # Each case: what happens before the change opens (or the release is set up), and after.
    CASES = {
        "current": ((), ()),
        "ahead": ((_ahead,), ()),
        "behind": ((), (_remote_moves_by,)) if False else ((), ()),
    }
    EOF
    echo
Exit: 0
Output:
    (Bash completed with no output)

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_base_pull.py")
    t = p.read_text()
    t = t.replace("import pytest\nfrom factory_helpers import factory, sdlc\n", "import intents\nimport pytest\nfrom factory_helpers import factory, sdlc\n", 1)
    t = t.replace('''def _shipped(root: Path, capsys) -> Path:
        """Change 001 opened in its worktree, shipped and committed there, as /sdlc:ship leaves it."""
        tree = _opened(root, capsys)
        intent = tree / ".sdlc" / "work" / tree.name / "intent.md"
        text = intents.written(intent.read_text(encoding="utf-8"))
        _write(intent, text.replace("impact:\\n", "impact: none\\n", 1))''', '''def _shipped(root: Path, capsys, impact: str = "none") -> Path:
        """Change 001 opened in its worktree, shipped and committed there, as /sdlc:ship leaves it."""
        tree = _opened(root, capsys)
        intent = tree / ".sdlc" / "work" / tree.name / "intent.md"
        text = intents.written(intent.read_text(encoding="utf-8"))
        _write(intent, text.replace("impact:\\n", f"impact: {impact}\\n", 1))''', 1)
    t = t.replace('''    _git(root, "tag", "-a", "v0.4.2", "-m", "v0.4.2")
        _shipped(root, capsys)
        seen = _asked(monkeypatch)''', '''    _git(root, "tag", "-a", "v0.4.2", "-m", "v0.4.2")
        _shipped(root, capsys, "patch")
        seen = _asked(monkeypatch)''', 1)
    p.write_text(t)
    EOF
    grep -n "^import intents\|impact: str\|_shipped(root, capsys, \"patch\")" tests/test_base_pull.py; uv run --group dev pytest tests/test_base_pull.py -q -n 4 -k "landing or close or release or check_reads or rerun or unreadable or remote_without or pull_left" 2>&1 | tail -40
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[current-release]
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[ahead-release]
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[ahead-close]
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[behind-release]
    FAILED tests/test_base_pull.py::test_a_remote_without_the_base_branch_lands_as_today
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[behind-close]
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[behind held-release]
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[diverged-release]
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[behind held-close]
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[diverged-close]
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[left-release]
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[left-close]
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[unreadable-release]
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[unreadable-close]
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[absent-release]
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[absent-close]
    FAILED tests/test_base_pull.py::test_a_release_behind_the_remote_pulls_and_releases_nothing
    FAILED tests/test_base_pull.py::test_a_release_on_a_diverged_base_is_refused
    FAILED tests/test_base_pull.py::test_a_landing_reads_the_remote_outside_the_main_lock
    46 failed, 3 passed in 11.85s

### Call 22

Command:
    uv run --group dev pytest tests/test_base_pull.py -q -n 4 -k "landing or close or release or check_reads or rerun or unreadable or remote_without or pull_left" 2>&1 | grep -E "^E  " | sort | uniq -c | sort -rn | head -20
Exit: 0
Stages: 1 0 0 0 0 0
Output:
      24 E       KeyError: 'pull'
      16 E           KeyError: 'pull'
       5 E       assert (0 == 1)
       4 E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>.../repo', 'archive': {'target': 'none', 'location': None, 'kept_because': 'archive.target is
       1 E       AssertionError: {'version': '0.4.2', 'next': '0.4.3', 'tag': 'v0.4.3', 'files': ['pkg.json'], ...}
       1 E           AssertionError: {'version': '0.4.2', 'next': '0.4.3', 'tag': 'v0.4.3', 'files': ['pkg.json'], ...}
       1 E           assert (0 == 1)

### Call 23

Command:
    uv run --group dev pytest tests/test_base_pull.py -q -n 4 2>&1 | tail -30
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 96%]
    ...                                                                      [100%]
    75 passed in 10.51s

### Call 24

Command:
    sed -n 3628,3650p tests/test_modules.py
Exit: 0
Output:
        wrong = []
        for name, fn in reached.items():
            for call in (n for n in ast.walk(fn) if isinstance(n, ast.Call)):
                words = {
                    n.value for n in ast.walk(call)
                    if isinstance(n, ast.Constant) and isinstance(n.value, str)
                }  # fmt: skip
                if hit := words & banned:
                    wrong.append(f"{name}: {sorted(hit)}")
                if "merge" in words and "--ff-only" not in words:
                    wrong.append(f"{name}: a merge without --ff-only")
        assert not wrong, wrong


    NETWORK_GIT = {"fetch", "pull", "ls-remote", "push", "clone"}


    def test_the_factory_makes_no_network_git_call() -> None:
        """681 R16: the factory reaches the remote only through `sdlc.py`'s commands: no git call in
        `plugins/factory/scripts/`, an argv list or a `_git`-like helper's arguments, names a verb

### Call 25

Command:
    uv run --group dev pytest tests/test_modules.py -q -k "never_forces" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ..                                                                       [100%]
    2 passed, 212 deselected in 0.13s

### Call 26

Command:
    uv run --group dev pytest -q -n 4 tests/test_pull_request.py::test_a_local_close_stays_local tests/test_release_pull_request.py::test_a_local_release_is_as_it_was tests/test_push.py::test_a_refused_push_never_fails_the_close 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       assert (1 == 0)
    1 failed, 4 passed in 2.31s

### Call 27

Command:
    sed -n 1,60p tests/test_release_pull_request.py | grep -n "sdlc\|import\|^pr\|rel =" ; grep -n "^def _release" -A8 tests/test_release_pull_request.py
Exit: 0
Output:
    8:import re
    9:import shlex
    10:import shutil
    11:import subprocess
    12:from pathlib import Path
    14:import pytest
    15:import test_pull_request as pr
    16:import test_release as rel
    18:sdlc, closing = pr.sdlc, pr.sdlc.closing
    21:BRANCH = "sdlc-release"
    22:REF = f"refs/sdlc/proposed/{BRANCH}"
    80:def _release(root: Path, capsys, **flags) -> tuple[int, dict]:
    81-    capsys.readouterr()
    82-    code = sdlc.cmd_release(root, **flags)
    83-    return code, json.loads(capsys.readouterr().out)
    84-
    85-
    86-def _check(root: Path, capsys, **flags) -> dict:
    87-    code, out = _release(root, capsys, check_only=True, **flags)
    88-    assert code == 0, out

### Call 28

Command:
    grep -n "^NEW_KEYS" -A3 tests/test_release_pull_request.py; uv run --group dev pytest -q -n 4 tests/test_pull_request.py::test_a_local_close_stays_local tests/test_release_pull_request.py::test_a_local_release_is_as_it_was 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    146:NEW_KEYS = {"land", "state", "pr", "asks", "question", "preview", "approves"}
    147-
    148-
    149-@pytest.mark.parametrize("land", [None, "local"])
    E       TypeError: _asked() missing 2 required positional arguments: 'capsys' and 'monkeypatch'
    E       TypeError: _asked() missing 2 required positional arguments: 'capsys' and 'monkeypatch'
    E       TypeError: _asked() missing 2 required positional arguments: 'capsys' and 'monkeypatch'
    E       TypeError: _asked() missing 2 required positional arguments: 'capsys' and 'monkeypatch'
    4 failed in 1.55s

### Call 29

Command:
    grep -n "def _asked\|_asked(monkeypatch)" tests/test_pull_request.py tests/test_release_pull_request.py
Exit: 0
Output:
    tests/test_pull_request.py:114:def _asked(monkeypatch) -> list[tuple[str, ...]]:
    tests/test_pull_request.py:144:    ran, asked = _spied(monkeypatch), _asked(monkeypatch)
    tests/test_pull_request.py:2295:def _asked(root: Path, capsys, monkeypatch) -> dict:
    tests/test_release_pull_request.py:155:    ran, asked = pr._spied(monkeypatch), pr._asked(monkeypatch)

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    for f, pairs in {
        "tests/test_pull_request.py": [("def _asked(monkeypatch) -> list", "def _remote_asks(monkeypatch) -> list"), ("_spied(monkeypatch), _asked(monkeypatch)", "_spied(monkeypatch), _remote_asks(monkeypatch)")],
        "tests/test_release_pull_request.py": [("pr._asked(monkeypatch)", "pr._remote_asks(monkeypatch)")],
    }.items():
        p = Path(f); t = p.read_text()
        for a, b in pairs:
            assert t.count(a) == 1, (f, a); t = t.replace(a, b)
        p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_pull_request.py::test_a_local_close_stays_local tests/test_release_pull_request.py::test_a_local_release_is_as_it_was 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    4 passed in 1.27s

### Call 31

Command:
    uv run --group dev pytest -q tests/test_push.py::test_a_refused_push_never_fails_the_close 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 0.90s

### Call 32

Command:
    grep -n "portable" tests/test_push.py tests/test_base_pull.py | head; grep -n "needs_uv =" -A3 tests/test_land.py | head; grep -n "^from\|^import" tests/test_land.py | head -20
Exit: 0
Stages: 0 0
Output:
    56-
    57-def _git(root: Path, *args: str) -> str:
    9:from __future__ import annotations
    11:import ast
    12:import contextlib
    13:import importlib.util
    14:import io
    15:import json
    16:import os
    17:import re
    18:import shutil
    19:import subprocess
    20:import sys
    21:from pathlib import Path
    23:import in_process
    24:import intents
    25:import pytest
    26:from factory_helpers import _recorded, git_calls, said_calls
    27:from in_process import REAL_PROCESS_TESTS, InProcessRefused
    28:from train_driver import drive_train

### Call 33

Command:
    uv run --group dev pytest -q tests/test_land.py -k "follows_a_move_its_close_pulled_in or racing_close" -n 3 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    3 passed in 1.82s

### Call 34

Command:
    echo "cpus=$SDLC_CPUS"; ls tests | grep -iE "close|release|push|archive|adoption|deploy|drop|train|land|register|publish" 
Exit: 0
Stages: 0 0
Output:
    cpus=1
    register_forms.py
    test_adoption.py
    test_archive.py
    test_deploy_lifecycle.py
    test_deploy.py
    test_land_pr.py
    test_land.py
    test_push.py
    test_register_edits.py
    test_register_github.py
    test_register_lands.py
    test_register_move.py
    test_release_lifecycle.py
    test_release_pull_request.py
    test_release_units.py
    test_release.py
    test_train_lifecycle.py
    test_train.py
    train_driver.py

### Call 35

Command:
    timeout 800 uv run --group dev pytest -q -p no:randomly tests/test_push.py tests/test_release.py tests/test_deploy.py tests/test_release_units.py tests/test_pull_request.py tests/test_release_pull_request.py 2>&1 | grep -E "^FAILED|passed|failed" | head -30
Exit: 0
Stages: 0 0 0
Output:
    918 passed, 6 skipped in 324.14s (0:05:24)

### Call 36

Command:
    wc -l skills/close/SKILL.md skills/release/SKILL.md && grep -n "^#\|fast-forward\|Step 1\|refusals" skills/close/SKILL.md | head -40
Exit: 0
Stages: 0 0
Output:
         255 skills/close/SKILL.md
         203 skills/release/SKILL.md
         458 total
    3:description: Close a shipped change from the session you're in — bring the session back to the main checkout, fast-forward main to the change's branch, mirror its folder to the tracker (its GitHub issue by default), remove the folder from
    15:# Close — land a shipped change and tidy up after it
    18:in its own worktree. What's left is easy to forget or do in the wrong order: fast-forward `main`,
    54:## Step 0 — The plan (mechanical, no confirmation needed)
    97:The JSON's `deletes`, for a shipped change not yet merged, is what the fast-forward deletes from
    104:## Step 1 — Show it
    114:`push.unpushed` null, say there's no tracking ref to list them from, and the push still goes. **If there are refusals, stop here** and say what each needs: `/sdlc:ship` first, commit
    120:## Step 2 — WAIT for explicit approval
    124:> `Close NNN-slug: fast-forward <git.base> to it, archive it to <where>, commit the removal of .sdlc/work/NNN-slug/ as "Close NNN-slug", then remove its worktree and delete its branch? (yes / no)`
    140:When `deletes` lists any path, follow `fast-forward <git.base> to it` with `, deleting from the
    146:follow `fast-forward <git.base> to it` with `, file <register.file> and retire <register.retire>
    166:## Step 3 — Land it
    190:## Step 4 — Report and stop
    244:## Out of scope

### Call 37

Command:
    sed -n 90,170p skills/close/SKILL.md
Exit: 0
Output:
    `preview` of each yes option: the script words it from what that run and the ones after it do. Only
    when its `asks` is `false` is there nothing to ask, since an earlier yes covers the run: say so, and
    go on to Step 3.

    Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    an option in that order, labelled as written, `header` the skill's name, and the commit `main` moves
    to, then, each when present, the paths `deletes` lists, the commits `push.unpushed.ahead` sends, and
    the command `cleanup` runs as the `preview` of each yes option. A preview past 40 lines keeps its
    approving part and ends "… <k> more lines in <path>", or "… <k> more lines, shown above" when no
    file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves;
    dismissed, empty, timed out or refused is a no. If the tool is unavailable or refused, ask the same
    text, answers in parentheses, right after what the preview holds, and stop.

    **Do nothing more until the human says yes.** Approval is for this change only.

    ## Step 3 — Land it

    1. If this session is in the change's worktree (as `/sdlc:intent` leaves it), call
       `ExitWorktree` with `action: "keep"` first, so the session is back in the main checkout before
       its worktree goes. Never `"remove"`: that deletes the branch whether or not it's merged. If it

### Call 38

Command:
    grep -n "^#\|Ask literally\|^> " skills/release/SKILL.md | head -40
Exit: 0
Stages: 0 0
Output:
    14:# Release — turn a batch of closed changes into a version
    36:## Step 0 — What's landed (mechanical, no confirmation needed)
    75:## Step 1 — The plan
    119:## Step 2 — WAIT for explicit approval
    121:Ask literally:
    123:> `Release <next>: set it in <files>, commit "Release <next>" with these notes, and tag it <tag>? Nothing is pushed. (yes / release as another version / no)`
    127:> `Release <unit> <next> (tag <tag>), <unit> <next> (tag <tag>): set them in <files>, commit "<subject>" with these notes, and tag each? Nothing is pushed. (yes / release one unit alone / no)`
    161:## Step 3 — Make it
    178:## Step 4 — Report and stop
    197:## Out of scope

### Call 39

Command:
    sed -n 75,180p skills/release/SKILL.md
Exit: 0
Output:
    ## Step 3 — Make it

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py release
    ```

    With `--unit <unit>` and `--version X.Y.Z` exactly as approved, if either was, and
    `--approved <leftover.approves>` only after a yes to a question that named `leftover.deletes`:
    without it the release is made and the branch stays. Exit 0 is `done`:
    the version files, the changelog when configured, the `after_bump` command when configured, the
    `prepare` command when configured, the commit, the tag (one per unit, with units), the `note` of
    what was prepared, and `push` when it pushed. A failed push never fails the release:
    `push_failed` says why, and the release stays made and local for `/sdlc:publish` to push. Exit 1
    reports the step that failed and what it said, in `refusals`; the files are put back (every
    unit's, with units) when an `after_bump` or `prepare` command or the commit fails, so a rerun
    finds `main` as it was, apart from any `untracked` file the command left, which the output lists.

    ## Step 4 — Report and stop

    Report the version, the commit and tag, the notes, and what was prepared (`prepared`, and

### Call 40

Command:
    timeout 600 uv run --group dev pytest -q tests/test_skills.py tests/test_output_checks.py 2>&1 | grep -E "^FAILED|^E  |passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    792 passed in 4.35s

### Call 41

Command:
    grep -n "Starting from the remote" docs/REFERENCE.md; n=$(grep -n "Starting from the remote's base" docs/REFERENCE.md | head -1 | cut -d: -f1); sed -n "${n},$((n+45))p" docs/REFERENCE.md
Exit: 0
Output:
      v2.1.281 rejects `"attribution": false` and skips the whole file. `readiness` gives that object
      as `attribution.merge` until the file holds it, and warns when `.claude/settings.local.json` sets
      another, which wins over the shared file. `/sdlc:ship` leaves the lines out of its commit too.
      Setup's record notes the object, and `/sdlc:uninstall` removes it only when it is still exactly
      that.
    - **`true`:** the harness's own lines, and nothing written.

    With no base branch, or one that doesn't exist here, every command that writes refuses before it
    does anything: `new` before it claims a number, so no GitHub issue is opened for a change that
    can't be made, and `base`, `close`, `release`, `publish` and `retro-commit` too. `status`,
    `unreleased` and `retro` report it and list no landed changes.

    Changing `base` in a repo that has already closed changes points every history reader at the new
    branch's line. The changes closed on the old one aren't found there unless the old branch was
    merged into it by fast-forward.

    ### Landing through a pull request: `[git] land`

    Unset or `"local"`, `/sdlc:close` fast-forwards the local base branch to a change, and `[git] push`
    says whether that reaches the remote. With `"pr"`, for a base branch that takes no push and wants a

### Call 42

Command:
    grep -n "Writes before a WAIT\|^\*\*Closing" AGENTS.md
Exit: 0
Output:
    131:**Writes before a WAIT.** Eleven, each a named exception to confirm-before-writing whose docstring
    149:**Closing: `cmd_close()`,** in `scripts/closing.py` with `_main_lock()` and `_push()`. Every git

### Call 43

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text()
    a = "by `merge --ff-only` under the main lock\n(`closing.pull_base()`); ship's"
    assert t.count(a) == 1, a
    t = t.replace(a, "by `merge --ff-only` under the main lock\n(`closing.pull_base()`), which close and release also make, after their yes and so inside it, not\nas exceptions (`closing.landing_pull()`, 685); ship's")
    b = "Every git\nstep is one git refuses when something would be lost, and a rerun resumes"
    assert t.count(b) == 1, b
    t = t.replace(b, "Its merge is\npreceded by the pull, which refuses a base diverged from the remote's (685). Every git\nstep is one git refuses when something would be lost, and a rerun resumes")
    p.write_text(t)
    EOF
    sed -n 131,160p AGENTS.md
Exit: 0
Output:
    `/sdlc-factory:build <register id> …`, whose drafts wait in `.sdlc/reports/seeds/<lead>/` until
    `open-seed` runs after the yes (`cmd_seed()`, `cmd_open_seed()`); `start --for build`'s spent hold
    (`cmd_start()`, `spend_hold()`); autopilot's ranking, `RANKING_FILE` (`preview()`,
    `begin_ranking()`); and `/sdlc-factory:spike`'s throwaway checkout of the base branch, its branch
    and its ignored state in `.sdlc/reports/spikes/<id>/`, removed on every way out, a no included,
    while the notes its question approves wait for the yes (`cmd_spike()`). Never a stash (the stack
    is shared across worktrees), and never a merge of `main` into the branch, which close would put on
    `main`'s first-parent line, where `closed_changes()` walks.

    **Closing: `cmd_close()`,** in `scripts/closing.py` with `_main_lock()` and `_push()`. Its merge is
    preceded by the pull, which refuses a base diverged from the remote's (685). Every git
    step is one git refuses when something would be lost, and a rerun resumes where a failed step
    stopped; a refused push, deploy or cleanup never fails a close: the change has landed. The `Close`
    commit removes the folder and files and retires the change's register entries in the same commit
    (`_close_commit()`), so its first parent is still the change's commit, and close holds
    `_main_lock()` from its merge to that commit, so no `File` commit comes between the two. It refuses
    a branch carrying another change's commits (`_carries_others()`). The host's `close_cleanup` and
    `land_deploy` are read from the base branch's config as it was before the merge (`_config_at()`), so
    a change can't turn on its own: the cleanup runs only behind the question's yes, and with
    `_step_remove_notes()` is all close deletes beyond the change's folder, worktree and branch; the

### Call 44

Command:
    grep -n "a local close fetches nothing\|fetches nothing\|reads nothing of the remote\|landing reads\|never reads the remote" README.md docs/*.md plugins/factory/README.md scripts/closing.py scripts/sdlc.py | head -20; sed -n 1,60p scripts/closing.py | grep -n "pull_base\|remote" 
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:355:A local landing reads the remote first too. Where `[git] land` is `local`, `close` (before its
    docs/REFERENCE.md:1523:The factory's landing reads either as its `issue` signal, and the records ledger keeps the number:
    scripts/closing.py:2577:    there and fetches nothing: `behind`, `commits` those the remote has, None while its tip isn't
    scripts/sdlc.py:8561:    (`cmd_resolve()`) rather than stopping. The factory's landing reads the same refusal and
    scripts/sdlc.py:12171:    `register_github.plan()`, as a landing reads a rerun, and `write()`, which never renames one
    51:request, its `Close` commit is on its remote branch and under `sdlc.PROPOSED_REF` alone, never on

### Call 45

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py"); t = p.read_text()
    a = """    shipped or a dropped change, and `_run_close_steps()` runs them under the lock.
    """
    assert t.count(a) == 1
    t = t.replace(a, """    shipped or a dropped change, and `_run_close_steps()` runs them under the lock. Before the
        merge of a shipped change, and outside the lock, `_landing_refusals()` reads the remote's base
        and brings the local one up through `pull_base()` (685), so the rest is checked against the base
        the merge moves from.
    """)
    b = """    \"\"\"Bring the local base branch up to the remote's before a change starts from it (681): `new
        --worktree`, `base` and `resolve`'s start call it."""
    assert t.count(b) == 1
    t = t.replace(b, """    \"\"\"Bring the local base branch up to the remote's before a change starts from it (681): `new
        --worktree`, `base` and `resolve`'s start call it, and a local landing's run through
        `landing_pull()` (685).""")
    p.write_text(t)
    p = Path("scripts/sdlc.py"); t = p.read_text()
    c = """    to release (or the one `unit` names) is made in that one commit, `Release <name> <v>, …`,
        each with its own tag.
    """
    assert t.count(c) == 1
    t = t.replace(c, """    to release (or the one `unit` names) is made in that one commit, `Release <name> <v>, …`,
        each with its own tag. With a remote, the remote's base is read first
        (`closing.landing_pull()`, 685): a run whose pull moved the base stops there, releasing nothing
        its question didn't show (`_release_pull_refusals()`).
    """)
    p.write_text(t)
    EOF
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests
Exit: 1
Output:
    1622 |         ]
    1623 |     if state == "unreadable" and "close" in c.cfg["git"]["push"]:
    1624 |         return [f"{pull['why']}. close pushes {trunk} there, so it lands once it can be read. {kept}"]
         |                                                                                                     ^^
    1625 |     if state == "behind" and not (
    1626 |         _held_here(main, tip)
         |

    E501 Line too long (102 > 100)
         --> scripts/sdlc.py:10966:101
          |
    10964 |     if state == "left":
    10965 |         command = f": {pull['command']}" if pull["command"] else ""
    10966 |         return [f"{trunk} is behind {remote}'s, and the pull left it: {pull['why']}{command}. {kept}"]
          |                                                                                                     ^^
    10967 |     if state == "unreadable" and "release" in cfg["git"]["push"]:
    10968 |         return [f"{pull['why']}. release pushes {trunk} there, so it releases once it can be read. "
          |

    Found 2 errors.

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py"); t = p.read_text()
    a = """        return [f"{pull['why']}. close pushes {trunk} there, so it lands once it can be read. {kept}"]"""
    assert t.count(a) == 1
    t = t.replace(a, """        why = f"close pushes {trunk} there, so it lands once it can be read"
            return [f"{pull['why']}. {why}. {kept}"]""")
    p.write_text(t)
    p = Path("scripts/sdlc.py"); t = p.read_text()
    a = """        return [f"{trunk} is behind {remote}'s, and the pull left it: {pull['why']}{command}. {kept}"]"""
    assert t.count(a) == 1
    t = t.replace(a, """        left = f"{trunk} is behind {remote}'s, and the pull left it"
            return [f"{left}: {pull['why']}{command}. {kept}"]""")
    p.write_text(t)
    EOF
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests
Exit: 0
Output:
    All checks passed!
    239 files already formatted
    [This command modified 2 files you've previously read: scripts/closing.py, scripts/sdlc.py. Call Read before editing.]

### Call 47

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -20
Exit: 0
Stages: 0 0
Output:
    usage: sdlc.py accept [-h] [--shipping] [--base BASE] id

    positional arguments:
      id           the 3-digit id, e.g. 025

    options:
      -h, --help   show this help message and exit
      --shipping   a step of /sdlc:ship: mark the change as being shipped, for the
                   board
      --base BASE  the commit the change's own work sits on, given to the checks
                   as SDLC_BASE; an ancestor of HEAD, else refused (default: the
                   merge base)

### Call 48

Command:
    uv run --quiet --script scripts/sdlc.py accept 685 2>&1 | tail -30; git status --short
Exit: 0
Output:
      "problems": [],
      "warnings": [
        "checks.md: ## close-skill-shows-the-pull: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>",
        "checks.md: ## release-skill-shows-the-pull: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>",
        "checks.md: ## docs-name-the-landing-pull: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"
      ]
    }
     M AGENTS.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/sdlc.py
     M skills/close/SKILL.md
     M skills/release/SKILL.md
     M tests/test_base_pull.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_pull_request.py
     M tests/test_push.py
     M tests/test_release_pull_request.py
    ?? .sdlc/work/685-local-landing-reads-the-remote-first/

### Call 49

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/685-local-landing-reads-the-remote-first/checks.md"); t = p.read_text()
    pairs = [
     ("""grep -qF 'When the JSON has `pull`, show what the landing found' skills/close/SKILL.md
    grep -qF "put \\`bring <git.base> up to <remote>'s" skills/close/SKILL.md
    """, """grep -qzE 'When the JSON has `pull`, show what the landing[[:space:]]+found' skills/close/SKILL.md
    grep -qzE 'put `bring <git.base> up to <remote>.s[[:space:]]+first, then`' skills/close/SKILL.md
    """),
     ("""grep -qF "> \\`Bring <git.base> up to <remote>'s and stop, releasing nothing, so /sdlc:release plans again with what it brings in? (yes / no)\\`" skills/release/SKILL.md
    grep -qF 'with `pull` as each yes option' skills/release/SKILL.md
    """, """grep -qzE 'Bring <git.base> up to <remote>.s and stop, releasing nothing, so[[:space:]]+/sdlc:release plans again with what it brings in' skills/release/SKILL.md
    grep -qzE 'with `pull` as each[[:space:]]+yes option' skills/release/SKILL.md
    """),
     ("""grep -qF 'A local landing reads the remote first too' docs/REFERENCE.md
    """, """grep -qzE 'A local landing reads the remote[[:space:]]+first too' docs/REFERENCE.md
    """),
     ("""grep -qF 'A release that pulled stops there, releasing nothing' docs/REFERENCE.md
    """, """grep -qzE 'A release that pulled stops there,[[:space:]]+releasing nothing' docs/REFERENCE.md
    """),
    ]
    for a, b in pairs:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t)
    EOF
    uv run --quiet --script scripts/sdlc.py accept 685 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], d['problems'], d['warnings'], [ (c['name'],c['passed']) for c in d['checks']])"
Exit: 0
Stages: 0 0
Output:
    True [] ["checks.md: ## close-skill-shows-the-pull: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>", "checks.md:

### Call 50

Command:
    grep -n "greps a phrase in a .md file" -B25 scripts/sdlc.py | grep -v "^\s*$" | head -50
Exit: 0
Stages: 0 0 0
Output:
    2193-CHECK_OUTPUT_LINES = 40
    2194-# A check's own time limit, a line of its section outside any fence, over the repo's `[checks]
    2195-# timeout` and within the same range (529).
    2196-CHECK_LIMIT_RE = re.compile(r"^Timeout:\s*(.*?)\s*$")
    2197-CHECK_LIMIT_RULE = (
    2198-    f"`Timeout:` must be a whole number of seconds from {INT_MIN['timeout']} to "
    2199-    f"{INT_MAX['timeout']}"
    2200-)
    2201-# A check naming `merge-base` as a word compares against the merge base, which takes in the
    2202-# change below once a landing train stacks this one (511): warned, never refused.
    2203-MERGE_BASE_RE = re.compile(r"(?<![\w-])merge-base(?![\w-])")
    2204-MERGE_BASE_WARNING = (
    2205-    "names git merge-base, which takes in the changes below it once a landing train stacks the "
    2206-    'change, so it can fail as stacked: compare against "$SDLC_BASE", the commit the change\'s '
    2207-    "own work sits on"
    2208-)
    2209-# A check grepping a phrase in a doc line by line fails on a rewrap, or, negated, can't fail
    2210-# (605): warned, never refused.
    2211-PHRASE_GREP_WARNING = (
    2212:    "greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't "

### Call 51

Command:
    grep -n "PHRASE_GREP_WARNING" scripts/sdlc.py | head; n=$(grep -n "def _phrase_grep\|def _greps_a_phrase" scripts/sdlc.py | head -1 | cut -d: -f1); echo $n; sed -n "${n},$((n+30))p" scripts/sdlc.py
Exit: 0
Output:
            except ValueError:
                continue
            pipelines: list[list[list[str]]] = [[[]]]
            for token in tokens:
                if token in SHELL_SEPARATORS:
                    pipelines.append([[]])
                elif token =<redacted> "|":
                    pipelines[-1].append([])
                else:
                    pipelines[-1][-1].append(token)
            if any(_pipeline_greps_a_phrase(p) for p in pipelines):
                return True
        return False


    def _pipeline_greps_a_phrase(stages: list[list[str]]) -> bool:
        """`_greps_a_phrase()` for one pipeline, its stages in order: `fed` while the pipe carries a
        doc's lines as they are, until a `tr` joins them."""
        fed = False
        for stage in stages:

### Call 52

Command:
    sed -n 2253,2300p scripts/sdlc.py
Exit: 0
Output:
            word = args[i]
            if word == "<" and i + 1 < len(args):
                rest.append(args[i + 1])
                i += 2
                continue
            if word in {">", ">>", "2>"}:
                i += 2
                continue
            if not ended and word == "--":
                ended = True
            elif not ended and word.startswith("--regexp="):
                patterns.append(word.split("=", 1)[1])
            elif not ended and word in GREP_VALUE_OPTIONS:
                if word in {"-e", "--regexp"} and i + 1 < len(args):
                    patterns.append(args[i + 1])
                i += 1
            elif not ended and re.match(r"^-[A-Za-z]*e$", word) and len(word) > 2:
                patterns.append(args[i + 1] if i + 1 < len(args) else "")
                i += 1
            elif not ended and word.startswith("-") and word != "-":

### Call 53

Command:
    sed -n 2300,2330p scripts/sdlc.py
Exit: 0
Output:
    def acceptance(folder: Path) -> dict:
        """A change's acceptance checks, in file order, what's wrong with its checks.md, and the
        `warnings`, one for each check naming `merge-base` (`MERGE_BASE_RE`) or grepping a phrase in a
        doc line by line (`_greps_a_phrase()`), both said in one line, which never refuse.
        A check whose section sets its own limit holds it as `timeout`; `_limited()` fills in the
        rest. Never raises: an unreadable or malformed file is a problem, and a section with one is
        left out."""
        path = folder / CHECKS
        out: dict = {"path": CHECKS, "exists": path.is_file(), "checks": [], "problems": [],
                     "warnings": []}  # fmt: skip
        if not out["exists"]:
            return out
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as e:
            out["problems"].append(f"{CHECKS} can't be read: {e}")
            return out
        if is_unfilled(path):
            out["problems"].append(f"{CHECKS} is still the template: fill it or delete it")

### Call 54

Command:
    python3 - <<'EOF'
    import re
    from pathlib import Path
    p = Path(".sdlc/work/685-local-landing-reads-the-remote-first/checks.md"); t = p.read_text()
    def fix(m):
        pat = m.group(1).replace(" ", "[[:space:]]+")
        pat = re.sub(r"(\[\[:space:\]\]\+)+", "[[:space:]]+", pat)
        return f"grep -qzE '{pat}' "
    t = re.sub(r"grep -qzE '([^']*)' ", fix, t)
    p.write_text(t)
    EOF
    grep -n "^grep" .sdlc/work/685-local-landing-reads-the-remote-first/checks.md | head -3; uv run --quiet --script scripts/sdlc.py accept 685 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], d['problems'], d['warnings'], [ (c['name'],c['passed']) for c in d['checks']])"
Exit: 0
Stages: 0 0
Output:
    19:grep -qzE 'When[[:space:]]+the[[:space:]]+JSON[[:space:]]+has[[:space:]]+`pull`,[[:space:]]+show[[:space:]]+what[[:space:]]+the[[:space:]]+landing[[:space:]]+found' skills/close/SKILL.md
    20:grep -qzE 'put[[:space:]]+`bring[[:space:]]+<git.base>[[:space:]]+up[[:space:]]+to[[:space:]]+<remote>.s[[:space:]]+first,[[:space:]]+then`' skills/close/SKILL.md
    21:grep -qzE 'before[[:space:]]+`fast-forward`,[[:space:]]+`<remote>`[[:space:]]+being[[:space:]]+`pull.remote`' skills/close/SKILL.md
    True [] [] [('close-skill-shows-the-pull', True), ('release-skill-shows-the-pull', True), ('docs-name-the-landing-pull', True)]

### Call 55

Command:
    uv run --group dev pytest -q tests/test_base_pull.py::test_a_landing_with_no_remote_reads_nothing 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>.../repo', 'archive': {'target': 'none', 'location': None, 'kept_because': 'archive.target is
    E           assert (0 == 0 and 'pull' not in {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>.../repo', 'archive': {'target': 'none', 'location': None, 'kept_because': 'a
    1 failed in 0.51s

### Call 56

Command:
    uv run --group dev pytest -q tests/test_base_pull.py::test_a_landing_with_no_remote_reads_nothing "tests/test_base_pull.py::test_a_landing_reports_the_pull_in_one_shape[check-ahead]" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: {'remote': 'origin', 'branch': 'main', 'state': 'ahead', 'tip': '5b7444dfa08ea467ceda0bc0651e6f40618cb94f', ...}
    E           assert ('ahead' is None) is ('ahead' in ('current', 'ahead', 'behind', 'pulled'))
    1 failed, 1 passed in 5.92s

### Call 57

Command:
    uv run --group dev pytest -q "tests/test_base_pull.py::test_a_landing_reports_the_pull_in_one_shape[check-ahead]" tests/test_base_pull.py::test_a_close_on_a_base_ahead_of_the_remote_lands 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: {'remote': 'origin', 'branch': 'main', 'state': 'diverged', 'tip': 'ab56b545e390f71f4e641be561676add4808957e', ...}
    E           assert ({'branch', 'c...', 'tip', ...} == {'branch', 'c...', 'tip', ...}
    E
    E             Use -v to get more diff and 'diverged' == 'ahead'
    E
    E             - ahead

### Call 58

Command:
    uv run --group dev pytest -q tests/test_base_pull.py::test_a_close_on_a_base_ahead_of_the_remote_lands 2>&1 | grep -E "^E   |passed|failed" | tail -2
Exit: 0
Stages: 1 0 0
Output:
    E       assert (1 == 0)
    1 failed in 0.43s

### Call 59

Command:
    uv run --group dev pytest -q tests/test_base_pull.py::test_a_close_on_a_base_ahead_of_the_remote_lands tests/test_base_pull.py::test_a_close_behind_the_remote_pulls_then_refuses_as_behind tests/test_land.py::test_a_train_follows_a_move_its_close_pulled_in 2>&1 | grep -E "^E   |passed|failed|^FAILED" | tail -8
Exit: 0
Stages: 1 0 0
Output:
    E       assert (0, None, None) == (0, 'moved', 1)
    E
    E         At index 1 diff: None != 'moved'
    E         Use -v to get more diff
    FAILED tests/test_base_pull.py::test_a_close_on_a_base_ahead_of_the_remote_lands
    FAILED tests/test_base_pull.py::test_a_close_behind_the_remote_pulls_then_refuses_as_behind
    FAILED tests/test_land.py::test_a_train_follows_a_move_its_close_pulled_in - ...
    3 failed in 2.24s

### Call 60

Command:
    uv run --group dev pytest -q tests/test_base_pull.py -k "rerun_or_a_drop" 2>&1 | grep -E "^E   |passed|failed|^FAILED" | tail -6
Exit: 0
Stages: 1 0 0
Output:
    E       assert (1 == 0)
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>.../repo', 'archive': {'target': 'none', 'location': None, 'kept_because': 'archive.target is none
    E       assert (0 == 0 and 'pull' not in {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>.../repo', 'archive': {'target': 'none', 'location': None, 'kept_because': 'archi
    FAILED tests/test_base_pull.py::test_a_rerun_or_a_drop_never_reads_the_remote[rerun]
    FAILED tests/test_base_pull.py::test_a_rerun_or_a_drop_never_reads_the_remote[drop]
    2 failed, 73 deselected in 1.34s

### Call 61

Command:
    uv run --group dev pytest -q tests/test_base_pull.py -k "rerun_or_a_drop or diverged_base_is_refused_before or pull_left_behind" 2>&1 | grep -E "^E   |passed|failed|^FAILED" | tail -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>.../repo', 'archive': {'target': 'none', 'location': None, 'kept_because': 'archive.target is none
    E       assert (0 == 1)
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>.../repo', 'archive': {'target': 'none', 'location': None, 'kept_because': 'archive.target is none
    E       assert (0 == 1)
    FAILED tests/test_base_pull.py::test_a_close_on_a_diverged_base_is_refused_before_its_merge
    FAILED tests/test_base_pull.py::test_a_base_the_pull_left_behind_refuses_the_close[file]
    FAILED tests/test_base_pull.py::test_a_base_the_pull_left_behind_refuses_the_close[running code]
    3 failed, 2 passed, 70 deselected in 3.37s

### Call 62

Command:
    uv run --group dev pytest -q tests/test_base_pull.py -k "diverged_base_is_refused_before or pull_left_behind or unreadable_remote_refuses" 2>&1 | grep -E "passed|failed|^FAILED" | tail -8
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_base_pull.py::test_an_unreadable_remote_refuses_only_a_landing_that_pushes[close-pushing]
    FAILED tests/test_base_pull.py::test_an_unreadable_remote_refuses_only_a_landing_that_pushes[close-not pushing]
    FAILED tests/test_base_pull.py::test_an_unreadable_remote_refuses_only_a_landing_that_pushes[release-pushing]
    FAILED tests/test_base_pull.py::test_an_unreadable_remote_refuses_only_a_landing_that_pushes[release-not pushing]
    4 failed, 3 passed, 68 deselected in 3.33s

### Call 63

Command:
    uv run --group dev pytest -q tests/test_base_pull.py -k "unreadable_remote_refuses or remote_without_the_base or release_behind_the_remote" 2>&1 | grep -E "^E   |passed|failed|^FAILED" | tail -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>... has no main yet: a push makes it. close pushes main there, so it lands once it can be read. No
    E       assert (1 == 0)
    E       AssertionError: {'version': '0.4.2', 'next': '0.4.3', 'tag': 'v0.4.3', 'files': ['pkg.json'], ...}
    E       assert (0 == 1)
    FAILED tests/test_base_pull.py::test_a_remote_without_the_base_branch_lands_as_today
    FAILED tests/test_base_pull.py::test_a_release_behind_the_remote_pulls_and_releases_nothing
    2 failed, 4 passed, 69 deselected in 2.40s

### Call 64

Command:
    uv run --group dev pytest -q tests/test_base_pull.py -k "remote_without_the_base or release_behind_the_remote or check_reads_the_remote" 2>&1 | grep -E "passed|failed|^FAILED" | tail -14
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[behind-close]
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[behind-release]
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[behind held-close]
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[behind held-release]
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[diverged-close]
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[diverged-release]
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[left-close]
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[left-release]
    8 failed, 10 passed, 57 deselected in 7.44s

### Call 65

Command:
    uv run --group dev pytest -q tests/test_base_pull.py -k "check_reads_the_remote" 2>&1 | grep -E "passed|failed|^FAILED" | tail -8
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[behind-close]
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[behind held-close]
    FAILED tests/test_base_pull.py::test_a_check_reads_the_remote_and_writes_nothing[left-close]
    3 failed, 13 passed, 59 deselected in 5.98s

### Call 66

Command:
    uv run --group dev pytest -q tests/test_base_pull.py -k "check_reads_the_remote or outside_the_main_lock" 2>&1 | grep -E "^E   |passed|failed|^FAILED" | tail -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [(True, 'ls-remote', 'origin', 'refs/heads/main'), (True, 'fetch', '-q', 'origin', '+refs/heads/main:refs/remotes/orig...s-remote', 'origin', 'refs/heads/main'), (False, 'fetch', '-q', 'origin', '+refs/heads/main:ref
    E       assert ([(True, 'ls-remote', 'origin', 'refs/heads/main'), (True, 'fetch', '-q', 'origin', '+refs/heads/main:refs/remotes/orig...s-remote', 'origin', 'refs/heads/main'), (False, 'fetch', '-q', 'origin', '+refs/heads/main:refs/remote
    FAILED tests/test_base_pull.py::test_a_landing_reads_the_remote_outside_the_main_lock
    1 failed, 17 passed, 57 deselected in 6.99s

### Call 67

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_the_landing_pull_never_forces tests/test_pull_request.py::test_a_local_close_stays_local tests/test_release_pull_request.py::test_a_local_release_is_as_it_was 2>&1 | grep -E "^E   |passed|failed|^FAILED" | tail -8
Exit: 0
Stages: 1 0 0
Output:
    E        +  where [('ls-remote', 'origin', 'HEAD'), ('ls-remote', 'origin', 'HEAD')] = <function _only_the_base_read at 0x10bc20d60>([['rev-parse', '--path-format=absolute', '--git-common-dir'], ['rev-parse', '--verify', '-q', 'refs/heads/m
    E        +    where <function _only_the_base_read at 0x10bc20d60> = pr._only_the_base_read
    FAILED tests/test_modules.py::test_the_landing_pull_never_forces - assert not...
    FAILED tests/test_pull_request.py::test_a_local_close_stays_local[] - Asserti...
    FAILED tests/test_pull_request.py::test_a_local_close_stays_local[[git]\nland = "local"\n]
    FAILED tests/test_release_pull_request.py::test_a_local_release_is_as_it_was[None]
    FAILED tests/test_release_pull_request.py::test_a_local_release_is_as_it_was[local]
    5 failed in 2.54s

### Call 68

Command:
    git diff --stat && git diff scripts/ | grep -nE "and False|HEAD\", timeout|\"reset\"|not in c.cfg|not in cfg\[|_main_lock\(main\):$" ; uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests && timeout 600 uv run --group dev pytest -q tests/test_base_pull.py tests/test_modules.py::test_the_landing_pull_never_forces tests/test_modules.py::test_pull_base_never_forces tests/test_pull_request.py::test_a_local_close_stays_local tests/test_release_pull_request.py::test_a_local_release_is_as_it_was tests/test_push.py::test_a_refused_push_never_fails_the_close tests/test_land.py::test_a_train_follows_a_move_its_close_pulled_in 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
     AGENTS.md                          |   6 +-
     docs/REFERENCE.md                  |  13 ++
     scripts/closing.py                 | 127 ++++++++++++-
     scripts/sdlc.py                    |  38 +++-
     skills/close/SKILL.md              |  10 +-
     skills/release/SKILL.md            |  13 +-
     tests/test_base_pull.py            | 378 +++++++++++++++++++++++++++++++++++++
     tests/test_land.py                 |  32 ++++
     tests/test_modules.py              |  14 +-
     tests/test_pull_request.py         |  33 +++-
     tests/test_push.py                 |  13 +-
     tests/test_release_pull_request.py |  10 +-
     12 files changed, 666 insertions(+), 21 deletions(-)
    All checks passed!
    239 files already formatted
    ...........                                                              [100%]
    83 passed in 38.51s

### Call 69

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 685 2>&1 | tail -40
Exit: 0
Stages: 1 0
Output:
    685-local-landing-reads-the-remote-first: [commands] round_remote couldn't run (exit 75), so [commands] check runs here
    All checks passed!
    532 files already formatted
    F.......                                                                 [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [138] == []
    E
    E         Left contains one more item: 138
    E         Use -v to get more diff

    tests/test_feature_map.py:368: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [1...
    1 failed, 7 passed, 745 deselected in 1.37s

### Call 70

Command:
    uv run --group dev pytest -q --static tests/test_feature_map.py 2>&1 | tail -2; uv run --quiet --script scripts/sdlc.py accept 685 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], d['warnings'])"
Exit: 0
Stages: 0 0
Output:
    no tests ran in 0.03s
    True []

### Call 71

Command:
    uv run --group dev pytest -q tests/test_feature_map.py::test_agents_md_fits_100_columns 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed in 0.80s

### Call 72

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 685 2>&1 | tail -40
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 9.159 tests/test_release_lifecycle.py
    remote-gate-time 4.832 tests/test_release_units.py
    remote-gate-time 24.097 tests/test_remote_gate.py
    remote-gate-time 0.142 tests/test_run_records.py
    remote-gate-time 21.895 tests/test_sdlc.py
    remote-gate-time 3.096 tests/test_ship_rounds.py
    remote-gate-time 0.472 tests/test_spawn_git.py
    remote-gate-time 5.339 tests/test_suite_shape.py
    remote-gate-time 2.707 tests/test_tune.py
    remote-gate-time 3.973 tests/test_unrun.py
    remote-gate-time 20.248 tests/test_windows.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[closing] - AssertionError: sdlc.py calls these in closing.py; they should stay: ['landing_pull']
    FAILED tests/test_archive.py::test_close_output_is_unchanged[shipped] - assert [{'code': 0, ...onfig.toml']}] == [{'code': 0, ...onfig.toml']}]
    FAILED tests/test_archive.py::test_close_output_is_unchanged[check] - assert [{'code': 0, ...onfig.toml']}] == [{'code': 0, ...onfig.toml']}]
    FAILED tests/test_archive.py::test_close_output_is_unchanged[rerun] - assert [{'code': 1, ...onfig.toml']}] == [{'code': 1, ...onfig.toml']}]
    FAILED tests/test_archive.py::test_close_output_is_unchanged[pushed] - assert [{'code': 0, ...lc/last-id']}] == [{'code': 0, ...lc/last-id']}]
    Remote gate red (red at gate (4): pytest): run 52662972331
    685-local-landing-reads-the-remote-first: the remote gate warns: the gate mirror's Actions budget runs out in about 1.9 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $1 would carry it there

### Call 73

Command:
    grep -n "def test_the_line_between_script_and_module_holds" -B40 -A30 tests/test_modules.py | grep -n "pull_base\|STAY\|stay\|ENTRIES\|def \|=" | head -40
Exit: 0
Stages: 0 0 0
Output:
    18:1365-    readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
    19:1366-    mechanism = readme.split("\n## Mechanism\n", 1)[1].split("\n## ", 1)[0]
    20:1367-    flat = " ".join(mechanism.split())
    21:1368-    modules = sorted((ROOT / "plugins" / "factory" / "scripts").glob("*.py"))
    29:1376-def test_run_state_defines_no_constant() -> None:
    30:1377-    """171 R4: every constant, regex and path the run's reading uses stays in `factory.py`, or, a
    32:1379-    assigned = [
    37:1384-    assert assigned == ["factory = None"], assigned
    41:1388:def test_the_line_between_script_and_module_holds(
    45:1392-    reaches in the module that isn't named should have stayed; one in the script that only the
    47:1394-    script_tree, module_tree = _tree(script), _tree(module)
    48:1395-    module_functions = set(_functions(module_tree))
    49:1396-    stayed = sorted((_reach(script, modvar) & module_functions) - names)
    50:1397-    assert not stayed, f"{script.name} calls these in {module.name}; they should stay: {stayed}"
    51:1398-    called_by_module = _reach(module, binding)
    52:1399-    called_beside = set().union(*(_reach(p, binding) for p in siblings))
    53:1400-    should_move = []
    63:1410-def test_the_modules_are_loaded_by_path(
    68:1415-    imported, path_reads, loaded = _loading(Path(script).resolve())
    71:1418-    loads = [names for names in loaded if module.name in names]

### Call 74

Command:
    sed -n 1386,1396p tests/test_modules.py; grep -n "\"pull_base\"" tests/test_modules.py | head
Exit: 0
Stages: 0 0
Output:
    @pytest.mark.parametrize("script, module, modvar, binding, names, siblings", PAIRS)
    def test_the_line_between_script_and_module_holds(
        script: Path, module: Path, modvar: str, binding: str, names: set[str], siblings: list[Path]
    ) -> None:
        """R3: a function moves when it is a named entry or only moved code calls it. One the script
        reaches in the module that isn't named should have stayed; one in the script that only the
        module calls should have moved."""
        script_tree, module_tree = _tree(script), _tree(module)
        module_functions = set(_functions(module_tree))
        stayed = sorted((_reach(script, modvar) & module_functions) - names)
    110:    "pull_base",
    3616:    reached = _reached_from(CLOSING_PY, "pull_base")
    3617:    assert {"pull_base", "_fetch_base", "_ff_base", "_ask_remote"} <= set(reached), reached
    3624:    assert {"landing_pull", "pull_base", "_ask_remote", "_held_here"} <= set(reached), reached

### Call 75

Command:
    sed -n 70,120p tests/test_modules.py
Exit: 0
Output:
        # 589: a register move's question, in a record's words.
        "_record_clause",
        "_drops_apart",
        "drop_clause",
        # 535: what `checkout` asks of close: the remote, and the record of a proposal made elsewhere.
        "_ask_remote",
        "proposed_entry",
        "adopt_proposal",
        # 681: the pull of the base from the remote's, which `new`, `base` and `resolve` make first.
        "pull_base",
    }

    # 312 R1: the update check. The readers of the plugin's installs, which `retro.py` and
    # `upstream.py` read too, stay in `sdlc.py` (`SHARED_UPDATE_NAMES`).
    UPDATES_NAMES = {
        "cmd_update", "hook_line", "update_nudge", "update_line", "check_update", "read_update_cache",
        "_update_cache_path", "installed_check", "update_report", "latest_release", "_stale",
        "UPDATE_CACHE", "UPDATE_EVERY", "RELEASE_TAG_RE", "IN_PLACE_WHY",
    }  # fmt: skip
    SHARED_UPDATE_NAMES = {

### Call 76

Command:
    grep -n "def test_close_output_is_unchanged" -B5 -A60 tests/test_archive.py | head -110
Exit: 0
Stages: 0 0
Output:
    3460-    tree = sdlc.checkout_of(folder)
    3461-    _git(tree, "add", "-A")
    3462-    _git(tree, "commit", "-q", "-m", f"ship {folder.name}")
    3463-    return folder.name
    3464-
    3465-
    3466-def test_close_writes_the_spec_line(tmp_path, gh, capsys, monkeypatch) -> None:
    3467-    """240 R5: a Tier 2 change's `Close` carries `Sdlc-Spec` after `Sdlc-Runtime`, measured
    3468-    from history alone; a Tier 1's and a dropped change's carry none."""
    3469-    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    3470-    root = _repo(tmp_path)
    3471-    drifted = SPEC.replace("R2. Two holds.", "R2. Two holds, and more.")
    3472-    files = {
    3473-        **FACTORY_FILES,
    3474-        "runs/spec-draft.md": drifted,
    3475-        "runs/costs.jsonl": '{"session": "s", "role": "spec-writer", "model": "model-s"}\n',
    3476-    }
    3477-    name = _tier2_shipped(root, files)
    3478-    code, out = _close(root, capsys, "001")
    3479-    assert code == 0 and not _on_main(root, name), out

### Call 77

Command:
    sed -n 3360,3416p tests/test_archive.py; grep -n "^CLOSE_OUTPUT" tests/test_archive.py; timeout 300 uv run --group dev pytest -q "tests/test_archive.py::test_close_output_is_unchanged[shipped]" -vv 2>&1 | grep -E "^E  " | head -30
Exit: 0
Stages: 1 0 0
Output:
        _pin_clock(monkeypatch)
        root = _pushed_repo(tmp_path) if scenario == "pushed" else _repo(tmp_path)
        if scenario == "dropped":
            _dropped(root)
        else:
            _shipped(root, extra=BIG if scenario == "rerun" else None)
        runs = []
        if scenario == "rerun":
            monkeypatch.setenv("FAKE_GH_FAIL_FLAG", "--add-label")
            runs.append(_pinned(root, tmp_path, *_close(root, capsys, "001")))
            monkeypatch.delenv("FAKE_GH_FAIL_FLAG")
        runs.append(_pinned(root, tmp_path, *_close(root, capsys, "001", check=scenario == "check")))
        return runs

    3334:CLOSE_OUTPUT = ROOT / "tests" / "fixtures" / "close-output.json"
    E       assert [{'code': 0, ...onfig.toml']}] == [{'code': 0, ...onfig.toml']}]
    E
    E         At index 0 diff: {'code': 0, 'report': ['{', '  "change": "001-thing",', '  "main_checkout": "<tmp>/repo",', '  "archive": {', '    "target": "github",', '    "location": "https://github.com/o/r/issues/1",', '    "closes": "Closes
    E
    E         ...Full output truncated (95 lines hidden), use '-vv' to show

### Call 78

Command:
    grep -n "CLOSE_OUTPUT\|close-output" -r tests/*.py | head; timeout 300 uv run --group dev pytest -q "tests/test_archive.py::test_close_output_is_unchanged[shipped]" -vv 2>&1 | grep -A12 '"pull": {' | head -14; grep -n "def _repo" -A25 tests/test_archive.py | grep -n "remote\|origin" | head
Exit: 0
Stages: 0 0 0
Output:
    tests/test_archive.py:3334:CLOSE_OUTPUT = ROOT / "tests" / "fixtures" / "close-output.json"
    tests/test_archive.py:3425:    assert runs == json.loads(CLOSE_OUTPUT.read_text(encoding="utf-8"))[scenario]
    tests/test_indicators.py:541:    goldens = ["tests/fixtures/close-output.json", "tests/prompts/land-review.txt"]
    E         At index 0 diff: {'code': 0, 'report': ['{', '  "change": "001-thing",', '  "main_checkout": "<tmp>/repo",', '  "archive": {', '    "target": "github",', '    "location": "https://github.com/o/r/issues/1",', '    "closes": "Closes
    E
    E         ...Full output truncated (95 lines hidden), use '-vv' to show

    tests/test_archive.py:3425: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_archive.py::test_close_output_is_unchanged[shipped] - asser...
    ============================== 1 failed in 0.89s ===============================
    5:62-    # `origin` is a real GitHub URL, so close's push, on by default with GitHub, is turned off:
    15:72-        _git(root, "remote", "add", "origin", "https://github.com/o/r.git")

### Call 79

Command:
    cat > tests/regen_close_output_tmp.py <<'EOF'
    import json

    import pytest
    from test_archive import CLOSE_OUTPUT, _close_scenario

    GOT = {}


    @pytest.mark.parametrize("scenario", ["shipped", "dropped", "check", "rerun", "pushed"])
    def test_regen(tmp_path, gh, capsys, monkeypatch, east, scenario) -> None:
        runs = _close_scenario(scenario, tmp_path, capsys, monkeypatch)
        out = CLOSE_OUTPUT.with_name(f"close-output-{scenario}.tmp.json")
        out.write_text(json.dumps(runs), encoding="utf-8")
    EOF
    timeout 300 uv run --group dev pytest -q -p no:cacheprovider tests/regen_close_output_tmp.py 2>&1 | tail -2; python3 - <<'EOF'
    import json
    from pathlib import Path
    d = Path("tests/fixtures")
    old = json.loads((d / "close-output.json").read_text(encoding="utf-8"))
    new = dict(old)
    for s in ["shipped", "dropped", "check", "rerun", "pushed"]:
        p = d / f"close-output-{s}.tmp.json"
        new[s] = json.loads(p.read_text(encoding="utf-8"))
        p.unlink()
        # show only how each scenario's report lines changed
        import difflib
        for i, (a, b) in enumerate(zip(old[s], new[s])):
            if a != b:
                for k in a:
                    if a[k] != b[k]:
                        print(s, i, k, list(difflib.unified_diff(a[k], b[k], lineterm="", n=0))[2:] if isinstance(a[k], list) else (a[k], b[k]))
    raw = (d / "close-output.json").read_text(encoding="utf-8")
    print("indent guess:", raw[:40].replace("\n", "\\n"))
    Path("/tmp/685-close-output.json").write_text(json.dumps(new), encoding="utf-8")
    EOF
    rm tests/regen_close_output_tmp.py; git status --short tests/
Exit: 0
Output:
    ERROR tests/regen_close_output_tmp.py::test_regen[pushed]
    5 errors in 0.08s
    Traceback (most recent call last):
      File "<stdin>", line 8, in <module>
      File "<home>/.local/share/mise/installs/python/3.14.7/lib/python3.14/pathlib/__init__.py", line 787, in read_text
        with self.open(mode='r', encoding=encoding, errors=errors, newline=newline) as f:
             ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "<home>/.local/share/mise/installs/python/3.14.7/lib/python3.14/pathlib/__init__.py", line 771, in open
        return io.open(self, mode, buffering, encoding, errors, newline)
               ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    FileNotFoundError: [Errno 2] No such file or directory: 'tests/fixtures/close-output-shipped.tmp.json'
     M tests/test_base_pull.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_pull_request.py
     M tests/test_push.py
     M tests/test_release_pull_request.py

### Call 80

Command:
    grep -n "^def east\|^def gh\|def east(\|def gh(" tests/conftest.py tests/test_archive.py
Exit: 0
Output:
    tests/conftest.py:465:def gh(tmp_path: Path, monkeypatch, request):
    tests/test_archive.py:3202:def east():

### Call 81

Command:
    cat > tests/regen_close_output_tmp.py <<'EOF'
    import json

    import pytest
    from test_archive import CLOSE_OUTPUT, _close_scenario, east  # noqa: F401


    @pytest.mark.parametrize("scenario", ["shipped", "dropped", "check", "rerun", "pushed"])
    def test_regen(tmp_path, gh, capsys, monkeypatch, east, scenario) -> None:  # noqa: F811
        runs = _close_scenario(scenario, tmp_path, capsys, monkeypatch)
        out = CLOSE_OUTPUT.with_name(f"close-output-{scenario}.tmp.json")
        out.write_text(json.dumps(runs), encoding="utf-8")
    EOF
    timeout 300 uv run --group dev pytest -q -p no:cacheprovider tests/regen_close_output_tmp.py 2>&1 | tail -2; rm tests/regen_close_output_tmp.py; python3 - <<'EOF'
    import json, difflib
    from pathlib import Path
    d = Path("tests/fixtures")
    old = json.loads((d / "close-output.json").read_text(encoding="utf-8"))
    new = dict(old)
    for s in ["shipped", "dropped", "check", "rerun", "pushed"]:
        p = d / f"close-output-{s}.tmp.json"
        new[s] = json.loads(p.read_text(encoding="utf-8"))
        p.unlink()
        for i, (a, b) in enumerate(zip(old[s], new[s])):
            for k in a:
                if a[k] != b[k]:
                    print(s, i, k, list(difflib.unified_diff(a[k], b[k], lineterm="", n=0))[2:] if isinstance(a[k], list) else (a[k], b[k]))
        if len(old[s]) != len(new[s]): print(s, "run count changed")
    Path("/tmp/685-close-output.json").write_text(json.dumps(new), encoding="utf-8")
    EOF
    git status --short tests/
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed in 3.09s
    shipped 0 report ['@@ -22,0 +23,9 @@', '+  "pull": {', '+    "remote": "origin",', '+    "branch": "main",', '+    "state": "unreadable",', '+    "tip": null,', '+    "commits": null,', '+    "why": "couldn\'t read origin: fatal: transport
    check 0 report ['@@ -21,0 +22,9 @@', '+  "pull": {', '+    "remote": "origin",', '+    "branch": "main",', '+    "state": "unreadable",', '+    "tip": null,', '+    "commits": null,', '+    "why": "couldn\'t read origin: fatal: transport \'
    rerun 0 report ['@@ -24,0 +25,9 @@', '+  "pull": {', '+    "remote": "origin",', '+    "branch": "main",', '+    "state": "unreadable",', '+    "tip": null,', '+    "commits": null,', '+    "why": "couldn\'t read origin: fatal: transport \'
    pushed 0 report ['@@ -22,0 +23,9 @@', '+  "pull": {', '+    "remote": "origin",', '+    "branch": "main",', '+    "state": "current",', '+    "tip": "<sha>",', '+    "commits": 0,', '+    "why": null,', '+    "command": null', '+  },']
     M tests/test_base_pull.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_pull_request.py
     M tests/test_push.py
     M tests/test_release_pull_request.py

### Call 82

Command:
    python3 - <<'EOF'
    import json
    from pathlib import Path
    p = Path("tests/fixtures/close-output.json")
    raw = p.read_text(encoding="utf-8")
    old = json.loads(raw)
    fmt = None
    for indent in (1, 2, 4, None):
        for ascii_ in (True, False):
            for nl in ("\n", ""):
                if json.dumps(old, indent=indent, ensure_ascii=ascii_) + nl == raw:
                    fmt = (indent, ascii_, nl)
    print("format:", fmt)
    assert fmt
    new = json.loads(Path("/tmp/685-close-output.json").read_text(encoding="utf-8"))
    assert list(new) == list(old)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(new, indent=fmt[0], ensure_ascii=fmt[1]) + fmt[2])
    EOF
    rm /tmp/685-close-output.json; git diff --stat tests/fixtures/; timeout 300 uv run --group dev pytest -q tests/test_archive.py -k close_output_is_unchanged "tests/test_modules.py::test_the_line_between_script_and_module_holds" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    format: (2, False, '\n')
     tests/fixtures/close-output.json | 36 ++++++++++++++++++++++++++++++++++++
     1 file changed, 36 insertions(+)
    .....                                                                    [100%]
    5 passed, 229 deselected in 3.15s

### Call 83

Command:
    timeout 300 uv run --group dev pytest -q tests/test_modules.py::test_the_line_between_script_and_module_holds 2>&1 | tail -1; sed -n 530,550p tests/test_indicators.py
Exit: 0
Output:
        rows = _drifted(lookback, present, texts=texts)
        assert [(r["file"], r["code"], r["later"]) for r in rows] == [
            ("tests/test_drafts.py", ["src/drafts.py"], 3)
        ]
        assert _drifted(lookback, present, texts={}) == [], "a test with no text loads nothing"


    def test_a_golden_never_drifts() -> None:
        """200: a fixture or a prompt an exact test compares against loads nothing, whatever it names,
        and is never read."""
        goldens = ["tests/fixtures/close-output.json", "tests/prompts/land-review.txt"]
        lookback = [("001-a", _change(*goldens, "src/drafts.py"))]
        lookback += [(f"00{n}-x", _change("src/drafts.py")) for n in range(2, 6)]
        asked: list[str] = []

        def read(path: str) -> str:
            asked.append(path)
            return "drafts.py\nimport drafts\n"

        rows = indicators.drifted_tests(

### Call 84

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 685 2>&1 | grep -vE "^remote-gate-time" | tail -25
Exit: 0
Stages: 0 0 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/685-local-landing-reads-the-remote-first/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it r

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    685-local-landing-reads-the-remote-first: the remote gate warns: the gate mirror's Actions budget runs out in about 1.9 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $1 would carry it there

### Call 85

Command:
    ls .sdlc/work/685-local-landing-reads-the-remote-first/ .sdlc/work/685-local-landing-reads-the-remote-first/build 2>/dev/null; git status --short
Exit: 0
Output:
    .sdlc/work/685-local-landing-reads-the-remote-first/:
    checks.md
    intent.md
    plan.md
    runs
    spec.md
     M AGENTS.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/sdlc.py
     M skills/close/SKILL.md
     M skills/release/SKILL.md
     M tests/fixtures/close-output.json
     M tests/test_base_pull.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_pull_request.py
     M tests/test_push.py
     M tests/test_release_pull_request.py
    ?? .sdlc/work/685-local-landing-reads-the-remote-first/

### Call 86

Command:
    git grep -n -E "pull_base|landing_pull|local close fetches|fetches nothing|reads nothing of the remote|before .base. and .resolve" -- README.md docs/ AGENTS.md plugins/factory/README.md | head -20
Exit: 0
Stages: 0 0
Output:
    AGENTS.md:137:(`closing.pull_base()`), which close and release also make after their yes, inside its approval
    AGENTS.md:138:rather than as exceptions (`closing.landing_pull()`, 685); ship's `findings.md`, which decides

### Call 87

Command:
    grep -n '    if state == "diverged":' scripts/sdlc.py
Exit: 0
Output:
    10959:    if state == "diverged":

### Call 88

Command:
    uv run --group dev pytest -q tests/test_base_pull.py::test_a_close_on_a_branch_holding_the_remote_tip_lands tests/test_base_pull.py::test_a_release_on_a_diverged_base_is_refused 2>&1 | grep -E "^E   |passed|failed|^FAILED" | tail -6
Exit: 0
Stages: 1 0 0
Output:
    E       assert (1 == 0)
    E           AssertionError: {'version': '0.4.2', 'next': '0.4.3', 'tag': 'v0.4.3', 'files': ['pkg.json'], ...}
    E           assert (0 == 1)
    FAILED tests/test_base_pull.py::test_a_close_on_a_branch_holding_the_remote_tip_lands
    FAILED tests/test_base_pull.py::test_a_release_on_a_diverged_base_is_refused
    2 failed in 1.17s

### Call 89

Command:
    git diff scripts/ | grep -nE "and False|state=\"left\", tip=pulled" ; uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests && uv run --group dev pytest -q tests/test_base_pull.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    239 files already formatted
    75 passed in 33.30s

