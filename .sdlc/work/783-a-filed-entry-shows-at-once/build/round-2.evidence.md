# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 952964f4-3153-4940-8498-699d92866fc5
Task: direct

### Call 1

Command:
    cat .sdlc/work/783-a-filed-entry-shows-at-once/decisions.md; ls .sdlc/work/783-a-filed-entry-shows-at-once/ .sdlc/work/783-a-filed-entry-shows-at-once/reviews/* 2>/dev/null; grep -n "HOLDER_FIELDS =" scripts/trackers/github.py; sed -n 196,230p scripts/register_github.py
Exit: 0
Output:
        if found is None:
            with suppress(OSError):
                kept = _load(home, REGISTER_CACHE)
                _save(home, REGISTER_CACHE, {**kept, "tried": sdlc._checked_now(), "why": why,
                                             "wrote": _wrote(kept)})  # fmt: skip
            raise OSError(f"GitHub couldn't be read: {why}")
        listed = {h["number"]: h for h in found}
        marks = {*KIND_LABELS.values(), RETIRED_LABEL}
        for number in _wrote(_load(home, REGISTER_CACHE)):
            issue, _ = tracker.issue(int(number))
            # A verdict's issue the register doesn't hold is left out, as the listing leaves it.
            if issue is not None and (issue["number"] in listed or marks & set(issue["labels"])):
                listed[issue["number"]] = issue
        found = [listed[n] for n in sorted(listed)]
        now = sdlc._checked_now()
        with suppress(OSError):
            wrote = _wrote(_load(home, REGISTER_CACHE))
            _save(home, REGISTER_CACHE, {"checked": now, "tried": now, "why": None, "holders": found,
                                         "wrote": wrote})  # fmt: skip
        return found

### Call 2

Command:
    cat .sdlc/work/783-a-filed-entry-shows-at-once/reviews/round-1/verified.md; ls .sdlc/work/783-a-filed-entry-shows-at-once/build
Exit: 0
Output:
    - DROPPED: code: C1: spec: scripts/register_github.py:218: after a big write, each `fresh()` in the next five minutes reads every issue that write touched — the intent's Approach chooses this ("`fresh()` … reads each issue in `wrote` younge
    - DROPPED: code: C2: minor: scripts/register_github.py:253: `_touched()` reads and rewrites the cache with no lock, so it can race a concurrent `fresh()` — the lost-holders case only lasts until the same write's own closing `fresh()` (`writ
    - DROPPED: code: C3: false: tests/test_register_github.py:2562: R12's test now patches `_wrote` out — the direct reads it hides are the behaviour the intent asks for (Approach: `fresh()` reads each issue in `wrote`). The intent states the n

    ## Notes

    What I read: the intent (Tier 1, no spec or plan), the diff of `scripts/register_github.py`, `docs/REFERENCE.md`, `tests/fake_gh.py` and `tests/test_register_github.py`, and the callers of `fresh()`. I ran no tests.

    - **C1:** In `write()`, a move calls `fresh()` in `_renames()` and again at the end, so one 80-entry move makes about 160 issue reads, plus about 80 for each later reading in the window. If the person thinks that cost is too high, the chang
    - **C2:** A file lock on `REGISTER_CACHE` would settle the race, but nothing here stops a run on it.
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.finished
    round-1.gate.md
    round-1.md
    round-1.panel.md

### Call 3

Command:
    cat >> tests/test_register_github.py <<'EOF'


    @pytest.mark.parametrize(
        "text",
        [NEW_IDEA, "Update 2026-12-01-1\n\n" + IDEA.replace("closed.", "closed, today."),
         "Retire 2026-12-01-1: declined\n", "Retire 2026-12-01-3: stale\n"],
        ids=["filed", "edited", "retired idea", "retired nit"],
    )  # fmt: skip
    def test_an_issue_the_listing_agrees_with_is_read_no_more(tmp_path, gh, capsys, text) -> None:
        """R1: once the listing shows an issue as it reads directly (an open one alike, or a closed
        one absent), it leaves `wrote`, so the next fresh read reads no issue."""
        rg = sdlc.register_github
        root = _repo(tmp_path)
        _seeded(tmp_path, _holders())
        code, report = _commit(root, capsys, _edit(root, text))
        assert code == 0, report
        before = _views(gh())
        rg.fresh(root)
        assert _views(gh()) == before
        cache = sdlc.git_common_dir(root) / rg.REGISTER_CACHE
        assert not json.loads(cache.read_text())["wrote"]


    def test_an_issue_the_listing_lags_is_read_until_it_agrees(tmp_path, gh, capsys, monkeypatch):
        """R1: while the listing lags, each fresh read reads the issue again; once it catches up, the
        next read is the last."""
        rg = sdlc.register_github
        root = _lagging(tmp_path, monkeypatch, _holders())
        assert _commit(root, capsys, _edit(root, NEW_IDEA))[0] == 0
        before = _views(gh())
        rg.fresh(root)
        assert _views(gh()) > before
        monkeypatch.delenv("FAKE_GH_LAG")
        rg.fresh(root)
        before = _views(gh())
        rg.fresh(root)
        assert _views(gh()) == before
        assert "2026-12-02-1" in [e["id"] for e in sdlc.inbox_entries(root)]
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -k "agrees" 2>&1 | grep -E "^E  +assert|^FAILED|[0-9]+ (passed|failed)" | head
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_register_github.py::test_an_issue_the_listing_agrees_with_is_read_no_more[filed]
    FAILED tests/test_register_github.py::test_an_issue_the_listing_agrees_with_is_read_no_more[edited]
    FAILED tests/test_register_github.py::test_an_issue_the_listing_agrees_with_is_read_no_more[retired idea]
    FAILED tests/test_register_github.py::test_an_issue_the_listing_agrees_with_is_read_no_more[retired nit]
    FAILED tests/test_register_github.py::test_an_issue_the_listing_lags_is_read_until_it_agrees
    5 failed, 184 deselected in 5.37s

### Call 4

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "agrees" 2>&1 | grep -E "^E  " | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 3 == 2
    E        +  where 3 = _views({'issues': [{'number': 1, 'title': 'Reopen drafts', 'url': 'https://github.com/o/r/issues/1', 'state': 'OPEN', ...}, {... ...], ['label', 'create', 'theme:drafts', '--color', 'EDEDED', '--description', ...], ...
    E        +    where {'issues': [{'number': 1, 'title': 'Reopen drafts', 'url': 'https://github.com/o/r/issues/1', 'state': 'OPEN', ...}, {... ...], ['label', 'create', 'theme:drafts', '--color', 'EDEDED', '--description', ...], ...], 'clock
    E       AssertionError: assert 2 == 1
    E        +  where 2 = _views({'issues': [{'number': 1, 'title': 'Reopen drafts', 'url': 'https://github.com/o/r/issues/1', 'state': 'OPEN', ...}, {...-input', '-'], ['issue', 'edit', '1', '--title', 'Reopen drafts', '--body-file', ...], ...
    E        +    where {'issues': [{'number': 1, 'title': 'Reopen drafts', 'url': 'https://github.com/o/r/issues/1', 'state': 'OPEN', ...}, {...-input', '-'], ['issue', 'edit', '1', '--title', 'Reopen drafts', '--body-file', ...], ...], 'clock
    E       AssertionError: assert 2 == 1
    E        +  where 2 = _views({'issues': [{'number': 1, 'title': 'Reopen drafts', 'url': 'https://github.com/o/r/issues/1', 'state': 'CLOSED', ...},... '-'], ['label', 'create', 'sdlc:retired', '--color', 'C5DEF5', '--description', ...], ...
    E        +    where {'issues': [{'number': 1, 'title': 'Reopen drafts', 'url': 'https://github.com/o/r/issues/1', 'state': 'CLOSED', ...},... '-'], ['label', 'create', 'sdlc:retired', '--color', 'C5DEF5', '--description', ...], ...], 'clock
    E       AssertionError: assert 2 == 1

### Call 5

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "agrees or at_once or can_t_be_read_keeps or nothing_written_lately or failed_read_keeps or post_is_read or just_opened or nothing_in_dispute" 2>&1 | grep -E "^E  |^FAILED|[0-9]+ (passed|failed)" | head
Exit: 0
Stages: 0 0 0
Output:
    21 passed, 168 deselected in 1.52s

### Call 6

Command:
    sed -n 248,262p scripts/register_github.py
Exit: 0
Output:
            if n.isdigit() and (t := _at(at)) is not None and 0 <= now - t < REGISTER_EVERY
        }  # fmt: skip


    def _touched(home: Path, *numbers: int | None) -> None:
        """Record each issue in `numbers` as written now in `REGISTER_CACHE`'s `wrote`, so the next
        `fresh()` reads it directly; a copy that can't be saved leaves the write as it is."""
        numbers = [n for n in numbers if isinstance(n, int)]
        if not numbers:
            return
        with suppress(OSError):
            home = sdlc.main_root(home)
            kept = _load(home, REGISTER_CACHE)
            now = sdlc._checked_now()
            wrote = {**_wrote(kept), **{str(n): now for n in numbers}}

### Call 7

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "agrees or at_once or can_t_be_read_keeps or nothing_written_lately or failed_read_keeps or post_is_read or just_opened or nothing_in_dispute" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    21 passed, 168 deselected in 1.71s

### Call 8

Command:
    cat >> tests/test_register_github.py <<'EOF'


    def test_a_write_made_during_a_read_stays_to_read(tmp_path, gh, capsys, monkeypatch) -> None:
        """R1: an issue written again while `fresh()` reads it stays in `wrote`, though the listing
        agreed with what that read found."""
        rg = sdlc.register_github
        root = _repo(tmp_path)
        _seeded(tmp_path, _holders())
        rg._touched(root, 1)
        real = rg._tracker

        class Writing:
            def __init__(self, tracker) -> None:
                self.tracker = tracker

            def __getattr__(self, name):
                return getattr(self.tracker, name)

            def issue(self, number):
                found = self.tracker.issue(number)
                rg._touched(root, number)
                return found

        monkeypatch.setattr(rg, "_tracker", lambda home: Writing(real(home)))
        rg.fresh(root)
        cache = sdlc.git_common_dir(root) / rg.REGISTER_CACHE
        assert "1" in json.loads(cache.read_text())["wrote"]
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -k "during_a_read" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed, 189 deselected in 0.22s

### Call 9

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "during_a_read" 2>&1 | grep -E "^E  |[0-9]+ (passed|failed)" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert '1' in {}
    1 failed, 189 deselected in 0.20s

### Call 10

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "agrees" 2>&1 | grep -E "^E  +Assert|^FAILED|[0-9]+ (passed|failed)" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 2 == 1
    FAILED tests/test_register_github.py::test_an_issue_the_listing_agrees_with_is_read_no_more[retired idea]
    1 failed, 4 passed, 185 deselected in 0.45s

### Call 11

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "lags_is_read or at_once or failed_read_keeps" 2>&1 | grep -E "^E  +Assert|^FAILED|[0-9]+ (passed|failed)" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert '2026-12-02-1' in ['2026-12-01-1', '2026-12-01-2', '2026-12-01-3', '2026-12-01-4']
    E       AssertionError: assert '2026-12-02-4' in ['2026-12-01-1', '2026-12-01-2', '2026-12-01-3', '2026-12-01-4']
    E       AssertionError: assert '2026-12-02-5' in ['2026-12-01-1', '2026-12-01-2', '2026-12-01-3', '2026-12-01-4']
    E       AssertionError: assert 'from the list.' in '# Register\n\n## [2026-12-01-1] [idea] Reopen drafts\nTheme: drafts\nPriority: high\n\nA person can reopen a draft th...drafts.md`\nCost: S\nValue: low\nRaised by: 012-reopen-drafts (docs)
    E       AssertionError: assert '2026-12-01-1' not in ['2026-12-01-1', '2026-12-01-2', '2026-12-01-3', '2026-12-01-4']
    E       AssertionError: assert '2026-12-02-1' in ['2026-12-01-1', '2026-12-01-2', '2026-12-01-3', '2026-12-01-4']
    E       AssertionError: assert 1 > 1
    FAILED tests/test_register_github.py::test_a_filed_entry_is_read_at_once[idea]
    FAILED tests/test_register_github.py::test_a_filed_entry_is_read_at_once[nit on its theme's issue]
    FAILED tests/test_register_github.py::test_a_filed_entry_is_read_at_once[nit on a new issue]
    FAILED tests/test_register_github.py::test_an_edit_shows_its_new_text_at_once
    FAILED tests/test_register_github.py::test_a_retired_entry_is_gone_at_once - ...

### Call 12

Command:
    grep -n "five minutes after a write" -A3 docs/REFERENCE.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 13

Command:
    grep -n "shows at once" -A4 docs/REFERENCE.md
Exit: 0
Output:
    1589:copy as `status` last read it. An entry just written shows at once all the same: for five minutes
    1590-after a write, each reading reads the issues it touched directly, past a listing that lags, and an
    1591-issue that can't be read keeps what the listing said. Offline, `status` says how old the copy it
    1592-shows is and why GitHub couldn't be reached, a write refuses, writing nothing, and `next-entry`
    1593-gives no id. The issues filed this way are the register's, never intake's: triage passes over every

### Call 14

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    t = p.read_text(encoding="utf-8")
    old = """after a write, each reading reads the issues it touched directly, past a listing that lags, and an
    issue that can't be read keeps what the listing said. Offline,"""
    new = """after a write, each reading reads the issues it touched directly, past a listing that lags, until
    the listing shows each as it read; an issue that can't be read keeps what the listing said. Offline,"""
    assert t.count(old) == 1
    p.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
    EOF
    awk 'NR>=1585 && NR<=1596 && length>100' docs/REFERENCE.md; uv run --group dev ruff check scripts tests -q && uv run --group dev ruff format --check scripts/register_github.py tests/test_register_github.py
Exit: 0
Output:
    the listing shows each as it read; an issue that can't be read keeps what the listing said. Offline, `status` says how old the copy it
    2 files already formatted
    [This command modified 1 file you've previously read: docs/REFERENCE.md. Call Read before editing.]

### Call 15

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    t = p.read_text(encoding="utf-8")
    old = """the listing shows each as it read; an issue that can't be read keeps what the listing said. Offline, `status` says how old the copy it
    shows is"""
    new = """the listing shows each as it read; an issue that can't be read keeps what the listing said.
    Offline, `status` says how old the copy it shows is"""
    assert t.count(old) == 1
    p.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
    EOF
    awk 'NR>=1585 && NR<=1598 && length>100' docs/REFERENCE.md; sed -n 1588,1595p docs/REFERENCE.md
Exit: 0
Output:
    Offline, `status` says how old the copy it shows is and why GitHub couldn't be reached, a write refuses, writing nothing, and `next-entry`
    that only show read GitHub again at most every five minutes, and the board never asks, showing the
    copy as `status` last read it. An entry just written shows at once all the same: for five minutes
    after a write, each reading reads the issues it touched directly, past a listing that lags, until
    the listing shows each as it read; an issue that can't be read keeps what the listing said.
    Offline, `status` says how old the copy it shows is and why GitHub couldn't be reached, a write refuses, writing nothing, and `next-entry`
    gives no id. The issues filed this way are the register's, never intake's: triage passes over every
    one. When the base branch's `.sdlc/work/inbox.md` still holds entries, `status` and `vet` say how
    many and the way on, a move: set `backend` back to `"file"` there, then run `/sdlc:setup register`.

### Call 16

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import textwrap
    p = Path("docs/REFERENCE.md")
    lines = p.read_text(encoding="utf-8").split("\n")
    m = next(i for i, l in enumerate(lines) if l.startswith("A reading is cached in `sdlc-register.json`"))
    e = next(i for i in range(m, m + 40) if lines[i] == "")
    before = " ".join(lines[m:e]).split()
    new = textwrap.wrap(" ".join(lines[m:e]), 100, break_long_words=False, break_on_hyphens=False)
    assert " ".join(new).split() == before
    lines[m:e] = new
    p.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    EOF
    awk 'NR>=1570 && NR<=1600 && length>100' docs/REFERENCE.md; uv run --group dev pytest -q -n 1 tests/test_register_github.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    190 passed in 115.18s (0:01:55)

### Call 17

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 783 2>&1 | tail -4; git status --short
Exit: 0
Output:
    The remote gate's failures:
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses - AssertionError: drop the argument:
    Remote gate red (red at gate (4): pytest): run 52893999511
    783-a-filed-entry-shows-at-once: the remote gate warns: the gate mirror's Actions budget runs out in about 0.7 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $5 would carry it there
     M docs/REFERENCE.md
     M scripts/register_github.py
     M tests/fake_gh.py
     M tests/test_register_github.py
    ?? .sdlc/work/

### Call 18

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses 2>&1 | grep -E "^E " | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: drop the argument:
    E         test_register_github.py: test_a_write_made_during_a_read_stays_to_read: capsys
    E       assert ['test_regist...read: capsys'] == []
    E
    E         Left contains one more item: 'test_register_github.py: test_a_write_made_during_a_read_stays_to_read: capsys'
    E         Use -v to get more diff

### Call 19

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses "tests/test_register_github.py::test_a_write_made_during_a_read_stays_to_read" 2>&1 | tail -1 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 783 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    2 passed in 1.54s

    ✔ Validation passed
    783-a-filed-entry-shows-at-once: the remote gate warns: the gate mirror's Actions budget runs out in about 0.7 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $5 would carry it there

