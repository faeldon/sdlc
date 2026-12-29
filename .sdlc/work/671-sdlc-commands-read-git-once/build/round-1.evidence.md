# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4f554496-2cb3-49bb-a252-770513052458
Task: build

### Call 1

Command:
    ls .sdlc/work/671-sdlc-commands-read-git-once/ && cat .sdlc/work/671-sdlc-commands-read-git-once/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      diff twice and `git status` four times.
    - **Where am I.** `main()` evaluates `repo_root()` twice, and the commands ask
      `--show-toplevel` again.
    - **The base branch's config.** `_config_at` runs `rev-parse --verify` before every `show`
      (11,783 probes for 11,766 shows), though a show that succeeds proves the ref; `_host_cases`
      resolves a commit and has it verified again.
    - **The worktree list and the ignore rules.** `worktrees` and `_checkouts` parse the same listing
      separately (20,511 listings), and `work_ignored` and `folder_ignores` ask `check-ignore` back to
      back, twice over in status and each board reading.
    - **The base branch's files.** `factory.toml` and `config.toml` are shown from git by several
      functions in one read-only command, beside the cached `base_config()`.

    The review's skeptics put the repeats at about 32,000 processes a test run on their low-risk list
    and up to 43,000 with the pieces not yet established: estimates, overlapping. Every command a
    person runs pays a few of them too.

    ## Outcome

    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/671-sdlc-commands-read-git-once/intent.md | sed -n 40,200p; echo ======; cat .sdlc/work/671-sdlc-commands-read-git-once/spec.md; echo =====; cat .sdlc/work/671-sdlc-commands-read-git-once/plan.md; ls -R .sdlc/work/671-sdlc-commands-read-git-once/build .sdlc/work/671-sdlc-commands-read-git-once/runs; git status --short; git log --oneline -3
Exit: 0
Output:
    ## Adds or removes

    It removes repeated reads. It adds no rule, check, refusal or cache: a helper takes the value its
    caller holds in place of asking git. One piece, re-keying the detected base name by common dir,
    touches an existing cache and is taken only if a measurement shows it saves anything.

    ## Affected

    - **Area:** the core script's read paths: preflight, ship, status, the board's reading, `main()`.
    - **Files & components:** `scripts/sdlc.py`, `scripts/board.py`, and the tests that stand in for
      the functions whose callers change (`tests/test_findings.py`, `tests/test_next_up.py`,
      `tests/test_folder_ignores.py`, `tests/test_board.py`, `tests/test_preflight.py`,
      `tests/test_risk.py`, `tests/test_git_reads.py`).
    - **Downstream:** every host: these commands run in every repo that uses the plugin. Behaviour
      must not change; only the number of git processes does.
    - **Contracts:** `_config_at` stays a fresh read (close reads cleanup and deploy config as it was
      before the merge); `next_id` counts under `_main_lock()`; a failed read is never kept;
    ...
    </persisted-output>

### Call 3

Command:
    wc -l scripts/sdlc.py scripts/board.py tests/test_git_reads.py && grep -n "^def _config_at\|^def _host_cases\|^def main\|^def repo_root\|^def changed_paths\|^def _status_entries\|^def _dirty_paths\|^def _own_untracked\|^def _stage_change\|^def work_ignored\|^def folder_ignores\|^def worktrees\|^def _checkouts\|^def rebasing_branches\|^def _change_trees\|^def change_dirs\|^def _used\|^def ready_to_close\|^def held_by_rebase\|^def analyze\|^def remote_changes\|^def next_id\|^def _highest\|^def _worktree_highest\|^def _park_deadline_at\|^def _machine_at\|^def machine_use\|^def last_touched\|^def cli_status\|^def cmd_preflight\|^def cmd_ship\|^def _nits_report\|^def _risk_report\|^def _diff_rows\|^def _context_report\|^def _passes_report\|^def _cases_report\|^def next_up\|^def seed_context\|^def cmd_config\|^def cmd_new\|^def cmd_readiness\|^def _one_change\|^def _open_claims\|^def _nit_claims\|^def _on_board\|^def state\|^def register\|^def _entry\|^def _own_script\|^OWN_SCRIPT_CMDS\|^def claim" scripts/sdlc.py scripts/board.py
