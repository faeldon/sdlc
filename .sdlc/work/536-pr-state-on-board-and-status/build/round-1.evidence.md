# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b19bba6d-f061-41b0-bab8-0a1b6ae44de7
Task: build

### Call 1

Command:
    cd .sdlc/work/536-pr-state-on-board-and-status && ls -R . && cat intent.md spec.md plan.md; cat decisions.md notes.md entries.md 2>/dev/null; git log --oneline | head -5; git status --short
Exit: 0
Output:
    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    dc99970b Close 527-land-through-a-pull-request
    65d9b065 Close can land a change through a pull request
    cdb5faf7 File 2026-12-22-27
    b460631d Close 529-check-timeout-says-so
    23500ff9 An acceptance check's time limit is the repo's to set, and a check that runs out says it timed out
    ?? ./

### Call 2

Command:
    git grep -n "proposal_said\|proposal_state\|PROPOSALS\|PROPOSAL_LIFECYCLE\|proposal_check\|PROPOSED_REF" -- scripts plugins tests docs | cut -c1-220
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status && git log --oneline -8 main; echo; git log --oneline main | grep -E "53[0-9]-|527" ; echo; git grep -n "remote_changes\|cmd_checkout\|On the remote" -- scripts skills tests docs plugins | head -20; echo ---; git worktree list; git branch -a | head -40; for n in 532 533 535; do ls -d <path-to-clone>/.claude/worktrees/$n-* && head -14 <path-to-clone>/.claude/worktrees/$n-*/.sdlc/work/$n-*/intent.md; done
Exit: 0
Output:
    idea: 2026-12-22-13
    depends_on:
    serves: [O3]
    origin: self
    ---
    <path-to-clone>/.claude/worktrees/535-checkout-from-remote
    ---
    id: 535
    slug: checkout-from-remote
    tier: 2
    impact:
    stage: build
    created: 2026-12-22
    opened: 2026-12-22T13:24Z
    updated: 2026-12-22
    idea: 2026-12-22-14
    depends_on:
    serves: [O3]
    origin: self
    ---

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status && git grep -n "proposal_said\|proposal_state\|PROPOSALS\|PROPOSAL_LIFECYCLE\|PROPOSED_REF" -- scripts plugins tests docs | cut -c1-200; cat .sdlc/work/536-pr-state-on-board-and-status/runs/spec-questions.md; ls <path-to-clone>/.sdlc/reports
Exit: 0
Output:
    captures
    cases-2026-12-12-1
    cases-2026-12-13-1
    cases-2026-12-14-1
    cases-2026-12-15-1
    cases-2026-12-17-1
    cases-2026-12-18-1
    cases-2026-12-18-2
    cases-2026-12-18-3
    cases-2026-12-18-4
    cases-2026-12-19-1
    cases-2026-12-20-1
    cases-2026-12-21-1
    cases-2026-12-21-2
    cases-2026-12-22-1
    cases-2026-12-22-2
    cases-2026-12-22-3
    design
    seeds
    test-audit

### Call 5

Command:
    W=<path-to-clone>/.claude/worktrees; git -C $W/535-checkout-from-remote status --short | head -30; git -C $W/535-checkout-from-remote diff --stat; sed -n '1,200p' $W/535-checkout-from-remote/.sdlc/work/<535>*/spec.md; for n in 532 533; do git -C $W/$n-* diff --stat | tail -15; done
Exit: 0
Output:
      `PASSES_ON`, which it demands of any function that reads the record.
    - **`scripts/closing.py` is `[review] sensitive`**, so the change gets the deep review.
    - **Only the named steps push.** `checkout` only reads the remote.
    - **One yes covers a proposed change's later runs.** That yes stays on the machine it was given on
     scripts/closing.py         |  59 ++++++++--
     scripts/trackers/github.py |  24 ++++
     tests/test_adoption.py     | 114 +++++++++++++++++++
     tests/test_pull_request.py | 272 ++++++++++++++++++++++++++++++++++++++++++++-
     4 files changed, 458 insertions(+), 11 deletions(-)
     AGENTS.md                        |   5 +-
     docs/PROCESS.md                  |  11 +-
     docs/REFERENCE.md                |  37 ++-
     scripts/closing.py               | 351 ++++++++++++++++++++++------
     scripts/run_records.py           |  16 +-
     scripts/sdlc.py                  |   5 +-
     skills/close/pull-request.md     |  45 ++--
     tests/test_modules.py            |  31 ++-
     tests/test_proposal_lifecycle.py |  44 ++--
     tests/test_pull_request.py       | 491 ++++++++++++++++++++++++++++++++++++++-
     10 files changed, 913 insertions(+), 123 deletions(-)

### Call 6

Command:
    cat scripts/ci_reading.py; sed -n 4960,5110p scripts/sdlc.py; sed -n 1490,1560p scripts/run_records.py
Exit: 0
Output:
        """The newest patch round whose ask record `ledger` vouches for, `{round, state, why}`: a copy
        of `factory.py`'s `patch_state()`, pinned; None with none, or with no ledger (456 R4)."""
        for k in reversed(_patch_asked(folder)):
            name = {key: rel.format(k=k) for key, rel in PATCH_RECORDS.items()}
            if _vouched_record(folder, name["ask"], ledger) is None:
                continue
            return {"round": k, **_patch_end(folder, name, ledger)}
        return None


    def _patch_asked(folder: Path) -> list[int]:
        """Every patch round an ask record names, in order, vouched or not."""
        found = [PATCH_ASK_RE.match(p.name) for p in (folder / "build").glob("patch-*.ask.md")]
        return sorted(int(m.group(1)) for m in found if m)


    def _patch_end(folder: Path, name: dict[str, str], ledger: Path | None) -> dict:
        """How a patch round whose records are `name` stands, `{state, why}`: `done` with a vouched
        done record, `stopped` with a vouched stop record (its `WHY:`), else `running`."""
        if _vouched_record(folder, name["done"], ledger) is not None:

### Call 7

Command:
    cat scripts/trackers/github.py; git grep -n "ci_reading\|base_ci\|CI_CACHE" -- . ':!scripts/ci_reading.py' ':!CHANGELOG.md' | cut -c1-200
Exit: 0
Output:
    import subprocess
    from pathlib import Path

    ARCHIVE_LABEL = "sdlc"
    DESCRIPTION = "A change tracked by the sdlc plugin"
    # Archived on the local base branch, open until its Close commit reaches the default branch. Never
    # one of the labels `_reconcile()` manages, so nothing removes it.
    LANDED = "landed"
    # An issue triage has recorded, as an inbox entry, on a change's `closes:` line, or as a verdict
    # that closed it; and one waiting on its author for more detail. Neither is ever managed by sync.
    TRIAGED = "triaged"
    NEEDS_INFO = "needs-info"
    NEEDS_INFO_MARKER = "<!-- sdlc:needs-info -->"
    # One colour per group, so a list of issues reads by group at a glance.
    COLOURS = {
        ARCHIVE_LABEL: "C5DEF5", "tier": "5319E7", "stage": "FBCA04", "impact": "D93F0B",
        LANDED: "0E8A16", TRIAGED: "BFD4F2", NEEDS_INFO: "D876E3",
    }  # fmt: skip
    ...
    </persisted-output>

### Call 8

Command:
    grep -n "^def \|^class \|^[A-Z_]* = " scripts/trackers/github.py; L=$(grep -n "def proposal\b\|def proposal(" scripts/trackers/github.py | head -1 | cut -d: -f1); sed -n "$((L-60)),$((L+110))p" scripts/trackers/github.py; grep -n "def _gh\|def _run\|def ci(" -A28 scripts/trackers/github.py | head -120
