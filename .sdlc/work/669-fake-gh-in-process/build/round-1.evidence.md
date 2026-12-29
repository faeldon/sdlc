# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f04e07a8-4ea6-4be9-840d-e87e0ebe4c48
Task: build

### Call 1

Command:
    ls .sdlc/work/669-fake-gh-in-process/ && cat .sdlc/work/669-fake-gh-in-process/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    Nothing about what those tests prove needs a process. All but 25 of the calls go through one
    function, `Tracker._gh` (`scripts/trackers/github.py`), which already reduces a `gh` run to its
    exit, output and error text. One call does not: `gh auth token` is run directly at
    `scripts/trackers/github.py:716`, so a stand-in behind `_gh` would miss it.

    The gate is what every factory round and every landing waits on, so its seconds are paid many
    times a day.

    ## Outcome

    - A test that takes the `gh` fixture gets the fake's answer inside its own process, behind
      `Tracker._gh`, with no interpreter started per call. The state file stays the one store, so a
      test that writes it, a real child that reads it and the fake agree as they do today.
    - A small set of tests, named in one place and pinned by a test, still runs `gh` as a real
      process: the ones that prove a timeout, a hang, a missing `gh` on `PATH`, or a child process
      that runs `gh` itself.
    - The tracker's `gh auth token` call goes through `_gh` like every other.
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/669-fake-gh-in-process/intent.md; echo ======; cat .sdlc/work/669-fake-gh-in-process/spec.md; echo =====; cat .sdlc/work/669-fake-gh-in-process/plan.md; ls -R .sdlc/work/669-fake-gh-in-process/build .sdlc/work/669-fake-gh-in-process/runs; git status --short; git log --oneline -3
Exit: 0
Output:
    Nothing about what those tests prove needs a process. All but 25 of the calls go through one
    function, `Tracker._gh` (`scripts/trackers/github.py`), which already reduces a `gh` run to its
    exit, output and error text. One call does not: `gh auth token` is run directly at
    `scripts/trackers/github.py:716`, so a stand-in behind `_gh` would miss it.

    The gate is what every factory round and every landing waits on, so its seconds are paid many
    times a day.

    ## Outcome

    - A test that takes the `gh` fixture gets the fake's answer inside its own process, behind
      `Tracker._gh`, with no interpreter started per call. The state file stays the one store, so a
      test that writes it, a real child that reads it and the fake agree as they do today.
    - A small set of tests, named in one place and pinned by a test, still runs `gh` as a real
      process: the ones that prove a timeout, a hang, a missing `gh` on `PATH`, or a child process
      that runs `gh` itself.
    - The tracker's `gh auth token` call goes through `_gh` like every other.
    ...
    </persisted-output>

### Call 3

Command:
    cat .sdlc/work/669-fake-gh-in-process/plan.md; ls -la .sdlc/work/669-fake-gh-in-process/build .sdlc/work/669-fake-gh-in-process/runs; git status --short; git log --oneline -3; echo SDLC_CPUS=$SDLC_CPUS
Exit: 0
Output:
    drwxr-xr-x@ 3 <term>  staff   96 29 Dec 09:05 .
    drwxr-xr-x@ 7 <term>  staff  224 29 Dec 09:05 ..
    -rw-r--r--@ 1 <term>  staff  179 29 Dec 09:05 base-shots.md

    .sdlc/work/669-fake-gh-in-process/runs:
    total 104
    drwxr-xr-x@ 9 <term>  staff    288 29 Dec 09:05 .
    drwxr-xr-x@ 7 <term>  staff    224 29 Dec 09:05 ..
    -rw-r--r--@ 1 <term>  staff     37 29 Dec 09:05 builder.sessions
    -rw-r--r--@ 1 <term>  staff    382 29 Dec 08:52 costs.jsonl
    -rw-r--r--@ 1 <term>  staff    709 29 Dec 09:05 machine-use.jsonl
    -rw-------@ 1 <term>  staff    264 29 Dec 09:05 session-start.jsonl
    -rw-r--r--@ 1 <term>  staff  26672 29 Dec 09:04 spec-draft.md
    -rw-r--r--@ 1 <term>  staff   3423 29 Dec 08:52 spec-questions.md
    -rw-r--r--@ 1 <term>  staff     37 29 Dec 08:44 spec-writer.sessions
    ?? .sdlc/work/669-fake-gh-in-process/
    3c47abd0 File 2026-12-29-5, 2026-12-29-6
    30bb39fc File 2026-12-29-1, 2026-12-29-2, 2026-12-29-3, 2026-12-29-4
    2a4fada8 Close 666-close-refuses-when-github-is-unreachable
    SDLC_CPUS=1

### Call 4

Command:
    wc -l tests/conftest.py scripts/trackers/github.py tests/test_remote_gate.py tests/remote_gate.py tests/impact_gate.py tests/in_process.py && grep -n "FAKE_GH\|def gh\|_scripts_that_read_memory\|^def \|^@pytest" tests/conftest.py | head -80