Exit: 0
Output:
    scripts/sdlc.py:9990:def state_path(home: Path, name: str) -> Path:
    scripts/sdlc.py:11736:def register_backend(root: Path) -> tuple[str, str | None]:
    scripts/sdlc.py:11742:def register_of(root: Path):
    scripts/sdlc.py:12843:def seed_context(home: Path) -> tuple[bool, bool, dict[str, list[str]]]:
    scripts/sdlc.py:12854:def next_up(home: Path, cfg: dict, holding: list[dict], today: date) -> dict:
    scripts/sdlc.py:14026:def _open_claims(home: Path) -> list[tuple[str, str]]:
    scripts/sdlc.py:14089:def _nit_claims(home: Path, ids: list[str]) -> dict[str, str]:
    scripts/sdlc.py:14691:def _passes_report(root: Path, path: Path, risk: dict | None) -> dict:
    scripts/sdlc.py:14814:def cmd_preflight(root: Path, ident: str) -> int:
    scripts/sdlc.py:15044:def cmd_ship_question(root: Path, ident: str, context: bool, nits: bool,
    scripts/sdlc.py:15123:def cmd_ship_preview(root: Path, ident: str, changed: list[str] | None = None) -> int:
    scripts/sdlc.py:15720:def cmd_readiness(root: Path) -> int:
    scripts/sdlc.py:17114:def changed_paths(root: Path, base: str) -> tuple[str, list[tuple[str, str, str | None]]] | None:
    scripts/sdlc.py:17168:def _context_report(root: Path, base: str | None) -> dict | None:
    scripts/sdlc.py:17734:def cli_status(root: Path, home: Path, args) -> int:
    scripts/sdlc.py:17943:def main() -> int:
    scripts/board.py:194:def state(root: Path) -> dict:
    scripts/board.py:322:def register(root: Path, home: Path, cfg: dict) -> dict:
    scripts/board.py:538:def _on_board(root: Path, rebasing: set[str] | None = None) -> list[Path]:
    scripts/board.py:565:def _entry(

### Call 4

Command:
    sed -n 1,200p tests/test_git_reads.py
Exit: 0
Output:
        stopped = _change(root, "003-cc", {"a.txt": "cc\n"})
        (root / "a.txt").write_text("main\n", encoding="utf-8", newline="\n")
        _git(root, "commit", "-q", "-am", "main edits a")
        rebase = subprocess.run(
            ["git", "-C", str(stopped), "rebase", "-q", "main"], capture_output=True, encoding="utf-8"
        )
        assert rebase.returncode != 0 and _git(stopped, "branch", "--show-current") == "", rebase
        calls = git_calls(monkeypatch)
        found = sdlc.change_dirs(root)
        want = [t / ".sdlc" / "work" / t.name for t in (*trees, stopped)]
        assert [p.resolve() for p in found] == [p.resolve() for p in want], found
        assert len(_counted(calls, "worktree", "list", "--porcelain")) == 1, calls
        probed = {Path(c[1]).resolve() for c in _counted(calls, "rev-parse", "--git-path")}
        assert probed == {stopped.resolve()}, f"probed for a rebase in {probed}"


    # ---------------------------------------------------------------- the memo's boundaries (R2, R3)

    # The functions that start a process and empty no memo, by design: the memo's own runners, git
    # reads and writes each classed by `_git_class()` (326), and the landing probe's throwaway-index

### Call 5

Command:
    grep -n "def git_calls" -A40 tests/factory_helpers.py
Exit: 0
Output:
    105-    """Run `_claude()`'s session through `subprocess.run` (629), with the arguments it was given
    106-    before the stop's poll, so a test standing in `subprocess.run` for `claude` still meets it;
    107-    a `TimeoutExpired` it raises reads as the session's timeout."""
    108-
    109-    def session(argv, cwd, share, told):
    110-        env = {**factory.child_env(share), **told}
    111-        try:
    112-            done = factory.subprocess.run(
    113-                argv, cwd=cwd, capture_output=True, encoding="utf-8", errors="replace",
    114-                stdin=subprocess.DEVNULL, timeout=factory.run_records.AGENT_TIMEOUT, env=env,
    115-            )  # fmt: skip
    116-        except subprocess.TimeoutExpired:
    117-            return None, "timeout"
    118-        return done, None
    119-
    120-    monkeypatch.setattr(factory, "_session", session)
    121-
    122-
    123-def _change(
    124-    tmp_path: Path,

### Call 6

Command:
    sed -n 770,830p scripts/sdlc.py && sed -n 6823,6870p scripts/sdlc.py && grep -n "^def _git\b\|^def _git(" -A25 scripts/sdlc.py | head -40
Exit: 0
Stages: 0 0
Output:
    1271-    memo = _GIT_MEMO if _main_thread() else None
    1272-    cls = _git_class(args) if _GIT_MEMO is not None else "pass"
    1273-    key = (str(root), args)
    1274-    if cls == "keep" and memo is not None and key in memo:
    1275-        return memo[key]
    1276-    if cls == "write" and _GIT_MEMO is not None:
    1277-        _GIT_MEMO.clear()
    1278-    try:
    1279-        out = subprocess.run(
    1280-            ["git", "-C", str(root), *args], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
    1281-            encoding="utf-8", check=True, env=git_env(),
    1282-        )  # fmt: skip
    1283-        answer = out.stdout.strip()
    1284-    except (subprocess.CalledProcessError, FileNotFoundError):
    1285-        answer = None
    1286-    if cls == "keep" and memo is not None:
    1287-        memo[key] = answer
    1288-    return answer
    1289-
    1290-

### Call 7

Command:
    sed -n 200,666p tests/test_git_reads.py
Exit: 0
Output:
            memo[key] = (0, "the main thread's kept answer\n")
            before = dict(memo)
            worker = threading.Thread(target=work)
            worker.start()
            worker.join()
            assert factory._GIT_MEMO is memo and seen["inside"] is memo, "the memo was replaced"
            assert memo == before, f"the worker added to the memo: {set(memo) - set(before)}"
        assert seen["tip"] == _git(root, "rev-parse", "main"), "the main thread's answer"
        assert "config" in seen


    def test_git_call_returns_the_failure_when_git_s_error_isn_t_utf_8(tmp_path) -> None:
        """620: git's error quotes a name's raw bytes, which `_git_call()` never reads: it returns
        the failing exit rather than raise on decoding them."""
        root = _repo(tmp_path)
        exit_, out = factory._git_call(
            root, ("ls-files", "--error-unmatch", "--", "caf\udce9.lock"), "text"
        )
        assert exit_ != 0 and out == ""
        assert factory._git(root, "rev-parse", "--abbrev-ref", "HEAD") == "main"

### Call 8

Command:
    grep -n "_GIT_MEMO\b\|def git_memo" scripts/sdlc.py | head; sed -n 17943,17967p scripts/sdlc.py; sed -n 1114,1130p scripts/sdlc.py; sed -n 9554,9600p scripts/sdlc.py
Exit: 0
Output:
            return script if edited and script.is_file() and script.resolve() != running else None
        except Exception:
            return None


    def _run_own(script: Path, argv: list[str]) -> int | None:
        """Run this command again as the change's own script, and give its output, saying so, and its
        exit code as this one's. None when that script crashed before it could answer (a traceback,
        or a failure with nothing said in the script's own voice: no stdout and no `⚠` line, as when
        `uv` can't start it), so the caller runs the command itself and the stage is never blocked by
        a half-built script. A refusal it prints, a `⚠` on stderr as ship's are, is its answer, never
        retried here with code that may not know to refuse."""
        made = subprocess.run(
            [*_script_cmd(), str(script), *argv],
            capture_output=True,
            encoding="utf-8",
            env={**host_env(), OWN_SCRIPT_ENV: "ran"},
        )
        voiced = made.stdout.strip() or any(
            ln.lstrip().startswith("⚠") for ln in made.stderr.splitlines()

### Call 9

Command:
    grep -n "_config_at\|_host_cases" tests/*.py | head -40; grep -n "_config_at(" scripts/*.py | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_proposal_lifecycle.py:215:        m.setattr(sdlc, "_config_at", lambda *_: {"git": {"land": "local"}})
    scripts/closing.py:1591:        at = sdlc._config_at(main, start)
    scripts/closing.py:2170:    at = sdlc._config_at(main, sdlc.BASE_REF + branch if landed else trunk)
    scripts/closing.py:2364:    at = sdlc._config_at(c.main, (_landed_on(c) if merged else None) or held)
    scripts/pull_review.py:135:    at = sdlc._config_at(home, f"refs/heads/{trunk}") if trunk else None
    scripts/retro.py:506:    """Where the register was at commit `ref`, as `sdlc._config_at()` reads the config there:
    scripts/retro.py:509:    cfg = sdlc._config_at(home, ref) if ref else None
    scripts/sdlc.py:595:    read without it (`_config_at()`)."""
    scripts/sdlc.py:727:    warnings for the rest: `load_config()`'s reading, and `_config_at()`'s."""
    scripts/sdlc.py:785:def _config_at(home: Path, ref: str) -> dict | None:
    scripts/sdlc.py:806:    at = _config_at(home, f"refs/heads/{trunk}") if trunk else None
    scripts/sdlc.py:2293:    branch's committed config (`_config_at()`), as the gate takes its command, so a change can't
    scripts/sdlc.py:2299:    cfg = (_config_at(home, f"refs/heads/{trunk}") if trunk else None) or CONFIG_KEYS
    scripts/sdlc.py:3785:    base = _config_at(home, f"refs/heads/{cfg['git']['base']}")
    scripts/sdlc.py:4956:    commands = (_config_at(home, f"refs/heads/{trunk}") or {}).get("commands", {})
    scripts/sdlc.py:6258:    cfg = _config_at(home, f"refs/heads/{trunk}")
    scripts/sdlc.py:6825:    (`_config_at()`), so a change can't add, drop or reword its own (313 R4), and the `commit`
    scripts/sdlc.py:6830:    cfg = _config_at(home, commit) if commit else None
    scripts/sdlc.py:11711:    """The settings the base branch's commit holds (`_config_at()`), over the defaults; the
    scripts/sdlc.py:11723:        # One `show`: no branch and no config there are both the defaults, as `_config_at()` has.

### Call 10

Command:
    cat >> tests/test_git_reads.py <<'EOF'


    # ---------------------------------------------------------------- one sdlc.py command (671)


    def _config(root: Path, text: str) -> None:
        (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8", newline="\n")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "config.toml")


    @pytest.mark.portable
    def test_config_at_shows_first_and_probes_only_on_failure(tmp_path, monkeypatch) -> None:
        """671 R1: `_config_at()` runs the `show` first and asks `rev-parse` only when it fails: one
        process for a ref whose config is there, two for a ref with none, a missing ref and a config
        that won't parse, each answering as before; `_host_cases()` starts two on a base whose commit
        holds a config; and a read after a commit that changes the config is the new one."""
        root = _repo(tmp_path)
        calls = git_calls(monkeypatch)
        bare = sdlc._config_at(root, "refs/heads/main")
        assert bare == {s: dict(k) for s, k in sdlc.CONFIG_KEYS.items()}, "no config: the defaults"
        assert len(calls) == 2, calls
        del calls[:]
        assert sdlc._config_at(root, "refs/heads/nowhere") is None
        assert len(calls) == 2, calls
        _config(root, '[cases]\nscope = "true"\nrun = "true"\n')
        del calls[:]
        held = sdlc._config_at(root, "refs/heads/main")
        assert held["cases"] == {**sdlc.CONFIG_KEYS["cases"], "scope": "true", "run": "true"}
        assert len(calls) == 1, calls
        del calls[:]
        cases = sdlc._host_cases(root, "main")
        assert cases == {"scope": "true", "run": "true", "commit": _git(root, "rev-parse", "main")}
        assert len(calls) == 2, calls
        _config(root, '[cases]\nscope = "false"\nrun = "true"\n')
        assert sdlc._config_at(root, "refs/heads/main")["cases"]["scope"] == "false", "a fresh read"
        _config(root, "[cases\n")
        del calls[:]
        assert sdlc._config_at(root, "refs/heads/main") is None, "a config that won't parse"
        assert len(calls) == 2, calls
    EOF
    uv run --group dev pytest tests/test_git_reads.py -q -k config_at_shows 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            calls = git_calls(monkeypatch)
            bare = sdlc._config_at(root, "refs/heads/main")
            assert bare == {s: dict(k) for s, k in sdlc.CONFIG_KEYS.items()}, "no config: the defaults"
            assert len(calls) == 2, calls
            del calls[:]
            assert sdlc._config_at(root, "refs/heads/nowhere") is None
    >       assert len(calls) == 2, calls
    E       AssertionError: [('-C', '<tmp>/pytest-of-<user>/pytest-4265/test_config_at_shows_first_and0/repo', 'rev-parse', '--verify', '-q', 'refs/heads/nowhere')]
    E       assert 1 == 2
    E        +  where 1 = len([('-C', '<tmp>/pytest-of-<user>/pytest-4265/test_config_at_shows_first_and0/repo', 'rev-parse', '--verify', '-q', 'refs/heads/nowhere')])

    tests/test_git_reads.py:691: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_git_reads.py::test_config_at_shows_first_and_probes_only_on_failure
    1 failed, 17 deselected in 6.80s

### Call 11

Command:
    uv run --group dev pytest tests/test_git_reads.py -q -k config_at_shows 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_git_reads.py::test_config_at_shows_first_and_probes_only_on_failure
    1 failed, 17 deselected in 0.71s

### Call 12

Command:
    uv run --group dev pytest tests/test_git_reads.py -q -k config_at_shows 2>&1 | grep -E "^E|assert" | head -5
Exit: 0
Stages: 1 0 0
Output:
            assert bare == {s: dict(k) for s, k in sdlc.CONFIG_KEYS.items()}, "no config: the defaults"
            assert len(calls) == 2, calls
            assert sdlc._config_at(root, "refs/heads/nowhere") is None
            assert len(calls) == 2, calls
            assert held["cases"] == {**sdlc.CONFIG_KEYS["cases"], "scope": "true", "run": "true"}

### Call 13

Command:
    uv run --group dev pytest tests/test_git_reads.py -q -k config_at_shows 2>&1 | grep -E "^E" | head -5; grep -n '"cases"' scripts/sdlc.py | head -5
Exit: 0
Stages: 0 0
Output:
    E       AssertionError: [('-C', '<tmp>/pytest-of-<user>/pytest-4268/test_config_at_shows...v131s3j_278136t8cr0000gn/T/pytest-of-<user>/pytest-4268/test_config_at_shows_first_and0/repo
    E       assert 3 == 2
    E        +  where 3 = len([('-C', '<tmp>/pytest-of-<user>/pytest-4268/test_config_at_shows...v131s3j_278136t8cr0000gn/T/pytest-of-<user>/pytest-4268/test_config_at_shows_first_and0/re
    142:    "checks", "findings", "accept", "gate", "cases", "run-cases", "drop", "upgrade", "base",
    453:    "cases": {
    704:    if bool(cfg["cases"]["scope"]) != bool(cfg["cases"]["run"]):
    1098:        "cases": cfg["cases"],
    2360:                 "fix": [], "fresh": None, "cases": None, "passes": dict.fromkeys(PASS_LINES),

### Call 14

Command:
    python3 - <<'EOF'
    p='tests/test_git_reads.py'
    s=open(p).read()
    s=s.replace('''    del calls[:]
        cases = sdlc._host_cases(root, "main")
        assert cases == {"scope": "true", "run": "true", "commit": _git(root, "rev-parse", "main")}
        assert len(calls) == 2, calls''','''    tip = _git(root, "rev-parse", "main")
        del calls[:]
        cases = sdlc._host_cases(root, "main")
        assert len(calls) == 2, calls
        assert cases == {"scope": "true", "run": "true", "commit": tip}''')
    s=s.replace('''    that won't parse, each answering as before;''','''    that won't parse, each answering as before (a config that won't parse is shown, so one);''')
    s=s.replace('''    one process for a ref whose config is there, two for a ref with none, a missing ref and a config
        that won't parse, each answering as before (a config that won't parse is shown, so one);''','''    one process for a ref whose config is there, parsed or not, two for a ref with none and a
        missing ref, each answering as before;''')
    s=s.replace('''    assert sdlc._config_at(root, "refs/heads/main") is None, "a config that won't parse"
        assert len(calls) == 2, calls''','''    assert sdlc._config_at(root, "refs/heads/main") is None, "a config that won't parse"
        assert len(calls) == 1, calls''')
    open(p,'w').write(s)
    EOF
    grep -n "671 R1" -A4 tests/test_git_reads.py; uv run --group dev pytest tests/test_git_reads.py -q -k config_at_shows 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    680:    """671 R1: `_config_at()` runs the `show` first and asks `rev-parse` only when it fails: one
    681-    process for a ref whose config is there, two for a ref with none, a missing ref and a config
    682-    that won't parse, each answering as before (a config that won't parse is shown, so one); `_host_cases()` starts two on a base whose commit
    683-    holds a config; and a read after a commit that changes the config is the new one."""
    684-    root = _repo(tmp_path)
    .                                                                        [100%]
    1 passed, 17 deselected in 0.27s

### Call 15

Command:
    sed -n 1130,1160p scripts/sdlc.py; grep -n "repo_root()" scripts/*.py tests/*.py | head -30
Exit: 0
Stages: 0 0
Output:
    _TAG_SHAPING = ("--sort=", "--format=")
    _GREP_FLAGS = frozenset({"-I", "-c", "--count", "-l", "--name-only", "-n", "-h", "-H", "-i", "-w",
                             "-z", "-E", "-F", "-q", "--full-name"})  # fmt: skip


    def _main_thread() -> bool:
        """Whether this is the process's main thread, the only one the memo serves: the board's
        server runs on threads that would otherwise share one dict."""
        return threading.current_thread() is threading.main_thread()


    @contextmanager
    def git_memo():
        """A memo of git's answers for one call's span (429 R11), as `factory.py`'s `git_memo()` is:
    scripts/sdlc.py:1113:def repo_root() -> Path:
    scripts/sdlc.py:17948:    if len(sys.argv) > 1 and sys.argv[1] in OWN_SCRIPT_CMDS and (own := _own_script(repo_root())):
    scripts/sdlc.py:17953:    root = repo_root()
    tests/test_hand_gate.py:363:    the resolved one a real run has (`repo_root()`, from git) or the path through the link; a
    tests/test_hand_gate.py:378:    assert factory.repo_root() == tree.resolve(), "git gives the resolved root"
    tests/test_hand_gate.py:379:    for root in (factory.repo_root(), via):

### Call 16

Command:
    grep -n "show-toplevel" scripts/sdlc.py scripts/board.py | head -20
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:1121:            ["git", "rev-parse", "--show-toplevel"],
    scripts/sdlc.py:3382:    here = Path(_git(root, "rev-parse", "--show-toplevel") or root)
    scripts/sdlc.py:7608:    top = _git(path, "rev-parse", "--show-toplevel")
    scripts/sdlc.py:8113:    tree = Path(_git(path, "rev-parse", "--show-toplevel") or path)
    scripts/sdlc.py:14848:    tree = Path(_git(path, "rev-parse", "--show-toplevel") or checkout)

### Call 17

Command:
    cat >> tests/test_git_reads.py <<'EOF'


    @pytest.mark.portable
    @pytest.mark.parametrize("argv", [["preflight", "001"], ["status"]])
    def test_main_asks_for_the_root_once(tmp_path, capsys, monkeypatch, argv) -> None:
        """671 R2: `main()`, run in process, asks `rev-parse --show-toplevel` (the form with no `-C`)
        once a command, for one in `OWN_SCRIPT_CMDS` and one outside it alike."""
        assert ("preflight" in sdlc.OWN_SCRIPT_CMDS) and ("status" not in sdlc.OWN_SCRIPT_CMDS)
        root = _repo(tmp_path)
        _change(root, "001-aa")
        monkeypatch.chdir(root)
        monkeypatch.setattr("sys.argv", ["sdlc.py", *argv])
        calls = git_calls(monkeypatch)
        sdlc.main()
        capsys.readouterr()
        assert len([c for c in calls if c[:2] == ("rev-parse", "--show-toplevel")]) == 1, calls
    EOF
    uv run --group dev pytest tests/test_git_reads.py -q -k main_asks 2>&1 | grep -E "passed|failed|^E   +assert"
Exit: 0
Stages: 1 0
Output:
    E       assert 2 == 1
    1 failed, 1 passed, 18 deselected in 0.70s

### Call 18

Command:
    uv run --group dev pytest tests/test_git_reads.py -q -k "main_asks or config_at" 2>&1 | tail -1; uv run --group dev pytest -q -n 4 tests/test_land.py -k "pinned_sdlc_call_stops or in_process_sdlc_answers" tests/test_checkout.py tests/test_adoption.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    3 passed, 17 deselected in 1.08s
    ..                                                                       [100%]
    2 passed in 2.69s

### Call 19

Command:
    echo $SDLC_CPUS; uv run --group dev pytest -q -n 4 tests/test_checkout.py tests/test_adoption.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    1
    ...............................                                          [100%]
    103 passed in 46.39s

### Call 20

Command:
    uv run --group dev pytest tests/test_git_reads.py -q -k "main_asks or config_at" 2>&1 | grep -E "^E +assert|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       assert 3 == 2
    E       assert 2 == 1
    2 failed, 1 passed, 17 deselected in 1.92s

### Call 21

Command:
    uv run --group dev pytest tests/test_git_reads.py -q -k "main_asks or config_at" 2>&1 | tail -1; sed -n 14814,15045p scripts/sdlc.py
Exit: 0
Output:
        stamped = f"{folder}/ stamped shipped"
        body = f", {', '.join(clauses)}, and {stamped}" if clauses else f", with {stamped}"
        then = "" if target == "none" else ", then update its issue"
        return f"{lead}{body}{then}? ({' / '.join(options)})", None


    def _assumed_clause(assumed: list[str], changed: set[str]) -> str:
        """Ship's question's clause for a run's open defaults: `with assumed decisions D2 and D3
        confirmed as shown`, `… D2 confirmed as shown and D4 changed as shown`, or every one changed."""
        kept = [d for d in assumed if d not in changed]
        moved = [d for d in assumed if d in changed]
        first = kept or moved
        said = [f"{_and(kept)} confirmed as shown"] if kept else []
        said += [f"{_and(moved)} changed as shown"] if moved else []
        return f"with assumed decision{'s' if len(first) > 1 else ''} {' and '.join(said)}"


    def cmd_ship_question(root: Path, ident: str, context: bool, nits: bool,
                          closing: list[int], split: list[int], bugs: bool = False,
                          changed: list[str] | None = None) -> int:  # fmt: skip

### Call 22

Command:
    sed -n 4255,4345p scripts/sdlc.py; sed -n 17110,17220p scripts/sdlc.py
Exit: 0
Output:
                        stale.append(
                            {
                                "doc": doc,
                                "line": n,
                                "text": line.strip(),
                                "path": path,
                                "status": "renamed" if st == "R" else "deleted",
                                "to": to,
                            }
                        )
        return {"docs": [{"path": p, "why": why} for p, why in docs.items()], "stale": stale}


    def _print_units(rel: dict, a: dict, in_flight: list) -> None:
        """Status's Unreleased line for each release unit: its plan, or what stands in its way. None
        for one the release `in_flight` holds, which has its own line."""
        for problem in rel["problems"]:
            print(f"    ⚠  {problem}")
        width = max(len(u["name"]) for u in rel["units"])
        for u in [u for u in rel["units"] if u["name"] not in in_flight]:

### Call 23

Command:
    sed -n 14691,14812p scripts/sdlc.py; sed -n 7020,7100p scripts/sdlc.py
Exit: 0
Output:
            return 1
        report = _cases_report(root, path)
        if report["available"] and report.get("source") != "host":
            report["claude"] = _claude_version()
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0


    def cmd_cases_compare(root: Path, run: str) -> int:
        """A run's scores beside the run before it, as JSON. Writes nothing."""
        home = main_root(root)
        folder = Path(run) if Path(run).is_absolute() else root / run
        result = _read_json(folder / "result.json")
        if result is None:
            print(json.dumps({"run": run, "problems": ["no readable result.json in it"]}, indent=2))
            return 1
        runs = [r for r in _case_runs(home) if r.resolve() != folder.resolve()]
        earlier = [r for r in runs if _read_json(r / "result.json")]
        prev = _read_json(earlier[-1] / "result.json") if earlier else None
        found = compare_runs(prev, result)

### Call 24

Command:
    grep -n "def test_every_module_cache_is_reset_or_named" -A40 tests/test_land.py | head -60
Exit: 0
Stages: 0 0
Output:
    250-    factory._BASE_FILES[(Path("/nowhere"), "0" * 40, "f")] = "mode = 'auto'"
    251-    seeded.append((factory, "_BASE_FILES"))
    252-    in_process.sdlc_stand_in(factory, sdlc)(["config"], ROOT)
    253-    assert sdlc._TRUNKS.get(Path("/nowhere")) is None and ("x",) not in sdlc.retro._READERS
    254-    kept = [
    255-        name
    256-        for module, name in seeded
    257-        if any(
    258-            Path("/nowhere") in (k if isinstance(k, tuple) else (k,)) for k in getattr(module, name)
    259-        )
    260-    ]
    261-    assert kept == [], f"an in-process call kept {kept}"
    262-
    263-
    264-def test_an_in_process_step_answers_in_the_loops_shapes(tmp_path, monkeypatch) -> None:
    265-    """349 R3: `_run_one` answers `(exit, JSON, stderr or stdout)`; `_run_group` one
    266-    `{argv, code, said, out}` a member, in the group's order, argparse's refusal exit 2 among
    267-    them, as the processes would. Each step gets `[FACTORY_SCRIPT, *argv]`, its own working
    268-    directory (never `main`'s), `_run_env(main)` less the markers `take_markers()` takes, and an
    269-    empty stdin."""

### Call 25

Command:
    grep -n "^def _own_repo" -A22 scripts/sdlc.py; grep -n "^CASES_DIR\|^def case_tags" -A6 scripts/sdlc.py | head -20; sed -n 7960,8040p scripts/sdlc.py
Exit: 0
Output:
                "git",
                "--no-optional-locks",
                "-C",
                str(tree),
                "status",
                "--porcelain",
                "-z",
                "--untracked-files=all",
            ],
            capture_output=True,
            encoding="utf-8",
            env=git_env(),
        )
        entries = made.stdout.split("\0") if made.returncode == 0 else []
        paths, i = [], 0
        while i < len(entries):
            entry = entries[i]
            if len(entry) > 3:
                paths.append((entry[:2], entry[3:]))
                if entry[0] in "RC":

### Call 26

Command:
    grep -n "no merge base\|merge_base\|orphan" tests/test_preflight.py | head -20; sed -n 1,80p tests/test_preflight.py
Exit: 0
Output:
    # 001 — Reopen drafts
    """

    CHECKS = """\
    # Acceptance checks

    > The note.

    ## The list reopens a draft

    ```sh
    true
    ```
    """

    FULL = (
        "Fix F2 and F4, then commit this, touching sensitive paths <a> and <b>, "
        "without the fresh review (<why>), "
        "with assumed decisions D2 and D3 confirmed as shown and D4 changed as shown, "

### Call 27

Command:
    sed -n 80,200p tests/test_preflight.py; grep -n "^def \|^@pytest" tests/test_preflight.py | head -60
Exit: 0
Stages: 0 0
Output:
    656:def test_a_base_set_is_never_read_as_the_change_s_shots(change, capsys) -> None:
    678:@pytest.mark.parametrize(
    686:def test_a_set_that_didn_t_finish_is_never_listed(change, capsys, kw, why) -> None:
    697:def test_stale_shots_are_not_current(change, capsys) -> None:
    723:def _preview(root: Path, capsys, *flags: str) -> tuple[int, str, str]:
    738:def test_preflight_preview_lists_findings_paths_and_stamp(change, capsys) -> None:
    762:def test_preflight_preview_without_findings_says_none(change, capsys) -> None:
    768:def test_preflight_preview_is_cut_past_forty_lines(change, capsys) -> None:
    779:def test_preflight_preview_writes_nothing(change, capsys) -> None:
    788:def test_preflight_preview_refuses_a_bad_findings_md_as_the_question_does(change, capsys) -> None:
    801:def test_preflight_preview_and_question_are_refused_together(change, capsys) -> None:
    807:def test_preflight_reports_ci_and_never_refuses_on_it(change, capsys, gh) -> None:
    834:def _only(tmp_path: Path, path: str, docs: dict[str, str] | None = None) -> Path:
    857:def test_preflight_passes_docs_on_a_path_outside_tests(tmp_path, capsys) -> None:
    864:def test_preflight_skips_docs_on_a_test_no_doc_names(tmp_path, capsys) -> None:
    871:def test_preflight_passes_docs_on_a_test_a_doc_names(tmp_path, capsys) -> None:
    881:def test_preflight_names_no_docs_pass_on_a_factory_run(tmp_path, capsys) -> None:
    889:def test_preview_refuses_the_question_s_flags_rather_than_ignoring_them(
    924:def test_preflight_reads_the_ledger_s_open_lines(change, capsys) -> None:
    945:def test_preflight_s_decisions_part_is_empty_without_a_ledger(change, capsys) -> None:

### Call 28

Command:
    sed -n 945,1000p tests/test_preflight.py
Exit: 0
Output:
        """254 R4: the script reads the ledger itself, and the question confirms every open default,
        one or several, and none without a ledger."""
        root, folder = change
        code, out, _ = _preview(root, capsys, *ASK)
        assert code == 0 and "assumed decision" not in out
        (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
        code, out, err = _preview(root, capsys, *ASK)
        assert code == 0, err
        assert "Commit this, with assumed decisions D1 and D6 confirmed as shown, closing #12" in out
        one = LEDGER.replace("- [ ] D6", "- [x] D6").replace("card?\n", "card? → decided: no\n")
        (folder / "decisions.md").write_text(one, encoding="utf-8")
        code, out, _ = _preview(root, capsys, *ASK)
        assert code == 0 and "with assumed decision D1 confirmed as shown, closing" in out


    @pytest.mark.parametrize(
        "changed, clause",
        [
            (["D6"], "with assumed decision D1 confirmed as shown and D6 changed as shown, closing"),
            (["D1", "D6"], "with assumed decisions D1 and D6 changed as shown, closing"),

### Call 29

Command:
    cat >> tests/test_preflight.py <<'EOF'


    def test_preflight_with_no_merge_base_keeps_each_part_none(tmp_path, capsys) -> None:
        """671 R4: on a change whose checkout has no merge base with the base branch, `nits`, `risk`
        and `context` are null, each named in `problems`, and `passes` says "no merge base" for
        `security` and `docs`, as each part's own read said before the diff was read once."""
        root = tmp_path / "repo"
        (root / ".sdlc" / "work").mkdir(parents=True)
        (root / "README.md").write_text("a repo\n", encoding="utf-8")
        (root / ".sdlc" / "work" / "inbox.md").write_text(NITS, encoding="utf-8")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        _git(root, "checkout", "-q", "--orphan", "001-reopen-drafts")
        folder = root / ".sdlc" / "work" / "001-reopen-drafts"
        folder.mkdir()
        (folder / "intent.md").write_text(INTENT, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "work")
        code, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
        assert code == 1
        for part in ("nits", "risk", "context"):
            assert out[part] is None, part
            assert f"{part}: no merge base with 'main'" in out["problems"], out["problems"]
        for name in ("security", "docs"):
            assert out["passes"][name] == {"applies": False, "why": "no merge base with 'main'"}
    EOF
    uv run --group dev pytest tests/test_preflight.py -q -k no_merge_base 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed, 88 deselected in 0.19s

### Call 30

Command:
    cat >> tests/test_git_reads.py <<'EOF'


    def _on(calls: list[tuple[str, ...]], tree: Path, *words: str) -> list[tuple[str, ...]]:
        """The calls run in checkout `tree` (`-C <tree>`) whose argv holds every one of `words`."""
        return [
            c
            for c in calls
            if "-C" in c
            and Path(c[c.index("-C") + 1]).resolve() == tree.resolve()
            and all(w in c for w in words)
        ]


    def _diff_trio(calls: list[tuple[str, ...]], tree: Path) -> list[int]:
        """How many `merge-base`, `diff --name-status` and `ls-files --others` ran in `tree`."""
        return [
            len(_on(calls, tree, "merge-base")),
            len(_on(calls, tree, "diff", "--name-status")),
            len(_on(calls, tree, "ls-files", "--others")),
        ]


    def _own_layout(root: Path) -> None:
        """The files `_own_repo()` reads this plugin's repo by, and a case in `evals/`."""
        (root / ".claude-plugin").mkdir()
        (root / ".claude-plugin" / "plugin.json").write_text('{"name": "sdlc"}', encoding="utf-8")
        (root / "scripts").mkdir()
        (root / "scripts" / "sdlc.py").write_text("x = 1\n", encoding="utf-8", newline="\n")
        (root / "evals" / "a-case").mkdir(parents=True)
        (root / "evals" / "a-case" / "prompt.md").write_text("Do it.\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "the plugin's layout")


    @pytest.mark.portable
    @pytest.mark.parametrize("own", [False, True], ids=["host", "plugin"])
    def test_preflight_reads_the_diff_once(tmp_path, capsys, monkeypatch, own) -> None:
        """671 R3: `preflight` runs one `merge-base`, one `diff --name-status` and one `ls-files
        --others` in the change's checkout, its one diff feeding `nits`, `risk`, `context`, `passes`
        and, in the plugin's own repo, `cases`."""
        root = _repo(tmp_path)
        if own:
            _own_layout(root)
        tree = _change(root, "001-aa", {"a.txt": "changed\n"})
        calls = git_calls(monkeypatch)
        sdlc.cmd_preflight(root, "001")
        out = capsys.readouterr().out
        assert '"risk"' in out and ('"cases": [' in out or '"scope": [' in out) == own
        assert _diff_trio(calls, tree) == [1, 1, 1], calls
    EOF
    uv run --group dev pytest tests/test_git_reads.py -q -k diff_once 2>&1 | grep -E "^E +assert|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       assert [4, 4, 5] == [1, 1, 1]
    E       assert [5, 5, 6] == [1, 1, 1]
    2 failed, 20 deselected in 0.48s

### Call 31

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    def rep(a,b,n=1):
        global s
        assert s.count(a)==n,(a,s.count(a))
        s=s.replace(a,b)
    rep('''def _diff_rows(root: Path, path: Path) -> list[tuple[str, str, str | None]] | None:
        """What change `path`'s checkout changes against its merge base with the base branch, as
        `changed_paths()` gives it, for ship's question and its preview alike. None with no base
        branch or no merge base."""
        trunk = load_config(main_root(root))[0]["git"]["base"]
        found = changed_paths(checkout_of(path), trunk) if trunk else None
        return None if found is None else found[1]''','''def _diff_rows(
        root: Path, path: Path, found=_UNREAD
    ) -> list[tuple[str, str, str | None]] | None:
        """What change `path`'s checkout changes against its merge base with the base branch, as
        `changed_paths()` gives it, for ship's question and its preview alike: `found`, when the
        caller has read it (`_change_diff()`). None with no base branch or no merge base."""
        found = _change_diff(root, path) if found is _UNREAD else found
        return None if found is None else found[1]


    def _change_diff(root: Path, path: Path) -> tuple[str, list[tuple[str, str, str | None]]] | None:
        """`changed_paths()` for change `path`'s checkout against the base branch, read from the main
        checkout's config; None with no base branch or no merge base. Read once by a command that
        hands it to each part (`preflight`, `ship`, 671 R3, R5)."""
        trunk = load_config(main_root(root))[0]["git"]["base"]
        return changed_paths(checkout_of(path), trunk) if trunk else None''')
    rep('''def _risk_report(root: Path, path: Path) -> dict | None:
        """What a change's diff against the base branch touches of `review.sensitive` and
        `review.irreversible`, for `preflight` and ship's question: a rename counts by both its paths.
        `deep` when a sensitive path is touched. None when the checkout has no merge base."""
        cfg = load_config(main_root(root))[0]
        rows = _diff_rows(root, path)''','''def _risk_report(root: Path, path: Path, found=_UNREAD) -> dict | None:
        """What a change's diff against the base branch (`found`, `_change_diff()`'s, read here when
        not given) touches of `review.sensitive` and `review.irreversible`, for `preflight` and ship's
        question: a rename counts by both its paths. `deep` when a sensitive path is touched. None
        when the checkout has no merge base."""
        cfg = load_config(main_root(root))[0]
        rows = _diff_rows(root, path, found)''')
    rep('''def _nits_report(root: Path, path: Path | None, touching: list[str] | None) -> dict | None:
        """The open nits with their age, for `nits` and `preflight`: those change `path`'s diff
        against the base branch touches, or the `touching` paths do, or all.''','''def _nits_report(
        root: Path, path: Path | None, touching: list[str] | None, found=_UNREAD
    ) -> dict | None:
        """The open nits with their age, for `nits` and `preflight`: those change `path`'s diff
        against the base branch touches (`found`, `_change_diff()`'s, read here when not given), or
        the `touching` paths do, or all.''')
    rep('''    if path is not None:
            trunk = load_config(main_root(root))[0]["git"]["base"]
            found = changed_paths(checkout_of(path), trunk) if trunk else None
            if found is None:
                return None
            paths += [p for _, path_, to in found[1] for p in (path_, to) if p]''','''    if path is not None:
            found = _change_diff(root, path) if found is _UNREAD else found
            if found is None:
                return None
            paths += [p for _, path_, to in found[1] for p in (path_, to) if p]''')
    rep('''def _context_report(root: Path, base: str | None) -> dict | None:
        """`context`'s report for checkout `root` against `base`, for `context` and `preflight`.
        None when there is no merge base."""
        cfg, _, _ = load_config(root)
        found = changed_paths(root, base) if base else None''','''def _context_report(root: Path, base: str | None, found=_UNREAD) -> dict | None:
        """`context`'s report for checkout `root` against `base`, for `context` and `preflight`, its
        diff `found` when the caller has read it. None when there is no merge base."""
        cfg, _, _ = load_config(root)
        if found is _UNREAD:
            found = changed_paths(root, base) if base else None''')
    rep('''def _passes_report(root: Path, path: Path, risk: dict | None) -> dict:''','''def _passes_report(root: Path, path: Path, risk: dict | None, found=_UNREAD) -> dict:''')
    rep('''    command that takes them when `sdlc-factory` is enabled. None applies on a factory run, whose
        own reviewers ran. Writes nothing."""''','''    command that takes them when `sdlc-factory` is enabled. None applies on a factory run, whose
        own reviewers ran. The diff is `found`, `_change_diff()`'s, read here when not given. Writes
        nothing."""''')
    rep('''    ui = _ui_at(home, trunk)
        found = changed_paths(checkout_of(path), trunk) if trunk else None
        changed = list(''','''    ui = _ui_at(home, trunk)
        found = _change_diff(root, path) if found is _UNREAD else found
        changed = list(''')
    rep('''def _cases_report(root: Path, path: Path | None) -> dict:''','''def _cases_report(root: Path, path: Path | None, found=_UNREAD) -> dict:''')
    rep('''    `scope` runs only for a change (`_host_scope()`); with neither, `available` false and nothing
        else is read."""''','''    `scope` runs only for a change (`_host_scope()`); with neither, `available` false and nothing
        else is read. The plugin's own scope reads the change's diff, `found` when the caller has read
        it (`_change_diff()`)."""''')
    rep('''    if path is not None:
            trunk = load_config(home)[0]["git"]["base"]
            found = changed_paths(checkout_of(path), trunk) if trunk else None
            paths = [p for _, p_, to in (found[1] if found else []) for p in (p_, to) if p]''','''    if path is not None:
            found = _change_diff(root, path) if found is _UNREAD else found
            paths = [p for _, p_, to in (found[1] if found else []) for p in (p_, to) if p]''')
    rep('''    parts = {
            "undone": _undone_report(root, path),
            "nits": _nits_report(root, path, None),
            "closes": _closes_report(root, path),
            "checks": _checks_report(root, path),
            "findings": _findings_report(path),
            "risk": _risk_report(root, path),
            "context": _context_report(checkout, trunk),
            "cases": _cases_report(root, path),
            "decisions": run_records.open_ledger(path),
        }
        parts["passes"] = _passes_report(root, path, parts["risk"])''','''    # The change's diff, read once and handed to each part that reads it (671 R3).
        found = changed_paths(checkout, trunk) if trunk else None
        parts = {
            "undone": _undone_report(root, path),
            "nits": _nits_report(root, path, None, found),
            "closes": _closes_report(root, path),
            "checks": _checks_report(root, path),
            "findings": _findings_report(path),
            "risk": _risk_report(root, path, found),
            "context": _context_report(checkout, trunk, found),
            "cases": _cases_report(root, path, found),
            "decisions": run_records.open_ledger(path),
        }
        parts["passes"] = _passes_report(root, path, parts["risk"], found)''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_git_reads.py -q -k diff_once 2>&1 | grep -E "^E +assert|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       assert [1, 1, 2] == [1, 1, 1]
    E       assert [1, 1, 2] == [1, 1, 1]
    2 failed, 20 deselected in 0.54s

### Call 32

Command:
    grep -n '"ls-files", "--others"\|"--others"' scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
    4755:    untracked = _git(checkout, "ls-files", "-z", "--others", "--exclude-standard") or ""
    9593:            _git(root, "ls-files", "--others", "--exclude-standard", "--", "scripts")
    10730:    made = _git_paths(home, "ls-files", "--others", *flags, "-z")
    14440:    untracked = _git(home, *names, "ls-files", "--others", "--exclude-standard") or ""
    14690:        said = _git(checkout, "ls-files", "--cached", "--others", "--exclude-standard") or ""
    17148:        root, "-c", "core.quotePath=false", "ls-files", "--others", "--exclude-standard"

### Call 33

Command:
    sed -n 14670,14700p scripts/sdlc.py
Exit: 0
Output:
        """Why the docs review doesn't apply to a diff touching `changed` (the change folder left
        out), or None when it does: (a) a changed path is a listed doc, (b) a listed doc names a
        changed path or its file name, (c) a `CLAUDE.md` or `AGENTS.md` sits above one, or (e) one
        lies outside `tests/`. `factory.py`'s `docs_review()` is the same rule, with (d), an earlier
        round's, which ship has none of. `files` are the paths `checkout` holds, for a tree git can't
        list (`pull_review.py`'s)."""
        if risk_paths(changed, listed):
            return None
        if files is None:
            said = _git(checkout, "ls-files", "--cached", "--others", "--exclude-standard") or ""
            files = said.splitlines()
        docs = [p for p in risk_paths(files, listed) if (checkout / p).is_file()]
        names = {p for c in changed for p in (c, PurePosixPath(c).name)}
        for doc in docs:
            text = (checkout / doc).read_text(encoding="utf-8", errors="replace")
            if any(n in text for n in names):
                return None
        for c in changed:
            for parent in PurePosixPath(c).parents:
                if any((checkout / parent / n).is_file() for n in ("CLAUDE.md", "AGENTS.md")):

### Call 34

Command:
    python3 - <<'EOF'
    p='tests/test_git_reads.py'
    s=open(p).read()
    a='''    """How many `merge-base`, `diff --name-status` and `ls-files --others` ran in `tree`."""
        return [
            len(_on(calls, tree, "merge-base")),
            len(_on(calls, tree, "diff", "--name-status")),
            len(_on(calls, tree, "ls-files", "--others")),
        ]'''
    b='''    """How many `merge-base`, `diff --name-status` and `ls-files --others` ran in `tree`, the
        last as `changed_paths()` asks it: the docs pass's listing of every file (`--cached`) is
        another question."""
        others = [c for c in _on(calls, tree, "ls-files", "--others") if "--cached" not in c]
        return [
            len(_on(calls, tree, "merge-base")),
            len(_on(calls, tree, "diff", "--name-status")),
            len(others),
        ]'''
    assert a in s
    s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_git_reads.py -q -k diff_once 2>&1 | grep -E "^E +assert|passed|failed"; uv run --group dev pytest tests/test_preflight.py tests/test_risk.py tests/test_findings.py tests/test_evals.py -q 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    2 passed, 20 deselected in 0.44s
    ........................................................................ [ 93%]
    ................                                                         [100%]
    232 passed in 14.33s

### Call 35

Command:
    sed -n 392,402p tests/test_findings.py; sed -n 674,686p tests/test_findings.py; sed -n 290,298p tests/test_evals.py; sed -n 543,551p tests/test_evals.py
Exit: 0
Output:
        """With `applies`, ship refuses a note missing `unsaid`, naming it, and stamps with `note`."""
        root, folder = change
        _applying(monkeypatch, applies)
        `skipped` with why and exits 0, never a failure of ship."""
        monkeypatch.setattr(sdlc, "_one_change", lambda root, ident: tmp_path / "053-x")
        monkeypatch.setattr(sdlc, "main_root", lambda root: tmp_path)
        monkeypatch.setattr(
            sdlc, "_cases_report", lambda r, p: {"available": True, "cases": {"ship": ["ship"]},
                                                 "scope": ["ship"]}
        )  # fmt: skip

        def eval_run(argv, **kw):
        `(exit, result or None)`, writing the result where `--json` says."""
        monkeypatch.setattr(sdlc, "_one_change", lambda root, ident: tmp_path / "053-x")
        monkeypatch.setattr(sdlc, "main_root", lambda root: tmp_path)
        monkeypatch.setattr(
            sdlc, "_cases_report", lambda r, p: {"available": True, "scope": ["close", "ship"],
                                                 "cases": {"ship": ["ship"], "close": ["close"]}}
        )  # fmt: skip
        calls = []

### Call 36

Command:
    grep -n '"nits": _nits_report(root, path, None, found),\|    found = changed_paths(checkout, trunk) if trunk else None' scripts/sdlc.py
Exit: 0
Output:
    14852:    found = changed_paths(checkout, trunk) if trunk else None
    14855:        "nits": _nits_report(root, path, None, found),

### Call 37

Command:
    uv run --group dev pytest tests/test_git_reads.py tests/test_preflight.py -q -k "diff_once or no_merge_base" 2>&1 | grep -E "^E +assert|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       assert [2, 2, 2] == [1, 1, 1]
    E       assert [2, 2, 2] == [1, 1, 1]
    E           assert {'sensitive': [], 'irreversible': [], 'deep': False} is None
    3 failed, 108 deselected in 0.71s

### Call 38

Command:
    uv run --group dev pytest tests/test_git_reads.py tests/test_preflight.py -q -k "diff_once or no_merge_base" 2>&1 | tail -1; sed -n 7440,7560p scripts/sdlc.py
Exit: 0
Output:
            print(
                f"⚠  {path.name}'s {FINDINGS} doesn't say whether {_and(unsaid)} ran, and "
                f"{'they apply' if len(unsaid) > 1 else 'it applies'}: add {lines}, to its note and "
                "re-run. Not stamping.",
                file=sys.stderr,
            )
            return 1
        # Nor does a diff reaching a skill with cases land with them silently unrun, in this plugin's
        # repo or in a host with `[cases]`, whose scope that failed to read counts as one (313 R10).
        # The note is read first: a host's `scope` runs only when it could refuse (313 F7).
        cases = _cases_report(root, path) if found["cases"] is None else {}
        if cases.get("scope") or cases.get("unread"):
            what = (f"its [cases] scope didn't read ({cases['unread']})" if cases.get("unread")
                    else "touches a skill with cases")  # fmt: skip
            print(
                f"⚠  {path.name} {what}, and its {FINDINGS} doesn't say whether "
                "they ran: add `Skill evals: ran, <score>`, or `Skill evals: skipped, <why>`, to its "
                "note and re-run. Not stamping.",
                file=sys.stderr,
            )

### Call 39

Command:
    sed -n 7560,7720p scripts/sdlc.py
Exit: 0
Output:
            print(
                f"⚠  {path.name}/intent.md: couldn't find {', '.join(unplaced)} — not stamping. "
                "Fix the frontmatter and re-run.",
                file=sys.stderr,
            )
            return 1
        _tick_confirmed(path, ledger, list(confirmed))
        intent.write_text(stamped, encoding="utf-8", newline="\n")
        # The ship is done: its marker goes, so the card reads the stamp alone (245 R5).
        if marker := _ship_marker_path(root, path.name):
            with suppress(OSError):
                marker.unlink(missing_ok=True)
        print(
            f"■ shipped {path.name}  (stage: shipped, {stamp}): commit {_shown(path, root)}/ with "
            "the change"
        )
        # What close will do to the register, in the `Close` commit: nothing here edits it.
        reg = f"{work_rel(root)}/{ideas.name}"
        for idea, lines in seeds.items():
            if lines:

### Call 40

Command:
    sed -n 7720,7770p scripts/sdlc.py; grep -n "_stage_change(\|_dirty_paths(\|_own_untracked(\|_status_entries(" scripts/*.py plugins/factory/scripts/*.py | grep -v "def "
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:12069:    status = [(xy, p) for xy, p in _status_entries(home) if not (left and p in (reg, conf))]
    scripts/sdlc.py:14838:    paths outside the change's own files (`_own_untracked()`), for Step 0 to ask about, and `ci`,
    scripts/sdlc.py:14869:    parts["untracked"] = _own_untracked(tree, path)[1]
    scripts/sdlc.py:15725:    dirty = set(_dirty_paths(root))
    scripts/sdlc.py:16207:    status = dict((p, xy) for xy, p in _status_entries(home))
    scripts/sdlc.py:16959:    if rel in _dirty_paths(root):
    scripts/sdlc.py:17002:        for p in _dirty_paths(home)
    plugins/factory/scripts/factory.py:6437:    entries = landing._status_entries(root)
    plugins/factory/scripts/landing.py:3225:    entries = _status_entries(root)
    plugins/factory/scripts/landing.py:3346:    """The paths `entries` (`_status_entries()`) name as uncommitted in worktree `root`, but an
    plugins/factory/scripts/landing.py:3371:    entries = _status_entries(root, olds=bool(leave))
    plugins/factory/scripts/landing.py:3502:        entries = _status_entries(root)
    plugins/factory/scripts/landing.py:4122:    """Every untracked path in `_status_entries()`'s `entries` for checkout `root` outside folder
    plugins/factory/scripts/train.py:146:    `_status_entries()` listing `--continue` reads (298 R12):
    plugins/factory/scripts/train.py:184:    `entries` (`_status_entries()`, read once by `--continue`), named as the file with a
    plugins/factory/scripts/train.py:293:    its `HEAD`, its `_status_entries()`, `git diff --binary HEAD` and the contents of each
    plugins/factory/scripts/train.py:301:    entries = factory.landing._status_entries(tree)
    plugins/factory/scripts/train.py:499:    entries = factory.landing._status_entries(tree, olds=True)
    plugins/factory/scripts/train.py:4250:    worktree's `_status_entries()`, each read once, before anything is staged), then, in a train
    plugins/factory/scripts/train.py:4368:    entries = factory.landing._status_entries(root)

### Call 41

Command:
    grep -n "^def change\|^@pytest.fixture" -A40 tests/test_findings.py | sed -n 1,80p
Exit: 0
Stages: 0 0
Output:
    115-    first, _, third, fourth = found["entries"]
    116-    assert first["evidence"] == "drafts/store.py:42" and first["disposition"] == "fixed"
    117-    assert third["rank"] == "preexisting"
    118-    assert fourth["reason"].startswith("the loop breaks early")
    119-
    120-
    121-def test_no_file_is_no_findings_and_no_problem(tmp_path: Path) -> None:
    122-    found = sdlc.findings_entries(tmp_path)
    123-    assert found == {"path": "findings.md", "exists": False, "entries": [], "open": [],
    124-                     "fix": [], "fresh": None, "cases": None,
    125-                     "passes": dict.fromkeys(("security", "behaviour", "ui", "ux", "docs")),
    126-                     "evidence": [], "problems": []}  # fmt: skip
    127-
    128-
    129-def test_the_template_is_never_read_as_a_finding() -> None:
    130-    """Its section names every rank, pass and disposition, and a copy left as it is reads as a
    131-    problem, never as a finding and never raising."""
    132-    template = (ROOT / "templates" / "findings.md").read_text(encoding="utf-8")
    133-    assert "## F1. [<important|nit|pre-existing>] [<correctness|contract|cost|context>]" in template
    134-    assert f"Disposition: <{'|'.join(sdlc.DISPOSITIONS)}>" in template

### Call 42

Command:
    sed -n 1,92p tests/test_findings.py | grep -n "INTENT" -A30 | head -45; grep -n "cmd_ship(root, \"001\") == 0" tests/test_findings.py | head -3
Exit: 0
Stages: 0 0
Output:
    75-# 001 — Reopen drafts
    76-"""
    77-)
    78-
    79-
    80-def _write(folder: Path, text: str) -> Path:
    81-    folder.mkdir(parents=True, exist_ok=True)
    82-    (folder / "findings.md").write_text(text, encoding="utf-8")
    83-    return folder
    84-
    85-
    86-def _git(root: Path, *args: str) -> str:
    87-    out = subprocess.run(
    88-        ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
    89-    )
    90-    return out.stdout.strip()
    91-
    313:    assert sdlc.cmd_ship(root, "001") == 0
    404:    assert sdlc.cmd_ship(root, "001") == 0
    479:    assert sdlc.cmd_ship(root, "001") == 0

### Call 43

Command:
    grep -n "^def written" -A15 tests/intents.py
Exit: 0
Output:
    14:def written(text: str, origin: str = "self") -> str:
    15-    """`text` with an `origin:` line when it has none, each `<…>` template prompt in its body
    16-    replaced by prose, and a `## Problem`, a `## Outcome` and (Tier 1) an `## Approach` section
    17-    with prose in each, added when missing. Frontmatter is edited by line, never through YAML."""
    18-    head, body = "", text
    19-    if text.startswith("---\n") and (end := text.find("\n---", 4)) != -1:
    20-        head, body = text[: end + 1], text[end + 1 :]
    21-        if not re.search(r"^origin:", head, re.M):
    22-            head += f"origin: {origin}\n"
    23-    body = PROMPT_RE.sub("Written.", body)
    24-    tier = re.search(r"^tier:\s*(\S+)", head, re.M)
    25-    wanted = [*SECTIONS, *(["Approach"] if tier and tier.group(1) == "1" else [])]
    26-    for name in wanted:
    27-        heading = f"## {name}"
    28-        lines = body.splitlines()
    29-        if heading not in (ln.rstrip() for ln in lines):

### Call 44

Command:
    cat >> tests/test_git_reads.py <<'EOF'


    def _statuses(monkeypatch, intent: Path) -> list[bool]:
        """For each `git status --porcelain` started from now on, whether `intent` then read
        `stage: shipped`."""
        seen: list[bool] = []
        real = subprocess.run

        def run(argv, *args, **kwargs):
            if isinstance(argv, (list, tuple)) and argv[:1] == ["git"] and "--porcelain" in argv:
                seen.append("stage: shipped" in intent.read_text(encoding="utf-8"))
            return real(argv, *args, **kwargs)

        monkeypatch.setattr(subprocess, "run", run)
        return seen


    @pytest.mark.portable
    def test_ship_reads_the_diff_once_and_status_twice(tmp_path, capsys, monkeypatch) -> None:
        """671 R5: a `ship` that stages runs the diff's `merge-base`, `diff --name-status` and
        `ls-files --others` once each in the change's checkout, and `git status --porcelain` twice:
        once before the stamp, and once after `intent.md` reads `stage: shipped`, the one it stages
        from."""
        import intents

        root = _repo(tmp_path)
        text = intents.written(INTENT.replace("slug: aa", "slug: aa\nimpact: patch", 1))
        tree = _change(root, "001-aa", {".sdlc/work/001-aa/intent.md": text.replace("impact: none\n", "")})
        (tree / "a.txt").write_text("changed\n", encoding="utf-8", newline="\n")
        intent = tree / ".sdlc" / "work" / "001-aa" / "intent.md"
        statuses = _statuses(monkeypatch, intent)
        calls = git_calls(monkeypatch)
        assert sdlc.cmd_ship(root, "001") == 0, capsys.readouterr()
        assert "staged a.txt" in capsys.readouterr().out
        assert _diff_trio(calls, tree) == [1, 1, 1], calls
        assert statuses == [False, True], statuses
    EOF
    uv run --group dev pytest tests/test_git_reads.py -q -k status_twice 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: CaptureResult(out='', err="⚠  001-aa/intent.md: couldn't find updated, shipped — not stamping. Fix the frontmatter and re-run.
    E         ")
    E       assert 1 == 0
    E        +  where 1 = <function cmd_ship at 0x107ed84a0>(PosixPath('<tmp>/pytest-of-<user>/pytest-4297/test_ship_reads_the_diff_once_0/repo'), '001')
    E        +    where <function cmd_ship at 0x107ed84a0> = sdlc.cmd_ship
    1 failed, 22 deselected in 0.25s

### Call 45

Command:
    python3 - <<'EOF'
    p='tests/test_git_reads.py'
    s=open(p).read()
    a='''    root = _repo(tmp_path)
        text = intents.written(INTENT.replace("slug: aa", "slug: aa\\nimpact: patch", 1))
        tree = _change(root, "001-aa", {".sdlc/work/001-aa/intent.md": text.replace("impact: none\\n", "")})
    '''
    b='''    root = _repo(tmp_path)
        head = "---\\nid: 001\\nslug: aa\\ntier: 1\\nimpact: patch\\nstage: build\\nupdated: 2026-10-01\\n"
        text = intents.written(head + "---\\n\\n# 001 — AA\\n")
        tree = _change(root, "001-aa", {".sdlc/work/001-aa/intent.md": text})
    '''
    assert a in s, "x"
    s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_git_reads.py -q -k status_twice 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [('-C', '<tmp>/pytest-of-<user>/pytest-4298/test_ship_reads_the_...reads_the_diff_once_0/repo/.claude/worktrees/001-aa', '-c', 'core.quotePath=false', 'diff', '--
    E       assert [2, 2, 2] == [1, 1, 1]
    E
    E         At index 0 diff: 2 != 1
    E         Use -v to get more diff
    1 failed, 22 deselected in 0.27s

### Call 46

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    def rep(a,b,n=1):
        global s
        assert s.count(a)==n,(a,s.count(a))
        s=s.replace(a,b)
    rep('''    # A deep diff never lands with its fresh review silently missing: the note says it ran, or
        # why it didn't.
        risk = _risk_report(root, path)''','''    # A deep diff never lands with its fresh review silently missing: the note says it ran, or
        # why it didn't. The diff is read once, for this and the passes and cases below (671 R5).
        diff = _change_diff(root, path)
        risk = _risk_report(root, path, diff)''')
    rep('''    passes = _passes_report(root, path, risk)
        unsaid =''','''    passes = _passes_report(root, path, risk, diff)
        unsaid =''')
    rep('''    cases = _cases_report(root, path) if found["cases"] is None else {}''','''    cases = _cases_report(root, path, diff) if found["cases"] is None else {}''')
    rep('''    staged = (_git(tree, "diff", "--cached", "--name-only", "-z") or "").split("\\0")
        dirty = _dirty_paths(tree)''','''    staged = (_git(tree, "diff", "--cached", "--name-only", "-z") or "").split("\\0")
        # One status read for every check before the stamp; `_stage_change()` reads its own after it.
        status = _status_entries(tree)
        dirty = _dirty_paths(tree, status)''')
    rep('''    unclaimed = _own_untracked(tree, path)[1]
        wrong = [p for p in add''','''    unclaimed = _own_untracked(tree, path, status)[1]
        wrong = [p for p in add''')
    rep('''    staged as it is in the tree is listed but not added: git refuses a staged deletion's path."""
        own = set(_own_untracked(tree, path)[0]) | set(add)
        entries = [
            (xy, p) for xy, p in _status_entries(tree)
            if p not in leave and (xy != "??" or p in own)
        ]  # fmt: skip''','''    staged as it is in the tree is listed but not added: git refuses a staged deletion's path.
        Status is read here, once, after whatever the caller wrote."""
        status = _status_entries(tree)
        own = set(_own_untracked(tree, path, status)[0]) | set(add)
        entries = [
            (xy, p) for xy, p in status
            if p not in leave and (xy != "??" or p in own)
        ]  # fmt: skip''')
    rep('''def _own_untracked(tree: Path, path: Path) -> tuple[list[str], list[str]]:
        """The untracked paths in checkout `tree`, as `git status --porcelain -z` names them and in its
        order, split in two: the change's own, under its folder `path` or a `STATE_FILES` path its
        `new` wrote, and the rest, unclaimed, which nothing in the change says it wrote (246)."""
        folder = path.resolve().relative_to(tree.resolve()).as_posix() + "/"
        state = {f"{HOST_DIR}/{name}" for name in STATE_FILES}
        own, unclaimed = [], []
        for xy, p in _status_entries(tree):''','''def _own_untracked(tree: Path, path: Path, entries=_UNREAD) -> tuple[list[str], list[str]]:
        """The untracked paths in checkout `tree`, as `git status --porcelain -z` names them and in its
        order (`entries`, `_status_entries()`'s, read here when not given), split in two: the change's
        own, under its folder `path` or a `STATE_FILES` path its `new` wrote, and the rest,
        unclaimed, which nothing in the change says it wrote (246)."""
        folder = path.resolve().relative_to(tree.resolve()).as_posix() + "/"
        state = {f"{HOST_DIR}/{name}" for name in STATE_FILES}
        own, unclaimed = [], []
        for xy, p in _status_entries(tree) if entries is _UNREAD else entries:''')
    rep('''def _dirty_paths(tree: Path) -> list[str]:
        """Every path `git status` lists in `tree`, untracked files one by one."""
        return [p for _, p in _status_entries(tree)]''','''def _dirty_paths(tree: Path, entries=_UNREAD) -> list[str]:
        """Every path `git status` lists in `tree`, untracked files one by one: `entries`,
        `_status_entries()`'s, when the caller has read them."""
        return [p for _, p in (_status_entries(tree) if entries is _UNREAD else entries)]''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_git_reads.py -q -k status_twice 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [False, False, True]
    E       assert [False, False, True] == [False, True]
    E
    E         At index 1 diff: False != True
    E         Left contains one more item: True
    E         Use -v to get more diff
    1 failed, 22 deselected in 0.37s

### Call 47

Command:
    grep -n '"--porcelain"' scripts/sdlc.py | head -20
Exit: 0
Stages: 0 0
Output:
    1217:    if (verb, *rest) in (("branch", "--show-current"), ("worktree", "list", "--porcelain")):
    4604:    return set((_git(checkout, "status", "--porcelain") or "").splitlines())
    4803:    listed = _git(root, "worktree", "list", "--porcelain") or ""
    8050:            "--porcelain",
    8225:    out = _git(root, "worktree", "list", "--porcelain") or ""
    8533:    for line in (_git(root, "worktree", "list", "--porcelain") or "").splitlines():
    8589:            ["git", "-C", str(tree), "status", "--porcelain", "-z"],
    10727:    if _git(home, "status", "--porcelain", "--untracked-files=no") not in ("", None):

### Call 48

Command:
    python3 - <<'EOF'
    p='tests/test_git_reads.py'
    s=open(p).read()
    a='''        if isinstance(argv, (list, tuple)) and argv[:1] == ["git"] and "--porcelain" in argv:'''
    b='''        listed = isinstance(argv, (list, tuple)) and argv[:1] == ["git"]
            if listed and "status" in argv and "--porcelain" in argv:'''
    assert a in s
    s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_git_reads.py -q -k status_twice 2>&1 | grep -E "^E  |passed|failed" | head -3; uv run --group dev pytest tests/test_findings.py tests/test_folder_ignores.py tests/test_ship_marker.py tests/test_evals.py -q 2>&1 | grep -E "^FAILED|^E  .*TypeError|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    1 passed, 22 deselected in 0.23s
            # repo or in a host with `[cases]`, whose scope that failed to read counts as one (313 R10).
    E       TypeError: test_ship_refuses_a_diff_with_cases_whose_note_says_nothing_of_them.<locals>.<lambda>() takes 2 positional arguments but 3 were given
    E       TypeError: _applying.<locals>.<lambda>() takes 3 positional arguments but 4 were given
    E       TypeError: _applying.<locals>.<lambda>() takes 3 positional arguments but 4 were given
    E       TypeError: _applying.<locals>.<lambda>() takes 3 positional arguments but 4 were given
    E       TypeError: _applying.<locals>.<lambda>() takes 3 positional arguments but 4 were given
    E       TypeError: _applying.<locals>.<lambda>() takes 3 positional arguments but 4 were given
    E       TypeError: _applying.<locals>.<lambda>() takes 3 positional arguments but 4 were given
    E       TypeError: _applying.<locals>.<lambda>() takes 3 positional arguments but 4 were given
    E       TypeError: _applying.<locals>.<lambda>() takes 3 positional arguments but 4 were given

### Call 49

Command:
    python3 - <<'EOF'
    import re
    p='tests/test_findings.py'
    s=open(p).read()
    a='''monkeypatch.setattr(sdlc, "_cases_report", lambda r, p: {"available": True, "scope": ["ship"]})'''
    b='''monkeypatch.setattr(
            sdlc, "_cases_report", lambda r, p, found=None: {"available": True, "scope": ["ship"]}
        )'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''monkeypatch.setattr(sdlc, "_passes_report", lambda root, path, risk: report)'''
    b='''monkeypatch.setattr(sdlc, "_passes_report", lambda root, path, risk, found=None: report)'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    grep -n '"_cases_report"\|"_passes_report"' tests/*.py
Exit: 0
Output:
    tests/test_evals.py:294:        sdlc, "_cases_report", lambda r, p: {"available": True, "cases": {"ship": ["ship"]},
    tests/test_evals.py:547:        sdlc, "_cases_report", lambda r, p: {"available": True, "scope": ["close", "ship"],
    tests/test_findings.py:399:        sdlc, "_cases_report", lambda r, p, found=None: {"available": True, "scope": ["ship"]}
    tests/test_findings.py:682:    monkeypatch.setattr(sdlc, "_passes_report", lambda root, path, risk, found=None: report)

### Call 50

Command:
    python3 - <<'EOF'
    p='tests/test_evals.py'
    s=open(p).read()
    a='''        sdlc, "_cases_report", lambda r, p: {'''
    assert s.count(a)==2
    s=s.replace(a,'''        sdlc, "_cases_report", lambda r, p, found=None: {''')
    open(p,'w').write(s)
    EOF
    sed -n 290,298p tests/test_evals.py; uv run --group dev ruff format tests/test_evals.py tests/test_findings.py tests/test_git_reads.py tests/test_preflight.py scripts/sdlc.py; git diff --stat; uv run --group dev pytest tests/test_findings.py tests/test_folder_ignores.py tests/test_ship_marker.py tests/test_evals.py tests/test_git_reads.py tests/test_preflight.py -q 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
        `skipped` with why and exits 0, never a failure of ship."""
        monkeypatch.setattr(sdlc, "_one_change", lambda root, ident: tmp_path / "053-x")
        monkeypatch.setattr(sdlc, "main_root", lambda root: tmp_path)
        monkeypatch.setattr(
            sdlc, "_cases_report", lambda r, p, found=None: {"available": True, "cases": {"ship": ["ship"]},
                                                 "scope": ["ship"]}
        )  # fmt: skip

        def eval_run(argv, **kw):
    1 file reformatted, 4 files left unchanged
     scripts/sdlc.py         | 130 +++++++++++++++++++++++++-----------------
     tests/test_evals.py     |   4 +-
     tests/test_findings.py  |   6 +-
     tests/test_git_reads.py | 147 ++++++++++++++++++++++++++++++++++++++++++++++++
     tests/test_preflight.py |  26 +++++++++
     5 files changed, 257 insertions(+), 56 deletions(-)
    ...........................................................              [100%]
    275 passed in 22.35s
    [This command modified 2 files you've previously read: scripts/sdlc.py, tests/test_evals.py. Call Read before editing.]

### Call 51

Command:
    python3 - <<'EOF'
    p='tests/test_evals.py'
    s=open(p).read()
    a='''        sdlc, "_cases_report", lambda r, p, found=None: {"available": True, "cases": {"ship": ["ship"]},
                                                 "scope": ["ship"]}
        )  # fmt: skip'''
    b='''        sdlc, "_cases_report", lambda r, p, found=None: {"available": True,
                                                             "cases": {"ship": ["ship"]},
                                                             "scope": ["ship"]}
        )  # fmt: skip'''
    assert a in s; s=s.replace(a,b)
    a='''        sdlc, "_cases_report", lambda r, p, found=None: {"available": True, "scope": ["close", "ship"],
                                                 "cases": {"ship": ["ship"], "close": ["close"]}}
        )  # fmt: skip'''
    b='''        sdlc, "_cases_report", lambda r, p, found=None: {
                "available": True, "scope": ["close", "ship"],
                "cases": {"ship": ["ship"], "close": ["close"]},
            }
        )  # fmt: skip'''
    assert a in s, "b"; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check scripts/sdlc.py tests/ && uv run --group dev ruff format --check tests/test_evals.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted
    [This command modified 1 file you've previously read: tests/test_evals.py. Call Read before editing.]

### Call 52

Command:
    uv run --group dev pytest tests/test_git_reads.py -q -k status_twice 2>&1 | grep -E "^E   +assert|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       assert [False, False, True] == [False, True]
    1 failed, 22 deselected in 0.37s

### Call 53

Command:
    grep -n "^def _stage_change" -A16 scripts/sdlc.py | tail -9
Exit: 0
Stages: 0 0
Output:
    7989-    names; never by `-A`: the paths are named after `--`. Nothing outside git. A path already
    7990-    staged as it is in the tree is listed but not added: git refuses a staged deletion's path.
    7991-    Status is read here, once, after whatever the caller wrote."""
    7992-    status = _status_entries(tree)
    7993-    own = set(_own_untracked(tree, path, status)[0]) | set(add)
    7994-    entries = [
    7995-        (xy, p) for xy, p in status
    7996-        if p not in leave and (xy != "??" or p in own)
    7997-    ]  # fmt: skip

### Call 54

Command:
    sed -n 1436,1535p scripts/sdlc.py; grep -n "work_ignored(\|folder_ignores(" scripts/*.py tests/*.py plugins/factory/scripts/*.py | grep -v "def "
Exit: 0
Stages: 0 0
Output:
    def slugify(text: str) -> str:
    scripts/sdlc.py:1048:    ignored = work_ignored(root)
    scripts/sdlc.py:1051:    ignores = folder_ignores(root)
    scripts/sdlc.py:1067:            # Each rule that ignores part of a change's folder, `folder_ignores()`'s hits (335).
    scripts/sdlc.py:1512:    """`folder_ignores()`'s hits as one sentence (335): each rule once, by its file, line and
    scripts/sdlc.py:3116:    if work_ignored(root):
    scripts/sdlc.py:3118:    elif hits := folder_ignores(root):
    scripts/sdlc.py:3363:    if work_ignored(home):
    scripts/sdlc.py:3367:    if hits := folder_ignores(home):
    scripts/sdlc.py:7687:    hits = folder_ignores(tree, path, unread) if top else []
    scripts/sdlc.py:11631:# What `folder_ignores()` asks git about, relative to a change's folder, `/`-separated (335): the
    scripts/sdlc.py:12870:    ignored = work_ignored(home) or bool(folder_ignores(home))
    scripts/sdlc.py:15761:    ignored = work_ignored(home)
    scripts/sdlc.py:15766:    elif hits := folder_ignores(home):
    tests/test_folder_ignores.py:77:    hits = sdlc.folder_ignores(root)
    tests/test_folder_ignores.py:82:    assert sdlc.folder_ignores(clean) == []
    tests/test_folder_ignores.py:84:    assert sdlc.folder_ignores(tmp_path / "nowhere", errors=errors) is None
    tests/test_folder_ignores.py:93:    hits = sdlc.folder_ignores(root)
    tests/test_folder_ignores.py:101:    shown = {h["path"] for h in sdlc.folder_ignores(root, folder)}
    tests/test_folder_ignores.py:281:    # The reports say nothing on None, as they do for `work_ignored()`.

### Call 55

Command:
    d=$(mktemp -d) && cd "$d" && git init -q && printf '.sdlc/work/\n' > .gitignore && printf '.sdlc/work/\0.sdlc/work/000-probe/intent.md\0' | git check-ignore -v -z --stdin | tr '\0' '|'; echo " exit=$?"; printf '.sdlc/work/\n!.sdlc/work/\n' > .gitignore && printf '.sdlc/work/\0' | git check-ignore -v -z --stdin | tr '\0' '|'; echo; printf '.sdlc/work/\0' | git check-ignore -v -z --stdin --non-matching | tr '\0' '|'; echo; printf '.sdlc/\n' > .gitignore; printf '.sdlc/work/\0' | git check-ignore -v -z --stdin | tr '\0' '|'; echo; cd /; rm -rf "$d"
Exit: 0
Output:
    .gitignore|1|.sdlc/work/|.sdlc/work/|.gitignore|1|.sdlc/work/|.sdlc/work/000-probe/intent.md| exit=0

    |||.sdlc/work/|
    .gitignore|1|.sdlc/|.sdlc/work/|
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/671-sdlc-commands-read-git-once

### Call 56

Command:
    sed -n 1040,1075p scripts/sdlc.py; echo ----; sed -n 3108,3125p scripts/sdlc.py; echo ----; sed -n 3355,3372p scripts/sdlc.py; echo ----; sed -n 12860,12900p scripts/sdlc.py; echo -----; sed -n 15750,15775p scripts/sdlc.py
Exit: 0
Output:
        items: list[dict] = []

        def item(name: str, status: str, detail: str, required: bool = False) -> None:
            items.append({"name": name, "status": status, "detail": detail, "required": required})

        ignored = work_ignored(home)
        if ignored is None:
            item("work", "n/a", "not a git repo")
        elif ignored:
            item("work", "missing", ignored_message(home), required=True)
        elif hits := folder_ignores(home):
            item("work", "missing", ignores_message(hits), required=True)
        else:
            item("work", "ok", f"{work_rel(home)}/ is committed", required=True)
        cfg_file = root / HOST_DIR / "config.toml"
        if not cfg_file.is_file():
            item("config", "missing", f"no {HOST_DIR}/config.toml: every setting is its default")
        else:
            item(
                "config",

### Call 57

Command:
    sed -n 860,880p tests/test_next_up.py; sed -n 930,950p tests/test_next_up.py; sed -n 270,290p tests/test_folder_ignores.py; grep -n "work_ignored" tests/*.py scripts/*.py plugins/factory/scripts/*.py docs/*.md *.md | grep -v "^scripts/sdlc.py"
Exit: 0
Stages: 0 0
Output:
            return None

        monkeypatch.setattr(sdlc, "folder_ignores", unread)
        assert sdlc.cmd_ship(tree, "001") == 1
        err = capsys.readouterr().err
        assert "fatal: bad excludes file" in err and "Not stamping." in err, err
        assert "stage: plan" in (folder / "intent.md").read_text(encoding="utf-8")
        # The reports say nothing on None, as they do for `work_ignored()`.
        assert not [p for p in sdlc.analyze(root)["problems"] if p["kind"] == "ignored"]


    # R13.


    def test_a_clean_repo_sees_nothing_new(tmp_path: Path, capsys) -> None:
        root = _repo(tmp_path)
        assert sdlc.analyze(root)["problems"] == []
    tests/test_folder_ignores.py:281:    # The reports say nothing on None, as they do for `work_ignored()`.
    tests/test_next_up.py:871:    monkeypatch.setattr(sdlc, "work_ignored", lambda home: True)
    tests/test_next_up.py:940:    monkeypatch.setattr(sdlc, "work_ignored", lambda home: True)

### Call 58

Command:
    grep -n "^def cmd_vet\|^def cmd_new\|^def cmd_config\|^def cmd_readiness\|^def ignored_message" -A4 scripts/sdlc.py | head -40; grep -n "def _next\b\|def _next(" -A8 tests/test_next_up.py
Exit: 0
Output:
    3339:def cmd_new(
    3340-    root: Path,
    3341-    given_slug: str,
    3342-    tier: int,
    3343-    title: str | None,
    --
    15744:def cmd_readiness(root: Path) -> int:
    15745-    """Whether this repo is set up for the plugin, item by item, as JSON. Writes nothing.
    15746-
    15747-    `required` items stop a skill until fixed; the rest the plugin works without, less well. A
    15748-    re-run on a repo that is set up is how setup says so: `complete` is true when every item is
    91:def _next(root: Path, open_changes: list[dict] | None = None) -> dict:
    92-    return sdlc.next_up(root, sdlc.load_config(root)[0], open_changes or [], TODAY)
    93-
    94-
    95-def _status(root: Path, capsys, monkeypatch) -> str:
    96-    monkeypatch.chdir(root)
    97-    monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
    98-    sdlc.main()
    99-    return capsys.readouterr().out

### Call 59

Command:
    grep -n "def cmd_vet\|def cli_vet\|\"vet\"" scripts/sdlc.py | head; sed -n 3339,3360p scripts/sdlc.py; grep -n "seed_context(" scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
        worktree: bool = False,
        base: str | None = None,
        seed: str | None = None,
    ) -> int:
        """Scaffold the next change. With `seed`, the register id of the idea or bug it takes, and the
        register on GitHub issues, the seed's own issue becomes the change's and gives it its number
        (558 R12); a nit, or the file register, takes its number as any change does."""
        home = main_root(root)
        slug = slugify(given_slug)
        if not slug:
            print(f"⚠  {given_slug!r} doesn't reduce to a usable slug", file=sys.stderr)
            return 1
        # Compare the folder's own slug, not its full name: `endswith(f"-{slug}")` also matches a
        # hyphen-suffix, so a new `drafts` would be refused as a duplicate of `003-reopen-drafts`.
        if slug in {s for _, s in _used(home)}:
            print(f"⚠  a change with slug {slug!r} already exists", file=sys.stderr)
            return 1
    scripts/sdlc.py:12864:def seed_context(home: Path) -> tuple[bool, bool, dict[str, list[str]]]:
    scripts/sdlc.py:12931:    factory, ignored, drafts = seed_context(home)
    scripts/sdlc.py:13632:        context = seed_context(home)

### Call 60

Command:
    sed -n 17950,17975p scripts/sdlc.py; sed -n 2930,2960p scripts/sdlc.py; sed -n 3125,3150p scripts/sdlc.py
Exit: 0
Output:
                    "kind": "last id",
                    "detail": "doesn't hold a number: restore it from git history, or delete it and "
                    "the next `new` seeds it from the folders, worktrees and archive",
                }
            )

        return {
            "today": today.isoformat(),
            "work": str(work_dir(root)),
            "changes": changes,
            "open": [r for r in changes if r["stage"] not in run_records.STAGE_LIFECYCLE["closes"]],
            # What holds a register seed, for `next_up()` alone (541): the open changes and those
            # shipped and not yet closed, whose `Close` commit takes the seed out of the register.
            "holding": [r for r in changes if r["stage"] != "dropped"],
            "building_ideas": ideas,
            "problems": problems,
        }


    def _highest(home: Path) -> int:

### Call 61

Command:
    cat >> tests/test_git_reads.py <<'EOF'


    def _ignores(calls: list[tuple[str, ...]]) -> list[tuple[str, ...]]:
        return [c for c in calls if "check-ignore" in c]


    @pytest.mark.portable
    def test_one_check_ignore_reads_the_folder_and_its_parts(tmp_path, monkeypatch) -> None:
        """671 R6: one `check-ignore --stdin` says both whether `.sdlc/work/` itself is ignored and
        which of a change folder's parts are: a folder that isn't on disk yet is still reported, by
        its slash; `!.sdlc/work/` after that rule ignores nothing; outside git both are None."""
        root = _repo(tmp_path)
        (root / ".sdlc" / "work").rmdir()
        assert not (root / ".sdlc" / "work").exists()
        (root / ".gitignore").write_text(".sdlc/work/\n", encoding="utf-8", newline="\n")
        calls = git_calls(monkeypatch)
        whole, hits = sdlc.ignore_reading(root)
        assert whole is True and hits, hits
        assert all(h["path"] != ".sdlc/work/" for h in hits), hits
        assert len(_ignores(calls)) == 1 and "--stdin" in _ignores(calls)[0], calls
        (root / ".gitignore").write_text(".sdlc/work/\n!.sdlc/work/\n", encoding="utf-8", newline="\n")
        assert sdlc.ignore_reading(root) == (False, [])
        outside = tmp_path / "outside"
        outside.mkdir()
        assert sdlc.ignore_reading(outside) == (None, None)


    @pytest.mark.portable
    @pytest.mark.parametrize("command", ["config", "vet", "analyze", "new", "readiness", "seeds"])
    def test_each_command_asks_check_ignore_once(tmp_path, capsys, monkeypatch, command) -> None:
        """671 R6: `config`, `vet`, `status`'s `analyze()`, `new`, `readiness` and `seed_context()`
        each start one `check-ignore`, the whole folder's rule and its parts' read together."""
        root = _repo(tmp_path)
        monkeypatch.chdir(root)
        run = {
            "config": lambda: sdlc.cmd_config(root),
            "vet": lambda: sdlc.cli_vet(root, root, types.SimpleNamespace(strict=False)),
            "analyze": lambda: sdlc.analyze(root),
            "new": lambda: sdlc.cmd_new(root, "reopen-drafts", 1, None),
            "readiness": lambda: sdlc.cmd_readiness(root),
            "seeds": lambda: sdlc.seed_context(root),
        }[command]
        calls = git_calls(monkeypatch)
        run()
        capsys.readouterr()
        assert len(_ignores(calls)) == 1, _ignores(calls)
    EOF
    uv run --group dev pytest tests/test_git_reads.py -q -k "check_ignore" 2>&1 | grep -E "^E   +(assert|Attr)|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AttributeError: module 'sdlc_git_reads' has no attribute 'ignore_reading'
    E       assert 2 == 1
    E       assert 2 == 1
    E       assert 2 == 1
    E       assert 2 == 1
    E       assert 2 == 1
    E       assert 2 == 1
    7 failed, 23 deselected in 0.57s

### Call 62

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    def rep(a,b,n=1):
        global s
        assert s.count(a)==n,(a[:80],s.count(a))
        s=s.replace(a,b)
    rep('''def work_ignored(home: Path) -> bool | None:
        """Whether git ignores the change folder here; None outside git. With the slash, because
        `check-ignore` only matches a directory pattern against a path it is told is a directory, and
        the folder needn't exist yet."""
        try:
            code = subprocess.run(
                ["git", "-C", str(home), "check-ignore", "-q", f"{work_rel(home)}/"],
                capture_output=True,
                env=git_env(),
            ).returncode
        except FileNotFoundError:
            return None
        return {0: True, 1: False}.get(code)


    ''','''def ignore_reading(
        home: Path, errors: list[str] | None = None
    ) -> tuple[bool | None, list[dict] | None]:
        """Whether git ignores the change folder in `home`'s checkout, and each of a new change
        folder's paths it would ignore (`folder_ignores()`'s answer with no folder), from one
        `check-ignore` (671 R6); each None when git can't say. The folder is asked with its slash,
        because `check-ignore` only matches a directory pattern against a path it is told is a
        directory, and the folder needn't exist yet."""
        folder = f"{work_rel(home)}/"
        rows = _check_ignore(home, [folder, *_probe_paths(f"{work_rel(home)}/000-probe", [])], errors)
        if rows is None:
            return None, None
        whole = any(r["path"] == folder and not r["pattern"].startswith("!") for r in rows)
        hits = [r for r in rows if r["path"] != folder and not r["pattern"].startswith("!")]
        return whole, hits


    def _probe_paths(base: str, found: list[str]) -> list[str]:
        """The paths `folder_ignores()` asks about under folder `base`: `found`, then `PROBE_PATHS`."""
        return list(dict.fromkeys(f"{base}/{rel}" for rel in (*found, *PROBE_PATHS)))


    def _check_ignore(home: Path, paths: list[str], errors: list[str] | None) -> list[dict] | None:
        """`git check-ignore -v -z --stdin` in `home` for `paths`, each row it reports as
        `{path, source, line, pattern}`, a negation's included; None when git can't say, its words
        appended to `errors` when given."""
        try:
            done = subprocess.run(
                ["git", "-C", str(home), "check-ignore", "-v", "-z", "--stdin"],
                input="\\0".join(paths) + "\\0",
                capture_output=True,
                encoding="utf-8",
                errors="replace",
                env=git_env(),
            )
        except FileNotFoundError as e:
            if errors is not None:
                errors.append(str(e))
            return None
        if done.returncode not in (0, 1):
            if errors is not None:
                errors.append(done.stderr.strip() or f"git check-ignore exited {done.returncode}")
            return None
        fields = done.stdout.split("\\0")
        rows = [fields[i : i + 4] for i in range(0, len(fields) - 3, 4)]
        return [
            {"path": path, "source": source, "line": line, "pattern": pattern}
            for source, line, pattern, path in rows
        ]


    ''')
    rep('''    if folder is None:
            base, found = f"{work_rel(home)}/000-probe", []
        else:
            base = folder.resolve().relative_to(home.resolve()).as_posix()
            files = (p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file())
            found = [rel for rel in files if _ours(rel)]
        paths = list(dict.fromkeys(f"{base}/{rel}" for rel in (*found, *PROBE_PATHS)))
        try:
            done = subprocess.run(
                ["git", "-C", str(home), "check-ignore", "-v", "-z", "--stdin"],
                input="\\0".join(paths) + "\\0",
                capture_output=True,
                encoding="utf-8",
                errors="replace",
                env=git_env(),
            )
        except FileNotFoundError as e:
            if errors is not None:
                errors.append(str(e))
            return None
        if done.returncode not in (0, 1):
            if errors is not None:
                errors.append(done.stderr.strip() or f"git check-ignore exited {done.returncode}")
            return None
        fields = done.stdout.split("\\0")
        rows = [fields[i : i + 4] for i in range(0, len(fields) - 3, 4)]
        return [
            {"path": path, "source": source, "line": line, "pattern": pattern}
            for source, line, pattern, path in rows
            if not pattern.startswith("!")
        ]''','''    if folder is None:
            return ignore_reading(home, errors)[1]
        base = folder.resolve().relative_to(home.resolve()).as_posix()
        files = (p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file())
        rows = _check_ignore(home, _probe_paths(base, [rel for rel in files if _ours(rel)]), errors)
        return None if rows is None else [r for r in rows if not r["pattern"].startswith("!")]''')
    # callers
    rep('''    ignored = work_ignored(root)
        if ignored:
            warnings.append(ignored_message(root))
        ignores = folder_ignores(root)
        if ignores:''','''    ignored, ignores = ignore_reading(root)
        if ignored:
            warnings.append(ignored_message(root))
        if ignores:''')
    rep('''    if work_ignored(root):
            problems.append({"dir": f"{rel}/", "kind": "ignored", "detail": ignored_message(root)})
        elif hits := folder_ignores(root):''','''    ignored, hits = reading = ignore_reading(root)
        if ignored:
            problems.append({"dir": f"{rel}/", "kind": "ignored", "detail": ignored_message(root)})
        elif hits:''')
    rep('''    if work_ignored(home):
            print(f"⚠  {ignored_message(home)}", file=sys.stderr)
            return 1
        # Nor while a rule ignores part of one: the change would land with that part missing (335).
        if hits := folder_ignores(home):''','''    ignored, hits = ignore_reading(home)
        if ignored:
            print(f"⚠  {ignored_message(home)}", file=sys.stderr)
            return 1
        # Nor while a rule ignores part of one: the change would land with that part missing (335).
        if hits:''')
    rep('''    ignored = work_ignored(home)
        if ignored is None:
            item("work", "n/a", "not a git repo")
        elif ignored:
            item("work", "missing", ignored_message(home), required=True)
        elif hits := folder_ignores(home):''','''    ignored, hits = ignore_reading(home)
        if ignored is None:
            item("work", "n/a", "not a git repo")
        elif ignored:
            item("work", "missing", ignored_message(home), required=True)
        elif hits:''')
    rep('''def seed_context(home: Path) -> tuple[bool, bool, dict[str, list[str]]]:
        """What `seed_command()` reads besides the rows, read once a call: whether build may be named
        (284), whether nothing can open at all, an ignored part of a change's folder included, since
        `new` refuses on either (335), and each seed draft's lead to the ids it holds (306). Writes
        nothing; `next_up()` and `groom --group` word a group's command by it alike."""
        factory = factory_enabled(home)[0]
        ignored = work_ignored(home) or bool(folder_ignores(home))''','''def seed_context(home: Path, reading=_UNREAD) -> tuple[bool, bool, dict[str, list[str]]]:
        """What `seed_command()` reads besides the rows, read once a call: whether build may be named
        (284), whether nothing can open at all, an ignored part of a change's folder included, since
        `new` refuses on either (335), and each seed draft's lead to the ids it holds (306). Writes
        nothing; `next_up()` and `groom --group` word a group's command by it alike. `reading` is
        `ignore_reading()`'s for `home`, when the caller has it (671 R7)."""
        factory = factory_enabled(home)[0]
        whole, hits = ignore_reading(home) if reading is _UNREAD else reading
        ignored = whole or bool(hits)''')
    open(p,'w').write(s)
    EOF
    grep -n "ignored, hits = reading = ignore_reading(root)" -A3 scripts/sdlc.py
Exit: 0
Output:
    3126:    ignored, hits = reading = ignore_reading(root)
    3127-    if ignored:
    3128-        problems.append({"dir": f"{rel}/", "kind": "ignored", "detail": ignored_message(root)})
    3129-    elif hits:

### Call 63

Command:
    grep -n "analyze(" scripts/*.py plugins/factory/scripts/*.py | grep -v "def analyze"; sed -n 17760,17800p scripts/sdlc.py
Exit: 0
Output:
            cfg = load_config(home)[0]
            found = next_up(home, cfg, a["holding"], date.fromisoformat(a["today"]))
            product = product_doc(home, cfg)
            outcomes = None if product is None else [
                i["id"] for i in product["items"] if i["status"] == "open"
            ]  # fmt: skip
            # And each seed's standing (294): its state, its `After:` seeds and the changes taking
            # them, which build's seed path and `/sdlc:intent <id>` read.
            # And the person's open instructions about the queue (434 R8).
            alive = _alive(a, ready_to_close(root) + held_by_rebase(home))
            lines, _ = instructions(home, cfg["git"]["base"], alive)
            # And each open change with its `stalled` (435 R11), `stalled_of()`'s, or null, and the
            # train under way as the text shows it, or null (524).
            print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],
                                          "seeds": found["seeds"], "startable": found["startable"]},
                              "direction": direction_open(home, cfg),
                              "outcomes": outcomes, "instructions": lines,
                              "changes": _stalled_changes(root, home, a, cfg["git"]["base"]),
                              "train": train_of(home), "deploys": deploys_of(home)}))  # fmt: skip
            return 0

### Call 64

Command:
    grep -n "next_up(" scripts/*.py plugins/factory/scripts/*.py | grep -v "def next_up"; sed -n 12945,12960p scripts/sdlc.py; sed -n 13528,13540p scripts/sdlc.py; sed -n 325,345p scripts/board.py
Exit: 0
Output:
        waiting seed), `groups` its `all`, in order, each nit row given the `ready` group, so the
        drawer still lists every open entry, each row's `taken_by` saying what holds it, so its Not
        taken filter lists exactly the rows `count` counts (661), and `next` its first item whose
        command isn't `held by seed <lead>'s draft` (667: `seed_command()` words that prefix for no
        other row, and a draft's lead stays eligible), or None.
        A register that won't read is a `problem`, never a 500."""
        try:
            a = sdlc.analyze(root)
            found = sdlc.next_up(home, cfg, a["holding"], date.fromisoformat(a["today"]))
        except Exception as e:
            return {"problem": f"the register couldn't be read: {e}"}
        # Every nit row is ready, as `status` counts nits under `READY_RULES` (450 R3): copied, so
        # `next_up()`'s own rows are never changed, and in its order.
        groups = [
            {**g, "items": [{**r, "group": "ready"} if r["kind"] == "nit" else {**r}
                            for r in g["items"]]}
            for g in found["all"]
        ]  # fmt: skip
        return {
            "count": found["startable"],

### Call 65

Command:
    sed -n 12888,12895p scripts/sdlc.py; sed -n 17940,17950p scripts/sdlc.py
Exit: 0
Output:
    def next_up(home: Path, cfg: dict, holding: list[dict], today: date) -> dict:
        """What to work on once the open changes are done, from the main checkout's ideas, nits and
        direction doc, ordered by NEXT_RULES. Read-only, and a missing file adds nothing. Also the
        open milestones with nothing left in their groups, and `After:` lines that can never be met.
        `holding` is `analyze()`'s: the changes that hold a seed, the open ones and those shipped, which
        hold theirs until close takes the seed out of the register (541)."""
        ideas = [e for e in inbox_entries(home) if not is_nit(e)]
        a["retro_due"] = retro_due(home, cfg)
        a["retro_said"] = record_said(home, a["trunk"], "retro")
        a["register_move"] = record_said(home, a["trunk"], "register")
        # From history alone, never the seeds' text against the code (591 R8, R9).
        a["groom_due"] = groom_due(home, cfg)
        a["unpushed"] = _nudge(home, cfg)
        a["cases_nudge"] = cases_nudge(_cases_report(home, None))
        # Here, not in `analyze()`: `vet` never reads the registers for what comes next.
        a["next_up"] = next_up(home, cfg, a["holding"], date.fromisoformat(a["today"]))
        words = severities(home, cfg)
        # As Next up holds its seed: a fix that has shipped is being built until close retires it.

### Call 66

Command:
    sed -n 17900,17915p scripts/sdlc.py | head -3; grep -n "^def _status_text\|a = analyze(root)" scripts/sdlc.py; python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    def rep(a,b,n=1):
        global s
        assert s.count(a)==n,(a[:80],s.count(a))
        s=s.replace(a,b)
    rep('''def next_up(home: Path, cfg: dict, holding: list[dict], today: date) -> dict:
        """What to work on once the open changes are done, from the main checkout's ideas, nits and
        direction doc, ordered by NEXT_RULES. Read-only, and a missing file adds nothing. Also the
        open milestones with nothing left in their groups, and `After:` lines that can never be met.
        `holding` is `analyze()`'s: the changes that hold a seed, the open ones and those shipped, which
        hold theirs until close takes the seed out of the register (541)."""''','''def next_up(
        home: Path, cfg: dict, holding: list[dict], today: date, reading=_UNREAD
    ) -> dict:
        """What to work on once the open changes are done, from the main checkout's ideas, nits and
        direction doc, ordered by NEXT_RULES. Read-only, and a missing file adds nothing. Also the
        open milestones with nothing left in their groups, and `After:` lines that can never be met.
        `holding` is `analyze()`'s: the changes that hold a seed, the open ones and those shipped, which
        hold theirs until close takes the seed out of the register (541). `reading` is
        `ignore_reading()`'s for `home`, when the caller has it (`analyzed_ignores()`)."""''')
    rep('''    factory, ignored, drafts = seed_context(home)
        # The ids no theme's group may take''','''    factory, ignored, drafts = seed_context(home, reading)
        # The ids no theme's group may take''')
    rep('''    `ignore_reading()`'s for `home`, when the caller has it (671 R7)."""''','''    `ignore_reading()`'s for `home`, when the caller has it (`analyzed_ignores()`)."""''')
    rep('''        "building_ideas": ideas,
            "problems": problems,
        }''','''        "building_ideas": ideas,
            "problems": problems,
            # `ignore_reading()`'s for `root`, for `next_up()` (`analyzed_ignores()`).
            "ignore_reading": reading,
        }


    def analyzed_ignores(a: dict, root: Path, home: Path):
        """`analyze(root)`'s ignore reading (`a`), for a reader of checkout `home`: the same answer
        only when the two are one checkout, since a worktree's `.gitignore` may differ from the main
        checkout's; else `_UNREAD`, and the reader asks git itself (671 R7)."""
        return a["ignore_reading"] if root.resolve() == home.resolve() else _UNREAD''')
    rep('''    found = next_up(home, cfg, analyze(home, today)["holding"], today)''','''    a = analyze(home, today)
        found = next_up(home, cfg, a["holding"], today, a["ignore_reading"])''')
    rep('''        found = next_up(home, cfg, a["holding"], date.fromisoformat(a["today"]))
            product = product_doc(home, cfg)''','''        found = next_up(
                home, cfg, a["holding"], date.fromisoformat(a["today"]), analyzed_ignores(a, root, home)
            )
            product = product_doc(home, cfg)''')
    rep('''    a["next_up"] = next_up(home, cfg, a["holding"], date.fromisoformat(a["today"]))''','''    a["next_up"] = next_up(
            home, cfg, a["holding"], date.fromisoformat(a["today"]), analyzed_ignores(a, root, home)
        )''')
    open(p,'w').write(s)
    p='scripts/board.py'
    s=open(p).read()
    rep('''        found = sdlc.next_up(home, cfg, a["holding"], date.fromisoformat(a["today"]))''','''        found = sdlc.next_up(
                home, cfg, a["holding"], date.fromisoformat(a["today"]),
                sdlc.analyzed_ignores(a, root, home),
            )  # fmt: skip''')
    open(p,'w').write(s)
    EOF
    grep -n 'a\["next_up"\] = next_up' -B40 scripts/sdlc.py | grep "def \|root" | head
Exit: 0
Stages: 0 0 0
Output:
            entry = proposed.get(name) if rec["kind"] == "shipped" else None
            rec["proposal"] = proposal_said(name, entry, rec.get("behind"), said_now.get(name))
            # A shipped change whose landing stopped waits on the person, as on the board. At
    17774:    a = analyze(root)
    17973:    a = analyze(root)
    17944-        rec["held"] = run_records.held(Path(root, rec["dir"])) if holding else None
    17946-            run_records.held_approves(Path(root, rec["dir"])) if rec["held"] else None

### Call 67

Command:
    grep -n "^def _status_lines\|^def _status_report\|^def _text_status\|_status_text\|^def .*a: dict" scripts/sdlc.py | head; awk 'NR>=17880 && NR<=17960 && /^def /{print NR": "$0}' scripts/sdlc.py
Exit: 0
Output:
    725:def _apply_config(cfg: dict, data: dict) -> list[str]:
    2756:def is_building(idea: dict) -> bool:
    3163:def analyzed_ignores(a: dict, root: Path, home: Path):
    4622:def _status_lines(checkout: Path) -> set[str]:
    5503:def _replace_json(common: Path, path: Path, data: dict) -> None:
    17267:def _print_units(rel: dict, a: dict, in_flight: list) -> None:
    17294:def _not_due(due: dict, a: dict) -> str:
    17322:def _by_state(a: dict) -> dict[str, tuple[list[dict], list[dict]]]:
    17339:def _change_lines(rec: dict, a: dict) -> list[str]:
    17415:def _close_line(rec: dict, a: dict) -> str:

### Call 68

Command:
    cat >> tests/test_git_reads.py <<'EOF'


    @pytest.mark.portable
    def test_status_asks_check_ignore_once_from_the_main_checkout(tmp_path, capsys, monkeypatch):
        """671 R7: an in-process `status` from the main checkout asks `check-ignore` once, `next_up()`
        taking `analyze()`'s answer; from a change's worktree, whose `.gitignore` may differ, twice."""
        root = _repo(tmp_path)
        tree = _change(root, "001-aa")
        for where, want in ((root, 1), (tree, 2)):
            monkeypatch.chdir(where)
            monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
            calls = git_calls(monkeypatch)
            sdlc.main()
            capsys.readouterr()
            assert len(_ignores(calls)) == want, (where, _ignores(calls))
    EOF
    uv run --group dev pytest tests/test_git_reads.py -q -k "check_ignore" 2>&1 | grep -E "^E   +(assert|Attr|Type|Name)|passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    8 passed, 23 deselected in 1.22s

### Call 69

Command:
    uv run --group dev pytest tests/test_git_reads.py -q -k "check_ignore" 2>&1 | grep -E "^E   +(assert)|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert (False is True)
    E           assert 2 == 1
    2 failed, 6 passed, 23 deselected in 1.43s

### Call 70

Command:
    python3 - <<'EOF'
    p='tests/test_next_up.py'
    s=open(p).read()
    a='''    monkeypatch.setattr(sdlc, "work_ignored", lambda home: True)'''
    assert s.count(a)==2
    s=s.replace(a,'''    monkeypatch.setattr(sdlc, "ignore_reading", lambda home, errors=None: (True, []))''')
    open(p,'w').write(s)
    p='tests/test_folder_ignores.py'
    s=open(p).read()
    a='''    # The reports say nothing on None, as they do for `work_ignored()`.
        assert not'''
    b='''    # The reports say nothing on None, the whole folder's answer included.
        monkeypatch.setattr(sdlc, "ignore_reading", lambda home, errors=None: (None, None))
        assert not'''
    assert a in s
    s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_git_reads.py tests/test_next_up.py tests/test_folder_ignores.py tests/test_readiness.py tests/test_board.py -q 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 95%]
    .....................................                                    [100%]
    814 passed, 87 skipped in 110.76s (0:01:50)

### Call 71

Command:
    grep -n '"worktree", "list"' scripts/sdlc.py scripts/board.py; for f in worktrees _checkouts _change_trees change_dirs rebasing_branches ready_to_close held_by_rebase; do n=$(grep -n "^def $f(" scripts/sdlc.py | cut -d: -f1); sed -n "${n},$((n+45))p" scripts/sdlc.py | awk 'NR==1 || !/^def /{print} NR>1 && /^def /{exit}'; echo ====; done
Exit: 0
Output:
        """Shipped or dropped changes a stopped rebase holds (a landing's, on a conflict its builder
        resolves), shaped as `ready_to_close()`'s: their worktree's HEAD is detached, so it can't see
        them, and the board keeps their cards (`rebasing_branches()`). Read-only."""
        trees = _change_trees(root)
        held = rebasing_branches(root, trees)
        out = []
        for tree, branch in trees:
            m = DIR_RE.match(branch)
            if branch not in held or not m:
                continue
            kind = _stage(work_dir(tree) / branch)
            if kind in ("shipped", "dropped"):
                out.append(
                    {"id": m.group(1), "slug": m.group(2), "branch": branch, "worktree": str(tree),
                     "kind": kind}
                )  # fmt: skip
        return out


    ====

### Call 72

Command:
    sed -n 4810,4835p scripts/sdlc.py; for f in _highest _worktree_highest next_id remote_changes _one_change _open_claims _nit_claims; do n=$(grep -n "^def $f(" scripts/sdlc.py | cut -d: -f1); sed -n "${n},$((n+40))p" scripts/sdlc.py | awk 'NR==1 || !/^(def |@|[A-Z_]+ =)/{print} NR>1 && /^(def |@|[A-Z_]+ =)/{exit}'; echo ====; done
Exit: 0
Output:
    # (`NIT_SECTIONS`, `TAKEN_RE`, `LIST_ITEM_RE`, `taken_lines()`, its `_section()` as
    # `_nit_section()`), read by `inbox-commit` before it retires a nit; `tests/test_land.py` pins them.
    ====
    def _nit_claims(home: Path, ids: list[str]) -> dict[str, str]:
        """Each of the nits `ids` an open change takes in, to the first such change's folder name: by
        id on a `Nits taken in:` line (`nits_taken_in()`), or on a `Retire <id>:` line of its
        `entries.md` (`held_entries()`). A dropped change claims nothing."""
        claims: dict[str, str] = {}
        for p in change_dirs(home):
            if load_change(p, home)["stage"] == "dropped":
                continue
            held = p / ENTRIES
            text = held.read_text(encoding="utf-8") if held.is_file() else ""
            retiring = [i for i, _ in held_entries(text)["retire"] if i in ids]
            for i in [*nits_taken_in(p, ids), *retiring]:
                claims.setdefault(i, p.name)
        return claims


    ====

### Call 73

Command:
    cat >> tests/test_git_reads.py <<'EOF'


    def _three_changes(root: Path) -> list[Path]:
        """Two change worktrees, and a third stopped mid-rebase (its HEAD detached)."""
        trees = [_change(root, name) for name in ("001-aa", "002-bb")]
        stopped = _change(root, "003-cc", {"a.txt": "cc\n"})
        (root / "a.txt").write_text("main\n", encoding="utf-8", newline="\n")
        _git(root, "commit", "-q", "-am", "main edits a")
        rebase = subprocess.run(
            ["git", "-C", str(stopped), "rebase", "-q", "main"], capture_output=True, encoding="utf-8"
        )
        assert rebase.returncode != 0 and _git(stopped, "branch", "--show-current") == "", rebase
        return [*trees, stopped]


    @pytest.mark.portable
    @pytest.mark.parametrize("command", ["preflight", "status", "status --json", "board", "next_id"])
    def test_each_command_lists_the_worktrees_once(tmp_path, capsys, monkeypatch, command) -> None:
        """671 R8: `preflight`, `status` in text and with `--json`, one board `state()` and
        `next_id()` (inside `claim()`'s lock) each start one `git worktree list --porcelain`, in a
        layout with two change worktrees and a third stopped mid-rebase."""
        root = _repo(tmp_path)
        _three_changes(root)
        monkeypatch.chdir(root)
        board = sdlc._load_board()
        run = {
            "preflight": lambda: sdlc.cmd_preflight(root, "001"),
            "status": lambda: sdlc.cli_status(root, root, types.SimpleNamespace(all=False, json=False)),
            "status --json": lambda: sdlc.cli_status(
                root, root, types.SimpleNamespace(all=False, json=True)
            ),
            "board": lambda: board.state(root),
            "next_id": lambda: sdlc.next_id(root),
        }[command]
        calls = git_calls(monkeypatch)
        run()
        capsys.readouterr()
        listings = _counted(calls, "worktree", "list", "--porcelain")
        assert len(listings) == 1, len(listings)
    EOF
    uv run --group dev pytest tests/test_git_reads.py -q -k "lists_the_worktrees_once" 2>&1 | grep -E "^E   +(assert|Attr|Type|Name)|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert 2 == 1
    E       assert 5 == 1
    E       assert 4 == 1
    E       assert 5 == 1
    E       assert 2 == 1
    5 failed, 31 deselected in 1.32s

### Call 74

Command:
    grep -n 'setattr(\s*sdlc,\s*"\(worktrees\|_checkouts\|_change_trees\|change_dirs\|_used\|rebasing_branches\|ready_to_close\|held_by_rebase\|analyze\|remote_changes\|_one_change\|_open_claims\|_nit_claims\|_highest\|_worktree_highest\|next_id\|_nits_report\|last_touched\|_park_deadline_at\|_machine_at\|machine_use\)"' tests/*.py | awk -F: '{print $1": "$3}' | sort | uniq -c | sort -rn | head -40; grep -rn 'sdlc\.\(worktrees\|change_dirs\|_change_trees\|rebasing_branches\|_checkouts\)\b' tests/*.py | grep setattr | head
Exit: 0
Stages: 0 1 0
Output:
       2 tests/test_sdlc.py:     monkeypatch.setattr(sdlc, "next_id", slow)
       2 tests/test_evals.py:     monkeypatch.setattr(sdlc, "_one_change", lambda root, ident
       2 tests/test_config_resolution.py:     monkeypatch.setattr(sdlc, "_used", lambda root
       1 tests/test_sdlc.py:     monkeypatch.setattr(sdlc, "worktrees", lambda root
       1 tests/test_sdlc.py:     monkeypatch.setattr(sdlc, "_change_trees", trees)
       1 tests/test_board.py:     monkeypatch.setattr(sdlc, "last_touched", lambda root, rec, trunk

### Call 75

Command:
    grep -n "setattr" tests/*.py | grep -E '"(worktrees|_checkouts|_change_trees|change_dirs|_used|rebasing_branches|ready_to_close|held_by_rebase|analyze|remote_changes|_one_change|_open_claims|_nit_claims|_highest|_worktree_highest|next_id|_nits_report|last_touched|_park_deadline_at|_machine_at|machine_use|seed_context|next_up)"' | grep -v "^tests/test_evals.py\|setattr(sdlc," | head -20; sed -n 3505,3530p tests/test_sdlc.py; sed -n 480,497p tests/test_config_resolution.py
Exit: 0
Output:
    def test_by_state_places_a_record_without_a_column_as_column_does(stage: str, mode: str) -> None:
        """169 R14: a record read without a `column` sits where `column()` puts it: one rule."""
        (tmp_path / ".sdlc" / "templates" / "intent.md").write_text(
            "---\nid: NNN\nslug: SLUG\ntier: 1\nstage: plan\ncreated: YYYY-MM-DD\n"
            "updated: YYYY-MM-DD\n---\n\n# NNN — TITLE\n\nHOST PROMPT\n",
            encoding="utf-8",
        )
        monkeypatch.setattr(sdlc, "_used", lambda root: [])
        assert sdlc.cmd_new(tmp_path, "thing", 1, None) == 0
        written = (tmp_path / ".sdlc" / "work" / "001-thing" / "intent.md").read_text(encoding="utf-8")
        assert "HOST PROMPT" in written and "# 001 — thing" in written
        assert "(host template)" in capsys.readouterr().out


    def test_new_falls_back_to_the_plugin_template(tmp_path: Path, capsys, monkeypatch):
        monkeypatch.setattr(sdlc, "_used", lambda root: [])
        assert sdlc.cmd_new(tmp_path, "thing", 2, None) == 0
        for name in ("intent.md", "spec.md", "plan.md"):
            assert (tmp_path / ".sdlc" / "work" / "001-thing" / name).is_file()
        assert "(plugin template)" in capsys.readouterr().out

### Call 76

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    def rep(a,b,n=1):
        global s
        assert s.count(a)==n,(a[:90],s.count(a))
        s=s.replace(a,b)
    rep('''def worktrees(root: Path) -> list[tuple[Path, str]]:
        """(path, branch) for every checkout of this repo with a branch out, the main one included."""
        out = _git(root, "worktree", "list", "--porcelain") or ""
        found: list[tuple[Path, str]] = []
        path: Path | None = None
        for line in out.splitlines():
            if line.startswith("worktree "):
                path = Path(line[len("worktree ") :])
            elif line.startswith("branch refs/heads/") and path is not None:
                found.append((path, line[len("branch refs/heads/") :]))
        return found''','''def worktrees(root: Path, listed=_UNREAD) -> list[tuple[Path, str]]:
        """(path, branch) for every checkout of this repo with a branch out, the main one included:
        `_checkouts()`'s, or `listed`, the list it gave a caller that holds it (671 R8)."""
        return [(t, b) for t, b in (_checkouts(root) if listed is _UNREAD else listed) if b]''')
    rep('''def _checkouts(root: Path) -> list[tuple[Path, str | None]]:
        """(path, branch) for every checkout of this repo, from one `worktree list`: the branch it has
        out, or None for one with no `branch` line (a detached HEAD, a rebase under way)."""''','''def _checkouts(root: Path) -> list[tuple[Path, str | None]]:
        """(path, branch) for every checkout of this repo, from one `worktree list`: the branch it has
        out, or None for one with no `branch` line (a detached HEAD, a rebase under way). The one
        parser of the listing; a command reads it once and hands it down as `listed` (671 R8). Its
        paths are absolute, the same from any checkout of the repo."""''')
    rep('''def _change_trees(root: Path) -> list[tuple[Path, str]]:
        """(worktree, branch) for each change's checkout, one stopped mid-rebase included: read from
        one `worktree list` (385 R8), a rebase probed for only where no branch is out, since a
        checkout with one is never mid-rebase. Those on a branch first, as git lists them."""
        listed = _checkouts(root)''','''def _change_trees(root: Path, listed=_UNREAD) -> list[tuple[Path, str]]:
        """(worktree, branch) for each change's checkout, one stopped mid-rebase included: read from
        one `worktree list` (385 R8), `listed` when the caller holds it, a rebase probed for only
        where no branch is out, since a checkout with one is never mid-rebase. Those on a branch
        first, as git lists them."""
        listed = _checkouts(root) if listed is _UNREAD else listed''')
    rep('''def change_dirs(root: Path) -> list[Path]:''','''def change_dirs(root: Path, listed=_UNREAD) -> list[Path]:''')
    rep('''    was made, and those copies would read as the same change twice. A name found twice counts
        once, the copy on its own branch winning. Skips non-conforming names."""''','''    was made, and those copies would read as the same change twice. A name found twice counts
        once, the copy on its own branch winning. Skips non-conforming names. `listed` is
        `_checkouts()`'s, when the caller holds it."""''')
    rep('''    for tree, branch in _change_trees(root):
            own = work_dir(tree) / branch''','''    for tree, branch in _change_trees(root, listed):
            own = work_dir(tree) / branch''')
    rep('''def _used(root: Path) -> list[tuple[str, str]]:
        """(id, slug) of every change any checkout holds (`change_dirs`): what `new` checks a slug
        against, and one of what `next_id` counts."""
        return [m.groups() for p in change_dirs(root) if (m := DIR_RE.match(p.name))]''','''def _used(root: Path, listed=_UNREAD) -> list[tuple[str, str]]:
        """(id, slug) of every change any checkout holds (`change_dirs`): what `new` checks a slug
        against, and one of what `next_id` counts."""
        return [m.groups() for p in change_dirs(root, listed) if (m := DIR_RE.match(p.name))]''')
    rep('''def rebasing_branches(root: Path, trees: list[tuple[Path, str]] | None = None) -> set[str]:
        """The branches a rebase is stopped on: it detaches the worktree's HEAD, so `worktrees()` no
        longer names them, and `_change_trees()` reads each from the rebase's own record. `trees` is
        that list when the caller already has it."""
        trees = _change_trees(root) if trees is None else trees
        return {b for _, b in trees} - {b for _, b in worktrees(root)}''','''def rebasing_branches(
        root: Path, trees: list[tuple[Path, str]] | None = None, listed=_UNREAD
    ) -> set[str]:
        """The branches a rebase is stopped on: it detaches the worktree's HEAD, so `worktrees()` no
        longer names them, and `_change_trees()` reads each from the rebase's own record. `trees` is
        that list when the caller already has it, and `listed` `_checkouts()`'s."""
        listed = _checkouts(root) if listed is _UNREAD else listed
        trees = _change_trees(root, listed) if trees is None else trees
        return {b for _, b in trees} - {b for _, b in worktrees(root, listed)}''')
    rep('''def ready_to_close(root: Path) -> list[dict]:
        """Worktrees whose change is shipped or dropped but still standing: what /sdlc:close is for.
        Read-only.''','''def ready_to_close(root: Path, listed=_UNREAD) -> list[dict]:
        """Worktrees whose change is shipped or dropped but still standing: what /sdlc:close is for.
        Read-only. `listed` is `_checkouts()`'s, when the caller holds it.''')
    rep('''    for tree, branch in worktrees(root):
            m = DIR_RE.match(branch)
            if not m or tree.resolve() == main.resolve():''','''    for tree, branch in worktrees(root, listed):
            m = DIR_RE.match(branch)
            if not m or tree.resolve() == main.resolve():''')
    rep('''def held_by_rebase(root: Path) -> list[dict]:
        """Shipped or dropped changes a stopped rebase holds (a landing's, on a conflict its builder
        resolves), shaped as `ready_to_close()`'s: their worktree's HEAD is detached, so it can't see
        them, and the board keeps their cards (`rebasing_branches()`). Read-only."""
        trees = _change_trees(root)
        held = rebasing_branches(root, trees)''','''def held_by_rebase(root: Path, listed=_UNREAD) -> list[dict]:
        """Shipped or dropped changes a stopped rebase holds (a landing's, on a conflict its builder
        resolves), shaped as `ready_to_close()`'s: their worktree's HEAD is detached, so it can't see
        them, and the board keeps their cards (`rebasing_branches()`). Read-only. `listed` is
        `_checkouts()`'s, when the caller holds it."""
        listed = _checkouts(root) if listed is _UNREAD else listed
        trees = _change_trees(root, listed)
        held = rebasing_branches(root, trees, listed)''')
    rep('''def remote_changes(home: Path, cfg: dict) -> list[str]:''','''def remote_changes(home: Path, cfg: dict, listed=_UNREAD) -> list[str]:''')
    rep('''    refs, so as fresh as the last fetch; [] with no base branch, which can't say what is closed."""''','''    refs, so as fresh as the last fetch; [] with no base branch, which can't say what is closed.
        `listed` is `_checkouts()`'s, when the caller holds it."""''')
    rep('''    here = {branch for _, branch in _change_trees(home)}''','''    here = {branch for _, branch in _change_trees(home, listed)}''')
    rep('''def _one_change(root: Path, ident: str) -> Path | None:
        """The change folder `ident` names, in whichever checkout holds it; None, with the reason
        printed, when it names none or several."""
        matches = [p for p in change_dirs(root) if names_change(p.name, ident)]''','''def _one_change(root: Path, ident: str, listed=_UNREAD) -> Path | None:
        """The change folder `ident` names, in whichever checkout holds it; None, with the reason
        printed, when it names none or several. `listed` is `_checkouts()`'s, when the caller holds
        it."""
        matches = [p for p in change_dirs(root, listed) if names_change(p.name, ident)]''')
    rep('''def _open_claims(home: Path) -> list[tuple[str, str]]:''','''def _open_claims(home: Path, listed=_UNREAD) -> list[tuple[str, str]]:''')
    rep('''    entries until close retires them; a dropped change claims nothing, so its seed is open again
        with no edit."""
        claims = []
        for p in change_dirs(home):''','''    entries until close retires them; a dropped change claims nothing, so its seed is open again
        with no edit. `listed` is `_checkouts()`'s, when the caller holds it."""
        claims = []
        for p in change_dirs(home, listed):''')
    rep('''def _nit_claims(home: Path, ids: list[str]) -> dict[str, str]:
        """Each of the nits `ids` an open change takes in, to the first such change's folder name: by
        id on a `Nits taken in:` line (`nits_taken_in()`), or on a `Retire <id>:` line of its
        `entries.md` (`held_entries()`). A dropped change claims nothing."""
        claims: dict[str, str] = {}
        for p in change_dirs(home):''','''def _nit_claims(home: Path, ids: list[str], listed=_UNREAD) -> dict[str, str]:
        """Each of the nits `ids` an open change takes in, to the first such change's folder name: by
        id on a `Nits taken in:` line (`nits_taken_in()`), or on a `Retire <id>:` line of its
        `entries.md` (`held_entries()`). A dropped change claims nothing. `listed` is
        `_checkouts()`'s, when the caller holds it."""
        claims: dict[str, str] = {}
        for p in change_dirs(home, listed):''')
    rep('''def _highest(home: Path) -> int:
        return max((int(nid) for nid, _ in _used(home)), default=0)''','''def _highest(home: Path, listed=_UNREAD) -> int:
        return max((int(nid) for nid, _ in _used(home, listed)), default=0)''')
    rep('''def _worktree_highest(home: Path) -> int:''','''def _worktree_highest(home: Path, listed=_UNREAD) -> int:''')
    rep('''    next `new` would land on it again. 0 outside git."""
        names = [b for _, b in worktrees(home)]''','''    next `new` would land on it again. 0 outside git. `listed` is `_checkouts()`'s, when the
        caller holds it."""
        names = [b for _, b in worktrees(home, listed)]''')
    rep('''    numbering from 001 would collide with every change already closed."""
        last = read_last_id(home)
        seeds = [last or 0, _highest(home), _worktree_highest(home)]''','''    numbering from 001 would collide with every change already closed. One `worktree list` serves
        both counts, read here, under `claim()`'s lock (671 R8)."""
        last = read_last_id(home)
        listed = _checkouts(home)
        seeds = [last or 0, _highest(home, listed), _worktree_highest(home, listed)]''')
    # nits report
    rep('''def _nits_report(
        root: Path, path: Path | None, touching: list[str] | None, found=_UNREAD
    ) -> dict | None:''','''def _nits_report(
        root: Path, path: Path | None, touching: list[str] | None, found=_UNREAD, listed=_UNREAD
    ) -> dict | None:''')
    rep('''    the `touching` paths do, or all.''','''    the `touching` paths do, or all. `listed` is `_checkouts()`'s, when the caller holds it.''')
    rep('''    claims = _open_claims(main_root(root))
        taken = _nit_claims(main_root(root), [n["id"] for n in nits]) if nits else {}''','''    if nits and listed is _UNREAD:
            listed = _checkouts(root)
        claims = _open_claims(main_root(root), listed)
        taken = _nit_claims(main_root(root), [n["id"] for n in nits], listed) if nits else {}''')
    # preflight
    rep('''    after printing every part."""
        path = _one_change(root, ident)
        if path is None:
            return 1
        home = main_root(root)
        rec = load_change(path, home)''','''    after printing every part."""
        listed = _checkouts(root)
        path = _one_change(root, ident, listed)
        if path is None:
            return 1
        home = main_root(root)
        rec = load_change(path, home)''')
    rep('''        "nits": _nits_report(root, path, None, found),''','''        "nits": _nits_report(root, path, None, found, listed),''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_git_reads.py -q -k "lists_the_worktrees_once" 2>&1 | grep -E "^E   +(assert|Attr|Type|Name)|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert 4 == 1
    E       assert 3 == 1
    E       assert 4 == 1
    3 failed, 2 passed, 31 deselected in 1.34s

### Call 77

Command:
    cat > /tmp/671_trace.py <<'EOF'
    import sys, subprocess, traceback, types, importlib.util
    from pathlib import Path
    sys.path.insert(0, "tests")
    import test_git_reads as t
    sdlc = t.sdlc
    import tempfile
    tmp = Path(tempfile.mkdtemp())
    root = t._repo(tmp)
    t._three_changes(root)
    import os; os.chdir(root)
    real = subprocess.run
    def run(argv, *a, **k):
        if isinstance(argv, list) and "worktree" in argv and "list" in argv:
            st = [f"{f.name}:{f.lineno}" for f in traceback.extract_stack()[:-1] if "sdlc.py" in f.filename or "board.py" in f.filename]
            print("LIST", " <- ".join(reversed(st[-6:])), file=sys.stderr)
        return real(argv, *a, **k)
    subprocess.run = run
    which = sys.argv[1]
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        if which == "status":
            sdlc.cli_status(root, root, types.SimpleNamespace(all=False, json=False))
        elif which == "json":
            sdlc.cli_status(root, root, types.SimpleNamespace(all=False, json=True))
        else:
            sdlc._load_board().state(root)
    EOF
    for w in status json board; do echo "== $w"; uv run --group dev python /tmp/671_trace.py $w 2>&1 | grep LIST; done
Exit: 0
Output:
    == status
    LIST _git:1282 <- _checkouts:8557 <- _change_trees:8570 <- change_dirs:1618 <- analyze:2950 <- cli_status:17798
    LIST _git:1282 <- _checkouts:8557 <- worktrees:8253 <- ready_to_close:8279 <- cli_status:17827
    LIST _git:1282 <- _checkouts:8557 <- held_by_rebase:8297 <- cli_status:17827
    LIST _git:1282 <- _checkouts:8557 <- _change_trees:8570 <- remote_changes:3657 <- cli_status:17831
    == json
    LIST _git:1282 <- _checkouts:8557 <- _change_trees:8570 <- change_dirs:1618 <- analyze:2950 <- cli_status:17798
    LIST _git:1282 <- _checkouts:8557 <- worktrees:8253 <- ready_to_close:8279 <- cli_status:17816
    LIST _git:1282 <- _checkouts:8557 <- held_by_rebase:8297 <- cli_status:17816
    == board
    LIST _git:1282 <- _checkouts:8557 <- rebasing_branches:9510 <- state:203 <- reading:188
    LIST _git:1282 <- _checkouts:8557 <- worktrees:8253 <- ready_to_close:8279 <- _on_board:546 <- state:206
    LIST _git:1282 <- _checkouts:8557 <- _change_trees:8570 <- change_dirs:1618 <- _on_board:548 <- state:206
    LIST _git:1282 <- _checkouts:8557 <- _change_trees:8570 <- change_dirs:1618 <- analyze:2950 <- register:333

### Call 78

Command:
    sed -n 17795,17835p scripts/sdlc.py; sed -n 180,215p scripts/board.py; sed -n 322,336p scripts/board.py; sed -n 538,570p scripts/board.py
Exit: 0
Output:
    def _issue_base(home: Path, cfg: dict) -> str | None:
        """`https://github.com/<owner>/<repo>/issues/` when changes take their GitHub issue's number,
        read from the remote's URL by the tracker, which knows an SSH alias of GitHub's (547): nothing
        records an issue's link, and no call to the network is made for one. A URL is asked about once,
        so a changed `~/.ssh/config` shows once the board restarts."""
        try:
            if sdlc.ids_mode(home, cfg) != "github":
                return None
        except Exception:
            return None
        url = sdlc._git(home, "remote", "get-url", cfg["release"]["remote"] or "origin") or ""
        if url not in _ISSUES:
            found = sdlc.tracker(home, cfg)
            _ISSUES[url] = found.issues_url(url) if hasattr(found, "issues_url") else None
        return _ISSUES[url]


    def _entry(
        root: Path,
        home: Path,

### Call 79

Command:
    sed -n 215,262p scripts/board.py; grep -n "register(root\|_on_board(" scripts/board.py tests/test_board.py | head
Exit: 0
Stages: 0 0
Output:
                args = (key, found, entries, held)
                threading.Thread(target=_read_pulls, args=args, daemon=True).start()
        return {name: reading.shown(entry, held.get(name)) for name, entry in entries.items()}


    def _read_pulls(key: str, found, entries: dict, held: dict) -> None:
        """Read what is due again and keep it in memory: `pull_readings()`'s one thread."""
        got = held
        try:
            got = sdlc.pr_reading.refresh(found, entries, held)
        finally:
            with _PULLS_LOCK:
    scripts/board.py:206:    folders = _on_board(root, rebasing)
    scripts/board.py:224:        "register": register(root, home, cfg),
    scripts/board.py:322:def register(root: Path, home: Path, cfg: dict) -> dict:
    scripts/board.py:541:def _on_board(root: Path, rebasing: set[str] | None = None) -> list[Path]:
    scripts/board.py:1639:    folders = {f.name: f for f in _on_board(root)}
    tests/test_board.py:693:    _register(root)
    tests/test_board.py:724:    _register(root)
    tests/test_board.py:5490:def _register(root: Path) -> None:

### Call 80

Command:
    grep -n "def _load_board" -A25 scripts/sdlc.py | grep -n "sdlc\|exec_module" | head
Exit: 0
Stages: 0 0 0
Output:
    4:12258-    spec = importlib.util.spec_from_file_location("sdlc_board", PLUGIN_DIR / "scripts" / "board.py")
    6:12260-    spec.loader.exec_module(mod)
    7:12261-    mod.sdlc = _Names(globals())

### Call 81

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    def rep(a,b,n=1):
        global s
        assert s.count(a)==n,(a[:90],s.count(a))
        s=s.replace(a,b)
    rep('''def analyze(root: Path, today: date | None = None) -> dict:
        today = today or date.today()''','''def analyze(root: Path, today: date | None = None, listed=_UNREAD) -> dict:
        """The change folders `root` can see (`change_dirs()`, `listed` `_checkouts()`'s when the
        caller holds it), each read against its tier and stage, and the problems `vet` reports."""
        today = today or date.today()''')
    rep('''    for p in change_dirs(root):
            checkout = checkout_of(p)
            if checkout not in products:''','''    for p in change_dirs(root, listed):
            checkout = checkout_of(p)
            if checkout not in products:''')
    rep('''def cli_status(root: Path, home: Path, args) -> int:
        a = analyze(root)''','''def cli_status(root: Path, home: Path, args) -> int:
        # One `worktree list`, the same from any checkout, for every reader below (671 R8).
        listed = _checkouts(root)
        a = analyze(root, listed=listed)''')
    rep('''        alive = _alive(a, ready_to_close(root) + held_by_rebase(home))''','''        alive = _alive(a, ready_to_close(root, listed) + held_by_rebase(home, listed))''')
    rep('''    a["ready"] = ready_to_close(root) + held_by_rebase(home)''','''    a["ready"] = ready_to_close(root, listed) + held_by_rebase(home, listed)''')
    rep('''    a["on_remote"] = remote_changes(home, load_config(home)[0])''','''    a["on_remote"] = remote_changes(home, load_config(home)[0], listed)''')
    open(p,'w').write(s)
    p='scripts/board.py'
    s=open(p).read()
    rep('''    history = typical_times(home, trunk)
        rebasing = sdlc.rebasing_branches(home)
        # Autopilot's run lock tried once a state read, at the first change it opened (435 R10).
        stall = sdlc._stall_reading(home)
        folders = _on_board(root, rebasing)''','''    history = typical_times(home, trunk)
        # One `worktree list` for the reading, the same from any checkout (671 R8).
        listed = sdlc._checkouts(home)
        rebasing = sdlc.rebasing_branches(home, listed=listed)
        # Autopilot's run lock tried once a state read, at the first change it opened (435 R10).
        stall = sdlc._stall_reading(home)
        folders = _on_board(root, rebasing, listed)''')
    rep('''        "register": register(root, home, cfg),''','''        "register": register(root, home, cfg, listed),''')
    rep('''def register(root: Path, home: Path, cfg: dict) -> dict:''','''def register(root: Path, home: Path, cfg: dict, listed: list | None = None) -> dict:''')
    rep('''    other row, and a draft's lead stays eligible), or None.
        A register that won't read is a `problem`, never a 500."""
        try:
            a = sdlc.analyze(root)''','''    other row, and a draft's lead stays eligible), or None. `listed` is `sdlc._checkouts()`'s,
        when the reading holds it.
        A register that won't read is a `problem`, never a 500."""
        try:
            a = sdlc.analyze(root, listed=sdlc._UNREAD if listed is None else listed)''')
    rep('''def _on_board(root: Path, rebasing: set[str] | None = None) -> list[Path]:
        """The folders the board shows: every open change's, and a shipped or dropped one's while its
        worktree stands, which is what `status` lists under Landing, or while a rebase is stopped
        in it (a landing's, on a conflict its agent resolves), when `ready_to_close()` can't see
        its branch."""
        closing = {r["branch"] for r in sdlc.ready_to_close(root)}
        closing |= sdlc.rebasing_branches(root) if rebasing is None else rebasing
        return [f for f in sdlc.change_dirs(root) if sdlc._stage(f) not in CLOSED or f.name in closing]''','''def _on_board(
        root: Path, rebasing: set[str] | None = None, listed: list | None = None
    ) -> list[Path]:
        """The folders the board shows: every open change's, and a shipped or dropped one's while its
        worktree stands, which is what `status` lists under Landing, or while a rebase is stopped
        in it (a landing's, on a conflict its agent resolves), when `ready_to_close()` can't see
        its branch. `listed` is `sdlc._checkouts()`'s, read here when not given."""
        listed = sdlc._checkouts(root) if listed is None else listed
        closing = {r["branch"] for r in sdlc.ready_to_close(root, listed)}
        closing |= sdlc.rebasing_branches(root, listed=listed) if rebasing is None else rebasing
        folders = sdlc.change_dirs(root, listed)
        return [f for f in folders if sdlc._stage(f) not in CLOSED or f.name in closing]''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_git_reads.py -q -k "lists_the_worktrees_once" 2>&1 | grep -E "^E   +(assert|Attr|Type|Name)|passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    5 passed, 31 deselected in 1.42s

### Call 82

Command:
    python3 - <<'EOF'
    p='tests/test_sdlc.py'
    s=open(p).read()
    a='''    def trees(root: Path) -> list:
            calls.append(root)
            return [(tmp_path / "wt", "030-draft-land")]

        monkeypatch.setattr(sdlc, "_change_trees", trees)
        monkeypatch.setattr(sdlc, "worktrees", lambda root: [])'''
    b='''    def trees(root: Path, listed=None) -> list:
            calls.append(root)
            return [(tmp_path / "wt", "030-draft-land")]

        monkeypatch.setattr(sdlc, "_change_trees", trees)
        monkeypatch.setattr(sdlc, "worktrees", lambda root, listed=None: [])'''
    assert a in s; s=s.replace(a,b); open(p,'w').write(s)
    p='tests/test_config_resolution.py'
    s=open(p).read()
    a='''    monkeypatch.setattr(sdlc, "_used", lambda root: [])'''
    assert s.count(a)==2; s=s.replace(a,'''    monkeypatch.setattr(sdlc, "_used", lambda root, listed=None: [])''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_sdlc.py tests/test_windows.py tests/test_config_resolution.py -q -p no:randomly 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_git_reads.py]
    1 failed, 806 passed in 42.73s

### Call 83

Command:
    uv run --group dev pytest tests/test_windows.py -q -k "portable_test_s_helpers_name_their_encoding and git_reads" 2>&1 | grep -E "^E " | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: test_git_reads.py: a portable test's helper names no encoding at ['_own_layout:752', '_own_layout:756']
    E       assert ['_own_layout...n_layout:756'] == []
    E
    E         Left contains 2 more items, first extra item: '_own_layout:752'
    E         Use -v to get more diff

### Call 84

Command:
    python3 - <<'EOF'
    p='tests/test_git_reads.py'
    s=open(p).read()
    a='''    (root / ".claude-plugin" / "plugin.json").write_text('{"name": "sdlc"}', encoding="utf-8")'''
    b='''    manifest = root / ".claude-plugin" / "plugin.json"
        manifest.write_text('{"name": "sdlc"}', encoding="utf-8", newline="\\n")'''
    assert a in s; s=s.replace(a,b)
    a='''    (root / "evals" / "a-case" / "prompt.md").write_text("Do it.\\n", encoding="utf-8")'''
    b='''    (root / "evals" / "a-case" / "prompt.md").write_text("Do it.\\n", "utf-8", newline="\\n")'''
    assert a in s; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_windows.py -q -k "git_reads" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    2 passed, 392 deselected in 0.11s

### Call 85

Command:
    uv run --group dev pytest tests/test_git_reads.py -q -k "lists_the_worktrees_once" 2>&1 | grep -E "^E   +(assert)|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert 2 == 1
    E       assert 2 == 1
    2 failed, 3 passed, 31 deselected in 1.85s

### Call 86

Command:
    uv run --group dev pytest tests/test_git_reads.py -q -k "lists_the_worktrees_once" 2>&1 | tail -1; grep -n "def _park_deadline_at" -A25 scripts/sdlc.py; grep -n "^def _machine_at" -A34 scripts/sdlc.py
Exit: 0
Output:
    4996-    slots = table.get("slots") if isinstance(table, dict) else None
    4997-    if not isinstance(slots, int) or isinstance(slots, bool) or slots < 1:
    4998-        slots = usable_cores()
    4999-    slots = max(1, slots)
    5000-    weight = run_records.step_weight("gate", slots)
    5001-    commands = (_config_at(home, f"refs/heads/{trunk}") or {}).get("commands", {})
    5002-    wide = all(
    5003-        isinstance(commands.get(key), str) and commands[key].strip()
    5004-        for key in ("round_check", "round_remote")
    5005-    )
    5006-    return {"slots": slots, "gate_weight": weight, "wide": wide}
    5007-
    5008-
    5009-# The minutes a park may last, as `parking.py`'s `_park()` takes `[park] deadline`: its default and
    5010-# its bounds, pinned to it by `tests/test_hand_gate.py`.
    5011-PARK_DEADLINE_DEFAULT = 60
    5012-PARK_MINUTES = (1, 1440)
    5013-
    5014-
    5015-def _park_deadline_at(home: Path, trunk: str) -> int:

### Call 87

Command:
    grep -n "_park_deadline_at(\|_machine_at(\|machine_use(\|last_touched(" scripts/*.py | grep -v "def "; grep -n "^def machine_use" -A30 scripts/sdlc.py
Exit: 0
Output:
    5434-    (598 R9): `agents`,
    5435-    `{used, size}`, the slots live agent holds take inside the agents' room
    5436-    (`run_records.slot_range()`) and its size; and `small`, the same over the wide room, which an
    5437-    agent's `small` command may take where the base branch's round gates run remotely first
    5438-    (`_machine_at()`'s `wide`), else None. Read-only: each hold's lock is opened read-only
    5439-    and never created, as `gate_queue()` tries a ticket's; no slot lock is opened, and no file is
    5440-    removed or written. A dead hold is left for the factory to clear, and not counted."""
    5441-    records = run_records
    5442-    if trunk is None:
    5443-        trunk = load_config(home)[0]["git"]["base"]
    5444-    machine = _machine_at(home, trunk)
    5445-    room = records.slot_range("agent", machine["slots"])
    5446-    wide = records.slot_range("agent", machine["slots"], wide=True)
    5447-    out = {"slots": machine["slots"], "used": 0, "by_kind": {},
    5448-           "by_admission": {"fit": 0, "weight": 0}, "reading": None, "rules": None,
    5449-           "remote_warning": None,
    5450-           "agents": {"used": 0, "size": len(room)},
    5451-           "small": {"used": 0, "size": len(wide)} if machine["wide"] else None}  # fmt: skip
    5452-    where = git_common_dir(home)
    5453-    if not where:

### Call 88

Command:
    sed -n 17770,17790p scripts/sdlc.py; sed -n 17850,17870p scripts/sdlc.py; sed -n 17984,17992p scripts/sdlc.py; grep -n "^def last_touched" -A32 scripts/sdlc.py; sed -n 600,620p scripts/board.py; sed -n 685,705p scripts/board.py; grep -n "^def _entry" -A14 scripts/board.py
Exit: 0
Output:
            )  # fmt: skip
            entry["now"] = datetime.fromtimestamp(now, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
            entry["progress"] = read(
                sdlc.run_records.STEP.as_posix(),
                lambda: _progress(entry, folder, problems, history, now),
    575:def _entry(
    576-    root: Path,
    577-    home: Path,
    578-    folder: Path,
    579-    trunk: str | None,
    580-    issues: str | None,
    581-    now: float,
    582-    history: dict | None = None,
    583-    rebasing: bool = False,
    584-    stall=None,
    585-    pull: dict | None = None,
    586-) -> dict:
    587-    """One change's card. A file that can't be read is a `problems` line, never a crash. `stall`
    588-    is the state read's `sdlc._stall_reading()`, one of its own when none is given; `pull` what
    589-    GitHub says of its pull request, `pull_readings()`'s."""

### Call 89

Command:
    cat >> tests/test_git_reads.py <<'EOF'


    def _reading(command: str, root: Path):
        """One in-process `status`, or one board `state()`, of the checkout `root`."""
        if command == "board":
            board = sdlc._load_board()
            return lambda: board.state(root)
        return lambda: sdlc.cli_status(root, root, types.SimpleNamespace(all=False, json=False))


    @pytest.mark.portable
    @pytest.mark.parametrize("command", ["status", "board"])
    def test_the_base_factory_toml_is_shown_once_a_reading(tmp_path, capsys, monkeypatch, command):
        """671 R9: one `status` run, and one board `state()` with two cards at `build`, each show the
        base branch's `.sdlc/factory.toml` once, its text read by the park deadline and the machine's
        budget alike."""
        root = _repo(tmp_path)
        _toml(root, "[park]\ndeadline = 30\n")
        for name in ("001-aa", "002-bb"):
            tree = _change(root, name)
            intent = INTENT.replace("id: 001", f"id: {name[:3]}").replace("slug: aa", f"slug: {name[4:]}")
            (tree / ".sdlc" / "work" / name / "intent.md").write_text(intent, "utf-8", newline="\n")
            _git(tree, "commit", "-q", "-am", "intent")
        monkeypatch.chdir(root)
        run = _reading(command, root)
        calls = git_calls(monkeypatch)
        run()
        capsys.readouterr()
        shown = _counted(calls, "show", "refs/heads/main:.sdlc/factory.toml")
        assert len(shown) == 1, shown


    @pytest.mark.portable
    @pytest.mark.parametrize("command", ["status", "board"])
    def test_a_checkout_s_status_is_read_once_a_reading(tmp_path, capsys, monkeypatch, command):
        """671 R10: two open changes whose folders are in the main checkout cost one `git status` of
        it, in one `status` run and in one board `state()`, each keeping the `touched_ago` and `quiet`
        it had."""
        root = _repo(tmp_path)
        for n, name in enumerate(("001-aa", "002-bb"), start=1):
            folder = root / ".sdlc" / "work" / name
            folder.mkdir()
            intent = INTENT.replace("id: 001", f"id: 00{n}").replace("slug: aa", f"slug: {name[4:]}")
            (folder / "intent.md").write_text(intent, encoding="utf-8", newline="\n")
        monkeypatch.chdir(root)
        run = _reading(command, root)
        calls = git_calls(monkeypatch)
        run()
        out = capsys.readouterr().out
        statuses = [c for c in calls if "status" in c and "--porcelain" in c and "-z" in c
                    and Path(c[c.index("-C") + 1]).resolve() == root.resolve()]  # fmt: skip
        assert len(statuses) == 1, statuses
        if command == "status":
            assert "001-aa" in out and "002-bb" in out
    EOF
    uv run --group dev pytest tests/test_git_reads.py -q -k "shown_once_a_reading or read_once_a_reading" 2>&1 | grep -E "^E   +(assert|Attr|Type|Name)|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert 2 == 1
    E       assert 2 == 1
    E       assert 2 == 1
    3 failed, 1 passed, 36 deselected in 0.75s

### Call 90

Command:
    uv run --group dev pytest tests/test_git_reads.py -q -k "shown_once_a_reading or read_once_a_reading" 2>&1 | grep -E "PASS|FAIL|passed"; uv run --group dev pytest tests/test_git_reads.py -q -rA -k "shown_once_a_reading" 2>&1 | grep -E "PASSED|FAILED"
Exit: 0
Stages: 1 0
Output:
    =================================== FAILURES ===================================
    FAILED tests/test_git_reads.py::test_the_base_factory_toml_is_shown_once_a_reading[status]
    FAILED tests/test_git_reads.py::test_a_checkout_s_status_is_read_once_a_reading[status]
    FAILED tests/test_git_reads.py::test_a_checkout_s_status_is_read_once_a_reading[board]
    3 failed, 1 passed, 36 deselected in 0.75s
    PASSED tests/test_git_reads.py::test_the_base_factory_toml_is_shown_once_a_reading[board]
    FAILED tests/test_git_reads.py::test_the_base_factory_toml_is_shown_once_a_reading[status]

### Call 91

Command:
    sed -n 640,700p scripts/board.py | grep -n "if \|def \|parked\|mode" | head -20
Exit: 0
Stages: 0 0 0
Output:
    5:        if rec["stage"] == "shipped" else None,
    10:    entry["opened_ago"] = None if opened is None else round(now - opened)
    13:        True if touched is None
    14:        else entry["touched_ago"] if entry["touched_ago"] > sdlc.QUIET_HOURS * 3600 else None
    16:    # Its size at a glance (455 R15): tier, requirements, review depth and builder model.
    17:    entry["size"] = read("its size", lambda: _size(folder, rec, entry["mode"] == "factory"),
    19:                          "model": None, "effort": None})  # fmt: skip
    20:    if entry["mode"] == "manual" or rec["stage"] == "test":
    32:    ledger = where / sdlc.run_records.RECORDS_LEDGER if where else None
    33:    if entry["mode"] == "factory":
    38:            if rec["stage"] == "build"
    45:            if entry["stopped"]
    51:            if rec["stage"] == "build"
    56:        entry["parked"] = (
    60:            if rec["stage"] == "build"

### Call 92

Command:
    grep -n "^def run_mode" -A12 scripts/sdlc.py scripts/run_records.py | head -20
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:9310:def run_mode(folder: Path) -> str:
    scripts/sdlc.py-9311-    """How a change is built, as `status`, `status --json` and the board read it (443): `factory`
    scripts/sdlc.py-9312-    while its folder holds a run's `runs/`, else `manual`. The one rule, so the three never
    scripts/sdlc.py-9313-    disagree on what `stalled_of()` and `column()` read."""
    scripts/sdlc.py-9314-    return "factory" if (folder / "runs").is_dir() else "manual"
    scripts/sdlc.py-9315-
    scripts/sdlc.py-9316-
    scripts/sdlc.py-9317-def stalled_of(rec: dict) -> dict | None:
    scripts/sdlc.py-9318-    """A factory change left idle at a step only its supervisor takes (435 R9), from fields
    scripts/sdlc.py-9319-    already read: `stage`, `mode`, `id`, `owed` (`run_records.owed()`), `live`
    scripts/sdlc.py-9320-    (`busy_held()`), `opened_by`, `autopilot_held` and `now` (the caller's clock, as a stamp).
    scripts/sdlc.py-9321-    `{step, round, since, by, command}` only at `build`, for a factory run whose owed record says
    scripts/sdlc.py-9322-    the step is the supervisor's, with nothing running on it (`live` false, never unknown), past

### Call 93

Command:
    python3 - <<'EOF'
    p='tests/test_git_reads.py'
    s=open(p).read()
    a='''        (tree / ".sdlc" / "work" / name / "intent.md").write_text(intent, "utf-8", newline="\\n")
            _git(tree, "commit", "-q", "-am", "intent")
        monkeypatch.chdir(root)
        run = _reading(command, root)'''
    b='''        (tree / ".sdlc" / "work" / name / "intent.md").write_text(intent, "utf-8", newline="\\n")
            (tree / ".sdlc" / "work" / name / "runs").mkdir()
            _git(tree, "commit", "-q", "-am", "intent")
        monkeypatch.chdir(root)
        run = _reading(command, root)'''
    assert a in s; s=s.replace(a,b)
    a='''    """671 R9: one `status` run, and one board `state()` with two cards at `build`, each show the
        base branch's `.sdlc/factory.toml` once, its text read by the park deadline and the machine's
        budget alike."""'''
    b='''    """671 R9: one `status` run, and one board `state()` with two factory cards at `build`, each
        show the base branch's `.sdlc/factory.toml` once, its text read by the park deadline and the
        machine's budget alike."""'''
    assert a in s; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_git_reads.py -q -rA -k "shown_once_a_reading" 2>&1 | grep -E "PASSED|FAILED|^E   +assert"
Exit: 0
Stages: 1 0
Output:
    E       assert 2 == 1
    E       assert 3 == 1
    FAILED tests/test_git_reads.py::test_the_base_factory_toml_is_shown_once_a_reading[status]
    FAILED tests/test_git_reads.py::test_the_base_factory_toml_is_shown_once_a_reading[board]

### Call 94

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    def rep(a,b,n=1):
        global s
        assert s.count(a)==n,(a[:90],s.count(a))
        s=s.replace(a,b)
    rep('''def _machine_at(home: Path, trunk: str) -> dict:''','''def _base_factory_text(home: Path, trunk: str | None) -> str:
        """The base branch's `.sdlc/factory.toml` as text, "" when it has none: what `_machine_at()`
        and `_park_deadline_at()` read, shown once by a reading that needs both (671 R9)."""
        return _git(home, "show", f"refs/heads/{trunk}:{FACTORY_CONFIG.as_posix()}") or ""


    def _machine_at(home: Path, trunk: str, text=_UNREAD) -> dict:''')
    rep('''    Anything the factory would refuse, a missing file or one that won't parse is the default;
        `factory.py config` is what warns of a bad value."""
        text = _git(home, "show", f"refs/heads/{trunk}:{FACTORY_CONFIG.as_posix()}") or ""
        try:
            data = tomllib.loads(text)''','''    Anything the factory would refuse, a missing file or one that won't parse is the default;
        `factory.py config` is what warns of a bad value. `text` is `_base_factory_text()`'s, when
        the caller has it."""
        text = _base_factory_text(home, trunk) if text is _UNREAD else text
        try:
            data = tomllib.loads(text)''')
    rep('''def _park_deadline_at(home: Path, trunk: str) -> int:
        """`[park] deadline` as the base branch's `factory.toml` holds it, never the checkout's, so
        `status` and the board cut a park's deadline where `verdicts` does (229). Anything the
        factory would refuse, a missing file or one that won't parse is `PARK_DEADLINE_DEFAULT`."""
        text = _git(home, "show", f"refs/heads/{trunk}:{FACTORY_CONFIG.as_posix()}") or ""''','''def _park_deadline_at(home: Path, trunk: str, text=_UNREAD) -> int:
        """`[park] deadline` as the base branch's `factory.toml` holds it, never the checkout's, so
        `status` and the board cut a park's deadline where `verdicts` does (229). Anything the
        factory would refuse, a missing file or one that won't parse is `PARK_DEADLINE_DEFAULT`.
        `text` is `_base_factory_text()`'s, when the caller has it."""
        text = _base_factory_text(home, trunk) if text is _UNREAD else text''')
    rep('''def machine_use(home: Path, trunk: str | None = None) -> dict:''','''def machine_use(home: Path, trunk: str | None = None, text=_UNREAD) -> dict:''')
    rep('''    removed or written. A dead hold is left for the factory to clear, and not counted."""
        records = run_records
        if trunk is None:
            trunk = load_config(home)[0]["git"]["base"]
        machine = _machine_at(home, trunk)''','''    removed or written. A dead hold is left for the factory to clear, and not counted. `text` is
        `_base_factory_text()`'s, when the caller has it."""
        records = run_records
        if trunk is None:
            trunk = load_config(home)[0]["git"]["base"]
        machine = _machine_at(home, trunk, text)''')
    rep('''def last_touched(root: Path, rec: dict, trunk: str | None) -> float | None:
        """When an open change was last worked on, as a POSIX timestamp: the newest of its branch's
        own last commit and the times the files `git status` lists in its checkout were modified (in
        the main checkout, only those under its folder). None when neither says anything.
        Read-only: one log and one status per change."""''','''def last_touched(
        root: Path, rec: dict, trunk: str | None, statuses: dict | None = None
    ) -> float | None:
        """When an open change was last worked on, as a POSIX timestamp: the newest of its branch's
        own last commit and the times the files `git status` lists in its checkout were modified (in
        the main checkout, only those under its folder). None when neither says anything.
        Read-only: one log a change, and one status a checkout when the reading hands `statuses`,
        each checkout's `_status_entries()` by its resolved path, filled here (671 R10)."""''')
    rep('''    dirty = _dirty_paths(checkout)
        if checkout.resolve() == main_root(root).resolve():''','''    if statuses is None:
            dirty = _dirty_paths(checkout)
        else:
            if checkout.resolve() not in statuses:
                statuses[checkout.resolve()] = _status_entries(checkout)
            dirty = _dirty_paths(checkout, statuses[checkout.resolve()])
        if checkout.resolve() == main_root(root).resolve():''')
    # status text path
    rep('''    # Read once, not per change: each read is a `git show` of the base branch.
        deadline = _park_deadline_at(home, a["trunk"])
        loop_idle = _loop_reading(home)
        stall = _stall_reading(home)
        for rec in a["open"]:
            touched = last_touched(root, rec, a["trunk"])''','''    # Read once, not per change: each read is a `git show` of the base branch, its text shared
        # with the machine's budget below (671 R9).
        factory_text = _base_factory_text(home, a["trunk"])
        deadline = _park_deadline_at(home, a["trunk"], factory_text)
        loop_idle = _loop_reading(home)
        stall = _stall_reading(home)
        statuses: dict = {}
        for rec in a["open"]:
            touched = last_touched(root, rec, a["trunk"], statuses)''')
    rep('''    a["machine"] = machine_use(home, cfg["git"]["base"])''','''    a["machine"] = machine_use(home, cfg["git"]["base"], factory_text)''')
    open(p,'w').write(s)
    EOF
    grep -n "factory_text\|cfg\[\"git\"\]\[\"base\"\]\|a\[\"trunk\"\] = " scripts/sdlc.py | sed -n '1,200p' | awk -F: '$1>17840 && $1<18020'
Exit: 0
Stages: 0 0 0
Output:
    17845:                          "changes": _stalled_changes(root, home, a, cfg["git"]["base"]),
    17855:    a["trunk"] = cfg["git"]["base"]
    17875:    factory_text = _base_factory_text(home, a["trunk"])
    17876:    deadline = _park_deadline_at(home, a["trunk"], factory_text)
    18009:    a["machine"] = machine_use(home, cfg["git"]["base"], factory_text)

### Call 95

Command:
    awk 'NR>17855 && NR<18009 && /cfg = /' scripts/sdlc.py; grep -n "^def _stalled_changes" -A6 scripts/sdlc.py | head -8
Exit: 0
Stages: 0 0
Output:
        rel_cfg = cfg["release"]
    17782:def _stalled_changes(root: Path, home: Path, a: dict, trunk: str | None) -> list[dict]:
    17783-    """Each open change in `analyze()`'s order, its `change`, `stage` and `stalled` (435 R11), read
    17784-    as the text `status` reads it: no other field of its reading. When it was last touched is read
    17785-    only for a run with nothing on it and no owed record (524), the one case that turns on it."""
    17786-    stall = _stall_reading(home)
    17787-    clock = datetime.now(UTC)
    17788-    now = clock.strftime("%Y-%m-%dT%H:%M:%SZ")

### Call 96

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    def rep(a,b,n=1):
        global s
        assert s.count(a)==n,(a[:90],s.count(a))
        s=s.replace(a,b)
    rep('''    stall = _stall_reading(home)
        clock = datetime.now(UTC)
        now = clock.strftime("%Y-%m-%dT%H:%M:%SZ")
        out = []
        for rec in a["open"]:''','''    stall = _stall_reading(home)
        clock = datetime.now(UTC)
        now = clock.strftime("%Y-%m-%dT%H:%M:%SZ")
        statuses: dict = {}
        out = []
        for rec in a["open"]:''')
    rep('''            touched = last_touched(root, rec, trunk)
                reading["touched_ago"] = None if touched is None else clock.timestamp() - touched''','''            touched = last_touched(root, rec, trunk, statuses)
                reading["touched_ago"] = None if touched is None else clock.timestamp() - touched''')
    open(p,'w').write(s)
    p='scripts/board.py'
    s=open(p).read()
    rep('''    folders = _on_board(root, rebasing, listed)
        pulls = pull_readings(home, cfg, [f.name for f in folders if sdlc._stage(f) == "shipped"])
        changes = [
            _entry(root, home, f, trunk, issues, now, history, rebasing=f.name in rebasing,
                   stall=stall, pull=pulls.get(f.name))
            for f in folders
        ]  # fmt: skip''','''    folders = _on_board(root, rebasing, listed)
        pulls = pull_readings(home, cfg, [f.name for f in folders if sdlc._stage(f) == "shipped"])
        # The base branch's `factory.toml`, shown once for the machine's budget and the park
        # deadline, which is read the first time a card asks for it (671 R9); and each checkout's
        # `git status`, read once however many cards it holds (R10). Both this reading's alone.
        factory_text = sdlc._base_factory_text(home, trunk)
        deadline = functools.cache(lambda: sdlc._park_deadline_at(home, trunk, factory_text))
        statuses: dict = {}
        changes = [
            _entry(root, home, f, trunk, issues, now, history, rebasing=f.name in rebasing,
                   stall=stall, pull=pulls.get(f.name), deadline=deadline, statuses=statuses)
            for f in folders
        ]  # fmt: skip''')
    rep('''        "gate_queue": queue, "machine": sdlc.machine_use(home, trunk),''','''        "gate_queue": queue, "machine": sdlc.machine_use(home, trunk, factory_text),''')
    rep('''    stall=None,
        pull: dict | None = None,
    ) -> dict:
        """One change's card. A file that can't be read is a `problems` line, never a crash. `stall`
        is the state read's `sdlc._stall_reading()`, one of its own when none is given; `pull` what
        GitHub says of its pull request, `pull_readings()`'s."""''','''    stall=None,
        pull: dict | None = None,
        deadline=None,
        statuses: dict | None = None,
    ) -> dict:
        """One change's card. A file that can't be read is a `problems` line, never a crash. `stall`
        is the state read's `sdlc._stall_reading()`, one of its own when none is given; `pull` what
        GitHub says of its pull request, `pull_readings()`'s; `deadline` the reading's park deadline,
        asked only of a card that needs it, and `statuses` its checkouts' `git status`
        (`sdlc.last_touched()`), each read here when not given."""''')
    rep('''    touched = read("its history", lambda: sdlc.last_touched(root, rec, trunk), None)''','''    touched = read("its history", lambda: sdlc.last_touched(root, rec, trunk, statuses), None)''')
    rep('''                 lambda: sdlc.run_records.park(folder, sdlc._park_deadline_at(home, trunk)),''','''                 lambda: sdlc.run_records.park(
                         folder, deadline() if deadline else sdlc._park_deadline_at(home, trunk)
                     ),''')
    open(p,'w').write(s)
    EOF
    grep -n "^import\|^from" scripts/board.py | head; uv run --group dev pytest tests/test_git_reads.py -q -rA -k "shown_once_a_reading or read_once_a_reading" 2>&1 | grep -E "PASSED|FAILED|^E   +assert"
Exit: 0
Stages: 0 0
Output:
    75:from __future__ import annotations
    77:import functools
    78:import hashlib
    79:import importlib.util
    80:import itertools
    81:import json
    82:import os
    83:import re
    84:import statistics
    85:import threading
    PASSED tests/test_git_reads.py::test_the_base_factory_toml_is_shown_once_a_reading[status]
    PASSED tests/test_git_reads.py::test_the_base_factory_toml_is_shown_once_a_reading[board]
    PASSED tests/test_git_reads.py::test_a_checkout_s_status_is_read_once_a_reading[status]
    PASSED tests/test_git_reads.py::test_a_checkout_s_status_is_read_once_a_reading[board]

### Call 97

Command:
    python3 - <<'EOF'
    p='tests/test_git_reads.py'
    s=open(p).read()
    a='''    assert len(statuses) == 1, statuses
        if command == "status":
            assert "001-aa" in out and "002-bb" in out
    '''
    b='''    assert len(statuses) == 1, statuses
        if command == "status":
            assert "001-aa" in out and "002-bb" in out
        # Each change's time is what its own read gives, the main checkout's other edits left out.
        (root / "a.txt").write_text("edited\\n", encoding="utf-8", newline="\\n")
        open_ = sdlc.analyze(root)["open"]
        shared: dict = {}
        alone = [sdlc.last_touched(root, rec, "main") for rec in open_]
        assert [sdlc.last_touched(root, rec, "main", shared) for rec in open_] == alone
        assert len(open_) == 2 and None not in alone and len(shared) == 1
    '''
    assert a in s; s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    sed -n 6990,7005p tests/test_board.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_quiet_follows_status_s_hours(repo, monkeypatch) -> None:
        """455 R17: `quiet_ago` is `touched_ago` once past `sdlc.QUIET_HOURS`, as `status` calls a
        change quiet, None before it, and True for a change nothing ever touched."""
        now = time.time()
        monkeypatch.setattr(sdlc, "QUIET_HOURS", 2)
        touched = {"001": now - 2 * 3600 - 600, "002": now - 3600, "003": None}
        monkeypatch.setattr(sdlc, "last_touched", lambda root, rec, trunk: touched.get(rec["id"]))
        cards = _cards(repo)
        assert abs(cards["001-reopen-drafts"]["quiet_ago"] - (2 * 3600 + 600)) < 60
        assert cards["002-draft-history"]["quiet_ago"] is None
        assert cards["003-draft-export"]["quiet_ago"] is True


    @pytest.mark.portable

### Call 98

Command:
    python3 - <<'EOF'
    p='tests/test_board.py'
    s=open(p).read()
    a='''    monkeypatch.setattr(sdlc, "last_touched", lambda root, rec, trunk: touched.get(rec["id"]))'''
    b='''    monkeypatch.setattr(
            sdlc, "last_touched", lambda root, rec, trunk, statuses=None: touched.get(rec["id"])
        )'''
    assert s.count(a)==1; s=s.replace(a,b); open(p,'w').write(s)
    EOF
    uv run --group dev ruff format scripts/ tests/ >/dev/null; uv run --group dev ruff check scripts/ tests/; uv run --group dev pytest tests/test_git_reads.py -q 2>&1 | tail -1; uv run --group dev pytest tests/test_board.py tests/test_status.py tests/test_sdlc.py -q -x 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    E501 Line too long (112 > 100)
        --> scripts/sdlc.py:4342:101
         |
    4340 |     """The open nits with their age, for `nits` and `preflight`: those change `path`'s diff
    4341 |     against the base branch touches (`found`, `_change_diff()`'s, read here when not given), or
    4342 |     the `touching` paths do, or all. `listed` is `_checkouts()`'s, when the caller holds it. Each names the open
         |                                                                                                     ^^^^^^^^^^^^
    4343 |     change that builds it (`building`, its `idea:` or `fixes:` line) and the one that takes it on
    4344 |     a `Nits taken in:` or held `Retire` line (`taken_by`, `_nit_claims()`), else null. None when
         |

    Found 1 error.
    40 passed in 5.93s
    ........................................................................ [ 94%]
    .........................................................                [100%]
    1050 passed, 87 skipped in 109.12s (0:01:49)
    [This command modified 2 files you've previously read: scripts/sdlc.py, tests/test_git_reads.py. Call Read before editing.]

### Call 99

Command:
    uv run --group dev ruff check scripts/ tests/ && uv run --group dev ruff format --check scripts/ tests/ | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    234 files already formatted

### Call 100

Command:
    grep -n "deadline() if deadline else" scripts/board.py; grep -n "touched = last_touched(root, rec, a\[\"trunk\"\], statuses)" scripts/sdlc.py
Exit: 0
Output:
    708:                     folder, deadline() if deadline else sdlc._park_deadline_at(home, trunk)
    17880:        touched = last_touched(root, rec, a["trunk"], statuses)

### Call 101

Command:
    uv run --group dev pytest tests/test_git_reads.py -q -rA -k "shown_once_a_reading or read_once_a_reading" 2>&1 | grep -E "PASSED|FAILED|^E   +assert"
Exit: 0
Stages: 1 0
Output:
    E       assert 3 == 1
    E       assert 2 == 1
    PASSED tests/test_git_reads.py::test_the_base_factory_toml_is_shown_once_a_reading[status]
    PASSED tests/test_git_reads.py::test_a_checkout_s_status_is_read_once_a_reading[board]
    FAILED tests/test_git_reads.py::test_the_base_factory_toml_is_shown_once_a_reading[board]
    FAILED tests/test_git_reads.py::test_a_checkout_s_status_is_read_once_a_reading[status]

### Call 102

Command:
    uv run --group dev pytest tests/test_git_reads.py -q 2>&1 | tail -1; grep -n "TRAIN_GIT_BOUND\|READING_GIT_BOUND\|STEP_GIT_BOUND" tests/test_train.py | head; 
Exit: 0
Stages: 0 0
Output:
    40 passed in 6.35s
    1379:    `READING_GIT_BOUND`, under half what they started before the memo. 326 R6: the git calls
    1381:    `STEP_GIT_BOUND`. One drive serves all four (416)."""
    1406:    assert read <= READING_GIT_BOUND, f"{read} git calls in {len(spans)} readings"
    1407:    assert sum(counted) <= STEP_GIT_BOUND, f"{sum(counted)} git calls in {len(counted)} steps"
    6256:READING_GIT_BOUND = 255
    6708:TRAIN_GIT_BOUND = 547
    6720:    `TRAIN_GIT_BOUND` git processes, every in-process step's and `sdlc.py` call's counted."""
    6745:    assert len(calls) <= TRAIN_GIT_BOUND, f"{len(calls)} git processes"
    6758:STEP_GIT_BOUND = 171

### Call 103

Command:
    sed -n 6695,6750p tests/test_train.py
Exit: 0
Output:
            seen: list = []

            def emit(out: dict, code: int = 0, seen=seen, root=root) -> int:
                text = json.dumps({k: out.get(k) for k in COMPARED})
                for where in (str(root.resolve()), str(root)):
                    text = text.replace(where, "<root>")
                seen.append(json.loads(text))
                return real_emit(out, code)

            monkeypatch.setattr(factory, "emit", emit)
            monkeypatch.setattr(factory, "git_memo", opened)
            _begin(root, capsys)
            readings = drive_train(factory, root, capsys)
            assert readings[-1]["next"] == "done", readings[-1]
            assert any(r.get("next") == "eject" for r in readings), "the train ejects bb"
            runs[name] = seen
        assert len(calls) <= TRAIN_GIT_BOUND, f"{len(calls)} git processes"
        steps = [o for o in runs["on"] if o["state"] or o["verdict"] in ("PASS", "FAIL")]
        assert len(steps) >= 6, f"the steps printed too little to compare: {runs['on']}"
        assert runs["off"] == runs["on"]

### Call 104

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    s=s.replace("TRAIN_GIT_BOUND = 547\n","TRAIN_GIT_BOUND = 0\n",1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_train.py -q -k "test_the_step_memos_change_no_step or READING or reading_git or step_git" 2>&1 | grep -E "git processes|git calls|passed|failed"
Exit: 0
Stages: 1 0
Output:
            `TRAIN_GIT_BOUND` git processes, every in-process step's and `sdlc.py` call's counted."""
    >       assert len(calls) <= TRAIN_GIT_BOUND, f"{len(calls)} git processes"
    E       AssertionError: 494 git processes
    1 failed, 5 passed, 496 deselected in 21.65s

### Call 105

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    a='''# put-back's one `git status` for the edits left outside the ejected change's folder (634).
    TRAIN_GIT_BOUND = 0
    '''
    b='''# put-back's one `git status` for the edits left outside the ejected change's folder (634). 494
    # once each `sdlc.py` command asks git each question once (671), the bound that exactly.
    TRAIN_GIT_BOUND = 494
    '''
    assert a in s; s=s.replace(a,b); open(p,'w').write(s)
    EOF
    uv run --group dev pytest tests/test_train.py -q -k "test_the_step_memos_change_no_step or READING or reading_git or step_git" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    6 passed, 496 deselected in 21.75s

### Call 106

Command:
    grep -rn "def .*read_only\|READ_ONLY_COMMANDS\|def check_refusal\|def _refused_check\|def read_only_check" scripts/*.py plugins/factory/scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:2381:def read_only_command(text: str, checkout: Path) -> str | None:

### Call 107

Command:
    sed -n 2381,2420p plugins/factory/scripts/landing.py; grep -n "^READ_ONLY_TOOLS\|^_READ_ONLY\|^SAFE_\|READ_ONLY_[A-Z]* = " plugins/factory/scripts/landing.py | head
Exit: 0
Stages: 0 0
Output:
                words = shlex.split(part, posix=True)
            except ValueError as e:
                return f"`{part.strip()}` can't be read: {e}"
            if not words:
                return "an empty command between separators"
            program = words[0]
            if program not in READ_ONLY_PROGRAMS:
                return f"`{program}` isn't a read-only program the list names"
            if program == "git" and (len(words) < 2 or words[1] not in READ_ONLY_GIT):
                said = " ".join(words[:2])
                return f"`{said}`: git runs unattended only as git log, git show or git diff"
            follows = GREP_FOLLOWS - (UGREP_EXTENSION if program == "ugrep" else frozenset())
            for word in words[1:]:
                if program == "git" and word.startswith(READ_ONLY_GIT_REFUSED):
                    return f"`{word}` makes git write a file or run a program"
                short = word.startswith("-") and not word.startswith("--")
                name = word.partition("=")[0] if word.startswith("--") else ""
    2294:READ_ONLY_PROGRAMS = frozenset({"grep", "ugrep", "cat", "head", "tail", "wc", "test", "[", "true",
    2296:READ_ONLY_GIT = frozenset({"log", "show", "diff"})
    2323:READ_ONLY_REFUSED = frozenset(">`$\\(){}<")

### Call 108

Command:
    sed -n 2290,2330p plugins/factory/scripts/landing.py; grep -n "READ_ONLY_REFUSED" plugins/factory/scripts/landing.py
Exit: 0
Output:
    GREP_FOLLOWS_ACTION = "dereference-recurse"
    # ugrep's options that run a program (`--filter`, `--pager`, `--view`), write a file
    # (`--save-config`), read options from one, which may sit outside the checkout (`--config`,
    # `---FILE`), or read the names of the files to search from a file or stdin (`--from`), names
    # the path rule never sees (320). ugrep takes no prefix of a long option, and GNU and BSD grep
    # have none of these.
    GREP_REFUSED_LONG = frozenset({"--filter", "--pager", "--view", "--save-config", "--config",
                                   "--from"})  # fmt: skip
    # Outside single quotes: a redirect, a substitution, an escape, a subshell or group.
    READ_ONLY_REFUSED = frozenset(">`$\\(){}<")
    GLOBS = frozenset("*?[")


    def _simple_commands(text: str, comments: bool = True) -> tuple[list[str], str | None]:
        """`text` split into its simple commands on `&&`, `||`, `|`, `;` and newlines outside quotes,
        or why it can't be: a character `READ_ONLY_REFUSED` names outside single quotes, a lone `&`,
        an unquoted glob past a command's first character, or a quote left open. It reads a comment as
    2323:READ_ONLY_REFUSED = frozenset(">`$\\(){}<")
    2329:    or why it can't be: a character `READ_ONLY_REFUSED` names outside single quotes, a lone `&`,
    2343:        elif ch in READ_ONLY_REFUSED or (ch == "&" and text[i : i + 2] != "&&"):

### Call 109

Command:
    git status --short | head -20; SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 671 2>&1 | tail -15
Exit: 0
Output:
     M tests/test_next_up.py
     M tests/test_preflight.py
     M tests/test_sdlc.py
     M tests/test_train.py
    ?? .sdlc/work/671-sdlc-commands-read-git-once/
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "3c47abd044ed5fa19b02693f9d6b09303a399035",
      "problems": [],
      "warnings": []
    }

### Call 110

Command:
    SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 671 2>&1 | grep -E '"name"|"passed"'
Exit: 0
Output:
          "name": "No new cache, no closing edit, no test lost",
          "passed": false,
          "name": "The train's bound fell",
          "passed": false,
      "passed": false,

### Call 111

Command:
    SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 671 2>&1 | grep -E '"name"|"passed"'
Exit: 0
Output:
          "name": "No new cache, no closing edit, no test lost",
          "passed": false,
          "name": "The train's bound fell",
          "passed": true,
      "passed": false,

### Call 112

Command:
    SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 671 2>&1 | grep -E '"name"|"passed"'; git diff --stat -- scripts/board.py tests/test_train.py tests/test_sdlc.py
Exit: 0
Output:
          "name": "No new cache, no closing edit, no test lost",
          "passed": true,
          "name": "The train's bound fell",
          "passed": true,
      "passed": true,
     scripts/board.py    | 56 +++++++++++++++++++++++++++++++++++++----------------
     tests/test_sdlc.py  |  4 ++--
     tests/test_train.py |  5 +++--
     3 files changed, 44 insertions(+), 21 deletions(-)

### Call 113

Command:
    git grep -n "work_ignored" -- ':!.sdlc/work' ; git grep -n "work_ignored" -- .sdlc/*.md docs README.md AGENTS.md plugins | head; grep -n "work_ignored" scripts/*.py tests/*.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 114

Command:
    git grep -n "_config_at\|check-ignore\|worktree list\|_park_deadline_at\|last_touched\|_dirty_paths\|_own_untracked" -- README.md docs/ AGENTS.md plugins/factory/README.md .sdlc/SDLC.md .sdlc/REVIEW.md | head -20
Exit: 0
Stages: 0 0
Output:
    .sdlc/REVIEW.md:27:  worktree; `main_root()` is for state, the lock and the worktree list.
    AGENTS.md:111:for state, the lock and the worktree list. Every path to the folder, on disk and in git, is built
    AGENTS.md:153:`land_deploy` are read from the base branch's config as it was before the merge (`_config_at()`), so
    docs/REFERENCE.md:2169:each such rule by its file, line and pattern, from `git check-ignore -v`. `sdlc.py ship`, and so

### Call 115

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 671 2>&1 | tail -30
Exit: 0
Stages: 0 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/671-sdlc-commands-read-git-once/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    671-sdlc-commands-read-git-once: the remote gate warns: the gate mirror's Actions budget runs out in about 0.8 days, on 2026-12-29, before the month resets on 2027-01-01: raising it by $89 would carry it there

### Call 116

Command:
    ls .sdlc/work/671-sdlc-commands-read-git-once/build/; cat .sdlc/work/671-sdlc-commands-read-git-once/build/*gate* 2>/dev/null | head -30
Exit: 0
Stages: 1 0
Output:
    base-shots.md
    (eval):1: no matches found: .sdlc/work/671-sdlc-commands-read-git-once/build/*gate*

### Call 117

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 671 2>&1 | tail -5; echo "exit=$?"
Exit: 0
Output:
    671-sdlc-commands-read-git-once: this code already passed an earlier check (2026-12-29T02:33:16Z), which the round's snapshot takes as its gate; nothing ran
    exit=0

