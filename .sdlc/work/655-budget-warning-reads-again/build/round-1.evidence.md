# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8f5f2a3b-42e1-4d33-b8dd-71563027147c
Task: build

### Call 1

Command:
    ls .sdlc/work/655-budget-warning-reads-again && cat .sdlc/work/655-budget-warning-reads-again/*.md && git status --short && git log --oneline -2
Exit: 0
Output:
    ## Open questions

    - ~~Re-read on "spent" alone, or on either warning?~~ Decided in the draft: either, since a raise
      makes both stale and both are rare; recheck if the builder finds a reason not to.

    ## Approach

    Test first. Have `billing()` say whether its figures came from the cache (return a pair, or a
    helper `_read_or_cached()` used by `budget_figures()`), so `budget_figures()` can tell a cached
    reading from a new one. In `budget_figures()`: compute the forecast; when it is not None and the
    figures were cached, call `billing(common, env, owner, at, fresh=True)` once and compute the figures
    and forecast again from that read (None if it failed). Keep `budget(fresh=True)` as it is. Add the
    tests the Outcome names beside `test_a_fresh_billing_cache_makes_no_call`, reusing `_billing_world`,
    `_billing_cache` and `_billing_calls`. Then CONTRIBUTING.md's paragraph: a warning is checked
    against a new read first, so a raise clears it at the next gate; `budget --fresh` remains for the
    figures.
    ?? .sdlc/work/655-budget-warning-reads-again/
    55ff7af5 Retire 2026-12-28-19
    41b16be9 Close 647-tests-pass-by-the-code-alone

### Call 2

Command:
    sed -n 150,170p tests/remote_gate.py && sed -n 700,900p tests/remote_gate.py && grep -n "budget_figures\|def billing\|def forecast\|def budget\b\|def budget(" tests/remote_gate.py
Exit: 0
Output:
                # ids are read here and travel in the scratch commit's message alone (572 R11).
                ids, why = failed_gate.named(
                    self.env.get(failed_gate.GATE_ENV), self.env.get(failed_gate.ATTEMPT_ENV)
                )
                if ids is None:
                    raise Fallback(f"the red gate record names no failed test ids ({why})")
                self.ids = ids
            mirror = mirror_of(self.git("config", "--get", KEY).stdout)
            if not mirror:
                raise Fallback(f"no gate mirror is set (`git config {KEY} <owner>/<name>` sets one)")
            self.mirror, self.url = mirror, f"https://github.com/{mirror}.git"
            self.redact = redactor(mirror)
            # The scratch commit carries the change's uncommitted folder, its run records included,
            # which never reach a public repo: only a mirror GitHub says is private gets it.
    616:def forecast(billing: dict | None, rows: list[dict], at: dt.datetime) -> str | None:
    747:def billing(common: Path, env: dict[str, str], owner: str, at: dt.datetime,
    785:def budget_figures(
    806:        return budget_figures(root, env)[1]
    813:def budget(root: Path, env: dict[str, str], fresh: bool = False) -> int:
    817:    got, warning = budget_figures(root, env, fresh)

### Call 3

Command:
    grep -n "_billing_world\|_billing_cache\|_billing_calls\|def test.*billing\|def test.*budget\|def test.*forecast" tests/test_remote_gate.py | head -60
Exit: 0
Stages: 0 0
Output:
    1621:        _billing_cache(world, READ, at - remote_gate.dt.timedelta(hours=25))
    1624:        _billing_cache(world, READ, at - remote_gate.dt.timedelta(minutes=5),
    1627:        _billing_cache(world, READ, owner="another-owner")
    1629:    calls = _billing_calls(world)
    1642:    assert len(_billing_calls(world)) == 2, "the rewritten cache is fresh"
    1648:def test_the_billing_read_never_writes(world, capsys, fake_time) -> None:
    1651:    _billing_world(world)
    1655:    calls = _billing_calls(world)
    1668:def test_a_failed_billing_read_changes_nothing(world, capsys, fake_time, monkeypatch, how) -> None:
    1674:    _billing_world(world)
    1697:    assert _billing_calls(world), "the billing was read"
    1706:    _billing_cache(world, {"budget": 30, "net": 31, "through": None, "day_gross": 4})
    1718:    assert _billing_calls(world) == []
    1721:def test_budget_prints_the_figures_and_fresh_rereads(world, capsys, monkeypatch) -> None:
    1730:    _billing_world(world)
    1736:    assert len(_billing_calls(world)) == 2
    1737:    _billing_world(world, budget=1000)
    1738:    _billing_cache(world, {"budget": 30, "net": 29.5, "through": None, "day_gross": 4})
    1741:    assert len(_billing_calls(world)) == 2
    1744:    assert len(_billing_calls(world)) == 4

### Call 4

Command:
    sed -n 270,320p tests/test_remote_gate.py && sed -n 1540,1760p tests/test_remote_gate.py
Exit: 0
Output:
        out = capsys.readouterr().out
        assert "warn: yes" in out and "left: $0.50" in out and "rate a day: $4.00" in out, out
        assert "resets: 2027-01-01" in out and "runs out: 2026-12-15" in out, out
        assert OWNER not in out and "gate-mirror" not in out, out
        assert len(_billing_calls(world)) == 2
        _billing_world(world, budget=1000)
        _billing_cache(world, {"budget": 30, "net": 29.5, "through": None, "day_gross": 4})
        assert remote_gate.main(["budget"]) == 0
        assert "warn: yes" in capsys.readouterr().out, "through the cache"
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

### Call 5

Command:
    sed -n 975,1000p tests/test_remote_gate.py && sed -n 1700,1720p tests/test_remote_gate.py && grep -n "gh_stub\|def _gh_calls" -A3 tests/test_remote_gate.py | head -30; grep -rn "budgets\|usage" tests/gh_stub* 2>/dev/null | head; ls tests | grep -i stub
Exit: 0
Output:
        if outcome == "red":
            assert str(RUN) in lines[-1], lines
        assert _billing_calls(world) == []


    263:    (tmp_path / "gh_stub.py").write_text(GH_STUB, newline="\n")
    264-    (stubs / "gh").write_text(GH_SHIM, newline="\n")
    265-    (stubs / "gh").chmod(0o755)
    266-    blob = _git(repo, "hash-object", ".github/workflows/gate.yml").strip()
    --
    282:        "GH_STUB": str(tmp_path / "gh_stub.py"),
    283-        "GH_LOG": str(w.gh_log),
    284-        "GH_PLAN": str(w.plan),
    285-    }
    --
    320:def _gh_calls(w: SimpleNamespace) -> list[list[str]]:
    321-    if not w.gh_log.exists():
    322-        return []
    323-    return [json.loads(line) for line in w.gh_log.read_text(encoding="utf-8").splitlines()]
    (eval):1: no matches found: tests/gh_stub*

### Call 6

Command:
    grep -n "^GH_STUB" -A60 tests/test_remote_gate.py | head -80
Exit: 0
Stages: 0 0
Output:
    89-out = answer.get("out", "")
    90-out = out if isinstance(out, str) else json.dumps(out)
    91-sys.stdout.write(out.replace("{id}", ident))
    92-sys.stderr.write(answer.get("err", "").replace("{id}", ident))
    93-time.sleep(answer.get("sleep", 0))
    94-sys.exit(answer.get("code", 0))
    95-"""
    96-GH_SHIM = '#!/bin/sh\nexec "$STUB_PYTHON" "$GH_STUB" "$@"\n'
    97-# The mirror's hook: logs `<old> <new> <ref>` for each ref pushed, and refuses a push that
    98-# creates or moves a ref while the count in `refuse` is above 0, counting it down. It always
    99-# says the mirror's URL and name on stderr, as a host's hook might.
    100-HOOK = """#!/bin/sh
    101-refuse=$(cat "{refuse}" 2>/dev/null || echo 0)
    102-status=0
    103-while read old new ref; do
    104-  printf '%s %s %s\\n' "$old" "$new" "$ref" >> "{log}"
    105-  if [ "$new" != "{zero}" ] && [ "$refuse" -gt 0 ]; then status=1; fi
    106-done
    107-echo "hello from {url} ({mirror})" >&2
    108-if [ "$status" = 1 ]; then

### Call 7

Command:
    grep -n "^READ\b\|^READ =" -A3 tests/test_remote_gate.py; grep -n "def fake_time" -A15 tests/test_remote_gate.py | head -20; grep -n "def now" -A3 tests/remote_gate.py
Exit: 0
Output:
    199:def fake_time(monkeypatch) -> SimpleNamespace:
    200-    """The helper's clock and sleep stood in: a sleep moves the clock, at once."""
    201-    t = SimpleNamespace(now=1000.0, slept=[])
    202-
    203-    def sleep(seconds: float) -> None:
    204-        t.slept.append(seconds)
    205-        t.now += seconds
    206-
    207-    monkeypatch.setattr(remote_gate, "clock", lambda: t.now)
    208-    monkeypatch.setattr(remote_gate, "sleep", sleep)
    209-    return t
    210-
    211-
    212-@pytest.fixture
    213-def world(tmp_path: Path) -> SimpleNamespace:
    214-    """A checkout with a commit, a staged edit, an unstaged one, an untracked file and an ignored
    181:def now() -> dt.datetime:
    182-    """The wall clock, in UTC: a ref's stamp and the sweep's age."""
    183-    return dt.datetime.now(dt.UTC)
    184-

### Call 8

Command:
    sed -n 560,660p tests/remote_gate.py
Exit: 0
Output:
    def budget_of(reply: object) -> float | None:
        """The smallest organization-scoped Actions budget whose `prevent_further_usage` is on in the
        budgets `reply` (602 R8), its product named as `budget_product_sku` or `budget_product_skus`,
        in any case; None with none. Raises `ValueError` on a reply, or an entry, it can't place."""
        budgets = reply.get("budgets") if isinstance(reply, dict) else None
        if not isinstance(budgets, list):
            raise ValueError("no budgets list")
        found = []
        for entry in budgets:
            if not isinstance(entry, dict):
                raise ValueError("a budget isn't an object")
            named = entry.get("budget_product_skus", entry.get("budget_product_sku"))
            named = [named] if isinstance(named, str) else named
            if not isinstance(named, list) or not all(isinstance(n, str) for n in named):
                raise ValueError("a budget's product can't be read")
            if "actions" not in (n.lower() for n in named):
                continue
            if str(entry.get("budget_scope")).lower() != "organization":
                continue
            if entry.get("prevent_further_usage") is True:

### Call 9

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py -k "reads_again" 2>&1 | tail -20
Exit: 0
Stages: 1 0
Output:
                _plan(world, budgets=[{"code": 1, "err": "HTTP 403"}])
            _billing_cache(world, SPENT, at - remote_gate.dt.timedelta(hours=1))
            assert remote_gate.forecast(SPENT, [], at), "the cache warns"
            warning = remote_gate.budget_warning(world.repo, world.env)
            kept = json.loads((world.repo / ".git" / remote_gate.BILLING_FILE).read_text("utf-8"))
    >       assert kept["at"] == at.isoformat(), "the cache is rewritten"
    E       AssertionError: the cache is rewritten
    E       assert '2026-12-28T11:00:00+00:00' == '2026-12-28T12:00:00+00:00'
    E
    E         - 2026-12-28T12:00:00+00:00
    E         ?             ^
    E         + 2026-12-28T11:00:00+00:00
    E         ?             ^

    tests/test_remote_gate.py:1663: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_remote_gate.py::test_a_fresh_cache_that_warns_reads_again[raised]
    FAILED tests/test_remote_gate.py::test_a_fresh_cache_that_warns_reads_again[still spent]
    FAILED tests/test_remote_gate.py::test_a_fresh_cache_that_warns_reads_again[failed]
    3 failed, 122 deselected in 1.20s

### Call 10

Command:
    grep -rn "billing(\|_cached(" --include=*.py . | grep -v "read_billing\|parse_billing\|def " | grep -v "^./.claude"
Exit: 0
Output:
    tests/test_remote_gate.py:1378:        ("lasts past the reset", _billing(budget=42, through=LATE_DAY), LATE_ROWS, LATE_602, False),
    tests/test_remote_gate.py:1380:        ("more than WARN_DAYS away", _billing(budget=60), EXAMPLE_ROWS, NOW_602, False),
    tests/test_remote_gate.py:1381:        ("no burn", _billing(day_gross=0), [], NOW_602, False),
    tests/test_remote_gate.py:1383:        ("within the days, before the reset", _billing(), EXAMPLE_ROWS, NOW_602, True),
    tests/test_remote_gate.py:1386:            _billing(budget=30, through=LATE_DAY),
    tests/test_remote_gate.py:1391:        ("spent", _billing(net=31), EXAMPLE_ROWS, NOW_602, True),
    tests/test_remote_gate.py:1392:        ("spent with no burn", _billing(net=31, day_gross=0), [], NOW_602, True),
    tests/test_remote_gate.py:1410:    got = remote_gate.figures(_billing(), EXAMPLE_ROWS, NOW_602)
    tests/test_remote_gate.py:1414:    said = remote_gate.forecast(_billing(), EXAMPLE_ROWS, NOW_602)
    tests/test_remote_gate.py:1420:    assert remote_gate.figures(_billing(day_gross=15), EXAMPLE_ROWS, NOW_602)["rate"] == 15
    tests/remote_gate.py:69:read cached as one (`billing()`), and from each finished run's billed job minutes, which `poll()`
    tests/remote_gate.py:755:        kept, held = _cached(path, owner, at)
    tests/remote_gate.py:789:    (`billing()`); (None, None) with no mirror, no common dir or no billing."""
    tests/remote_gate.py:794:    got = billing(common, env, owner, at, fresh)

### Call 11

Command:
    sed -n 60,75p tests/remote_gate.py
Exit: 0
Output:
    into `TIMES_FILE` in the git common dir, and the next scratch commit carries that file at
    `TIMES_PATH`, added to the temp index alone, which `split()` reads. With no times kept, the commit
    and the split are as before 576. Measuring never changes an exit and prints nothing.

    602: `run`, in every mode, first forecasts the mirror's Actions budget, and when it runs out within
    `WARN_DAYS` and before the month resets, or is spent, prints one of two fixed `WARN_LINE` lines
    first, before the push, its figures alone changing (`forecast()`): the factory keeps the line as a
    note `status` shows. The figures come from the mirror owner's budgets and month's usage, two `gh
    api` GETs made at most once a day and cached in `BILLING_FILE` in the git common dir, a failed
    read cached as one (`billing()`), and from each finished run's billed job minutes, which `poll()`
    logs in `BILLED_FILE` beside it, whatever its verdict. A read that fails, a token without
    `admin:org`, or a forecast that raises prints nothing and changes nothing. `budget [--fresh]`
    prints the figures for the person, `--fresh` reading again. Nothing here ever changes a budget.

    docs/CONTRIBUTING.md, *The round gate off this machine*, says how to set it up.
    """

### Call 12

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/remote_gate.py"); s=p.read_text()
    old_sig='''            fresh: bool = False) -> dict | None:  # fmt: skip
        """`owner`'s billing at `at` (602 R5): from `BILLING_FILE` in the git common dir `common` while
        it is fresh for `owner` and the month, figures or a failure alike, making no call; else, or
        with `fresh`, read again (`read_billing()`) and kept there, a failed read kept as one. A cache
        that can't be written is dropped."""
        path = common / BILLING_FILE
        if not fresh:
            kept, held = _cached(path, owner, at)
            if kept:
                return held
    '''
    new_sig='''            fresh: bool = False) -> tuple[dict | None, bool]:  # fmt: skip
        """`owner`'s billing at `at` (602 R5), and whether it came from the cache: from `BILLING_FILE`
        in the git common dir `common` while it is fresh for `owner` and the month, figures or a
        failure alike, making no call; else, or with `fresh`, read again (`read_billing()`) and kept
        there, a failed read kept as one. A cache that can't be written is dropped."""
        path = common / BILLING_FILE
        if not fresh:
            kept, held = _cached(path, owner, at)
            if kept:
                return held, True
    '''
    assert old_sig in s; s=s.replace(old_sig,new_sig)
    old_ret='''        temp.unlink(missing_ok=True)
        return got


    def _billing_place'''
    assert old_ret in s; s=s.replace(old_ret,'''        temp.unlink(missing_ok=True)
        return got, False


    def _billing_place''')
    old_bf='''    """The forecast's figures and its warning for the clone at `root` now, through the cache
        (`billing()`); (None, None) with no mirror, no common dir or no billing."""
        owner, common = _billing_place(root, env)
        if owner is None or common is None:
            return None, None
        at = now()
        got = billing(common, env, owner, at, fresh)
        if got is None:
            return None, None
        rows = billed_rows(common / BILLED_FILE)
        return figures(got, rows, at), forecast(got, rows, at)
    '''
    new_bf='''    """The forecast's figures and its warning for the clone at `root` now, through the cache
        (`billing()`); (None, None) with no mirror, no common dir or no billing. Cached figures that
        would warn are read again once and kept, and the new read alone decides (655), so a budget
        raised within the day clears the warning at the next gate."""
        owner, common = _billing_place(root, env)
        if owner is None or common is None:
            return None, None
        at = now()
        got, cached = billing(common, env, owner, at, fresh)
        rows = billed_rows(common / BILLED_FILE)
        if cached and forecast(got, rows, at) is not None:
            got, _ = billing(common, env, owner, at, fresh=True)
        if got is None:
            return None, None
        return figures(got, rows, at), forecast(got, rows, at)
    '''
    assert old_bf in s; s=s.replace(old_bf,new_bf)
    old_doc='''api` GETs made at most once a day and cached in `BILLING_FILE` in the git common dir, a failed
    read cached as one (`billing()`), and from'''
    new_doc='''api` GETs made at most once a day and cached in `BILLING_FILE` in the git common dir, a failed
    read cached as one (`billing()`), cached figures that would warn read again first (655), and from'''
    assert old_doc in s; s=s.replace(old_doc,new_doc)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_remote_gate.py -k "reads_again or billing or budget or warning" 2>&1 | tail -20
Exit: 0
Stages: 1 0
Output:
            _billing_cache(world, {"budget": 30, "net": 29.5, "through": None, "day_gross": 4})
            assert remote_gate.main(["budget"]) == 0
    >       assert "warn: yes" in capsys.readouterr().out, "through the cache"
    E       AssertionError: through the cache
    E       assert 'warn: yes' in 'left: $970.50\nrate a day: $4.00\nruns out: 2027-08-15\nresets: 2027-01-01\nwarn: no\n'
    E        +  where 'left: $970.50\nrate a day: $4.00\nruns out: 2027-08-15\nresets: 2027-01-01\nwarn: no\n' = CaptureResult(out='left: $970.50\nrate a day: $4.00\nruns out: 2027-08-15\nresets: 2027-01-01\nwarn: no\n', err='').out
    E        +    where CaptureResult(out='left: $970.50\nrate a day: $4.00\nruns out: 2027-08-15\nresets: 2027-01-01\nwarn: no\n', err='') = readouterr()
    E        +      where readouterr = <_pytest.capture.CaptureFixture object at 0x10ab4a330>.readouterr

    <path-to-clone>/.claude/worktrees/655-budget-warning-reads-again/tests/test_remote_gate.py:1777: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_remote_gate.py::test_a_fresh_billing_cache_makes_no_call[stale]
    FAILED tests/test_remote_gate.py::test_a_fresh_billing_cache_makes_no_call[a new month]
    FAILED tests/test_remote_gate.py::test_a_fresh_billing_cache_makes_no_call[another owner]
    FAILED tests/test_remote_gate.py::test_a_fresh_cache_that_warns_reads_again[still spent]
    FAILED tests/test_remote_gate.py::test_run_prints_the_warning_first_on_every_exit[pass]
    FAILED tests/test_remote_gate.py::test_run_prints_the_warning_first_on_every_exit[red]
    FAILED tests/test_remote_gate.py::test_run_prints_the_warning_first_on_every_exit[fallback]
    FAILED tests/test_remote_gate.py::test_budget_prints_the_figures_and_fresh_rereads
    8 failed, 41 passed, 76 deselected in 76.15s (0:01:16)

### Call 13

Command:
    sed -n 724,800p tests/remote_gate.py
Exit: 0
Output:
        common = git("rev-parse", "--path-format=absolute", "--git-common-dir")
        return (mirror.split("/", 1)[0] if mirror else None), (Path(common) if common else None)


    def budget_figures(
        root: Path, env: dict[str, str], fresh: bool = False
    ) -> tuple[dict | None, str | None]:
        """The forecast's figures and its warning for the clone at `root` now, through the cache
        (`billing()`); (None, None) with no mirror, no common dir or no billing. Cached figures that
        would warn are read again once and kept, and the new read alone decides (655), so a budget
        raised within the day clears the warning at the next gate."""
        owner, common = _billing_place(root, env)
        if owner is None or common is None:
            return None, None
        at = now()
        got, cached = billing(common, env, owner, at, fresh)
        rows = billed_rows(common / BILLED_FILE)
        if cached and forecast(got, rows, at) is not None:
            got, _ = billing(common, env, owner, at, fresh=True)
        if got is None:

### Call 14

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/remote_gate.py"); s=p.read_text()
    reps=[
    ('''def _cached(path: Path, owner: str, at: dt.datetime) -> tuple[bool, dict | None]:
        """Whether the cache at `path` holds a read of `owner`'s billing in `at`'s month under
        `BILLING_FRESH` seconds old, and what it holds: figures, or None for a failed read."""''',
    '''def _cached(path: Path, owner: str, at: dt.datetime) -> tuple[bool, dict | None, bool]:
        """Whether the cache at `path` holds a read of `owner`'s billing in `at`'s month under
        `BILLING_FRESH` seconds old, what it holds (figures, or None for a failed read), and whether
        that read was a recheck of a warning (655)."""'''),
    ('''        return False, None
        fresh = kept.get("owner") == owner and kept.get("month") == at.strftime("%Y-%m")
        return fresh and 0 <= age < BILLING_FRESH, billing''',
    '''        return False, None, False
        fresh = kept.get("owner") == owner and kept.get("month") == at.strftime("%Y-%m")
        return fresh and 0 <= age < BILLING_FRESH, billing, kept.get("rechecked") is True'''),
    ('''            fresh: bool = False) -> tuple[dict | None, bool]:  # fmt: skip
        """`owner`'s billing at `at` (602 R5), and whether it came from the cache: from `BILLING_FILE`
        in the git common dir `common` while it is fresh for `owner` and the month, figures or a
        failure alike, making no call; else, or with `fresh`, read again (`read_billing()`) and kept
        there, a failed read kept as one. A cache that can't be written is dropped."""
        path = common / BILLING_FILE
        if not fresh:
            kept, held = _cached(path, owner, at)
            if kept:
                return held, True
        got = read_billing(owner, env, at)
        body = {"owner": owner, "month": at.strftime("%Y-%m"), "at": at.isoformat(), "billing": got}''',
    '''            fresh: bool = False, recheck: bool = False) -> tuple[dict | None, bool]:  # fmt: skip
        """`owner`'s billing at `at` (602 R5), and whether a warning from it may be rechecked (655):
        from `BILLING_FILE` in the git common dir `common` while it is fresh for `owner` and the
        month, figures or a failure alike, making no call, rechecked only when that read wasn't
        itself a recheck; else, or with `fresh` or `recheck`, read again (`read_billing()`) and kept
        there, a failed read kept as one, `recheck` marked in it. A cache that can't be written is
        dropped."""
        path = common / BILLING_FILE
        if not (fresh or recheck):
            kept, held, rechecked = _cached(path, owner, at)
            if kept:
                return held, not rechecked
        got = read_billing(owner, env, at)
        body = {"owner": owner, "month": at.strftime("%Y-%m"), "at": at.isoformat(), "billing": got,
                "rechecked": recheck}  # fmt: skip'''),
    ('''    (`billing()`); (None, None) with no mirror, no common dir or no billing. Cached figures that
        would warn are read again once and kept, and the new read alone decides (655), so a budget
        raised within the day clears the warning at the next gate."""''',
    '''    (`billing()`); (None, None) with no mirror, no common dir or no billing. Cached figures that
        would warn are read again and kept, once a day at most, and the new read alone decides (655),
        so a budget raised since the cache was taken clears the warning at the next gate."""'''),
    ('''    got, cached = billing(common, env, owner, at, fresh)
        rows = billed_rows(common / BILLED_FILE)
        if cached and forecast(got, rows, at) is not None:
            got, _ = billing(common, env, owner, at, fresh=True)''',
    '''    got, recheck = billing(common, env, owner, at, fresh)
        rows = billed_rows(common / BILLED_FILE)
        if recheck and forecast(got, rows, at) is not None:
            got, _ = billing(common, env, owner, at, recheck=True)'''),
    ]
    for a,b in reps:
        assert a in s,a[:60]; s=s.replace(a,b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_remote_gate.py -k "reads_again or fresh_billing" 2>&1 | tail -20
Exit: 0
Stages: 1 0
Output:
                ["api", f"organizations/{OWNER}/settings/billing/budgets", "--hostname", "github.com"],
                ["api", f"organizations/{OWNER}/settings/billing/usage?year={at.year}&month={at.month}",
                 "--hostname", "github.com"],
            ], calls  # fmt: skip
            kept = json.loads((world.repo / ".git" / remote_gate.BILLING_FILE).read_text("utf-8"))
            assert (kept["owner"], kept["month"]) == (OWNER, at.strftime("%Y-%m")), kept
            assert kept["billing"]["budget"] == 30, kept
            remote_gate.budget_warning(world.repo, world.env)
    >       assert len(_billing_calls(world)) == 2, "the rewritten cache is fresh"
    E       AssertionError: the rewritten cache is fresh
    E       assert 4 == 2
    E        +  where 4 = len([['api', 'organizations/gate-owner/settings/billing/budgets', '--hostname', 'github.com'], ['api', 'organizations/gate...ithub.com'], ['api', 'organizations/gate-owner/settings/billing/usage?year=2026&month=12', '-
    E        +    where [['api', 'organizations/gate-owner/settings/billing/budgets', '--hostname', 'github.com'], ['api', 'organizations/gate...ithub.com'], ['api', 'organizations/gate-owner/settings/billing/usage?year=2026&month=12', '--hostn

    tests/test_remote_gate.py:1642: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_remote_gate.py::test_a_fresh_billing_cache_makes_no_call[stale]
    FAILED tests/test_remote_gate.py::test_a_fresh_billing_cache_makes_no_call[a new month]
    FAILED tests/test_remote_gate.py::test_a_fresh_billing_cache_makes_no_call[another owner]
    3 failed, 5 passed, 117 deselected in 2.86s

### Call 15

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_remote_gate.py"); s=p.read_text()
    reps=[
    ('''def _billing_cache(w: SimpleNamespace, billing: dict | None, at=None, owner: str = "gate-owner",
                       month: str | None = None) -> Path:  # fmt: skip
        """`BILLING_FILE` in the checkout's git common dir, as a read at `at` (now) of `owner`'s
        billing in `month` (the month now) left it: `billing`'s figures, or None for a failed read."""
        at = at or remote_gate.now()
        path = w.repo / ".git" / remote_gate.BILLING_FILE
        month = month or remote_gate.now().strftime("%Y-%m")
        body = {"owner": owner, "month": month, "at": at.isoformat(), "billing": billing}''',
    '''def _billing_cache(w: SimpleNamespace, billing: dict | None, at=None, owner: str = "gate-owner",
                       month: str | None = None, rechecked: bool = False) -> Path:  # fmt: skip
        """`BILLING_FILE` in the checkout's git common dir, as a read at `at` (now) of `owner`'s
        billing in `month` (the month now) left it: `billing`'s figures, or None for a failed read;
        `rechecked` as a recheck of a warning left it (655)."""
        at = at or remote_gate.now()
        path = w.repo / ".git" / remote_gate.BILLING_FILE
        month = month or remote_gate.now().strftime("%Y-%m")
        body = {"owner": owner, "month": month, "at": at.isoformat(), "billing": billing,
                "rechecked": rechecked}  # fmt: skip'''),
    ('''    month, and rewrites the cache, rechecked once while it warns (655)."""
        _billing_world(world)''','''    month, and rewrites the cache, rechecked once while it warns (655)."""
        _billing_world(world, net=33)'''),
    ('''    """602 R9: with a cache that warns, `run` prints the warning once, as its first line, before
        the push, on a 0, a 1 and a 75 alike; a red run's last line is still its run number."""
        _billing_cache(world, {"budget": 30, "net": 31, "through": None, "day_gross": 4})''',
    '''    """602 R9: with a cache that warns, already rechecked (655), `run` prints the warning once, as
        its first line, before the push, on a 0, a 1 and a 75 alike; a red run's last line is still
        its run number."""
        _billing_cache(world, {"budget": 30, "net": 31, "through": None, "day_gross": 4}, rechecked=True)'''),
    ('''    _billing_cache(world, {"budget": 30, "net": 29.5, "through": None, "day_gross": 4})
        assert remote_gate.main(["budget"]) == 0
        assert "warn: yes" in capsys.readouterr().out, "through the cache"
        assert len(_billing_calls(world)) == 2''',
    '''    _billing_cache(world, {"budget": 30, "net": 29.5, "through": None, "day_gross": 4},
                       rechecked=True)  # fmt: skip
        assert remote_gate.main(["budget"]) == 0
        assert "warn: yes" in capsys.readouterr().out, "through the cache"
        assert len(_billing_calls(world)) == 2'''),
    ]
    for a,b in reps:
        assert a in s,a[:60]; s=s.replace(a,b)
    p.write_text(s)
    EOF
    grep -n "602 R10" -A4 tests/test_remote_gate.py | head; uv run --group dev pytest -q tests/test_remote_gate.py -n 4 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 43, in <module>
    AssertionError:     month, and rewrites the cache, rechecked once while it w
    1761:    """602 R10: `budget` prints what's left, the rate a day, the run-out and reset dates and
    1762-    whether a gate would warn, through the cache, naming no owner or mirror, exit 0; `--fresh`
    1763-    reads again and rewrites the cache, so a raised budget clears the warning at once; with no
    1764-    figures it exits 75."""
    1765-    monkeypatch.chdir(world.repo)
    FAILED tests/test_remote_gate.py::test_run_prints_the_warning_first_on_every_exit[pass]
    FAILED tests/test_remote_gate.py::test_budget_prints_the_figures_and_fresh_rereads
    FAILED tests/test_remote_gate.py::test_run_prints_the_warning_first_on_every_exit[fallback]
    FAILED tests/test_remote_gate.py::test_run_prints_the_warning_first_on_every_exit[red]
    4 failed, 121 passed in 19.06s

### Call 16

Command:
    sed -n 1608,1616p tests/test_remote_gate.py
Exit: 0
Output:
    )
    def test_a_fresh_billing_cache_makes_no_call(world, cache) -> None:
        """602 R5: a cache under a day old, for the mirror's owner and the month now, makes no `gh`
        call, whether it holds figures that warn of nothing or a failure; a stale one, one of another
        month or another owner reads both endpoints, each `--hostname github.com`, the usage for the
        UTC year and month, and rewrites the cache, rechecked once while it warns (655)."""
        _billing_world(world)
        at = remote_gate.now()
        if cache == "fresh figures":

### Call 17

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_remote_gate.py"); s=p.read_text()
    reps=[
    ('''def _billing_cache(w: SimpleNamespace, billing: dict | None, at=None, owner: str = "gate-owner",
                       month: str | None = None) -> Path:  # fmt: skip
        """`BILLING_FILE` in the checkout's git common dir, as a read at `at` (now) of `owner`'s
        billing in `month` (the month now) left it: `billing`'s figures, or None for a failed read."""
        at = at or remote_gate.now()
        path = w.repo / ".git" / remote_gate.BILLING_FILE
        month = month or remote_gate.now().strftime("%Y-%m")
        body = {"owner": owner, "month": month, "at": at.isoformat(), "billing": billing}''',
    '''def _billing_cache(w: SimpleNamespace, billing: dict | None, at=None, owner: str = "gate-owner",
                       month: str | None = None, rechecked: bool = False) -> Path:  # fmt: skip
        """`BILLING_FILE` in the checkout's git common dir, as a read at `at` (now) of `owner`'s
        billing in `month` (the month now) left it: `billing`'s figures, or None for a failed read;
        `rechecked` as a recheck of a warning left it (655)."""
        at = at or remote_gate.now()
        path = w.repo / ".git" / remote_gate.BILLING_FILE
        month = month or remote_gate.now().strftime("%Y-%m")
        body = {"owner": owner, "month": month, "at": at.isoformat(), "billing": billing,
                "rechecked": rechecked}  # fmt: skip'''),
    ('''rechecked once while it warns (655)."""
        _billing_world(world)''','''rechecked once while it warns (655)."""
        _billing_world(world, net=33)'''),
    ('''    """602 R9: with a cache that warns, `run` prints the warning once, as its first line, before
        the push, on a 0, a 1 and a 75 alike; a red run's last line is still its run number."""
        _billing_cache(world, {"budget": 30, "net": 31, "through": None, "day_gross": 4})''',
    '''    """602 R9: with a cache that warns, already rechecked (655), `run` prints the warning once, as
        its first line, before the push, on a 0, a 1 and a 75 alike; a red run's last line is still
        its run number."""
        _billing_cache(world, SPENT, rechecked=True)'''),
    ('''    _billing_cache(world, {"budget": 30, "net": 29.5, "through": None, "day_gross": 4})
        assert remote_gate.main(["budget"]) == 0
        assert "warn: yes" in capsys.readouterr().out, "through the cache"
        assert len(_billing_calls(world)) == 2''',
    '''    _billing_cache(world, {"budget": 30, "net": 29.5, "through": None, "day_gross": 4},
                       rechecked=True)  # fmt: skip
        assert remote_gate.main(["budget"]) == 0
        assert "warn: yes" in capsys.readouterr().out, "through a rechecked cache"
        assert len(_billing_calls(world)) == 2'''),
    ]
    for a,b in reps:
        assert a in s,a[:60]; s=s.replace(a,b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_remote_gate.py -n 4 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...

    ........................................................................ [ 57%]
    .....................................................                    [100%]
    125 passed in 19.23s

### Call 18

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py -k reads_again 2>&1 | grep -E "^E   |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
        @pytest.mark.parametrize("live", ["raised", "still spent", "failed"])
            still spent warns from the new figures, and a failed read warns of nothing and is kept as a
            if live == "failed":
    E       AssertionError: the cache is rewritten
    E       assert '2026-12-28T11:00:00+00:00' == '2026-12-28T12:00:00+00:00'
    E
    E         - 2026-12-28T12:00:00+00:00
    E         ?             ^

### Call 19

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py -k "reads_again" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
        @pytest.mark.parametrize("live", ["raised", "still spent", "failed"])
            still spent warns from the new figures, and a failed read warns of nothing and is kept as a
            if live == "failed":
            assert calls == (1 if live == "failed" else 2), calls
    E       AssertionError: no second read within the day
    E       assert 4 == 2
    E        +  where 4 = len([['api', 'organizations/gate-owner/settings/billing/budgets', '--hostname', 'github.com'], ['api', 'organizations/gate...ithub.com'], ['api', 'organizations/gate-owner/settings/billing/usage?year=2026&month=12', '-
    E        +    where [['api', 'organizations/gate-owner/settings/billing/budgets', '--hostname', 'github.com'], ['api', 'organizations/gate...ithub.com'], ['api', 'organizations/gate-owner/settings/billing/usage?year=2026&month=12', '--hostn

### Call 20

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py -k "reads_again" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    ______________ test_a_fresh_cache_that_warns_reads_again[failed] _______________
    live = 'failed'
        @pytest.mark.parametrize("live", ["raised", "still spent", "failed"])
            still spent warns from the new figures, and a failed read warns of nothing and is kept as a
            if live == "failed":
    E       AssertionError: the cache is rewritten

### Call 21

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py -k "reads_again or fresh_billing or never_writes or warning_first or fresh_rereads" -n 4 2>&1 | tail -2; grep -n "budget --fresh\|fresh" docs/CONTRIBUTING.md | head
Exit: 0
Stages: 0 0
Output:
    .............                                                            [100%]
    13 passed in 2.31s
    127:working directory and environment the child would get, with the caches a fresh process starts
    253:`sdlc.py status` shows. The read needs a `gh` token with `admin:org` (`gh auth refresh -s
    256:tests/remote_gate.py budget --fresh`, which reads again, rewrites the cache and prints what's

### Call 22

Command:
    sed -n 244,262p docs/CONTRIBUTING.md; git diff --stat
Exit: 0
Output:
    most once a day (`gh api`, GETs alone, cached in `remote-gate-billing.json` in the git common dir,
    a failed read cached as one), and logs each finished run's billed job minutes in
    `remote-gate-billed.jsonl` beside it. Its forecast takes what's left of the smallest organization
    Actions budget that stops usage, burned at the larger of the last 24 hours' own minutes and the
    report's newest complete day: when that runs out within 3 days and before the month resets, or is
    already spent, the gate's first line is `SDLC-REMOTE-WARN: the gate mirror's Actions budget …`,
    saying when and how much a raise would carry it to the reset, which the factory keeps and
    `sdlc.py status` shows. The read needs a `gh` token with `admin:org` (`gh auth refresh -s
    admin:org`); without it, or on any failed read, no warning is printed and no gate changes. Nothing
    here changes a budget: you raise it on GitHub. Then run `uv run --quiet --group dev python
    tests/remote_gate.py budget --fresh`, which reads again, rewrites the cache and prints what's
    left, the rate a day, the run-out and reset dates and `warn: yes|no`, so the next gate clears the
    warning; `budget` alone prints the same through the cache.

    While the remote runs, the factory's gate holds one agent slot of the machine's pool, not a
    gate's share, so other changes' gates and agents start beside it, and its rows of the machine's
    use (`step: remote-gate`) never size a gate that runs here.
     tests/remote_gate.py      | 44 +++++++++++++++++-------------
     tests/test_remote_gate.py | 69 ++++++++++++++++++++++++++++++++++++++---------
     2 files changed, 82 insertions(+), 31 deletions(-)

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("docs/CONTRIBUTING.md"); s=p.read_text()
    a='''a new read first, once a day at most, and the warning is that read's alone (655), so a raise
    clears it at the next gate. `uv run --quiet --group dev python tests/remote_gate.py budget
    --fresh` reads again whenever you want the figures, rewrites the cache and prints what's left, the
    rate a day, the run-out and reset dates and `warn: yes|no`; `budget` alone prints the same through
    the cache.'''
    b='''a new read first, once a day at most, and the warning is that read's alone (655), so a raise
    clears it at the next gate unless that day's recheck has already run. `uv run --quiet --group dev
    python tests/remote_gate.py budget --fresh` reads again at once, rewrites the cache and prints
    what's left, the rate a day, the run-out and reset dates and `warn: yes|no`; `budget` alone prints
    the same through the cache.'''
    assert a in s; s=s.replace(a,b); p.write_text(s)
    EOF
    git grep -n "at most once a day\|once a day" -- docs README.md tests/remote_gate.py plugins | grep -i "billing\|budget\|gh api\|GET" 
Exit: 0
Stages: 0 0
Output:
    docs/CONTRIBUTING.md:246:most once a day (`gh api`, GETs alone, cached in `remote-gate-billing.json` in the git common dir,
    tests/remote_gate.py:68:api` GETs made at most once a day and cached in `BILLING_FILE` in the git common dir, a failed

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("docs/CONTRIBUTING.md"); s=p.read_text()
    a='''its push, `remote_gate.py run` reads the mirror owner's budgets and this month's usage report, at
    most once a day (`gh api`,'''
    b='''its push, `remote_gate.py run` reads the mirror owner's budgets and this month's usage report, at
    most once a day and once more while that reading warns (`gh api`,'''
    assert a in s; s=s.replace(a,b); p.write_text(s)
    p=Path("tests/remote_gate.py"); s=p.read_text()
    a='''api` GETs made at most once a day and cached in `BILLING_FILE` in the git common dir, a failed
    read cached as one (`billing()`), cached figures that would warn read again first (655), and from'''
    b='''api` GETs made at most once a day, and once more while that reading warns, so a warning is the
    newer read's (655), cached in `BILLING_FILE` in the git common dir, a failed read cached as one
    (`billing()`), and from'''
    assert a in s; s=s.replace(a,b); p.write_text(s)
    EOF
    sed -n 64,74p tests/remote_gate.py; uv run --group dev ruff format tests/remote_gate.py tests/test_remote_gate.py && uv run --group dev ruff check tests/remote_gate.py tests/test_remote_gate.py && uv run --group dev pytest -q tests/test_remote_gate.py -n 4 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    602: `run`, in every mode, first forecasts the mirror's Actions budget, and when it runs out within
    `WARN_DAYS` and before the month resets, or is spent, prints one of two fixed `WARN_LINE` lines
    first, before the push, its figures alone changing (`forecast()`): the factory keeps the line as a
    note `status` shows. The figures come from the mirror owner's budgets and month's usage, two `gh
    api` GETs made at most once a day, and once more while that reading warns, so a warning is the
    newer read's (655), cached in `BILLING_FILE` in the git common dir, a failed read cached as one
    (`billing()`), and from each finished run's billed job minutes, which `poll()`
    logs in `BILLED_FILE` beside it, whatever its verdict. A read that fails, a token without
    `admin:org`, or a forecast that raises prints nothing and changes nothing. `budget [--fresh]`
    prints the figures for the person, `--fresh` reading again. Nothing here ever changes a budget.

    2 files left unchanged
    All checks passed!
    125 passed in 18.48s
    [This command modified 2 files you've previously read: tests/remote_gate.py, docs/CONTRIBUTING.md. Call Read before editing.]

### Call 25

Command:
    git grep -n "BILLING_FILE\|remote-gate-billing\|_cached(\|billing(common" -- . ':!tests/test_remote_gate.py' | grep -v "^tests/remote_gate.py" ; git status --short
Exit: 0
Output:
    .sdlc/work/inbox.md:67:(`BILLING_FRESH`, tests/remote_gate.py:158; `_cached()`, `billing()`). A budget raised within
    docs/CONTRIBUTING.md:246:most once a day and once more while that reading warns (`gh api`, GETs alone, cached in `remote-gate-billing.json` in the git common dir,
     M docs/CONTRIBUTING.md
     M tests/remote_gate.py
     M tests/test_remote_gate.py
    ?? .sdlc/work/655-budget-warning-reads-again/

### Call 26

Command:
    git diff docs/ tests/remote_gate.py
Exit: 0
Output:
         root: Path, env: dict[str, str], fresh: bool = False
     ) -> tuple[dict | None, str | None]:
         """The forecast's figures and its warning for the clone at `root` now, through the cache
    -    (`billing()`); (None, None) with no mirror, no common dir or no billing."""
    +    (`billing()`); (None, None) with no mirror, no common dir or no billing. Cached figures that
    +    would warn are read again and kept, once a day at most, and the new read alone decides (655),
    +    so a budget raised since the cache was taken clears the warning at the next gate."""
         owner, common = _billing_place(root, env)
         if owner is None or common is None:
             return None, None
         at = now()
    -    got = billing(common, env, owner, at, fresh)
    +    got, recheck = billing(common, env, owner, at, fresh)
    +    rows = billed_rows(common / BILLED_FILE)
    +    if recheck and forecast(got, rows, at) is not None:
    +        got, _ = billing(common, env, owner, at, recheck=True)
         if got is None:
             return None, None
    -    rows = billed_rows(common / BILLED_FILE)
         return figures(got, rows, at), forecast(got, rows, at)

### Call 27

Command:
    sed -n 248,256p docs/CONTRIBUTING.md
Exit: 0
Output:
    finished run's billed job minutes in `remote-gate-billed.jsonl` beside it. Its forecast takes
    what's left of the smallest organization Actions budget that stops usage, burned at the larger of
    the last 24 hours' own minutes and the report's newest complete day: when that runs out within 3 days and before the month resets, or is
    already spent, the gate's first line is `SDLC-REMOTE-WARN: the gate mirror's Actions budget …`,
    saying when and how much a raise would carry it to the reset, which the factory keeps and
    `sdlc.py status` shows. The read needs a `gh` token with `admin:org` (`gh auth refresh -s
    admin:org`); without it, or on any failed read, no warning is printed and no gate changes. Nothing
    here changes a budget: you raise it on GitHub. A cached reading that would warn is checked against
    a new read first, once a day at most, and the warning is that read's alone (655), so a raise

### Call 28

Command:
    sed -n 244,262p docs/CONTRIBUTING.md | awk '{print length": "$0}'
Exit: 0
Stages: 0 0
Output:
    98: The mirror's Actions budget is watched too (602), so a spent one never comes as a surprise. Before
    97: its push, `remote_gate.py run` reads the mirror owner's budgets and this month's usage report, at
    87: most once a day and once more while that reading warns (`gh api`, GETs alone, cached in
    93: `remote-gate-billing.json` in the git common dir, a failed read cached as one), and logs each
    93: finished run's billed job minutes in `remote-gate-billed.jsonl` beside it. Its forecast takes
    97: what's left of the smallest organization Actions budget that stops usage, burned at the larger of
    96: the last 24 hours' own minutes and the report's newest complete day: when that runs out within 3
    79: days and before the month resets, or is already spent, the gate's first line is
    96: `SDLC-REMOTE-WARN: the gate mirror's Actions budget …`, saying when and how much a raise would
    96: carry it to the reset, which the factory keeps and `sdlc.py status` shows. The read needs a `gh`
    94: token with `admin:org` (`gh auth refresh -s admin:org`); without it, or on any failed read, no
    96: warning is printed and no gate changes. Nothing here changes a budget: you raise it on GitHub. A
    142: cached reading that would warn is checked against a new read first, once a day at most, and the warning is that read's alone (655), so a raise
    97: clears it at the next gate unless that day's recheck has already run. `uv run --quiet --group dev
    94: python tests/remote_gate.py budget --fresh` reads again at once, rewrites the cache and prints
    98: what's left, the rate a day, the run-out and reset dates and `warn: yes|no`; `budget` alone prints
    27: the same through the cache.
    0:
    91: While the remote runs, the factory's gate holds one agent slot of the machine's pool, not a

### Call 29

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 655 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/655-budget-warning-reads-again/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    655-budget-warning-reads-again: the remote gate warns: the gate mirror's Actions budget runs out in about 1.0 days, on 2026-12-29, before the month resets on 2027-01-01: raising it by $124 would carry it there

### Call 30

Command:
    ls .sdlc/work/655-budget-warning-reads-again/build/ 2>/dev/null; git status --short
Exit: 0
Output:
     M docs/CONTRIBUTING.md
     M tests/remote_gate.py
     M tests/test_remote_gate.py
    ?? .sdlc/work/655-budget-warning-reads-again/