Exit: 0
Stages: 0 0
Output:
    540:    # A `pr` call hangs while the file FAKE_GH_HOLD_PR names exists (536), its call kept first, so
    543:    held = os.environ.get("FAKE_GH_HOLD_PR")
    555:def pr_shape(p):
    557:    bare = os.environ.get("FAKE_GH_REMOTE")
    570:# FAKE_GH_FAIL=all fails every call, as a signed-out gh or a dead network would (590).
    575:flag = os.environ.get("FAKE_GH_FAIL_FLAG", "")
    583:    # only the tip's own. FAKE_GH_SLEEP hangs first, as a slow network does.
    585:    time.sleep(float(os.environ.get("FAKE_GH_SLEEP") or 0))
    591:    done(1 if os.environ.get("FAKE_GH_NOAUTH") else 0, out="token")
    593:    done(out=os.environ.get("FAKE_GH_USER", "me"))
    600:        if os.environ.get("FAKE_GH_SIGNED_OUT"):
    635:    held.append({"user": os.environ.get("FAKE_GH_USER", "me"), "body": sent["body"], "url": url,
    654:    # FAKE_GH_PAGE, printed as `gh api --paginate` prints them: one array after another.
    676:    size = int(os.environ.get("FAKE_GH_PAGE") or 100)
    727:        name = os.environ.get("FAKE_GH_DEFAULT", "main")
    746:    # FAKE_GH_LAG: a listing that lags every write, as GitHub's search index can (587): while it
    749:    if os.environ.get("FAKE_GH_LAG"):
    871:@pytest.fixture
    872:def gh(tmp_path: Path, monkeypatch):
    876:    (bin_dir / "gh").write_text(FAKE_GH, encoding="utf-8", newline="\n")

### Call 5

Command:
    grep -n "def _gh\|def _read\|def _text\|subprocess\|\"gh\"\|def readiness\|def upstream_unavailable\|def unavailable\|shutil" scripts/trackers/github.py | head -40
Exit: 0
Stages: 0 0
Output:
    242:            ["gh", *args],
    248:        return subprocess.CompletedProcess(
    252:    def unavailable(self) -> str | None:
    255:        if not shutil.which("gh"):
    267:        out = subprocess.run(
    288:            if ssh := shutil.which("ssh"):
    290:                    out = subprocess.run(
    292:                        errors="replace", stdin=subprocess.DEVNULL, timeout=SSH_TIMEOUT,
    294:                except (OSError, subprocess.TimeoutExpired):
    314:        except subprocess.TimeoutExpired:
    336:    def _read(self, *args: str, timeout: float | None = None) -> tuple[object, str]:
    339:        name = " ".join(["gh", *args[:2]])
    342:        except subprocess.TimeoutExpired:
    668:            out = subprocess.run(
    673:                capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
    715:    def readiness(self) -> list[tuple[str, str, str]]:
    716:        authed = subprocess.run(["gh", "auth", "token"], capture_output=True).returncode == 0
    818:    def _create(self, title: str, labels: set[str], body: str) -> subprocess.CompletedProcess:
    1202:    def upstream_unavailable(self) -> str | None:
    1205:        if not shutil.which("gh"):

### Call 6

Command:
    sed -n 200,360p scripts/trackers/github.py && sed -n 655,730p scripts/trackers/github.py && sed -n 1195,1225p scripts/trackers/github.py
Exit: 0
Output:
                return "gh isn't installed"
            if self._gh("auth", "token").returncode != 0:
                return "run `gh auth login`"
            return None

        def login(self) -> str | None:
            """The login `gh` files as, or None when it can't be read."""
            out = self._gh("api", "user", "--jq", ".login")
            name = out.stdout.strip() if out.returncode == 0 else ""
            return name or None

        def find_issue(self, repo: str, marker: str) -> tuple[dict | None, str | None]:
            """(the login's own issue on `repo` whose body holds `marker`, None), (None, None) with
            none, or (None, why) when they can't be listed: whether a stopped send made one."""
            out = self._gh(
                "issue", "list", "--repo", repo, "--author", "@me", "--state", "all",
                "--json", "number,url,body", "--limit", "200",
            )  # fmt: skip
            if out.returncode != 0:
                return None, out.stderr.strip() or "gh issue list failed"

### Call 7

Command:
    grep -n "_tracker_module\|_TRACKERS\|def tracker\b\|def tracker(\|def upstream_tracker" scripts/sdlc.py scripts/*.py | head -30; sed -n '/def _tracker_module/,/^def /p' scripts/sdlc.py | head -40
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:9644:    return _tracker_module(target).make(home, cfg)
    scripts/sdlc.py:9647:def _tracker_module(name: str):
    scripts/sdlc.py:9649:    mod = _TRACKERS.get(name)
    scripts/sdlc.py:9656:        _TRACKERS[name] = mod
    scripts/upstream.py:86:def upstream_tracker(home: Path):
    scripts/upstream.py:89:    return sdlc._tracker_module("github").make(home, sdlc.load_config(home)[0])
    def _tracker_module(name: str):
        """`scripts/trackers/<name>.py`, loaded by path once."""
        mod = _TRACKERS.get(name)
        if mod is None:
            spec = importlib.util.spec_from_file_location(
                f"sdlc_tracker_{name}", TRACKER_DIR / f"{name}.py"
            )
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            _TRACKERS[name] = mod
        return mod


    def archive_unavailable(home: Path, cfg: dict) -> str | None:

### Call 8

Command:
    grep -rn "trackers\b\|TRACKER_DIR\|\"gh\"" plugins/factory/scripts/*.py | head; grep -rln "def gh\b\|(gh)\|, gh)\|, gh,\|(gh,\| gh:" tests/*.py | head -50 | tr '\n' ' '; echo; grep -rn "_tracker_module\|_TRACKERS" tests/*.py | head -30
Exit: 0
Stages: 0 0
Output:
    tests/conftest.py tests/test_archive.py tests/test_base_ci.py tests/remote_gate.py tests/test_adoption.py tests/test_bugs.py tests/test_evidence.py tests/test_intake.py tests/test_factory_seed.py tests/test_groom.py tests/test_land.py tests
    tests/in_process.py:55:    ("sdlc", "_TRACKERS"),
    tests/test_base_ci.py:238:    mod = sdlc._tracker_module("github")
    tests/test_base_ci.py:250:    mod = sdlc._tracker_module("github")
    tests/test_pull_request.py:216:    return sdlc._tracker_module("github").make(home, {"archive": {"target": "github"}})
    tests/test_pull_request.py:402:    defused = sdlc._tracker_module("github").Tracker.defused
    tests/test_pull_request.py:447:    defused = sdlc._tracker_module("github").Tracker.defused
    tests/test_pull_request.py:789:        m.setattr(sdlc._tracker_module("github").Tracker, "numbers", False)
    tests/test_pull_request.py:3129:    pages = sdlc._tracker_module("github").LAND_PAGES
    tests/test_pr_reading.py:295:    seen, github = [], sdlc._tracker_module("github").Tracker
    tests/test_pr_reading.py:382:    m.setattr(sdlc._tracker_module("github").Tracker, "proposal", proposal)
    tests/test_pr_reading.py:595:    found = sdlc._tracker_module("github").proposal_of(one)
    tests/test_pr_reading.py:675:    monkeypatch.delattr(sdlc._tracker_module("github").Tracker, "open_proposals")
    tests/test_pr_reading.py:689:    monkeypatch.setattr(sdlc._tracker_module("github").Tracker, "open_proposals", listing)
    tests/test_pull_review.py:460:    module = sdlc._tracker_module("github")
    tests/test_sdlc.py:2037:def test_archive_targets_are_the_tracker_modules() -> None:
    tests/test_sdlc.py:2052:    sdlc._TRACKERS.clear()
    tests/test_sdlc.py:2060:    assert sdlc._TRACKERS == {}, "no tracker module was loaded"
    tests/test_upstream.py:91:    github = sdlc._tracker_module("github")

### Call 9

Command:
    sed -n 80,110p tests/test_upstream.py; sed -n 285,310p tests/test_pr_reading.py; sed -n 2040,2065p tests/test_sdlc.py; sed -n 1,80p tests/in_process.py
Exit: 0
Output:
    )
    # The module-level names bound to an empty value that are no cache, each with its reason;
    # `test_every_module_cache_is_reset_or_named` fails on any other.
    EXEMPT = {
        "COMMANDS": "filled at import, by each `@command`",
        "LOOP_MARKERS": "put back after each call, as the call found it",
        "BUSY_HELD": "emptied for each call, as a child starts holding no lock, and put back after",
        # Two scripts' memos by one name (609): each call starts with none, as a process does.
        "_GIT_MEMO": "factory.py's: a step starts with none and leaves the parent's emptied; "
        "sdlc.py's: none outside `git_memo()`, which only retro.py's calls open and which sets it "
        "back to none on the way out, an exception included",
        "_LOCK_DEPTH": "checked: a call is refused while it shows `_main_lock()` held",
        "RETIRED_KEYS": "a constant table no code writes",
        "_READING": "cleared by `_read_memory()` before each memory reading it keeps",
        "_LAST_READING": "rewritten by `_read_memory()` with each reading, before any reader takes it",
        "factory": "a binding, set to `factory.py`'s globals as the module loads",
        "sdlc": "a binding, set to `sdlc.py`'s globals as the module loads",
        # `board.py`'s caches: `sdlc.py` binds no `board`, and loads it afresh for each `board` call
        # (`_load_board()`), so each call starts them empty (605).
        "_HISTORY": "board.py's, loaded afresh by each `board` call",

### Call 10

Command:
    grep -rn '"gh"' scripts/ plugins/factory/scripts/ | grep -v "^scripts/trackers/github.py" | head -20; grep -rn "spec_from_file_location" scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
    scripts/metrics.py:810:SUBCOMMANDS = ("git", "gh")
    scripts/board.py:1689:        spec = importlib.util.spec_from_file_location(f"sdlc_live_{next(_FRESH)}", path)
    scripts/retro.py:186:    spec = importlib.util.spec_from_file_location(
    scripts/sdlc.py:162:    spec = importlib.util.spec_from_file_location(
    scripts/sdlc.py:9651:        spec = importlib.util.spec_from_file_location(
    scripts/sdlc.py:11601:    spec = importlib.util.spec_from_file_location(
    scripts/sdlc.py:11635:    spec = importlib.util.spec_from_file_location("sdlc_retro", PLUGIN_DIR / "scripts" / "retro.py")
    scripts/sdlc.py:11648:    spec = importlib.util.spec_from_file_location(
    scripts/sdlc.py:11663:    spec = importlib.util.spec_from_file_location(
    scripts/sdlc.py:11678:    spec = importlib.util.spec_from_file_location(
    scripts/sdlc.py:12135:    spec = importlib.util.spec_from_file_location(

### Call 11

Command:
    grep -n "GH_STUB\|GH_LOG\|GH_PLAN\|def world\|def _gh_calls\|gh_stub\|def gate\b\|^def \|^@pytest\|real_gh\|\.host" tests/test_remote_gate.py | head -120
Exit: 0
Stages: 0 0
Output:
    1314:def _pushed_refs(bare: Path) -> set[str]:
    1318:@pytest.mark.parametrize("sig", ["SIGTERM", "SIGINT", "SIGHUP"])
    1319:def test_a_signal_cancels_and_removes_the_ref(world, sig) -> None:
    1347:def test_stale_own_refs_are_swept_and_no_other(world, capsys, fake_time) -> None:
    1376:def _red_record(tmp: Path, ids: list[str]) -> dict[str, str]:
    1393:def _dispatched(w: SimpleNamespace) -> dict[str, str]:
    1398:def test_a_full_run_dispatches_with_nothing_changed(world, capsys, fake_time) -> None:
    1411:def test_a_failed_run_carries_the_ids_in_the_scratch_commit(world, capsys, fake_time) -> None:
    1426:@pytest.mark.parametrize("record", ["unset", "unnamed"])
    1427:def test_a_failed_run_with_no_ids_pushes_nothing(world, capsys, fake_time, record) -> None:
    1437:@pytest.mark.parametrize(
    1441:def test_each_mode_falls_back_naming_its_local_gate(world, capsys, mode, local) -> None:
    1449:@pytest.mark.portable
    1450:def test_main_refuses_any_other_arguments(monkeypatch, capsys) -> None:
    1467:@pytest.mark.portable
    1468:def test_a_full_run_s_shards_hold_the_whole_suite() -> None:
    1485:def test_a_failed_run_s_shards_run_the_named_ids_alone(tmp_path, monkeypatch) -> None:
    1516:@pytest.mark.portable
    1517:def test_the_gate_workflow_is_read_only_and_dispatch_only() -> None:
    1550:def _check_lines(out: str) -> list[str]:

### Call 12

Command:
    grep -n "def gh\|def _call\|def net\|class Gate\|def read_billing\|subprocess\.\|self.env\b\|self.env =" tests/remote_gate.py | head -40
Exit: 0
Stages: 0 0
Output:
    457:        code = subprocess.run(argv, cwd=root, env=run_env).returncode
    775:def read_billing(owner: str, env: dict[str, str], at: dt.datetime) -> dict | None:
    786:            done = subprocess.run(
    793:        except (OSError, ValueError, subprocess.TimeoutExpired):
    849:        done = subprocess.run(
    915:class Gate:
    922:        self.env = {**env, "GIT_TERMINAL_PROMPT": "0", "GH_PROMPT_DISABLED": "1",
    934:    def _call(self, argv: list[str], env: dict | None = None) -> subprocess.CompletedProcess:
    936:            return subprocess.run(
    937:                argv, cwd=self.root, env=env or self.env, capture_output=True, text=True,
    942:        except subprocess.TimeoutExpired:
    945:    def git(self, *args: str, env: dict | None = None) -> subprocess.CompletedProcess:
    948:    def net(self, *args: str) -> subprocess.CompletedProcess:
    954:    def gh(self, *args: str) -> subprocess.CompletedProcess:
    957:    def tail(self, done: subprocess.CompletedProcess) -> str:
    968:                self.env.get(failed_gate.GATE_ENV), self.env.get(failed_gate.ATTEMPT_ENV)
    1011:            env = {**self.env, "GIT_INDEX_FILE": str(copy)}
    1063:            m, _ = impact_gate.ruling(self.env, self.root)
    1066:                changed = impact_gate.changed_of(self.env) or []
    1176:        given = self.env.get("SDLC_CHANGED") if self.mode == "round" else None

### Call 13

Command:
    sed -n 910,960p tests/remote_gate.py; sed -n 775,800p tests/remote_gate.py; sed -n 1060,1110p tests/test_remote_gate.py; sed -n 1290,1350p tests/test_remote_gate.py
Exit: 0
Output:
                    break
                time.sleep(0.1)
            else:
                pytest.fail("the run was never polled")
            time.sleep(0.3)
            proc.send_signal(getattr(signal, sig))
            out, _ = proc.communicate(timeout=120)
        finally:
            if proc.poll() is None:
                proc.kill()
        assert proc.returncode == 128 + getattr(signal, sig), out
        assert [c for c in _gh_calls(world) if c[:2] == ["run", "cancel"]], out
        assert _pushed_refs(world.bare) == set(), out
        assert [p[1] for p in _pushes(world.hook_log)][-1] == ZERO, out


    def test_stale_own_refs_are_swept_and_no_other(world, capsys, fake_time) -> None:
        """R15: a run deletes its own login's refs older than `STALE`, and leaves a fresh one of its
        own, another login's and one whose stamp it can't read."""
        import datetime as dt

### Call 14

Command:
    grep -rn "FAKE_GH_SLEEP\|FAKE_GH_HOLD_PR\|\"sleep\"" tests/*.py | grep -v conftest.py
Exit: 0
Stages: 0 0
Output:
    tests/test_acceptance.py:544:    ("base", "own", "sleep", "passes"), [(1, 5, 3, False), (5, 1, 2, True)], ids=["low", "high"]
    tests/test_base_ci.py:146:    monkeypatch.setenv("FAKE_GH_SLEEP", "5")
    tests/test_evidence_record.py:112:    assert [c["command"].split()[0] for c in calls] == ["git", "ls", "uv", "sed", "sleep", "uv"]
    tests/test_deploy.py:224:    if command.startswith("sleep"):
    tests/test_pr_reading.py:66:        m.setenv("FAKE_GH_HOLD_PR", str(held))
    tests/test_pr_reading.py:266:    monkeypatch.setenv("FAKE_GH_HOLD_PR", str(held))
    tests/test_remote_gate.py:94:time.sleep(answer.get("sleep", 0))
    tests/test_remote_gate.py:209:    monkeypatch.setattr(remote_gate, "sleep", sleep)
    tests/test_remote_gate.py:2007:        "timeout": {"usage": [{"sleep": 5}]},
    tests/test_train.py:3908:        plan[f"{second}:reviewer-{role}"] = {"sleep": 1}
    tests/test_train.py:9526:        f"{names[0]}:builder": {"run": ["rm", "-f", "bad-a.txt"], "reply": reply, "sleep": 1},
    tests/test_train.py:9527:        f"{names[2]}:builder": {"run": ["rm", "-f", "bad-b.txt"], "reply": reply, "sleep": 1},
    tests/train_driver.py:383:time.sleep(entry.get("sleep", 0))

### Call 15

Command:
    sed -n 40,100p tests/test_pr_reading.py; sed -n 255,285p tests/test_pr_reading.py; grep -n "^def test_a_proposal_that_times_out\|^def test_a_failed_reading_is_said\|^def test_every_read_of_a_run_shares\|^def test_a_poll_never_waits\|FAILURES\|_held" tests/test_pr_reading.py | head -30; sed -n 1990,2020p tests/test_remote_gate.py
Exit: 0
Output:
        answers = {
            "403": {"budgets": [failed]},
            "404": {"budgets": [failed]},
            "410": {"usage": [failed]},
            "not json": {"usage": [{"out": "<html>busy</html>"}]},
            "no fields": {"budgets": [{"out": {"total_count": 1}}]},
            "timeout": {"usage": [{"sleep": 5}]},
            "no budget that stops usage": {"budgets": [{"out": _budgets(_budget(stop=False))}]},
            "forecast raises": {},
        }[how]
        plan = json.loads(world.plan.read_text(encoding="utf-8"))
        world.plan.write_text(json.dumps(plan | answers | {"view": [{"out": RED_RUN}]}))
        if how == "timeout":
            monkeypatch.setattr(remote_gate, "BILLING_TIMEOUT", 0.5)
        if how == "forecast raises":

            def raises(*args):
                raise ZeroDivisionError("a bug")

            monkeypatch.setattr(remote_gate, "forecast", raises)

### Call 16

Command:
    sed -n 1,35p tests/test_pr_reading.py; grep -n "def fake\|def remote\|def proposed" -A12 tests/test_pr_reading.py | head -60
Exit: 0
Stages: 0 0
Output:
    @pytest.mark.parametrize(
        "more, approved, refused, behind",
        [
            ({}, False, False, False),
            ({"latestReviews": [APPROVED]}, True, False, False),
    213:def proposed(tmp_path, fake, remote, capsys, monkeypatch) -> Path:
    214-    """A repo whose change 001 close has just proposed."""
    215-    root = pr._repo(tmp_path)
    216-    pr._proposed(root, capsys, monkeypatch)
    217-    return root
    218-
    219-
    220-def _status(root: Path, capsys, monkeypatch, *args: str) -> str:
    221-    """What `status` prints."""
    222-    monkeypatch.chdir(root)
    223-    monkeypatch.setattr("sys.argv", ["sdlc.py", *(args or ["status"])])
    224-    capsys.readouterr()
    225-    assert sdlc.main() == 0

### Call 17

Command:
    grep -n "^def fake\|^def remote\|^def _tracker\|^sdlc\b\|^sdlc =\|^board\|_load\b" tests/test_pull_request.py | head; grep -n "^def fake" -A30 tests/test_pull_request.py | head -45
Exit: 0
Stages: 0 0
Output:
    205-        def pr(self, number: int, **more) -> None:
    206-            prs = [{**p, **(more if p["number"] == number else {})} for p in self()["prs"]]
    207-            self.set(prs=prs)
    208-
    209-        def ran(self, *start: str) -> list[list[str]]:
    210-            return [c for c in self()["calls"] if c[: len(start)] == list(start)]
    211-
    212-    return Fake()
    213-
    214-
    215-def _tracker(home: Path):
    216-    return sdlc._tracker_module("github").make(home, {"archive": {"target": "github"}})
    217-
    218-
    219-CHANGE = {"branch": "001-thing", "base": "main", "title": "A thing", "body": "Why.\n", "sha": "a"}
    220-
    221-
    222-def _never_merges(state: dict) -> None:
    223-    """R5: no call this plugin makes merges a pull request or reviews one."""
    224-    bad = [c for c in state["calls"] if c[:2] in (["pr", "merge"], ["pr", "review"])]

### Call 18

Command:
    sed -n 150,185p scripts/sdlc.py; grep -n "MEMORY_POLL\b" scripts/sdlc.py | head -3
Exit: 0
Stages: 0 0
Output:
    run_records = _load_run_records()

    # Stage 6 is "maintain", which loops back to a new intent rather than being a stage a folder sits
    # in — so it has no entry here. `dropped` is terminal and exempt from artifact checks. `spike` is
    # exploration meant to be thrown away: entered from any stage, left by setting the stage it left,
    # owing nothing, and measured apart from rework at close.
    # The stages, their order, what moves one to the next and each step's guard are declared once, in
    # `run_records.STAGE_LIFECYCLE` (523).
    STAGES = list(run_records.STAGE_LIFECYCLE["states"])

    # What each tier owes. Tier 0 never gets a folder at all, so it isn't listed.
    TIER_ARTIFACTS = {
        1: ["intent.md"],
        2: ["intent.md", "spec.md", "plan.md"],
    }

    4832:# does (237 R10): copies of `factory.py`'s (`MEMORY_POLL`, `MEMORY_PSI`, `MEMORY_FREE`,
    4836:MEMORY_POLL = 5.0
    5573:    reports memory pressure are let go and memory read again every `MEMORY_POLL`, behind the head

### Call 19

Command:
    sed -n 11595,11635p scripts/sdlc.py
Exit: 0
Output:
        FINDINGS,
        ENTRIES,
        CHECKS,
        *run_records.RECORD_PROBES,
    )
    # Bound here so `retro` reads them, and its tests can stand in for them, by these names.
    _project_dirs = metrics._project_dirs


    class _Names:
        """This module's own names, read when retro.py uses them, so a test's stand-in reaches it."""

        def __init__(self, names: dict) -> None:
            self.__dict__ = names


    def _load_retro():
        """`scripts/retro.py`, the retrospective's readers, by path like `metrics.py`. Unlike it,
        retro reads this module's names as `sdlc.<name>`, through a live view of its globals."""
        spec = importlib.util.spec_from_file_location("sdlc_retro", PLUGIN_DIR / "scripts" / "retro.py")

### Call 20

Command:
    sed -n 20,40p tests/test_base_ci.py; sed -n 135,160p tests/test_base_ci.py; sed -n 225,260p tests/test_windows.py; grep -n "gh" tests/test_readiness.py | head -20
Exit: 0
Stages: 0 0
Output:
            if argv[0] == "gh":
                argv = [sys.executable, str(fake), *argv[1:]]
            return real_run(argv, *args, **kwargs)

        monkeypatch.setattr(subprocess, "run", run)
        body = "Filed on the web:\r\nline two\r\n\nOurs: ünïcode\n"
        out = github.Tracker(tmp_path, {})._gh("issue", "edit", "1", "--body-file", "-", stdin=body)
        sent, _, rest = out.stdout.partition("\n")
        assert bytes.fromhex(sent) == body.encode("utf-8")
        assert rest == "next\nlast"
        assert out.stderr == "é\n"
        assert out.returncode == 3
        assert out.args[2:] == ["issue", "edit", "1", "--body-file", "-"]


    def _calls(path: Path | str | ast.AST, name: str) -> list[ast.Call]:
        """Every call in `path` (or in source text, or under a parsed node) to a function or method
    177:        "unreleased", "drift", "next-entry", "bugs", "intake", "closes", "preflight", "nits",
    528:def test_an_unset_land_on_github_is_a_question_for_setup(tmp_path: Path, capsys, gh) -> None:
    542:def test_a_written_land_is_answered_either_way(tmp_path: Path, capsys, gh, value) -> None:

### Call 21

Command:
    grep -rn "NOAUTH\|readiness()" tests/*.py | head; grep -n "real_processes\|markers" -A3 pyproject.toml | head -40
Exit: 0
Stages: 0 0
Output:
    tests/conftest.py:591:    done(1 if os.environ.get("FAKE_GH_NOAUTH") else 0, out="token")
    tests/conftest.py:885:    monkeypatch.delenv("FAKE_GH_NOAUTH", raising=False)
    tests/test_pull_review.py:262:    "not-logged-in": ("env", ("FAKE_GH_NOAUTH", "1"), "12", "gh auth login"),
    tests/test_train.py:3685:    so `_land_readiness()` refuses it) is named for ejection with cause `refusal`, which the loop
    tests/test_upstream.py:174:    monkeypatch.setenv("FAKE_GH_NOAUTH", "1")
    38:markers = [
    39-  "portable: must pass on Windows too; the Windows CI job runs only these",
    40-  "browser: drives a page in Chromium through Playwright; skips when the browser isn't installed, fails then under SDLC_BROWSER=required",
    41-  "real_memory: reads this machine's memory, which every other test stands in for (conftest.py)",
    --
    44:  "real_processes: keeps the landing's real child processes, which test_train.py and test_land.py otherwise run in-process (tests/in_process.py)",
    45-]

### Call 22

Command:
    sed -n 30,50p pyproject.toml; grep -n "REACHES_ALL" -A15 tests/impact_gate.py | head -30; grep -n "def test_every_gate_module_reaches_all" -A25 tests/*.py | head -35
Exit: 0
Stages: 0 0
Output:
    tests/test_impact_gate.py-215-        assert gate in impact_gate.REACHES_ALL
    tests/test_impact_gate.py-216-        assert sorted(found - set(impact_gate.REACHES_ALL)) == [], gate
    tests/test_impact_gate.py-217-
    tests/test_impact_gate.py-218-
    tests/test_impact_gate.py-219-# R4
    tests/test_impact_gate.py-220-
    tests/test_impact_gate.py-221-
    tests/test_impact_gate.py-222-@pytest.mark.parametrize("mode", ["plain", "failed", "static", "rest"])
    tests/test_impact_gate.py-223-def test_only_a_round_reads_the_map(tmp_path: Path, mode: str) -> None:
    tests/test_impact_gate.py-224-    """R4: with a usable map that would cut every test here, a plain run, `--failed`, `--static`
    tests/test_impact_gate.py-225-    and `--rest` each collect exactly what they collect with none."""
    tests/test_impact_gate.py-226-    ids = [*_ids(TARGET), *_ids(RETRO)]
    tests/test_impact_gate.py-227-    held = {i: [impact_gate.file_of(i)] for i in ids}
    tests/test_impact_gate.py-228-    path = _write(tmp_path / "map.json", _map(held, ["README.md", TARGET, RETRO]))
    tests/test_impact_gate.py-229-    told = {impact_gate.MAP_ENV: str(path), "SDLC_CHANGED": "README.md"}
    tests/test_impact_gate.py-230-    assert impact_gate.ruling(told, ROOT)[0] is not None, "the map would narrow a round"
    tests/test_impact_gate.py-231-    args, extra = {
    tests/test_impact_gate.py-232-        "plain": ([TARGET, RETRO], {}),
    tests/test_impact_gate.py-233-        "failed": (["--failed", TARGET, RETRO], {"SDLC_FAILED_IDS": ids[0]}),
    tests/test_impact_gate.py-234-        "static": (["--static"], {}),

### Call 23

Command:
    grep -rn "def test_the_boundary_set_is_named" -A30 tests/ | head -40; grep -n "real_processes" tests/test_land.py tests/conftest.py | head -5
Exit: 0
Stages: 0 0
Output:
    tests/test_land.py-403-        "reopened. Nothing reads it back.\n\n## Outcome\n\nIt can.\n",
    tests/test_land.py-404-        encoding="utf-8",
    tests/test_land.py-405-    )
    tests/test_land.py-406-    message = factory.landing.land_message(tmp_path, folder, "auto", True)
    tests/test_land.py-407-    assert message.splitlines()[0] == "Reopen saved drafts"
    tests/test_land.py-408-    assert "A saved draft can't be reopened. See .sdlc/work/008-reopen-drafts/." in message
    tests/test_land.py-409-    assert "Nothing reads it back" not in message, "the Problem's first sentence only"
    tests/test_land.py-410-    assert message.rstrip().endswith("Refs #8\nSdlc-Landed: by=auto")
    tests/test_land.py-411-    assert "Sdlc-Findings" not in message, "a missing line reads as unanswered, never as clean"
    tests/test_land.py-412-    assert "Refs" not in factory.landing.land_message(tmp_path, folder, "person", False)
    tests/test_land.py-413-    assert "Carried forward" not in message and "Dropped" not in message, "empty, left out"
    tests/test_land.py-414-    assert "How to recover" not in message
    tests/test_land.py-415-
    tests/test_land.py-416-    # 103 R9: ship's paragraphs, read back from notes.md's ticks and decision.md's RECOVER lines,
    tests/test_land.py-417-    # after the body and before the trailers.
    tests/test_land.py:50:    if not request.node.get_closest_marker("real_processes"):
    tests/test_land.py:117:@pytest.mark.real_processes
    tests/test_land.py:143:@pytest.mark.real_processes
    tests/test_land.py:377:    """The tests in `path` carrying `@pytest.mark.real_processes`, as `<file>::<name>`."""
    tests/test_land.py:382:            if "pytest.mark.real_processes" in marks:

### Call 24

Command:
    sed -n 370,386p tests/test_land.py; grep -n "^def test_a_change_closing_an_issue_lands_with_its_closes_line\|^def test_the_plugins_own_pull_request_is_proposed\|^def test_the_plugins_own_merged_pull_request" -B4 tests/test_adoption.py; grep -n "^def test_a_failed_reading_is_said_and_kept\|^def test_every_read_of_a_run_shares_one_limit\|^def test_a_poll_never_waits_for_github\|^def test_a_proposal_that_times_out" -B3 tests/test_pr_reading.py
Exit: 0
Output:
    846:def test_the_plugins_own_merged_pull_request_finishes_through_both_handoffs(
    56-    assert len(fake.ran("pr")) == before + 1
    57-
    58-
    59:def test_a_proposal_that_times_out_or_won_t_start_is_unknown(tmp_path, fake, monkeypatch) -> None:
    --
    405-
    406-
    407-@pytest.mark.parametrize("how", FAILURES)
    408:def test_a_failed_reading_is_said_and_kept(
    --
    444-    assert _views(fake) == was + 1
    445-
    446-
    447:def test_every_read_of_a_run_shares_one_limit(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    --
    695-# ---------------------------------------------------------------- the board
    696-
    697-
    698:def test_a_poll_never_waits_for_github(proposed, tmp_path, fake, monkeypatch) -> None:

### Call 25

Command:
    grep -rln "in_process\.py\|\"in_process\"\|train_driver" tests/*.py scripts/*.py check.sh docs/*.md | head; grep -rn "train_driver" tests/test_*.py | grep -v "^tests/test_train.py\|import" | head
Exit: 0
Stages: 0 0 0
Output:
    tests/factory_helpers.py
    tests/in_process.py
    tests/round_gate.py
    tests/test_autopilot.py
    tests/test_land_pr.py
    tests/test_land.py
    tests/test_indicators.py
    tests/test_round_gate.py
    tests/test_train.py
    tests/uv_run.py
    tests/test_indicators.py:484:    `factory.py` through `train_driver.py`; a cycle between helpers ends, and a test file only
    tests/test_round_gate.py:51:        "tests/train_driver.py",
    tests/test_round_gate.py:605:    assert "tests/train_driver.py" in loads(ROOT / "tests/test_land.py")

### Call 26

Command:
    uv run --group dev python -c "
    import subprocess,sys,os
    print(sys.version)
    try: subprocess.run(['gh', 1], capture_output=True)
    except Exception as e: print(type(e).__name__, e)
    try: os.fsdecode(os.fspath(1))
    except Exception as e: print(type(e).__name__, e)
    "; grep -n "requires-python" pyproject.toml
Exit: 0
Output:
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 12ms
    3.12.12 (main, Oct 28 2025, 11:52:25) [Clang 20.1.4 ]
    TypeError expected str, bytes or os.PathLike object, not int
    TypeError expected str, bytes or os.PathLike object, not int
    7:requires-python = ">=3.11"

### Call 27

Command:
    sed -n 80,95p scripts/upstream.py; grep -n "line-length" pyproject.toml; grep -n "def open_proposals\|def make\b\|^def make" scripts/trackers/github.py
Exit: 0
Output:
    _TRAILER_RE = re.compile(r"\b(Sdlc-[A-Za-z-]+):[^\n]*")
    _SHA_RE = re.compile(r"\b(?=[0-9a-f]*[a-f])(?=[0-9a-f]*\d)[0-9a-f]{7,40}\b")
    _ISSUE_REF_RE = re.compile(r"(?<![\w&])#\d+\b")
    _REMOTE_RE = re.compile(r"[:/]([^/:\s]+)/([^/\s]+?)(?:\.git)?/?$")


    def upstream_tracker(home: Path):
        """The GitHub tracker, by path, whatever `archive.target` says: the plugin's repo is on
        GitHub however the host archives its own changes."""
        return sdlc._tracker_module("github").make(home, sdlc.load_config(home)[0])


    def _upstream_path(root: Path, name: str) -> Path | None:
        where = sdlc._ledger_dir(root)
        return where / name if where else None

    28:line-length = 100
    371:    def open_proposals(self, base: str, limit: int, timeout: float) -> dict:
    1759:def make(home: Path, cfg: dict) -> Tracker:

### Call 28

Command:
    sed -n 9636,9646p scripts/sdlc.py; grep -n "^upstream = \|^upstream=" scripts/sdlc.py
Exit: 0
Output:
    def tracker(home: Path, cfg: dict):
        """The tracker `archive.target` names, or None for `none` (or a name with no module). By path,
        not import: `uv run --script` and the tests put different directories on sys.path."""
        target = cfg["archive"]["target"]
        if target == "none" or target not in ARCHIVE_TARGETS:
            return None
        return _tracker_module(target).make(home, cfg)


    12187:upstream = _load_upstream()

### Call 29

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_fake_gh.py 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
    E         Use -v to get more diff

    tests/test_fake_gh.py:360: AssertionError
    =============================== warnings summary ===============================
    tests/test_fake_gh.py:104
      <path-to-clone>/.claude/worktrees/669-fake-gh-in-process/tests/test_fake_gh.py:104: PytestUnknownMarkWarning: Unknown pytest.mark.real_gh - is this a typo?  You can register custom marks to avoid this warning - for
        @pytest.mark.real_gh

    -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
    =========================== short test summary info ============================
    FAILED tests/test_fake_gh.py::test_both_transports_answer_alike - AttributeEr...
    FAILED tests/test_fake_gh.py::test_a_bad_argument_is_refused_as_a_process_would
    FAILED tests/test_fake_gh.py::test_a_tracker_call_starts_no_gh_process - Asse...
    FAILED tests/test_fake_gh.py::test_threads_share_one_state - AssertionError: ...
    FAILED tests/test_fake_gh.py::test_a_hang_knob_in_process_names_the_marker - ...
    FAILED tests/test_fake_gh.py::test_the_stand_in_is_undone_and_loads_nothing
    FAILED tests/test_fake_gh.py::test_the_real_gh_set_is_named - AssertionError:...
    FAILED tests/test_fake_gh.py::test_readiness_asks_through_gh_alone - Assertio...
    FAILED tests/test_fake_gh.py::test_every_gh_process_the_tracker_starts_is_gh_s
    9 failed, 2 passed, 1 warning in 7.49s

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/conftest.py")
    t = p.read_text(encoding="utf-8")
    start = t.index("# GitHub, as a fake `gh` on PATH")
    end = t.index('@pytest.fixture\ndef gh(')
    new = '''# GitHub, as a fake `gh` that keeps its issues in a JSON file, so the tests that reach the tracker
    # run offline (669): `tests/fake_gh.py`'s `answer()`, called by this script on PATH as a process,
    # and in the test's own process behind `Tracker._gh` (`fake_gh.stand_in()`).
    FAKE_GH = f"""#!/usr/bin/env python3
    import importlib.util, os, sys

    spec = importlib.util.spec_from_file_location("fake_gh", {str(Path(fake_gh.__file__).resolve())!r})
    fake = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fake)
    code, out, err = fake.answer(sys.argv[1:], sys.stdin.read, dict(os.environ), fake.wait)
    sys.stdout.write(out)
    sys.stderr.write(err)
    sys.exit(code)
    """


    '''
    t = t[:start] + new + t[end:]
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    grep -n "^import\|^from" tests/conftest.py
Exit: 0
Output:
    3:from __future__ import annotations
    5:import json
    6:import os
    7:import subprocess
    8:import sys
    9:from pathlib import Path
    10:from types import ModuleType
    12:import pytest
    443:import importlib.util, os, sys
    489:import json, os, re, sys

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/conftest.py")
    t = p.read_text(encoding="utf-8")
    t = t.replace("import pytest\n", "import fake_gh\nimport pytest\n", 1)
    old_walk = '''def _scripts_that_read_memory() -> list[ModuleType]:
        """Every copy of `factory.py` and `sdlc.py` the test modules loaded by path (each a global of
        some module in `sys.modules`, never one itself): those with a `memory_pressure()`."""
        found: dict[int, ModuleType] = {}
        for module in list(sys.modules.values()):
            for value in list(getattr(module, "__dict__", {}).values()):
                if isinstance(value, ModuleType) and hasattr(value, "MEMORY_POLL"):
                    found[id(value)] = value
        return list(found.values())
    '''
    new_walk = '''def _scripts_with(name: str) -> list[ModuleType]:
        """Every copy of a script the test modules loaded by path (each a global of some module in
        `sys.modules`, never one itself) that holds `name`."""
        found: dict[int, ModuleType] = {}
        for module in list(sys.modules.values()):
            for value in list(getattr(module, "__dict__", {}).values()):
                if isinstance(value, ModuleType) and hasattr(value, name):
                    found[id(value)] = value
        return list(found.values())


    def _scripts_that_read_memory() -> list[ModuleType]:
        """Every copy of `factory.py` and `sdlc.py` the test modules loaded by path: those with a
        `memory_pressure()`."""
        return _scripts_with("MEMORY_POLL")
    '''
    assert old_walk in t
    t = t.replace(old_walk, new_walk)
    old_fx = '''@pytest.fixture
    def gh(tmp_path: Path, monkeypatch):
        """The fake gh on PATH; returns a reader for its state."""'''
    new_fx = '''@pytest.fixture
    def gh(tmp_path: Path, monkeypatch, request):
        """The fake gh on PATH, answered in this process behind `Tracker._gh` on every loaded copy of
        `sdlc.py` unless the test is marked `real_gh` (669); returns a reader for its state. Its
        teardown fails a test whose in-process call refused to wait (`fake_gh.check_refusals()`)."""'''
    assert old_fx in t
    t = t.replace(old_fx, new_fx)
    old_ret = '''    monkeypatch.delenv("FAKE_GH_PAGE", raising=False)
        return lambda: ('''
    new_ret = '''    monkeypatch.delenv("FAKE_GH_PAGE", raising=False)
        if not request.node.get_closest_marker("real_gh"):
            fake_gh.stand_in(monkeypatch, bin_dir / "gh", _scripts_with("_tracker_module"))
            request.addfinalizer(lambda: fake_gh.check_refusals(request.node.nodeid))
        return lambda: ('''
    assert old_ret in t
    t = t.replace(old_ret, new_ret)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_fake_gh.py 2>&1 | tail -40
Exit: 0
Stages: 1 0
Output:
    >       assert found == ["_gh"], found
    E       AssertionError: ['_gh', 'readiness']
    E       assert ['_gh', 'readiness'] == ['_gh']
    E
    E         Left contains one more item: 'readiness'
    E         Use -v to get more diff

    tests/test_fake_gh.py:359: AssertionError
    =============================== warnings summary ===============================
    tests/test_fake_gh.py:104
      <path-to-clone>/.claude/worktrees/669-fake-gh-in-process/tests/test_fake_gh.py:104: PytestUnknownMarkWarning: Unknown pytest.mark.real_gh - is this a typo?  You can register custom marks to avoid this warning - for
        @pytest.mark.real_gh

    -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
    =========================== short test summary info ============================
    FAILED tests/test_fake_gh.py::test_both_transports_answer_alike - AssertionEr...
    FAILED tests/test_fake_gh.py::test_the_real_gh_set_is_named - AssertionError:...
    FAILED tests/test_fake_gh.py::test_readiness_asks_through_gh_alone - Assertio...
    FAILED tests/test_fake_gh.py::test_every_gh_process_the_tracker_starts_is_gh_s
    4 failed, 7 passed, 1 warning in 0.82s

### Call 32

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_fake_gh.py::test_both_transports_answer_alike 2>&1 | grep -E "^E" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ['issue', 'create', '--title', 'One', '--label', 'bug', ...]
    E           assert {'issues': [{..., 'writes': 1} == {'issues': [{..., 'writes': 1}
    E
    E             Omitting 2 identical items, use -vv to show
    E             Differing items:
    E             {'issues': [{'number': 1, 'title': 'One', 'url': 'https://github.com/o/r/issues/1', 'state': 'OPEN', ...}]} != {'issues': [{'number': 1, 'title': 'One', 'url': 'https://github.com/o/r/issues/1', 'state': 'OPEN', ...}]}
    E             Use -v to get more diff

### Call 33

Command:
    printf 'a\r\nb\rc\n' | python3 -c "import sys; print(repr(sys.stdin.read())); print(sys.stdin)"; printf 'a\r\nb\rc\n' | /usr/bin/env python3 -c "import sys; print(repr(sys.stdin.read()))"
Exit: 0
Stages: 0 0
Output:
    'a\r\nb\rc\n'
    <_io.TextIOWrapper name='<stdin>' mode='r' encoding='utf-8'>
    'a\r\nb\rc\n'

### Call 34

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_fake_gh.py::test_both_transports_answer_alike 2>&1 | grep -E "^E|passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 1 warning in 0.60s

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import re
    names = {
     "test_base_ci.py": ["test_a_hanging_gh_is_unknown"],
     "test_pr_reading.py": ["test_a_proposal_that_times_out_or_won_t_start_is_unknown", "test_a_failed_reading_is_said_and_kept", "test_every_read_of_a_run_shares_one_limit", "test_a_poll_never_waits_for_github"],
     "test_adoption.py": ["test_a_change_closing_an_issue_lands_with_its_closes_line", "test_the_plugins_own_pull_request_is_proposed_through_both_handoffs", "test_the_plugins_own_merged_pull_request_finishes_through_both_handoffs"],
     "test_remote_gate.py": ["test_every_gh_call_names_github_com", "test_a_signal_cancels_and_removes_the_ref"],
    }
    for f, fns in names.items():
        p = Path("tests") / f
        t = p.read_text(encoding="utf-8")
        for fn in fns:
            m = re.search(rf"^def {fn}\(", t, re.M)
            assert m, fn
            t = t[:m.start()] + "@pytest.mark.real_gh\n" + t[m.start():]
        p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    git diff --stat; uv run --group dev pytest -q -p no:randomly tests/test_fake_gh.py 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
     pyproject.toml             |   1 +
     scripts/trackers/github.py |   2 +-
     tests/conftest.py          | 464 +++------------------------------------------
     tests/test_adoption.py     |   3 +
     tests/test_base_ci.py      |   1 +
     tests/test_pr_reading.py   |   4 +
     tests/test_remote_gate.py  |   2 +
     7 files changed, 42 insertions(+), 435 deletions(-)

    tests/test_fake_gh.py:322: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_fake_gh.py::test_the_real_gh_set_is_named - AssertionError:...
    1 failed, 10 passed in 1.06s

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_fake_gh.py")
    t = p.read_text(encoding="utf-8")
    start = t.index("@pytest.fixture\ndef no_gh_process")
    end = t.index("def _script()")
    t = t[:start] + t[end:]
    p.write_text(t, encoding="utf-8", newline="\n")
    c = Path("tests/conftest.py")
    ct = c.read_text(encoding="utf-8")
    anchor = "# Claude Code, as a fake `claude` on PATH"
    fx = '''@pytest.fixture
    def no_gh_process(monkeypatch) -> list[list]:
        """`subprocess.Popen` refusing any argv whose first element is `gh`, so a test proves its
        `gh` calls were answered in-process (669); gives each argv refused."""
        refused: list[list] = []

        class NoGh(subprocess.Popen):
            def __init__(self, args, *rest, **kwargs) -> None:
                if isinstance(args, (list, tuple)) and args and args[0] == "gh":
                    refused.append(list(args))
                    raise AssertionError(f"a gh process was started: {args}")
                super().__init__(args, *rest, **kwargs)

        monkeypatch.setattr(subprocess, "Popen", NoGh)
        return refused


    '''
    ct = ct.replace(anchor, fx + anchor, 1)
    c.write_text(ct, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_fake_gh.py 2>&1 | tail -2
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_fake_gh.py::test_the_real_gh_set_is_named - AssertionError:...
    1 failed, 10 passed in 1.10s

### Call 37

Command:
    sed -n 1550,1580p tests/test_remote_gate.py; tail -30 tests/test_remote_gate.py; grep -n "Gate(" tests/test_remote_gate.py | head
Exit: 0
Stages: 1 0
Output:
        assert "warn: yes" in out and "left: $0.50" in out and "rate a day: $4.00" in out, out
        assert "resets: 2027-01-01" in out and "runs out: 2026-12-15" in out, out
        assert OWNER not in out and "gate-mirror" not in out, out
        assert len(_billing_calls(world)) == 2
        _billing_world(world, budget=1000)
        _billing_cache(world, {"budget": 30, "net": 29.5, "through": None, "day_gross": 4},
                       rechecked=True)  # fmt: skip
        assert remote_gate.main(["budget"]) == 0
        assert "warn: yes" in capsys.readouterr().out, "through a rechecked cache"
        assert len(_billing_calls(world)) == 2
        assert remote_gate.main(["budget", "--fresh"]) == 0
        assert "warn: no" in capsys.readouterr().out
        assert len(_billing_calls(world)) == 4
        assert remote_gate.budget_warning(world.repo, world.env) is None, "the cache was rewritten"
        _plan(world, budgets=[{"code": 1, "err": "HTTP 403"}])
        assert remote_gate.main(["budget", "--fresh"]) == 75
        said = capsys.readouterr()
        assert "warn" not in said.out and OWNER not in said.out + said.err, said
        assert remote_gate.main(["budget", "--now"]) == 2
        assert "budget [--fresh]" in capsys.readouterr().err

### Call 38

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_remote_gate.py -k "answers_alike_both_ways or starts_no_gh_process" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       NameError: name '_gate_gh' is not defined
    E       AssertionError: The remote gate couldn't run: AssertionError: a gh process was started: ['gh', 'api', 'repos/the gate mirror', '--jq', '.private', '--hostname', 'github.com']. The gate to run here: ./check.sh --round.
    E
    E       assert 75 == 0
    2 failed, 139 deselected in 0.60s

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_remote_gate.py")
    t = p.read_text(encoding="utf-8")
    start = t.index("# The stand-in `gh`: logs its arguments")
    end = t.index("GH_SHIM = ")
    new = '''# The stand-in `gh`: logs its arguments, one JSON list a line, then answers from the plan file
    # `GH_PLAN` by the kind of call, the nth answer for its nth call and the last one after, with
    # `{id}` replaced by the gate id the dispatch was given. One function, `stub()`, run as a script
    # by the shim on `PATH` and called in this process by `_gate_gh()` (669).
    GH_STUB = r"""
    import json, os, sys, time
    from pathlib import Path


    def stub(args, env, hang):
        log = Path(env["GH_LOG"])
        with log.open("a", encoding="utf-8", newline="\\n") as f:
            f.write(json.dumps(args) + "\\n")
        with Path(env["GH_LOG"] + ".host").open("a", encoding="utf-8", newline="\\n") as f:
            f.write(env.get("GH_HOST", "") + "\\n")
        if args[:2] == ["api", "user"]:
            key = "login"
        elif args[:1] == ["api"] and "/settings/billing/budgets" in args[1]:
            key = "budgets"
        elif args[:1] == ["api"] and "/settings/billing/usage" in args[1]:
            key = "usage"
        elif args[:1] == ["api"] and "/contents/" not in args[1]:
            key = "private"
        elif args[:1] == ["api"]:
            key = "contents"
        elif args[:2] == ["workflow", "run"]:
            key = "dispatch"
        elif args[:2] == ["run", "list"]:
            key = "list"
        elif args[:2] == ["run", "view"]:
            key = "logs" if "--log-failed" in args else "times" if "--log" in args else "view"
        elif args[:2] == ["run", "cancel"]:
            key = "cancel"
        else:
            key = "other"
        plan = json.loads(Path(env["GH_PLAN"]).read_text(encoding="utf-8"))
        answers = plan.get(key) or [{}]
        count = Path(env["GH_PLAN"] + "." + key)
        n = int(count.read_text(encoding="utf-8")) if count.exists() else 0
        count.write_text(str(n + 1), encoding="utf-8", newline="\\n")
        answer = answers[min(n, len(answers) - 1)]
        ident = ""
        for line in log.read_text(encoding="utf-8").splitlines():
            for arg in json.loads(line):
                if arg.startswith("id="):
                    ident = arg[3:]
        out = answer.get("out", "")
        out = out if isinstance(out, str) else json.dumps(out)
        if answer.get("sleep", 0) > 0:
            hang(answer["sleep"])
        return answer.get("code", 0), out.replace("{id}", ident), answer.get("err", "").replace("{id}", ident)


    if __name__ == "__main__":
        code, out, err = stub(sys.argv[1:], os.environ, time.sleep)
        sys.stdout.write(out)
        sys.stderr.write(err)
        sys.exit(code)
    """
    # `stub()`, for the in-process side.
    _STUB: dict = {"__name__": "gh_stub"}
    exec(compile(GH_STUB, "gh_stub.py", "exec"), _STUB)


    def _gate_gh(w: SimpleNamespace, real):
        """A `Gate.gh` that runs `stub()` in this process, under the call's own environment, where
        `PATH` there finds the world's shim, and calls `real` wherever else it would reach. A plan
        answer that sleeps is refused, as `fake_gh` refuses a wait, and fails the test."""
        shim = os.path.normcase(os.path.abspath(w.tmp / "bin" / "gh"))

        def refuse(seconds: float) -> None:
            fake_gh.refuse("sleep", seconds)

        def gh(self, *args: str) -> subprocess.CompletedProcess:
            found = shutil.which("gh", path=self.env.get("PATH"))
            if not found or os.path.normcase(os.path.abspath(found)) != shim:
                return real(self, *args)
            try:
                code, out, err = _STUB["stub"](list(args), self.env, refuse)
            except fake_gh.Refused as e:
                code, out, err = 1, "", f"{e}\\n"
            # As `_call`'s text mode reads a process's streams.
            text = [s.replace("\\r\\n", "\\n").replace("\\r", "\\n") for s in (out, err)]
            return subprocess.CompletedProcess(["gh", *args], code, *text)

        return gh


    '''
    t = t[:start] + new + t[end:]
    t = t.replace("import impact_gate\nimport pytest\n", "import fake_gh\nimport impact_gate\nimport pytest\n", 1)
    t = t.replace("import re\nimport signal\n", "import re\nimport shutil\nimport signal\n", 1)
    old = '''@pytest.fixture
    def world(tmp_path: Path) -> SimpleNamespace:
        """A checkout with a commit, a staged edit, an unstaged one, an untracked file and an ignored
        one, `gate.mirror` set; a bare mirror with `main`, reached through `insteadOf`, its hook
        logging; an `origin` with a hook of its own; and the stand-in `gh` on `PATH`, answering as a
        passing run would."""'''
    new_fx = '''@pytest.fixture
    def world(tmp_path: Path, request, monkeypatch) -> SimpleNamespace:
        """A checkout with a commit, a staged edit, an unstaged one, an untracked file and an ignored
        one, `gate.mirror` set; a bare mirror with `main`, reached through `insteadOf`, its hook
        logging; an `origin` with a hook of its own; and the stand-in `gh` on `PATH`, answering as a
        passing run would, and answering `Gate.gh` in this process unless the test is marked
        `real_gh` (669)."""'''
    assert old in t
    t = t.replace(old, new_fx)
    old_end = '''    _billing_cache(w, None)
        return w
    '''
    new_end = '''    _billing_cache(w, None)
        if not request.node.get_closest_marker("real_gh"):
            fake_gh.REFUSALS.clear()
            monkeypatch.setattr(remote_gate.Gate, "gh", _gate_gh(w, remote_gate.Gate.gh))
            request.addfinalizer(lambda: fake_gh.check_refusals(request.node.nodeid))
        return w
    '''
    assert t.count(old_end) == 1
    t = t.replace(old_end, new_end)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_remote_gate.py -k "answers_alike_both_ways or starts_no_gh_process" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    2 passed, 139 deselected in 1.53s

### Call 40

Command:
    sed -n 46,135p tests/test_remote_gate.py
Exit: 0
Output:
        `PATH` there finds the world's shim, and calls `real` wherever else it would reach. A plan
        answer that sleeps is refused, as `fake_gh` refuses a wait, and fails the test."""
        shim = os.path.normcase(os.path.abspath(w.tmp / "bin" / "gh"))

        def refuse(seconds: float) -> None:
            fake_gh.refuse("sleep", seconds)

        def gh(self, *args: str) -> subprocess.CompletedProcess:
            found = shutil.which("gh", path=self.env.get("PATH"))
            if not found or os.path.normcase(os.path.abspath(found)) != shim:
                return real(self, *args)
            try:
                code, out, err = _STUB["stub"](list(args), self.env, refuse)
            except fake_gh.Refused as e:
                code, out, err = 1, "", f"{e}\n"
            # As `_call`'s text mode reads a process's streams.
            text = [s.replace("\r\n", "\n").replace("\r", "\n") for s in (out, err)]
            return subprocess.CompletedProcess(["gh", *args], code, *text)

        return gh

### Call 41

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_remote_gate.py")
    t = p.read_text(encoding="utf-8")
    old = '''        except fake_gh.Refused as e:
                code, out, err = 1, "", f"{e}\\n"
    '''
    new = '''        except fake_gh.Refused as e:
                code, out, err = 1, "", f"{e}\\n"
            except Exception:
                # As the shim's process would crash: exit 1, its traceback on stderr.
                code, out, err = 1, "", traceback.format_exc()
    '''
    assert old in t
    t = t.replace(old, new)
    old2 = '''    return answer.get("code", 0), out.replace("{id}", ident), answer.get("err", "").replace("{id}", ident)
    '''
    new2 = '''    err = answer.get("err", "")
        return answer.get("code", 0), out.replace("{id}", ident), err.replace("{id}", ident)
    '''
    assert old2 in t
    t = t.replace(old2, new2)
    t = t.replace("import time\nfrom pathlib import Path\nfrom types import SimpleNamespace\n", "import time\nimport traceback\nfrom pathlib import Path\nfrom types import SimpleNamespace\n", 1)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    grep -n "^import traceback" tests/test_remote_gate.py; uv run --group dev ruff check tests/ scripts/trackers/github.py; uv run --group dev ruff format --check tests/ scripts/
Exit: 1
Output:
    451 |         if commits in ("empty", "fail"):
        -             words = "Git Repository is empty. (HTTP 409)" if commits == "empty" else "boom (HTTP 500)"
    452 +             words = (
    453 +                 "Git Repository is empty. (HTTP 409)" if commits == "empty" else "boom (HTTP 500)"
    454 +             )
    455 |             warn(f"gh: {words}")
        |

    unformatted: File would be reformatted
        --> tests/test_remote_gate.py:1393:33
         |
    1392 |         plan_file.write_text(json.dumps(plan), newline="\n")
         -         gate = remote_gate.Gate(world.repo, world.env | {"GH_LOG": str(log), "GH_PLAN": str(plan_file)})
    1393 +         gate = remote_gate.Gate(
    1394 +             world.repo, world.env | {"GH_LOG": str(log), "GH_PLAN": str(plan_file)}
    1395 +         )
    1396 |         answers = [call(gate, *argv) for argv in GATE_CALLS]
         |

    2 files would be reformatted, 234 files already formatted

### Call 42

Command:
    uv run --group dev ruff format tests/fake_gh.py tests/test_remote_gate.py && uv run --group dev ruff check tests/ scripts/trackers/github.py
Exit: 1
Output:
    2 files reformatted
    E501 Line too long (101 > 100)
       --> tests/fake_gh.py:299:101
        |
    297 |         if bare and p["state"] == "OPEN":
    298 |             seen = subprocess.run(
    299 |                 ["git", "-C", bare, "rev-parse", "--verify", "-q", "refs/heads/" + p["headRefName"]],
        |                                                                                                     ^
    300 |                 capture_output=True, encoding="utf-8",
    301 |             )  # fmt: skip
        |

    Found 1 error.

### Call 43

Command:
    uv run --group dev ruff check tests/ scripts/ && uv run --group dev ruff format --check tests/ scripts/ && uv run --group dev pytest -q -p no:randomly -n 1 tests/test_fake_gh.py tests/test_remote_gate.py tests/test_readiness.py 2>&1 | tail -4
Exit: 0
Stages: 1 0
Output:
    All checks passed!
    236 files already formatted
    =========================== short test summary info ============================
    FAILED tests/test_remote_gate.py::test_a_failed_impact_carry_leaves_the_tree_as_added[write]
    FAILED tests/test_remote_gate.py::test_a_planted_impact_file_never_reaches_the_runner[a failed carry]
    2 failed, 191 passed in 60.52s (0:01:00)

### Call 44

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_remote_gate.py::test_a_failed_impact_carry_leaves_the_tree_as_added" 2>&1 | grep -E "^E |passed|failed" | head -20; git stash list | head -2
Exit: 0
Stages: 0 0
Output:
    __________ test_a_failed_impact_carry_leaves_the_tree_as_added[write] __________
    world = namespace(repo=PosixPath('<tmp>/pytest-of-<user>/pytest-4143/tes...olders/77/7hp7dyv131s3j_278136t8cr0000gn/T/pytest-of-<user>/pytest-4143/test_a_failed_impact_carry_lea1/plan
        def test_a_failed_impact_carry_leaves_the_tree_as_added(
    E       AssertionError: The remote gate couldn't run: the gate mirror is not a private repo, or `gh` can't say it is. The gate to run here: ./check.sh --round.
    E
    E       assert 75 == 0
    FAILED tests/test_remote_gate.py::test_a_failed_impact_carry_leaves_the_tree_as_added[write]
    1 failed, 1 passed in 1.75s

### Call 45

Command:
    grep -n "def test_a_failed_impact_carry_leaves_the_tree_as_added" -A22 tests/test_remote_gate.py
Exit: 0
Output:
    965-    """657 R10: a carry that fails at any step leaves the index as `git add -A` made it, less any
    966-    `IMPACT_PATH`: the gate runs and passes, its tree holds the worktree and no `IMPACT_PATH`."""
    967-    _, env = _round_with_map(world)
    968-
    969-    def broken(*args, **kwargs):
    970-        raise OSError("the carry broke")
    971-
    972-    target = {"ruling": (impact_gate, "ruling"), "write": (remote_gate.json, "dumps")}[step]
    973-    monkeypatch.setattr(*target, broken)
    974-    if step == "write":
    975-        monkeypatch.setattr(remote_gate.Gate, "carry_times", lambda self, folder, env: None)
    976-    code, out = _gate(world, capsys, **env)
    977-    assert code == 0, out
    978-    files = _pushed_files(world)[1]
    979-    assert remote_gate.IMPACT_PATH not in files and {"new.txt", "staged.txt"} <= files, files
    980-
    981-
    982-@pytest.mark.parametrize("how", ["no usable map", "a failed carry"])
    983-def test_a_planted_impact_file_never_reaches_the_runner(
    984-    world, capsys, fake_time, monkeypatch, how

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_remote_gate.py")
    t = p.read_text(encoding="utf-8")
    s = t.index('GH_STUB = r"""')
    e = t.index('"""', s + 15)
    stub = t[s:e]
    new = stub.replace('import json, os, sys, time\nfrom pathlib import Path\n',
     'import os, sys, time\n# Bound once, at load: a test may stand in for `json.dumps` in its own process, where the\n# stub runs too (`test_a_failed_impact_carry_leaves_the_tree_as_added`).\nfrom json import dumps, loads\nfrom pathlib import Path\n')
    new = new.replace("json.dumps(", "dumps(").replace("json.loads(", "loads(")
    assert new.count("dumps(") == 2 and new.count("loads(") == 2, (new.count("dumps("), new.count("loads("))
    t = t[:s] + new + t[e:]
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q -p no:randomly -n 1 tests/test_remote_gate.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .....................................................................    [100%]
    141 passed in 55.30s

### Call 47

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_impact_gate.py::test_every_gate_module_reaches_all 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: tests/conftest.py
    E           assert ['tests/fake_gh.py'] == []
    E
    E             Left contains one more item: 'tests/fake_gh.py'
    E             Use -v to get more diff

### Call 48

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_impact_gate.py tests/test_fake_gh.py 2>&1 | tail -2; git grep -n "REACHES_ALL\|conftest.py.*round_gate\|tests/conftest.py" -- docs README.md tests/round_gate.py tests/test_round_gate.py | head
Exit: 0
Stages: 0 0
Output:
    ......................................................                   [100%]
    54 passed in 6.87s
    docs/CONTRIBUTING.md:89:It's offline: GitHub is driven through a fake `gh` on `PATH` (`tests/conftest.py`), and
    docs/CONTRIBUTING.md:141:which `tests/conftest.py` leaves out the
    docs/CONTRIBUTING.md:166:`SDLC_CHANGED` is set, and every changed path is one the map knows and none is in `REACHES_ALL`
    docs/CONTRIBUTING.md:260:`--failed` (`SDLC_FAILED_IDS`, which `tests/conftest.py` takes in place of the record); with none
    docs/CONTRIBUTING.md:733:`tests/conftest.py` does.

### Call 49

Command:
    sed -n 89,95p docs/CONTRIBUTING.md; git grep -n "fake .gh\|fake gh\|FAKE_GH\b" -- docs README.md AGENTS.md plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    It's offline: GitHub is driven through a fake `gh` (`tests/fake_gh.py`) that answers in the test's
    own process, behind `Tracker._gh`, and is still a script on `PATH` for child processes; the tests
    marked `real_gh`, named in `REAL_GH_TESTS`, keep a real `gh` process, since only one can time out.
    `tests/test_adoption.py` runs a change from `new` to `close` in a bare scratch repo through
    `uv run --script`, which is the test that the plugin works in a repo that isn't the one it came
    from. A run that collects no tests is a failure. The tests run in parallel (`pytest-xdist`), so
    none may depend on running alone or in order. `check.sh` runs as many workers as `SDLC_CPUS` when
    docs/CONTRIBUTING.md:89:It's offline: GitHub is driven through a fake `gh` (`tests/fake_gh.py`) that answers in the test's

### Call 50

Command:
    ls .sdlc/work/ | head; for d in $(git log --diff-filter=A --name-only --format= -- '.sdlc/work/*/checks.md' | head -5); do echo "== $d"; done; git log --all --format=%H -n 300 -- '*/checks.md' | head -3
Exit: 0
Output:
    669-fake-gh-in-process
    inbox.md
    == .sdlc/work/666-close-refuses-when-github-is-unreachable/checks.md
    == .sdlc/work/668-train-tests-keep-light-listing/checks.md
    == .sdlc/work/665-gate-queue-says-which-wait/checks.md
    == .sdlc/work/660-reports-reads-and-fixed-nits/checks.md
    == .sdlc/work/662-checkout-v7-setup-uv-v10/checks.md
    2a4fada8f99d162b77944645ab7a566e64966c7c
    449c9d51227b41d814fd06775002c014a5e150ce
    94e9561e735ed91e5cbd23ef1f8d8df6bc1da715

### Call 51

Command:
    for f in 666-close-refuses-when-github-is-unreachable 668-train-tests-keep-light-listing 660-reports-reads-and-fixed-nits; do c=$(git log --format=%H -n1 --diff-filter=A -- .sdlc/work/$f/checks.md); git show $c:.sdlc/work/$f/checks.md | sed -n '/^## /,$p' | head -40; done
Exit: 0
Output:
    ```sh
    grep -qzE '##[[:space:]]answers[[:space:]]+The[[:space:]]+person[[:space:]]+answered[^#]*-[[:space:]]+BUILT:[[:space:]]+D<n>:[[:space:]]+<what[[:space:]]+you[[:space:]]+built>' plugins/factory/prompts/patch.md
    grep -czE '##[[:space:]]main[[:space:]]+[^#]*-[[:space:]]+BUILT:' plugins/factory/prompts/patch.md | grep -qx 0
    ```

    ## The docs say a read outside the checkout is slot-free

    R11: the factory README's *Per-command slots*, `MACHINE.md` and `REFERENCE.md` say a regular file
    outside the checkout is read slot-free and `/dev`, a FIFO or a directory is not; only rewording
    them back could fail this.

    ```sh
    grep -qzE 'outside[[:space:]]+the[[:space:]]+folder[[:space:]]+it[[:space:]]+runs[[:space:]]+in[[:space:]]+but[[:space:]]+a[[:space:]]+regular[[:space:]]+file' plugins/factory/README.md
    grep -qzE '`/proc`[[:space:]]+or[[:space:]]+`/sys`,[[:space:]]+a[[:space:]]+FIFO,[[:space:]]+a[[:space:]]+socket,[[:space:]]+a[[:space:]]+directory' plugins/factory/README.md
    grep -qzE 'or[[:space:]]+a[[:space:]]+regular[[:space:]]+file[[:space:]]+outside[[:space:]]+it,[[:space:]]+with' plugins/factory/MACHINE.md
    grep -qzE 'naming[[:space:]]+`/dev`,[[:space:]]+a[[:space:]]+FIFO[[:space:]]+or[[:space:]]+a[[:space:]]+directory' plugins/factory/MACHINE.md
    grep -qzE 'a[[:space:]]+regular[[:space:]]+file[[:space:]]+outside[[:space:]]+it,[[:space:]]+takes[[:space:]]+no[[:space:]]+slot' docs/REFERENCE.md
    grep -qzE 'anything[[:space:]]+under[[:space:]]+`/dev`,[[:space:]]+a[[:space:]]+FIFO[[:space:]]+or[[:space:]]+a[[:space:]]+directory' docs/REFERENCE.md
    ```

### Call 52

Command:
    git diff -- 'tests/test_*.py' | grep -E '^-[^-]' 
Exit: 0
Stages: 0 0
Output:
    -    key = "other"
    -plan = json.loads(Path(os.environ["GH_PLAN"]).read_text(encoding="utf-8"))
    -answers = plan.get(key) or [{}]
    -count = Path(os.environ["GH_PLAN"] + "." + key)
    -n = int(count.read_text(encoding="utf-8")) if count.exists() else 0
    -count.write_text(str(n + 1), encoding="utf-8", newline="\n")
    -answer = answers[min(n, len(answers) - 1)]
    -ident = ""
    -for line in log.read_text(encoding="utf-8").splitlines():
    -    for arg in json.loads(line):
    -        if arg.startswith("id="):
    -            ident = arg[3:]
    -out = answer.get("out", "")
    -out = out if isinstance(out, str) else json.dumps(out)
    -sys.stdout.write(out.replace("{id}", ident))
    -sys.stderr.write(answer.get("err", "").replace("{id}", ident))
    -time.sleep(answer.get("sleep", 0))
    -sys.exit(answer.get("code", 0))
    -def world(tmp_path: Path) -> SimpleNamespace:
    -    passing run would."""

### Call 53

Command:
    B=$(git merge-base HEAD main); for n in 1 2 3; do SDLC_BASE=$B uv run --quiet --script scripts/sdlc.py accept --help >/dev/null 2>&1; done; uv run --quiet --script scripts/sdlc.py accept 669 2>&1 | tail -15
Exit: 0
Output:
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

### Call 54

Command:
    uv run --quiet --script scripts/sdlc.py accept 669 2>&1 | grep -E '"name"|"passed"|"seconds"'
Exit: 0
Stages: 0 0
Output:
          "name": "No test renamed, merged or deleted",
          "passed": true,
          "seconds": 17.3,
          "name": "CONTRIBUTING says where the fake answers",
          "passed": true,
          "seconds": 0.0,
          "name": "tests/remote_gate.py is unchanged",
          "passed": true,
          "seconds": 0.0,
      "passed": true,

### Call 55

Command:
    time uv run --group dev pytest -q -p no:randomly tests/test_register_github.py tests/test_upstream.py tests/test_readiness.py tests/test_base_ci.py tests/test_pr_reading.py tests/test_archive.py 2>&1 | tail -8
Exit: 0
Stages: 0
Output:
    ........................................................................ [ 15%]
    ........................................................................ [ 30%]
    ........................................................................ [ 45%]
    ........................................................................ [ 60%]
    ........................................................................ [ 75%]
    ........................................................................ [ 90%]
    .............................................                            [100%]
    477 passed in 190.49s (0:03:10)
    uv run --group dev pytest -q -p no:randomly tests/test_register_github.py      81.25s user 72.36s system 80% cpu 3:10.64 total
    tail -8  0.00s user 0.00s system 0% cpu 3:10.64 total

### Call 56

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_fake_gh.py::test_both_transports_answer_alike 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ['issue', 'create', '--title', 'One', '--label', 'bug', ...]
    E           assert {'issues': [{..., 'writes': 1} == {'issues': [{..., 'writes': 1}
    E
    E             Omitting 2 identical items, use -vv to show

### Call 57

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_fake_gh.py::test_both_transports_answer_alike 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ['issue', 'view', '1', '--json', 'number,title,labels,comments,body,state']
    E           assert (['gh', 'issu...OPEN"}\n', '') == (['gh', 'issu...idn't give\n")
    E
    E             At index 1 diff: 0 != 1

### Call 58

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_fake_gh.py::test_a_tracker_call_starts_no_gh_process 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: a gh process was started: ['gh', 'issue', 'create', '--title', 't', '--body-file', '-']
    1 failed in 0.09s

### Call 59

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_fake_gh.py::test_the_stand_in_answers_only_for_the_fixtures_gh 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    >       assert out["state"] == "unknown" and "failed:" in out["why"], out
    E       AssertionError: {'number': None, 'url': None, 'state': 'unknown', 'head': None, ...}
    E       assert ('unknown' == 'unknown'

### Call 60

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_fake_gh.py::test_a_bad_argument_is_refused_as_a_process_would 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       Failed: DID NOT RAISE TypeError
    1 failed in 0.07s

### Call 61

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_fake_gh.py::test_a_fault_in_the_fake_is_an_exit 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E               TypeError: 'NoneType' object does not support item assignment
    1 failed in 0.08s

### Call 62

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_fake_gh.py::test_threads_share_one_state tests/test_fake_gh.py::test_a_fault_in_the_fake_is_an_exit 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
            failed: list = []
                        failed.append(out.stderr)
            assert failed == []
    E       AssertionError: assert (53 == 100)

### Call 63

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_fake_gh.py::test_a_hang_knob_in_process_names_the_marker tests/test_fake_gh.py::test_threads_share_one_state 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       Failed: DID NOT RAISE AssertionError
    1 failed, 1 passed in 0.12s

### Call 64

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_fake_gh.py::test_the_stand_in_is_undone_and_loads_nothing tests/test_fake_gh.py::test_a_hang_knob_in_process_names_the_marker 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           assert <function in_process_gh.<locals>._gh at 0x107e17ba0> is <function test_the_stand_in_is_undone_and_loads_nothing.<locals>.mine at 0x107dde480>
    1 failed, 1 passed in 4.15s

### Call 65

Command:
    grep -n "^@pytest.mark.real_gh" -A1 tests/test_base_ci.py
Exit: 0
Output:
    143:@pytest.mark.real_gh
    144-def test_a_hanging_gh_is_unknown(tmp_path, gh, monkeypatch) -> None:

### Call 66

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_fake_gh.py::test_the_real_gh_set_is_named tests/test_base_ci.py::test_a_hanging_gh_is_unknown 2>&1 | grep -E "^E  |passed|failed|error" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: tests/test_base_ci.py::test_a_hanging_gh_is_unknown: the fake gh refused 1 call(s) that wait, which only a real process can time out; mark it `real_gh` and name it in REAL_GH_TESTS:
    E           fake gh: in-process, a call that waits (sleep: 5.0) can't time out; mark the test `@pytest.mark.real_gh` and name it in REAL_GH_TESTS (tests/fake_gh.py)
    E       AssertionError: {'test_base_ci.py::test_a_hanging_gh_is_unknown'}
    E       assert {'test_adopti..._github', ...} == frozenset({'t...d_kept', ...})
    E
    E         Extra items in the right set:
    E         'test_base_ci.py::test_a_hanging_gh_is_unknown'
    E         Use -v to get more diff

### Call 67

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_fake_gh.py::test_readiness_asks_through_gh_alone tests/test_fake_gh.py::test_every_gh_process_the_tracker_starts_is_gh_s tests/test_base_ci.py::test_a_hanging_gh_is_unknown 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: a gh process was started: ['gh', 'auth', 'token']
    E       AssertionError: ['_gh', 'readiness']
    E       assert ['_gh', 'readiness'] == ['_gh']
    E
    E         Left contains one more item: 'readiness'
    E         Use -v to get more diff

### Call 68

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_remote_gate.py::test_the_gate_stub_answers_alike_both_ways 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ([(['gh', 'ap...h': '1', ...}) == ([(['gh', 'ap...w': '2', ...})
    E
    E         At index 0 diff: [(['gh', 'api', 'user', '--jq', '.login', '--hostname', 'github.com'], 0, 'tester\n', ''), (['gh', 'api', 'repos/gate-owner/gate-mirror', '--jq', '.private', '--hostname', 'github.com'], 0, 'true\n', ''), (['gh',

### Call 69

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_remote_gate.py::test_a_gate_run_starts_no_gh_process tests/test_remote_gate.py::test_the_gate_stub_answers_alike_both_ways 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: The remote gate couldn't run: AssertionError: a gh process was started: ['gh', 'api', 'repos/the gate mirror', '--jq', '.private', '--hostname', 'github.com']. The gate to run here: ./check.sh --round.
    E
    E       assert 75 == 0

### Call 70

Command:
    uv run --quiet --script scripts/sdlc.py accept 669 2>&1 | grep -E '"name"|"passed"|gone:'
Exit: 0
Stages: 1 0
Output:
          "name": "No test renamed, merged or deleted",
          "command": "git ls-tree --name-only \"$SDLC_BASE\" tests/ | grep -E '^tests/test_[^/]*\\.py$' | while read -r f; do\n  git show \"$SDLC_BASE:$f\" | grep -oE '^[[:space:]]*def test_[A-Za-z0-9_]+' | sed -E 's/^[[:space:]]*def //' | sort
          "passed": false,
          "output": "gone: tests/test_base_ci.py::test_a_hanging_gh_is_unknown"
          "name": "CONTRIBUTING says where the fake answers",
          "passed": true,
          "name": "tests/remote_gate.py is unchanged",
          "passed": true,
      "passed": false,

### Call 71

Command:
    uv run --quiet --script scripts/sdlc.py accept 669 2>&1 | grep -E '"name"|"passed"'
Exit: 0
Stages: 1 0
Output:
          "name": "No test renamed, merged or deleted",
          "passed": true,
          "name": "CONTRIBUTING says where the fake answers",
          "passed": false,
          "name": "tests/remote_gate.py is unchanged",
          "passed": true,
      "passed": false,

### Call 72

Command:
    git status --short && git diff --stat && uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1 && uv run --group dev pytest -q -p no:randomly tests/test_fake_gh.py tests/test_impact_gate.py tests/test_base_ci.py tests/test_readiness.py tests/test_upstream.py "tests/test_remote_gate.py::test_the_gate_stub_answers_alike_both_ways" "tests/test_remote_gate.py::test_a_gate_run_starts_no_gh_process" "tests/test_remote_gate.py::test_a_failed_impact_carry_leaves_the_tree_as_added" 2>&1 | tail -2; uv run --quiet --script scripts/sdlc.py accept 669 2>&1 | grep -E '^  "passed"'
Exit: 0
Stages: 0 0
Output:
     M tests/test_pr_reading.py
     M tests/test_remote_gate.py
    ?? .sdlc/work/669-fake-gh-in-process/
    ?? tests/fake_gh.py
    ?? tests/test_fake_gh.py
     docs/CONTRIBUTING.md       |   4 +-
     pyproject.toml             |   1 +
     scripts/trackers/github.py |   2 +-
     tests/conftest.py          | 481 +++++----------------------------------------
     tests/impact_gate.py       |   1 +
     tests/test_adoption.py     |   3 +
     tests/test_base_ci.py      |   1 +
     tests/test_pr_reading.py   |   4 +
     tests/test_remote_gate.py  | 208 +++++++++++++++-----
     9 files changed, 222 insertions(+), 483 deletions(-)
    All checks passed!
    528 files already formatted
    ......                                                                   [100%]
    150 passed in 15.69s
      "passed": true,

### Call 73

Command:
    git grep -n "real_processes\|real_memory\|real_cpu\|real_sessions" -- docs README.md AGENTS.md plugins/factory/README.md .sdlc/*.md | head; git grep -n "REACHES_ALL\|round_gate.py\`, \|static_gate.py\`" -- docs README.md AGENTS.md | head; git grep -n "fake_gh\|FAKE_GH" -- docs README.md AGENTS.md | head
Exit: 0
Stages: 0 0
Output:
    docs/CONTRIBUTING.md:103:child process, unless the test is marked `real_memory`. It sets `SDLC_NO_CPU_READING=1` the
    docs/CONTRIBUTING.md:105:unless the test stands a reading in or is marked `real_cpu`. That variable is the suite's own switch,
    docs/CONTRIBUTING.md:112:`real_sessions` runs the real reader against the `claude` it puts on `PATH`.
    docs/CONTRIBUTING.md:134:kill or a cancel from another process), carries `@pytest.mark.real_processes` and joins
    docs/CONTRIBUTING.md:135:`REAL_PROCESS_TESTS`; `uv run --group dev pytest -q -m real_processes` runs that set alone. A new
    docs/CONTRIBUTING.md:148:`TRIGGERS` in `tests/round_gate.py`, the one list. With no `SDLC_CHANGED` nothing is left out, and
    docs/CONTRIBUTING.md:168:`SDLC_CHANGED` is set, and every changed path is one the map knows and none is in `REACHES_ALL`
    docs/CONTRIBUTING.md:193:named ids runs `pytest --static` (646): only the tests `STATIC` in `tests/static_gate.py` names,
    docs/CONTRIBUTING.md:199:the set takes no fixture, and `tests/test_static_gate.py` holds the set's run under 5 s.
    docs/CONTRIBUTING.md:89:It's offline: GitHub is driven through a fake `gh` (`tests/fake_gh.py`) that answers in the test's

### Call 74

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_windows.py tests/test_nothing_local.py tests/test_sdlc.py::test_core_never_calls_gh_itself tests/test_sdlc.py::test_archive_targets_are_the_tracker_modules tests/test_round_gate.py tests/test_static_gate.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 87%]
    ...............................................................          [100%]
    495 passed in 29.56s

### Call 75

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 669 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 5.130 tests/test_preflight.py
    remote-gate-time 4.083 tests/test_prompt_paths.py
    remote-gate-time 100.936 tests/test_pull_request.py
    remote-gate-time 51.948 tests/test_record_pull_request.py
    remote-gate-time 0.837 tests/test_records_ledger.py
    remote-gate-time 4.331 tests/test_register_lands.py
    remote-gate-time 9.231 tests/test_release.py
    remote-gate-time 14.266 tests/test_sdlc.py
    remote-gate-time 0.678 tests/test_short_questions.py
    remote-gate-time 0.081 tests/test_spawn_git.py
    remote-gate-time 2.385 tests/test_status.py
    remote-gate-time 5.547 tests/test_supervisor.py
    remote-gate-time 3.240 tests/test_update.py
    remote-gate-time 1.795 tests/test_work_folder.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_spawn_git.py::test_a_child_importing_conftest_twice_wraps_once_or_not_at_all[1-subprocess] - subprocess.CalledProcessError: Command '['/home/<name>/work/<checkout>/.venv/bin/python', '-c', 'import importlib.util, subproces
    FAILED tests/test_spawn_git.py::test_a_child_importing_conftest_twice_wraps_once_or_not_at_all[0-first] - subprocess.CalledProcessError: Command '['/home/<name>/work/<checkout>/.venv/bin/python', '-c', 'import importlib.util, subprocess, sy
    Remote gate red (red at gate (3): pytest): run 52425115394
    669-fake-gh-in-process: the remote gate warns: the gate mirror's Actions budget runs out in about 0.9 days, on 2026-12-29, before the month resets on 2027-01-01: raising it by $91 would carry it there

### Call 76

Command:
    grep -n "def test_a_child_importing_conftest_twice" -B12 -A30 tests/test_spawn_git.py | head -70; ls .sdlc/work/669-fake-gh-in-process/build/
Exit: 0
Output:
    232-        [sys.executable, "-c", SECOND_IMPORT, str(CONFTEST)],
    233-        env=env,
    234-        capture_output=True,
    235-        text=True,
    236-        encoding="utf-8",
    237-        check=True,
    238-    )
    239-    assert out.stdout.split() == [module, "subprocess", "True"]
    240-
    241-
    242-@needs_wrapper
    243-def test_a_test_standing_in_another_platform_still_spawns_git(monkeypatch, spawns):
    244-    """A test that sets `sys.platform` to `win32` (`test_factory_agent.py`'s) leaves the lookup
    245-    on this machine's own rules: `shutil.which` would take its Windows branch."""
    246-    git = shutil.which("git")
    247-    monkeypatch.setattr(sys, "platform", "win32")
    248-    out = subprocess.run(["git", "--version"], capture_output=True, text=True, check=True)
    249-    assert out.stdout.startswith("git version")
    250-    assert spawns == [git]
    base-shots.md

### Call 77

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_spawn_git.py 2>&1 | tail -3; grep -n "def loads" -A25 tests/impact_map.py | grep -n "walk\|body\|Import" | head
Exit: 0
Stages: 0 0 0
Output:
    FAILED tests/test_spawn_git.py::test_a_child_importing_conftest_twice_wraps_once_or_not_at_all[1-subprocess]
    FAILED tests/test_spawn_git.py::test_a_child_importing_conftest_twice_wraps_once_or_not_at_all[0-first]
    2 failed, 37 passed in 0.67s
    21:354-        for node in ast.walk(tree):
    23:356-            if isinstance(node, ast.Import):
    25:358-            elif isinstance(node, ast.ImportFrom) and node.module and not node.level:

### Call 78

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/conftest.py")
    t = p.read_text(encoding="utf-8")
    assert "import fake_gh\nimport pytest\n" in t
    t = t.replace("import fake_gh\nimport pytest\n", "import pytest\n", 1)
    old = 'spec = importlib.util.spec_from_file_location("fake_gh", {str(Path(fake_gh.__file__).resolve())!r})\n'
    new = 'spec = importlib.util.spec_from_file_location("fake_gh", {str(FAKE_GH_PY)!r})\n'
    assert old in t
    t = t.replace(old, new)
    old2 = 'FAKE_GH = f"""#!/usr/bin/env python3\n'
    new2 = 'FAKE_GH_PY = Path(__file__).resolve().with_name("fake_gh.py")\nFAKE_GH = f"""#!/usr/bin/env python3\n'
    t = t.replace(old2, new2, 1)
    old3 = '''    if not request.node.get_closest_marker("real_gh"):
            fake_gh.stand_in('''
    new3 = '''    if not request.node.get_closest_marker("real_gh"):
            # Imported here, not at the top: a child process loads this file by path
            # (`test_spawn_git.py`), where `tests/` isn't on `sys.path`.
            import fake_gh

            fake_gh.stand_in('''
    assert old3 in t
    t = t.replace(old3, new3)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff check tests/conftest.py && uv run --group dev ruff format --check tests/conftest.py && uv run --group dev pytest -q -p no:randomly tests/test_spawn_git.py tests/test_fake_gh.py tests/test_impact_gate.py::test_every_gate_module_reaches_all 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    1 file already formatted
    ...................................................                      [100%]
    51 passed in 1.70s
    [This command modified 1 file you've previously read: tests/conftest.py. Call Read before editing.]

### Call 79

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 669 2>&1 | grep -v "^remote-gate-time" | tail -15
Exit: 0
Stages: 0 0 0
Output:
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/669-fake-gh-in-process/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    669-fake-gh-in-process: the remote gate warns: the gate mirror's Actions budget runs out in about 0.9 days, on 2026-12-29, before the month resets on 2027-01-01: raising it by $90 would carry it there

### Call 80

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 669 2>&1 | grep -v "^remote-gate-time" | grep -iE "passed|failed|green|red|ran nothing|already|exit" | head -10; echo "exit=$?"
Exit: 0
Output:
    669-fake-gh-in-process: this code already passed an earlier check (2026-12-29T01:40:09Z), which the round's snapshot takes as its gate; nothing ran
    exit=0

### Call 81

Command:
    uv run --group dev pytest --collect-only -q -m real_gh 2>&1 | tail -2; uv run --quiet --script scripts/sdlc.py accept 669 2>&1 | grep -E '^  "passed"'; git status --short
Exit: 0
Output:
    18/11414 tests collected (11396 deselected) in 7.14s
      "passed": true,
     M docs/CONTRIBUTING.md
     M pyproject.toml
     M scripts/trackers/github.py
     M tests/conftest.py
     M tests/impact_gate.py
     M tests/test_adoption.py
     M tests/test_base_ci.py
     M tests/test_pr_reading.py
     M tests/test_remote_gate.py
    ?? .sdlc/work/669-fake-gh-in-process/
    ?? tests/fake_gh.py
    ?? tests/test_fake_gh.py

### Call 82

Command:
    uv run --group dev pytest --collect-only -q -m real_gh 2>&1 | head -18
Exit: 0
Stages: 0 0
Output:
    tests/test_adoption.py::test_a_change_closing_an_issue_lands_with_its_closes_line
    tests/test_adoption.py::test_the_plugins_own_pull_request_is_proposed_through_both_handoffs
    tests/test_adoption.py::test_the_plugins_own_merged_pull_request_finishes_through_both_handoffs[rebase]
    tests/test_adoption.py::test_the_plugins_own_merged_pull_request_finishes_through_both_handoffs[squash]
    tests/test_base_ci.py::test_a_hanging_gh_is_unknown
    tests/test_fake_gh.py::test_both_transports_answer_alike
    tests/test_pr_reading.py::test_a_proposal_that_times_out_or_won_t_start_is_unknown
    tests/test_pr_reading.py::test_a_failed_reading_is_said_and_kept[fails]
    tests/test_pr_reading.py::test_a_failed_reading_is_said_and_kept[raises]
    tests/test_pr_reading.py::test_a_failed_reading_is_said_and_kept[hangs]
    tests/test_pr_reading.py::test_a_failed_reading_is_said_and_kept[missing]
    tests/test_pr_reading.py::test_every_read_of_a_run_shares_one_limit
    tests/test_pr_reading.py::test_a_poll_never_waits_for_github
    tests/test_remote_gate.py::test_every_gh_call_names_github_com
    tests/test_remote_gate.py::test_the_gate_stub_answers_alike_both_ways
    tests/test_remote_gate.py::test_a_signal_cancels_and_removes_the_ref[SIGTERM]
    tests/test_remote_gate.py::test_a_signal_cancels_and_removes_the_ref[SIGINT]
    tests/test_remote_gate.py::test_a_signal_cancels_and_removes_the_ref[SIGHUP]