Exit: 0
Output:
    162-            out = self._gh(
    163-                "run", "list", "--commit", sha, "--branch", branch,
    164-                "--json", CI_FIELDS, "--limit", str(CI_LIMIT), timeout=timeout,
    165-            )  # fmt: skip
    166-        except subprocess.TimeoutExpired:
    167-            return unknown(f"gh run list timed out after {timeout:g}s")
    168-        except OSError as e:
    169-            return unknown(f"gh run list failed: {e}")
    170-        if out.returncode:
    171-            said = (out.stderr.strip().splitlines() or [""])[-1]
    172-            return unknown(f"gh run list exited {out.returncode}" + (f": {said}" if said else ""))
    173-        try:
    174-            rows = json.loads(out.stdout)
    175-        except ValueError:
    176-            rows = None
    177-        if not isinstance(rows, list):
    178-            return unknown("gh run list --json printed no list")
    179-        runs = [
    180-            {k: r.get(f) for k, f in (("name", "workflowName"), ("status", "status"),
    181-                                      ("conclusion", "conclusion"), ("url", "url"))}

### Call 9

Command:
    git grep -n "ci_reading\|base_ci\|CI_CACHE" -- scripts tests docs AGENTS.md skills plugins .sdlc/config.toml ':!scripts/ci_reading.py' | cut -c1-180; git grep -n "proposal(" -- scripts tests docs | cut -c1-160
Exit: 0
Output:
    scripts/closing.py:2234:    answer = sdlc.tracker(c.main, c.cfg).proposal(ref)
    scripts/closing.py:2369:    allows = mirror.proposal(None)
    scripts/closing.py:2642:def _forget_proposal(c: _Close) -> None:
    scripts/closing.py:2719:        if err := _make_proposal(c, again):
    scripts/closing.py:2736:def _make_proposal(c: _Close, again: bool) -> str | None:
    scripts/closing.py:3018:    c.unavailable or _read_proposal(c)  # an unreadable one is said below, with the rest
    scripts/closing.py:3044:            if why := _read_proposal(c):
    scripts/closing.py:3244:    allows = found.proposal(None) if opens and not away else {}
    scripts/sdlc.py:7007:    answer = found.proposal(ref) if hasattr(found, "proposal") else {"why": "no GitHub tracker"}
    scripts/trackers/github.py:54:# A pull request as `proposal()` reads it (527).
    scripts/trackers/github.py:59:# What the repo allows, each `proposal(None)` key by GitHub's name for it.
    scripts/trackers/github.py:188:    def proposal(self, ref: int | str | None) -> dict:
    tests/test_proposal_lifecycle.py:72:    said = sdlc.tracker(root, sdlc.load_config(root)[0]).proposal(number) if number else {}
    tests/test_pull_request.py:308:        out = _tracker(tmp_path).proposal(ref)
    tests/test_pull_request.py:330:    assert _tracker(tmp_path).proposal(n)["checks"] == said
    tests/test_pull_request.py:337:    out = _tracker(tmp_path).proposal(n)
    tests/test_pull_request.py:344:    out = _tracker(tmp_path).proposal(None)
    tests/test_pull_request.py:349:        out = _tracker(tmp_path).proposal(None)
    tests/test_pull_request.py:352:    out = _tracker(tmp_path).proposal(None)
    tests/test_pull_request.py:1710:def test_a_change_is_dated_by_its_landing_and_measured_by_its_proposal(

### Call 10

Command:
    sed -n 14380,14420p scripts/sdlc.py; sed -n 14640,14900p scripts/sdlc.py
Exit: 0
Output:
        arg("--strict", action="store_true", help="exit 1 if any problem is found"),
    )
    def cli_vet(root: Path, home: Path, args) -> int:
        a = analyze(root)
        print(f"■ Problems: {len(a['problems'])}")
        for pr in a["problems"]:
            print(f"    ⚠  {pr['dir']}: {pr['detail']}")
        if not a["problems"]:
            print("    none ✅")
        return 1 if (args.strict and a["problems"]) else 0


    def main() -> int:
        _utf8_streams()
        ap = _parser(
            "Track the change artifacts under .sdlc/work/ (see the repo's process doc).", False
        )
        # Before parsing: the change's own script may take a flag this copy doesn't know.
        if len(sys.argv) > 1 and sys.argv[1] in OWN_SCRIPT_CMDS and (own := _own_script(repo_root())):
            code = _run_own(own, sys.argv[1:])

### Call 11

Command:
    sed -n 1,130p scripts/board.py; sed -n 440,720p scripts/board.py; grep -n "^def \|^class \|    def \|^[A-Z_]* = \|Thread\|Lock" scripts/board.py
Exit: 0
Output:
    1454:def file_at(root: Path, change: str, rel: str) -> Path | None:
    1472:def route(root: Path, path: str, notice: str | None = None) -> tuple[int, bytes, str]:
    1494:_FRESH = itertools.count()
    1497:def _signature() -> tuple | None:
    1506:def _load_pair():
    1526:class _Unloadable(Exception):
    1527:    def __init__(self, name: str, error: Exception) -> None:
    1534:class _Live:
    1540:    def __init__(self) -> None:
    1542:        self.lock = threading.Lock()
    1544:    def current(self) -> tuple:
    1556:class _Server(ThreadingHTTPServer):
    1563:def _handler(root: Path, port: int) -> type[BaseHTTPRequestHandler]:
    1568:        def do_GET(self) -> None:
    1575:        def _refuse(self) -> None:
    1580:        def _send(self, code: int, body: bytes, kind: str, extra: dict | None = None) -> None:
    1597:        def log_message(self, *args) -> None:
    1603:def serve(root: Path, port: int) -> ThreadingHTTPServer:
    1612:def _board_on(port: int) -> dict | None:
    1623:def cmd_board(root: Path, port: int) -> int:

### Call 12

Command:
    sed -n 2215,2360p scripts/closing.py; sed -n 2620,2670p scripts/closing.py; sed -n 45,112p scripts/trackers/github.py; sed -n 150,190p scripts/board.py; sed -n 1115,1160p scripts/board.py; sed -n 1470,1600p scripts/board.py
Exit: 0
Output:
                self.send_response(code)
                self.send_header("Content-Type", f"{kind}; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.send_header("Cache-Control", "no-store")
                self.send_header("X-Content-Type-Options", "nosniff")
                self.send_header(
                    "Content-Security-Policy",
                    "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; "
                    "connect-src 'self'; img-src 'self' data:; frame-ancestors 'none'",
                )
                for key, value in (extra or {}).items():
                    self.send_header(key, value)
                self.end_headers()
                if self.command != "HEAD":
                    self.wfile.write(body)

            def log_message(self, *args) -> None:
                pass

        return Handler

### Call 13

Command:
    cat tests/conftest.py | head -420; grep -n "^def \|^class \|^@pytest\|^[A-Z_]* = " tests/test_pull_request.py | head -150
Exit: 0
Output:
    1710:def test_a_change_is_dated_by_its_landing_and_measured_by_its_proposal(
    1731:def _wip(changes: list[dict]) -> dict:
    1739:def test_a_change_s_paths_leave_out_the_base_it_landed_on(
    1751:def test_the_retrospective_counts_the_review_wait(
    1769:def test_a_window_with_no_pull_request_says_nothing_of_them(
    1783:def _said(root: Path, capsys, monkeypatch) -> tuple[str, dict]:
    1794:def test_status_and_the_board_say_what_a_proposed_change_waits_on(
    1823:def test_a_local_close_is_shown_as_before(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    1838:REQUIRED = ["tracker", "numbers", "remote", "gh signed in", "rebase merging", "git",
    1840:ADVICE = ["auto-merge", "squash merging off", "merge commits off", "land_deploy"]
    1843:def _pr_check(root: Path, capsys) -> tuple[int, dict, dict]:
    1851:def test_pr_check_on_a_repo_that_is_ready(tmp_path, fake, remote, capsys) -> None:
    1867:def _half_closed(root: Path) -> None:
    1873:def _open_deploy(root: Path) -> None:
    1877:def _behind_theirs(root: Path) -> None:
    1881:@pytest.mark.parametrize(
    1897:def test_pr_check_names_each_prerequisite_unmet(
    1910:def _set_config(root: Path, text: str) -> None:
    1914:def test_pr_check_s_advice_never_fails_it(tmp_path, fake, remote, capsys) -> None:
    1926:def test_pr_check_says_what_it_couldn_t_read(tmp_path, fake, remote, capsys, monkeypatch) -> None:

### Call 14

Command:
    cat tests/test_proposal_lifecycle.py; grep -n "test_status_and_the_board_say_what_a_proposed" -A75 tests/test_pull_request.py
Exit: 0
Output:
    1850-
    1851-def test_pr_check_on_a_repo_that_is_ready(tmp_path, fake, remote, capsys) -> None:
    1852-    """R29: every line of Design's list, all met, exit 0, with nothing changed here or there."""
    1853-    root = _repo(tmp_path, GITHUB)
    1854-    before = _refs(root), _refs(remote), _git(root, "status", "--porcelain"), fake()["prs"]
    1855-    code, out, _ = _pr_check(root, capsys)
    1856-    assert code == 0 and out["land"] == "local"
    1857-    assert [p["name"] for p in out["prerequisites"]] == REQUIRED
    1858-    assert [p["name"] for p in out["advice"]] == ADVICE
    1859-    assert {p["state"] for p in out["prerequisites"] + out["advice"]} == {"met"}, out
    1860-    assert not any("do" in p for p in out["prerequisites"] + out["advice"])
    1861-    after = _refs(root), _refs(remote), _git(root, "status", "--porcelain"), fake()["prs"]
    1862-    assert after == before and not _record(root)
    1863-    assert {tuple(c[:2]) for c in fake()["calls"]} == {("api", "graphql")}
    1864-    assert "pr-check" in sdlc.COMMANDS and "pr-check" not in sdlc.READ_ONLY
    1865-
    1866-
    1867-def _half_closed(root: Path) -> None:
    1868-    _, branch = _shipped(root)
    1869-    _git(root, "merge", "-q", "--ff-only", branch)

### Call 15

Command:
    sed -n 420,620p tests/conftest.py; sed -n 25,72p tests/test_pull_request.py; sed -n 186,225p tests/test_pull_request.py; sed -n 290,360p tests/test_pull_request.py; sed -n 385,440p tests/test_pull_request.py; sed -n 900,915p tests/test_pull_request.py; sed -n 1775,1795p tests/test_pull_request.py
Exit: 0
Output:
        out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date.today())
        assert len(out["changes"]) == 1 and "pull_requests" not in out
        capsys.readouterr()
        sdlc.retro.cmd_retro(root, False, True)
        assert "pull request" not in capsys.readouterr().out


    def _said(root: Path, capsys, monkeypatch) -> tuple[str, dict]:
        """The change's line under `status`'s Landing, and its card on the board."""
        monkeypatch.chdir(root)
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
        capsys.readouterr()
        sdlc.main()
        shown = capsys.readouterr().out.split("■ Landing: 1")[1].split("■")[0]
        (card,) = [c for c in board.state(root)["changes"] if c["id"] == "001"]
        return shown, card


    def test_status_and_the_board_say_what_a_proposed_change_waits_on(
        tmp_path, fake, remote, capsys, monkeypatch

### Call 16

Command:
    sed -n 1,30p tests/test_modules.py; sed -n 95,150p tests/test_modules.py; sed -n 395,520p tests/test_modules.py; sed -n 555,640p tests/test_modules.py; sed -n 1175,1240p tests/test_modules.py; sed -n 2690,2760p tests/test_modules.py; sed -n 25,60p tests/test_sdlc.py; sed -n 2025,2060p tests/test_sdlc.py; sed -n 20,45p tests/test_windows.py; sed -n 540,565p tests/test_windows.py; sed -n 75,110p tests/test_work_folder.py
Exit: 0
Output:
    @pytest.mark.parametrize("script", CORE, ids=lambda p: p.name)
    def test_no_literal_work_path_in_the_script(script: Path) -> None:
        """Every path to the change folder comes from `work_rel()`: a literal `work/` in a string the
        code runs is one a moved repo would read in the wrong place. Docstrings describe, and aren't
        read."""
        found = _work_paths(script.read_text(encoding="utf-8"))
        assert found == [], "\n".join(found)


    def test_the_work_path_guard_reaches_retro_py() -> None:
        retro = CORE[1].read_text(encoding="utf-8")
        assert _work_paths(retro + '\nPATH = "work/x"\n')


    def test_the_work_path_guard_reaches_closing_py() -> None:
        """153 R8: the guard reads `closing.py`, where close builds its paths now."""
        closing = CORE[2].read_text(encoding="utf-8")
        assert CORE[2].name == "closing.py"

### Call 17

Command:
    sed -n 10290,10400p scripts/sdlc.py; grep -n "def _replace_json" -A22 scripts/sdlc.py; grep -n "def _checked_now" -A6 scripts/sdlc.py; grep -n "^def tracker(" -A40 scripts/sdlc.py; sed -n 12715,12775p scripts/sdlc.py; grep -n "def _ledger_dir" -A12 scripts/sdlc.py; grep -n "\"proposal\"\|'proposal'\|proposal" scripts/board.py scripts/board.html; cat tests/lifecycles.py | grep -n "def found_in_scripts" -A15; grep -n "def column" -A45 scripts/sdlc.py | grep -n proposal; grep -n "def behind_trunk" -A22 scripts/sdlc.py
Exit: 0
Output:
    7211-    possible. Status shows anything else, and ship stops on it, before the gate and the review run
    7212-    on a base that close would refuse."""
    7213-    if not trunk:
    7214-        return None
    7215-    out = _git(main, "rev-list", "--count", f"refs/heads/{branch}..refs/heads/{trunk}")
    7216-    return int(out) if out and out.isdigit() else None
    7217-
    7218-
    7219-# An open change nothing has touched for this long is quiet: no session is likely on it, so the
    7220-# status skill may recommend finishing it. A busier one is in flight, someone's already.
    7221-QUIET_HOURS = 24
    7222-
    7223-
    7224-def last_touched(root: Path, rec: dict, trunk: str | None) -> float | None:
    7225-    """When an open change was last worked on, as a POSIX timestamp: the newest of its branch's
    7226-    own last commit and the times the files `git status` lists in its checkout were modified (in
    7227-    the main checkout, only those under its folder). None when neither says anything.
    7228-    Read-only: one log and one status per change."""
    7229-    checkout = checkout_of(Path(root, rec["dir"]))
    7230-    branch = f"refs/heads/{rec['id']}-{rec['slug']}"

### Call 18

Command:
    sed -n 60,80p AGENTS.md; sed -n 150,185p AGENTS.md; sed -n 305,350p AGENTS.md; grep -rn "never ask\|pull request" docs/REFERENCE.md | cut -c1-220; sed -n 370,460p docs/CONTRIBUTING.md; grep -n "pull request\|sdlc-ci" docs/FEATURES.md docs/PROCESS.md skills/status/*.md skills/close/*.md README.md | cut -c1-260
Exit: 0
Output:
    docs/PROCESS.md:239:### A change's pull request: `PROPOSAL_LIFECYCLE`
    docs/PROCESS.md:242:says of its pull request, and whether anything moved since close last pushed. It is `proposed`
    skills/status/SKILL.md:66:for one with a pull request), and a factory landing in flight. While a patch round runs on a put-back
    skills/status/SKILL.md:230:   waits on a pull request names its step in its line: give that step, but one only `waiting on
    skills/close/pull-request.md:1:# Close — through a pull request
    skills/close/pull-request.md:11:branch moved, or the change was shipped again), `merged` or `closed`. `pr` is the pull request:
    skills/close/pull-request.md:21:- **Commits only the local base branch has.** No pull request carries them, so close stops until
    skills/close/pull-request.md:26:- **Work the pull request merged without.** The change was shipped again, and GitHub merged the
    skills/close/pull-request.md:41:Show the state, the pull request's `url` when it has one, its approvals and checks, and what
    skills/close/pull-request.md:42:`skipped` lists: the steps this run would take. When the run sends the pull request's text, show its
    skills/close/pull-request.md:68:- Exit 0 with `state` `proposed`: the pull request is open and waiting. That is no failure, and the
    skills/close/pull-request.md:74:  pull request. A rebase that conflicts leaves the branch, the remote and the pull request as they
    skills/close/SKILL.md:3:description: Close a shipped change from the session you're in — bring the session back to the main checkout, fast-forward main to the change's branch, mirror its folder to the tracker (its GitHub issue by default),
    skills/close/SKILL.md:43:**A repo can land through pull requests instead.** With `[git] land = "pr"` on the base branch,
    skills/close/SKILL.md:45:pull request, and a later run, once GitHub has merged it, does the rest. The JSON says so with
    skills/close/SKILL.md:238:  pull request.
    skills/close/SKILL.md:239:- Merging, approving or reviewing a pull request, or changing a setting on GitHub: a person's.
    README.md:35:branch takes changes only by pull request, `[git] land = "pr"` has close open one instead
    README.md:36:([Landing through a pull request](docs/REFERENCE.md#landing-through-a-pull-request-git-land)).
    README.md:68:commits and pull requests, and with it off, hides those lines through `.claude/settings.json`.

### Call 19

Command:
    grep -n "problem=" scripts/closing.py; grep -n "problem" <path-to-clone>/.claude/worktrees/533-fold-teammate-fixups/scripts/closing.py | grep -n "_seen\|problem=" ; git -C <path-to-clone>/.claude/worktrees/533-fold-teammate-fixups diff scripts/sdlc.py scripts/run_records.py | head -80; grep -n "\"land\"" scripts/sdlc.py | head; grep -n "^def .*one_line\|^def _cut\|^def .*clip\|^def _short" scripts/sdlc.py scripts/run_records.py; grep -n "FAKE_GH_SLEEP" -r tests | head; sed -n 370,385p docs/REFERENCE.md; sed -n 222,240p skills/status/SKILL.md; sed -n 55,70p skills/status/SKILL.md; sed -n 40,55p skills/close/SKILL.md; grep -n "test_the_board_writes_nothing" -B12 -A45 tests/test_board.py; grep -n "sdlc_modules\|round_gate" tests/round_gate.py | head -5; grep -rn "ci_reading" .sdlc/config.toml .sdlc/*.md tests/round_gate.py
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 20

Command:
    D=<path-to-clone>/.claude/worktrees/535-checkout-from-remote; grep -n "def remote_changes" -A40 $D/scripts/sdlc.py; grep -n "On the remote" $D/scripts/sdlc.py; git -C $D diff scripts/sdlc.py | grep "^[+-]" | grep -n "proposal_said\|opened from another" 
Exit: 0
Output:
    3326-    if why is None and not hasattr(mirror, "proposal"):
    3327-        why = f"archive.target {cfg['archive']['target']!r} opens none"
    3328-    answer = mirror.proposal(name) if why is None else {}
    3329-    if answer.get("state") == "unknown":
    3330-        why = answer["why"]
    3331-    elif answer and answer["head"] != entry["close"]:
    3332-        why = f"#{answer['number']}, {answer['state']}, isn't at {entry['close'][:10]}"
    3333-    if why:
    3334-        return entry, f"  ⚠  its pull request couldn't be read, so close looks for it: {why}"
    3335-    return {**entry, "url": answer["url"], "told": entry["commit"]}, f"  proposed {answer['url']}"
    3336-
    3337-
    3338-def _make_checkout(
    3339-    home: Path, cfg: dict, name: str, commit: str, entry: dict | None, adopt: dict | None
    3340-) -> tuple[Path | None, str | None]:
    3341-    """Make change `name`'s worktree at `commit`: (path, what git said though it was made, or
    3342-    None) or (None, why). Under `_main_lock()`, where what another session may have done since is
    3343-    checked again. A proposed change's record, `adopt`, is written first and taken back when the
    14731:        print(f"\n■ On the remote: {len(on_remote)}")
    311:+        said = f"its pull request was opened from another checkout: {again} goes on with it"

### Call 21

Command:
    grep -n "problem=" scripts/closing.py; grep -n "\"land\"" scripts/sdlc.py | head -5; grep -rn "FAKE_GH_SLEEP" tests | head -5; sed -n 370,385p docs/REFERENCE.md; sed -n 222,240p skills/status/SKILL.md; sed -n 55,70p skills/status/SKILL.md; sed -n 40,55p skills/close/SKILL.md; grep -n "def test_the_board_writes_nothing" -A45 tests/test_board.py; grep -rn "ci_reading" .sdlc tests/round_gate.py --include=*.toml --include=*.py
Exit: 0
Output:
    679-    assert {c["change"]: c for c in st["changes"]}["016-draft-tags"]["progress"]["step"] == "review"
    680-    # 455 R2: the count is what can start now, the waiting seed left out.
    681-    assert st["register"]["count"] == 4 and len(st["seed_drafts"]) == 2
    682-    _get(url + "/state.json", "POST")
    683-    assert _git(root, "status", "--porcelain", "--ignored") == before
    684-    assert held() == kept, "the seed folders are as they were"
    685-    assert sorted(p.name for p in common.iterdir()) == listed, "nothing new in the git common dir"
    686-
    687-
    688-@pytest.mark.portable
    689-def test_a_second_board_reports_the_first_and_anything_else_is_refused(served, capsys) -> None:
    690-    root, url, port = served
    691-    assert board.cmd_board(root, port) == 0
    692-    assert json.loads(capsys.readouterr().out) == {"url": f"{url}/", "serving": "already"}
    693-    other = ThreadingHTTPServer(("127.0.0.1", 0), SimpleHTTPRequestHandler)
    694-    threading.Thread(target=other.serve_forever, daemon=True).start()
    695-    try:
    696-        taken = other.server_address[1]
    697-        assert board.cmd_board(root, taken) == 1
    698-        assert f"port {taken}" in json.loads(capsys.readouterr().out)["refusals"][0]

### Call 22

Command:
    cat > .sdlc/work/536-pr-state-on-board-and-status/plan.md <<'EOF'
    ---
    id: 536
    slug: pr-state-on-board-and-status
    kind: plan
    created: 2026-12-22
    updated: 2026-12-22
    ---

    # 536 — The board and status show each pull request as GitHub has it, and teammates' open ones · plan

    > Written after reading the code; updated when the build departs from it.

    **Two parts.** 535-checkout-from-remote isn't on the base branch. R1–R12 don't rest on it, and are
    built first (slices 1–4). R13–R18 do: `sdlc.py checkout`, `status`'s `■ On the remote`, and the rule
    for what the base holds no `Close` or `Drop` of (`_ended_on_base()`) are all 535's, and a second
    copy of them here would be thrown away. Slices 5 and 6 wait for it.

    ## Files to change

    Code, slices 1–4:

    - `scripts/trackers/github.py`: `PR_FIELDS` gains `reviewDecision` and `mergeStateStatus`;
      `_proposal_of(pr)`, the one mapping, taken out of `proposal()`; `proposal(ref, timeout=None)`;
      `open_proposals(base, limit, timeout)`.
    - `scripts/pr_reading.py` (new): `PR_CACHE`, `PR_EVERY`, `PR_TIMEOUT`; which entries are asked
      about, the newest usable reading of each, what is due, the bounded refresh, the write, and what is
      shown. Bound to `sdlc.py` as `ci_reading.py` is.
    - `scripts/sdlc.py`: load it; `proposal_said(..., reading=None)`, `proposal_facts()` and
      `_proposal_step()` beside it; `cli_status()` reads after CI; the `READ_ONLY` comment.
    - `scripts/board.py`: `pull_readings()`, its memory, lock and one background thread; `_entry()`
      takes the change's reading; the docstrings that say it makes no call.

    Docs: `AGENTS.md` (*Modules loaded by path*, *Landing through a pull request*, *Updates*),
    `docs/REFERENCE.md`, `docs/CONTRIBUTING.md` (Layout, *Writing a tracker*), `docs/FEATURES.md`,
    `skills/status/SKILL.md`, `skills/close/SKILL.md`; `checks.md` for R22.

    Tests: `tests/test_pr_reading.py` (new); `tests/conftest.py`'s fake `gh` (the listing, a slow or
    held `pr` call that records itself before it waits); `tests/test_pull_request.py`'s one test the
    Design names; `tests/test_proposal_lifecycle.py`'s `PASSES_ON` rows; the module lists in
    `test_modules.py`, `test_sdlc.py`, `test_windows.py`, `test_work_folder.py`;
    `test_agents_md_names_every_state_write`.

    Slices 5 and 6: `scripts/pr_reading.py` (the listing's entry), `scripts/sdlc.py` (535's section),
    `scripts/board.py`, `scripts/board.html`, `tests/test_board.py`.

    **Reused, not re-derived:** `_replace_json()`, `_checked_now()`, `git_common_dir()`, `proposals()`,
    `tracker()`, `run_records.proposal_state()`, `behind_trunk()`'s count already on each record; and
    535's `remote_changes()` and `_ended_on_base()`.

    ## Work order

    1. **The tracker** (R12, and R1's inputs): the mapping, the three keys, the timeout, the listing.
    2. **The words** (R1–R3): `proposal_facts()`, `_proposal_step()`, `proposal_said()`'s `reading`.
    3. **`status`** (R1, R4–R7, R19): the module, the cache, the shared time limit, the call.
    4. **The board** (R1, R8–R11, R19): the memory, the thread, the merge with the cache. Then the
       module lists, R20, R21 and the docs these four slices make true.
    5. **After 535: `status`'s remote lines** (R13, R14, R16, R18): the listing's cache entry, joined to
       `remote_changes()` by branch.
    6. **After 535: the board's section** (R13, R15–R18), and the rest of R22.

    Decisions made while reading:

    - A cached entry dated ahead of now is dropped as it is read. Left in, it would always be "newer"
      than the board's memory, and every poll would ask again.
    - A call is started only with a tenth of `PR_TIMEOUT` left, since one given less would only time out
      and be kept as a failure for `PR_EVERY`.
    - A reading that isn't in yet is said on the board too, `(not read yet)`, as in `status`: the spec's
      *Always: say when a reading is unknown*.

    ## Tests

    - R1: each table row, read in `status` and on the board. R2: every pair, pure. R3: a row each, pure.
    - R4, R5, R6, R7: calls counted on the fake; a row per failure; a hanging `gh`; the record's bytes.
    - R8, R9, R10, R11: the fake held open while the board is polled; twenty polls; the common dir and
      checkouts compared; `column` and `needs` with and without a reading.
    - R12: a fork's, a closed one, another base, and a cut listing.
    - R19: `land` unset and `local`, targets `none` and `command`, `vet` and `status --json`.
    - R20: `tests/test_proposal_lifecycle.py`. R21: `test_agents_md_names_every_state_write`.
    - R13–R18: with slices 5 and 6. R22: `checks.md`, *The docs say GitHub is read*, whole with slice 6.

    ## Rollback

    `git revert <sha>` covers the code. It leaves `sdlc-pull-requests.json` in the git common dir, which
    nothing else reads: `rm "$(git rev-parse --git-common-dir)/sdlc-pull-requests.json"`. Nothing is
    written on GitHub or in close's record.
    EOF
    grep -n '"conflict"' scripts/closing.py | head; sed -n 5,30p tests/test_pull_request.py; grep -n "def test_.*portable" tests/test_pull_request.py | head -2; grep -n "def served" -B3 -A30 tests/test_board.py
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 23

Command:
    cat > /tmp/p536_1.py <<'EOF'
    from pathlib import Path
    p = Path("tests/conftest.py")
    s = p.read_text(encoding="utf-8")
    def rep(a, b):
        global s
        assert s.count(a) == 1, (s.count(a), a)
        s = s.replace(a, b)
    rep('''def done(code=0, out=None):
        json.dump(st, open(path, "w"))
        if out''', '''def save():
        # By a replace, so a test that reads the state while a call runs never sees half of it.
        with open(f"{path}.{os.getpid()}", "w") as f:
            json.dump(st, f)
        os.replace(f"{path}.{os.getpid()}", path)


    def done(code=0, out=None):
        save()
        if out''')
    rep('''def pr_shape(p):
    ''', '''def pr_waits():
        # A `pr` call hangs while the file FAKE_GH_HOLD_PR names exists (536), its call kept first, so
        # one killed by a timeout is still counted; then it answers from the state as it is by then.
        global st
        held = os.environ.get("FAKE_GH_HOLD_PR")
        if not held or not os.path.exists(held):
            return
        import time
        save()
        for _ in range(3000):
            if not os.path.exists(held):
                break
            time.sleep(0.01)
        st = json.load(open(path))


    def pr_shape(p):
    ''')
    rep('''if args[0] == "pr":
        prs = st.setdefault("prs", [])
    ''', '''if args[0] == "pr":
        pr_waits()
        prs = st.setdefault("prs", [])
    ''')
    rep('''        want = args[args.index("--head") + 1]
            done(out=json.dumps([
                pr_shape(p) for p in prs if p["headRefName"] == want and p["state"] == "OPEN"
            ]))
    ''', '''        found = [p for p in prs if p["state"] == "OPEN"]
            if "--head" in args:
                found = [p for p in found if p["headRefName"] == args[args.index("--head") + 1]]
            else:
                # Newest first, as gh lists them, of the one base asked for.
                want = args[args.index("--base") + 1]
                found = [p for p in reversed(found) if p["baseRefName"] == want]
                found = found[: int(args[args.index("--limit") + 1])]
            done(out=json.dumps([pr_shape(p) for p in found]))
    ''')
    rep('''    monkeypatch.delenv("FAKE_GH_FAIL_PR", raising=False)
    ''', '''    monkeypatch.delenv("FAKE_GH_FAIL_PR", raising=False)
        monkeypatch.delenv("FAKE_GH_HOLD_PR", raising=False)
    ''')
    p.write_text(s, encoding="utf-8")
    EOF
    python3 /tmp/p536_1.py && git diff --stat
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 24

Command:
    uv run --quiet --group dev pytest -q tests/test_pr_reading.py
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 302.1s, so the command didn't run

### Call 25

Command:
    uv run --quiet --group dev pytest -q tests/test_pr_reading.py
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 26

Command:
    git status --short
Exit: 0
Output:
     M tests/conftest.py
    ?? .sdlc/work/536-pr-state-on-board-and-status/
    ?? tests/test_pr_reading.py

### Call 27

Command:
    uv run --quiet --group dev pytest -q tests/test_pr_reading.py
Exit: 1
Output:
            monkeypatch.setenv("FAKE_GH_FAIL_PR", "list")
    >       out = pr._tracker(tmp_path).open_proposals("main", 5, 5)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       AttributeError: 'Tracker' object has no attribute 'open_proposals'

    tests/test_pr_reading.py:107: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_pr_reading.py::test_proposal_says_whether_it_is_approved_refused_or_behind[more0-False-False-False]
    FAILED tests/test_pr_reading.py::test_proposal_says_whether_it_is_approved_refused_or_behind[more1-True-False-False]
    FAILED tests/test_pr_reading.py::test_proposal_says_whether_it_is_approved_refused_or_behind[more2-False-True-False]
    FAILED tests/test_pr_reading.py::test_proposal_says_whether_it_is_approved_refused_or_behind[more3-True-False-False]
    FAILED tests/test_pr_reading.py::test_proposal_says_whether_it_is_approved_refused_or_behind[more4-False-False-False]
    FAILED tests/test_pr_reading.py::test_proposal_says_whether_it_is_approved_refused_or_behind[more5-True-False-False]
    FAILED tests/test_pr_reading.py::test_proposal_says_whether_it_is_approved_refused_or_behind[more6-False-True-False]
    FAILED tests/test_pr_reading.py::test_proposal_says_whether_it_is_approved_refused_or_behind[more7-False-False-True]
    FAILED tests/test_pr_reading.py::test_proposal_says_whether_it_is_approved_refused_or_behind[more8-False-False-False]
    FAILED tests/test_pr_reading.py::test_a_proposal_that_times_out_or_won_t_start_is_unknown
    FAILED tests/test_pr_reading.py::test_the_open_ones_into_the_base_are_listed_in_one_call
    FAILED tests/test_pr_reading.py::test_a_listing_that_fails_says_why - Attribu...
    12 failed in 4.21s

### Call 28

Command:
    cat > /tmp/p536_2.py <<'EOF'
    from pathlib import Path
    p = Path("scripts/trackers/github.py")
    s = p.read_text(encoding="utf-8")
    def rep(a, b):
        global s
        assert s.count(a) == 1, (s.count(a), a)
        s = s.replace(a, b)
    rep('''    "autoMergeRequest"
    )
    ''', '''    "autoMergeRequest,reviewDecision,mergeStateStatus"
    )
    # And as `open_proposals()` lists the open ones (536).
    PR_LISTED = f"{PR_FIELDS},headRefName,title,isCrossRepository"
    ''')
    rep('''def ci_state(runs: list[dict])''', '''def proposal_of(pr: dict) -> dict:
        """One pull request, from GitHub's own fields to what `proposal()` says of it, for that call
        and the listing alike, so the two can't disagree. Where the repo requires no review GitHub gives
        no decision, and the reviews themselves decide. Pure."""
        auto = (pr.get("autoMergeRequest") or {}).get("mergeMethod")
        reviews = [r.get("state") for r in pr.get("latestReviews") or []]
        decision = pr.get("reviewDecision")
        refused = decision == "CHANGES_REQUESTED" if decision else "CHANGES_REQUESTED" in reviews
        approved = decision == "APPROVED" if decision else "APPROVED" in reviews and not refused
        return {
            "number": pr["number"],
            "url": pr["url"],
            "state": str(pr["state"]).lower(),
            "head": pr.get("headRefOid"),
            "sha": (pr.get("mergeCommit") or {}).get("oid"),
            "approvals": reviews.count("APPROVED"),
            "approved": approved,
            "changes_requested": refused,
            "checks": checks_state(pr.get("statusCheckRollup") or []),
            "mergeable": str(pr.get("mergeable") or "unknown").lower(),
            "behind": pr.get("mergeStateStatus") == "BEHIND",
            "auto_merge": auto == "REBASE",
            "why": f"auto-merge is on with {auto}, not REBASE" if auto not in (None, "REBASE")
            else None,
        }  # fmt: skip


    def ci_state(runs: list[dict])''')
    a = s.index("    def proposal(self, ref: int | str | None) -> dict:")
    b = s.index("    def _allows(self) -> dict:")
    s = s[:a] + '''    def _read(self, *args: str, timeout: float | None = None) -> tuple[object, str]:
            """What a `gh` call that prints JSON answered, or None with why: it failed, ran past
            `timeout` seconds, wouldn't start or printed something else. Reads the network."""
            name = " ".join(["gh", *args[:2]])
            try:
                out = self._gh(*args, timeout=timeout)
            except subprocess.TimeoutExpired:
                return None, f"{name} timed out after {timeout:.0f}s"
            except OSError as e:
                return None, f"{name} failed: {e}"
            try:
                return (json.loads(out.stdout) if out.returncode == 0 else None), out.stderr.strip()
            except ValueError:
                return None, f"{name} printed no JSON"

        def proposal(self, ref: int | str | None, timeout: float | None = None) -> dict:
            """The pull request `ref` (its number, or its branch) as GitHub has it now: `{number, url,
            state, head, sha, approvals, approved, changes_requested, checks, mergeable, behind,
            auto_merge, why}`. `state` is `open`, `merged`, `closed` or, whenever it can't be read or
            `timeout` seconds run out, `unknown` with `why`; `head` is the branch's tip and `sha` the
            commit it merged as; `approved` and `changes_requested` are GitHub's verdict on the
            reviews, `behind` whether the branch must be updated before it can merge, and `auto_merge`
            is on only by rebase. With `ref` None, what the repo allows instead: `{rebase, squash,
            merge, auto_merge, why}`, each None when it can't be read."""
            if ref is None:
                return self._allows()
            pr, why = self._read("pr", "view", str(ref), "--json", PR_FIELDS, timeout=timeout)
            state = str(pr.get("state") or "").lower() if isinstance(pr, dict) else ""
            if state not in ("open", "merged", "closed"):
                blank = dict.fromkeys(proposal_of({"number": None, "url": None, "state": None}))
                why = why or f"gh pr view gave no state for {ref}"
                return {**blank, "state": "unknown", "why": why}
            return proposal_of(pr)

        def open_proposals(self, base: str, limit: int, timeout: float) -> dict:
            """This repo's own open pull requests into `base`, a fork's left out, from one listing of
            the newest `limit` within `timeout` seconds: `{open, more, why}`, each of `open` in
            `proposal()`'s shape with its `branch` and `title`, `more` whether the limit cut the
            listing. One that can't be read is none, with `why`. Reads the network."""
            rows, why = self._read(
                "pr", "list", "--base", base, "--state", "open", "--limit", str(limit + 1),
                "--json", PR_LISTED, timeout=timeout,
            )  # fmt: skip
            if not isinstance(rows, list):
                return {"open": [], "more": False, "why": why or "gh pr list printed no list"}
            return {
                "open": [
                    {**proposal_of(p), "branch": p.get("headRefName"), "title": p.get("title")}
                    for p in rows[:limit]
                    if not p.get("isCrossRepository")
                ],
                "more": len(rows) > limit,
                "why": None,
            }

    ''' + s[b:]
    p.write_text(s, encoding="utf-8")
    EOF
    python3 /tmp/p536_2.py && uv run --quiet --group dev pytest -q --tb=short tests/test_pr_reading.py tests/test_pull_request.py -k "proposal or listed or listing or propose or checks_state or unreadable" -n 4
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................                                 [100%]
    40 passed in 12.84s

### Call 29

Command:
    cat >> tests/test_pr_reading.py <<'EOF'


    # ---------------------------------------------------------------- the words

    ENTRY = {"number": 7, "url": "https://github.com/o/r/pull/7", "pushed": "a",
             "seen": {"state": "open"}}  # fmt: skip
    READ = {"state": "open", "approvals": 0, "approved": False, "changes_requested": False,
            "checks": "none", "mergeable": "mergeable", "behind": False, "auto_merge": True,
            "why": None}  # fmt: skip
    WAIT = "/sdlc:close 001 once it has merged"
    # Each thing a reading can say that has a step of its own: the reading, the fact in the line and
    # the step, the one that wins first.
    STEPS = [
        ({"mergeable": "conflicting"}, "conflicts with its base",
         ": /sdlc:ship 001, then /sdlc:close 001"),
        ({"changes_requested": True}, "changes requested",
         ": make them, then /sdlc:ship 001 and /sdlc:close 001"),
        ({"checks": "failing"}, "checks failing",
         ": fix them, then /sdlc:ship 001 and /sdlc:close 001"),
        ({"behind": True}, "behind its base", ": /sdlc:close 001 brings it up to date"),
        ({"auto_merge": False}, "auto-merge is off",
         ": once approved, Rebase and merge on GitHub, then /sdlc:close 001"),
        ({"approvals": 1}, "in review, approved by 1 so far", f": {WAIT}"),
    ]  # fmt: skip


    def _words(reading: dict | None, entry: dict = ENTRY, behind: int | None = None) -> str:
        return sdlc.proposal_said(NAME, entry, behind, reading)["said"]


    @pytest.mark.portable
    @pytest.mark.parametrize("first", range(len(STEPS)))
    @pytest.mark.parametrize("second", range(len(STEPS)))
    def test_every_fact_is_listed_and_one_step_named(first, second) -> None:
        """R2: each pair, whichever comes first: both facts, and the first one's step alone."""
        if first >= second:
            pytest.skip("each pair once")
        (one, fact, step), (two, other, _) = STEPS[first], STEPS[second]
        said = _words({**READ, **one, **two})
        facts, _, named = said.partition(": ")
        if "changes requested" in facts and "approved by 1" in other:
            other = "approved by 1"  # refused by another: never `in review`
        assert fact in facts and other in facts, said
        assert f": {named}" == step, said


    @pytest.mark.portable
    def test_a_count_of_what_it_is_behind_is_said() -> None:
        """The count this checkout can make is given, whether or not GitHub says it is behind."""
        for more in ({}, {"behind": True}):
            said = _words({**READ, **more}, behind=3)
            assert said == "in review, behind its base by 3: /sdlc:close 001 brings it up to date"


    @pytest.mark.portable
    def test_a_merge_by_hand_waits_for_the_approval_or_the_checks_it_lacks() -> None:
        """R1: with auto-merge off a person merges it, and only once it can be."""
        off = {**READ, "auto_merge": False, "approvals": 1, "approved": True}
        by_hand = "Rebase and merge on GitHub, then /sdlc:close 001"
        assert _words({**off, "checks": "passing"}).endswith(f"auto-merge is off: {by_hand}")
        assert _words({**off, "checks": "pending"}).endswith(f": once its checks pass, {by_hand}")


    @pytest.mark.portable
    @pytest.mark.parametrize("state", ["open", "merged", "closed", "unknown", "unread"])
    @pytest.mark.parametrize(
        "entry",
        [
            {k: v for k, v in ENTRY.items() if k != "number"},
            {**ENTRY, "seen": {"state": "merged", "problem": "shape"}},
            {**ENTRY, "seen": {"state": "open", "problem": "conflict"}},
        ],
        ids=["no number", "shape", "conflict"],
    )
    def test_what_only_close_knows_still_shows(entry, state) -> None:
        """R3: today's words, whatever GitHub says of it now."""
        assert _words({**READ, "state": state, "why": "boom"}, entry) == _words(None, entry)


    @pytest.mark.portable
    @pytest.mark.parametrize("seen", [{"state": "open"}, {"state": "merged"}, {"state": "closed"}])
    def test_an_unknown_reading_keeps_close_s_words(seen) -> None:
        """R5, R6: with why it isn't known, after the words close's own reading gives."""
        entry = {**ENTRY, "seen": seen}
        own = _words(None, entry)
        failed = {"state": "unknown", "why": "boom"}
        assert _words(failed, entry) == f"{own} (GitHub couldn't be read: boom)"
        assert _words({"state": "unread"}, entry) == f"{own} (not read yet)"
        # A pull request reopened, or merged, since close last read it reads as it is now.
        assert _words(READ, entry) == f"in review: {WAIT}"
        assert _words({**READ, "state": "merged"}, entry) == "merged: /sdlc:close 001 finishes it"
    EOF
    uv run --quiet --group dev pytest -q --tb=line tests/test_pr_reading.py -m portable 2>&1 | tail -8; grep -n "def proposal_said" scripts/sdlc.py
Exit: 0
Output:
    FAILED tests/test_pr_reading.py::test_what_only_close_knows_still_shows[conflict-merged]
    FAILED tests/test_pr_reading.py::test_what_only_close_knows_still_shows[conflict-closed]
    FAILED tests/test_pr_reading.py::test_what_only_close_knows_still_shows[conflict-unknown]
    FAILED tests/test_pr_reading.py::test_what_only_close_knows_still_shows[conflict-unread]
    FAILED tests/test_pr_reading.py::test_an_unknown_reading_keeps_close_s_words[seen0]
    FAILED tests/test_pr_reading.py::test_an_unknown_reading_keeps_close_s_words[seen1]
    FAILED tests/test_pr_reading.py::test_an_unknown_reading_keeps_close_s_words[seen2]
    35 failed, 21 skipped, 12 deselected in 0.22s
    5023:def proposal_said(change: str, entry: dict | None, behind: int | None = None) -> dict | None:

### Call 30

Command:
    cat > /tmp/p536_3.py <<'EOF'
    from pathlib import Path
    def edit(path, *pairs):
        p = Path(path); s = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert s.count(a) == 1, (s.count(a), a)
            s = s.replace(a, b)
        p.write_text(s, encoding="utf-8")
    edit("tests/test_pr_reading.py",
    ('''@pytest.mark.parametrize("first", range(len(STEPS)))
    @pytest.mark.parametrize("second", range(len(STEPS)))
    ''', '''@pytest.mark.parametrize("first, second", itertools.combinations(range(len(STEPS)), 2))
    '''),
    ('''    if first >= second:
            pytest.skip("each pair once")
    ''', ''),
    ('''from __future__ import annotations

    import pytest
    ''', '''from __future__ import annotations

    import itertools

    import pytest
    '''))
    edit("scripts/sdlc.py",
    ('''def proposal_said(change: str, entry: dict | None, behind: int | None = None) -> dict | None:
        """What a shipped change waiting on its pull request waits on, for `status` and the board, from
        its record alone: `{said, url}`, the words with the next step in them when there is one, and the
        pull request's link; None with no record. It is what close last saw, never what GitHub says
        now, so a merge shows only as the wait it was until close reads it, and the wait names close."""
        if entry is None:
            return None
        number, seen, url = change.split("-")[0], entry.get("seen") or {}, entry.get("url")
        state = run_records.proposal_state(entry, None, False)
        again''', '''def proposal_facts(reading: dict, behind: int | None = None) -> str:
        """What GitHub says of an open pull request, from its tracker's `reading`, as `status` and the
        board list it: the review first, then its checks, a conflict, whether it is behind its base (by
        `behind`, where this checkout can count it) and auto-merge off. No step, no change's name. Pure."""
        approvals = reading.get("approvals") or 0
        if reading.get("changes_requested"):
            facts = ["changes requested"] + ([f"approved by {approvals}"] if approvals else [])
        elif reading.get("approved"):
            facts = [f"approved by {approvals}" if approvals else "approved"]
        else:
            facts = ["in review"] + ([f"approved by {approvals} so far"] if approvals else [])
        checks = {"passing": "passing", "failing": "failing", "pending": "running"}
        if word := checks.get(reading.get("checks")):
            facts.append(f"checks {word}")
        if reading.get("mergeable") == "conflicting":
            facts.append("conflicts with its base")
        if behind or reading.get("behind"):
            facts.append("behind its base" + (f" by {behind}" if behind else ""))
        if reading.get("auto_merge") is False:
            facts.append("auto-merge is off")
        return ", ".join(facts)


    def _proposal_step(number: str, reading: dict, behind: int | None) -> str:
        """The one step an open pull request's `reading` leaves the person, the first that applies: a
        conflict, changes requested, checks failing, behind, auto-merge off, else the wait. Pure."""
        again, mended = f"/sdlc:close {number}", f"/sdlc:ship {number} and /sdlc:close {number}"
        if reading.get("mergeable") == "conflicting":
            return f"/sdlc:ship {number}, then {again}"
        if reading.get("changes_requested"):
            return f"make them, then {mended}"
        if reading.get("checks") == "failing":
            return f"fix them, then {mended}"
        if behind or reading.get("behind"):
            return f"{again} brings it up to date"
        if reading.get("auto_merge") is False:
            first = "" if reading.get("approved") else "once approved, "
            if not first and reading.get("checks") == "pending":
                first = "once its checks pass, "
            return f"{first}{BY_HAND_MERGE}, then {again}"
        return f"{again} once it has merged"


    def proposal_said(
        change: str, entry: dict | None, behind: int | None = None, reading: dict | None = None
    ) -> dict | None:
        """What a shipped change waiting on its pull request waits on, for `status` and the board:
        `{said, url}`, the words with the next step in them, and the pull request's link; None with no
        record. `reading` is what GitHub says of it now, as `pr_reading.py` gives it. With none it is
        the record's alone, what close last saw; so it is when only close knows what stopped it (no
        pull request recorded, a wrong merge, a rebase that conflicted), and when the reading couldn't
        be made, which the words then say."""
        if entry is None:
            return None
        number, seen, url = change.split("-")[0], entry.get("seen") or {}, entry.get("url")
        if entry.get("number") is None or seen.get("problem") in ("shape", "conflict"):
            reading = None
        now = (reading or {}).get("state")
        state = run_records.proposal_state(entry, now, False)
        again'''),
    ('''        said = f"pull request closed: /sdlc:drop {number} ends it, or reopen it, then {again}"
        elif seen''', '''        said = f"pull request closed: /sdlc:drop {number} ends it, or reopen it, then {again}"
        elif now == "open":
            said = f"{proposal_facts(reading, behind)}: {_proposal_step(number, reading, behind)}"
        elif seen'''),
    ('''        said = f"waiting on review: {again} once it has merged"
        return {"said": said, "url": url}
    ''', '''        said = f"waiting on review: {again} once it has merged"
        if now == "unknown":
            said += f" (GitHub couldn't be read: {reading.get('why')})"
        elif now == "unread":
            said += " (not read yet)"
        return {"said": said, "url": url}
    '''))
    EOF
    python3 /tmp/p536_3.py && uv run --quiet --group dev pytest -q --tb=short tests/test_pr_reading.py -m portable 2>&1 | tail -40
Exit: 0
Output:
    ...................................                                      [100%]
    =============================== warnings summary ===============================
    .venv/lib/python3.14/site-packages/_pytest/python.py:124
      <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status/.venv/lib/python3.14/site-packages/_pytest/python.py:124: PytestRemovedIn10Warning: Passing a non-Collection iterable to parametrize is deprecated.
      Test: tests/test_pr_reading.py::test_every_fact_is_listed_and_one_step_named, argvalues type: combinations
      Please convert to a list or tuple.
      See https://docs.pytest.org/en/stable/deprecations.html#parametrize-iterators
        metafunc.parametrize(*marker.args, **marker.kwargs, _param_mark=marker)

    -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
    35 passed, 12 deselected, 1 warning in 0.24s

### Call 31

Command:
    cat > /tmp/p536_4.py <<'EOF'
    from pathlib import Path
    p = Path("tests/test_pr_reading.py"); s = p.read_text(encoding="utf-8")
    def rep(a, b):
        global s
        assert s.count(a) == 1, (s.count(a), a)
        s = s.replace(a, b)
    rep('itertools.combinations(range(len(STEPS)), 2))', 'list(itertools.combinations(range(len(STEPS)), 2)))')
    rep('''import itertools

    import pytest
    ''', '''import itertools
    import json
    import os
    import shutil
    import time
    from datetime import UTC, datetime, timedelta
    from pathlib import Path

    import pytest
    ''')
    s += '''

    # ---------------------------------------------------------------- how often GitHub is asked

    CACHE = "sdlc-pull-requests.json"


    @pytest.fixture
    def proposed(tmp_path, fake, remote, capsys, monkeypatch) -> Path:
        """A repo whose change 001 close has just proposed."""
        root = pr._repo(tmp_path)
        pr._proposed(root, capsys, monkeypatch)
        return root


    def _status(root: Path, capsys, monkeypatch, *args: str) -> str:
        """What `status` prints."""
        monkeypatch.chdir(root)
        monkeypatch.setattr("sys.argv", ["sdlc.py", *(args or ["status"])])
        capsys.readouterr()
        assert sdlc.main() == 0
        return capsys.readouterr().out


    def _line(root: Path, capsys, monkeypatch, ident: str = "001") -> str:
        """The change's line in `status`, what follows its arrow."""
        shown = _status(root, capsys, monkeypatch)
        (line,) = [ln for ln in shown.splitlines() if ln.startswith(f"    {ident}  ")]
        return line.partition("→ ")[2]


    def _views(fake) -> int:
        return len(fake.ran("pr", "view"))


    def _aged(root: Path, seconds: float, name: str = NAME) -> None:
        """Date the cached reading `seconds` before now."""
        path = root / ".git" / CACHE
        data = json.loads(path.read_text(encoding="utf-8"))
        at = datetime.now(UTC) - timedelta(seconds=seconds)
        data["changes"][name]["checked"] = at.isoformat(timespec="seconds")
        path.write_text(json.dumps(data), encoding="utf-8")


    def _entry_seen(root: Path, **seen) -> None:
        """Lay `seen` on what close's record says it last saw."""
        record = pr._record(root)
        record[NAME]["seen"].update(seen)
        (root / ".git" / "sdlc-proposals.json").write_text(json.dumps(record), encoding="utf-8")


    def _held(tmp_path: Path, monkeypatch) -> Path:
        """Have every `gh pr` call hang while the file this gives exists."""
        held = tmp_path / "held"
        held.write_text("", encoding="utf-8")
        monkeypatch.setenv("FAKE_GH_HOLD_PR", str(held))
        return held


    def test_status_asks_once_an_interval(
        proposed, tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R4: a reading serves until it is `PR_EVERY` old, is dated ahead, or close pushed again."""
        every = sdlc.pr_reading.PR_EVERY
        assert every == 300
        was = _views(fake)
        first = _line(proposed, capsys, monkeypatch)
        assert first.startswith("in review: ") and _views(fake) == was + 1
        assert _line(proposed, capsys, monkeypatch) == first and _views(fake) == was + 1
        _entry_seen(proposed, at="2026-01-01T00:00:00+00:00")  # close read it long before
        _aged(proposed, every - 60)
        assert _line(proposed, capsys, monkeypatch) == first and _views(fake) == was + 1
        for n, seconds in enumerate((every + 1, -3600), 2):
            _aged(proposed, seconds)
            assert _line(proposed, capsys, monkeypatch) == first and _views(fake) == was + n
        pr._push_theirs(pr._teammate(tmp_path, remote), "main", {"theirs.txt": "x\\n"}, "Theirs")
        pr._yes(proposed, "001", capsys, monkeypatch)
        was = _views(fake)
        _line(proposed, capsys, monkeypatch)
        _line(proposed, capsys, monkeypatch)
        assert _views(fake) == was + 1, "a new head is read once"


    def _raises(m, tmp_path: Path) -> None:
        def proposal(self, ref, timeout=None):
            raise RuntimeError("no\\n  network")

        m.setattr(sdlc._tracker_module("github").Tracker, "proposal", proposal)


    def _hangs(m, tmp_path: Path) -> None:
        _held(tmp_path, m)
        m.setattr(sdlc.pr_reading, "PR_TIMEOUT", 1)


    def _missing(m, tmp_path: Path) -> None:
        """A PATH that holds git and no `gh`."""
        only = tmp_path / "only-git"
        only.mkdir()
        (only / "git").symlink_to(shutil.which("git"))
        m.setenv("PATH", str(only))


    FAILURES = {
        "fails": (lambda m, tmp_path: m.setenv("FAKE_GH_FAIL_PR", "view"), "boom"),
        "raises": (_raises, "the tracker's proposal() raised RuntimeError: no network"),
        "hangs": (_hangs, "gh pr view timed out after 1s"),
        "missing": (_missing, "gh isn't installed"),
    }


    @pytest.mark.parametrize("how", FAILURES)
    def test_a_failed_reading_is_said_and_kept(
        proposed, tmp_path, fake, capsys, monkeypatch, how
    ) -> None:
        """R5: close's words and why, on one line; asked again only once it is `PR_EVERY` old."""
        fail, why = FAILURES[how]
        fail(monkeypatch, tmp_path)
        url = pr._record(proposed)[NAME]["url"]
        said = f"waiting on review: {WAIT} (GitHub couldn't be read: {why})  {url}"
        assert _line(proposed, capsys, monkeypatch) == said
        was = _views(fake)
        monkeypatch.undo()  # it would be read now, and isn't until the interval is out
        monkeypatch.setenv("FAKE_GH_STATE", str(tmp_path / "gh.json"))
        monkeypatch.setenv("PATH", f"{tmp_path / 'bin'}{os.pathsep}{os.environ['PATH']}")
        assert _line(proposed, capsys, monkeypatch) == said and _views(fake) == was
        _entry_seen(proposed, at="2026-01-01T00:00:00+00:00")
        _aged(proposed, sdlc.pr_reading.PR_EVERY + 1)
        assert _line(proposed, capsys, monkeypatch).startswith("in review: ")


    @pytest.mark.parametrize("text", ["{", "[]", '{"changes": {"001-thing": 3}}', '{"changes": []}'])
    def test_a_cache_that_won_t_parse_is_read_again(proposed, fake, capsys, monkeypatch, text) -> None:
        """R5: as if there were none, once."""
        (proposed / ".git" / CACHE).write_text(text, encoding="utf-8")
        was = _views(fake)
        for _ in range(2):
            assert _line(proposed, capsys, monkeypatch).startswith("in review: ")
        assert _views(fake) == was + 1


    def test_every_read_of_a_run_shares_one_limit(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R6: three proposed changes and a hanging `gh`: the first spends the limit, the others are
        marked, and are read first next time."""
        root = pr._repo(tmp_path)
        for slug in ("thing", "second", "third"):
            pr._proposed(root, capsys, monkeypatch, slug)
        held = _held(tmp_path, monkeypatch)
        limit, margin, was = 2, 15, _views(fake)
        monkeypatch.setattr(sdlc.pr_reading, "PR_TIMEOUT", limit)
        began = time.monotonic()
        shown = _status(root, capsys, monkeypatch)
        assert time.monotonic() - began < limit + margin
        assert _views(fake) == was + 1
        assert shown.count("(GitHub couldn't be read: gh pr view timed out after 2s)") == 1
        assert shown.count("once it has merged (not read yet)") == 2, shown
        held.unlink()
        monkeypatch.setattr(sdlc.pr_reading, "PR_TIMEOUT", 10)
        shown = _status(root, capsys, monkeypatch)
        assert _views(fake) == was + 3 and shown.count("→ in review: ") == 2, shown
        assert shown.count("couldn't be read") == 1


    @pytest.mark.portable
    def test_the_least_recently_read_is_asked_first() -> None:
        """R6: one never read comes first, then the oldest; a fresh one isn't asked at all."""
        now = datetime.now(UTC)

        def at(ago: int) -> dict:
            when = (now - timedelta(seconds=ago)).isoformat(timespec="seconds")
            return {"number": 7, "pushed": "a", "checked": when, "reading": READ}

        held = {"001-a": at(400), "002-b": at(900), "003-c": at(10)}
        asked = dict.fromkeys([*held, "004-d"], ENTRY)
        assert sdlc.pr_reading.due(asked, held) == ["004-d", "002-b", "001-a"]


    def test_the_record_stays_close_s(proposed, fake, capsys, monkeypatch) -> None:
        """R7: `status` writes nothing of close's, close never names the cache, and a reading older
        than close's own is neither shown nor made again."""
        record = proposed / ".git" / "sdlc-proposals.json"
        before = record.read_bytes()
        _line(proposed, capsys, monkeypatch)
        assert record.read_bytes() == before
        closing = (pr.ROOT / "scripts" / "closing.py").read_text(encoding="utf-8")
        assert not [w for w in ("pr_reading", "PR_CACHE", CACHE) if w in closing]
        was = _views(fake)
        _aged(proposed, 60)
        _entry_seen(proposed, at=datetime.now(UTC).isoformat(timespec="seconds"))
        line = _line(proposed, capsys, monkeypatch)
        assert line.startswith(f"waiting on review: {WAIT}  https://"), line
        assert _views(fake) == was
    '''
    p.write_text(s, encoding="utf-8")
    EOF
    python3 /tmp/p536_4.py
    uv run --quiet --group dev pytest -q --tb=line -n 4 tests/test_pr_reading.py 2>&1 | tail -20; sed -n 645,660p tests/test_pull_request.py
Exit: 0
Output:
    FAILED tests/test_pr_reading.py::test_a_cache_that_won_t_parse_is_read_again[{"changes": {"001-thing": 3}}]
    FAILED tests/test_pr_reading.py::test_a_cache_that_won_t_parse_is_read_again[{"changes": []}]
    FAILED tests/test_pr_reading.py::test_the_record_stays_close_s - FileNotFound...
    FAILED tests/test_pr_reading.py::test_every_read_of_a_run_shares_one_limit - ...
    12 failed, 47 passed in 10.86s
        _git(tmp_path, "clone", "-q", str(bare), str(clone))
        return clone


    def _push_theirs(clone: Path, branch: str, files: dict[str, str], subject: str) -> str:
        """A commit of the teammate's on `branch`, pushed; its sha."""
        _git(clone, "fetch", "-q", "origin")
        _git(clone, "checkout", "-q", "-B", "work", f"origin/{branch}")
        for name, text in files.items():
            (clone / name).parent.mkdir(parents=True, exist_ok=True)
            (clone / name).write_text(text, encoding="utf-8")
        _git(clone, "add", "-A")
        _git(clone, "commit", "-q", "-m", subject)
        _git(clone, "push", "-q", "origin", f"work:{branch}")
        return _git(clone, "rev-parse", "work")

### Call 32

Command:
    cat > scripts/pr_reading.py <<'EOF'
    """pr_reading — what GitHub says of each proposed change's pull request now, for `status` and the
    board.

    Read through the tracker's optional `proposal()`, never by core calling a service, and only where
    `[git] land` is `"pr"` (`reader()`). A proposed change is a shipped one here whose entry in close's
    record, `sdlc.PROPOSALS`, names its pull request. That record stays close's: nothing here writes
    it, and `closing.py` never reads a reading made here, only its own.

    Each reading is kept in `sdlc-pull-requests.json` in the git common dir (`PR_CACHE`), state like the
    CI cache, never in a tree: per change, the pull request's `number`, the `pushed` head the record
    knows, when it was `checked`, and the `reading`. It serves for `PR_EVERY` seconds of the same
    number and head, so a new push is read at once and nothing else is asked for sooner (`newest()`,
    `due()`). A reading that failed is kept as one, `unknown` with a one-line why, so a tracker that
    raises, hangs or can't run here is asked no more often than one that answers. One dated ahead of
    now is no reading at all: kept, it would always look the newest. All the reads of one `refresh()`
    share `PR_TIMEOUT` seconds, the least recently read first; what it didn't reach stays due, `UNREAD`.
    One older than close's own last reading isn't shown (`shown()`).

    `status` reads, writes the cache and shows (`for_status()`). The board writes nothing: it holds its
    own readings in memory, takes the newer of the two, and refreshes in a thread of its own
    (`board.pull_readings()`), so with both in use GitHub is asked at most twice an interval, once by
    each. Two `status` runs at once can lose one reading, which costs one more call.

    `sdlc.py` loads this file by path, as it loads `ci_reading.py`, and binds `sdlc` here to a live view
    of its own names right after: every name this code shares with the rest of the script (`tracker`,
    `proposals`, `git_common_dir`, `_replace_json`, `_checked_now`) is read as `sdlc.<name>` when it
    runs, so a test's stand-in on the loaded `sdlc` module reaches it. `sdlc` is unbound while this file
    loads, so nothing evaluated at load may read it. The words said of a reading are `sdlc.py`'s
    (`proposal_said()`, `proposal_facts()`).

    The line between here and `sdlc.py` is a rule `tests/test_modules.py` holds: a function lives here
    when it is one of this job's named entries, or when only code here calls it; anything `sdlc.py`
    (or another module bound to it) also calls stays there.
    """

    from __future__ import annotations

    import json
    import time
    from collections.abc import Iterable
    from contextlib import suppress
    from datetime import UTC, datetime
    from pathlib import Path

    sdlc = None  # sdlc.py's own names, bound by sdlc.py right after it loads this file


    PR_CACHE = "sdlc-pull-requests.json"
    PR_EVERY = 300  # seconds a reading serves
    PR_TIMEOUT = 10  # seconds all the reads of one refresh share
    PR_STATES = ("open", "merged", "closed", "unknown")
    WHY_MAX = 160  # characters of the tracker's own words a line carries
    UNREAD = {"state": "unread"}


    def reader(home: Path, cfg: dict):
        """The tracker whose `proposal()` reads a pull request, or None where nothing is read: the base
        branch lands locally, or there is no tracker, or it has none."""
        if cfg["git"]["land"] != "pr":
            return None
        found = sdlc.tracker(home, cfg)
        return found if hasattr(found, "proposal") else None


    def asked(home: Path, names: Iterable[str]) -> dict[str, dict]:
        """The record's entry of each shipped change in `names` whose pull request has a number."""
        entries = sdlc.proposals(home)
        return {n: entries[n] for n in names if (entries.get(n) or {}).get("number") is not None}


    def load(home: Path) -> dict[str, dict]:
        """The cached readings by change; {} with none, or a file that won't read."""
        where = sdlc.git_common_dir(home)
        try:
            data = json.loads((where / PR_CACHE).read_text(encoding="utf-8")) if where else {}
            found = data["changes"]
            return {k: v for k, v in found.items() if isinstance(v, dict)}
        except (OSError, ValueError, TypeError, KeyError, AttributeError):
            return {}


    def _at(stamp: object) -> float | None:
        """A stamp as a POSIX time, or None for one that is none."""
        try:
            return datetime.fromisoformat(stamp).timestamp()
        except (TypeError, ValueError):
            return None


    def newest(entries: dict[str, dict], *held: dict[str, dict]) -> dict[str, dict]:
        """For each change in `entries`, the newest of the `held` readings of its number and pushed
        head, one dated ahead of now or misshapen left out; no key for a change with none."""
        now, out = datetime.now(UTC).timestamp(), {}
        for name, entry in entries.items():
            found = [
                h
                for one in held
                if (h := one.get(name))
                and (h.get("number"), h.get("pushed")) == (entry["number"], entry.get("pushed"))
                and isinstance(h.get("reading"), dict)
                and (at := _at(h.get("checked"))) is not None
                and at <= now
            ]
            if found:
                out[name] = max(found, key=lambda h: _at(h["checked"]))
        return out


    def due(entries: dict[str, dict], held: dict[str, dict]) -> list[str]:
        """The changes to ask about, the least recently read first: each with no usable reading in
        `held`, or one `PR_EVERY` seconds old."""
        usable = newest(entries, held)
        now = datetime.now(UTC).timestamp()
        at = {name: _at(usable[name]["checked"]) if name in usable else 0 for name in entries}
        return sorted((n for n in entries if now - at[n] >= PR_EVERY), key=at.get)


    def _unknown(why: object) -> dict:
        """A reading that couldn't be made, with why on one cut line."""
        said = " ".join(str(why or "no reason given").split())
        return {"state": "unknown", "why": said if len(said) <= WHY_MAX else said[:WHY_MAX] + "…"}


    def _ask(found, number: int, timeout: float) -> dict:
        """The tracker's reading of one pull request, whatever happens in it."""
        try:
            reading = found.proposal(number, timeout=timeout)
        except Exception as e:  # a tracker's bug is an unknown reading, never a crash in status
            return _unknown(f"the tracker's proposal() raised {type(e).__name__}: {e}")
        if not isinstance(reading, dict) or reading.get("state") not in PR_STATES:
            return _unknown("the tracker's proposal() gave no reading")
        return _unknown(reading.get("why")) if reading["state"] == "unknown" else reading


    def refresh(found, entries: dict[str, dict], held: dict[str, dict]) -> dict[str, dict]:
        """`held` with what is due read again through the tracker `found`, within `PR_TIMEOUT` seconds
        in all. None is started with under a tenth of that left, which would only time out and be kept
        as a failure. Reads the network; writes nothing."""
        out, waiting = newest(entries, held), due(entries, held)
        if not waiting:
            return out
        ends = time.monotonic() + PR_TIMEOUT
        try:
            away = found.unavailable()
        except Exception as e:
            away = f"the tracker's unavailable() raised {type(e).__name__}: {e}"
        for name in waiting:
            left = ends - time.monotonic()
            if left < PR_TIMEOUT / 10:
                break
            entry = entries[name]
            reading = _unknown(away) if away else _ask(found, entry["number"], left)
            out[name] = {"number": entry["number"], "pushed": entry.get("pushed"),
                         "checked": sdlc._checked_now(), "reading": reading}  # fmt: skip
        return out


    def shown(entry: dict, held: dict | None) -> dict | None:
        """The reading to say of a change, given its `entry` in close's record and what is `held` of
        it: `UNREAD` with none, and None, close's own words, when close read it since."""
        if held is None:
            return UNREAD
        closes = _at((entry.get("seen") or {}).get("at"))
        return None if closes is not None and _at(held["checked"]) < closes else held["reading"]


    def for_status(home: Path, cfg: dict, names: Iterable[str]) -> dict[str, dict | None]:
        """What `status` says of each change in `names` that is proposed: read again where it is due,
        kept in `PR_CACHE`, and `UNREAD` where the time ran out before it. {} where nothing is read."""
        found = reader(home, cfg)
        entries = asked(home, names) if found else {}
        if not entries:
            return {}
        was = load(home)
        held = refresh(found, entries, was)
        if held != was:
            with suppress(OSError):
                where = sdlc.git_common_dir(home)
                sdlc._replace_json(where, where / PR_CACHE, {"changes": held})
        left = due(entries, held)
        return {n: shown(e, None if n in left else held.get(n)) for n, e in entries.items()}
    EOF
    cat > /tmp/p536_5.py <<'EOF'
    from pathlib import Path
    def edit(path, *pairs):
        p = Path(path); s = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert s.count(a) == 1, (s.count(a), a)
            s = s.replace(a, b)
        p.write_text(s, encoding="utf-8")
    edit("scripts/sdlc.py",
    ('''ci_reading = _load_ci_reading()
    ''', '''ci_reading = _load_ci_reading()


    def _load_pr_reading():
        """`scripts/pr_reading.py`, what GitHub says of a proposed change now, bound like closing."""
        spec = importlib.util.spec_from_file_location(
            "sdlc_pr_reading", PLUGIN_DIR / "scripts" / "pr_reading.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.sdlc = _Names(globals())
        return mod


    pr_reading = _load_pr_reading()
    '''),
    ('''    proposed = proposals(home)
        for rec in a["ready"]:
            # One waiting on its pull request (527), from close's record: nothing asks GitHub here.
            entry = proposed.get(rec["branch"]) if rec["kind"] == "shipped" else None
            rec["proposal"] = proposal_said(rec["branch"], entry, rec.get("behind"))
    ''', '''    proposed = proposals(home)
        # What GitHub says of each now (536), asked at most once in `pr_reading.PR_EVERY`.
        shipped = [rec["branch"] for rec in a["ready"] if rec["kind"] == "shipped"]
        said_now = pr_reading.for_status(home, cfg, shipped)
        for rec in a["ready"]:
            # One waiting on its pull request (527), from close's record and that reading.
            name = rec["branch"]
            entry = proposed.get(name) if rec["kind"] == "shipped" else None
            rec["proposal"] = proposal_said(name, entry, rec.get("behind"), said_now.get(name))
    '''),
    ('''# `preflight` keep the base's CI reading in `CI_CACHE`. One''', '''# `preflight` keep the base's CI reading in `CI_CACHE`, and `status` each proposed change's in
    # `pr_reading.PR_CACHE`. One'''),
    )
    edit("tests/test_pr_reading.py",
    ('''    fail(monkeypatch, tmp_path)
        url''', '''    url'''),
    ('''    assert _line(proposed, capsys, monkeypatch) == said
        was = _views(fake)
        monkeypatch.undo()  # it would be read now, and isn't until the interval is out
        monkeypatch.setenv("FAKE_GH_STATE", str(tmp_path / "gh.json"))
        monkeypatch.setenv("PATH", f"{tmp_path / 'bin'}{os.pathsep}{os.environ['PATH']}")
    ''', '''    with monkeypatch.context() as m:
            fail(m, tmp_path)
            assert _line(proposed, capsys, monkeypatch) == said
        was = _views(fake)  # it would be read now, and isn't until the interval is out
    '''),
    ('import os\n', ''),
    )
    EOF
    python3 /tmp/p536_5.py
    uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_pr_reading.py 2>&1 | tail -40
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...........................................................              [100%]
    59 passed in 15.36s

### Call 33

Command:
    cat > /tmp/p536_6.py <<'EOF'
    from pathlib import Path
    p = Path("tests/test_pr_reading.py"); s = p.read_text(encoding="utf-8")
    def rep(a, b):
        global s
        assert s.count(a) == 1, (s.count(a), a)
        s = s.replace(a, b)
    rep('''import shutil
    import time
    ''', '''import shutil
    import threading
    import time
    ''')
    rep('''    _aged(proposed, sdlc.pr_reading.PR_EVERY + 1)
        assert _line(proposed, capsys, monkeypatch).startswith("in review: ")
    ''', '''    _aged(proposed, sdlc.pr_reading.PR_EVERY + 1)
        assert _line(proposed, capsys, monkeypatch).startswith("in review: ")
        # And the board, with nothing cached: the same words, a 200 each time, and one ask.
        (proposed / ".git" / CACHE).unlink()
        was = _views(fake)
        with monkeypatch.context() as m:
            fail(m, tmp_path)
            asks = _asks(m)
            card = _card(proposed)
            assert f"{card['proposal']['said']}  {url}" == said
            for _ in range(3):
                assert board.route(proposed, "/state.json")[0] == 200
                _settled()
        assert len(asks) == (0 if how == "missing" else 1) and _views(fake) <= was + 1
    ''')
    rep('''def test_status_asks_once_an_interval(''', '''def _settled() -> None:
        """Wait for the board's own reading, begun by a poll, to end."""
        ends = time.monotonic() + 60
        while board._PULLS_READING:
            assert time.monotonic() < ends, "the board's reading never ended"
            time.sleep(0.01)


    def _poll(root: Path) -> dict:
        """Change 001's card, as one poll of the board gives it."""
        code, body, _ = board.route(root, "/state.json")
        assert code == 200
        (card,) = [c for c in json.loads(body)["changes"] if c["id"] == "001"]
        return card


    def _card(root: Path) -> dict:
        """The card once the reading a poll began is in."""
        _poll(root)
        _settled()
        return _poll(root)


    def _asks(m) -> list[int]:
        """Each pull request the tracker is asked for from here on."""
        seen, github = [], sdlc._tracker_module("github").Tracker
        proposal = github.proposal

        def asked(self, ref, timeout=None):
            seen.append(ref)
            return proposal(self, ref, timeout)

        m.setattr(github, "proposal", asked)
        return seen


    # R1's table: what the fake says of the pull request, and the line for change 001.
    BY_HAND = "Rebase and merge on GitHub, then /sdlc:close 001"
    MENDED = "then /sdlc:ship 001 and /sdlc:close 001"
    ROWS = [
        ({}, f"in review: {WAIT}"),
        ({"latestReviews": [APPROVED] * 2, "statusCheckRollup": PASSED},
         f"approved by 2, checks passing: {WAIT}"),
        ({"latestReviews": [APPROVED], "reviewDecision": "REVIEW_REQUIRED"},
         f"in review, approved by 1 so far: {WAIT}"),
        ({"statusCheckRollup": RUNNING}, f"in review, checks running: {WAIT}"),
        ({"latestReviews": [REFUSED]}, f"changes requested: make them, {MENDED}"),
        ({"statusCheckRollup": FAILED}, f"in review, checks failing: fix them, {MENDED}"),
        ({"mergeable": "CONFLICTING"},
         "in review, conflicts with its base: /sdlc:ship 001, then /sdlc:close 001"),
        ({"mergeStateStatus": "BEHIND"},
         "in review, behind its base: /sdlc:close 001 brings it up to date"),
        ({"autoMergeRequest": None, "latestReviews": [APPROVED], "statusCheckRollup": PASSED},
         f"approved by 1, checks passing, auto-merge is off: {BY_HAND}"),
        ({"state": "MERGED"}, "merged: /sdlc:close 001 finishes it"),
        ({"state": "CLOSED"},
         "pull request closed: /sdlc:drop 001 ends it, or reopen it, then /sdlc:close 001"),
    ]  # fmt: skip


    @pytest.mark.parametrize("more, said", ROWS, ids=[said.partition(":")[0] for _, said in ROWS])
    def test_both_places_say_what_github_says(
        proposed, fake, capsys, monkeypatch, more, said
    ) -> None:
        """R1: the same words and the link in `status` and on the card, from the cache and from the
        board's own reading. R11: the card's column and needs are those with no reading at all."""
        one = fake()["prs"][0]
        fake.pr(one["number"], **more)
        with monkeypatch.context() as m:
            m.setattr(board, "pull_readings", lambda *_: {})
            bare = _poll(proposed)
        assert _line(proposed, capsys, monkeypatch) == f"{said}  {one['url']}"
        was = _views(fake)
        cached = _poll(proposed)
        assert _views(fake) == was, "the board took status's reading"
        (proposed / ".git" / CACHE).unlink()
        board._PULLS.clear()
        for card in (cached, _card(proposed)):
            assert card["proposal"] == {"said": said, "url": one["url"]} and card["next"] == said
            assert card["column"] == bare["column"] == "landing" and card["needs"] == bare["needs"]
        assert _views(fake) == was + 1


    def test_status_asks_once_an_interval(''')
    s += '''

    # ---------------------------------------------------------------- the board


    def test_a_poll_never_waits_for_github(proposed, tmp_path, fake, monkeypatch) -> None:
        """R8: with a hanging `gh` each poll answers with close's words, and a later one shows the
        reading once it is in."""
        held = _held(tmp_path, monkeypatch)
        for _ in range(3):
            card = _poll(proposed)
            assert held.exists() and board._PULLS_READING, "answered while the call hangs"
            assert card["proposal"]["said"] == f"waiting on review: {WAIT} (not read yet)"
        held.unlink()
        _settled()
        assert _poll(proposed)["proposal"]["said"] == f"in review: {WAIT}"


    def test_twenty_polls_ask_once(proposed, fake, capsys, monkeypatch) -> None:
        """R9: ten at once and ten after make one call; and one `status` made since serves the board."""
        was = _views(fake)
        said: list[str] = []
        polls = [
            threading.Thread(target=lambda: said.append(_poll(proposed)["proposal"]["said"]))
            for _ in range(10)
        ]
        for poll in polls:
            poll.start()
        for poll in polls:
            poll.join()
        _settled()
        said += [_poll(proposed)["proposal"]["said"] for _ in range(10)]
        _settled()
        assert len(said) == 20 and said[-1] == f"in review: {WAIT}"
        assert _views(fake) == was + 1
        # Its own reading is out of date, and `status` has made a newer one: that one, and no call.
        (mine,) = board._PULLS.values()
        old = datetime.now(UTC) - timedelta(seconds=sdlc.pr_reading.PR_EVERY + 1)
        mine[NAME]["checked"] = old.isoformat(timespec="seconds")
        fake.pr(fake()["prs"][0]["number"], statusCheckRollup=PASSED)
        _line(proposed, capsys, monkeypatch)
        was = _views(fake)
        assert _card(proposed)["proposal"]["said"] == f"in review, checks passing: {WAIT}"
        assert _views(fake) == was


    def test_a_reading_dated_ahead_never_has_the_board_ask_each_time(proposed, fake) -> None:
        """R4, R9: a cache written by a clock ahead of this one isn't taken for the newest."""
        entry = pr._record(proposed)[NAME]
        ahead = (datetime.now(UTC) + timedelta(hours=1)).isoformat(timespec="seconds")
        kept = {"number": entry["number"], "pushed": entry["pushed"], "checked": ahead,
                "reading": {**READ, "state": "merged"}}  # fmt: skip
        (proposed / ".git" / CACHE).write_text(json.dumps({"changes": {NAME: kept}}), encoding="utf-8")
        was = _views(fake)
        for _ in range(3):
            assert _card(proposed)["proposal"]["said"] == f"in review: {WAIT}"
        assert _views(fake) == was + 1


    def test_the_board_s_reading_writes_nothing(proposed, fake) -> None:
        """R7, R10: after a refresh of its own, the git common dir, the checkouts and the reports are
        as they were, close's record among them."""
        common = proposed / ".git"

        def held() -> tuple:
            files = {p.relative_to(proposed).as_posix() for p in proposed.rglob("*")}
            kept = {p.name: p.read_bytes() for p in common.iterdir()
                    if p.is_file() and p.name != "index"}  # fmt: skip
            trees = [proposed, proposed / ".claude" / "worktrees" / NAME]
            return files, kept, [pr._git(t, "status", "--porcelain", "--ignored") for t in trees]

        before, was = held(), _views(fake)
        assert "sdlc-proposals.json" in before[1] and not (proposed / ".sdlc" / "reports").exists()
        assert _card(proposed)["proposal"]["said"] == f"in review: {WAIT}"
        assert _views(fake) == was + 1 and held() == before


    # ---------------------------------------------------------------- where nothing is read

    NO_READING = {
        "land unset": (pr.GITHUB, "status"),
        "land local": (pr.GITHUB + '[git]\\nland = "local"\\n', "status"),
        "no tracker": ('[archive]\\ntarget = "none"\\n[git]\\nland = "pr"\\n', "status"),
        "the command tracker": ('[archive]\\ntarget = "command"\\n[git]\\nland = "pr"\\n', "status"),
        "vet": (pr.PR, "vet"),
        "status --json": (pr.PR, "status", "--json"),
    }


    @pytest.mark.parametrize("case", NO_READING)
    def test_nothing_is_read_where_it_isn_t_on(proposed, fake, capsys, monkeypatch, case) -> None:
        """R19: no pull request read, no cache written, and the output what it is with the reading
        taken out, close's own words with no word of GitHub."""
        config, *args = NO_READING[case]
        (proposed / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
        was = len(fake.ran("pr"))
        shown = _status(proposed, capsys, monkeypatch, *args)
        with monkeypatch.context() as m:
            m.setattr(sdlc.pr_reading, "for_status", lambda *_: {})
            assert _status(proposed, capsys, monkeypatch, *args) == shown
        if args == ["status"]:
            assert f"→ waiting on review: {WAIT}  https://" in shown, shown
            assert _card(proposed)["proposal"]["said"] == f"waiting on review: {WAIT}"
        assert len(fake.ran("pr")) == was and not (proposed / ".git" / CACHE).exists()
    '''
    p.write_text(s, encoding="utf-8")
    EOF
    python3 /tmp/p536_6.py
    uv run --quiet --group dev pytest -q --tb=line -n 4 tests/test_pr_reading.py 2>&1 | grep -v "^\[gw\|^/" | tail -40
Exit: 0
Output:
    FAILED tests/test_pr_reading.py::test_both_places_say_what_github_says[changes requested]
    FAILED tests/test_pr_reading.py::test_both_places_say_what_github_says[in review, approved by 1 so far]
    FAILED tests/test_pr_reading.py::test_both_places_say_what_github_says[approved by 1, checks passing, auto-merge is off]
    FAILED tests/test_pr_reading.py::test_both_places_say_what_github_says[in review, checks failing]
    FAILED tests/test_pr_reading.py::test_both_places_say_what_github_says[merged]
    FAILED tests/test_pr_reading.py::test_both_places_say_what_github_says[in review, conflicts with its base]
    FAILED tests/test_pr_reading.py::test_both_places_say_what_github_says[pull request closed]
    FAILED tests/test_pr_reading.py::test_a_failed_reading_is_said_and_kept[fails]
    FAILED tests/test_pr_reading.py::test_a_failed_reading_is_said_and_kept[missing]
    FAILED tests/test_pr_reading.py::test_a_failed_reading_is_said_and_kept[hangs]
    FAILED tests/test_pr_reading.py::test_a_failed_reading_is_said_and_kept[raises]
    FAILED tests/test_pr_reading.py::test_the_board_s_reading_writes_nothing - At...
    FAILED tests/test_pr_reading.py::test_a_poll_never_waits_for_github - Attribu...
    FAILED tests/test_pr_reading.py::test_a_reading_dated_ahead_never_has_the_board_ask_each_time
    FAILED tests/test_pr_reading.py::test_nothing_is_read_where_it_isn_t_on[land unset]
    FAILED tests/test_pr_reading.py::test_nothing_is_read_where_it_isn_t_on[land local]
    FAILED tests/test_pr_reading.py::test_nothing_is_read_where_it_isn_t_on[the command tracker]
    FAILED tests/test_pr_reading.py::test_nothing_is_read_where_it_isn_t_on[no tracker]
    FAILED tests/test_pr_reading.py::test_twenty_polls_ask_once - AttributeError:...
    23 failed, 57 passed in 21.47s

### Call 34

Command:
    cat > /tmp/p536_7.py <<'EOF'
    from pathlib import Path
    def edit(path, *pairs):
        p = Path(path); s = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert s.count(a) == 1, (s.count(a), a)
            s = s.replace(a, b)
        p.write_text(s, encoding="utf-8")
    edit("tests/test_pr_reading.py",
    ('''    only.mkdir()
        (only / "git").symlink_to(shutil.which("git"))
    ''', '''    if not only.exists():
            only.mkdir()
            (only / "git").symlink_to(shutil.which("git"))
    '''))
    edit("scripts/board.py",
    ('''_HISTORY_LOCK = threading.Lock()
    ''', '''_HISTORY_LOCK = threading.Lock()

    # What GitHub said of each proposed change (536), by main checkout, as `pr_reading.newest()` gives
    # it: this process's own, never written. And the main checkouts whose reading is under way.
    _PULLS: dict[str, dict] = {}
    _PULLS_READING: set[str] = set()
    _PULLS_LOCK = threading.Lock()
    '''),
    ('''    stall = sdlc._stall_reading(home)
        changes = [
            _entry(root, home, f, trunk, issues, now, history, rebasing=f.name in rebasing,
                   stall=stall)
            for f in _on_board(root, rebasing)
        ]  # fmt: skip
    ''', '''    stall = sdlc._stall_reading(home)
        folders = _on_board(root, rebasing)
        pulls = pull_readings(home, cfg, [f.name for f in folders if sdlc._stage(f) == "shipped"])
        changes = [
            _entry(root, home, f, trunk, issues, now, history, rebasing=f.name in rebasing,
                   stall=stall, pull=pulls.get(f.name))
            for f in folders
        ]  # fmt: skip
    '''),
    ('''def _open_names(changes''', '''def pull_readings(home: Path, cfg: dict, names: list[str]) -> dict[str, dict | None]:
        """What GitHub says of each proposed change in `names` (536), from what is held now: the newer
        of `status`'s cache and this board's own memory. It never waits: where one is due it starts one
        background reading, none while another runs, for a later poll to show. {} where nothing is
        read."""
        reading = sdlc.pr_reading
        found = reading.reader(home, cfg)
        entries = reading.asked(home, names) if found else {}
        if not entries:
            return {}
        key = str(home)
        with _PULLS_LOCK:
            held = _PULLS[key] = reading.newest(entries, reading.load(home), _PULLS.get(key, {}))
            if key not in _PULLS_READING and reading.due(entries, held):
                _PULLS_READING.add(key)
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
                _PULLS[key] = {**_PULLS.get(key, {}), **got}
                _PULLS_READING.discard(key)


    def _open_names(changes'''),
    ('''    stall=None,
    ) -> dict:
        """One change's card. A file that can't be read is a `problems` line, never a crash. `stall`
        is the state read's `sdlc._stall_reading()`, one of its own when none is given."""
    ''', '''    stall=None,
        pull: dict | None = None,
    ) -> dict:
        """One change's card. A file that can't be read is a `problems` line, never a crash. `stall`
        is the state read's `sdlc._stall_reading()`, one of its own when none is given; `pull` what
        GitHub says of its pull request, `pull_readings()`'s."""
    '''),
    ('''    # What it waits on through a pull request (527), as `status` says it, from close's record.
    ''', '''    # What it waits on through a pull request (527), as `status` says it, from close's record and
        # what GitHub says now (536): words alone, so no reading moves a card.
    '''),
    ('''        lambda: sdlc.proposal_said(name, sdlc.proposals(home).get(name), entry["behind"])
    ''', '''        lambda: sdlc.proposal_said(name, sdlc.proposals(home).get(name), entry["behind"], pull)
    '''),
    ('''read from the remote's URL: nothing records an issue's link, and the board makes no call."""''',
     '''read from the remote's URL: nothing records an issue's link, and no call is made for one."""'''),
    ('''`deploys` is each landed change's''', '''A proposed change's card says what GitHub says of its pull request now (`pull_readings()`, 536):
    the newer of `status`'s cache, read and never written, and this process's own memory, which one
    background thread refreshes at most once in `pr_reading.PR_EVERY`, through the tracker, so no poll
    waits for the network. It is the one call the board makes, and a reload of this file starts that
    memory again.
    `deploys` is each landed change's'''),
    )
    EOF
    python3 /tmp/p536_7.py
    uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_pr_reading.py 2>&1 | tail -60
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......................................................................F. [ 90%]
    ........                                                                 [100%]
    =================================== FAILURES ===================================
    __________________________ test_twenty_polls_ask_once __________________________
    [gw1] darwin -- Python 3.14.11 <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status/.venv/bin/python
    <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status/tests/test_pr_reading.py:529: in test_twenty_polls_ask_once
        (mine,) = board._PULLS.values()
        ^^^^^^^
    E   ValueError: too many values to unpack (expected 1)
    =========================== short test summary info ============================
    FAILED tests/test_pr_reading.py::test_twenty_polls_ask_once - ValueError: too...
    1 failed, 79 passed in 23.87s

### Call 35

Command:
    cat > /tmp/p536_8.py <<'EOF'
    from pathlib import Path
    import re
    def edit(path, *pairs):
        p = Path(path); s = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert s.count(a) == 1, (path, s.count(a), a)
            s = s.replace(a, b)
        p.write_text(s, encoding="utf-8")
    edit("tests/test_pr_reading.py",
    ('    (mine,) = board._PULLS.values()\n', '    mine = board._PULLS[str(sdlc.main_root(proposed))]\n'))
    for path, line in (("tests/test_sdlc.py", '    REPO / "scripts" / "ci_reading.py",\n'),
                       ("tests/test_windows.py", '    REPO / "scripts" / "ci_reading.py",\n'),
                       ("tests/test_work_folder.py", '    ROOT / "scripts" / "ci_reading.py",\n')):
        edit(path, (line, line + line.replace("ci_reading", "pr_reading")))
    edit("tests/test_sdlc.py", ('for name in ("updates.py", "ci_reading.py", "upstream.py"):',
         'for name in ("updates.py", "ci_reading.py", "pr_reading.py", "upstream.py"):'))
    edit("tests/test_windows.py", ('modules = ("updates.py", "ci_reading.py", "upstream.py")',
         'modules = ("updates.py", "ci_reading.py", "pr_reading.py", "upstream.py")'))
    edit("tests/test_modules.py",
    ('CI_READING_PY = ROOT / "scripts" / "ci_reading.py"\n', 'CI_READING_PY = ROOT / "scripts" / "ci_reading.py"\nPR_READING_PY = ROOT / "scripts" / "pr_reading.py"\n'),
    ('''# 312 R3: upstream bugs;''', '''# 536: what GitHub says of a proposed change's pull request.
    PR_READING_NAMES = {
        "reader", "asked", "load", "newest", "due", "refresh", "shown", "for_status", "_at", "_ask",
        "_unknown", "PR_CACHE", "PR_EVERY", "PR_TIMEOUT", "PR_STATES", "WHY_MAX", "UNREAD",
    }  # fmt: skip

    # 312 R3: upstream bugs;'''),
    ('    "ci_reading": CI_READING_PY,\n', '    "ci_reading": CI_READING_PY,\n    "pr_reading": PR_READING_PY,\n'),
    ('''        _beside("ci_reading"),
            id="ci_reading",
        ),
    ''', '''        _beside("ci_reading"),
            id="ci_reading",
        ),
        pytest.param(
            SDLC_PY,
            PR_READING_PY,
            "pr_reading",
            "sdlc",
            PR_READING_NAMES,
            _beside("pr_reading"),
            id="pr_reading",
        ),
    '''),
    ('''        pytest.param(SDLC_PY, CI_READING_PY, CI_READING_NAMES, id="ci_reading"),
    ''', '''        pytest.param(SDLC_PY, CI_READING_PY, CI_READING_NAMES, id="ci_reading"),
            pytest.param(SDLC_PY, PR_READING_PY, PR_READING_NAMES, id="pr_reading"),
    '''),
    ('''def test_the_upstream_docstring_holds_the_rules''', '''def test_the_pr_reading_docstring_holds_the_rules() -> None:
        """536: `pr_reading.py`'s docstring is the pull request reading's contract."""
        doc = _module_doc(PR_READING_PY)
        rules = ("sdlc-pull-requests.json", "proposal()", "unknown", "PR_EVERY", "PR_TIMEOUT",
                 "never reads a reading made here", "The board writes nothing")  # fmt: skip
        missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
        assert not missing, f"pr_reading.py's docstring lacks {missing}"


    def test_the_upstream_docstring_holds_the_rules'''),
    ('''    for modvar, path in (("updates", UPDATES_PY), ("ci_reading", CI_READING_PY),
                             ("upstream", UPSTREAM_PY)):  # fmt: skip
    ''', '''    for modvar, path in (("updates", UPDATES_PY), ("ci_reading", CI_READING_PY),
                             ("pr_reading", PR_READING_PY), ("upstream", UPSTREAM_PY)):  # fmt: skip
    '''),
    ('''    assert sdlc.ci_reading.sdlc.__dict__ is vars(sdlc)
    ''', '''    assert sdlc.ci_reading.sdlc.__dict__ is vars(sdlc)
        assert sdlc.pr_reading.sdlc.__dict__ is vars(sdlc)
    '''),
    ('''        pytest.param(CI_READING_PY, "sdlc", id="ci_reading"),
    ''', '''        pytest.param(CI_READING_PY, "sdlc", id="ci_reading"),
            pytest.param(PR_READING_PY, "sdlc", id="pr_reading"),
    '''),
    ('for name in ("SHIP_MARKER", "UPDATE_CACHE", "CI_CACHE"):', 'for name in ("SHIP_MARKER", "UPDATE_CACHE", "CI_CACHE", "PR_CACHE"):'),
    ('assert "SHIP_MARKER" in updates and "three writes made with no WAIT" in updates', 'assert "SHIP_MARKER" in updates and "four writes made with no WAIT" in updates\n    assert "PR_CACHE" in updates'),
    )
    edit("tests/test_pull_request.py",
    ('''    """R26: under Landing, from the record alone, no call to the tracker for it: waiting, then each
        reading close left behind with its own next step."""
    ''', '''    """R26: under Landing, while GitHub can't be read (536): waiting, then each reading close left
        behind with its own next step."""
    '''),
    ('''    calls = len(fake.ran("pr"))
        record = root''', '''    monkeypatch.setenv("FAKE_GH_FAIL_PR", "view")
        record = root'''),
    ('''        assert card["next"] == card["proposal"]["said"]
        assert len(fake.ran("pr")) == calls
    ''', '''        assert card["next"] == card["proposal"]["said"]
    '''))
    EOF
    python3 /tmp/p536_8.py
    uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_pr_reading.py tests/test_pull_request.py tests/test_proposal_lifecycle.py tests/test_modules.py tests/test_windows.py tests/test_work_folder.py tests/test_base_ci.py 2>&1 | tail -50
Exit: 0
Output:
    E   AssertionError: pr_reading.asked reads the state: list it
    E   assert not ['pr_reading.asked reads the state: list it']
    ____________________ test_the_docs_point_to_the_new_modules ____________________
    [gw0] darwin -- Python 3.14.11 <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status/.venv/bin/python
    tests/test_modules.py:629: in test_the_docs_point_to_the_new_modules
        assert path.name in para, f"*Modules loaded by path* doesn't name {path.name}"
    E   AssertionError: *Modules loaded by path* doesn't name pr_reading.py
    E   assert 'pr_reading.py' in "**Modules loaded by path.** `retro.py`, `board.py`, `closing.py`, `updates.py`, `ci_reading.py`,\n`upstream.py`, `met...ing's or the train's, or only code there calls it\n(`tests/test_modules.py`). Each module
    E    +  where 'pr_reading.py' = PosixPath('<path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status/scripts/pr_reading.py').name
    ____________________ test_agents_md_names_every_state_write ____________________
    [gw0] darwin -- Python 3.14.11 <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status/.venv/bin/python
    tests/test_modules.py:2763: in test_agents_md_names_every_state_write
        assert name in agents, name
    E   AssertionError: PR_CACHE
    E   assert 'PR_CACHE' in '# AGENTS.md\n\nThis file provides guidance to coding agents, Claude Code included, when working with code in this\nre...  matching `LICENSE`.\n\nTests load `scripts/sdlc.py` by path with `importlib`, since it is no
    =========================== short test summary info ============================
    FAILED tests/test_proposal_lifecycle.py::test_no_reader_of_the_state_is_left_out
    FAILED tests/test_modules.py::test_the_docs_point_to_the_new_modules - Assert...
    FAILED tests/test_modules.py::test_agents_md_names_every_state_write - Assert...
    3 failed, 871 passed, 1 skipped in 113.60s (0:01:53)

### Call 36

Command:
    grep -rn "AGENTS.md" tests/*.py | grep -i "line\|cap\|long" | head; grep -n "lines" tests/test_defaults.py tests/test_feature_map.py | grep -i "agents\|block" | head; awk 'BEGIN{n=0} /^$/{if(n>24)print start": "n; n=0; next} {if(n==0)start=NR; n++}' AGENTS.md; grep -n "Landing through a pull request:" -A24 AGENTS.md; grep -n "deploy_running\|proposed change" docs/FEATURES.md | cut -c1-900; sed -n 1118,1128p docs/REFERENCE.md; grep -n "at most once\|sdlc-ci" docs/REFERENCE.md | cut -c1-200; sed -n 230,240p skills/close/SKILL.md; grep -n "merge" skills/close/pull-request.md | sed -n 1,40p | cut -c1-200; grep -n "learn\|find out\|finds out" skills/close/*.md skills/status/*.md docs/PROCESS.md
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 303s, so the command didn't run

### Call 37

Command:
    grep -rn "AGENTS.md" tests/*.py | grep -i "line\|cap\|long" | head; awk 'BEGIN{n=0} /^$/{if(n>24)print start": "n; n=0; next} {if(n==0)start=NR; n++}' AGENTS.md; grep -n "Landing through a pull request:" -A24 AGENTS.md
Exit: 0
Output:
    192-or approves one. While it waits, the `Close` commit is only on the remote branch and under
    193-`PROPOSED_REF`, never on the local branch, whose folder every reader needs. The record,
    194-`PROPOSALS` in the git common dir, says how far close got; `status` and the board read it alone,
    195-never the tracker (`proposal_said()`). `Sdlc-LandedVia` says how many commits to count back from
    196-the `Close` (`_change_base()`), whose author date is the proposal's day (`measured_at`). One yes
    197-covers the later runs unless what it named changed: the script words the question and says `asks`
    198-(`_covered()`, `_question()`), and a run records or runs only the deploy and cleanup a yes named
    199-(`_agreed()`, by the key `--approved` carries). It never finishes over commits the pull request
    200-merged without (`_unmerged()`). The factory lands nothing this way (`pr_mode_refusal()`).
    201-REFERENCE.md, *Landing through a pull request*; `closing.py`'s docstring.
    202-
    203-**Dropping.** `/sdlc:drop` writes the reason; `sdlc.py drop` stamps `stage: dropped` and commits
    204-the folder on its branch (`cmd_drop()`); close records it on `main` as a `Drop NNN-slug` merge
    205-that keeps `main`'s tree (`_drop_record()`). A shipped change is dropped only while its pull request
    206-hasn't merged (`_undroppable()`), which close withdraws first. `closed_changes()`, and so release,
    207-never sees a dropped change; `dropped_changes()` gives them to `retro`.
    208-
    209-**Releasing: `unreleased()`.** `closed_changes()` is the one walk over landed changes, each
    210-`Close` commit on `main`'s first-parent line. `cmd_release` takes every tracked file it changed
    211-into the release commit, which is safe only because `_release_refusals()` refuses a main checkout

### Call 38

Command:
    grep -n "proposed change" docs/FEATURES.md | cut -c1-900; grep -n "find out\|finds out\|merged" skills/close/SKILL.md skills/status/SKILL.md docs/PROCESS.md | cut -c1-240; grep -n "at most once\|sdlc-ci" docs/REFERENCE.md | cut -c1-200
Exit: 0
Output:
    219:- **`Sdlc-LandedVia`**: a change that landed through a pull request (`way=pr`), and how many commits of its own sit before its `Close` commit (`commits=`), so its size is counted from where it landed; none on a local close. Specified: `
    skills/close/SKILL.md:3:description: Close a shipped change from the session you're in — bring the session back to the main checkout, fast-forward main to the change's branch, mirror its folder to the tracker (its GitHub issue by default),
    skills/close/SKILL.md:45:pull request, and a later run, once GitHub has merged it, does the rest. The JSON says so with
    skills/close/SKILL.md:51:unmerged branch. A refusal is the answer, not an obstacle: say what it was and stop.
    skills/close/SKILL.md:62:`/sdlc:close` to close: one `waiting on review` too, since only close learns that it merged.
    skills/close/SKILL.md:94:The JSON's `deletes`, for a shipped change not yet merged, is what the fast-forward deletes from
    skills/close/SKILL.md:160:   its worktree goes. Never `"remove"`: that deletes the branch whether or not it's merged. If it
    skills/close/SKILL.md:169:   - Exit 0: merged, mirrored (`archive.location`), folder removed in the `Close` commit, worktree
    skills/close/SKILL.md:195:`main's code` (the session's own copy of the plugin wasn't the main checkout's) or `merged code`
    skills/status/SKILL.md:231:   review` goes after every other pick's step, as `/sdlc:close NNN`, which finds out whether it has
    skills/status/SKILL.md:232:   merged.
    docs/PROCESS.md:125:only while it waits on a pull request that hasn't merged.
    docs/PROCESS.md:244:again, or a push stopped part way. `merged` and `closed` are GitHub's word, and a closed one
    docs/PROCESS.md:245:reopened is proposed again. Close finishes a merged change, and ends one in any other state only
    docs/PROCESS.md:252:    merged
    docs/PROCESS.md:254:    state "merged, proposed, stale or closed" as any_1
    docs/PROCESS.md:258:    proposed --> merged: by hand
    docs/PROCESS.md:259:    stale --> merged: by hand
    742:one `claude plugin list --json`, at most once a day: the answer is cached in `sdlc-update.json` in
    1681:is cached in `sdlc-ci.json` in the git common dir, in no checkout: `status` reads again at most

### Call 39

Command:
    sed -n 1672,1692p docs/REFERENCE.md; sed -n 56,66p skills/close/SKILL.md; sed -n 360,400p tests/test_feature_map.py; sed -n 60,80p skills/close/pull-request.md; grep -n "network\|127.0.0.1" docs/REFERENCE.md README.md docs/FEATURES.md | cut -c1-220 | head -20; grep -rn "waiting on review" tests skills docs evals plugins | grep -v "test_pr_reading\|test_proposal_lifecycle" | cut -c1-200
Exit: 0
Output:
    - Exit 1: a step refused, with `done` saying what was. A rerun goes on from there and opens no second
      pull request. A rebase that conflicts leaves the branch, the remote and the pull request as they
      were: `/sdlc:ship NNN` resolves it, then close again.

    ## Step 4

    For a change that is waiting, report its `url`, its approvals and checks, and `next` as printed. With
    `auto_merge` `false`, give `why`, and that a person merges it on GitHub with *Rebase and merge*,
    docs/REFERENCE.md:320:reports, since the first two describe one machine rather than the repo and the third is a network
    docs/REFERENCE.md:749:cache and reaches the network.
    docs/REFERENCE.md:783:then `project`, then `user`), without the network. When the installed one is newer, setup says
    docs/REFERENCE.md:1210:the same open changes as a live page on `127.0.0.1` until it is stopped, in columns that name the
    README.md:215:the network at most once a day (a `git ls-remote` on the plugin's repository, cached in the repo's
    tests/test_board.py:7641:    said = {"said": "waiting on review", "url": "https://github.com/octo/drafts/pull/15"}
    tests/test_board.py:7651:    assert ["waiting on review" in text for text in shown] == [True, False, True]
    tests/test_pull_request.py:1806:        ({}, "waiting on review", "/sdlc:close 001 once it has merged"),
    tests/test_pull_request.py:1807:        ({"auto_merge": False}, "waiting on review, auto-merge is off", "Rebase and merge"),
    skills/close/SKILL.md:62:`/sdlc:close` to close: one `waiting on review` too, since only close learns that it merged.
    docs/REFERENCE.md:379:`/sdlc:status` and the board show a proposed change under Landing as `waiting on review: /sdlc:close
    docs/PROCESS.md:54:  wclose -.->|git.land is pr| proposed["a pull request, waiting on review<br/>GitHub merges it by rebase; a later close finishes the change"]

### Call 40

Command:
    cat > /tmp/p536_9.py <<'EOF'
    from pathlib import Path
    def edit(path, *pairs):
        p = Path(path); s = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert s.count(a) == 1, (path, s.count(a), a)
            s = s.replace(a, b)
        p.write_text(s, encoding="utf-8")
    edit("tests/test_proposal_lifecycle.py",
    ('''    "closing.cmd_close": "sends a change''', '''    "pr_reading.asked": "names each change whose pull request has a number, for GitHub to be asked",
        "closing.cmd_close": "sends a change'''))
    edit("AGENTS.md",
    ('''**Modules loaded by path.** `retro.py`, `board.py`, `closing.py`, `updates.py`, `ci_reading.py`,
    `upstream.py`, `metrics.py`, `indicators.py`, `run_records.py` and the trackers are loaded by
    path, never imported: `uv run --script` and the tests put different directories on `sys.path`.
    `retro.py`, `board.py`, `closing.py`, `updates.py` (the update check), `ci_reading.py` (the base
    branch's CI) and `upstream.py` (a bug filed on the plugin's repo) are bound to a live view of
    `sdlc.py`'s globals''', '''**Modules loaded by path.** `retro.py`, `board.py`, `closing.py`, `updates.py`, `ci_reading.py`,
    `pr_reading.py`, `upstream.py`, `metrics.py`, `indicators.py`, `run_records.py` and the trackers are
    loaded by path, never imported: `uv run --script` and the tests put different directories on
    `sys.path`. `retro.py`, `board.py`, `closing.py`, `updates.py` (the update check), `ci_reading.py`
    (the base branch's CI), `pr_reading.py` (a proposed change's pull request as GitHub has it) and
    `upstream.py` (a bug filed on the plugin's repo) are bound to a live view of `sdlc.py`'s globals'''),
    ('''`PROPOSALS` in the git common dir, says how far close got; `status` and the board read it alone,
    never the tracker (`proposal_said()`). `Sdlc-LandedVia`''', '''`PROPOSALS` in the git common dir, says how far close got, and close decides from it and its own
    reading alone; `status` and the board also say what GitHub says now (`proposal_said()`), read
    through the tracker at most once in `PR_EVERY` (`scripts/pr_reading.py`). `Sdlc-LandedVia`'''),
    ('''reading, `sdlc-ci.json` (`CI_CACHE`, `base_ci()`, which `status` and `preflight` write), and
    ship's marker''', '''reading, `sdlc-ci.json` (`CI_CACHE`, `base_ci()`, which `status` and `preflight` write), each
    proposed change's pull request as GitHub has it, `sdlc-pull-requests.json` (`PR_CACHE`, which
    `status` writes and the board only reads), and ship's marker'''),
    ('are the three writes made with no WAIT', 'are the four writes made with no WAIT'),
    ('''and reaches the tracker for CI at most once in `CI_EVERY` per tip; a copy''', '''and reaches the tracker for CI at most once in `CI_EVERY` per tip, and for each pull request once in
    `PR_EVERY`; a copy'''),
    )
    edit("docs/REFERENCE.md",
    ('''`/sdlc:status` and the board show a proposed change under Landing as `waiting on review: /sdlc:close
    NNN once it has merged`, with its URL, from what close last saw; with auto-merge refused or off, that
    a person merges it on GitHub. They never ask GitHub, so run close to find out whether it merged.
    ''', '''`/sdlc:status` and the board show a proposed change under Landing with what GitHub says of its pull
    request, the one step that moves it on, and its URL: `approved by 2, checks passing: /sdlc:close NNN
    once it has merged`. The facts are the review (`in review`, `approved by <n>`, `changes requested`),
    the checks (`checks passing`, `running` or `failing`), `conflicts with its base`, `behind its base`
    and `auto-merge is off`, or that it merged or was closed. Where several ask for something the step is
    the first of: resolve the conflict, make the changes, fix the checks, bring it up to date, merge it
    by hand, wait. GitHub says a branch is behind only where the base branch requires it to be up to
    date; elsewhere the line says so once this checkout holds the newer base.

    They read it through the tracker, each pull request at most once every five minutes and again at once
    after close pushes. `status` gives all its reads ten seconds together and keeps them in
    `sdlc-pull-requests.json` in the git common dir, in no checkout. The board writes nothing: it uses
    that cache, or its own reading in memory when newer, which it refreshes in the background, so a page
    never waits for GitHub. A pull request that couldn't be read keeps what close last saw, with
    `(GitHub couldn't be read: <why>)` after it, or `(not read yet)`. Close never uses these readings: it
    makes its own. With `land = "local"`, or a tracker that reads no pull requests, none is made.
    '''))
    edit("docs/CONTRIBUTING.md",
    ('''| `scripts/upstream.py` | a host's''', '''| `scripts/pr_reading.py` | what GitHub says of a proposed change's pull request, read through the tracker and cached, for `status` and the board, loaded by `sdlc.py` like `closing.py`; its docstring is the contract |
    | `scripts/upstream.py` | a host's'''),
    ('''- `proposal(ref)`: one pull request read by number or branch: `{number, url, state, head, sha,
      approvals, checks, mergeable, auto_merge, why}`, `state` being `open`, `merged`, `closed` or
      `unknown`, which is what an unreadable one is, always with a `why`. With''', '''- `proposal(ref, timeout=None)`: one pull request read by number or branch: `{number, url, state,
      head, sha, approvals, approved, changes_requested, checks, mergeable, behind, auto_merge, why}`,
      `state` being `open`, `merged`, `closed` or `unknown`, which is what an unreadable one is, or one
      that took more than `timeout` seconds, always with a `why`. `approved` and `changes_requested` are
      the host's verdict on the reviews (with none required, the reviews'), and `behind` whether the
      branch must be updated before it can merge. Close calls it with no `timeout`; `pr_reading.py`, for
      `status` and the board, with one, and caches the reading in `sdlc-pull-requests.json` in the git
      common dir (`PR_CACHE`). With'''),
    ('''- `closing(numbers)`: the lines''', '''- `open_proposals(base, limit, timeout)`: the repo's own open pull requests into `base`, a fork's
      left out, from one listing of the newest `limit`: `{open, more, why}`, each of `open` in
      `proposal()`'s shape with its `branch` and `title`, `more` whether the limit cut it, and `why` when
      it couldn't be read;
    - `closing(numbers)`: the lines'''),
    )
    edit("docs/FEATURES.md",
    ('''lists what a repo needs first. Never landed until it has merged.''', '''lists what a repo needs first. `status` and the board say what GitHub says of it now (the review, the checks, a conflict, behind its base, merged) and the step that moves it on, read at most once every five minutes. Never landed until it has merged.'''))
    edit("skills/close/SKILL.md",
    ('''`/sdlc:close` to close: one `waiting on review` too, since only close learns that it merged.
    ''', '''`/sdlc:close` to close: one that says `once it has merged` too, since GitHub may have merged it since
    that line was read, and only close finishes it.
    '''))
    edit("skills/status/SKILL.md",
    ('''   waits on a pull request names its step in its line: give that step, but one only `waiting on
       review` goes after every other pick's step, as `/sdlc:close NNN`, which finds out whether it has
       merged.
    ''', '''   waits on a pull request says what GitHub says of it and names its step in its line: give that step,
       the person's. One whose step is `/sdlc:close NNN once it has merged` is a wait on GitHub, and goes
       after every other pick's step. `(GitHub couldn't be read: …)` or `(not read yet)` after a line
       means it is what close last saw: say so.
    '''))
    EOF
    python3 /tmp/p536_9.py
    uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_modules.py tests/test_feature_map.py tests/test_skills.py tests/test_proposal_lifecycle.py tests/test_defaults.py tests/test_nothing_local.py tests/test_sdlc.py tests/test_work_folder.py tests/test_windows.py 2>&1 | tail -40
Exit: 0
Output:
    _____________________ test_no_doc_uses_a_retired_phrasing ______________________
    [gw1] darwin -- Python 3.14.11 <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status/.venv/bin/python
    tests/test_feature_map.py:337: in test_no_doc_uses_a_retired_phrasing
        assert _retired_phrasings(_prose(ROOT)) == []
    E   assert ['docs/FEATUR...r acceptance'] == []
    E
    E     Left contains 3 more items, first extra item: "docs/FEATURES.md:59: 'the checks', write acceptance checks, or acceptance"
    E     Use -v to get more diff
    _______________________ test_agents_md_fits_100_columns ________________________
    [gw1] darwin -- Python 3.14.11 <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status/.venv/bin/python
    tests/test_feature_map.py:366: in test_agents_md_fits_100_columns
        assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E   assert [73, 196, 325] == []
    E
    E     Left contains 3 more items, first extra item: 73
    E     Use -v to get more diff
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing - asser...
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [7...
    2 failed, 1704 passed in 49.99s

### Call 41

Command:
    cat > /tmp/p536_10.py <<'EOF'
    from pathlib import Path
    import textwrap
    def edit(path, *pairs):
        p = Path(path); s = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert s.count(a) == 1, (path, s.count(a), a)
            s = s.replace(a, b)
        p.write_text(s, encoding="utf-8")
    edit("docs/FEATURES.md", ("(the review, the checks, a conflict,", "(the review, its CI, a conflict,"))
    edit("docs/REFERENCE.md",
    ("the checks (`checks passing`, `running` or `failing`)", "its CI (`checks passing`, `checks running` or `checks failing`)"),
    ("the first of: resolve the conflict, make the changes, fix the checks, bring it up to date, merge it\nby hand, wait.",
     "the first of: resolve the conflict, make the changes, fix what CI found, bring it up to date, merge\nit by hand, wait."))
    p = Path("AGENTS.md"); s = p.read_text(encoding="utf-8")
    out = []
    for block in s.split("\n\n"):
        if block.startswith(("**Modules loaded by path.", "**Landing through a pull request:", "**Updates:")):
            block = textwrap.fill(" ".join(block.split()), 100, break_long_words=False, break_on_hyphens=False)
        out.append(block)
    p.write_text("\n\n".join(out), encoding="utf-8")
    EOF
    python3 /tmp/p536_10.py
    python3 - <<'EOF'
    import re,textwrap
    from pathlib import Path
    p=Path("docs/REFERENCE.md"); s=p.read_text(encoding="utf-8")
    a=s.index("`/sdlc:status` and the board show a proposed change under Landing"); b=s.index("A change shipped again while it waits can lose the race")
    paras=s[a:b].strip().split("\n\n")
    s=s[:a]+"\n\n".join(textwrap.fill(" ".join(x.split()),100,break_long_words=False,break_on_hyphens=False) for x in paras)+"\n\n"+s[b:]
    p.write_text(s,encoding="utf-8")
    EOF
    git diff AGENTS.md docs/REFERENCE.md | head -150
    uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_modules.py tests/test_feature_map.py tests/test_skills.py 2>&1 | tail -15
Exit: 0
Output:
    +`(GitHub couldn't be read: <why>)` after it, or `(not read yet)`. Close never uses these readings:
    +it makes its own. With `land = "local"`, or a tracker that reads no pull requests, none is made.

     A change shipped again while it waits can lose the race: GitHub merges the earlier commits before
     close pushes the new ones. Close then refuses to finish, `--unrecorded` too, lists what didn't merge
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  9%]
    ........................................................................ [ 18%]
    ........................................................................ [ 28%]
    ........................................................................ [ 37%]
    ........................................................................ [ 47%]
    ........................................................................ [ 56%]
    ........................................................................ [ 65%]
    ........................................................................ [ 75%]
    ........................................................................ [ 84%]
    ........................................................................ [ 94%]
    .............................................                            [100%]
    765 passed in 12.38s

### Call 42

Command:
    uv run --quiet --group dev ruff check scripts tests; uv run --quiet --group dev ruff format --check . ; grep -n "def _proposal_step" scripts/sdlc.py; grep -n "def _read_pulls\|key not in _PULLS_READING" scripts/board.py; grep -n 'isCrossRepository"):' scripts/trackers/github.py; grep -n "four writes" AGENTS.md; shasum scripts/sdlc.py scripts/board.py scripts/pr_reading.py scripts/trackers/github.py AGENTS.md > /tmp/p536.sums; cat /tmp/p536.sums
Exit: 0
Output:
    326 |     """R1: the same words and the link in `status` and on the card, from the cache and from the
    --------------------------------------------------------------------------------
    437 |
        - def test_every_read_of_a_run_shares_one_limit(
        -     tmp_path, fake, remote, capsys, monkeypatch
        - ) -> None:
    438 + def test_every_read_of_a_run_shares_one_limit(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    439 |     """R6: three proposed changes and a hanging `gh`: the first spends the limit, the others are
        |

    1 file would be reformatted, 452 files already formatted
    5046:def _proposal_step(number: str, reading: dict, behind: int | None) -> str:
    217:        if key not in _PULLS_READING and reading.due(entries, held):
    224:def _read_pulls(key: str, found, entries: dict, held: dict) -> None:
    329:--fixes` and the question read, `review_rounds_of()`), are the four writes made with no WAIT outside
    f541e4832b3b922b6b9666032a965e58febb5865  scripts/sdlc.py
    e56d307f708b5d675b73f5f05933fe13c2422284  scripts/board.py
    c3677fcf6f3b930c6f4ebcdcb32e65c5747d1122  scripts/pr_reading.py
    40695d349289e027d98b4bf5547229b1a1940c7f  scripts/trackers/github.py
    5498a90a5f8b4a22a60d86fe398e7501ba041fd9  AGENTS.md

### Call 43

Command:
    uv run --quiet --group dev ruff format tests/test_pr_reading.py && shasum scripts/sdlc.py scripts/board.py scripts/pr_reading.py scripts/trackers/github.py AGENTS.md > /tmp/p536.sums && cat /tmp/p536.sums
Exit: 0
Output:
    1 file reformatted
    563bdbeaff76ccd3b52c702f95dc2bac0496463a  scripts/sdlc.py
    e56d307f708b5d675b73f5f05933fe13c2422284  scripts/board.py
    c3677fcf6f3b930c6f4ebcdcb32e65c5747d1122  scripts/pr_reading.py
    40695d349289e027d98b4bf5547229b1a1940c7f  scripts/trackers/github.py
    5498a90a5f8b4a22a60d86fe398e7501ba041fd9  AGENTS.md
    [This command modified 1 file you've previously read: tests/test_pr_reading.py. Call Read before editing.]

### Call 44

Command:
    uv run --quiet --group dev pytest -q --tb=line -n 4 tests/test_pr_reading.py -k "one_step_named or only_close_knows or listed_in_one_call or writes_nothing or twenty_polls or isn_t_on or shares_one_limit or record_stays" 2>&1 | grep "^E  \|^FAILED\|passed\|failed"
Exit: 0
Output:
    FAILED tests/test_pr_reading.py::test_every_fact_is_listed_and_one_step_named[0-2]
    FAILED tests/test_pr_reading.py::test_every_fact_is_listed_and_one_step_named[0-4]
    FAILED tests/test_pr_reading.py::test_every_fact_is_listed_and_one_step_named[0-3]
    FAILED tests/test_pr_reading.py::test_every_fact_is_listed_and_one_step_named[0-5]
    FAILED tests/test_pr_reading.py::test_what_only_close_knows_still_shows[shape-unknown]
    FAILED tests/test_pr_reading.py::test_what_only_close_knows_still_shows[shape-unread]
    FAILED tests/test_pr_reading.py::test_what_only_close_knows_still_shows[conflict-open]
    FAILED tests/test_pr_reading.py::test_what_only_close_knows_still_shows[conflict-merged]
    FAILED tests/test_pr_reading.py::test_what_only_close_knows_still_shows[conflict-closed]
    FAILED tests/test_pr_reading.py::test_what_only_close_knows_still_shows[conflict-unknown]
    FAILED tests/test_pr_reading.py::test_what_only_close_knows_still_shows[conflict-unread]
    FAILED tests/test_pr_reading.py::test_the_open_ones_into_the_base_are_listed_in_one_call
    FAILED tests/test_pr_reading.py::test_every_fact_is_listed_and_one_step_named[0-1]
    FAILED tests/test_pr_reading.py::test_the_record_stays_close_s - AssertionErr...
    FAILED tests/test_pr_reading.py::test_twenty_polls_ask_once - assert 5 == (1 ...
    FAILED tests/test_pr_reading.py::test_nothing_is_read_where_it_isn_t_on[land unset]
    FAILED tests/test_pr_reading.py::test_nothing_is_read_where_it_isn_t_on[land local]
    FAILED tests/test_pr_reading.py::test_every_read_of_a_run_shares_one_limit - ...
    FAILED tests/test_pr_reading.py::test_the_board_s_reading_writes_nothing - As...
    19 failed, 22 passed in 13.46s

### Call 45

Command:
    shasum -c /tmp/p536.sums
Exit: 1
Output:
    scripts/sdlc.py: FAILED
    scripts/board.py: OK
    scripts/pr_reading.py: OK
    scripts/trackers/github.py: OK
    AGENTS.md: OK
    shasum: WARNING: 1 computed checksum did NOT match

### Call 46

Command:
    uv run --quiet --group dev pytest -q --tb=line -n 4 tests/test_pr_reading.py tests/test_modules.py -k "asks_once_an_interval or names_every_state_write" 2>&1 | grep "^E  \|^FAILED\|passed\|failed"; grep -n "_PULLS_LOCK = " scripts/board.py
Exit: 0
Output:
    E   assert ('SHIP_MARKER' in "**Updates: `cmd_update()` and the update hook.** The plugin's one hook is in `hooks/hooks.json` (`test_sdlc_loads_not...ipt lists behind its WAIT, and setup stops on `update --installed`'s `restart_first`. REFE
    E   AssertionError: assert (False)
    FAILED tests/test_modules.py::test_agents_md_names_every_state_write - assert...
    FAILED tests/test_pr_reading.py::test_status_asks_once_an_interval - Assertio...
    2 failed in 2.59s
    161:_PULLS_LOCK = threading.Lock()

### Call 47

Command:
    shasum -c /tmp/p536.sums
Exit: 0
Output:
    scripts/sdlc.py: OK
    scripts/board.py: OK
    scripts/pr_reading.py: OK
    scripts/trackers/github.py: OK
    AGENTS.md: OK

### Call 48

Command:
    uv run --quiet --group dev pytest -q --tb=line -n 4 tests/test_pr_reading.py -k "both_places or never_waits or failed_reading" 2>&1 | grep "^E  \|^FAILED\|passed\|failed"
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 49

Command:
    uv run --quiet --group dev pytest -q --tb=line -n 4 tests/test_pr_reading.py -k "both_places or never_waits or failed_reading" 2>&1 | grep "^E  \|^FAILED\|passed\|failed"
Exit: 0
Output:
    E   AssertionError: assert 'in review, c...o/r/pull/1001' == 'in review, c...o/r/pull/1001'
    E   AssertionError: assert 'waiting on r...o/r/pull/1001' == 'waiting on r...o/r/pull/1001'
    E   AssertionError: assert ('ready' == 'landing'
    E   AssertionError: assert 'waiting on r...o/r/pull/1001' == 'waiting on r...o/r/pull/1001'
    E   AssertionError: assert 'waiting on r...o/r/pull/1001' == 'waiting on r...o/r/pull/1001'
    E   AssertionError: assert 'waiting on r...o/r/pull/1001' == 'waiting on r...o/r/pull/1001'
    E   AssertionError: answered while the call hangs
    FAILED tests/test_pr_reading.py::test_both_places_say_what_github_says[in review, checks running]
    FAILED tests/test_pr_reading.py::test_a_failed_reading_is_said_and_kept[fails]
    FAILED tests/test_pr_reading.py::test_both_places_say_what_github_says[merged]
    FAILED tests/test_pr_reading.py::test_a_failed_reading_is_said_and_kept[raises]
    FAILED tests/test_pr_reading.py::test_a_failed_reading_is_said_and_kept[missing]
    FAILED tests/test_pr_reading.py::test_a_failed_reading_is_said_and_kept[hangs]
    FAILED tests/test_pr_reading.py::test_a_poll_never_waits_for_github - Asserti...
    7 failed, 9 passed in 37.35s

### Call 50

Command:
    shasum -c /tmp/p536.sums
Exit: 0
Output:
    scripts/sdlc.py: OK
    scripts/board.py: OK
    scripts/pr_reading.py: OK
    scripts/trackers/github.py: OK
    AGENTS.md: OK

### Call 51

Command:
    uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_pr_reading.py tests/test_pull_request.py tests/test_proposal_lifecycle.py tests/test_base_ci.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py tests/test_board.py tests/test_windows.py tests/test_work_folder.py tests/test_sdlc.py
Exit: 0
Output:
    ........................................................................ [ 51%]
    ........................................................................ [ 54%]
    ........................................................................ [ 57%]
    ........................................................................ [ 59%]
    ........................................................................ [ 62%]
    ........................................................................ [ 65%]
    ........................................................................ [ 68%]
    ........................................................................ [ 71%]
    ........................................................................ [ 74%]
    ........................................................................ [ 76%]
    ........................................................................ [ 79%]
    ........................................................................ [ 82%]
    ........................................................................ [ 85%]
    ........................................................................ [ 88%]
    ........................................................................ [ 91%]
    ........................................................................ [ 94%]
    ........................................................................ [ 96%]
    ........................................................................ [ 99%]
    .....                                                                    [100%]
    2437 passed, 88 skipped in 192.86s (0:03:12)

### Call 52

Command:
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    453 files already formatted

### Call 53

Command:
    ! git grep -n -i "three writes made\|never ask GitHub\|only close learns\|read it alone,\|nothing asks GitHub\|the board makes no call" -- AGENTS.md README.md docs scripts skills plugins
Exit: 0
Output:
    (Bash completed with no output)

### Call 54

Command:
    git grep -n "ci_reading.py" -- AGENTS.md README.md docs scripts skills plugins | cut -c1-140; git grep -n "UPDATE_CACHE\|sdlc-ci.json" -- README.md docs plugins skills | cut -c1-160; git status --short; git log -1 --oneline
Exit: 0
Output:
     M AGENTS.md
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/board.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M skills/close/SKILL.md
     M skills/status/SKILL.md
     M tests/conftest.py
     M tests/test_modules.py
     M tests/test_proposal_lifecycle.py
     M tests/test_pull_request.py
     M tests/test_sdlc.py
     M tests/test_windows.py
     M tests/test_work_folder.py
    ?? .sdlc/work/536-pr-state-on-board-and-status/
    ?? scripts/pr_reading.py
    ?? tests/test_pr_reading.py
    dc99970b Close 527-land-through-a-pull-request

## Run 2

Session: b19bba6d-f061-41b0-bab8-0a1b6ae44de7
Task: decided

### Call 1

Command:
    cat .sdlc/work/536-pr-state-on-board-and-status/decisions.md; ls -R .sdlc/work/536-pr-state-on-board-and-status | head -40; git log --oneline -14; git log --oneline -14 main; git status --short; git worktree list; git grep -n "def remote_changes\|def _ended_on_base\|On the remote" -- scripts skills docs tests AGENTS.md | cut -c1-160
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 2

Command:
    cat .sdlc/work/536-pr-state-on-board-and-status/decisions.md; git log --oneline -14; git status --short; git worktree list
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 3

Command:
    git log --oneline -8 main; git grep -n "def remote_changes\|def _ended_on_base\|On the remote" -- scripts skills docs tests AGENTS.md | cut -c1-160; head -16 .sdlc/work/536-pr-state-on-board-and-status/intent.md; ls .sdlc/work/536-pr-state-on-board-and-status
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 4

Command:
    git log --oneline -14
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 5

Command:
    git grep -n "def remote_changes" -- scripts; git log --oneline -8 main; git status --short
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 303s, so the command didn't run

### Call 6

Command:
    git log --oneline -8 main && git log --oneline -3 && git status --short
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 7

Command:
    git log --oneline dc99970b..main
Exit: 0
Output:
    6a190acc File 2026-12-23-1
    9c3864b2 Close 531-instruct-skill
    4fbec3d1 An instruct skill records the person's queue instructions behind one question

### Call 8

Command:
    git grep -n "def remote_changes\|def _ended_on_base\|def cmd_checkout" main -- scripts
Exit: 0
Output:
    (Bash completed with no output)

### Call 9

Command:
    git status --short && git -C <path-to-clone>/.claude/worktrees/535-checkout-from-remote status --short
Exit: 0
Output:
     M skills/status/SKILL.md
     M tests/conftest.py
     M tests/test_modules.py
     M tests/test_proposal_lifecycle.py
     M tests/test_pull_request.py
     M tests/test_sdlc.py
     M tests/test_windows.py
     M tests/test_work_folder.py
    ?? .sdlc/work/536-pr-state-on-board-and-status/
    ?? scripts/pr_reading.py
    ?? tests/test_pr_reading.py
     M AGENTS.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/sdlc.py
     M skills/status/SKILL.md
     M tests/test_proposal_lifecycle.py
    ?? .sdlc/work/535-checkout-from-remote/
    ?? tests/test_checkout.py

### Call 10

Command:
    git log -p -n 40 --format= -- .sdlc/work | grep "^[-+]depends_on: *[^ ]" | sort | uniq -c | head; grep -n "depends_on" templates/intent.md skills/intent/SKILL.md | head -8
Exit: 0
Output:
       1 -depends_on: [519]
       1 -depends_on: [523]
       1 +depends_on: [519]
       1 +depends_on: [523]
    templates/intent.md:10:depends_on:
    skills/intent/SKILL.md:64:the register has no entry for at all (no entry has that id). A `ready` seed's `depends_on` (the numbers of the changes that took its `After:` seeds) goes
    skills/intent/SKILL.md:65:on the draft's `depends_on:` line, the group's numbers once each, shown in Step 3.
    skills/intent/SKILL.md:125:  (`status` lists them): each one goes on the frontmatter's `depends_on:` line by id,
    skills/intent/SKILL.md:126:  `depends_on: [003]`, and a tracker that links issues shows it as blocked by that one. When the
    skills/intent/SKILL.md:323:line and any `reworks:` line under `depends_on:`, exactly as shown in Step 3.
    skills/intent/SKILL.md:333:add `fixes: [<id>, <id>]` under `depends_on:`, each bug's id, and draft the Problem from the
    skills/intent/SKILL.md:339:`depends_on:`, every number of each, so the issues they were filed from close with the change. `/sdlc:ship`

### Call 11

Command:
    uv run --quiet --script scripts/sdlc.py vet
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 12

Command:
    uv run --quiet --group dev pytest -q -n 4 tests/test_pr_reading.py tests/test_proposal_lifecycle.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 69%]
    ................................                                         [100%]
    104 passed in 79.33s (0:01:19)

### Call 13

Command:
    uv run --quiet --script scripts/sdlc.py vet
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 14

Command:
    ! git grep -n "def remote_changes\|def _ended_on_base\|def cmd_checkout" main -- scripts
Exit: 0
Output:
    (Bash completed with no output)

### Call 15

Command:
    uv run --quiet --script scripts/sdlc.py vet
Exit: 0
Output:
    ■ Problems: 1
        ⚠  <path-to-clone>/.claude/worktrees/537-review-a-teammates-pull-request/.sdlc/work/537-review-a-teammates-pull-request: spec.md is still the template at stage: build

## Run 3

Session: b19bba6d-f061-41b0-bab8-0a1b6ae44de7
Task: direct

### Call 1

Command:
    cat .sdlc/work/536-pr-state-on-board-and-status/decisions.md | tail -8; ls .sdlc/work/536-pr-state-on-board-and-status; git log --oneline -12; git status --short; git diff --name-only --diff-filter=U; git grep -n "<<<<<<<\|>>>>>>>" -- scripts docs skills AGENTS.md tests | head
Exit: 0
Output:
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/board.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M skills/close/SKILL.md
     M skills/status/SKILL.md
     M tests/conftest.py
     M tests/test_modules.py
     M tests/test_proposal_lifecycle.py
     M tests/test_pull_request.py
     M tests/test_sdlc.py
     M tests/test_windows.py
     M tests/test_work_folder.py
    ?? .sdlc/work/536-pr-state-on-board-and-status/
    ?? scripts/pr_reading.py
    ?? tests/test_pr_reading.py
    tests/test_train.py:1874:    assert "<<<<<<<" in (second / "README.md").read_text(encoding="utf-8"), "nothing written"
    tests/test_train.py:1924:        assert "<<<<<<<" in (second / "README.md").read_text(encoding="utf-8"), "nothing written"

### Call 2

Command:
    git grep -n "remote_changes\|_ended_on_base\|on_remote\|On the remote\|def cmd_checkout\|proposal_facts\|pr_reading\|proposal_said" -- scripts skills docs tests AGENTS.md | cut -c1-190
Exit: 0
Output:
    tests/test_modules.py:548:        pytest.param(SDLC_PY, PR_READING_PY, PR_READING_NAMES, id="pr_reading"),
    tests/test_modules.py:629:def test_the_pr_reading_docstring_holds_the_rules() -> None:
    tests/test_modules.py:630:    """536: `pr_reading.py`'s docstring is the pull request reading's contract."""
    tests/test_modules.py:635:    assert not missing, f"pr_reading.py's docstring lacks {missing}"
    tests/test_modules.py:666:                         ("pr_reading", PR_READING_PY), ("upstream", UPSTREAM_PY),
    tests/test_modules.py:1258:    assert sdlc.pr_reading.sdlc.__dict__ is vars(sdlc)
    tests/test_modules.py:1294:        pytest.param(PR_READING_PY, "sdlc", id="pr_reading"),
    tests/test_proposal_lifecycle.py:203:    said = sdlc.proposal_said(NAME, entry, 1 if state == "stale" else 0)
    tests/test_proposal_lifecycle.py:270:    """The board's next step for the change, given what `proposal_said()` says of it."""
    tests/test_proposal_lifecycle.py:300:    "sdlc.proposal_said": (_said, SAID),
    tests/test_proposal_lifecycle.py:335:    "sdlc.cli_status": "puts `proposal_said()` in what `print_status()` and `--json` show",
    tests/test_proposal_lifecycle.py:337:    "board._entry": "puts `proposal_said()` in `/state.json`, for `next_action()` and the page",
    tests/test_proposal_lifecycle.py:338:    "pr_reading.asked": "names each change whose pull request has a number, for GitHub to be asked",
    tests/test_proposal_lifecycle.py:347:ASKED = {"proposals", "proposal_state", "proposal_said", "_undroppable", "_through_pr"}
    tests/test_proposal_lifecycle.py:359:        or states or fn.name in ("proposal_state", "proposal_said")
    tests/test_sdlc.py:40:    REPO / "scripts" / "pr_reading.py",
    tests/test_sdlc.py:2043:    for name in ("updates.py", "ci_reading.py", "pr_reading.py", "upstream.py", "pull_review.py"):
    tests/test_windows.py:30:    REPO / "scripts" / "pr_reading.py",
    tests/test_windows.py:553:    modules = ("updates.py", "ci_reading.py", "pr_reading.py", "upstream.py", "pull_review.py")
    tests/test_work_folder.py:89:    ROOT / "scripts" / "pr_reading.py",

### Call 3

Command:
    git diff scripts/ skills/ | head -700
Exit: 0
Output:
     The JSON names the change, its worktree and branch, the main checkout, every refusal, and where the
     change will be mirrored: `archive.target`, and `archive.kept_because` when there is nowhere to
    diff --git a/skills/status/SKILL.md b/skills/status/SKILL.md
    index 2fc73800..6f7bfa59 100644
    --- a/skills/status/SKILL.md
    +++ b/skills/status/SKILL.md
    @@ -233,9 +233,10 @@ flight gives no step, but for a landing under pick 2, the side file's among them
        to do: close refuses every other change while one is open. Then a `→ /sdlc:close NNN` line under
        `Landing`: `/sdlc:close NNN` lands it; a `→ /sdlc-factory:land NNN` line, a change a stopped train
        put back, lands through the factory. Never a line that says to wait for a patch round. One that
    -   waits on a pull request names its step in its line: give that step, but one only `waiting on
    -   review` goes after every other pick's step, as `/sdlc:close NNN`, which finds out whether it has
    -   merged.
    +   waits on a pull request says what GitHub says of it and names its step in its line: give that step,
    +   the person's. One whose step is `/sdlc:close NNN once it has merged` is a wait on GitHub, and goes
    +   after every other pick's step. `(GitHub couldn't be read: …)` or `(not read yet)` after a line
    +   means it is what close last saw: say so.
     3. Every change under `■ Needs you` or `■ Stalled`, though it was touched a moment ago, and a quiet
        one already at `stage: build` or later — finish what's started before opening more. Its command is
        the one its `needs you:`, `stalled at` or `→` line names, and its `⚠` lines are the why.

### Call 4

Command:
    sed -n 3285,3332p scripts/sdlc.py; sed -n 14960,15010p scripts/sdlc.py; sed -n 15300,15320p scripts/sdlc.py; sed -n 5378,5400p scripts/sdlc.py; grep -n "^DIR_RE" scripts/sdlc.py; sed -n 870,960p tests/test_checkout.py; sed -n 1215,1240p docs/REFERENCE.md; sed -n 70,84p skills/status/SKILL.md; cat .sdlc/work/536-pr-state-on-board-and-status/conflicts.md | head -40; ls .sdlc/work/536-pr-state-on-board-and-status/build
Exit: 0
Output:
    **`■ Stalled`, when it shows, sits just above `■ Needs you`**: each factory change left idle at a
    step its supervisor owes, with nothing running on it, and under it `stalled at <step> for <n>
    minutes: /sdlc-factory:build NNN`, the command that takes the step. Quote it as it is.

    **`■ Needs you` is the last section**, the board's last state: each change waiting on the person,
    its line and under it a `needs you:` line saying what it waits for (`decide D2, confirm 3
    # Conflicts

    ## 2026-12-23 onto main 24055f1d

    - AGENTS.md
    - docs/CONTRIBUTING.md
    - docs/FEATURES.md
    - scripts/trackers/github.py
    - tests/test_modules.py
    - tests/test_sdlc.py
    - tests/test_windows.py
    round-1.evidence.md
    round-1.files
    round-1.md

### Call 5

Command:
    grep -n "autopilot\|seed_drafts\|function render\|function h(\|setInterval\|focus\|in flow\|copyable\|function copy\|clipboard\|id=\"" scripts/board.html | cut -c1-190
Exit: 0
Output:
    1689:    h("div", { class: "divider" }, `Workflow · ${inFlow} in flow`),
    1700:    if (back) back.focus();
    1704:    if (back) back.focus();
    1708:    if (back) back.focus();
    1712:    if (back) back.focus();
    1881:// `yours`), focus goes to the Yours section; from anywhere else on the card, to the close button.
    1901:  if (at === "yours" && yours) $("d-yours").focus();
    1902:  else $("d-close").focus();
    1921:  $("d-close").focus();
    1941:  $("d-close").focus();
    1959:  if (back) back.focus();
    2007:// A rendered link to another file of the change opens it here, and focus goes to the pane. In
    2015:    if (back) back.focus();
    2021:  if (open) { show(open.change, a.dataset.path); $("d-pane").focus(); }
    2034:  (navigator.clipboard ? navigator.clipboard.writeText(copy.dataset.copy) : Promise.reject(new Error("no clipboard")))
    2040:// The drawer is aria-modal: while it is open, Tab and Shift-Tab cycle its own focusable nodes.
    2043:  // A hidden node (the Raw toggle, for a file that isn't markdown) can't take focus.
    2047:  if (!$("drawer").contains(document.activeElement)) { e.preventDefault(); (e.shiftKey ? end : first).focus(); }
    2048:  else if (e.shiftKey && at === first) { e.preventDefault(); end.focus(); }
    2049:  else if (!e.shiftKey && at === end) { e.preventDefault(); first.focus(); }

### Call 6

Command:
    grep -n "^def .*page\|^def .*node\|^def .*autopilot\|^def _dom\|^def .*focus\|self_contained\|def .*flow\|def .*copy\|def .*browser\|node\b" tests/test_board.py | head -80
Exit: 0
Output:
    3328:def test_the_train_state_name_is_a_pinned_copy() -> None:
    3461:@needs_node
    3462:def test_the_page_says_unattended_only_from_the_lock() -> None:
    3495:def test_the_page_labels_a_landing_track_and_says_why_it_stopped() -> None:
    3497:    track alone; the page's row and notes for a landing are run under node in
    3558:    # No look of its own: what `card()` draws is run under node in
    3563:@needs_node
    3627:    """The page's `show()` and `paint()` under node, by `steps`, in the order a test names them:
    3640:@needs_node
    3652:@needs_node
    4071:        node.args[2].value
    4072:        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8")))
    4073:        if isinstance(node, ast.Call)
    4074:        and getattr(node.func, "id", getattr(node.func, "attr", None)) == "_record_land"
    4075:        and len(node.args) > 2
    4076:        and isinstance(node.args[2], ast.Constant)
    4339:@needs_node
    4390:@needs_node
    4392:    """What `card()` draws from a card's own fields, run under node: 187 R19, beside the gate
    4686:@needs_node

### Call 7

Command:
    sed -n 484,575p scripts/board.html; sed -n 1262,1375p scripts/board.html; sed -n 1536,1725p scripts/board.html; sed -n 155,175p scripts/board.html; sed -n 440,470p scripts/board.html; sed -n 2025,2040p scripts/board.html; grep -n "\.strip\b\|\.fold\|\.divider\|\.card .\?{\|\.meta" scripts/board.html | head -20
Exit: 0
Output:
    102:.divider {
    106:.divider::before, .divider::after { content: ""; height: 1px; flex: 1; background: var(--line); }
    132:.card {
    178:.strip {
    184:  .strip { grid-template-columns: 1fr; }
    239:.strip .empty { padding: 2px 0; }
    241:.meta { color: var(--muted); font-size: 12px; display: flex; flex-wrap: wrap; gap: 4px 10px; }
    290:.card-wrap > .card { margin: 0; padding-right: 36px; }
    291:.card-wrap:has(> .fold:not([hidden])) > .card { border-bottom-left-radius: 0; border-bottom-right-radius: 0; }
    297:.fold {
    301:.card-wrap:has(> .card.needs-you) .fold { border-left: 3px solid var(--stop); }
    302:.fold summary { cursor: pointer; }
    303:.fold summary:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
    304:.fold ul { margin: 4px 0 0; padding-left: 1.2em; color: var(--ink); overflow-wrap: anywhere; }
    305:.fold li + li { margin-top: 4px; }
    306:.fold code { font-size: 11.5px; }
    380:.files h5, .files .fold-files {
    389:.files button.fold-files { font-family: inherit; }
    1653:  const unfolded = new Set([...document.querySelectorAll("details.fold[open]")].map((d) => d.dataset.fold));
    1655:    ? document.activeElement.closest("details.fold") : null;

### Call 8

Command:
    sed -n 780,830p tests/test_board.py; sed -n 2445,2545p tests/test_board.py; sed -n 2640,2915p tests/test_board.py; sed -n 1400,1465p tests/test_board.py; sed -n 7640,7675p tests/test_board.py; grep -n "autopilot.*band" tests/test_board.py | head; grep -n "shownAs" scripts/board.html | head
Exit: 0
Output:
    CULPRIT = {"name": "examplecached", "bytes": round(8.1 * GiB)}


    def _culprits(tree) -> list[dict]:
        return [n for n in _nodes(tree, "span")
                if "m-culprit" in n["attrs"].get("class", "").split()]  # fmt: skip
    4804:def test_a_running_autopilot_fills_the_band(repo) -> None:
    4862:def test_an_unreadable_autopilot_state_is_the_bands_problem(repo, case) -> None:
    4938:    assert '<div id="autopilot" class="autopilot-band" hidden></div>' in html
    4943:def test_the_autopilot_band_is_built_from_its_state() -> None:
    4944:    """245 R17: `autopilotBand()` builds the band from `st.autopilot` alone, as text: none with no
    4968:        "autopilot-band quiet", "autopilot: its state won't read"
    4984:        return [document.body.classList.contains("autopilot"), band.hidden, band.className,
    4990:    none = [False, True, "autopilot-band", ""]
    4992:    assert got[1] == [True, False, "autopilot-band", "autopilot running"], got[1]
    6288:    """450 R13, 494: under the header, the autopilot band, then the person's instructions,
    1335:function shownAs(k, v) {
    1640:  const key = JSON.stringify([st.changes, drafts, reg, deploys], shownAs);

### Call 9

Command:
    uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_pr_reading.py tests/test_checkout.py tests/test_proposal_lifecycle.py tests/test_pull_request.py tests/test_modules.py
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 10

Command:
    sed -n 3225,3345p scripts/sdlc.py; sed -n 5290,5460p scripts/sdlc.py; grep -n "pull_readings\|_PULLS\|_read_pulls\|^def state\|^def _entry" scripts/board.py; grep -n "def open_proposals" -A55 scripts/trackers/github.py
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 303.1s, so the command didn't run

### Call 11

Command:
    cat .sdlc/work/536-pr-state-on-board-and-status/spec.md; cat .sdlc/work/536-pr-state-on-board-and-status/plan.md; cat tests/test_checkout.py | grep -n "on_remote\|On the remote" 
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 12

Command:
    grep -n "On the remote\|on_remote\|remote_changes" -r scripts tests docs skills AGENTS.md; grep -n "def open_proposals" -A48 scripts/trackers/github.py; grep -n "pull_readings\|_PULLS\|_read_pulls\|^def state\|^def _entry\|pulls" scripts/board.py
Exit: 0
Output:
    46:A proposed change's card says what GitHub says of its pull request now (`pull_readings()`, 536):
    159:_PULLS: dict[str, dict] = {}
    160:_PULLS_READING: set[str] = set()
    161:_PULLS_LOCK = threading.Lock()
    167:def state(root: Path) -> dict:
    180:    pulls = pull_readings(home, cfg, [f.name for f in folders if sdlc._stage(f) == "shipped"])
    183:               stall=stall, pull=pulls.get(f.name))
    204:def pull_readings(home: Path, cfg: dict, names: list[str]) -> dict[str, dict | None]:
    215:    with _PULLS_LOCK:
    216:        held = _PULLS[key] = reading.newest(entries, reading.load(home), _PULLS.get(key, {}))
    217:        if key not in _PULLS_READING and reading.due(entries, held):
    218:            _PULLS_READING.add(key)
    220:            threading.Thread(target=_read_pulls, args=args, daemon=True).start()
    224:def _read_pulls(key: str, found, entries: dict, held: dict) -> None:
    225:    """Read what is due again and keep it in memory: `pull_readings()`'s one thread."""
    230:        with _PULLS_LOCK:
    231:            _PULLS[key] = {**_PULLS.get(key, {}), **got}
    232:            _PULLS_READING.discard(key)
    508:def _entry(
    522:    GitHub says of its pull request, `pull_readings()`'s."""

### Call 13

Command:
    sed -n 1,260p scripts/board.py; sed -n 880,925p tests/test_checkout.py; sed -n 14960,15000p scripts/sdlc.py; grep -n "def change_dirs" -A22 scripts/sdlc.py; grep -n "def _change_trees" -A15 scripts/sdlc.py; grep -n "def _replace_json" -A14 scripts/sdlc.py
Exit: 0
Output:
    7865-
    7866-
    7867-def _unmerged(tree: Path) -> list[str]:
    7868-    """The files a rebase left unmerged in `tree`, each as it is named (`-z`): never git's quoted
    7869-    form of a path holding non-ASCII characters, which no file is called (bug 2026-11-18-73), and
    5038:def _replace_json(common: Path, path: Path, data: dict) -> None:
    5039-    """Write `data` to `path` in the git common dir by temp file and `os.replace()`, so a reader
    5040-    never sees half of it, as `factory.py`'s `_record_write()` does; raises OSError."""
    5041-    tmp_fd, tmp = tempfile.mkstemp(dir=common, prefix=".sdlc-factory-tmp-")
    5042-    os.close(tmp_fd)
    5043-    try:
    5044-        Path(tmp).write_text(json.dumps(data), encoding="utf-8", newline="\n")
    5045-        os.replace(tmp, path)
    5046-    except BaseException:
    5047-        Path(tmp).unlink(missing_ok=True)
    5048-        raise
    5049-
    5050-
    5051-def _take_ticket(common: Path, change: str, dependents: int, weight: int) -> tuple[str, int]:
    5052-    """`machine_pool.py`'s `_take_ticket()` at `normal`, a gate's of `weight`: the lock taken first,

### Call 14

Command:
    uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_pr_reading.py tests/test_checkout.py tests/test_proposal_lifecycle.py tests/test_pull_request.py tests/test_modules.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    ........................................................................ [ 20%]
    ........................................................................ [ 31%]
    ........................................................................ [ 41%]
    ......................................................................s. [ 52%]
    ........................................................................ [ 62%]
    ........................................................................ [ 72%]
    ........................................................................ [ 83%]
    ........................................................................ [ 93%]
    ...........................................                              [100%]
    690 passed, 1 skipped in 235.22s (0:03:55)

### Call 15

Command:
    grep -n "^def \|^class \|^[A-Z_]* = " tests/test_pull_request.py | head -80; grep -n "def _push_theirs" -A16 tests/test_pull_request.py; grep -n "def _teammate" -A12 tests/test_pull_request.py; grep -n "def _repo\b" -A25 tests/test_pull_request.py; grep -n "def _proposed" -A15 tests/test_pull_request.py; grep -n "test_status_and_the_board_say_what_a_proposed" -A62 tests/test_pull_request.py; grep -n "def pr_waits" -B3 -A14 tests/conftest.py; grep -n '"list"' -A22 tests/conftest.py; grep -n "def set\b\|def pr\b\|def ran\b\|def __call__" -A10 tests/conftest.py; grep -ln 'land = "pr"' tests/*.py; grep -n "PR_READING_NAMES" -A6 tests/test_modules.py; grep -n "PASSES_ON" -A25 tests/test_proposal_lifecycle.py | head -60
Exit: 0
Output:
    343-    # 535: `checkout`, on a machine that didn't propose the change.
    344-    "closing.adopt_proposal": "writes the entry of a proposal made elsewhere, and puts one back",
    345-    "sdlc._elsewhere_proposal": "keeps an entry already at the remote's tip, by its `pushed` alone",
    346-}
    347-ASKED = {"proposals", "proposal_state", "proposal_said", "_undroppable", "_through_pr"}
    348-
    349-
    350-def _reads(module: str, fn: ast.AST) -> bool:
    351-    """Whether a function reads a proposal's state: it calls one of the readers `ASKED` names,
    352-    takes a `proposal` key, or, in close, reads the state it works on (`c.state`)."""
    353-    states = module == "closing" and any(
    354-        isinstance(n, ast.Attribute) and n.attr == "state" and isinstance(n.ctx, ast.Load)
    355-        for n in ast.walk(fn)
    356-    )
    357-    return bool(
    358-        lifecycles.called(fn) & ASKED or "proposal" in lifecycles.keys_read(fn)
    359-        or states or fn.name in ("proposal_state", "proposal_said")
    --
    404:    left = lifecycles.unlisted(lifecycles.found_in_scripts(_reads), READERS, PASSES_ON)
    405-    assert not left, "\n".join(left)

### Call 16

Command:
    git log --oneline -8; git status --short; shasum scripts/*.py scripts/board.html scripts/trackers/*.py | head -30; sed -n 95,150p scripts/board.html; sed -n 170,180p scripts/board.html; grep -n "lifecycle\|def test_board_writes_nothing\|def test_the_board_writes_nothing" tests/test_board.py | head; grep -n "^def _state\b" -A22 tests/test_board.py; sed -n 4935,5005p tests/test_board.py; sed -n 6280,6330p tests/test_board.py; grep -n "copy" scripts/board.html | sed -n 1,40p
Exit: 0
Output:
    1076:    y.command ? copyable(y.command) : null);
    1248:    out.push(h("p", {}, `Rerun /sdlc:close ${number}`), copyable(`/sdlc:close ${number}`));
    1250:    if (d.person_command) out.push(h("p", {}, "Your step, as the deploy printed it:"), copyable(d.person_command));
    1251:    out.push(h("p", {}, "Once you've done it:"), copyable(`sdlc.py deployed ${number}`));
    1252:    if (d.train) out.push(copyable("/sdlc-factory:land"));
    1254:    out.push(h("p", {}, "Once you've done what it says:"), copyable(`sdlc.py deployed ${number}`));
    1255:    if (d.train) out.push(copyable("/sdlc-factory:land"));
    1267:// A command the person can copy (455 R27): marked as one, then its button, an icon its only
    1269:function copyable(command) {
    1271:    h("button", { type: "button", class: "copy", "data-copy": command, "aria-label": "Copy command",
    1272:      title: "Copy command" }, icon("copy", "copy")));
    1277:// has no command, so nothing to copy.
    1291:    r.command ? copyable(r.command) : null);
    1313:      copyable(next.command))
    2023:// A copy button anywhere in the drawer, the register's view or a change's Yours section (457
    2027:  const copy = e.target.closest("[data-copy]");
    2028:  if (!copy) return;
    2030:    copy.setAttribute("aria-label", words);
    2031:    copy.title = words;
    2034:  (navigator.clipboard ? navigator.clipboard.writeText(copy.dataset.copy) : Promise.reject(new Error("no clipboard")))

### Call 17

Command:
    grep -n "def ran" -B4 -A12 tests/conftest.py; sed -n 578,680p tests/conftest.py; sed -n 186,215p tests/test_pull_request.py; grep -n "def _said" -A18 tests/test_pull_request.py; grep -n "pr_fails" -A8 tests/conftest.py | head -30; grep -n "gh.*pr.*list\|\"--head\"" scripts/trackers/github.py; grep -n "def unavailable" -A14 scripts/trackers/github.py; cat .sdlc/work/536-pr-state-on-board-and-status/decisions.md
Exit: 0
Output:
    195-            return "gh isn't installed"
    196-        remotes = subprocess.run(
    197-            ["git", "-C", str(self.home), "remote", "-v"], capture_output=True, encoding="utf-8"
    198-        )
    199-        if "github.com" not in (remotes.stdout if remotes.returncode == 0 else ""):
    200-            return "no remote on github.com"
    201-        return None
    202-
    203-    def ci(self, branch: str, sha: str, timeout: float) -> dict:
    204-        """CI on commit `sha` of `branch`: `{"state", "runs", "why"}`, each run `{name, status,
    205-        conclusion, url}`, by one `gh run list` given `timeout` seconds. Reads the network. A gh
    # Decisions

    - [x] D1 (builder round 1, blocking): Wait for 535-checkout-from-remote before building R13–R18? Recommend waiting: the spec says this change can't be built before 535 lands, and 535 is still being built, uncommitted, in its own worktree. →
      - OPTION: wait for 535 — name it on `depends_on:`, bring the new base into this branch once it closes, then resume me for slices 5 and 6; the finished part waits too, and may conflict with 532, 533 and 535, which edit nearby code
      - OPTION: drop R13–R18 from this change and give them their own — people see their own pull requests' state sooner; teammates' pull requests wait for a later change, and R9, R12 and R22 need rewording because they mention the listing
      - WHY: `sdlc.py checkout`, `status`'s `■ On the remote` section and the rule for what the base has already closed all belong to 535, so building them here would make a second copy to throw away
      - REASON: scope
    - [ ] D2 (builder round 1, finding): 536 was resumed before 535 landed. `main` has gained only 531 and a register entry since this branch began, and has none of 535's `remote_changes()`, `_ended_on_base()` or `cmd_checkout()`. 535's work is
    - [x] R1 (person, direction): 535 has landed and is on this branch now: build R13–R18 and R22's checks.md section on it, as D1's answer said.

### Call 18

Command:
    cat > /tmp/p536_t5.py <<'EOF'
    from pathlib import Path
    p = Path("tests/test_pr_reading.py")
    t = p.read_text(encoding="utf-8")

    t = t.replace('''def _aged(root: Path, seconds: float, name: str = NAME) -> None:
        """Date the cached reading `seconds` before now."""
        path = root / ".git" / CACHE
        data = json.loads(path.read_text(encoding="utf-8"))
        at = datetime.now(UTC) - timedelta(seconds=seconds)
        data["changes"][name]["checked"] = at.isoformat(timespec="seconds")
    ''', '''def _lists(fake) -> int:
        """How often the open pull requests were listed: close's own look at one branch isn't one."""
        return len([c for c in fake.ran("pr", "list") if "--head" not in c])


    def _aged(root: Path, seconds: float) -> None:
        """Date every cached reading, the listing's too, `seconds` before now."""
        path = root / ".git" / CACHE
        data = json.loads(path.read_text(encoding="utf-8"))
        at = datetime.now(UTC) - timedelta(seconds=seconds)
        for one in [*data["changes"].values(), data["listing"]]:
            one["checked"] = at.isoformat(timespec="seconds")
    ''')

    # R4: listings are counted beside the views.
    t = t.replace('''    every = sdlc.pr_reading.PR_EVERY
        assert every == 300
        was = _views(fake)
        first = _line(proposed, capsys, monkeypatch)
        assert first.startswith("in review: ") and _views(fake) == was + 1
        assert _line(proposed, capsys, monkeypatch) == first and _views(fake) == was + 1
    ''', '''    every = sdlc.pr_reading.PR_EVERY
        assert every == 300
        was, lists = _views(fake), _lists(fake)
        first = _line(proposed, capsys, monkeypatch)
        assert first.startswith("in review: ") and _views(fake) == was + 1
        assert _line(proposed, capsys, monkeypatch) == first and _views(fake) == was + 1
        assert _lists(fake) == lists + 1, "and one listing"
    ''')
    t = t.replace('''    for n, seconds in enumerate((every + 1, -3600), 2):
            _aged(proposed, seconds)
            assert _line(proposed, capsys, monkeypatch) == first and _views(fake) == was + n
    ''', '''    assert _lists(fake) == lists + 1
        for n, seconds in enumerate((every + 1, -3600), 2):
            _aged(proposed, seconds)
            assert _line(proposed, capsys, monkeypatch) == first and _views(fake) == was + n
            assert _lists(fake) == lists + n
    ''')

    t = t.replace('''# ---------------------------------------------------------------- the board


    def test_a_poll_never''', '''# ---------------------------------------------------------------- teammates' pull requests

    THEIRS = "012-sort-drafts"
    GOOD = {"latestReviews": [APPROVED], "statusCheckRollup": PASSED}


    def _opened(fake, *theirs: dict) -> None:
        """These pull requests of a teammate's, open beside what is."""
        fake.set(prs=[*fake()["prs"], *theirs])


    def _section(root: Path, capsys, monkeypatch) -> list[str]:
        """`status`'s `■ On the remote`, its count first; [] when it isn't printed."""
        shown = _status(root, capsys, monkeypatch)
        return shown.partition("■ On the remote: ")[2].split("\\n\\n")[0].splitlines()


    def _on_remote(tmp_path: Path, remote: Path, branch: str, subject: str = "Work") -> None:
        """A teammate's `branch` pushed, its tip `subject`: nothing here has fetched it."""
        clone = tmp_path / "theirs"
        if not clone.exists():
            pr._teammate(tmp_path, remote)
        pr._git(clone, "push", "-q", "origin", f"origin/main:refs/heads/{branch}")
        pr._push_theirs(clone, branch, {f"{branch}.txt": "x\\n"}, subject)


    def _folder_here(root: Path, tmp_path: Path, remote: Path) -> None:
        (root / ".sdlc" / "work" / THEIRS).mkdir()


    def _worktree_here(root: Path, tmp_path: Path, remote: Path) -> None:
        pr._git(root, "worktree", "add", "-q", "-b", THEIRS, f".claude/worktrees/{THEIRS}")
        (root / ".claude" / "worktrees" / THEIRS / ".sdlc" / "work" / THEIRS).mkdir()


    def _closed_here(root: Path, tmp_path: Path, remote: Path) -> None:
        pr._git(root, "commit", "-q", "--allow-empty", "-m", f"Close {THEIRS}")


    def _dropped_on_the_remote(root: Path, tmp_path: Path, remote: Path) -> None:
        clone = pr._teammate(tmp_path, remote)
        pr._push_theirs(clone, "main", {"x.txt": "x\\n"}, f"Drop {THEIRS}")
        pr._git(root, "fetch", "-q", "origin", "main")


    def _ends_in_its_close(root: Path, tmp_path: Path, remote: Path) -> None:
        _on_remote(tmp_path, remote, THEIRS, f"Close {THEIRS}")
        pr._git(root, "fetch", "-q", "origin")


    # R13's ways out, each with the branch the pull request is on and whether it is shown.
    WAYS = {
        "a teammate's": (THEIRS, None, True),
        "its tip a Close commit": (THEIRS, _ends_in_its_close, True),
        "not a change's name": ("sort-drafts", None, False),
        "two digits": ("12-sort-drafts", None, False),
        "a folder here": (THEIRS, _folder_here, False),
        "a worktree here": (THEIRS, _worktree_here, False),
        "closed on the base here": (THEIRS, _closed_here, False),
        "dropped on the remote's base": (THEIRS, _dropped_on_the_remote, False),
    }


    @pytest.mark.parametrize("way", WAYS)
    def test_which_pull_requests_are_a_teammate_s(tmp_path, fake, remote, way) -> None:
        """R13: a change's branch, with no folder here and no end on the base branch."""
        branch, prepare, shows = WAYS[way]
        root = pr._repo(tmp_path)
        if prepare:
            prepare(root, tmp_path, remote)
        listing = {"open": [_said_of(_theirs(12, branch, title="Sort", **GOOD))], "more": False}
        got = sdlc.remote_proposals(root, sdlc.load_config(root)[0], listing)
        line = {"change": THEIRS, "title": "Sort", "said": "approved by 1, checks passing",
                "url": "https://github.com/o/r/pull/12", "command": "sdlc.py checkout 012"}  # fmt: skip
        assert got == ([line] if shows else [], None)


    def _said_of(one: dict) -> dict:
        """A listed pull request as the tracker gives it."""
        found = sdlc._tracker_module("github").proposal_of(one)
        return {**found, "branch": one["headRefName"], "title": one["title"]}


    def test_status_shows_each_on_the_remote(
        proposed, tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R14: one line a branch, by number: one fetched here gains its state and link, one never
        fetched is listed too, and one with no pull request stays as it was."""
        for branch in ("014-tag-drafts", THEIRS):
            _on_remote(tmp_path, remote, branch)
        pr._git(proposed, "fetch", "-q", "origin")
        _on_remote(tmp_path, remote, "013-share-drafts")
        _opened(fake, _theirs(12, THEIRS, **GOOD), _theirs(13, "013-share-drafts", mergeable="CONFLICTING"),
                _theirs(15, "topic"))  # fmt: skip
        assert _section(proposed, capsys, monkeypatch) == [
            "3",
            f"    {THEIRS}  approved by 1, checks passing → sdlc.py checkout 012  "
            "https://github.com/o/r/pull/12",
            "    013-share-drafts  in review, conflicts with its base → sdlc.py checkout 013  "
            "https://github.com/o/r/pull/13",
            "    014-tag-drafts → sdlc.py checkout 014",
        ]


    def test_one_is_nobody_s_open_work_here(proposed, fake, capsys, monkeypatch) -> None:
        """R16: `status` is what it is without it, but for its section, and no rule of a change's
        column or needs is asked of it."""
        bare = _status(proposed, capsys, monkeypatch)
        assert "■ On the remote" not in bare
        (proposed / ".git" / CACHE).unlink()
        _opened(fake, _theirs(12, THEIRS, **GOOD))
        asked = []
        for name in ("column", "needs_of"):
            real = getattr(sdlc, name)
            monkeypatch.setattr(sdlc, name, lambda r, real=real: asked.append(r) or real(r))
        shown = _status(proposed, capsys, monkeypatch)
        before, _, rest = shown.partition("\\n■ On the remote: 1\\n")
        assert rest and before + rest.partition("\\n")[2] == bare
        assert asked and {r["id"] for r in asked} == {"001"}


    def test_a_listing_that_can_t_be_read_or_was_cut_says_so(
        proposed, tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R18: in the section, with the reason, what is known of the branches still listed; and R5, a
        failed listing is asked again only once it is `PR_EVERY` old."""
        _on_remote(tmp_path, remote, THEIRS)
        pr._git(proposed, "fetch", "-q", "origin")
        _opened(fake, _theirs(12, THEIRS, **GOOD), _theirs(13, "013-share-drafts"))
        plain = f"    {THEIRS} → sdlc.py checkout 012"
        failed = "    GitHub's open pull requests couldn't be read: boom"
        with monkeypatch.context() as m:
            m.setenv("FAKE_GH_FAIL_PR", "list")
            assert _section(proposed, capsys, m) == ["1", plain, failed]
        was = _lists(fake)
        assert _section(proposed, capsys, monkeypatch) == ["1", plain, failed]
        assert _lists(fake) == was
        _aged(proposed, sdlc.pr_reading.PR_EVERY + 1)
        monkeypatch.setattr(sdlc.pr_reading, "PR_LIMIT", 1)
        cut = "    only the newest 1 of GitHub's open pull requests was read"
        shown = _section(proposed, capsys, monkeypatch)
        assert shown[0] == "2" and shown[-1] == cut and shown[1] == plain, shown
        assert _lists(fake) == was + 1
        # With no branch to list, the section is the reason alone.
        pr._git(proposed, "update-ref", "-d", f"refs/remotes/origin/{THEIRS}")
        (proposed / ".git" / CACHE).unlink()
        monkeypatch.setenv("FAKE_GH_FAIL_PR", "list")
        assert _section(proposed, capsys, monkeypatch) == ["0", failed]


    def test_the_listing_is_read_with_nothing_proposed_here(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R14: a repo with no proposed change of its own still shows a teammate's; and a tracker that
        lists none shows nothing new."""
        root = pr._repo(tmp_path)
        _opened(fake, _theirs(12, THEIRS))
        assert _section(root, capsys, monkeypatch)[0] == "1" and _views(fake) == 0
        (root / ".git" / CACHE).unlink()
        monkeypatch.delattr(sdlc._tracker_module("github").Tracker, "open_proposals")
        assert _section(root, capsys, monkeypatch) == []
        assert not (root / ".git" / CACHE).exists()


    @pytest.mark.parametrize("bad", ["raises", "no listing"])
    def test_a_tracker_s_listing_that_breaks_is_said(tmp_path, fake, capsys, monkeypatch, bad) -> None:
        """R5, R18: its bug is an unread listing with why, never a crash in `status`."""

        def listing(self, base, limit, timeout):
            if bad == "raises":
                raise RuntimeError("no\\n  network")
            return {"open": None}

        monkeypatch.setattr(sdlc._tracker_module("github").Tracker, "open_proposals", listing)
        why = "raised RuntimeError: no network" if bad == "raises" else "gave no listing"
        (_, line) = _section(pr._repo(tmp_path), capsys, monkeypatch)
        assert line.endswith(f"couldn't be read: the tracker's open_proposals() {why}")


    # ---------------------------------------------------------------- the board


    def test_a_poll_never''')

    # R6: the time runs out before the listing too, and it is read next time.
    t = t.replace('''    assert shown.count("once it has merged (not read yet)") == 2, shown
        held.unlink()
    ''', '''    assert shown.count("once it has merged (not read yet)") == 2, shown
        assert "■ On the remote: 0\\n    GitHub's open pull requests aren't read yet\\n" in shown, shown
        assert _lists(fake) == 0
        held.unlink()
    ''')
    t = t.replace('''    assert _views(fake) == was + 3 and shown.count("→ in review: ") == 2, shown
    ''', '''    assert _views(fake) == was + 3 and shown.count("→ in review: ") == 2, shown
        assert _lists(fake) == 1 and "■ On the remote" not in shown
    ''')
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    python3 /tmp/p536_t5.py && uv run --quiet --group dev pytest -q --tb=line -n 4 tests/test_pr_reading.py -k "teammate or remote or listing or nobody or asks_once or shares_one or broken or breaks"
Exit: 1
Output:
    Traceback (most recent call last):
      File "/tmp/p536_t5.py", line 249, in <module>
        p.write_text(t, encoding="utf-8", newline="\n")
    TypeError: write_text() got an unexpected keyword argument 'newline'

### Call 19

Command:
    uv run --quiet python /tmp/p536_t5.py && uv run --quiet --group dev pytest -q --tb=line -n 4 tests/test_pr_reading.py -k "teammate or remote or listing or nobody or asks_once or shares_one or breaks"
Exit: 1
Output:
    E   AttributeError: module 'sdlc_pr' has no attribute 'remote_proposals'. Did you mean: 'release_proposal'?
    <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status/tests/test_pr_reading.py:574: AttributeError: module 'sdlc_pr' has no attribute 'remote_proposals'. Did you mean: 'release_proposal'?
    =========================== short test summary info ============================
    FAILED tests/test_pr_reading.py::test_which_pull_requests_are_a_teammate_s[two digits]
    FAILED tests/test_pr_reading.py::test_which_pull_requests_are_a_teammate_s[a folder here]
    FAILED tests/test_pr_reading.py::test_which_pull_requests_are_a_teammate_s[its tip a Close commit]
    FAILED tests/test_pr_reading.py::test_which_pull_requests_are_a_teammate_s[a worktree here]
    FAILED tests/test_pr_reading.py::test_which_pull_requests_are_a_teammate_s[not a change's name]
    FAILED tests/test_pr_reading.py::test_which_pull_requests_are_a_teammate_s[closed on the base here]
    FAILED tests/test_pr_reading.py::test_which_pull_requests_are_a_teammate_s[dropped on the remote's base]
    FAILED tests/test_pr_reading.py::test_status_asks_once_an_interval - Assertio...
    FAILED tests/test_pr_reading.py::test_a_listing_that_can_t_be_read_or_was_cut_says_so
    FAILED tests/test_pr_reading.py::test_status_shows_each_on_the_remote - Asser...
    FAILED tests/test_pr_reading.py::test_a_tracker_s_listing_that_breaks_is_said[raises]
    FAILED tests/test_pr_reading.py::test_the_listing_is_read_with_nothing_proposed_here
    FAILED tests/test_pr_reading.py::test_one_is_nobody_s_open_work_here - Assert...
    FAILED tests/test_pr_reading.py::test_a_tracker_s_listing_that_breaks_is_said[no listing]
    FAILED tests/test_pr_reading.py::test_every_read_of_a_run_shares_one_limit - ...
    FAILED tests/test_pr_reading.py::test_which_pull_requests_are_a_teammate_s[a teammate's]
    16 failed, 1 passed in 7.24s

### Call 20

Command:
    cat > /tmp/p536_c5.py <<'EOF'
    from pathlib import Path

    def sub(path, pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a[:80])
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")

    sub("tests/test_pr_reading.py", [("pull requests was read\"", "pull requests were read\"")])

    sub("scripts/pr_reading.py", [
    ('''"""pr_reading — what GitHub says of each proposed change's pull request now, for `status` and the
    board.

    Read through the tracker's optional `proposal()`, never by core calling a service, and only where
    `[git] land` is `"pr"` (`reader()`). A proposed change is a shipped one here whose entry in close's
    record, `sdlc.PROPOSALS`, names its pull request. That record stays close's: nothing here writes
    it, and `closing.py` never reads a reading made here, only its own.
    ''', '''"""pr_reading — what GitHub says of each proposed change's pull request now, and which others are
    open into the base branch, for `status` and the board.

    Read through the tracker's optional `proposal()` and `open_proposals()`, never by core calling a
    service, and only where `[git] land` is `"pr"` (`reader()`). A proposed change is a shipped one here
    whose entry in close's record, `sdlc.PROPOSALS`, names its pull request. That record stays close's:
    nothing here writes it, and `closing.py` never reads a reading made here, only its own. The listing
    is one more reading, under the key `LISTING`, of the newest `PR_LIMIT` open into the base; which of
    them are a teammate's change, and what is said of each, is `sdlc.remote_proposals()`'s.
    '''),
    ('''knows, when it was `checked`, and the `reading`. It serves for''',
     '''knows, when it was `checked`, and the `reading`; and for the listing, the `base` it is of, with the
    same two. It serves for'''),
    ('''share `PR_TIMEOUT` seconds, the least recently read first; what it didn't reach stays due, `UNREAD`.
    ''', '''share `PR_TIMEOUT` seconds, the least recently read first, the listing after a change as old; what
    it didn't reach stays due, `UNREAD`.
    '''),
    ('''PR_TIMEOUT = 10  # seconds all the reads of one refresh share
    ''', '''PR_TIMEOUT = 10  # seconds all the reads of one refresh share
    PR_LIMIT = 100  # how many open pull requests the listing asks for, the newest first
    LISTING = "listing"  # its key among the readings: a change's name starts with a digit
    '''),
    ('''def asked(home: Path, names: Iterable[str]) -> dict[str, dict]:
        """The record's entry of each shipped change in `names` whose pull request has a number."""
        entries = sdlc.proposals(home)
        return {n: entries[n] for n in names if (entries.get(n) or {}).get("number") is not None}


    def load(home: Path) -> dict[str, dict]:
        """The cached readings by change; {} with none, or a file that won't read."""
    ''', '''def asked(home: Path, cfg: dict, found, names: Iterable[str]) -> dict[str, dict]:
        """What there is to read, by key: for each shipped change in `names` whose pull request has a
        number, the `number`, `pushed` head and `seen` of its entry in the record; then, where the
        tracker `found` lists them, the listing's `base`."""
        entries = sdlc.proposals(home)
        out = {
            n: {k: entries[n].get(k) for k in ("number", "pushed", "seen")}
            for n in names
            if (entries.get(n) or {}).get("number") is not None
        }
        if cfg["git"]["base"] and hasattr(found, "open_proposals"):
            out[LISTING] = {"base": cfg["git"]["base"]}
        return out


    def load(home: Path) -> dict[str, dict]:
        """The cached readings by key; {} with none, or a file that won't read."""
    '''),
    ('''        found = data["changes"]
    ''', '''        found = {**data["changes"], LISTING: data.get(LISTING)}
    '''),
    ('''    """For each change in `entries`, the newest of the `held` readings of its number and pushed
        head, one dated ahead of now or misshapen left out; no key for a change with none."""
    ''', '''    """For each key in `entries`, the newest of the `held` readings of its number and pushed head,
        or its base branch, one dated ahead of now or misshapen left out; no key for one with none."""
    '''),
    ('''            and (h.get("number"), h.get("pushed")) == (entry["number"], entry.get("pushed"))
    ''', '''            and all(h.get(k) == entry.get(k) for k in ("number", "pushed", "base"))
    '''),
    ('''    """The changes to ask about, the least recently read first: each with no usable reading in
        `held`, or one `PR_EVERY` seconds old."""
    ''', '''    """The keys to ask about, the least recently read first, in `entries`' order where two are
        alike: each with no usable reading in `held`, or one `PR_EVERY` seconds old."""
    '''),
    ('''def _ask(found, number: int, timeout: float) -> dict:
        """The tracker's reading of one pull request, whatever happens in it."""
        try:
            reading = found.proposal(number, timeout=timeout)
        except Exception as e:  # a tracker's bug is an unknown reading, never a crash in status
            return _unknown(f"the tracker's proposal() raised {type(e).__name__}: {e}")
        if not isinstance(reading, dict) or reading.get("state") not in PR_STATES:
            return _unknown("the tracker's proposal() gave no reading")
        return _unknown(reading.get("why")) if reading["state"] == "unknown" else reading
    ''', '''def _ask(found, entry: dict, timeout: float) -> dict:
        """The tracker's reading of one pull request, or its listing of the open ones, `{open, more}`,
        whatever happens in it."""
        call = "open_proposals" if "base" in entry else "proposal"
        try:
            if "base" in entry:
                reading = found.open_proposals(entry["base"], PR_LIMIT, timeout)
            else:
                reading = found.proposal(entry["number"], timeout=timeout)
        except Exception as e:  # a tracker's bug is an unknown reading, never a crash in status
            return _unknown(f"the tracker's {call}() raised {type(e).__name__}: {e}")
        reading = reading if isinstance(reading, dict) else {}
        if "base" in entry:
            if reading.get("why"):
                return _unknown(reading["why"])
            if not isinstance(reading.get("open"), list):
                return _unknown(f"the tracker's {call}() gave no listing")
            return {"open": reading["open"], "more": bool(reading.get("more"))}
        if reading.get("state") not in PR_STATES:
            return _unknown(f"the tracker's {call}() gave no reading")
        return _unknown(reading.get("why")) if reading["state"] == "unknown" else reading
    '''),
    ('''        reading = _unknown(away) if away else _ask(found, entry["number"], left)
            out[name] = {"number": entry["number"], "pushed": entry.get("pushed"),
                         "checked": sdlc._checked_now(), "reading": reading}  # fmt: skip
    ''', '''        reading = _unknown(away) if away else _ask(found, entry, left)
            of = {k: entry[k] for k in ("number", "pushed", "base") if k in entry}
            out[name] = {**of, "checked": sdlc._checked_now(), "reading": reading}
    '''),
    ('''    """The reading to say of a change, given its `entry` in close's record and what is `held` of
        it: `UNREAD` with none, and None, close's own words, when close read it since."""
    ''', '''    """The reading to say of one of `asked()`'s, given its `entry` and what is `held` of it:
        `UNREAD` with none, and None, close's own words, when close read the pull request since."""
    '''),
    ('''    """What `status` says of each change in `names` that is proposed: read again where it is due,
        kept in `PR_CACHE`, and `UNREAD` where the time ran out before it. {} where nothing is read."""
        found = reader(home, cfg)
        entries = asked(home, names) if found else {}
    ''', '''    """What `status` says of each change in `names` that is proposed, and the listing under
        `LISTING`: read again where it is due, kept in `PR_CACHE`, and `UNREAD` where the time ran out
        before it. {} where nothing is read."""
        found = reader(home, cfg)
        entries = asked(home, cfg, found, names) if found else {}
    '''),
    ('''            sdlc._replace_json(where, where / PR_CACHE, {"changes": held})
    ''', '''            changes = {n: h for n, h in held.items() if n != LISTING}
                kept = {"changes": changes, LISTING: held.get(LISTING)}
                sdlc._replace_json(where, where / PR_CACHE, kept)
    '''),
    ])

    sub("scripts/board.py", [('''    entries = reading.asked(home, names) if found else {}
    ''', '''    entries = reading.asked(home, cfg, found, names) if found else {}
    ''')])

    sub("scripts/sdlc.py", [
    ('''def _elsewhere_proposal(home: Path, cfg: dict, name: str, entry: dict)''',
    '''def remote_proposals(
        root: Path, cfg: dict, listing: dict | None
    ) -> tuple[list[dict], str | None]:
        """(each teammate's change whose pull request is open, for `status` and the board, by number:
        `{change, title, said, url, command}`; why some may be missing, or None), from the `listing`
        `pr_reading.py` holds, None where nothing is read. One is a change's when its branch has a
        change's name, no folder here is its own, and the base branch holds no `Close` or `Drop` of it:
        never by its tip, a `Close` commit, which holds no folder. It is no change here, so it is never
        given to `column()` or `needs_of()`. Reads local refs, never the network."""
        if listing is None:
            return [], None
        note = None
        if listing.get("state") == "unknown":
            note = f"GitHub's open pull requests couldn't be read: {listing.get('why')}"
        elif listing.get("state") == "unread":
            note = "GitHub's open pull requests aren't read yet"
        elif listing.get("more"):
            most = pr_reading.PR_LIMIT
            note = f"only the newest {most} of GitHub's open pull requests were read"
        theirs = {p["branch"]: p for p in listing.get("open") or [] if DIR_RE.match(p["branch"] or "")}
        if theirs:
            gone = {d.name for d in change_dirs(root)} | _ended_on_base(main_root(root), cfg)
            theirs = {name: p for name, p in theirs.items() if name not in gone}
        return [
            {"change": name, "title": p["title"], "said": proposal_facts(p), "url": p["url"],
             "command": f"sdlc.py checkout {name.split('-', 1)[0]}"}
            for name, p in sorted(theirs.items(), key=lambda one: (_number(one[0]), one[0]))
        ], note  # fmt: skip


    def _elsewhere_proposal(home: Path, cfg: dict, name: str, entry: dict)'''),
    ('''    # A change whose branch is on the remote with no checkout here (535): left out with none.
        if on_remote := a.get("on_remote"):
            print(f"\\n■ On the remote: {len(on_remote)}")
            for name in on_remote:
                print(f"    {name} → sdlc.py checkout {name.split('-', 1)[0]}")
    ''', '''    # A change whose branch is on the remote with no checkout here (535), with what GitHub says of
        # its pull request when it has one open (536), one never fetched included; and why some may be
        # missing. Left out with neither.
        theirs = {p["change"]: p for p in a.get("remote_proposals") or []}
        on_remote = sorted({*(a.get("on_remote") or []), *theirs}, key=lambda n: (_number(n), n))
        if on_remote or a.get("remote_note"):
            print(f"\\n■ On the remote: {len(on_remote)}")
            for name in on_remote:
                line = f"→ sdlc.py checkout {name.split('-', 1)[0]}"
                p = theirs.get(name)
                print(f"    {name}  {p['said']} {line}  {p['url']}" if p else f"    {name} {line}")
            if a.get("remote_note"):
                print(f"    {a['remote_note']}")
    '''),
    ('''    said_now = pr_reading.for_status(home, cfg, shipped)
    ''', '''    said_now = pr_reading.for_status(home, cfg, shipped)
        listing = said_now.get(pr_reading.LISTING)
        a["remote_proposals"], a["remote_note"] = remote_proposals(root, cfg, listing)
    '''),
    ])
    EOF
    uv run --quiet python /tmp/p536_c5.py && uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_pr_reading.py tests/test_checkout.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 41%]
    ........................................................................ [ 83%]
    ............................                                             [100%]
    172 passed in 58.58s

### Call 21

Command:
    cat > /tmp/p536_c5b.py <<'EOF'
    from pathlib import Path
    def sub(path, pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a[:80])
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")
    t = Path("scripts/pr_reading.py").read_text(encoding="utf-8")
    start, end = t.index('    call = "open_proposals" if'), t.index("def refresh(")
    t = t[:start] + '''    listing = "base" in entry
        call = "open_proposals" if listing else "proposal"
        try:
            if listing:
                got = found.open_proposals(entry["base"], PR_LIMIT, timeout)
            else:
                got = found.proposal(entry["number"], timeout=timeout)
        except Exception as e:  # a tracker's bug is an unknown reading, never a crash in status
            return _unknown(f"the tracker's {call}() raised {type(e).__name__}: {e}")
        got = got if isinstance(got, dict) else {}
        if listing and isinstance(got.get("open"), list) and not got.get("why"):
            return {"open": got["open"], "more": bool(got.get("more"))}
        if not listing and got.get("state") in PR_STATES:
            return got
        return _unknown(got.get("why") or f"the tracker's {call}() gave no reading")


    ''' + t[end:]
    Path("scripts/pr_reading.py").write_text(t, encoding="utf-8", newline="\n")
    sub("scripts/pr_reading.py", [
     ('PR_STATES = ("open", "merged", "closed", "unknown")\n', 'PR_STATES = ("open", "merged", "closed")  # a pull request\'s, when it could be read\n'),
     ('    said = " ".join(str(why or "no reason given").split())\n', '    said = " ".join(str(why).split())\n'),
    ])
    sub("scripts/sdlc.py", [
     ('''    theirs = {p["branch"]: p for p in listing.get("open") or [] if DIR_RE.match(p["branch"] or "")}
    ''', '''    listed = {p.get("branch") or "": p for p in listing.get("open") or []}
        theirs = {name: p for name, p in listed.items() if DIR_RE.match(name)}
    '''),
     ('''        {"change": name, "title": p["title"], "said": proposal_facts(p), "url": p["url"],
    ''', '''        {"change": name, "title": p.get("title"), "said": proposal_facts(p), "url": p.get("url"),
    '''),
    ])
    sub("tests/test_pr_reading.py", [('else "gave no listing"', 'else "gave no reading"')])
    EOF
    uv run --quiet python /tmp/p536_c5b.py && uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_pr_reading.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 76%]
    ......................                                                   [100%]
    94 passed in 28.64s

### Call 22

Command:
    sed -n 600,700p tests/test_board.py; grep -n "land" tests/test_board.py | head -5; sed -n 5930,5990p tests/test_board.py; grep -n "def _run_cards" -A25 tests/test_board.py; grep -n '"a"' tests/test_board.py | head -20; grep -n "clipboard" tests/test_board.py | head
Exit: 0
Output:
    5906-
    5907-
    5908-def _state(*changes: dict, **more: object) -> dict:
    1452:        for a in _nodes(states, "a")
    1536:    _vouch(root, folder, f"build/patch-{k}.ask.md", "BASE-TREE: " + "a" * 40 + "\n")
    2316:        seen["a"] = a
    2324:    return capsys.readouterr().out, seen["a"]
    2959:    links = {_text(a): a["attrs"] for a in _nodes(tree, "a")}
    3002:    assert not _nodes(tree, "a"), "every one of those links is refused"
    4958:    links = [[(a["attrs"]["href"], _text(a)) for a in _nodes(t, "a")] for t in got[1:]]
    4989:    got = _run_page(drive, [{"st": _state(), "a": a} for a in ways])
    6692:    counts = {a["attrs"]["data-col"]: _text(_nodes(a, "span")) for a in _nodes(states, "a")}
    7232:    with (repo / ".git" / records.RECORDS_LEDGER).open("a", encoding="utf-8", newline="\n") as f:
    7270:    _vouch(repo, ready, "build/patch-1.ask.md", "ANSWER: D1\nBASE-TREE: " + "a" * 40 + "\n")
    7297:    with (folder / "decisions.md").open("a", encoding="utf-8") as f:
    7633:        assert link["tag"] == "a" and link["attrs"] == {
    7649:    assert got[0]["tag"] == "a" and got[0]["attrs"] == {
    7733:PATCH_BASE = "BASE-TREE: " + "a" * 40 + "\n"
    2576:      navigator.clipboard = { writeText: async (t) => { copied.push(t); } };
    2578:      delete navigator.clipboard;

### Call 23

Command:
    sed -n 2550,2600p tests/test_board.py; tail -40 tests/test_board.py; sed -n 1735,1790p scripts/board.html
Exit: 0
Output:
      $("dot").className = down ? "live-dot down" : "live-dot on";
    }

    async function poll() {
      try {
        const res = await fetch("/state.json", { cache: "no-store" });
        if (!res.ok) throw new Error(res.status);
        const st = await res.json();
        render(st);
        const line = statusLine(st);
        say(line.text, line.stale);
        $("polled").textContent = new Date().toLocaleTimeString();
      } catch (e) {
        say("the board isn't answering: is `sdlc.py board` still running?", true);
      }
      setTimeout(poll, POLL_MS);
    }

    let open = null;
    // The file the drawer shows: its path, and its text, or null while it loads or when it can't.

### Call 24

Command:
    cat > /tmp/p536_t6.py <<'EOF'
    from pathlib import Path
    def sub(path, pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a[:80])
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")

    sub("tests/test_pr_reading.py", [
    ('''        assert card["proposal"]["said"] == f"waiting on review: {WAIT} (not read yet)"
        held.unlink()
        _settled()
        assert _poll(proposed)["proposal"]["said"] == f"in review: {WAIT}"
    ''', '''        assert card["proposal"]["said"] == f"waiting on review: {WAIT} (not read yet)"
            assert _elsewhere(proposed) == ([], "GitHub's open pull requests aren't read yet")
        held.unlink()
        _settled()
        assert _poll(proposed)["proposal"]["said"] == f"in review: {WAIT}"
        assert _elsewhere(proposed) == ([], None)
    '''),
    ('''def test_twenty_polls_ask_once(proposed, fake, capsys, monkeypatch) -> None:
        """R9: ten at once and ten after make one call; and one `status` made since serves the board."""
        was = _views(fake)
    ''', '''def test_twenty_polls_ask_once(proposed, fake, capsys, monkeypatch) -> None:
        """R9: ten at once and ten after make one call and one listing; and those `status` made since
        serve the board."""
        was, lists = _views(fake), _lists(fake)
    '''),
    ('''    assert _views(fake) == was + 1
        # Its own reading is out of date''', '''    assert _views(fake) == was + 1 and _lists(fake) == lists + 1
        # Its own reading is out of date'''),
    ('''    mine[NAME]["checked"] = old.isoformat(timespec="seconds")
        fake.pr(fake()["prs"][0]["number"], statusCheckRollup=PASSED)
        _line(proposed, capsys, monkeypatch)
        was = _views(fake)
        assert _card(proposed)["proposal"]["said"] == f"in review, checks passing: {WAIT}"
        assert _views(fake) == was
    ''', '''    for key in (NAME, sdlc.pr_reading.LISTING):
            mine[key]["checked"] = old.isoformat(timespec="seconds")
        fake.pr(fake()["prs"][0]["number"], statusCheckRollup=PASSED)
        _opened(fake, _theirs(12, THEIRS))
        _line(proposed, capsys, monkeypatch)
        was, lists = _views(fake), _lists(fake)
        assert _card(proposed)["proposal"]["said"] == f"in review, checks passing: {WAIT}"
        assert [c["change"] for c in _elsewhere(proposed)[0]] == [THEIRS]
        assert _views(fake) == was and _lists(fake) == lists
    '''),
    ('''    before, was = held(), _views(fake)
    ''', '''    before, was, lists = held(), _views(fake), _lists(fake)
    '''),
    ('''    assert _views(fake) == was + 1 and held() == before
    ''', '''    assert _views(fake) == was + 1 and _lists(fake) == lists + 1 and held() == before


    def _elsewhere(root: Path) -> tuple[list[dict], str | None]:
        """What one poll says is on the remote: the teammates' changes, and why some may be missing."""
        code, body, _ = board.route(root, "/state.json")
        assert code == 200
        st = json.loads(body)
        return st["remote_changes"], st["remote_note"]


    def test_the_board_gives_each_teammate_s_change(
        proposed, tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R15: from `status`'s reading and from its own, the same words; R13, one with a folder here
        left out, and one that is only a branch, with no pull request, is `status`'s alone."""
        _on_remote(tmp_path, remote, "014-tag-drafts")
        pr._git(proposed, "fetch", "-q", "origin")
        _opened(fake, _theirs(12, THEIRS, title="Sort the drafts", **GOOD))
        line = {"change": THEIRS, "title": "Sort the drafts", "said": "approved by 1, checks passing",
                "url": "https://github.com/o/r/pull/12", "command": "sdlc.py checkout 012"}  # fmt: skip
        _card(proposed)
        assert _elsewhere(proposed) == ([line], None)
        board._PULLS.clear()
        _status(proposed, capsys, monkeypatch)
        was = _lists(fake)
        assert _elsewhere(proposed) == ([line], None) and _lists(fake) == was


    def test_the_board_counts_none_as_a_change_here(proposed, fake, monkeypatch) -> None:
        """R16: the changes are what they are without it, and no rule of a change's column or needs is
        asked of it."""

        def changes() -> list[dict]:
            found = json.loads(board.route(proposed, "/state.json")[1])["changes"]
            return [{**c, "touched_ago": None, "opened_ago": None} for c in found]

        _card(proposed)
        bare = changes()
        board._PULLS.clear()
        _opened(fake, _theirs(12, THEIRS, **GOOD))
        _card(proposed)
        asked = []
        for name in ("column", "needs_of"):
            real = getattr(sdlc, name)
            monkeypatch.setattr(sdlc, name, lambda r, real=real: asked.append(r) or real(r))
        assert changes() == bare and len(bare) == 1
        assert asked and {r["id"] for r in asked} == {"001"}
        assert len(_elsewhere(proposed)[0]) == 1


    def test_the_board_says_why_some_may_be_missing(proposed, fake, monkeypatch) -> None:
        """R18: a listing that can't be read, and one cut at its limit; R5, one ask for the failed."""
        _opened(fake, _theirs(12, THEIRS), _theirs(13, "topic"))
        was = _lists(fake)
        with monkeypatch.context() as m:
            m.setenv("FAKE_GH_FAIL_PR", "list")
            for _ in range(3):
                _card(proposed)
                failed = "GitHub's open pull requests couldn't be read: boom"
                assert _elsewhere(proposed) == ([], failed)
        assert _lists(fake) == was + 1
        board._PULLS.clear()
        monkeypatch.setattr(sdlc.pr_reading, "PR_LIMIT", 1)
        _card(proposed)
        cut = "only the newest 1 of GitHub's open pull requests were read"
        assert _elsewhere(proposed) == ([], cut)
    '''),
    ('''        assert _card(proposed)["proposal"]["said"] == f"waiting on review: {WAIT}"
        assert len(''', '''        assert _card(proposed)["proposal"]["said"] == f"waiting on review: {WAIT}"
            assert _elsewhere(proposed) == ([], None) and "■ On the remote" not in shown
        assert len('''),
    ])

    t = Path("tests/test_board.py").read_text(encoding="utf-8").rstrip("\n")
    t += '''


    # ---------------------------------------------------------------- 536: teammates' pull requests


    THEIRS = {"change": "012-sort-drafts", "title": "Sort the drafts",
              "said": "approved by 1, checks passing", "url": "https://github.com/o/r/pull/12",
              "command": "sdlc.py checkout 012"}  # fmt: skip


    @needs_node
    def test_the_remote_section_shows_each_teammate_s_pull_request() -> None:
        """536 R15, R18: under the flow, in a section of its own: a card with the title, the state, the
        link and the command, whose button copies it; why some may be missing, with or without a card;
        and no section when there is nothing to say."""
        note = "GitHub's open pull requests couldn't be read: boom"
        states = [
            _state(),
            _state(remote_changes=[THEIRS], remote_note=None),
            _state(remote_changes=[], remote_note=note),
            _state(remote_changes=[], remote_note=None),
        ]
        drive = """
          const drawn = input.map((st) => { render(st); return copyOf($("remote")); });
          render(input[1]);
          const copied = [];
          navigator.clipboard = { writeText: async (t) => { copied.push(t); } };
          $("remote").querySelector("[data-copy]").click();
          await tick();
          const ids = document.body.children.map((n) => n.id);
          return [drawn, copied, $("remote").querySelector("[data-copy]").title,
                  ids.indexOf("remote") - ids.indexOf("board")];
        """
        [none, one, failed, gone], copied, title, after = _run_page(drive, states)
        assert "hidden" in none["attrs"] and "hidden" in gone["attrs"] and after == 1
        assert "hidden" not in one["attrs"] and one["attrs"]["aria-label"] == "On the remote"
        assert _text(_nodes(one, "h2")) == "On the remote"
        [card] = _classed(one, "remote-card")
        for words in ("012-sort-drafts", "Sort the drafts", "approved by 1, checks passing"):
            assert words in _text(card), words
        [link] = _nodes(card, "a")
        assert link["attrs"]["href"] == THEIRS["url"] and _text(link) == "Pull request"
        assert _text(_nodes(card, "code")) == THEIRS["command"] and copied == [THEIRS["command"]]
        assert title == "Copied"
        assert "hidden" not in failed["attrs"] and note in _text(failed)
        assert not _classed(failed, "remote-card")


    @needs_node
    def test_a_teammate_s_title_and_link_are_never_markup() -> None:
        """536 R17: a title holding markup is text, and only an `https://` address is a link."""
        title = "<img src=x onerror=alert(1)>"
        urls = [THEIRS["url"], "javascript:alert(1)", "http://github.com/o/r/pull/12",
                "https:evil", '"><b>', None]  # fmt: skip
        theirs = [{**THEIRS, "title": title, "url": u} for u in urls]
        drive = """render(input); return copyOf($("remote"));"""
        tree = _run_page(drive, _state(remote_changes=theirs, remote_note="<b>cut</b>"))
        assert [a["attrs"]["href"] for a in _nodes(tree, "a")] == [THEIRS["url"]]
        assert _text(tree).count(title) == len(urls) and "<b>cut</b>" in _text(tree)
        assert not _nodes(tree, "img") and not _nodes(tree, "b")


    @needs_node
    def test_the_remote_section_keeps_focus_between_polls() -> None:
        """536 R17: a poll that changes nothing in the section keeps its nodes, so a link in it keeps
        focus, whatever else the poll changes; one that changes a state draws it again."""
        now = _state(remote_changes=[THEIRS], remote_note=None)
        busy = {**now, "changes": [_card("008", "building")], "at": READ_AT + 60}
        failing = {**now, "remote_changes": [{**THEIRS, "said": "in review, checks failing"}]}
        drive = """
          render(input[0]);
          const link = $("remote").querySelector("a");
          link.focus();
          return input.map((st) => { render(st); return document.activeElement === link; });
        """
        assert _run_page(drive, [now, busy, failing]) == [True, True, False]


    @needs_node
    def test_a_teammate_s_change_is_in_no_count() -> None:
        """536 R16: with one shown, the header's open count, each state's, `N in flow` and the board's
        cards are as they are without it."""
        cards = [_card("008", "building"), _card("011", "landing"), _card("009", "needs-you")]
        drive = """
          return input.map((st) => {
            last = "";
            render(st);
            return ["totals", "states", "board"].map((id) => copyOf($(id)));
          });
        """
        bare, shown = _run_page(drive, [_state(*cards),
                                        _state(*cards, remote_changes=[THEIRS])])  # fmt: skip
        assert shown == bare and "2 in flow" in _text(bare[2]) and _text(bare[0]) == "3 open"
    '''
    Path("tests/test_board.py").write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --quiet python /tmp/p536_t6.py && uv run --quiet --group dev pytest -q --tb=line -n 4 tests/test_pr_reading.py tests/test_board.py -k "teammate or remote or poll or ask_once or writes_nothing or nothing_is_read or board_counts or may_be_missing"
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 300.2s, so the command didn't run

### Call 25

Command:
    uv run --quiet python /tmp/p536_t6.py && uv run --quiet --group dev pytest -q --tb=line -n 4 tests/test_pr_reading.py tests/test_board.py -k "teammate or remote or poll or ask_once or writes_nothing or nothing_is_read or board_counts or may_be_missing"
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 301s, so the command didn't run

### Call 26

Command:
    uv run --quiet python /tmp/p536_t6.py && uv run --quiet --group dev pytest -q --tb=line -n 4 tests/test_pr_reading.py tests/test_board.py -k "teammate or remote or poll or ask_once or writes_nothing or nothing_is_read or board_counts or may_be_missing"
Exit: 2
Output:
    <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status/.venv/bin/python: can't open file '/tmp/p536_t6.py': [Errno 2] No such file or directory

### Call 27

Command:
    uv run --quiet python /tmp/p536_t6.py && uv run --quiet --group dev pytest -q --tb=line -n 4 tests/test_pr_reading.py tests/test_board.py -k "teammate or remote or poll or ask_once or writes_nothing or nothing_is_read or board_counts or may_be_missing"
Exit: 1
Output:
    [gw2] darwin -- Python 3.14.11 <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status/.venv/bin/python
    E   KeyError: 'remote_changes'
    <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status/tests/test_pr_reading.py:768: KeyError: 'remote_changes'
    [gw2] darwin -- Python 3.14.11 <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status/.venv/bin/python
    E   KeyError: 'remote_changes'
    <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status/tests/test_pr_reading.py:768: KeyError: 'remote_changes'
    =========================== short test summary info ============================
    FAILED tests/test_pr_reading.py::test_a_poll_never_waits_for_github - KeyErro...
    FAILED tests/test_pr_reading.py::test_twenty_polls_ask_once - KeyError: 'remo...
    FAILED tests/test_pr_reading.py::test_the_board_says_why_some_may_be_missing
    FAILED tests/test_pr_reading.py::test_the_board_gives_each_teammate_s_change
    FAILED tests/test_pr_reading.py::test_nothing_is_read_where_it_isn_t_on[land unset]
    FAILED tests/test_pr_reading.py::test_nothing_is_read_where_it_isn_t_on[no tracker]
    FAILED tests/test_pr_reading.py::test_nothing_is_read_where_it_isn_t_on[the command tracker]
    FAILED tests/test_board.py::test_the_remote_section_shows_each_teammate_s_pull_request
    FAILED tests/test_board.py::test_a_teammate_s_title_and_link_are_never_markup
    FAILED tests/test_board.py::test_the_remote_section_keeps_focus_between_polls
    FAILED tests/test_pr_reading.py::test_the_board_counts_none_as_a_change_here
    FAILED tests/test_pr_reading.py::test_nothing_is_read_where_it_isn_t_on[land local]
    12 failed, 16 passed in 57.11s

### Call 28

Command:
    cat > /tmp/p536_c6.py <<'EOF'
    from pathlib import Path


    def sub(path, pairs):
        p = Path(path)
        t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a[:80])
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")


    sub("scripts/board.py", [
    ('''waits for the network. It is the one call the board makes, and a reload of this file starts that
    memory again.
    ''', '''waits for the network. It is the one call the board makes, and a reload of this file starts that
    memory again. `remote_changes` is each teammate's change open there with no folder here, from the
    same reading's listing (`sdlc.remote_proposals()`), and `remote_note` why some may be missing: a
    card in a section of its own under the flow, never a change.
    '''),
    ('''    _mark_machine_waits(changes, queue)
        return {
    ''', '''    _mark_machine_waits(changes, queue)
        # Teammates' changes (536 R16): never among `changes`, so in no column, count or need.
        listing = pulls.get(sdlc.pr_reading.LISTING)
        remote_changes, remote_note = sdlc.remote_proposals(root, cfg, listing)
        return {
    '''),
    ('''        "deploys": sdlc.deploys_of(home),
        }  # fmt: skip
    ''', '''        "deploys": sdlc.deploys_of(home),
            "remote_changes": remote_changes, "remote_note": remote_note,
        }  # fmt: skip
    '''),
    ('''    """What GitHub says of each proposed change in `names` (536), from what is held now: the newer
        of `status`'s cache and this board's own memory. It never waits:''',
    '''    """What GitHub says of each proposed change in `names` (536), and its listing of the open ones,
        from what is held now: the newer of `status`'s cache and this board's own memory. It never waits:'''),
    ('''# What GitHub said of each proposed change (536), by main checkout, as''',
     '''# What GitHub said of each proposed change and its listing (536), by main checkout, as'''),
    ])

    sub("scripts/board.html", [
    ('''<main class="board" id="board"></main>
    ''', '''<main class="board" id="board"></main>
    <section class="remote" id="remote" aria-label="On the remote" hidden></section>
    '''),
    ('''@media (max-width: 1100px) {
      .flow { grid-template-columns: repeat(3''', '''/* Teammates' pull requests (536), under the flow: each a card that opens nothing, in no count. */
    .remote { padding: 0 16px 16px; }
    .remote .cards { grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); }
    .remote-card {
      background: var(--panel); border: 1px solid var(--line); border-radius: 8px; padding: 10px 12px;
      overflow-wrap: anywhere;
    }
    .remote-card a { color: var(--accent); }
    .remote-note { color: var(--muted); font-size: 12px; margin: 8px 2px 0; }
    @media (max-width: 1100px) {
      .flow { grid-template-columns: repeat(3'''),
    ('''// Why a step waits for the machine (359), in the words''', '''// Teammates' pull requests (536), from `st.remote_changes` and `st.remote_note` alone: a card for
    // each, its title, what GitHub says of it, its link where that is https, and the command that makes
    // its worktree here; then why some may be missing. None with nothing to say. Every node by h().
    function remoteSection(theirs, note) {
      if (!theirs.length && !note) return null;
      return [
        h("div", { class: "col-head" }, h("h2", {}, "On the remote"),
          h("span", { class: "who" }, "Teammates' open pull requests"),
          h("span", { class: "count" }, theirs.length || "")),
        h("div", { class: "cards" }, theirs.map((c) => h("div", { class: "remote-card" },
          h("div", { class: "card-top" }, h("span", { class: "num" }, c.change)),
          h("div", {}, c.title),
          h("div", { class: "meta" }, h("span", {}, c.said),
            /^https:\\/\\//.test(c.url || "") ? h("a", { href: c.url, target: "_blank", rel: "noopener noreferrer" },
              "Pull request") : null),
          copyable(c.command)))),
        note ? h("p", { class: "remote-note" }, note) : null].filter(Boolean);
    }

    // Why a step waits for the machine (359), in the words'''),
    ('''let lastInstructions = "";
    ''', '''let lastInstructions = "";
    let lastRemote = "[[],null]";
    '''),
    ('''  // The register's count, and its view while it is open, follow every poll''', '''  // Its own element, drawn again only when what it holds changes, so a link in it keeps focus.
      const theirs = [st.remote_changes || [], st.remote_note || null];
      if (JSON.stringify(theirs) !== lastRemote) {
        lastRemote = JSON.stringify(theirs);
        const parts = remoteSection(...theirs);
        $("remote").replaceChildren(...(parts || []));
        $("remote").hidden = !parts;
      }
      // The register's count, and its view while it is open, follow every poll'''),
    ('''// A copy button anywhere in the drawer, the register's view or a change's Yours section''',
     '''// A copy button anywhere in the drawer or On the remote, the register's view or a change's Yours section'''),
    ])
    EOF
    uv run --quiet python /tmp/p536_c6.py; grep -n "A copy button anywhere" -A16 scripts/board.html
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 29

Command:
    uv run --quiet python /tmp/p536_c6.py; grep -n "A copy button anywhere" -A16 scripts/board.html
Exit: 0
Output:
    2062:// A copy button anywhere in the drawer, the register's view or a change's Yours section (457
    2063-// R12), copies its command; its feedback goes to its label and title and the drawer's live
    2064-// region, its icon kept (455 R27).
    2065-$("drawer").addEventListener("click", (e) => {
    2066-  const copy = e.target.closest("[data-copy]");
    2067-  if (!copy) return;
    2068-  const said = (words) => {
    2069-    copy.setAttribute("aria-label", words);
    2070-    copy.title = words;
    2071-    $("d-live").textContent = words;
    2072-  };
    2073-  (navigator.clipboard ? navigator.clipboard.writeText(copy.dataset.copy) : Promise.reject(new Error("no clipboard")))
    2074-    .then(() => said("Copied"), () => said("Copy failed"));
    2075-});
    2076-$("d-raw").addEventListener("click", () => { raw = !raw; paint(); });
    2077-$("d-close").addEventListener("click", closeDrawer);
    2078-$("scrim").addEventListener("click", closeDrawer);

### Call 30

Command:
    cat > /tmp/p536_c7.py <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.html"); t = p.read_text(encoding="utf-8")
    a = t.index("// A copy button anywhere in the drawer"); b = t.index('$("d-raw").addEventListener("click"')
    t = t[:a] + '''// A copy button anywhere in the drawer, the register's view or a change's Yours section (457
    // R12), or On the remote (536), copies its command; its feedback goes to its label and title and
    // the drawer's live region, its icon kept (455 R27).
    function copyFrom(e) {
      const copy = e.target.closest("[data-copy]");
      if (!copy) return;
      const said = (words) => {
        copy.setAttribute("aria-label", words);
        copy.title = words;
        $("d-live").textContent = words;
      };
      (navigator.clipboard ? navigator.clipboard.writeText(copy.dataset.copy) : Promise.reject(new Error("no clipboard")))
        .then(() => said("Copied"), () => said("Copy failed"));
    }
    for (const id of ["drawer", "remote"]) $(id).addEventListener("click", copyFrom);
    ''' + t[b:]
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --quiet python /tmp/p536_c7.py && uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_pr_reading.py tests/test_board.py tests/test_checkout.py tests/test_pull_request.py
Exit: 0
Output:
    bringing up nodes...

    .ss...s.sssssssss..s.........................s.......................... [  5%]
    .................s...s.s.....sss..s........sssssssss..s..ss.........ss.. [ 11%]
    ...s..........ss..............ss......sss.ssssss..s................sssss [ 17%]
    .ss..s......sss...s.....sss..s....sss..s...sss..s..sss..s..ss..s..s..... [ 23%]
    ........................................................................ [ 29%]
    ...............................sss.........ss........................... [ 35%]
    ........................................................................ [ 41%]
    ........................................................................ [ 47%]
    ........................................................................ [ 53%]
    ........................................................................ [ 59%]
    ........................................................................ [ 65%]
    ........................................................................ [ 71%]
    ........................................................................ [ 77%]
    ........................................................................ [ 83%]
    ........................................................................ [ 89%]
    ........................................s............................... [ 95%]
    ..........................................................               [100%]
    1122 passed, 88 skipped in 224.75s (0:03:44)

### Call 31

Command:
    git diff AGENTS.md docs skills; sed -n 1205,1250p docs/REFERENCE.md; grep -n "board" docs/REFERENCE.md | grep -n "never\|asks\|GitHub\|network\|section\|Autopilot\|Machine" ; sed -n 55,110p skills/status/SKILL.md; grep -n "On the remote\|status\b.*board" docs/FEATURES.md | cut -c1-600
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 32

Command:
    git diff AGENTS.md docs skills; sed -n 1205,1250p docs/REFERENCE.md; sed -n 55,110p skills/status/SKILL.md; grep -n "proposed change\`\|On the remote" docs/FEATURES.md | cut -c1-900; grep -n "open_proposals" -B2 -A6 docs/CONTRIBUTING.md; grep -n "gate_queue\|under the flow\|register.*board\|page puts" docs/REFERENCE.md | head
Exit: 0
Output:
    -`sys.path`.
    +`upstream.py`, `pull_review.py`, `pr_reading.py`, `metrics.py`, `indicators.py`, `run_records.py`
    +and the trackers are loaded by path, never imported: `uv run --script` and the tests put different
    +directories on `sys.path`.
     `retro.py`, `board.py`, `closing.py`, `updates.py` (the update check), `ci_reading.py` (the base
    -branch's CI), `upstream.py` (a bug filed on the plugin's repo) and `pull_review.py` (a teammate's
    -pull request, reviewed) are bound to a live view of `sdlc.py`'s globals and call what they share as
    -`sdlc.<name>`, so a test's stand-in reaches them;
    +branch's CI), `pr_reading.py` (a proposed change's pull request as GitHub has it), `upstream.py` (a
    +bug filed on the plugin's repo) and `pull_review.py` (a teammate's pull request, reviewed) are bound
    +to a live view of `sdlc.py`'s globals and call what they share as `sdlc.<name>`, so a test's
    +stand-in reaches them;
     `board.py` loads only when `board` runs. The factory's `landing.py`, `train.py` and
     `patch_round.py` are bound the same way to `factory.py`'s, as `factory.<name>`, and reach each
     other through it (`factory.train.<name>`). `metrics.py`, `indicators.py` and `run_records.py`
    @@ -194,17 +195,18 @@ yes naming each (`_read_fixups()`, `_folded()`), so the pull request keeps its o
     rewritten branch, a merge or anything in or replacing `work_rel()` is refused. While it waits, the
     `Close` commit is only on the remote branch and under `PROPOSED_REF`, never on the local branch,
    ...
    </persisted-output>

### Call 33

Command:
    uv run --quiet python /tmp/p536_d.py && awk '/^```sh$/{f=1;next}/^```$/{f=0}f' .sdlc/work/536-pr-state-on-board-and-status/checks.md > /tmp/p536_check.sh && sh /tmp/p536_check.sh; echo "exit $?"; git stash list >/dev/null; mkdir -p /tmp/p536_base && git archive 24055f1d docs AGENTS.md skills | tar -x -C /tmp/p536_base && (cd /tmp/p536_base && sh /tmp/p536_check.sh); echo "on the base: exit $?"; grep -n "read_checks\|def acceptance" scripts/sdlc.py | head; grep -rn "never the tracker\|never ask GitHub\|no network call\|makes no network" AGENTS.md docs skills scripts plugins/factory/README.md | head; awk 'length > 100' AGENTS.md skills/status/SKILL.md scripts/pr_reading.py | head
Exit: 0
Output:
    exit 0
    docs/REFERENCE.md still says: never ask GitHub
    on the base: exit 1
    1966:def acceptance(folder: Path) -> dict:
    docs/CONTRIBUTING.md:485:whenever the tracker has `mark()`, with or without `intake()`, calling `mark()`, `open_marks()`,
    stages (intent → spec → plan → build → ship → close), with a person's approval at every stage
    factory`, the hand gate and `status`'s `■ Factory: enabled` (its skill's `factory.md`). `factory.py`
    description: Report the current state of this repo's change pipeline (.sdlc/work/ — what's open, at what stage, what's stalled) and give the person's next steps, numbered, each with the command to run. Use when the human asks what's in the
    Stage-agnostic read of `.sdlc/work/`, per the repo's change process. Answers two questions and stops:
    **Do not read the process doc, the review, `.sdlc/work/inbox.md`, or any `intent.md`/`spec.md`/`plan.md`**
    — not "for context", not "to be thorough". Step 1 is the whole input, but for Step 4 and, where Step 1
    under `■ Needs you` or `■ Stalled`: what waits on them waits however lately it was touched. A factory
    run its supervisor stopped reads `· stopped, touched 12m ago`, with a `⚠` line per problem and a `→`
    for one with a pull request), and a factory landing in flight. While a patch round runs on a put-back
    **`■ On the remote`, when it shows, comes after that**: each change whose branch is on the remote with

### Call 34

Command:
    cat > /tmp/p536_e.py <<'EOF'
    from pathlib import Path
    def sub(path, pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a[:80])
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")
    sub("AGENTS.md", [
    ('''GitHub says now (`proposal_said()`), read through the tracker at most once in `PR_EVERY`
    (`scripts/pr_reading.py`). Close writes it, and one command beside it: `sdlc.py checkout`, which
    makes a change's worktree on another machine from its remote branch (`cmd_checkout()`), rebuilds it
    from the `Close` commit there (`proposed_entry()`, `adopt_proposal()`), never with the pull
    request's number, so the first close on that machine asks. `Sdlc-LandedVia` says how many commits to
    count back from the `Close` (`_change_base()`), whose author date is the proposal's day
    (`measured_at`). One yes covers the later runs unless what it named changed: the script words the
    question and says `asks` (`_covered()`, `_question()`), and a run records or runs only the deploy
    and cleanup a yes named (`_agreed()`, by the key `--approved` carries). It never finishes over
    commits the pull request merged without (`_unmerged()`). The factory lands nothing this way
    (`pr_mode_refusal()`). REFERENCE.md, *Landing through a pull request*; `closing.py`'s docstring.
    ''', '''GitHub says now (`proposal_said()`), read through the tracker at most once in `PR_EVERY`
    (`scripts/pr_reading.py`), and list teammates' open ones, never as changes here
    (`remote_proposals()`). Close writes it, and one command beside it: `sdlc.py checkout`, which makes
    a change's worktree on another machine from its remote branch (`cmd_checkout()`), rebuilds it from
    the `Close` commit there (`proposed_entry()`, `adopt_proposal()`), never with the pull request's
    number, so the first close on that machine asks. `Sdlc-LandedVia` says how many commits to count
    back from the `Close` (`_change_base()`), whose author date is the proposal's day (`measured_at`).
    One yes covers the later runs unless what it named changed: the script words the question and says
    `asks` (`_covered()`, `_question()`), and a run records or runs only the deploy and cleanup a yes
    named (`_agreed()`, by the key `--approved` carries). It never finishes over commits the pull
    request merged without (`_unmerged()`). The factory lands nothing this way (`pr_mode_refusal()`).
    REFERENCE.md, *Landing through a pull request*; `closing.py`'s docstring.
    '''),
    ('''per tip, and for each pull request once in `PR_EVERY`;''', '''per tip, and for each pull request and the list of open ones once in `PR_EVERY`;'''),
    ])
    sub("tests/test_modules.py", [('''    "_unknown", "PR_CACHE", "PR_EVERY", "PR_TIMEOUT", "PR_STATES", "WHY_MAX", "UNREAD",
    ''', '''    "_unknown", "PR_CACHE", "PR_EVERY", "PR_TIMEOUT", "PR_LIMIT", "PR_STATES", "LISTING",
        "WHY_MAX", "UNREAD",
    ''')])
    W = ".sdlc/work/536-pr-state-on-board-and-status/plan.md"
    sub(W, [
    ('''**Two parts.** 535-checkout-from-remote isn't on the base branch. R1–R12 don't rest on it, and are
    built first (slices 1–4). R13–R18 do: `sdlc.py checkout`, `status`'s `■ On the remote`, and the rule
    for what the base holds no `Close` or `Drop` of (`_ended_on_base()`) are all 535's, and a second
    copy of them here would be thrown away. Slices 5 and 6 wait for it (D1: wait for 535, now on
    `depends_on:`). They start once 535 has closed and this branch holds the base that has it.
    ''', '''**Two parts.** R1–R12 don't rest on 535-checkout-from-remote, and were built first (slices 1–4).
    R13–R18 do: `sdlc.py checkout`, `status`'s `■ On the remote`, and the rule for what the base holds no
    `Close` or `Drop` of (`_ended_on_base()`) are all 535's. Slices 5 and 6 waited for it (D1), and are
    built on it now that it has closed and this branch holds the base that has it (R1, the person's).
    '''),
    ('''Slices 5 and 6: `scripts/pr_reading.py` (the listing's entry), `scripts/sdlc.py` (535's section),
    `scripts/board.py`, `scripts/board.html`, `tests/test_board.py`.
    ''', '''Slices 5 and 6: `scripts/pr_reading.py` (`PR_LIMIT`, and the listing as one more reading, under
    `LISTING`), `scripts/sdlc.py` (`remote_proposals()`, the one rule and words `status` and the board
    share, and 535's section), `scripts/board.py` (`remote_changes`, `remote_note`),
    `scripts/board.html` (`remoteSection()`; the drawer's copy handler, now shared),
    `tests/test_board.py`, `checks.md`.
    '''),
    ('''5. **After 535: `status`'s remote lines**''', '''5. **`status`'s remote lines**'''),
    ('''6. **After 535: the board's section**''', '''6. **The board's section**'''),
    ('''  *Always: say when a reading is unknown*.
    ''', '''  *Always: say when a reading is unknown*. The listing's section says the same.
    - The listing is asked after a change's own pull request that is as old, so a slow GitHub costs the
      person's own state last. It is read where nothing is proposed here too.
    - `/state.json` has `remote_note` beside `remote_changes`: R15 fixes what each of those holds, and
      R18's reason is of the list, not of one change.
    '''),
    ('''- R13–R18: with slices 5 and 6. R22: `checks.md`, *The docs say GitHub is read*, whole with slice 6.
    ''', '''- R13: a row for each way out, and one whose tip is its `Close`. R14: a branch fetched with a pull
      request, one never fetched, one with none; 535's `tests/test_checkout.py`, unedited. R15, R17: the
      page's section under node. R16: `status`, `/state.json` and the page's counts with and without
      one, and what `column()` and `needs_of()` are given. R18: a failed listing and a cut one, in both.
    - R22: `checks.md`, *The docs say GitHub is read*.
    '''),
    ])
    EOF
    uv run --quiet python /tmp/p536_e.py && uv run --quiet --group dev ruff format scripts tests/test_pr_reading.py tests/test_board.py tests/test_modules.py && uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check . && git diff --stat && uv run --quiet --script scripts/sdlc.py accept 536; echo "exit $?"
Exit: 0
Output:
    1 file reformatted, 16 files left unchanged
    E501 Line too long (104 > 100)
       --> tests/test_pr_reading.py:595:101
        |
    593 |     pr._git(proposed, "fetch", "-q", "origin")
    594 |     _on_remote(tmp_path, remote, "013-share-drafts")
    595 |     _opened(fake, _theirs(12, THEIRS, **GOOD), _theirs(13, "013-share-drafts", mergeable="CONFLICTING"),
        |                                                                                                     ^^^^
    596 |             _theirs(15, "topic"))  # fmt: skip
    597 |     assert _section(proposed, capsys, monkeypatch) == [
        |

    Found 1 error.
    exit 1
    [This command modified 3 files you've previously read: scripts/sdlc.py, AGENTS.md, .sdlc/work/536-pr-state-on-board-and-status/plan.md. Call Read before editing.]

### Call 35

Command:
    cat > /tmp/p536_f.py <<'EOF'
    from pathlib import Path
    p = Path("tests/test_pr_reading.py"); t = p.read_text(encoding="utf-8")
    a = '''    _opened(fake, _theirs(12, THEIRS, **GOOD), _theirs(13, "013-share-drafts", mergeable="CONFLICTING"),
                _theirs(15, "topic"))  # fmt: skip
    '''
    assert t.count(a) == 1
    t = t.replace(a, '''    clashing = _theirs(13, "013-share-drafts", mergeable="CONFLICTING")
        _opened(fake, _theirs(12, THEIRS, **GOOD), clashing, _theirs(15, "topic"))
    ''')
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --quiet python /tmp/p536_f.py; uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check . ; git diff --stat; uv run --quiet --script scripts/sdlc.py accept 536; echo "exit $?"; awk 'length > 100 {print FILENAME": "FNR}' AGENTS.md; grep -n "reaches the tracker for CI" -A8 AGENTS.md
Exit: 0
Output:
      "passed": true,
      "timed_out": false,
      "base": "24055f1d35efedd51da3fe8370730d6150eb7478",
      "problems": [],
      "warnings": []
    }
    exit 0
    AGENTS.md: 12
    AGENTS.md: 342
    AGENTS.md: 397
    341:only the update cache (`update_nudge()`), and reaches the tracker for CI at most once in `CI_EVERY`
    342-per tip, and for each pull request and the list of open ones once in `PR_EVERY`; a copy read in place (`in_place()`, its root
    343-has `.git`) is never checked or told. `update` writes and reaches the network, so it is not in
    344-`READ_ONLY`. `/sdlc:update` runs the `claude plugin` steps the script lists behind its WAIT, and
    345-setup stops on `update --installed`'s `restart_first`. REFERENCE.md, *After an update*.
    346-
    347-**Output checks: `artifact_gaps()`.** A plain request is the person's consent to the step it
    348-names, so no hook stands between a model and a skill's step; the script checks what a step
    349-publishes or commits instead, wherever it was written. `sync`, `ship` and `close` (before its
    [This command modified 1 file you've previously read: tests/test_pr_reading.py. Call Read before editing.]

### Call 36

Command:
    cat > /tmp/p536_g.py <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text(encoding="utf-8")
    a = '''per tip, and for each pull request and the list of open ones once in `PR_EVERY`; a copy read in place (`in_place()`, its root
    has `.git`) is never checked or told. `update` writes and reaches the network, so it is not in
    `READ_ONLY`. `/sdlc:update` runs the `claude plugin` steps the script lists behind its WAIT, and
    setup stops on `update --installed`'s `restart_first`. REFERENCE.md, *After an update*.
    '''
    assert t.count(a) == 1
    t = t.replace(a, '''per tip, and for each pull request and the list of open ones once in `PR_EVERY`; a copy read in
    place (`in_place()`, its root has `.git`) is never checked or told. `update` writes and reaches the
    network, so it is not in `READ_ONLY`. `/sdlc:update` runs the `claude plugin` steps the script lists
    behind its WAIT, and setup stops on `update --installed`'s `restart_first`. REFERENCE.md, *After an
    update*.
    ''')
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --quiet python /tmp/p536_g.py; git show HEAD:AGENTS.md | awk 'length > 100 {print FNR}'; awk 'length > 100 {print FNR}' AGENTS.md; git diff scripts/sdlc.py | sed -n 1,75p; uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_modules.py tests/test_sdlc.py tests/test_proposal_lifecycle.py tests/test_skills.py tests/test_feature_map.py tests/test_windows.py tests/test_defaults.py tests/test_nothing_local.py
Exit: 1
Output:
    ........................................................................ [ 68%]
    ........................................................................ [ 73%]
    ........................................................................ [ 77%]
    ........................................................................ [ 81%]
    ........................................................................ [ 85%]
    ........................................................................ [ 90%]
    ........................................................................ [ 94%]
    ........................................................................ [ 98%]
    ...................                                                      [100%]
    =================================== FAILURES ===================================
    ___________________ test_agents_md_architecture_stays_a_map ____________________
    [gw1] darwin -- Python 3.14.11 <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status/.venv/bin/python
    tests/test_feature_map.py:393: in test_agents_md_architecture_stays_a_map
        assert len(section) <= MAP_LINES, f"Architecture runs to {len(section)} lines, past {MAP_LINES}"
    E   AssertionError: Architecture runs to 401 lines, past 400
    E   assert 401 <= 400
    E    +  where 401 = len(['## Architecture', '', "This is the map: the boundaries, and the rules no one function shows. Each rule's detail is s... named function's", 'docstring for the rest. Change a rule there; change this map only when it
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_architecture_stays_a_map - A...
    1 failed, 1674 passed in 74.02s (0:01:14)

### Call 37

Command:
    cat > /tmp/p536_g.py <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md"); t = p.read_text(encoding="utf-8")
    a = t.index("per tip, and for each pull request and the list"); b = t.index("**Output checks: `artifact_gaps()`.**")
    t = t[:a] + '''per tip, and for pull requests, and their list, once in `PR_EVERY`; a copy read in place
    (`in_place()`, its root has `.git`) is never checked or told. `update` writes and reaches the
    network, so it is not in `READ_ONLY`. `/sdlc:update` runs the `claude plugin` steps the script lists
    behind its WAIT, and setup stops on `update --installed`'s `restart_first`. REFERENCE.md, *After an
    update*.

    ''' + t[b:]
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    sed -i.bak -n p /dev/null 2>/dev/null; uv run --quiet python /tmp/p536_g.py; sed -n 196,215p AGENTS.md; sed -n 322,346p AGENTS.md
Exit: 0
Output:
    reading, `sdlc-ci.json` (`CI_CACHE`, `base_ci()`, which `status` and `preflight` write), each
    proposed change's pull request as GitHub has it, `sdlc-pull-requests.json` (`PR_CACHE`, which
    `status` writes and the board only reads), and ship's
    marker of the step a ship by hand is at, `sdlc-ship.<NNN-slug>.json` (`SHIP_MARKER`, written by
    `base`, `resolve`, `preflight`, `accept` and `findings` only with `--shipping`, removed by `ship`,
    read by `shipping_of()` for the board and `status`, and holding ship's review rounds, which
    `findings --shipping` records and `preflight --fixes` and the question read, `review_rounds_of()`),
    are the four writes made with no WAIT outside the ten above, since each is state like the main
    lock, not an artifact, and dirties no checkout; on a deep diff a round also keeps each path's
    content as an unreferenced blob (`hash-object -w`), which `git gc` prunes. The factory makes one
    more write of that kind: `land-check --asking`, run once in the land skill's Step 2, records what
    that question shows in the git common dir (`LAND_SHOWN`, `write_shown()`, 510), so the next question
    leads with what changed; it is refused in an agent's session and under autopilot. `status` reads
    only the update cache (`update_nudge()`), and reaches the tracker for CI at most once in `CI_EVERY`
    per tip, and for pull requests, and their list, once in `PR_EVERY`; a copy read in place
    (`in_place()`, its root has `.git`) is never checked or told. `update` writes and reaches the
    network, so it is not in `READ_ONLY`. `/sdlc:update` runs the `claude plugin` steps the script lists
    behind its WAIT, and setup stops on `update --installed`'s `restart_first`. REFERENCE.md, *After an
    update*.
    [This command modified 1 file you've previously read: AGENTS.md. Call Read before editing.]

### Call 38

Command:
    cat > /tmp/p536_g.py <<'EOF'
    from pathlib import Path
    import textwrap
    p = Path("AGENTS.md"); t = p.read_text(encoding="utf-8")
    a = t.index("per tip, and for pull requests, and their list,"); b = t.index("**Output checks: `artifact_gaps()`.**")
    body = " ".join(t[a:b].split()).replace("for pull requests, and their list, once in", "for pull requests once in")
    wrapped = textwrap.fill(body, 100, break_long_words=False, break_on_hyphens=False)
    t = t[:a] + wrapped + "\n\n" + t[b:]
    p.write_text(t, encoding="utf-8", newline="\n")
    print(wrapped)
    EOF
    uv run --quiet python /tmp/p536_g.py; uv run --quiet --group dev pytest -q --tb=short tests/test_feature_map.py; rm -f /tmp/p536.sums; shasum scripts/*.py scripts/board.html scripts/trackers/*.py > /tmp/p536.sums; grep -n "for name, p in theirs.items() if name not in gone\|gone = {d.name\|DIR_RE.match(name)}\|if on_remote or a.get\|a\[\"remote_proposals\"\], a\|\[\"remote_note\"\]" scripts/sdlc.py; grep -n "remote_changes, \|\"remote_changes\"" scripts/board.py
Exit: 0
Output:
    per tip, and for pull requests once in `PR_EVERY`; a copy read in place (`in_place()`, its root has
    `.git`) is never checked or told. `update` writes and reaches the network, so it is not in
    `READ_ONLY`. `/sdlc:update` runs the `claude plugin` steps the script lists behind its WAIT, and
    setup stops on `update --installed`'s `restart_first`. REFERENCE.md, *After an update*.
    ...............                                                          [100%]
    15 passed in 3.96s
    3344:    theirs = {name: p for name, p in listed.items() if DIR_RE.match(name)}
    3346:        gone = {d.name for d in change_dirs(root)} | _ended_on_base(main_root(root), cfg)
    3347:        theirs = {name: p for name, p in theirs.items() if name not in gone}
    15025:    if on_remote or a.get("remote_note"):
    15433:    a["remote_proposals"], a["remote_note"] = remote_proposals(root, cfg, listing)
    195:    remote_changes, remote_note = sdlc.remote_proposals(root, cfg, listing)
    207:        "remote_changes": remote_changes, "remote_note": remote_note,

### Call 39

Command:
    sed -n 160,212p scripts/board.py; grep -n "remoteKey\|https:.*c.url\|c.title)" scripts/board.html; grep -n "def refresh" -A25 scripts/pr_reading.py; grep -n "def due" -A10 scripts/pr_reading.py
Exit: 0
Output:
    176-        reading = _unknown(away) if away else _ask(found, entry, left)
    177-        of = {k: entry[k] for k in ("number", "pushed", "base") if k in entry}
    178-        out[name] = {**of, "checked": sdlc._checked_now(), "reading": reading}
    179-    return out
    180-
    181-
    182-def shown(entry: dict, held: dict | None) -> dict | None:
    183-    """The reading to say of one of `asked()`'s, given its `entry` and what is `held` of it:
    184-    `UNREAD` with none, and None, close's own words, when close read the pull request since."""
    124:def due(entries: dict[str, dict], held: dict[str, dict]) -> list[str]:
    125-    """The keys to ask about, the least recently read first, in `entries`' order where two are
    126-    alike: each with no usable reading in `held`, or one `PR_EVERY` seconds old."""
    127-    usable = newest(entries, held)
    128-    now = datetime.now(UTC).timestamp()
    129-    at = {name: _at(usable[name]["checked"]) if name in usable else 0 for name in entries}
    130-    return sorted((n for n in entries if now - at[n] >= PR_EVERY), key=at.get)
    131-
    132-
    133-def _unknown(why: object) -> dict:
    134-    """A reading that couldn't be made, with why on one cut line."""

### Call 40

Command:
    uv run --quiet --group dev pytest -q --tb=line -n 4 tests/test_pr_reading.py tests/test_board.py -k "are_a_teammate_s or each_on_the_remote or was_cut or never_markup or remote_section_shows" 2>&1 | grep -E "^E  |^FAILED|passed|failed"
Exit: 0
Output:
    E   AssertionError: assert ([{'change': ..., ...}], None) == ([], None)
    E   AssertionError: assert ([{'change': ..., ...}], None) == ([], None)
    E   assert ['https://git...vil', '"><b>'] == ['https://git.../o/r/pull/12']
    E   RuntimeError: [stdin]:1727
    E   AssertionError: assert ['4', '    01...checkout 014'] == ['3', '    01...checkout 014']
    E   assert [] == ['0', "    Gi...e read: boom"]
    FAILED tests/test_pr_reading.py::test_which_pull_requests_are_a_teammate_s[closed on the base here]
    FAILED tests/test_pr_reading.py::test_which_pull_requests_are_a_teammate_s[dropped on the remote's base]
    FAILED tests/test_board.py::test_a_teammate_s_title_and_link_are_never_markup
    FAILED tests/test_board.py::test_the_remote_section_shows_each_teammate_s_pull_request
    FAILED tests/test_pr_reading.py::test_status_shows_each_on_the_remote - Asser...
    FAILED tests/test_pr_reading.py::test_a_listing_that_can_t_be_read_or_was_cut_says_so
    6 failed, 6 passed in 4.19s

### Call 41

Command:
    uv run --quiet --group dev pytest -q --tb=line -n 4 tests/test_pr_reading.py tests/test_board.py -k "are_a_teammate_s or keeps_focus or in_no_count or remote_section_shows or board_gives or may_be_missing" 2>&1 | grep -E "^E  |^FAILED|passed|failed"
Exit: 0
Output:
    E   AssertionError: assert ([{'change': ..., ...}], None) == ([], None)
    E   AssertionError: assert ([{'change': ..., ...}], None) == ([], None)
    E   assert [False, False, False] == [True, True, False]
    E   AssertionError: Sort the drafts
    E   assert ([], None) == ([], "GitHub'...e read: boom")
    E   AssertionError: assert ([], None) == ([{'change': ..., ...}], None)
    E   AssertionError: assert ([{'tag': 'spa...': [...]}]}]}] == [{'tag': 'spa...': [...]}]}]}]
    FAILED tests/test_pr_reading.py::test_which_pull_requests_are_a_teammate_s[a folder here]
    FAILED tests/test_pr_reading.py::test_which_pull_requests_are_a_teammate_s[a worktree here]
    FAILED tests/test_board.py::test_the_remote_section_keeps_focus_between_polls
    FAILED tests/test_board.py::test_the_remote_section_shows_each_teammate_s_pull_request
    FAILED tests/test_pr_reading.py::test_the_board_says_why_some_may_be_missing
    FAILED tests/test_pr_reading.py::test_the_board_gives_each_teammate_s_change
    FAILED tests/test_board.py::test_a_teammate_s_change_is_in_no_count - Asserti...
    7 failed, 6 passed in 4.95s

### Call 42

Command:
    uv run --quiet --group dev pytest -q --tb=line -n 4 tests/test_pr_reading.py -k "are_a_teammate_s or nobody_s or counts_none or asks_once or ask_once or shares_one or may_be_missing or was_cut" 2>&1 | grep -E "^E  |^FAILED|passed|failed"
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 43

Command:
    shasum -c /tmp/p536.sums; git status --short
Exit: 0
Output:
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/board.html
     M scripts/board.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M skills/close/SKILL.md
     M skills/status/SKILL.md
     M tests/conftest.py
     M tests/test_board.py
     M tests/test_modules.py
     M tests/test_proposal_lifecycle.py
     M tests/test_pull_request.py
     M tests/test_sdlc.py
     M tests/test_windows.py
     M tests/test_work_folder.py
    ?? .sdlc/work/536-pr-state-on-board-and-status/
    ?? scripts/pr_reading.py
    ?? tests/test_pr_reading.py

### Call 44

Command:
    uv run --quiet --group dev pytest -q --tb=line -n 4 tests/test_pr_reading.py -k "are_a_teammate_s or nobody_s or counts_none or asks_once or ask_once or shares_one or may_be_missing or was_cut" 2>&1 | grep -E "^E  |^FAILED|passed|failed"
Exit: 0
Output:
    E   AssertionError: assert ([{'change': ..., ...}], None) == ([], None)
    E   AssertionError: assert ([{'change': ..., ...}], None) == ([], None)
    E   AssertionError: assert '■ On the remote' not in '/private/va...   nothing\n'
    E   AssertionError: and one listing
    E   KeyError: 'id'
    E   assert (2 == (1 + 1) and 11 == (0 + 1))
    E   assert ['1', '    01...n't read yet"] == ['1', '    01...e read: boom"]
    E   assert 9 == (0 + 1)
    E   assert 3 == (3 + 1)
    FAILED tests/test_pr_reading.py::test_which_pull_requests_are_a_teammate_s[not a change's name]
    FAILED tests/test_pr_reading.py::test_which_pull_requests_are_a_teammate_s[two digits]
    FAILED tests/test_pr_reading.py::test_one_is_nobody_s_open_work_here - Assert...
    FAILED tests/test_pr_reading.py::test_status_asks_once_an_interval - Assertio...
    FAILED tests/test_pr_reading.py::test_the_board_counts_none_as_a_change_here
    FAILED tests/test_pr_reading.py::test_twenty_polls_ask_once - assert (2 == (1...
    FAILED tests/test_pr_reading.py::test_a_listing_that_can_t_be_read_or_was_cut_says_so
    FAILED tests/test_pr_reading.py::test_the_board_says_why_some_may_be_missing
    FAILED tests/test_pr_reading.py::test_every_read_of_a_run_shares_one_limit - ...
    9 failed, 6 passed in 11.76s

### Call 45

Command:
    uv run --quiet --group dev pytest -q --tb=line -n 4 tests/test_pr_reading.py -k "nobody_s or counts_none" 2>&1 | grep -E "^E  |^FAILED|passed|failed"
Exit: 0
Output:
    E   KeyError: 'problems'
    E   AssertionError: assert ([{'change': '...drafts', ...}] == [{'change': '... thing', ...}]
    FAILED tests/test_pr_reading.py::test_one_is_nobody_s_open_work_here - KeyErr...
    FAILED tests/test_pr_reading.py::test_the_board_counts_none_as_a_change_here
    2 failed in 5.04s

### Call 46

Command:
    uv run --quiet --group dev pytest -q --tb=line -n 2 tests/test_pr_reading.py -k "nobody_s" 2>&1 | grep -E "^E  |^FAILED|passed|failed"
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 47

Command:
    uv run --quiet --group dev pytest -q --tb=line -n 2 tests/test_pr_reading.py -k "nobody_s" 2>&1 | grep -E "^E  |^FAILED|passed|failed"
Exit: 0
Output:
    E   AssertionError: assert ([{'stage': 'shipped', 'id': '012', 'problems': [], 'land_stop': None, ...}, {'stage': 'shipped', 'id': '001', 'problems': [], 'land_stop': None, ...}, {'stage': 'shipped', 'id': '001', 'problems': [], 'land_stop'
    FAILED tests/test_pr_reading.py::test_one_is_nobody_s_open_work_here - Assert...
    1 failed in 2.71s

### Call 48

Command:
    shasum -c /tmp/p536.sums | grep -v OK; git grep -n "three writes\|never ask GitHub\|never the tracker" -- docs AGENTS.md README.md skills scripts; git grep -n "On the remote" -- docs README.md skills scripts AGENTS.md | cut -c1-150; git grep -n "makes no call\|only close learns\|/state.json.*holds" -- docs scripts skills | head
Exit: 0
Output:
    docs/CONTRIBUTING.md:485:whenever the tracker has `mark()`, with or without `intake()`, calling `mark()`, `open_marks()`,
    skills/ship/SKILL.md:71:spent on code that never lands, and run again after the rebase. This is one of three writes this
    docs/FEATURES.md:60:- **`checkout`**: `sdlc.py checkout <NNN>`, which makes the worktree of a change whose branch is on the remote, so it goes on from
    docs/REFERENCE.md:393:newest 100, for the teammates' changes among them (`■ On the remote`, *`.sdlc/work/` and
    docs/REFERENCE.md:1228:`■ On the remote`, after that and printed only when it holds a change or a reason below, lists each
    docs/REFERENCE.md:1235:the flow, `On the remote`. None is counted as open work here, in either place. When the list of pull
    scripts/board.html:524:<section class="remote" id="remote" aria-label="On the remote" hidden></section>
    scripts/board.html:1389:    h("div", { class: "col-head" }, h("h2", {}, "On the remote"),
    scripts/board.html:2063:// R12), or On the remote (536), copies its command; its feedback goes to its label and title and
    scripts/sdlc.py:15026:        print(f"\n■ On the remote: {len(on_remote)}")
    skills/status/SKILL.md:74:**`■ On the remote`, when it shows, comes after that**: each change whose branch is on the remote with

### Call 49

Command:
    uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_pr_reading.py tests/test_checkout.py tests/test_board.py tests/test_pull_request.py tests/test_proposal_lifecycle.py tests/test_base_ci.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py tests/test_defaults.py tests/test_nothing_local.py tests/test_windows.py tests/test_work_folder.py tests/test_sdlc.py
Exit: 0
Output:
    ........................................................................ [ 57%]
    ........................................................................ [ 59%]
    ........................................................................ [ 61%]
    ........................................................................ [ 64%]
    ........................................................................ [ 66%]
    ........................................................................ [ 69%]
    ........................................................................ [ 71%]
    ........................................................................ [ 73%]
    ........................................................................ [ 76%]
    ........................................................................ [ 78%]
    ........................................................................ [ 81%]
    ........................................................................ [ 83%]
    ........................................................................ [ 85%]
    ........................................................................ [ 88%]
    ........................................................................ [ 90%]
    ........................................................................ [ 92%]
    ........................................................................ [ 95%]
    ......s................................................................. [ 97%]
    ......................................................................   [100%]
    2934 passed, 88 skipped in 311.96s (0:05:11)

### Call 50

Command:
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    468 files already formatted

### Call 51

Command:
    uv run --quiet --script scripts/sdlc.py accept 536
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 52

Command:
    ! git grep -n -e "never ask GitHub" -e "read it alone, never the tracker" -e "only close learns" -- docs AGENTS.md README.md skills
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 303.1s, so the command didn't run

### Call 53

Command:
    git diff --quiet HEAD -- tests/test_checkout.py && git diff HEAD --stat && git status --short && git log --oneline -1
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 303.1s, so the command didn't run

### Call 54

Command:
    uv run --quiet --script scripts/sdlc.py accept 536
Exit: 0
Output:
      "checks": [
        {
          "name": "The docs say GitHub is read",
          "command": "joined() { tr -s '[:space:]' ' ' < \"$1\"; }\nsays() { joined \"$1\" | grep -qF -- \"$2\" || { echo \"$1 doesn't say: $2\"; exit 1; }; }\nnever() { if joined \"$1\" | grep -qF -- \"$2\"; then echo \"$1 still says: $2\"; ex
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.2,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "24055f1d35efedd51da3fe8370730d6150eb7478",
      "problems": [],
      "warnings": []
    }

### Call 55

Command:
    ! git grep -n -e "never ask GitHub" -e "read it alone, never the tracker" -e "only close learns" -- docs AGENTS.md README.md skills
Exit: 0
Output:
    (Bash completed with no output)

### Call 56

Command:
    git diff --quiet HEAD -- tests/test_checkout.py && git status --short && git log --oneline -1
Exit: 0
Output:
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/board.html
     M scripts/board.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M skills/close/SKILL.md
     M skills/status/SKILL.md
     M tests/conftest.py
     M tests/test_board.py
     M tests/test_modules.py
     M tests/test_proposal_lifecycle.py
     M tests/test_pull_request.py
     M tests/test_sdlc.py
     M tests/test_windows.py
     M tests/test_work_folder.py
    ?? .sdlc/work/536-pr-state-on-board-and-status/
    ?? scripts/pr_reading.py
    ?? tests/test_pr_reading.py
    24055f1d Close 535-checkout-from-remote

## Run 4

Session: b19bba6d-f061-41b0-bab8-0a1b6ae44de7
Task: fix

### Call 1

Command:
    cat .sdlc/work/536-pr-state-on-board-and-status/build/round-1.gate.md | cut -c1-600 | tail -150
Exit: 0
Output:
        >       said("isn't open yet")

        <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status/tests/test_release_pull_request.py:1149:
        _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

        words = ("isn't open yet",)

            def said(*words: str) -> None:
                calls = len(fake()["calls"])
                out = _said(root, capsys, monkeypatch)
        >       assert not [c for c in fake()["calls"][calls:] if c[0] in ("pr", "api")]
        E       AssertionError: assert not [['pr', 'list', '--base', 'main', '--state', 'open', ...]]

        <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status/tests/test_release_pull_request.py:1140: AssertionError
        =========================== short test summary info ============================
        FAILED tests/test_land.py::test_every_module_cache_is_reset_or_named - Assert...
        FAILED tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out
        FAILED tests/test_release_pull_request.py::test_status_shows_the_release_in_flight[False]
        FAILED tests/test_release_pull_request.py::test_status_shows_the_release_in_flight[True]
        4 failed, 7952 passed, 108 skipped in 474.74s (0:07:54)

### Call 2

Command:
    grep -n "Assert\|^E  \|unlisted" .sdlc/work/536-pr-state-on-board-and-status/build/round-1.gate.md | cut -c1-400; grep -n "def test_every_module_cache_is_reset_or_named" -B32 -A32 tests/test_land.py; grep -n "PASSES_ON = {" -A45 tests/test_stage_lifecycle.py; grep -n "def test_no_function_that_decides_by_a_stage_is_left_out" -A14 tests/test_stage_lifecycle.py; sed -n 1115,1145p tests/test_release_pull_request.py; git status --short; git log --oneline -1
Exit: 0
Output:
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/board.html
     M scripts/board.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M skills/close/SKILL.md
     M skills/status/SKILL.md
     M tests/conftest.py
     M tests/test_board.py
     M tests/test_modules.py
     M tests/test_proposal_lifecycle.py
     M tests/test_pull_request.py
     M tests/test_sdlc.py
     M tests/test_windows.py
     M tests/test_work_folder.py
    ?? .sdlc/work/536-pr-state-on-board-and-status/
    ?? scripts/pr_reading.py
    ?? tests/test_pr_reading.py
    24055f1d Close 535-checkout-from-remote

### Call 3

Command:
    uv run --quiet --group dev pytest -q --tb=short -n 4 "tests/test_land.py::test_every_module_cache_is_reset_or_named" "tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out" 2>&1 | grep "^E"
Exit: 0
Output:
    E   AssertionError: reset it in in_process.RESET, or name why not in EXEMPT
    E   assert [('board.py',...LLS_READING')] == []
    E
    E     Left contains 2 more items, first extra item: ('board.py', '_PULLS')
    E     Use -v to get more diff
    E   AssertionError: board.state reads the state: list it
    E   assert not ['board.state reads the state: list it']

### Call 4

Command:
    sed -n 1,135p tests/in_process.py; sed -n 770,833p tests/test_stage_lifecycle.py; sed -n 940,975p tests/test_stage_lifecycle.py; grep -n "\"shipped\"" scripts/board.py
Exit: 0
Output:
        functions, scripts, wrong = lifecycles.all_functions(), _scripts(), []
        for (says, leaves), group in NAMES.items():
            if gone := set(STAGES["states"]) - {*says.split(), *leaves.split()}:
                wrong.append(f"{', '.join(gone)}: say what {group} makes of it")
            entries = dict.fromkeys(group.split(), tuple(says.split()))
            for name, named in entries.items():
                module = name.split(".")[0]
                got = _named(module, functions[name], scripts[module])
                wrong += [f"{name} names {got}, its entry {named}"] if set(got) != set(named) else []
        for name in PASSES_ON:
            module = name.split(".")[0]
            if got := _named(module, functions[name], scripts[module]):
                wrong.append(f"{name} names {got}: it decides by the stage")
        assert not wrong, "\n".join(wrong)
    94:CLOSED = ("shipped", "dropped")
    183:    pulls = pull_readings(home, cfg, [f.name for f in folders if sdlc._stage(f) == "shipped"])
    575:    entry["put_back"] = rec["stage"] == "shipped" and read(
    583:        if rec["stage"] == "shipped" else None,
    969:    if entry["stage"] in ("test", "shipped") and (folder / sdlc.run_records.LAND_STEP).is_file():
    1320:    if not (stage == "test" or stage == "shipped" and entry.get("put_back")):

### Call 5

Command:
    cat > /tmp/p536_h.py <<'EOF'
    from pathlib import Path
    def sub(path, a, b):
        p = Path(path); t = p.read_text(encoding="utf-8")
        assert t.count(a) == 1, (path, t.count(a), a[:80])
        p.write_text(t.replace(a, b), encoding="utf-8", newline="\n")
    sub("tests/in_process.py", '''    ("board", "_HISTORY"),
    ''', '''    ("board", "_HISTORY"),
        ("board", "_PULLS"),
        ("board", "_PULLS_READING"),
    ''')
    sub("tests/test_stage_lifecycle.py", '''        "closing._through_pr factory._commit_failed run_records.landed_tip sdlc._shipped"
    ''', '''        "board.state closing._through_pr factory._commit_failed run_records.landed_tip "
            "sdlc._shipped"
    ''')
    sub("tests/test_release_pull_request.py", '''    line, from the record alone: no call of `gh`, and no hand tag for a merged one."""
    ''', '''    line, from the record alone: no call of `gh` but the one list of the open pull requests `status`
        makes for teammates' changes (536), never a look at the release's own, and no hand tag for a
        merged one."""
    ''')
    sub("tests/test_release_pull_request.py", '''        assert not [c for c in fake()["calls"][calls:] if c[0] in ("pr", "api")]
            lines = [line for line in out.splitlines() if name in line]
    ''', '''        asked = [c for c in fake()["calls"][calls:] if c[0] in ("pr", "api")]
            assert not [c for c in asked if c[:3] != ["pr", "list", "--base"]], asked
            lines = [line for line in out.splitlines() if name in line]
    ''')
    EOF
    uv run --quiet python /tmp/p536_h.py; grep -n '^    entry = release_proposal(home)$' -A3 scripts/sdlc.py; shasum scripts/sdlc.py > /tmp/p536.sums; git diff --stat -- tests/in_process.py tests/test_stage_lifecycle.py tests/test_release_pull_request.py
Exit: 0
Output:
    5478:    entry = release_proposal(home)
    5479-    if entry is None:
    5480-        return None
    5481-    seen, again = entry.get("seen") or {}, "/sdlc:release"
     tests/in_process.py                | 2 ++
     tests/test_release_pull_request.py | 7 +++++--
     tests/test_stage_lifecycle.py      | 3 ++-
     3 files changed, 9 insertions(+), 3 deletions(-)

### Call 6

Command:
    uv run --quiet --group dev pytest -q --tb=line -n 2 tests/test_release_pull_request.py -k release_in_flight 2>&1 | grep -E "^E  |^FAILED|passed|failed"
Exit: 0
Output:
    E   AssertionError: [['pr', 'list', '--base', 'main', '--state', 'open', ...], ['pr', 'view', 'sdlc-release', '--json', 'number,url,state,headRefOid,mergeCommit,latestReviews,statusCheckRollup,mergeable,autoMergeRequest,reviewDecision,merge
    E   AssertionError: [['pr', 'list', '--base', 'main', '--state', 'open', ...], ['pr', 'view', 'sdlc-release', '--json', 'number,url,state,headRefOid,mergeCommit,latestReviews,statusCheckRollup,mergeable,autoMergeRequest,reviewDecision,merge
    FAILED tests/test_release_pull_request.py::test_status_shows_the_release_in_flight[False]
    FAILED tests/test_release_pull_request.py::test_status_shows_the_release_in_flight[True]
    2 failed, 2 passed in 5.25s

### Call 7

Command:
    shasum -c /tmp/p536.sums && uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_land.py tests/test_stage_lifecycle.py tests/test_release_pull_request.py tests/test_pr_reading.py tests/test_checkout.py tests/test_proposal_lifecycle.py tests/test_modules.py
Exit: 0
Output:
    scripts/sdlc.py: OK
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  8%]
    ........................................................................ [ 16%]
    ........................................................................ [ 24%]
    ........................................................................ [ 33%]
    ........................................................................ [ 41%]
    ........................................................................ [ 49%]
    ........................................................................ [ 57%]
    ........................................................................ [ 66%]
    ........................................................................ [ 74%]
    ........................................................................ [ 82%]
    ........................................................................ [ 91%]
    ........................................................................ [ 99%]
    .....                                                                    [100%]
    869 passed in 215.27s (0:03:35)

### Call 8

Command:
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    470 files already formatted

### Call 9

Command:
    uv run --quiet --group dev pytest -q --tb=short -n 4 tests/test_train.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 21%]
    ........................................................................ [ 42%]
    ........................................................................ [ 63%]
    ............................s........................................... [ 84%]
    ...................................................                      [100%]
    338 passed, 1 skipped in 203.18s (0:03:23)

