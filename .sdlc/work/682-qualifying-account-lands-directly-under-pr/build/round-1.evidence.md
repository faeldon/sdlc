# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: dc04ab73-a3c8-4da2-9c9b-79092fadc0f2
Task: build

### Call 1

Command:
    ls .sdlc/work/682-*/ && cat .sdlc/work/682-*/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    reviews them; and an owner can still choose a pull request for a change they want reviewed.
    They ruled out a third `land` value: the mix belongs inside `pr`, and a GitHub ruleset stays
    optional configuration, never required.

    Today's code offers nothing to build that from:

    - Close picks its route from the base branch's `land` alone (`closing._through_pr()`), and no
      code reads the signed-in account's role on the repo.
    - The local close can't be reused for a direct landing under `pr`: it archives the issue and
      removes the worktree and branch before it pushes, and none of that can be undone when the
      remote refuses the push.

    ## Outcome

    - A base branch on `land = "pr"` may name, in one new opt-in key, the lowest GitHub role that may
      also land directly (placeholder `[git] direct`: `admin`, `maintain` or `write`). Unset, nobody
      may, and every repo behaves exactly as today.
    - For an account at or above that role, `/sdlc:close`'s question keeps `yes`, which proposes a
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/682-*/intent.md; ls -R .sdlc/work/682-*/runs | head; git status --short; git log --oneline -3
Exit: 0
Output:
      a real organisation repo should settle the values.
    - ~~The key's name and where it lives: `[git] direct`, or another?~~ Resolved: `[git] direct`,
      beside `land`, read from the same commit (spec R1, R2).
    - ~~How do `status`, the board and `sdlc.py checkout` show a change whose direct push landed but
      whose local finish hasn't run?~~ Resolved: `status` and the board say it is landing directly
      and that close finishes it; `checkout` never adopts it (spec R17).
    - ~~Does `/sdlc:publish`, which already pushes the base branch under `pr` with no role check, need
      the same key, or is it out of scope here?~~ Resolved: out of scope; under `pr` close refuses a
      local base ahead of the remote, so publish can't land a change.
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    ?? .sdlc/work/682-qualifying-account-lands-directly-under-pr/
    b4fc0e9d Close 679-broken-base-config-refuses-a-landing
    da308b0a A base config that won't parse refuses, never lands locally
    94521878 Close 680-static-set-drops-its-cpu-budget

### Call 3

Command:
    cat .sdlc/work/682-*/spec.md
Exit: 0
Output:
    - **`commits=<n>` on `way=direct`.** A direct `Close` sits right on its `Sdlc-Base:`, so nothing has to
      count back. The intent names the line as `way=direct`.

    ## Verification

    - `./check.sh` is green: ruff, the format check, the static tests, pytest across the cores, and
      `claude plugin validate --strict`.
    - `uv run --group dev pytest -q tests/test_direct_landing.py tests/test_pull_request.py
      tests/test_proposal_lifecycle.py tests/test_checkout.py tests/test_config_resolution.py
      tests/test_archive.py tests/test_skills.py tests/test_modules.py` passes, and the new tests are
      collected (a run with zero new tests is a failure).
    - `uv run --group dev pytest -q -m portable` passes, as CI's Windows job runs it.
    - `checks.md`'s two sections exit 0 through `accept`.
    - The person's: one read of `gh repo view --json viewerPermission` signed in to an organisation repo
      through a custom role, to settle whether the five values cover it (intent, *Open questions*). Until
      then, an unknown value is never offered.
    - The person's: one direct landing against a real GitHub repo, once with no ruleset (it lands and
      finishes) and once with a ruleset that refuses the push (GitHub's words shown, nothing changed,
      both ways on named). This is a manual pass against a live service, so it is never a requirement's
      check.

### Call 4

Command:
    cat .sdlc/work/682-*/plan.md; cat .sdlc/work/682-*/runs/spec-questions.md | head -80; wc -l scripts/closing.py scripts/sdlc.py scripts/run_records.py scripts/trackers/github.py tests/test_pull_request.py skills/close/*.md
Exit: 0
Output:
        the base-branch read, `CLOSE_KEYS`, the key deciding only the offer, the role read with a timeout,
        `--check`'s `direct` report, `--way` in both handoffs, the record before the push in
        `PROPOSAL_LIFECYCLE`, and `Sdlc-LandedVia: way=direct`.
      - Under *Alternatives rejected*: no offline mode, a refused push's two ways on, and never a rebase.
      - Left out, as the intent says: a direct way for release, retro, setup, the register move and
        drops; switching a proposed change; reading bypass lists; a setup question. The intent's possible
        split is noted at the top of the Requirements.
    - **Unread:** I couldn't read `.sdlc/reports/hybrid-landing-2026-12-30/research.json`, which the notes
      cite (346 KB on one line, too large for a single read). I relied on the notes' summary of it and
      checked each cited claim in the code myself.
    - **Unresolved:** the seed's `After: 2026-12-30-3` names a seed that neither the register nor any
      change folder in this checkout holds. The spec assumes nothing from it.
        5704 scripts/closing.py
       18274 scripts/sdlc.py
        4744 scripts/run_records.py
        1760 scripts/trackers/github.py
        3385 tests/test_pull_request.py
         112 skills/close/pull-request.md
         255 skills/close/SKILL.md
       34234 total

### Call 5

Command:
    grep -n "^def \|^class \|^[A-Z_]* = " scripts/closing.py | head -300
Exit: 0
Stages: 0 0
Output:
    5430:def _record_later(r: _RecordPr) -> str:
    5439:def _record_question(r: _RecordPr) -> str:
    5452:def _ask_record(r: _RecordPr, names: list[str]) -> int:
    5476:def _say_others(r: _RecordPr) -> None:
    5494:OTHERS_LISTED = 50
    5495:OTHERS_TIMEOUT = 20.0
    5500:GIT_NEEDED = (2, 40)  # `git merge-tree --write-tree --merge-base`, which the shape check runs
    5503:def _found(name: str, state: bool | None, do: str) -> dict:
    5510:def _numbers_line(main: Path, found, unread: str | None) -> dict:
    5530:def _part_closed(main: Path, trunk: str) -> list[str]:
    5540:def _base_line(main: Path, trunk: str, remote: str) -> dict:
    5563:LAND_DAYS = 90
    5564:LAND_TEAM = 2
    5565:LAND_FACTS_TIMEOUT = 15.0
    5566:LAND_FACTS = ("requires_pr", "protected", "organisation", "authors")
    5569:def _any(*values: bool | None) -> bool | None:
    5574:def _all(*values: bool | None) -> bool | None:
    5579:def land_advice(facts: dict) -> tuple[str | None, str]:
    5606:def _land_facts(found, trunk: str | None, away: str | None, target: str) -> dict:
    5623:def cmd_pr_check(root: Path, setup: bool = False) -> int:

### Call 6

Command:
    grep -n '"land"\|LAND_MODES\|def _config_at\|def _land_unread\|def _base_land\|def proposal_said\|def _undroppable\|def _change_base\|"push": \|git.push\|def _apply_config\|"close", help\|p_close\|--approved\|--unrecorded\|def proposals\|PROPOSALS =\|PROPOSED_REF =' scripts/sdlc.py | head -80
Exit: 0
Stages: 0 0
Output:
    11388:    if land != LAND_MODES[0] or in_flight:
    11468:        "--approved",
    12140:    r = closing._RecordPr(home, cfg, "register", report["land"], check_only, approved, report)
    12231:    report: dict = {"subject": MOVE_SUBJECT, "land": None, "entries": [], "already": [],
    12262:    land = report["land"] = _base_land(home, cfg)
    12269:    if land != LAND_MODES[0] or in_flight:
    12281:        report["land"] = land
    12295:        terms = {**_move_terms(plan, made), "land": land, "base": trunk, "subject": MOVE_SUBJECT}
    12333:    arg("--approved", help="the key `--check` printed with the question the person said yes to"),
    12428:        "--unrecorded",
    12433:        "--approved",
    12560:    arg("--approved", help=RECORD_KEY_HELP),
    15937:    return target == "github" and not (isinstance(git, dict) and "land" in git)
    16126:                "land",
    16131:            land = cfg["git"]["land"]
    16133:            item("land", "ok", f"{land}: changes land {how}")
    16483:        report["land"] = land
    16484:    if land != LAND_MODES[0] or in_flight:
    16494:        report["land"] = land
    16512:    arg("--approved", help=RECORD_KEY_HELP),

### Call 7

Command:
    sed -n 415,440p scripts/sdlc.py; sed -n 505,520p scripts/sdlc.py; sed -n 726,840p scripts/sdlc.py; sed -n 1105,1125p scripts/sdlc.py
Exit: 0
Output:
            # Whether close can archive here, and why not when it can't; no network is touched.
            "archive": {
                **cfg["archive"],
                "unavailable": archive_unavailable(home, cfg),
                "ids_from": ids_mode(home, cfg),
            },
            "release": cfg["release"],
            "retro": cfg["retro"],
            "metrics": cfg["metrics"],
            # This checkout's lists; ship's `risk` reads the base branch's, which a change can't edit.
            "review": cfg["review"],
            # `land` only once it isn't the default, so a host that never set it sees nothing new.
            "git": {k: v for k, v in cfg["git"].items() if (k, v) != ("land", LAND_MODES[0])},
            # This checkout's; `_limited()` and `_cases_report()` read the base branch's, which a change
            # can't edit.
            "checks": cfg["checks"],
            "cases": cfg["cases"],
            # Whether intent may offer to hand the change to the factory: settings files alone.
            "factory": dict(zip(("enabled", "scope"), factory_enabled(home), strict=True)),
            "templates": templates,

### Call 8

Command:
    sed -n 1,330p tests/test_pull_request.py
Exit: 0
Output:
        assert (pr["title"], pr["body"]) == ("Renamed", "New.\n")
        _never_merges(fake())


    def test_a_fork_s_pull_request_is_never_ours(tmp_path, fake) -> None:
        """R4: a PR from a fork's branch of the same name isn't updated."""
        _tracker(tmp_path).propose(CHANGE)
        theirs = fake()["prs"][0]["number"]
        fake.pr(theirs, isCrossRepository=True)
        out = _tracker(tmp_path).propose({**CHANGE, "withdraw": "dropped"})
        assert out["number"] is None and fake()["prs"][0]["state"] == "OPEN"


    def test_propose_withdraws(tmp_path, fake) -> None:
        """R4: `withdraw` closes the open PR with the reason, opens none, and is safe to repeat."""
        _tracker(tmp_path).propose(CHANGE)
        out = _tracker(tmp_path).propose({**CHANGE, "withdraw": "The problem went away."})
        again = _tracker(tmp_path).propose({**CHANGE, "withdraw": "The problem went away."})
        (pr,) = fake()["prs"]
        assert pr["state"] == "CLOSED" and pr["comments"] == ["The problem went away."]

### Call 9

Command:
    grep -n "^def \|^class \|^@pytest.fixture" tests/test_pull_request.py | sed -n 1,400p | grep -v "def test_" ; grep -n "def gh\b\|def gh(\|def remote\|viewerPermission\|def _fake_gh\|repo.*view" tests/conftest.py | head -30
Exit: 0
Stages: 0 0
Output:
    2336:def _fold(root: Path, remote: Path, branch: str, capsys, monkeypatch) -> dict:
    2350:def _body(repo: Path, ref: str) -> str:
    2618:def _rewritten(clone: Path, branch: str, how: str) -> str:
    2807:def _landed_after_review(tmp_path, fake, remote, capsys, monkeypatch) -> tuple[Path, str]:
    2841:def _wip(changes: list[dict]) -> dict:
    2893:def _said(root: Path, capsys, monkeypatch) -> tuple[str, dict]:
    2957:def _pr_check(root: Path, capsys) -> tuple[int, dict, dict]:
    2982:def _half_closed(root: Path) -> None:
    2988:def _open_deploy(root: Path) -> None:
    2992:def _behind_theirs(root: Path) -> None:
    3027:def _set_config(root: Path, text: str) -> None:
    3031:def _last_id(root: Path, used: int, monkeypatch, newest: int) -> None:
    3041:def _closed_at(root: Path, number: int) -> None:
    3046:def _folder_at(root: Path, number: int) -> None:
    3053:def _worktree_at(root: Path, number: int) -> None:
    3139:def _facts(home: Path, base: str = "main") -> dict:
    3165:def _pages(fake) -> list[str]:
    3313:def _for_setup(root: Path, capsys) -> tuple[int, dict, dict]:
    3320:def _untouched(root: Path, remote: Path, fake) -> tuple:
    463:def gh(tmp_path: Path, monkeypatch, request):

### Call 10

Command:
    sed -n 600,700p tests/test_pull_request.py; sed -n 1140,1300p tests/test_pull_request.py
Exit: 0
Output:
        code, out = _yes(root, branch[:3], capsys, monkeypatch)
        assert code == 0 and out["state"] == "proposed", out
        return tree, branch


    def test_an_open_pull_request_waits(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R15: exit 0, `proposed`, with the approvals, the checks and auto-merge said and nothing
        refused; nothing is pushed or committed."""
        root = _repo(tmp_path)
        _, branch = _proposed(root, capsys, monkeypatch)
        n = fake()["prs"][0]["number"]
        fake.pr(n, latestReviews=[{"state": "APPROVED"}], statusCheckRollup=[{"state": "FAILURE"}])
        before = _refs(remote), _refs(root)
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0 and out["state"] == "proposed" and out["refusals"] == [], out
        assert (out["pr"]["approvals"], out["pr"]["checks"], out["pr"]["auto_merge"]) == (
            1, "failing", True,
        )  # fmt: skip
        assert (_refs(remote), _refs(root)) == before
        assert _record(root)[branch]["seen"]["checks"] == "failing"

### Call 11

Command:
    sed -n 440,520p tests/conftest.py; grep -n "FAKE_GH\|\"repo\"\|'repo'\|repo view\|nameWithOwner\|def main\|isEmpty\|mergeCommitAllowed\|rebaseMergeAllowed" tests/fake_gh*.py tests/*gh* 2>/dev/null | head -40; ls tests | grep -i gh
Exit: 0
Stages: 0 0
Output:
    tests/fake_gh.py:377:        held.append({"user": env.get("FAKE_GH_USER", "me"), "body": sent["body"], "url": url,
    tests/fake_gh.py:396:        # pages of FAKE_GH_PAGE, printed as `gh api --paginate` prints them: one array after
    tests/fake_gh.py:419:        size = int(env.get("FAKE_GH_PAGE") or 100)
    tests/fake_gh.py:470:    if args[:2] == ["repo", "view"]:
    tests/fake_gh.py:472:            if fail == "repo":
    tests/fake_gh.py:475:            name = env.get("FAKE_GH_DEFAULT", "main")
    tests/fake_gh.py:496:        # FAKE_GH_LAG: a listing that lags every write, as GitHub's search index can (587): while
    tests/fake_gh.py:499:        if env.get("FAKE_GH_LAG"):
    tests/fake_gh.py:8:named by `FAKE_GH_STATE` is the one store for both. The tests that keep a real process are named
    tests/fake_gh.py:164:    """`gh args` answered from the state file `env["FAKE_GH_STATE"]` names: `(exit, stdout,
    tests/fake_gh.py:188:    path = env["FAKE_GH_STATE"]
    tests/fake_gh.py:189:    fail = env.get("FAKE_GH_FAIL", "")
    tests/fake_gh.py:190:    start = int(env.get("FAKE_GH_START", "0"))
    tests/fake_gh.py:229:        who = env.get("FAKE_GH_USER", "me")
    tests/fake_gh.py:237:            out["authorAssociation"] = env.get("FAKE_GH_ASSOC", "OWNER")
    tests/fake_gh.py:240:    # FAKE_GH_FAIL_AFTER=n: the nth call that writes does its write, then fails, as a network
    tests/fake_gh.py:245:        fail_now = st["writes"] == int(env.get("FAKE_GH_FAIL_AFTER") or 0)
    fake_gh.py
    test_fake_gh.py
    test_preflight.py

### Call 12

Command:
    sed -n 1,60p tests/fake_gh.py; sed -n 160,200p tests/fake_gh.py; sed -n 330,360p tests/fake_gh.py; sed -n 465,495p tests/fake_gh.py; grep -n "def stand_in" -A40 tests/fake_gh.py | head -60
Exit: 0
Stages: 0 0
Output:
    128-    _tracker_module.__wrapped__ = load
    129-    return _tracker_module
    130-
    131-
    132-def in_process_gh(mod, own, script):
    133-    """A `Tracker._gh` for tracker module `mod` that answers in this process where `PATH` finds
    134-    `script`, and calls `own` wherever else it would reach: no `gh`, or another one."""
    135-    where = os.path.normcase(os.path.abspath(script))
    136-
    137-    def _gh(self, *args, stdin=None, timeout=None) -> subprocess.CompletedProcess:
    138-        # As `subprocess.run` turns each argument into what the process sees, or refuses it.
    139-        argv = [os.fsdecode(os.fspath(a)) for a in args]
    140-        found = shutil.which("gh")
    141-        if not found or os.path.normcase(os.path.abspath(found)) != where:
    142-            return own(self, *args, stdin=stdin, timeout=timeout)
    143-        if stdin is None:
    144-            read = _unread
    145-        else:
    146-            # The bytes `_gh` sends, as the script's `sys.stdin` reads them on POSIX, where the
    147-            # PATH script runs: UTF-8, its newlines untranslated.

### Call 13

Command:
    sed -n 1,80p scripts/trackers/github.py; grep -n "def \|land = \|land\b" scripts/trackers/github.py | sed -n 1,200p | grep -n "land\|_read\|_gh\b\|def _gh\|def closing\|def proposal" 
Exit: 0
Stages: 0 0 0
Output:
        re.I,
    )
    2:154:def proposal_of(pr: dict) -> dict:
    8:234:    def _gh(
    15:336:    def _read(self, *args: str, timeout: float | None = None) -> tuple[object, str]:
    16:351:    def proposal(self, ref: int | str | None, timeout: float | None = None) -> dict:
    19:408:    def land_facts(self, base: str, since: str, timeout: float, enough: int = 2) -> dict:
    23:503:    def closing(self, numbers: list[int]) -> str:
    84:1460:        land. A field the doc doesn't turn on isn't in `change["fields"]`, and is never touched."""
    93:1609:        land: bool,
    94:1611:        """Post the comments the issue lacks, then label it `landed` when `land` says GitHub will
    95:1621:        if not shut and land:
    96:1636:    def _landing(self, change: dict) -> bool:
    100:1692:        land = self._landing(change)
    101:1704:        if self._holds(issue, marker, comments) and (shut or land) and told:
    102:1706:            self._settle(change, None if shut else self._closing(url), land)
    103:1716:        err = self._fill_and_close(url, marker, comments, have, reason, shut, land)
    104:1719:        self._settle(change, self._closing(url) if land and not shut else None, land)
    105:1722:    def _settle(self, change: dict, own: str | None, land: bool) -> None:
    106:1737:            elif land:

### Call 14

Command:
    sed -n 225,520p scripts/trackers/github.py
Exit: 0
Output:
            return f"no issue #{int(change['id'])} labelled {ARCHIVE_LABEL} and marked for it"

        def closing(self, numbers: list[int]) -> str:
            """The lines that have GitHub close each of these issues as the pull request whose text
            holds them merges."""
            return "\n".join(f"Closes #{n}" for n in numbers)

        @staticmethod
        def defused(text: str) -> str:
            """`text` with every reference a closing keyword stands right before put in backticks, so a
            pull request that quotes somebody's prose closes nothing by it: "fixes #12" becomes
            "fixes `#12`". The same everywhere, a code span and a fence included, since telling a real
            one from a stray backtick takes a markdown parser: a backtick always comes between the two.
            A second pass changes nothing: this makes passes until one does, since a link can hold a
            reference in its text and another as its URL. Pure, so it is tested on every platform."""
            while True:
                out = CLOSING_PAIR_RE.sub(lambda m: f"{m[1]}`{m[2]}`" if m[1] else m[0], text)
                if out == text:
                    return out
                text = out

### Call 15

Command:
    grep -n "PROPOSAL_LIFECYCLE" -A60 scripts/run_records.py | head -130; grep -n "def proposal_state" -A40 scripts/run_records.py
Exit: 0
Output:
    1853-# `tests/test_release_lifecycle.py`.
    1854-RELEASE_LIFECYCLE = {
    1855-    "states": ("proposed", "stale", "merged", "closed"),
    1856-    "transitions": (
    1857-        (None, "proposed", "release"),
    1858-        ("proposed", "stale", "by hand"),  # the base branch moved
    1859-        ("proposed", "stale", "release"),  # another version or unit, its commit not pushed yet
    1860-        ("stale", "proposed", "release"),
    1861-        ("proposed", "merged", "by hand"),  # on GitHub, as each of these five
    1862-        ("stale", "merged", "by hand"),
    1863-        ("proposed", "closed", "by hand"),
    1864-        ("stale", "closed", "by hand"),
    1865-        ("closed", "proposed", "by hand"),
    1866-        ("merged", None, "release"),
    1867-        ("closed", None, "release"),  # begun again, through a new pull request or here
    1868-    ),
    1869-    "begins": (None, "closed"),
    1870-    "refreshes": ("stale",),
    1871-    "finishes": ("merged",),
    1872-}

### Call 16

Command:
    sed -n 1795,1811p scripts/run_records.py; cat tests/test_proposal_lifecycle.py | head -150
Exit: 0
Stages: 0 0
Output:
            ("closed", "close"): ("shipped", "dropped"),
        }
        save, trail = closing._save, []

        def saving(c, **more) -> str | None:
            failed = save(c, **more)
            trail.append(_state(c.main))
            return failed

        def run(state: str | None, command: str, way: str | None) -> list[str | None]:
            assert command == "close"
            root = host(state, way)
            trail[:] = [_state(root)]
            with monkeypatch.context() as m:
                m.setattr(closing, "_save", saving)
                if way == "fixup":  # nothing is folded without its yes
                    assert pr._yes(root, "001", capsys, monkeypatch)[0] == 0
                else:
                    pr._close(root, "001", capsys, monkeypatch, unrecorded=way == "unrecorded")
            monkeypatch.chdir(lifecycles.ROOT)

### Call 17

Command:
    ls tests | grep -i lifecycle; grep -rln "PROPOSAL_LIFECYCLE" tests scripts plugins docs | head
Exit: 0
Stages: 0 0
Output:
    lifecycles.py
    test_deploy_lifecycle.py
    test_lifecycles.py
    test_patch_lifecycle.py
    test_proposal_lifecycle.py
    test_record_lifecycle.py
    test_release_lifecycle.py
    test_setup_lifecycle.py
    test_stage_lifecycle.py
    test_train_lifecycle.py
    tests/test_proposal_lifecycle.py
    scripts/closing.py
    scripts/run_records.py
    docs/PROCESS.md
    docs/CONTRIBUTING.md

### Call 18

Command:
    sed -n 150,400p tests/test_proposal_lifecycle.py
Exit: 0
Output:
        root = host(state, way)
        before, readers = _kept(root), dict(READERS)
        if way == "fixup":
            readers["closing._check_pr"] = (_checked, {"stale": (True, ["fold", *PROPOSING])})
        wrong = lifecycles.wrong_cells(
            readers, state, lambda ask: ask(root, state, capsys, monkeypatch)
        )
        assert not wrong, "\n".join(wrong)
        assert _kept(root) == before


    @pytest.mark.portable
    def test_no_reader_of_the_state_is_left_out() -> None:
        """R27: every function in the scripts that reads a proposal's state is listed, and none that no
        longer does. The finder is shown to catch a sample."""
        sample = (
            "def asked(home):\n    return proposals(home)\n"
            "def shown(rec):\n    return rec['proposal']\n"
            "def went(c):\n    return c.state == 'stale'\n"
            "def other(d):\n    return d.get('state')\n"

### Call 19

Command:
    sed -n 400,520p tests/test_proposal_lifecycle.py; grep -n "^def " -A25 tests/lifecycles.py | sed -n 1,200p
Exit: 0
Stages: 0 0
Output:
    218-        f"{name} is listed and reads it no more" for name in sorted(listed - found)
    219-    ]
    220-
    221-
    222-# ---------------------------------------------------------------- the diagram
    223-
    224-
    225:def _node(state: str | None) -> str:
    226-    return "[*]" if state is None else re.sub(r"\W+", "_", state)
    227-
    228-
    229:def diagram(table: dict) -> str:
    230-    """The table as Mermaid's `stateDiagram-v2`, no record its start and end: an arrow for each
    231-    move, two commands between the same two states on one, and one command's moves to one state
    232-    from three or more states one arrow, from a node naming them."""
    233-    sources: dict[tuple, list] = {}
    234-    for source, to, command in table["transitions"]:
    235-        sources.setdefault((to, command), []).append(source)
    236-    groups: dict[tuple, str] = {}
    237-    arrows: dict[tuple[str, str], list[str]] = {}

### Call 20

Command:
    sed -n 5900,6010p scripts/sdlc.py; sed -n 8195,8240p scripts/sdlc.py
Exit: 0
Output:
                f"{name}'s pull request #{ref} couldn't be read, and one that merged can't be "
                f"dropped: {answer['why']}. Drop it again once it can be"
            )
        return None


    def cmd_drop(root: Path, ident: str | None, check_only: bool = False) -> int:
        """Record a change as dropped on its own branch: stamp `stage: dropped` and `dropped_at:` in
        place, and commit its folder with the state `new` wrote beside it. Close then lands the record
        on main, or, with `[git] land = "pr"` there, leaves it on the change's issue alone, which the
        report's `question` then says (`closing.drop_clause()`). The reason is the human's prose,
        written by /sdlc:drop before this runs: refused without it, and refused while anything else in
        the worktree is uncommitted, which is the human's to commit or discard. A shipped change is
        refused too, unless it waits on a pull request that never merged (`_undroppable()`), and so
        is one whose `entries.md` holds an entry, which a drop would never file. Before the
        stamp, the change's design notes go back to each seed it names that the register still holds
        (`notes_to_return()`, 545), whose ids are the report's `notes`, under `check_only` too."""
        if ident is None:
            here = _git(root, "branch", "--show-current") or ""
            ident = here if DIR_RE.match(here) else None

### Call 21

Command:
    grep -n "CLOSE_KEYS" -B3 -A12 plugins/factory/scripts/landing.py | head -60; grep -rn "CLOSE_KEYS\|close_keys_set" tests plugins/factory/tests 2>/dev/null | head; grep -n "def test_only_the_named_steps_push" -A70 tests/test_skills.py
Exit: 0
Output:
    1021-    """R6: the scripts leave each change's `metrics` out of what these skills read; retro reads
    1022-    the medians instead. A skill asking for `--metrics` would read them all back."""
    1023-    text = _skill_text(BY_ID[name])
    1024-    assert "--metrics" not in text and "change's `metrics`" not in text
    1025-
    1026-
    1027-def test_release_skill_lines_stay_short() -> None:
    1028-    """Nit 2026-10-24-9: past the frontmatter, release's lines fit 100 characters, but the
    1029-    question it asks literally."""
    1030-    text = (ROOT / "skills" / "release" / "SKILL.md").read_text(encoding="utf-8")
    1031-    body = text.split("\n---\n", 1)[1]
    1032-    long = [line for line in body.splitlines() if len(line) > 100 and not line.startswith("> `")]
    1033-    assert long == []
    1034-
    1035-
    1036-def test_intent_takes_a_theme_s_seeds_as_one_change() -> None:
    1037-    """062 R7: several ids name several seeds; the `idea:` line lists them all, so close deletes
    1038-    every one."""
    1039-    text = " ".join((ROOT / "skills" / "intent" / "SKILL.md").read_text(encoding="utf-8").split())
    1040-    assert "several ids name several, a theme's seeds taken as one change" in text

### Call 22

Command:
    sed -n 1530,1570p tests/test_modules.py; grep -n "def close_keys_set" -A30 plugins/factory/scripts/landing.py | head -40; grep -rn "def test.*close_keys\|close_keys_set(" plugins/factory/tests tests | head
Exit: 0
Stages: 2 0
Output:
    1420-    path = worktree / factory.SDLC_CONFIG
    1421-    try:
    1422-        mine = path.read_text(encoding="utf-8") if path.is_file() else ""
    1423-    except (OSError, UnicodeDecodeError):
    1424-        return [], "the change"
    1425-    fork = factory._git(worktree, "merge-base", base, "HEAD")
    1426-    tip = None if fork else (factory._git(worktree, "show", f"{base}:{rel}") or "")
    1427-    at_fork = (factory._git(worktree, "show", f"{fork}:{rel}") or "") if fork else tip
    1428-    if mine.strip() == at_fork.strip():
    1429-        return [], None
    1430-    if tip is None:
    1431-        tip = factory._git(worktree, "show", f"{base}:{rel}") or ""
    1432-    parsed = []
    1433-    for where, text in (("the fork", at_fork), (base, tip), ("the change", mine)):
    1434-        try:
    1435-            parsed.append(tomllib.loads(text))
    1436-        except tomllib.TOMLDecodeError:
    ugrep: warning: plugins/factory/tests: No such file or directory
    tests/test_patch_round.py:794:    dict between a round's open and its end; `keys` stands in for `close_keys_set()`."""
    tests/test_modules.py:1537:def test_close_keys_are_config_keys() -> None:

### Call 23

Command:
    grep -rln "close_keys_set\|452 R1" tests | head; grep -rn "def test.*close_key\|def test.*sets_a_close" tests | head
Exit: 0
Stages: 0 0
Output:
    tests/test_patch_round.py
    tests/test_autopilot.py
    tests/test_deploy.py
    tests/test_land.py
    tests/test_autopilot.py:4463:def test_land_batch_holds_a_change_that_sets_a_close_key(tmp_path, monkeypatch) -> None:
    tests/test_modules.py:1537:def test_close_keys_are_config_keys() -> None:
    tests/test_land.py:8176:def test_a_close_key_shows_its_control_characters_escaped() -> None:
    tests/test_land.py:8187:def test_a_change_that_sets_a_close_key_carries_a_signal(tmp_path, capsys) -> None:
    tests/test_land.py:8269:def test_land_by_auto_refuses_a_change_that_sets_a_close_key(tmp_path) -> None:

### Call 24

Command:
    sed -n 8187,8230p tests/test_land.py; grep -n "close_keys_set" tests/test_deploy.py | head -5
Exit: 0
Stages: 1 0
Output:
        ) in block, out["shown"]
        assert out["shown"].count("What a close runs") == 1
        assert SETS_CLAUSE in out["details"], out["details"]


    @needs_uv
    @pytest.mark.parametrize("case", ["base moved", "other keys", "base holds it"])
    def test_a_key_only_the_base_changed_is_never_the_changes(tmp_path, capsys, case) -> None:
        """452 R2: no `commands` signal for a key the base set after the change forked (the change
        still carries its `deploy` signal), for a change editing only other keys, or for a change
        setting a key to the value the base's tip already holds."""
        root = _repo(tmp_path)
        if case == "base moved":
            _config(root, "[commands]\nland_deploy = 'make old {id}'\n")
            tree = _ready(root, "plain", "plain's")
            _deploy_main(root, "make new {id}")
        elif case == "other keys":
            _config(root, "[git]\npush = []\n")
            tree = _ready(root, "plain", "plain's")
            _sets(tree, '[git]\npush = []\n\n[review]\nsensitive = ["x/"]\n')

### Call 25

Command:
    grep -n "^def _sets\|^def _ready\|^def _repo\|^SETS_CLOSE\|^needs_uv\|^factory = \|^def _config" -A8 tests/test_land.py | head -80
Exit: 0
Stages: 0 0
Output:
    859-
    860-def _with_cases(monkeypatch, scope: list[str]) -> None:
    --
    8144:SETS_CLOSE = "[commands]\nland_deploy = '! make deploy {id}'\n\n[git]\npush = [\"close\"]\n"
    8145-SETS_SAID = (
    8146-    'sets what a close runs: commands.land_deploy: unset → "! make deploy {id}"; '
    8147-    'git.push: unset → ["close"]'
    8148-)
    8149-SETS_CLAUSE = "what its changes set for a close to run taking effect as shown"
    8150-
    8151-
    8152:def _sets(tree: Path, text: str) -> None:
    8153-    """The change's own `.sdlc/config.toml`, uncommitted as at `stage: test`, and its last review
    8154-    round's snapshot taken again, so the edit is no `unreviewed` signal."""
    8155-    (tree / ".sdlc" / "config.toml").write_text(text, encoding="utf-8", newline="\n")
    8156-    _resnap(tree)
    8157-
    8158-
    8159-def test_a_close_value_escapes_hidden_characters() -> None:
    8160-    """453: a close key's value shows each Unicode format, line or paragraph separator character

### Call 26

Command:
    sed -n 9617,9665p scripts/sdlc.py; grep -n "def pull_requests" -A30 scripts/retro.py; grep -n "LandedVia\|landedvia" scripts/metrics.py docs/FEATURES.md | head
Exit: 0
Stages: 0 0
Output:
    3018-            "rounds": "unmeasured"}  # fmt: skip
    3019-
    3020-
    3021-def _pull_text(pulls: dict | None) -> str:
    3022-    """Speed's line on the changes a pull request landed; "" with none in the window."""
    3023-    if not pulls:
    3024-        return ""
    3025-    return (
    3026-        f"Landed through a pull request: {pulls['landed']}, waiting a median "
    3027-        f"{pulls['review_wait_hours']} hours from the proposal to the merge. Approvals and review "
    3028-        "rounds are unmeasured: no commit records them."
    3029-    )
    3030-
    3031-
    3032-def _median(values: list):
    3033-    """The median of `values`, None with none."""
    3034-    return statistics.median(values) if values else None
    scripts/metrics.py:224:it: `Sdlc-LandedVia: way=pr commits=<n>`, `n` the change's own commits, those before the `Close` on
    scripts/metrics.py:228:`closing.py`, not a function here, and read back as the dict `landedvia`.
    docs/FEATURES.md:228:- **`Sdlc-LandedVia`**: a change that landed through a pull request (`way=pr`), and how many commits of its own sit before its `Close` commit (`commits=`), so its size is counted from where it landed; none on a local cl

### Call 27

Command:
    cat skills/close/pull-request.md; sed -n 1,120p skills/close/SKILL.md
Exit: 0
Output:
    `deletes` means there is nothing to say; `unknown` says why they couldn't be listed, which never
    stops a close.

    ## Step 1 — Show it

    Show the human: the change, the worktree and branch that will go, the commit `main` will move to,
    where the change will be mirrored (or why it won't be), what `close_list` found, the command
    `cleanup` will run when `cleanup.runs` is true (or `cleanup.because`), and every refusal. When
    `deletes` lists any path, show every one, `ignored` first, saying the merge removes them from the
    main checkout's disk and history keeps them. When `push.on` is true, show what the push will send to `push.remote`:
    `push.unpushed.ahead`, one commit a line, the coming `Close` (or `Drop`) commit first, then the
    change's own, then anything else `main` holds that the remote doesn't (inbox commits, another
    change's close). It is all of it: git pushes the branch, not one change. With
    `push.unpushed` null, say there's no tracking ref to list them from, and the push still goes. **If there are refusals, stop here** and say what each needs: `/sdlc:ship` first, commit
    or remove the stray files, put the main checkout on `main` and commit what's in it, rebase the
    branch onto `main` and ship again, fix `archive` in `.sdlc/config.toml`, or, for an `archive:`
    refusal with `archive.target` `github`, put `gh` on the PATH of the process that runs close, or add
    a remote on github.com, and close again.

    ## Step 2 — WAIT for explicit approval

### Call 28

Command:
    sed -n 120,255p skills/close/SKILL.md
Exit: 0
Output:
    `/reload-plugins` in each open session when its `enabledPlugins` moved, and a new session for
    any other setting that must take effect now, between stages as for skills; `hosts`, the files named, which reach a host only through `/sdlc:setup` there, and
    `status` there won't nudge until the version moves; `unknown`, its reason, and that the human
    reads the change's diff to see which of these apply. Say nothing about it when the report has
    none.

    Be explicit about what was pushed (or that nothing was), and that nothing was tagged.

    ## Out of scope

    - `git push` from this skill, or tags. Never: the script's own push steps are the only ones, the
      base branch's when `git.push` names close, and the change's own branch when it lands through a
      pull request.
    - Merging, approving or reviewing a pull request, or changing a setting on GitHub: a person's.
    - `--force`, `git branch -D`, `ExitWorktree` with `remove`.
    - Running `commands.close_cleanup` from this skill's bash, or deleting anything other than the
      change's own folder, which only `sdlc.py close` removes, in a commit, once the change is on
      `main`. The cleanup is run by `sdlc.py close` behind the yes that named it, or by the human.
    - Starting a drop: writing its reason and committing it is `/sdlc:drop`, which has the `Edit`
      this skill doesn't.

### Call 29

Command:
    sed -n 12410,12445p scripts/sdlc.py; grep -n "closing.cmd_close(" scripts/*.py; grep -n "def _handoff" -A40 scripts/closing.py | grep -n "argv\|_own_script" 
Exit: 0
Stages: 0 0
Output:
            action="store_true",
            help="finish a change its pull request merged in another shape, which nothing counts",
        ),
        arg(
            "--approved",
            metavar="KEY",
            help="--check's `approves`, once its question was answered yes: the deploy and cleanup "
            "commands it named, and the commits it named to fold",
        ),
    )
    def cli_close(root: Path, home: Path, args) -> int:
        return closing.cmd_close(root, args.id, args.check, args.unrecorded, args.approved)


    @command(
        "retro",
        "what the retrospective counts since the last one, as JSON; writes nothing",
    scripts/sdlc.py:12440:    return closing.cmd_close(root, args.id, args.check, args.unrecorded, args.approved)
    1:1096:def _handoff(main: Path, argv: list[str], ran: str, report: dict, release=None) -> int:
    25:1120-        [*sdlc._script_cmd(), str(script), "close", *argv],

### Call 30

Command:
    grep -n "PROPOSAL_LIFECYCLE" -B3 -A30 docs/PROCESS.md | head -60; grep -rn "def test.*diagram" tests | head
Exit: 0
Stages: 0 0
Output:
    283-    proposed
    284-    stale
    285-    merged
    286-    closed
    287-    state "merged, proposed, stale or closed" as any_1
    288-    [*] --> proposed: close
    289-    stale --> proposed: close
    290-    proposed --> stale: by hand
    291-    proposed --> merged: by hand
    292-    stale --> merged: by hand
    293-    proposed --> closed: by hand
    294-    stale --> closed: by hand
    295-    closed --> proposed: by hand
    296-    any_1 --> [*]: close
    297-```
    298-
    299-### A release's pull request: `RELEASE_LIFECYCLE`
    300-
    301-Where the base branch's `[git] land` is `"pr"`, release's own record, what GitHub says of its pull
    tests/test_lifecycles.py:112:def test_the_diagram_draws_every_transition() -> None:

### Call 31

Command:
    sed -n 953,1056p scripts/closing.py; sed -n 1096,1172p scripts/closing.py
Exit: 0
Output:
            child.stderr.close()
        child.stdout.close()
        try:
            out = json.loads("".join(printed))
        except ValueError:
            out = None
        if isinstance(out, dict):
            out.setdefault("ran", RAN[ran])  # the innermost close says what ran it
            print(sdlc._json_text(out))
            return code
        why = said[-1].strip() if said else f"exited {code}"
        if ran == "home":
            report["refusals"].append(f"main's sdlc.py didn't run: {why}")
        else:
            number = str(report.get("change") or "").split("-")[0]
            report["refusals"].append(
                f"merged code didn't run: {why}; main is merged, rerun /sdlc:close {number}"
            )
        print(sdlc._json_text(report))
        return 1

### Call 32

Command:
    sed -n 1636,1700p scripts/trackers/github.py
Exit: 0
Output:
                return None, change["error"]
            marker, body, comments = change["marker"], change["body"], change["comments"]
            name = change["name"]
            reason = "not planned" if change.get("stage") == "dropped" else "completed"
            if change.get("stage") == "dropped" and change.get("seed_body") is not None:
                return self._archive_seed(change)
            issue = self._change_issue(change)
            if issue is None:
                return None, (
                    f"no issue {int(change['id'])} labelled {ARCHIVE_LABEL} and marked for {name}"
                )
            land = self._landing(change)
            url = issue["url"]
            shut = issue["state"] == "CLOSED"
            if shut:
                self.closed_because = None  # closed already: close closes nothing now
            # A dropped change's issue can be the only record there is, so one closed before the reason
            # was written, by hand or by an earlier sync, is filled in first. On an issue someone
            # filed, only the text above their part is compared (585 R8).
            have = issue.get("body") or ""

### Call 33

Command:
    sed -n 200,240p tests/fake_gh.py; sed -n 300,330p tests/fake_gh.py; grep -n "land = \|land.get" tests/fake_gh.py | head -5; grep -n "CONFIG_KEYS = \|^CONFIG_KEYS" scripts/sdlc.py
Exit: 0
Output:
            done(1)
        if args[0] == "label":
            done()
        if args[:2] == ["run", "list"]:
            # The workflow runs the state holds, as `gh run list --json` gives them; the tracker
            # keeps only the tip's own. FAKE_GH_SLEEP hangs first, as a slow network does.
            sleep = float(env.get("FAKE_GH_SLEEP") or 0)
            if sleep > 0:
                hang("sleep", sleep)
            if fail == "run":
                warn("boom")
                done(1)
            done(out=st["runs"] if isinstance(st.get("runs"), str) else json.dumps(st.get("runs", [])))
        if args[:2] == ["auth", "token"]:
    422:    land = st.get("land", {})
    426:        if land.get("rules") == "fail":
    429:        done(out=json.dumps(land.get("rules", [])))
    432:        reviews = land.get("reviews", "off")
    440:        branch = land.get("branch", "unprotected")
    272:CONFIG_KEYS: dict[str, dict[str, object]] = {

### Call 34

Command:
    sed -n 1,60p tests/test_config_resolution.py | head -70; grep -n "land_facts\|def _tracker\|^def _gh\|^sdlc = \|^github = \|_tracker_module" tests/test_archive.py | head -20; grep -n "way=pr\|def test.*refus" tests/test_checkout.py | head -20
Exit: 0
Stages: 0 0
Output:
        assert out["docs"]["review"]["source"] == "plugin"
        assert Path(out["docs"]["review"]["path"]) == sdlc.GUIDE_DIR / "review.md"
        assert Path(out["docs"]["review"]["path"]).is_file()
        assert out["docs"]["review"]["guide"] is None, "the guide alone, read once"
        process = out["docs"]["process"]
        assert (process["exists"], process["layout"]) == (False, "answers")
        assert Path(process["guide"]) == sdlc.GUIDE_DIR / "process.md", "the guide with no answers"


    def test_a_missing_policy_doc_is_reported_not_defaulted(tmp_path: Path, capsys):
        _, out = _config(tmp_path, capsys)
        assert out["docs"]["policy"] == {"path": "CLAUDE.md", "exists": False, "source": "host"}
        assert [d["path"] for d in out["docs"]["context"]] == [
            "CLAUDE.md",
    44:sdlc = _load()
    222:def test_it_refuses_and_changes_nothing(tmp_path, capsys, monkeypatch, case) -> None:
    272:def test_a_close_that_isn_t_a_proposal_is_refused(
    283:    main, via = _git(remote, "rev-parse", "main"), "Sdlc-LandedVia: way=pr commits=1"
    289:        "way": body.replace("way=pr", "way=local"),
    576:def test_a_dropped_change_s_close_that_can_t_read_it_refuses(

### Call 35

Command:
    sed -n 265,320p tests/test_checkout.py; grep -n "def _tracker\|GitHubTracker\|_tracker_module(\"github\")\|def test_land_facts" tests/test_archive.py | head
Exit: 0
Stages: 1 0
Output:
        assert code == 1 and f"Close {NAME}" in err and said in err, err
        assert _kept(second) == before
        # The same commit with nothing wrong is taken.
        _remade(remote, tip, f"{tip}^", body=f"Sdlc-Base: {main}\n{via}")
        assert _checkout(second, "001", capsys)[0] == 0


    # ---------------------------------------------------------------- numbering


    @pytest.mark.parametrize("last", ["000", "009"])
    def test_it_claims_no_number(tmp_path, capsys, last) -> None:
        """R18: the main checkout's counter is byte for byte as it was, below the change's number or
        above it, and `next` is never lower than it would have been."""
        _pushed(pr._repo(tmp_path, LOCAL))
        second = _second(tmp_path)
        counter = second / ".sdlc" / "last-id"
        counter.write_text(f"{last}\n", encoding="utf-8")
        _git(second, "add", "-A")
        _git(second, "commit", "-q", "-m", "a counter of its own")

### Call 36

Command:
    sed -n 255,266p tests/test_checkout.py; grep -n "land_facts" tests/*.py | head -5
Exit: 0
Stages: 0 0
Output:
        _git(bare, "update-ref", f"refs/heads/{NAME}", sha)


    @pytest.mark.parametrize(
        "part, said",
        [
            ("two parents", "2 parents"),
            ("no trailers", "Sdlc-LandedVia"),
            ("way", "Sdlc-LandedVia"),
            ("count unread", "Sdlc-LandedVia"),
            ("no base", "Sdlc-Base"),
            ("base elsewhere", "Sdlc-Base"),
    tests/test_pull_request.py:3140:    return _tracker(home).land_facts(base, SINCE, 15.0)
    tests/test_pull_request.py:3153:def test_land_facts_reads_each_fact(tmp_path, fake, land, requires_pr, protected) -> None:
    tests/test_pull_request.py:3172:def test_land_facts_stops_once_a_team_is_seen(tmp_path, fake) -> None:
    tests/test_pull_request.py:3180:def test_land_facts_reads_a_second_author_on_page_two(tmp_path, fake) -> None:
    tests/test_pull_request.py:3188:def test_land_facts_reads_one_author_to_the_window_s_end(tmp_path, fake) -> None:

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_checkout.py")
    t = p.read_text()
    t = t.replace('''        ("way", "Sdlc-LandedVia"),
            ("count unread"''', '''        ("way", "Sdlc-LandedVia"),
            ("way direct", "Sdlc-LandedVia"),
            ("count unread"''', 1)
    t = t.replace('''        "way": body.replace("way=pr", "way=local"),
    ''', '''        "way": body.replace("way=pr", "way=local"),
            # 682 R17: a direct landing's `Close` is never one to adopt.
            "way direct": body.replace("way=pr commits=1", "way=direct"),
    ''', 1)
    p.write_text(t)
    EOF
    grep -n "way direct" tests/test_checkout.py
Exit: 0
Output:
    264:        ("way direct", "Sdlc-LandedVia"),
    292:        "way direct": body.replace("way=pr commits=1", "way=direct"),

### Call 38

Command:
    grep -n "^def closed_changes\|^def unreleased\|^def load_config" -A6 scripts/sdlc.py; grep -n "^sdlc\|^def _load\|^retro\|^metrics" tests/test_archive.py | head
Exit: 0
Stages: 0 0
Output:
    694-    cfg = {section: dict(keys) for section, keys in CONFIG_KEYS.items()}
    695-    data, error = _config_data(root)
    --
    10448:def closed_changes(
    10449-    home: Path, since: str | None, trunk: str | None, read: bool = True
    10450-) -> list[dict]:
    10451-    """Every change closed on the base branch `trunk` after `since` (all of it when None), oldest
    10452-    first, from history alone: each `Close NNN-slug` commit on the base's first-parent line names
    10453-    one, and its parent, the change's own commit, holds the intent. First parent only: close
    10454-    fast-forwards, and a pull request merges by rebase (527), so the base's own line is every
    --
    10689:def unreleased(home: Path, cfg: dict, open_ids: list[str] | None = None, read: bool = True) -> dict:
    10690-    """Every change landed on main since the current version's tag, from history, with the bump
    10691-    they add up to. Read-only. `next` is set only when nothing stands in the way of a release.
    10692-    `open_ids`, when the caller has them (`status`), saves reading the changes twice; without
    10693-    them, the open changes come from the change folders alone (`_open_change_names()`), never
    10694-    through `analyze()`, which reads the register; `read=False` lists without reading intents,
    10695-    which is all `status` needs while nothing is configured.
    37:def _load():
    44:sdlc = _load()

### Call 39

Command:
    sed -n 10455,10475p scripts/sdlc.py; sed -n 10696,10720p scripts/sdlc.py; grep -n "def test_.*retro\|pull_requests" tests/test_pull_request.py | head
Exit: 0
Stages: 0 0
Output:
            "changes": [],
            "open": [],
            "problems": [],
            "missing": None,
            "configure": None,
            "bump": None,
            "next": None,
            "nothing": False,
            "due": None,
        }
        trunk = cfg["git"]["base"]
        if open_ids is None:
            open_ids = _open_change_names(home)
        # A bad registry blocks the bump the way a bad intent does: release can't tell what is due.
        reg = deprecations(home, cfg)
        units = named_units(cfg)
    846:def test_a_tracker_with_no_pull_requests_is_named(tmp_path, fake, capsys, monkeypatch) -> None:
    2861:def test_the_retrospective_counts_the_review_wait(
    2869:    assert out["pull_requests"] == {
    2887:    assert len(out["changes"]) == 1 and "pull_requests" not in out

### Call 40

Command:
    sed -n 10476,10510p scripts/sdlc.py; grep -n "^retro = \|^def _load_retro\|^metrics = \|^closing = " scripts/sdlc.py; grep -n '"changes"' scripts/sdlc.py | sed -n 1,5p
Exit: 0
Stages: 0 0
Output:
                    "measured_at": measured_at,
                }
            )
        return found


    # The fields `closed_changes()` reads of each commit on the walk; with `read`, `_walk()` adds the
    # full id, the full parents and the body after them.
    WALK_FORMAT = "%h%x00%p%x00%cs%x00%cI%x00%aI%x00%s"


    11814:metrics = _load_metrics()
    11837:def _load_retro():
    11847:retro = _load_retro()
    11862:closing = _load_closing()
    3241:        "changes": changes,
    6227:    return {"changes": changes, "running": running, "command": command,
    6237:    for i, c in enumerate(train["changes"], 1):
    10705:        "changes": [],
    10726:        out["changes"] = _landed(home, out["since"], trunk, read)

### Call 41

Command:
    grep -n "^def _change_record" -A25 scripts/sdlc.py | grep -n '"name"\|"id"\|return' | head
Exit: 0
Stages: 0 0 0
Output:
    6:10402-    rec: dict = {"id": m.group(1), "slug": m.group(2), "name": name, "title": "", "tier": None}
    11:10407-        return rec
    18:10414-        return rec

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_direct_landing.py")
    t = p.read_text()
    t = t.replace('assert landed["name"] == branch and landed["close_sha"] == close, landed',
                  'assert landed["name"] == branch and close.startswith(landed["close_sha"]), landed')
    t = t.replace('assert sdlc._load_retro().pull_requests(', 'assert sdlc.retro.pull_requests(')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_direct_landing.py -x -n 4 2>&1 | tail -15
Exit: 0
Stages: 2 0
Output:
            code, out = _check(root, capsys, monkeypatch)
            assert code == 0, out
    >       question, direct = out["question"], out["direct"]
                                                ^^^^^^^^^^^^^
    E       KeyError: 'direct'

    <path-to-clone>/.claude/worktrees/682-qualifying-account-lands-directly-under-pr/tests/test_direct_landing.py:156: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_direct_landing.py::test_direct_is_offered_by_rank_and_never_on_an_unknown_role[write]
    FAILED tests/test_direct_landing.py::test_direct_is_offered_by_rank_and_never_on_an_unknown_role[admin]
    FAILED tests/test_direct_landing.py::test_the_key_is_read_from_the_base_branch_alone[remote unparsable]
    FAILED tests/test_direct_landing.py::test_a_qualifying_account_gets_the_third_answer_and_its_own_key
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 4 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    !!!!!!!!!!!! xdist.dsession.Interrupted: stopping after 1 failures !!!!!!!!!!!!!
    4 failed, 2 passed in 1.83s

### Call 43

Command:
    grep -n "^def test_\|^@pytest" tests/test_config_resolution.py | tail -5; tail -20 tests/test_archive.py; sed -n 30,50p tests/test_archive.py; grep -n "LEASED_CALLERS =" -A8 tests/test_skills.py
Exit: 0
Output:
        spec.loader.exec_module(mod)
        return mod


    sdlc = _load()


    def _git(root: Path, *args: str, input: str | None = None) -> str:
        out = subprocess.run(
            ["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@t", *args],
            capture_output=True,
    911:LEASED_CALLERS = {
    912-    "_propose", "_propose_release", "_drop_release_branch", "_push_record", "_drop_record_branch",
    913-}  # fmt: skip
    914-
    915-
    916-def _push_faults(sources: list[str]) -> list[str]:
    917-    """What is wrong with the core's pushes: more than `_push()`'s, unforced, and
    918-    `_push_change()`'s, forced only by a lease that names a commit; or another caller of that."""
    919-    faults = []

### Call 44

Command:
    sed -n 700,720p tests/test_config_resolution.py; grep -n "subprocess\|^import\|^from" tests/test_archive.py | head
Exit: 0
Stages: 0 0
Output:
        (tmp_path / ".sdlc" / "config.toml").write_text('[git]\npush = ["ship"]\n')
        cfg, warnings, _ = sdlc.load_config(tmp_path)
        assert cfg["git"]["push"] == [] and "git.push must be a list of close and release" in warnings


    # ── 313: a host's own skills' cases ──────────────────────────────────────────────────────────


    def test_a_hosts_cases_table_is_read_with_no_warning(tmp_path: Path, capsys):
        """313 R1: `[cases] scope` and `run` are known keys, shown by `config`; a value that isn't a
    19:from __future__ import annotations
    21:import importlib.util
    22:import json
    23:import os
    24:import re
    25:import shutil
    26:import subprocess
    27:import sys
    28:from datetime import UTC, date, datetime
    29:from pathlib import Path

### Call 45

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_config_resolution.py")
    t = p.read_text()
    anchor = "\n\n# ── 313: a host's own skills' cases"
    new = '''


    @pytest.mark.parametrize("value, kept", [
        (None, None), ('"admin"', "admin"), ('"maintain"', "maintain"), ('"write"', "write"),
        ('"triage"', None), ('"read"', None), ('"owner"', None), ("true", None), ("3", None),
    ])  # fmt: skip
    def test_git_direct_takes_three_roles_and_warns_on_any_other(tmp_path: Path, capsys, value, kept):
        """682 R1: `[git] direct` is unset by default and takes `admin`, `maintain` or `write`; any
        other value is a warning naming the three, and the key reads as unset. `config` shows it only
        once set."""
        (tmp_path / ".sdlc").mkdir()
        text = "" if value is None else f"[git]\\ndirect = {value}\\n"
        (tmp_path / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
        cfg, warnings, _ = sdlc.load_config(tmp_path)
        assert cfg["git"]["direct"] == kept
        warned = [w for w in warnings if "git.direct" in w]
        if kept is not None or value is None:
            assert not warned, warned
        else:
            assert len(warned) == 1 and all(r in warned[0] for r in ("admin", "maintain", "write"))
        _, out = _config(tmp_path, capsys)
        assert out["git"].get("direct") == kept and ("direct" in out["git"]) is (kept is not None)'''
    assert anchor in t
    t = t.replace(anchor, new + anchor, 1)
    p.write_text(t)

    p = Path("tests/test_archive.py")
    t = p.read_text()
    t += '''

    @pytest.mark.parametrize("said, role", [
        ("ADMIN", "admin"), ("MAINTAIN", "maintain"), ("WRITE", "write"), ("TRIAGE", "triage"),
        ("READ", "read"), ("OWNER", None), ("", None), ("fail", None), ("signed out", None),
        ("not json", None), ("timeout", None),
    ])  # fmt: skip
    def test_permission_reads_the_viewer_s_role_and_nothing_else_counts(
        tmp_path, gh, monkeypatch, said, role
    ) -> None:
        """682 R4: the GitHub tracker's `permission()` reads the signed-in account's role on the repo
        from one `gh repo view --json viewerPermission` given its timeout: one of GitHub's five roles,
        or None with why for another value, a failed or signed-out `gh`, a timeout, or no JSON."""
        (tmp_path / "gh.json").write_text(
            json.dumps({"issues": [], "calls": [], "role": said}), encoding="utf-8"
        )
        found = sdlc._tracker_module("github").make(tmp_path, {"archive": {"target": "github"}})
        if said == "timeout":

            def hangs(self, *args, stdin=None, timeout=None):
                raise subprocess.TimeoutExpired(["gh", *args], timeout)

            monkeypatch.setattr(type(found), "_gh", hangs)
        answer = found.permission(7.0)
        assert answer["role"] == role and set(answer) == {"role", "why"}, answer
        assert (answer["why"] is None) is (role is not None), answer
        if said == "timeout":
            assert "timed out" in answer["why"], answer
            return
        calls = [c for c in gh()["calls"] if c[:2] == ["repo", "view"]]
        assert calls == [["repo", "view", "--json", "viewerPermission"]], calls
    '''
    p.write_text(t)
    EOF
    grep -n "^def test_a_local_land_leaves\|^def test_the_change_that_turns_it_on" tests/test_pull_request.py
Exit: 0
Output:
    78:def test_a_local_land_leaves_config_s_output_as_it_was(tmp_path, capsys, value) -> None:
    202:def test_the_change_that_turns_it_on_lands_here(

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_pull_request.py")
    t = p.read_text()
    anchor = "\n\ndef test_a_local_close_that_stopped_past_its_merge_stays_local("
    new = '''


    def test_a_tag_named_as_the_base_branch_never_decides_the_route(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """682 R7: `land` is read at `refs/heads/<base>`, so a tag `main` on a commit whose config says
        `local`, beside the branch `main` that says `pr`, never sends the change the local way."""
        root = _repo(tmp_path)
        _shipped(root)
        _git(root, "checkout", "-q", "-b", "side")
        (root / ".sdlc" / "config.toml").write_text(GITHUB, encoding="utf-8")
        _git(root, "commit", "-q", "-am", "local on the side")
        _git(root, "tag", "main")
        _git(root, "checkout", "-q", "main")
        _git(root, "branch", "-q", "-D", "side")
        _, out = _close(root, "001", capsys, monkeypatch, check_only=True)
        assert out.get("land") == "pr", out'''
    assert anchor in t
    t = t.replace(anchor, new + anchor, 1)
    p.write_text(t)

    p = Path("tests/test_modules.py")
    t = p.read_text()
    old = '''    assert len(keys) == 9 and len(set(keys)) == 9 and ("git", "land") in keys, keys'''
    new = '''    assert len(keys) == 10 and len(set(keys)) == 10 and ("git", "land") in keys, keys
        # 682 R3: who is offered a direct landing is a close key too.
        assert ("git", "direct") in keys, keys'''
    assert old in t
    t = t.replace(old, new, 1)
    p.write_text(t)

    p = Path("tests/test_skills.py")
    t = p.read_text()
    old = '''    callers = _callers_of(sources, "_push")
        assert callers == {"cmd_publish", "_step_push", "cmd_release", "_push_tags"}, callers'''
    new = '''    callers = _callers_of(sources, "_push")
        assert callers == {"cmd_publish", "_step_push", "cmd_release", "_push_tags", "_push_direct"}, (
            callers
        )
        # 682 R19: a direct landing's one push, of its `Close` to the base branch alone, behind close's
        # own answer, whatever `git.push` says.
        assert _callers_of(sources, "_push_direct") == {"_land_direct"}
        direct = _function(_defining(sources, "_push_direct"), "_push_direct")
        assert 'f"{close}:refs/heads/{c.trunk}"' in direct, direct'''
    assert old in t
    t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    grep -n "def test_a_change_that_sets_a_close_key_carries_a_signal" tests/test_land.py
Exit: 0
Output:
    8187:def test_a_change_that_sets_a_close_key_carries_a_signal(tmp_path, capsys) -> None:

### Call 47

Command:
    grep -n "^def _base\b\|^def _base(" -A15 plugins/factory/scripts/factory.py | head -25
Exit: 0
Stages: 0 0
Output:
    1582:def _base(root: Path) -> str | None:
    1583-    """The branch a change lands on: `[git] base` in the main checkout's `.sdlc/config.toml`
    1584-    (`main_checkout()`), never a change's worktree's, which would let a change pick whose policy
    1585-    governs it (367); else `main` when it exists. None when neither is a branch here."""
    1586-    return _base_tip(root)[0]
    1587-
    1588-
    1589-def _base_tip(root: Path) -> tuple[str | None, str | None]:
    1590-    """`_base()`'s branch and its tip's commit id, which the same `rev-parse --verify` prints
    1591-    (388 R5); `(None, None)` when there is no base branch."""
    1592-    try:
    1593-        data = tomllib.loads((main_checkout(root) / SDLC_CONFIG).read_text(encoding="utf-8"))
    1594-    except (OSError, tomllib.TOMLDecodeError):
    1595-        data = {}
    1596-    git = data.get("git")
    1597-    named = git.get("base") if isinstance(git, dict) else None

### Call 48

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    t = p.read_text()
    anchor = "\n\ndef test_a_change_that_sets_a_close_key_carries_a_signal(tmp_path, capsys) -> None:"
    new = '''


    def test_a_change_that_sets_who_lands_directly_names_it(tmp_path) -> None:
        """682 R3: a change that sets `[git] direct` in its own config is named by `close_keys_set()`,
        so the landing question shows it as it shows every other close key."""
        root = _repo(tmp_path)
        tree = tmp_path / "001-thing"
        _git(root, "worktree", "add", "-q", "-b", "001-thing", str(tree))
        (tree / ".sdlc").mkdir()
        (tree / ".sdlc" / "config.toml").write_text('[git]\\ndirect = "write"\\n', encoding="utf-8")
        assert factory.landing.close_keys_set(tree) == (
            [{"key": "git.direct", "base": "unset", "lands": '"write"'}], None,
        )  # fmt: skip'''
    assert anchor in t
    t = t.replace(anchor, new + anchor, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_land.py::test_a_change_that_sets_who_lands_directly_names_it tests/test_modules.py::test_close_keys_are_config_keys "tests/test_config_resolution.py::test_git_direct_takes_three_roles_and_warns_on_any_other" tests/test_archive.py::test_permission_reads_the_viewer_s_role_and_nothing_else_counts tests/test_pull_request.py::test_a_tag_named_as_the_base_branch_never_decides_the_route tests/test_skills.py::test_only_the_named_steps_push 2>&1 | grep -E "FAILED|passed|failed|Error" | head -40
Exit: 0
Stages: 5 1 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 19, in <module>
    AssertionError

### Call 49

Command:
    sed -n 8185,8188p tests/test_land.py | cat -A | cut -c1-120
Exit: 0
Stages: 0 0 0
Output:
    ␊
    @needs_uv␊
    def·test_a_change_that_sets_a_close_key_carries_a_signal(tmp_path,·capsys)·->·None:␊
    ····"""452·R1,·R6:·a·change·whose·own·config·sets·`land_deploy`·and·`git.push`·carries·one␊

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    t = p.read_text()
    anchor = "\n\n@needs_uv\ndef test_a_change_that_sets_a_close_key_carries_a_signal(tmp_path, capsys) -> None:"
    new = '''


    def test_a_change_that_sets_who_lands_directly_names_it(tmp_path) -> None:
        """682 R3: a change that sets `[git] direct` in its own config is named by `close_keys_set()`,
        so the landing question shows it as it shows every other close key."""
        root = _repo(tmp_path)
        tree = tmp_path / "001-thing"
        _git(root, "worktree", "add", "-q", "-b", "001-thing", str(tree))
        (tree / ".sdlc").mkdir()
        (tree / ".sdlc" / "config.toml").write_text('[git]\\ndirect = "write"\\n', encoding="utf-8")
        assert factory.landing.close_keys_set(tree) == (
            [{"key": "git.direct", "base": "unset", "lands": '"write"'}], None,
        )  # fmt: skip'''
    assert anchor in t
    t = t.replace(anchor, new + anchor, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_land.py::test_a_change_that_sets_who_lands_directly_names_it tests/test_modules.py::test_close_keys_are_config_keys "tests/test_config_resolution.py::test_git_direct_takes_three_roles_and_warns_on_any_other" tests/test_archive.py::test_permission_reads_the_viewer_s_role_and_nothing_else_counts tests/test_pull_request.py::test_a_tag_named_as_the_base_branch_never_decides_the_route tests/test_skills.py::test_only_the_named_steps_push 2>&1 | grep -E "^FAILED|passed|failed|^E " | head -40
Exit: 0
Stages: 1 0 0
Output:
    E       AttributeError: 'Tracker' object has no attribute 'permission'
    E       assert ([], None) == ([{'key': 'gi...ite"'}], None)
    E
    E         At index 0 diff: [] != [{'key': 'git.direct', 'base': 'unset', 'lands': '"write"'}]
    E         Use -v to get more diff
            or None with why for another value, a failed or signed-out `gh`, a timeout, or no JSON."""
    E       AttributeError: 'Tracker' object has no attribute 'permission'
            or None with why for another value, a failed or signed-out `gh`, a timeout, or no JSON."""
    E       AttributeError: 'Tracker' object has no attribute 'permission'
            or None with why for another value, a failed or signed-out `gh`, a timeout, or no JSON."""
    E       AttributeError: 'Tracker' object has no attribute 'permission'
    E       AssertionError: (('commands', 'land_deploy'), ('commands', 'land_deploy_handover'), ('commands', 'close_cleanup'), ('commands', 'close_cleanup_runs'), ('archive', 'target'), ('archive', 'command'), ...)
    E       assert (9 == 10)
    E        +  where 9 = len((('commands', 'land_deploy'), ('commands', 'land_deploy_handover'), ('commands', 'close_cleanup'), ('commands', 'close_cleanup_runs'), ('archive', 'target'), ('archive', 'command'), ...))
            or None with why for another value, a failed or signed-out `gh`, a timeout, or no JSON."""
    E       AttributeError: 'Tracker' object has no attribute 'permission'
            or None with why for another value, a failed or signed-out `gh`, a timeout, or no JSON."""
    E       AttributeError: 'Tracker' object has no attribute 'permission'
    E       AssertionError: {'_push_tags', '_step_push', 'cmd_publish', 'cmd_release'}
    E       assert {'_push_tags'...'cmd_release'} == {'_push_direc...'cmd_release'}

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    old = '''        "land": "local",
            # `status` and close's report suggest a push'''
    new = '''        "land": "local",
            # Where `land` is `pr`, the lowest GitHub role (`DIRECT_FLOORS`) close also offers `yes,
            # land it directly` (682): its `Close` pushed to the base branch, no pull request. Unset,
            # nobody. Read from the base branch, and only decides the offer: GitHub's reply to the push
            # is the authority, so the key is no boundary.
            "direct": None,
            # `status` and close's report suggest a push'''
    assert old in t; t = t.replace(old, new, 1)
    old = '''LAND_MODES = ("local", "pr")
    '''
    new = '''LAND_MODES = ("local", "pr")
    # GitHub's roles on a repo, lowest first (682), and those `[git] direct` may name as its floor.
    ROLES = ("read", "triage", "write", "maintain", "admin")
    DIRECT_FLOORS = ROLES[2:]
    '''
    assert old in t; t = t.replace(old, new, 1)
    old = '''            elif key in BOOL_KEYS:'''
    new = '''            elif (section, key) == ("git", "direct"):
                    if value in DIRECT_FLOORS:
                        cfg[section][key] = value
                    else:
                        warnings.append(f"git.direct must be {', '.join(DIRECT_FLOORS[:-1])} or "
                                        f"{DIRECT_FLOORS[-1]}, got {value!s}")  # fmt: skip
                elif key in BOOL_KEYS:'''
    assert old in t; t = t.replace(old, new, 1)
    old = '''        # `land` only once it isn't the default, so a host that never set it sees nothing new.
            "git": {k: v for k, v in cfg["git"].items() if (k, v) != ("land", LAND_MODES[0])},'''
    new = '''        # `land` and `direct` only once set, so a host that never set them sees nothing new.
            "git": {
                k: v for k, v in cfg["git"].items()
                if (k, v) not in (("land", LAND_MODES[0]), ("direct", None))
            },  # fmt: skip'''
    assert old in t; t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    grep -n '"direct"' scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
    438:        "direct": None,
    782:            elif (section, key) == ("git", "direct"):
    1134:            if (k, v) not in (("land", LAND_MODES[0]), ("direct", None))

### Call 52

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    t = p.read_text()
    old = '''    ("archive", "target"), ("archive", "command"), ("git", "push"), ("git", "land"),
        ("release", "remote"),'''
    new = '''    ("archive", "target"), ("archive", "command"), ("git", "push"), ("git", "land"),
        ("git", "direct"), ("release", "remote"),'''
    assert old in t; t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    sed -n 1308,1320p plugins/factory/scripts/landing.py
Exit: 0
Output:
            return None
        return re.sub(r"^!\s*", "", command) if command.strip() else None


    # The close keys (452): what decides the host commands `sdlc.py close` runs for a landed change,
    # its deploy and cleanup (read from the base branch before its merge) and its archive, push and
    # the remote it pushes to (read from the main checkout as it starts; `release.remote`, D2), or how
    # its deploy's exit is read (`land_deploy_handover`, read with the deploy, 522), or whether a
    # change lands through a pull request at all (`git.land`, 527), so an earlier
    # change in a batch sets them for a later close. Copies of `sdlc.py`'s `CONFIG_KEYS`
    # names, pinned by a test.
    CLOSE_KEYS = (
        ("commands", "land_deploy"), ("commands", "land_deploy_handover"),

### Call 53

Command:
    grep -n "LAND_FACTS\b\|LAND_PAGES =\|^CI_FIELDS\|^LAND_PAGE" scripts/trackers/github.py | head
Exit: 0
Stages: 0 0
Output:
    85:CI_FIELDS = "databaseId,workflowName,status,conclusion,url,headSha"
    130:LAND_PAGE = 100
    131:LAND_PAGES = 10

### Call 54

Command:
    sed -n 125,135p scripts/trackers/github.py
Exit: 0
Output:
        "mutation($id: ID!, $head: GitObjectID) { enablePullRequestAutoMerge(input: "
        "{pullRequestId: $id, expectedHeadOid: $head, mergeMethod: REBASE}) { clientMutationId } }"
    )
    # How many of the base branch's commits `land_facts()` reads a page, GitHub's largest, and at
    # most how many pages, so a long history is ten reads at worst.
    LAND_PAGE = 100
    LAND_PAGES = 10
    # A check's or a commit status's words that are not a pass: still going, and failed.
    PR_PENDING = ("PENDING", "EXPECTED")
    PR_PASSED = ("SUCCESS", "NEUTRAL", "SKIPPED")

### Call 55

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/trackers/github.py")
    t = p.read_text()
    old = '''LAND_PAGE = 100
    LAND_PAGES = 10
    '''
    new = '''LAND_PAGE = 100
    LAND_PAGES = 10
    # The roles GitHub gives an account on a repo (682), as `viewerPermission` names them, lowest first.
    ROLES = ("READ", "TRIAGE", "WRITE", "MAINTAIN", "ADMIN")
    '''
    assert old in t; t = t.replace(old, new, 1)
    old = '''    def _requires_pr(
            self, repo: str, branch: str, protected: bool | None, timeout: float'''
    new = '''    def permission(self, timeout: float) -> dict:
            """The signed-in account's role on the repo, `{role, why}` (682): `role` one of `ROLES`,
            lower-cased, from one `gh repo view --json viewerPermission` given `timeout` seconds; None,
            with why, for any other value, a timeout, a `gh` that fails or is signed out, or no JSON.
            Close offers a direct landing by it; GitHub's reply to the push is still the authority.
            Reads alone."""
            seen, said = self._read("repo", "view", "--json", "viewerPermission", timeout=timeout)
            role = seen.get("viewerPermission") if isinstance(seen, dict) else None
            if role in ROLES:
                return {"role": role.lower(), "why": None}
            if seen is not None:
                said = f"GitHub gave {role!r} as the account's role, not one of {', '.join(ROLES)}"
            return {"role": None, "why": said or "GitHub said nothing of the account's role"}

        def _requires_pr(
            self, repo: str, branch: str, protected: bool | None, timeout: float'''
    assert old in t; t = t.replace(old, new, 1)
    old = '''base branch requires pull requests, who owns the repo and who commits to it (`land_facts()`),
    reads alone. It never'''
    new = '''base branch requires pull requests, who owns the repo and who commits to it (`land_facts()`),
    and, for close's direct landing (682), the signed-in account's role on the repo (`permission()`),
    reads alone. It never'''
    assert old in t; t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_archive.py::test_permission_reads_the_viewer_s_role_and_nothing_else_counts "tests/test_config_resolution.py::test_git_direct_takes_three_roles_and_warns_on_any_other" tests/test_modules.py::test_close_keys_are_config_keys tests/test_land.py::test_a_change_that_sets_who_lands_directly_names_it 2>&1 | grep -E "^FAILED|passed|failed|^E " | head -20
Exit: 0
Stages: 0 0 0
Output:
    22 passed in 0.68s

### Call 56

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/run_records.py")
    t = p.read_text()
    old = '''# first run is simply run again. `by hand` is a move no command of the plugin makes. `refreshes`
    # holds the states close pushes again from, `finishes` the ones it tidies up from.
    # `tests/test_proposal_lifecycle.py`.
    PROPOSAL_LIFECYCLE = {
        "states": ("proposed", "stale", "merged", "closed"),
        "transitions": (
            (None, "proposed", "close"),'''
    new = '''# first run is simply run again. `direct` is a direct landing (682): its `Close` built and recorded,
    # pushed to the base branch or on its way there, and the local finish not yet run, which a rerun
    # does once the remote holds it, or forgets it when it doesn't. `by hand` is a move no command of
    # the plugin makes. `refreshes` holds the states close pushes again from, `finishes` the ones it
    # tidies up from. `tests/test_proposal_lifecycle.py`.
    PROPOSAL_LIFECYCLE = {
        "states": ("proposed", "stale", "merged", "closed", "direct"),
        "transitions": (
            (None, "proposed", "close"),
            (None, "direct", "close"),
            ("direct", None, "close"),'''
    assert old in t; t = t.replace(old, new, 1)
    old = '''    proposed. An answer that couldn't be read never makes a change merged or closed. Pure: the
        caller reads all three."""
        if not entry or entry.get("number") is None:'''
    new = '''    proposed. An answer that couldn't be read never makes a change merged or closed. An entry
        holding `direct` is a direct landing, whatever else it holds (682). Pure: the caller reads all
        three."""
        if entry and entry.get("direct"):
            return "direct"
        if not entry or entry.get("number") is None:'''
    assert old in t; t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 57

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    old = '''    again = f"/sdlc:close {number}"
        if state is None and url:'''
    new = '''    again = f"/sdlc:close {number}"
        if state == "direct":
            # Its `Close` is pushed, or on its way (682): only close knows which, and finishes it.
            said = f"landing directly: {again} finishes it"
        elif state is None and url:'''
    assert old in t; t = t.replace(old, new, 1)
    old = '''    entry = proposals(home).get(name)
        if entry is None:
            return f"{name} is shipped: close it with /sdlc:close"
        ref = entry.get("number")'''
    new = '''    entry = proposals(home).get(name)
        if entry is None:
            return f"{name} is shipped: close it with /sdlc:close"
        if entry.get("direct"):
            # Its `Close` may be on the remote's base branch already (682): close reads which.
            return f"{name} is landing directly on its base branch: finish it with /sdlc:close"
        ref = entry.get("number")'''
    assert old in t; t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    sed -n 6000,6012p scripts/sdlc.py
Exit: 0
Output:
        state = run_records.proposal_state(entry, now, False)
        again = f"/sdlc:close {number}"
        if state == "direct":
            # Its `Close` is pushed, or on its way (682): only close knows which, and finishes it.
            said = f"landing directly: {again} finishes it"
        elif state is None and url:
            # A checkout's own entry (535): close reads the number, and asks, the first time it runs.
            said = f"its pull request was opened from another checkout: {again} goes on with it"
        elif state is None:
            said = f"its pull request isn't open yet: {again}"
        elif seen.get("problem") == "shape":
            said = (
                "merged in a shape that won't count it: "

### Call 58

Command:
    sed -n 1069,1090p scripts/closing.py; grep -n "^def _deploy_plan" -A16 scripts/closing.py | head -20
Exit: 0
Stages: 0 0
Output:
    # Set on a close that another close handed off to: `home` once it runs main's script, `merged` once
    # it runs the code its own merge brought. Read only here, so a handoff never loops.
    HANDOFF_ENV = "SDLC_CLOSE_RAN"
    1244:def _deploy_plan(cfg: dict | None, fallback: dict, number: str) -> dict | None:
    1245-    """What close's deploy runs: `land_deploy` with `{id}` filled and a leading `!` dropped, as
    1246-    `_cleanup_plan()` does, from `cfg`, the base branch's config from before the merge. With that
    1247-    unreadable (None), the command comes from `fallback` with `because`: it isn't run, and is
    1248-    stopped with that why (488 R4). Its `handover` exits come from `cfg` alone, so a change never
    1249-    sets its own (516 R5), and only when it lists any. None when no deploy is set."""
    1250-    command = (cfg or fallback)["commands"]["land_deploy"]
    1251-    if not command:
    1252-        return None
    1253-    plan = {"command": re.sub(r"^!\s*", "", command.replace("{id}", number))}
    1254-    if cfg is None:
    1255-        plan["because"] = "the base branch's config from before the merge can't be read"
    1256-    elif handover := cfg["commands"].get("land_deploy_handover"):
    1257-        plan["handover"] = list(handover)
    1258-    return plan
    1259-
    1260-

### Call 59

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py")
    t = p.read_text()

    def sub(old, new):
        global t
        assert t.count(old) == 1, old[:80]
        t = t.replace(old, new, 1)

    # _Close fields
    sub('''        self.asked: str | None = None  # `--approved`: the commands its question named, a key
    ''', '''        self.asked: str | None = None  # `--approved`: the commands its question named, a key
            self.way = "pr"  # `--way`: `direct` for the answer `yes, land it directly` (682)
            # Whether a direct landing is offered (682), `_direct_offer()`'s; None with the key unset.
            self.direct: dict | None = None
    ''')

    # cmd_close
    sub('''    unrecorded: bool = False,
        approved: str | None = None,
    ) -> int:
        """Land a shipped change, mirror it,''', '''    unrecorded: bool = False,
        approved: str | None = None,
        way: str = "pr",
    ) -> int:
        """Land a shipped change, mirror it,''')
    sub('''    pull request instead (`_close_pr()`); `unrecorded` and `approved` are that way's flags."""''',
    '''    pull request instead (`_close_pr()`); `unrecorded` and `approved` are that way's flags, and
        `way` `direct` its answer `yes, land it directly` (682, `_land_direct()`)."""''')
    sub('''        argv += ["--approved", approved] if approved else []
            report = {"change": ident''', '''        argv += ["--approved", approved] if approved else []
            argv += ["--way", way] if way != "pr" else []
            report = {"change": ident''')
    sub('''    c.tidy, c.asked = unrecorded, approved
        if not c.branch:
            return _emit(c.report, 1)
        return _close_pr(c) if _through_pr(c) else _close_here(c)''', '''    c.tidy, c.asked, c.way = unrecorded, approved, way
        if not c.branch:
            return _emit(c.report, 1)
        if _through_pr(c):
            return _close_pr(c)
        if way == "direct":
            return _refuse(c, f"--way direct is a way to land a change where {c.trunk or 'the base'} "
                              "lands through a pull request, and it lands here: close it without "
                              "--way. Nothing was written")  # fmt: skip
        return _close_here(c)''')

    # _same_run
    sub('''        c.branch, *(["--unrecorded"] if c.tidy else []),
            *(["--approved", c.asked] if c.asked else []),
        ]  # fmt: skip''', '''        c.branch, *(["--unrecorded"] if c.tidy else []),
            *(["--approved", c.asked] if c.asked else []),
            *(["--way", c.way] if c.way != "pr" else []),
        ]  # fmt: skip''')

    # _push docstring
    sub('''    """Push one ref; why not, or None. The plugin's only push of the base branch and tags, called
        by publish, and by close and release when `git.push` names them. Never --force:''',
    '''    """Push one ref; why not, or None. The plugin's only push of the base branch and tags, called
        by publish, by close and release when `git.push` names them, and by a direct landing's
        `_push_direct()`, of its `Close` to the base branch alone, whatever `git.push` says (682).
        Never --force:''')

    # _through_pr R7
    sub('''    at = sdlc._config_at(main, sdlc.BASE_REF + branch if landed else trunk)''',
    '''    # The branch's full name: a tag with its name would win over it (682 R7).
        at = sdlc._config_at(main, sdlc.BASE_REF + branch if landed else f"refs/heads/{trunk}")''')
    p.write_text(t)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py")
    t = p.read_text()

    def sub(old, new):
        global t
        assert t.count(old) == 1, old[:80]
        t = t.replace(old, new, 1)

    sub('''        return _refuse(c, f"--way direct is a way to land a change where {c.trunk or 'the base'} "''',
        '''        return _refuse(c, f"--way direct is a way to land a change where {c.cfg['git']['base']} "''')

    # _close_pr
    sub('''    stop is safe to run again: the record says how far it got, and the remote and GitHub are read
        before they are written."""
        c.report["land"] = "pr"  # said on a refusal too, so the skill knows which way this is
        if c.report["refusals"]:
            return _emit(c.report, 1)
        if c.kind == "dropped":
            return _close_dropped(c)
    ''', '''    stop is safe to run again: the record says how far it got, and the remote and GitHub are read
        before they are written. With nothing proposed and `--way direct`, it lands the change directly
        instead (`_land_direct()`, 682), and a rerun on that record finishes it (`_resume_direct()`)."""
        c.report["land"] = "pr"  # said on a refusal too, so the skill knows which way this is
        if c.report["refusals"]:
            return _emit(c.report, 1)
        if c.kind == "dropped":
            return _close_dropped(c)
        if c.way == "direct" and (why := _direct_unasked(c)):
            return _refuse(c, why)
    ''')
    sub('''    said = (c.answer or {}).get("state")
        if said not in ("merged", "closed"):
            _read_fixups(c)''', '''    said = (c.answer or {}).get("state")
        if said not in ("merged", "closed") and not entry.get("direct"):
            _read_fixups(c)''')
    sub('''    table = sdlc.run_records.PROPOSAL_LIFECYCLE
        if c.state is None or c.state in table["refreshes"]:
            return _propose(c)''', '''    table = sdlc.run_records.PROPOSAL_LIFECYCLE
        if c.state == "direct":
            return _resume_direct(c)
        if c.state is None and c.way == "direct":
            return _land_direct(c)
        if c.state is None or c.state in table["refreshes"]:
            return _propose(c)''')

    # _plans -> _plans_at
    sub('''    merged = (c.answer or {}).get("state") == "merged"
        held = c.tip if _held_here(c.main, c.tip) else c.trunk
        at = sdlc._config_at(c.main, (_landed_on(c) if merged else None) or held)
        return {''', '''    merged = (c.answer or {}).get("state") == "merged"
        held = c.tip if _held_here(c.main, c.tip) else c.trunk
        return _plans_at(c, (_landed_on(c) if merged else None) or held)


    def _plans_at(c: _Close, ref: str) -> dict:
        """`_plans()` from the config the commit `ref` holds."""
        at = sdlc._config_at(c.main, ref)
        return {''')

    # _proposal_refusals split
    sub('''    found = _local_ahead(c) + _foreign_commits(c)
        mirror = sdlc.tracker(c.main, c.cfg)
        if why := _no_rebase_merge(c):
            found.append(why)
        if c.entry is None and hasattr(mirror, "owns"):''', '''    found = _local_ahead(c) + _foreign_commits(c)
        if why := _no_rebase_merge(c):
            found.append(why)
        return found + _landing_refusals(c)


    def _landing_refusals(c: _Close) -> list[str]:
        """What stops the change from landing either way, a pull request or directly (682), read before
        any commit or push: an issue it wasn't numbered from, another change's open deploy, a branch
        carrying another change, the output checks' gaps, and what its register plan refuses."""
        found: list[str] = []
        mirror = sdlc.tracker(c.main, c.cfg)
        if c.entry is None and hasattr(mirror, "owns"):''')
    sub('''            found.append(f"{c.branch} wasn't numbered from a GitHub issue ({why}): close it with "
                             '[git] land = "local"')  # fmt: skip
        found += _open_deploys(c)''', '''            found.append(f"{c.branch} wasn't numbered from a GitHub issue ({why}): close it with "
                             '[git] land = "local"')  # fmt: skip
        found += _open_deploys(c)''')

    # _pr_commit way and closing lines
    sub('''def _pr_commit(c: _Close, commit: str, again: bool) -> tuple[dict, str | None]:
        """(the record's `{commit, commits, base, close}` for the change at `commit` on `c.tip`, why
        not). Its `Close` commit is made on `commit` with the message, the register edits and the
        trailers a local close writes, and a last trailer saying how many commits to count back past.''',
    '''def _pr_commit(
        c: _Close, commit: str, again: bool, way: str = "pr"
    ) -> tuple[dict, str | None]:
        """(the record's `{commit, commits, base, close}` for the change at `commit` on `c.tip`, why
        not). Its `Close` commit is made on `commit` with the message, the register edits and the
        trailers a local close writes, and a last trailer saying how many commits to count back past.
        For a direct landing (682, `way` `direct`), its message closes the change's issues, as the push
        of a local close's does, and its last trailer says `way=direct`, with nothing to count: it sits
        right on its `Sdlc-Base:`.''')
    sub('''    trailers = [*c.captured, f"{sdlc.BASE_KEY}: {c.tip}", *fixes,
                    *origin_trailer(main, branch, intent),
                    f"{LANDED_VIA}: way=pr commits={count}"]  # fmt: skip''',
    '''    via = f"way=pr commits={count}" if way == "pr" else f"way={way}"
        trailers = [*c.captured, f"{sdlc.BASE_KEY}: {c.tip}", *fixes,
                    *origin_trailer(main, branch, intent), f"{LANDED_VIA}: {via}"]  # fmt: skip''')
    sub('''    message = _close_message(branch, said, None, trailers)
        args = ["commit-tree", tree, "-p", commit, *message]''',
    '''    closes = _closing_lines(c, intent or "") if way == "direct" else None
        message = _close_message(branch, said, closes, trailers)
        args = ["commit-tree", tree, "-p", commit, *message]''')

    # _pr_text uses _closing_lines
    sub('''    issues = [int(_number(c)), *(int(n) for n in sdlc.frontmatter_list(text, "closes") or []
                                     if n.isdigit())]  # fmt: skip
        mirror = sdlc.tracker(main, c.cfg)
        closes = mirror.closing(list(dict.fromkeys(issues))) if hasattr(mirror, "closing") else ""''',
    '''    closes = _closing_lines(c, text)
        mirror = sdlc.tracker(main, c.cfg)''')
    sub('''def _fitted(body: str, folder: str) -> str:''', '''def _closing_lines(c: _Close, text: str) -> str:
        """The tracker's lines closing the change's own issue and those its intent's `closes:` line
        names, from the intent's `text`: "" where the tracker has none."""
        issues = [int(_number(c)), *(int(n) for n in sdlc.frontmatter_list(text, "closes") or []
                                     if n.isdigit())]  # fmt: skip
        mirror = sdlc.tracker(c.main, c.cfg)
        return mirror.closing(list(dict.fromkeys(issues))) if hasattr(mirror, "closing") else ""


    def _fitted(body: str, folder: str) -> str:''')

    # _step_archive and record landing
    sub('''    # Its `Close` commit is on the remote already, so no push is coming to close its issues.
        change["pull_request"] = c.state == "merged"''', '''    # Its `Close` commit is on the remote already, so no push is coming to close its issues: merged
        # by GitHub, or pushed there by a direct landing (682).
        change["pull_request"] = c.state == "merged" or bool((c.entry or {}).get("direct"))
        change["direct"] = bool((c.entry or {}).get("direct"))''')
    sub('''    if c.deploy and c.branch not in sdlc.deploy_record(c.main):
            _note_deploying(c)
        return _save(c, landed=c.answer["sha"], seen=_seen(c.answer))''', '''    if c.deploy and c.branch not in sdlc.deploy_record(c.main):
            _note_deploying(c)
        if c.entry.get("direct"):
            return _save(c, landed=c.entry["direct"])
        return _save(c, landed=c.answer["sha"], seen=_seen(c.answer))''')
    p.write_text(t)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 61

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py")
    t = p.read_text()

    def sub(old, new):
        global t
        assert t.count(old) == 1, old[:80]
        t = t.replace(old, new, 1)

    # _question: direct clause
    sub('''    else:
            ran = _commands(c.shown)
        if ran["deploy"]:
            asked += f", then run its deploy {ran['deploy']} from the main checkout"
        if ran["cleanup"]:
            asked += f", then run {ran['cleanup']}"
        return f"{asked}? (yes / no)"''', '''    else:
            ran = _commands(c.shown)
        runs = f", then run its deploy {ran['deploy']} from the main checkout" if ran["deploy"] else ""
        runs += f", then run {ran['cleanup']}" if ran["cleanup"] else ""
        if step == "propose" and (c.direct or {}).get("offered"):
            return (
                f'{asked}{runs}? Or land it directly: push its "Close {b}" commit to {remote}\\'s {base} '
                f"now, whatever [git] push says and never forced, then fast-forward {base}, {tidy}"
                f"{runs} (yes / {DIRECT_ANSWER} / no)"
            )
        return f"{asked}{runs}? (yes / no)"''')

    # _check_pr: direct state and the offer
    sub('''    report, table = c.report, sdlc.run_records.PROPOSAL_LIFECYCLE
        if c.state == "closed":
            report["asks"] = False
            return _say_closed(c)''', '''    report, table = c.report, sdlc.run_records.PROPOSAL_LIFECYCLE
        if c.state == "closed":
            report["asks"] = False
            return _say_closed(c)
        if c.state == "direct":
            return _check_direct(c)''')
    sub('''    if proposing:
            report["refusals"] += _proposal_refusals(c)
            step = "again" if c.state else "propose"''', '''    if proposing:
            report["refusals"] += _proposal_refusals(c)
            step = "again" if c.state else "propose"
            if c.state is None:
                _direct_offer(c)
            if c.direct:
                report["direct"] = dict(c.direct)''')
    sub('''    report["asks"] = not _covered(c, again)
        if report["asks"]:
            report["question"] = _question(c, step)
            report["approves"] = _commands_key(ran, c.fold)
            report["preview"] = sdlc._preview_cut("\\n".join(lines), None)
        return _emit(report, 0)''', '''    report["asks"] = not _covered(c, again)
        if report["asks"]:
            report["question"] = _question(c, step)
            report["approves"] = _commands_key(ran, c.fold)
            report["preview"] = sdlc._preview_cut("\\n".join(lines), None)
        if report["asks"] and step == "propose" and (c.direct or {}).get("offered"):
            report["direct"].update(approves=_direct_key(ran), preview=_direct_preview(c, ran))
        return _emit(report, 0)''')

    # new section before the question
    anchor = '''# ------------------------------------------------ the question
    '''
    new = '''# ------------------------------------------------ landing directly
    #
    # 682: where the base branch lands through pull requests and `[git] direct` names a role the
    # signed-in account holds, close's question offers `yes, land it directly`. Its run pushes the
    # change's `Close` commit to the remote's base branch before anything here moves, recorded first as
    # `direct` in the change's `sdlc.PROPOSALS` entry, then finishes as a merged pull request's close
    # does. GitHub's reply to the push is the authority: `[git] direct` only decides who is asked.

    DIRECT_ANSWER = "yes, land it directly"
    ROLE_TIMEOUT = 10.0  # seconds the role's read may take; past them nothing is offered


    def _direct_offer(c: _Close) -> None:
        """Whether `yes, land it directly` is offered, into `c.direct`: `{floor, role, offered, why}`,
        or None with `[git] direct` unset. The key and `land` are read at the remote's base tip when
        this repo holds it, else at the base branch here, never the change's own config or the main
        checkout's file; the role through the tracker, now, never from a cache. Only for a change with
        nothing proposed: one proposed finishes through its pull request."""
        held = _held_here(c.main, c.tip)
        ref, where = (c.tip, f"{c.remote}'s {c.trunk}") if held else (f"refs/heads/{c.trunk}", c.trunk)
        at = sdlc._config_at(c.main, ref)
        if at is None:
            c.direct = {"floor": None, "role": None, "offered": False,
                        "why": f"{sdlc.HOST_DIR}/config.toml on {where} won't parse, so who may land "
                               "directly can't be read"}  # fmt: skip
            return
        floor = at["git"]["direct"]
        if floor is None:
            c.direct = None
            return
        c.direct = {"floor": floor, "role": None, "offered": False, "why": None}
        found = sdlc.tracker(c.main, c.cfg)
        if at["git"]["land"] != "pr":
            why = f"{where} lands changes here, not through a pull request"
        elif c.entry is not None:
            why = f"{c.branch} is proposed already, so it finishes through its pull request"
        elif not hasattr(found, "permission"):
            why = "the tracker can't read the account's role on the repo"
        else:
            read = found.permission(ROLE_TIMEOUT)
            role = read["role"] if read["role"] in sdlc.ROLES else None
            c.direct["role"] = role
            if role is None:
                why = f"the account's role on the repo couldn't be read: {read['why']}"
            elif sdlc.ROLES.index(role) < sdlc.ROLES.index(floor):
                why = f"the account's role on the repo is {role}, below {floor}, [git] direct's floor"
            else:
                why = None
        c.direct.update(offered=why is None, why=why)


    def _direct_key(commands: dict) -> str:
        """The key `--check` prints with `yes, land it directly`: the same deploy and cleanup as the
        proposal's, and the way, so it never equals `approves`."""
        return _commands_key({**commands, "way": "direct"})


    def _direct_preview(c: _Close, ran: dict) -> str:
        """What `yes, land it directly` approves, for its preview: what the push sends, the coming
        `Close` first, then the change's own commits; what the landing deletes from the main checkout;
        then the deploy and the cleanup it runs."""
        since = c.tip if _held_here(c.main, c.tip) else c.trunk
        ours = sdlc._git(c.main, "log", "--format=%h %s", f"{since}..{c.branch}") or ""
        lines = [f"Pushed to {c.remote}'s {c.trunk} now, whatever [git] push says, never forced:",
                 f"(new) Close {c.branch}", *ours.splitlines(), *_base_moves(c)]  # fmt: skip
        lines += [f"Then runs its deploy: {ran['deploy']}"] if ran["deploy"] else []
        lines += [f"Then runs: {ran['cleanup']}"] if ran["cleanup"] else []
        return sdlc._preview_cut("\\n".join(lines), None)


    def _direct_unasked(c: _Close) -> str | None:
        """Why a `--way direct` run refuses before anything is read, or None: a change already proposed,
        `--unrecorded` beside it, or no key from `yes, land it directly`. A rerun on a direct record,
        which a handoff makes, goes on."""
        if (c.entry or {}).get("direct"):
            return None
        if c.entry is not None:
            return (f"{c.branch} is proposed already, so it finishes through its pull request: close "
                    "it without --way. Nothing was written")  # fmt: skip
        if c.tidy:
            return "--unrecorded finishes a merged pull request, never a direct landing"
        if not c.asked:
            return (f"--way direct runs only with the key `--check` printed with `{DIRECT_ANSWER}`. "
                    "Nothing was written: close --check again and ask")  # fmt: skip
        return None


    def _land_direct(c: _Close) -> int:
        """Land the change directly (682): refuse what no yes named, a role that no longer qualifies,
        a local base ahead of the remote's, a change behind it, and what refuses either way to land
        (`_landing_refusals()`); then, under `_main_lock()`, build its `Close` commit on the change's
        own without moving a branch and record it, and with the lock free push it (`_push_direct()`).
        Nothing here moves before that push. Never a rebase: ship's gate and review ran on this base."""
        ran = _commands(c.shown)
        if c.asked != _direct_key(ran):
            return _refuse(c, f"--approved isn't the key `--check` printed with `{DIRECT_ANSWER}`, "
                              "or names another deploy or cleanup. Nothing was written: close --check "
                              "again and ask")  # fmt: skip
        _direct_offer(c)
        if not (c.direct or {}).get("offered"):
            why = (c.direct or {}).get("why") or f"[git] direct isn't set on {c.trunk}"
            return _refuse(c, f"a direct landing isn't offered: {why}. Nothing was written; `yes` "
                              "proposes it")  # fmt: skip
        commit = sdlc._git(c.main, "rev-parse", f"refs/heads/{c.branch}") or ""
        found = _local_ahead(c)
        if sdlc._git(c.main, "merge-base", "--is-ancestor", c.tip, commit) is None:
            found.append(
                f"{c.branch} doesn't hold {c.remote}'s {c.trunk} ({c.tip[:10]}), which moved since it "
                f"was shipped, and a direct landing never rebases what ship gated. Nothing was "
                f"written: ship it again on the new base (/sdlc:ship {_number(c)}), or answer `yes` "
                "to propose it"
            )
        if found := found + _landing_refusals(c):
            return _refuse(c, *found)
        with _main_lock(c.main):
            if held := _open_deploys(c):
                return _refuse(c, *held)
            if err := _step_verify(c):
                return _refuse(c, err)
            made, why = _pr_commit(c, commit, again=False, way="direct")
            if why:
                return _refuse(c, f"its Close commit wasn't made: {why}")
            c.report["done"].append("commit")
            made = {k: made[k] for k in ("commit", "commits", "base")} | {"direct": made["close"]}
            if err := _save(c, **made, approved=ran):
                return _refuse(c, err)
        return _push_direct(c)


    def _push_direct(c: _Close) -> int:
        """Push the change's recorded `Close` to the remote's base branch, unforced, whatever `git.push`
        says: the answer that ran this named the push. A push git calls failed is checked against the
        remote before anything is forgotten: the `Close` there finishes, absent it is forgotten and
        refused in git's words, and an unread remote keeps the record for a rerun to settle."""
        close, n = c.entry["direct"], _number(c)
        if err := _push(c.main, c.remote, f"{close}:refs/heads/{c.trunk}"):
            ref = f"refs/remotes/{c.remote}/{c.trunk}"
            made = _ask_remote(c.main, "fetch", "-q", c.remote, f"+refs/heads/{c.trunk}:{ref}")
            if made.returncode != 0:
                return _refuse(
                    c, f"pushing {c.branch}'s Close commit to {c.remote}'s {c.trunk} failed ({err}), "
                       f"and {c.remote} couldn't be read after it ({made.stderr.strip()}), so whether "
                       f"it landed isn't known. Its record is kept: /sdlc:close {n} again reads "
                       f"{c.remote} and settles it",
                )  # fmt: skip
            tip = sdlc._git(c.main, "rev-parse", "--verify", "-q", ref) or ""
            if sdlc._git(c.main, "merge-base", "--is-ancestor", close, tip) is None:
                _forget_proposal(c)
                return _refuse(
                    c, f"{c.remote} refused the push of {c.branch}'s Close commit to {c.trunk}: {err}. "
                       f"Nothing changed here or there. Run /sdlc:close {n} again, or answer `yes` to "
                       "propose it",
                )  # fmt: skip
        c.report["done"].append("push base")
        return _finish_direct(c)


    def _resume_direct(c: _Close) -> int:
        """A rerun on a direct record (682), the remote's base just fetched: finish it when that holds
        the recorded `Close`, else forget the record, so the next `--check` asks afresh."""
        close = c.entry["direct"]
        if sdlc._git(c.main, "merge-base", "--is-ancestor", close, c.tip or "") is not None:
            return _finish_direct(c)
        _forget_proposal(c)
        return _refuse(c, f"nothing landed: {c.remote}'s {c.trunk} doesn't hold {c.branch}'s Close "
                          f"commit {close[:10]}, so its direct landing is forgotten. Close again, and "
                          "it asks afresh")  # fmt: skip


    def _finish_direct(c: _Close) -> int:
        """Finish a change whose `Close` the remote's base holds, as `_finish()` does a merged one:
        the local base fast-forwarded to the remote's, the landing checked, the register on issues
        written, the change archived and its landing recorded, its worktree and branch removed, then
        the deploy and the cleanup the yes named, read from the base before the change. It pushes and
        commits nothing, and a fast-forward git refuses keeps the record for a rerun."""
        entry = c.entry
        plans = _plans_at(c, entry["base"])
        ran = _commands(plans)
        if ran != (entry.get("approved") or {"deploy": None, "cleanup": None}):
            return _refuse(c, f"{c.trunk} came with another deploy or cleanup than the yes named: "
                              "run them by hand if they are wanted, then close again")  # fmt: skip
        c.deploy, c.wipe = plans["deploy"], plans["cleanup"]
        c.report.update({k: v for k, v in plans.items() if v}, way="direct")
        c.plan = {"on": False, "remote": c.remote, "branch": c.trunk,
                  "off_because": "pushed directly, before the finish"}  # fmt: skip
        c.report["push"] = c.plan
        c.start = sdlc.BASE_REF + c.branch
        sdlc._git(c.main, "update-ref", c.start, entry["base"])
        c.sha = sdlc._git(c.main, "rev-parse", "--short", c.branch) or "?"
        register = (
            [("register", _step_register)] if sdlc.register_of(c.main) is sdlc.register_github else []
        )
        steps = [
            ("merge", _step_take_direct),
            ("verify", _step_direct_shape),
            *register,
            ("archive", _step_archive),
            ("record landing", _step_record_landing),
            ("remove worktree", _step_remove_worktree),
            ("delete branch", _step_delete_branch),
        ]
        try:
            return _run_close_steps(c, steps)
        finally:
            _let_deploy_go(c)


    def _step_take_direct(c: _Close) -> str | None:
        # The remote's base, read again: what others pushed since comes in with the change's `Close`.
        if not c.entry.get("landed") and (held := _open_deploys(c)):
            return "; ".join(held)
        if why := _read_base(c):
            return why
        if ahead := _local_ahead(c):
            return ahead[0]
        return _move_base(c)


    def _step_direct_shape(c: _Close) -> str | None:
        # The `Close` on the base's own line, the change's commits right before it, and the branch
        # still at the commit it was built on.
        entry = c.entry
        close, commit, base = entry["direct"], entry["commit"], entry["base"]
        line = (sdlc._git(c.main, "rev-list", "--first-parent", f"{base}..{c.tip}") or "").split()
        ours = (sdlc._git(c.main, "rev-list", f"{base}..{commit}") or "").split()
        if close not in line or line[line.index(close) + 1 :] != ours:
            return (f"{close[:10]} isn't on {c.trunk}'s own line with {c.branch}'s commits right "
                    f"before it, so release and the retrospective wouldn't count it")  # fmt: skip
        if sdlc._git(c.main, "rev-parse", f"refs/heads/{c.branch}") != commit:
            return (f"{c.branch} got a commit since its Close was pushed: keep it on a branch of its "
                    f"own (`git -C {c.tree} branch <name>`), put {c.branch} back with `git -C {c.tree} "
                    f"reset --keep {commit}`, and close again")  # fmt: skip
        return _step_verify(c)


    def _check_direct(c: _Close) -> int:
        """`--check` on a direct record: the finish, asking nothing while the deploy and the cleanup
        are the ones the yes named, or, once the remote's base is read and lacks the `Close`, the record
        forgotten by the run."""
        entry, report = c.entry, c.report
        close = entry["direct"]
        held = _held_here(c.main, c.tip)
        lacks = held and sdlc._git(c.main, "merge-base", "--is-ancestor", close, c.tip) is None
        ran = _commands(_plans_at(c, entry["base"]))
        if lacks:
            names = ["forget"]
        else:
            names = ["merge", "verify", "archive", "record landing", "remove worktree",
                     "delete branch", *(name for name, command in ran.items() if command)]  # fmt: skip
            report.update({k: v for k, v in _plans_at(c, entry["base"]).items() if v})
            if ran != (entry.get("approved") or {"deploy": None, "cleanup": None}):
                report["refusals"].append(f"{c.trunk} came with another deploy or cleanup than the "
                                          "yes named")  # fmt: skip
        report["skipped"] = [f"{name} (--check)" for name in names]
        report["asks"] = False
        return _emit(report, 1 if report["refusals"] else 0)


    '''
    assert t.count(anchor) == 1
    t = t.replace(anchor, new + anchor, 1)
    p.write_text(t)
    EOF
    uv run --group dev ruff check scripts/closing.py scripts/sdlc.py scripts/run_records.py scripts/trackers/github.py 2>&1 | tail -20
Exit: 0
Stages: 1 0
Output:
    E501 Line too long (101 > 100)
        --> scripts/closing.py:4047:101
         |
    4045 |     if step == "propose" and (c.direct or {}).get("offered"):
    4046 |         return (
    4047 |             f'{asked}{runs}? Or land it directly: push its "Close {b}" commit to {remote}\'s {base} '
         |                                                                                                     ^
    4048 |             f"now, whatever [git] push says and never forced, then fast-forward {base}, {tidy}"
    4049 |             f"{runs} (yes / {DIRECT_ANSWER} / no)"
         |

    Found 1 error.

### Call 62

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py")
    t = p.read_text()
    old = '''            f'{asked}{runs}? Or land it directly: push its "Close {b}" commit to {remote}\\'s {base} '
                f"now, whatever [git] push says and never forced, then fast-forward {base}, {tidy}"'''
    new = '''            f'{asked}{runs}? Or land it directly: push its "Close {b}" commit to {remote}\\'s '
                f"{base} now, whatever [git] push says and never forced, then fast-forward {base}, {tidy}"'''
    assert t.count(old) == 1
    t = t.replace(old, new, 1)
    p.write_text(t)
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    old = '''    arg(
            "--approved",
            metavar="KEY",
            help="--check's `approves`, once its question was answered yes: the deploy and cleanup "
            "commands it named, and the commits it named to fold",
        ),
    )
    def cli_close(root: Path, home: Path, args) -> int:
        return closing.cmd_close(root, args.id, args.check, args.unrecorded, args.approved)'''
    new = '''    arg(
            "--approved",
            metavar="KEY",
            help="--check's `approves`, once its question was answered yes: the deploy and cleanup "
            "commands it named, and the commits it named to fold",
        ),
        arg(
            "--way",
            choices=("pr", "direct"),
            default="pr",
            help="`direct` for the answer `yes, land it directly`, with its `direct.approves` (682)",
        ),
    )
    def cli_close(root: Path, home: Path, args) -> int:
        return closing.cmd_close(root, args.id, args.check, args.unrecorded, args.approved, args.way)'''
    assert t.count(old) == 1
    t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    uv run --group dev ruff check scripts/ && uv run --group dev ruff format --check scripts/ tests/ 2>&1 | tail -5; uv run --group dev pytest -q -n 6 tests/test_direct_landing.py 2>&1 | grep -E "^FAILED|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E501 Line too long (102 > 100)
        --> scripts/closing.py:4048:101
         |
    4046 |         return (
    4047 |             f'{asked}{runs}? Or land it directly: push its "Close {b}" commit to {remote}\'s '
    4048 |             f"{base} now, whatever [git] push says and never forced, then fast-forward {base}, {tidy}"
         |                                                                                                     ^^
    4049 |             f"{runs} (yes / {DIRECT_ANSWER} / no)"
    4050 |         )
         |

    Found 1 error.
    ________ test_an_unreadable_remote_after_a_failed_push_keeps_the_record ________
        def test_an_unreadable_remote_after_a_failed_push_keeps_the_record(
    E       assert (1 == 1 and 'close again' in "pushing 001-thing's Close commit to origin's main failed (the connection dropped), and origin couldn't be read after ...tory exists.), so whether it landed isn't known. Its record is kept: /sdlc:
    FAILED tests/test_direct_landing.py::test_check_reports_direct_only_when_the_key_is_set
    FAILED tests/test_direct_landing.py::test_an_unreadable_remote_after_a_failed_push_keeps_the_record
    2 failed, 28 passed in 7.48s
    [This command modified 2 files you've previously read: scripts/sdlc.py, scripts/closing.py. Call Read before editing.]

### Call 63

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py")
    t = p.read_text()
    old = '''            f'{asked}{runs}? Or land it directly: push its "Close {b}" commit to {remote}\\'s '
                f"{base} now, whatever [git] push says and never forced, then fast-forward {base}, {tidy}"
                f"{runs} (yes / {DIRECT_ANSWER} / no)"'''
    new = '''            f'{asked}{runs}? Or land it directly: push its "Close {b}" commit to {remote}\\'s '
                f"{base} now, whatever [git] push says and never forced, then fast-forward {base}, "
                f"{tidy}{runs} (yes / {DIRECT_ANSWER} / no)"'''
    assert t.count(old) == 1; t = t.replace(old, new, 1)
    old = '''                   f"it landed isn't known. Its record is kept: /sdlc:close {n} again reads "
                       f"{c.remote} and settles it",'''
    new = '''                   f"it landed isn't known. Its record is kept: close again (/sdlc:close {n}), "
                       f"which reads {c.remote} and settles it",'''
    assert t.count(old) == 1; t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_direct_landing.py::test_check_reports_direct_only_when_the_key_is_set 2>&1 | grep -E "^E " | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001', 'main_checkout': '<tmp>/pytest-of-<user>/pytes..._only0/set/repo', 'archive': {'target': 'github', 'location': None}, 'refusals': ["'001' matche
    E       assert (1 == 0)

### Call 64

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_direct_landing.py")
    t = p.read_text()
    old = '''    other = pr._repo(tmp_path / "set", DIRECT)
        pr._shipped(other)
        code, out = _check(other, capsys, monkeypatch)'''
    new = '''    other = pr._repo(tmp_path / "set", DIRECT)
        _, branch = pr._shipped(other)  # numbered by the same fake GitHub, so 002
        code, out = pr._close(other, branch[:3], capsys, monkeypatch, check_only=True)'''
    assert t.count(old) == 1; t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    uv run --group dev ruff check scripts/ tests/test_direct_landing.py && uv run --group dev ruff format --check scripts/ tests/ 2>&1 | tail -3; uv run --group dev pytest -q -n 6 tests/test_direct_landing.py tests/test_skills.py::test_only_the_named_steps_push tests/test_pull_request.py::test_a_tag_named_as_the_base_branch_never_decides_the_route tests/test_checkout.py 2>&1 | grep -E "^FAILED|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    All checks passed!
        |

    6 files would be reformatted, 233 files already formatted
    FAILED tests/test_skills.py::test_only_the_named_steps_push - AssertionError:...
    1 failed, 110 passed in 27.56s
    [This command modified 1 file you've previously read: tests/test_direct_landing.py. Call Read before editing.]

### Call 65

Command:
    uv run --group dev ruff format --check scripts/ tests/ 2>&1 | grep "Would reformat"; uv run --group dev pytest -q tests/test_skills.py::test_only_the_named_steps_push 2>&1 | grep -E "^E " | head -10
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'_land_direct', '_push'} == {'_land_direct'}
    E
    E         Extra items in the left set:
    E         '_push'
    E         Use -v to get more diff

### Call 66

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py")
    t = p.read_text()
    old = "    `_push_direct()`, of its `Close` to the base branch alone, whatever `git.push` says (682)."
    assert t.count(old) == 1
    t = t.replace(old, "    `_push_direct`, of its `Close` to the base branch alone, whatever `git.push` says (682).")
    p.write_text(t)
    EOF
    uv run --group dev ruff format --check scripts/ tests/ 2>&1 | head -10; git stash list | head -2
Exit: 0
Stages: 0 0
Output:
    unformatted: File would be reformatted
        --> scripts/closing.py:2817:16
         |
    2816 |
         - def _pr_commit(
         -     c: _Close, commit: str, again: bool, way: str = "pr"
         - ) -> tuple[dict, str | None]:
    2817 + def _pr_commit(c: _Close, commit: str, again: bool, way: str = "pr") -> tuple[dict, str | None]:
    2818 |     """(the record's `{commit, commits, base, close}` for the change at `commit` on `c.tip`, why
         |
    [This command modified 1 file you've previously read: scripts/closing.py. Call Read before editing.]

### Call 67

Command:
    uv run --group dev ruff format --check scripts/ tests/ 2>&1 | grep -E "^\s+--> " 
Exit: 0
Stages: 1 0
Output:
        --> scripts/closing.py:2817:16
        --> scripts/sdlc.py:1133:17
       --> tests/test_config_resolution.py:716:1
       --> tests/test_direct_landing.py:146:55
        --> tests/test_land.py:8186:1
       --> tests/test_pull_request.py:219:1

### Call 68

Command:
    uv run --group dev ruff format scripts/closing.py scripts/sdlc.py tests/test_config_resolution.py tests/test_direct_landing.py tests/test_land.py tests/test_pull_request.py && git diff --stat && uv run --group dev pytest -q tests/test_skills.py::test_only_the_named_steps_push 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    6 files reformatted
     plugins/factory/scripts/landing.py |   5 +-
     scripts/closing.py                 | 367 ++++++++++++++++++++++++++++++++++---
     scripts/run_records.py             |  19 +-
     scripts/sdlc.py                    |  38 +++-
     scripts/trackers/github.py         |  17 ++
     tests/fake_gh.py                   |  11 ++
     tests/test_archive.py              |  31 ++++
     tests/test_checkout.py             |   3 +
     tests/test_config_resolution.py    |  22 +++
     tests/test_land.py                 |  13 ++
     tests/test_modules.py              |   4 +-
     tests/test_pull_request.py         |  17 ++
     tests/test_skills.py               |   9 +-
     13 files changed, 519 insertions(+), 37 deletions(-)
    .                                                                        [100%]
    1 passed in 0.56s
    [This command modified 4 files you've previously read: scripts/sdlc.py, scripts/closing.py, tests/test_pull_request.py, tests/test_direct_landing.py. Call Read before editing.]

### Call 69

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_proposal_lifecycle.py")
    t = p.read_text()

    def sub(old, new):
        global t
        assert t.count(old) == 1, old[:80]
        t = t.replace(old, new, 1)

    sub('''        fake.set(prs=[], issues=[])
            root = pr._repo(where)
            if state is None:
                pr._shipped(root)
                return root
    ''', '''        fake.set(prs=[], issues=[])
            root = pr._repo(where, DIRECT if "direct" in (state, way) else pr.PR)
            if state is None:
                pr._shipped(root)
                return root
            if state == "direct":
                # 682: the `Close` pushed to the base, and the finish stopped before its first step.
                pr._shipped(root)
                with monkeypatch.context() as m:
                    m.setattr(closing, "_finish_direct", _stopped)
                    with suppress(Stepped):
                        _direct(root, capsys, monkeypatch)
                return root
    ''')
    sub('''# How a merged change was merged when its record can't count it, and close run on it either way.
    WRONG = ("squash", "unrecorded")
    ''', '''# How a merged change was merged when its record can't count it, and close run on it either way.
    WRONG = ("squash", "unrecorded")
    # A base branch whose qualifying account is offered a direct landing (682).
    DIRECT = pr.PR + 'direct = "write"\\n'


    def _direct(root: Path, capsys, monkeypatch) -> tuple[int, dict]:
        """Close as the skill runs `yes, land it directly`: `--check`, then the run with its key."""
        _, shown = pr._close(root, "001", capsys, monkeypatch, check_only=True)
        key = shown["direct"]["approves"]
        return pr._close(root, "001", capsys, monkeypatch, way="direct", approved=key)


    def _stopped(c) -> int:
        raise Stepped
    ''')
    sub('''    entry = sdlc.proposals(root).get(NAME)
        if entry is None:
            return None
        number = entry.get("number")''', '''    entry = sdlc.proposals(root).get(NAME)
        if entry is None:
            return None
        if entry.get("direct"):  # no pull request to read (682)
            return sdlc.run_records.proposal_state(entry, None, False)
        number = entry.get("number")''')
    sub('''    ways = {
            ("proposed", "close"): ("shipped", "dropped"),''', '''    ways = {
            (None, "close"): (None, "direct"),
            ("proposed", "close"): ("shipped", "dropped"),''')
    sub('''            if way == "fixup":  # nothing is folded without its yes
                    assert pr._yes(root, "001", capsys, monkeypatch)[0] == 0
                else:''', '''            if way == "fixup":  # nothing is folded without its yes
                    assert pr._yes(root, "001", capsys, monkeypatch)[0] == 0
                elif way == "direct":
                    assert _direct(root, capsys, monkeypatch)[0] == 0
                else:''')
    sub('''        for name in ("_propose", "_wait", "_finish", "_say_closed"):''',
        '''        for name in ("_propose", "_wait", "_finish", "_say_closed", "_resume_direct"):''')
    sub('''    "closed": "pull request closed: /sdlc:drop 001 ends it, or reopen it, then /sdlc:close 001",
    }  # fmt: skip''', '''    "closed": "pull request closed: /sdlc:drop 001 ends it, or reopen it, then /sdlc:close 001",
        "direct": "landing directly: /sdlc:close 001 finishes it",
    }  # fmt: skip''')
    sub('''        {state: state for state in (None, "proposed", "stale", "merged", "closed")}),''',
        '''        {state: state for state in (None, "proposed", "stale", "merged", "closed", "direct")}),''')
    sub('''        None: False, "proposed": True, "stale": True, "merged": False, "closed": True,
        }),
        "closing._through_pr": (_by_record, {
            None: False, "proposed": True, "stale": True, "merged": True, "closed": True,
        }),
        "closing._close_pr": (_step, {
            None: "_propose", "proposed": "_wait", "stale": "_propose", "merged": "_finish",
            "closed": "_say_closed",
        }),
        "closing._check_pr": (_checked, {
            None: (True, PROPOSING), "proposed": (False, []), "stale": (False, PROPOSING),
            "merged": (False, FINISHING), "closed": (False, []),
        }),
        "closing._covered": (_covers, {
            None: (False, False), "proposed": (True, True), "stale": (True, False),
            "merged": (True, True), "closed": (True, True),
        }),
        # Whether the drop goes on, and withdraws first: one with no record may still have one open.
        "closing._close_dropped": (_withdrawn, {
            None: (True, True), "proposed": (True, True), "stale": (True, True),
            "merged": (False, False), "closed": (True, False),
        }),
        "closing._base_moves": (_moving, {
            None: True, "proposed": False, "stale": True, "merged": True, "closed": True,
        }),
        "closing._step_archive": (_told_landed, {
            None: False, "proposed": False, "stale": False, "merged": True, "closed": False,
        }),''', '''        None: False, "proposed": True, "stale": True, "merged": False, "closed": True,
            "direct": False,
        }),
        "closing._through_pr": (_by_record, {
            None: False, "proposed": True, "stale": True, "merged": True, "closed": True,
            "direct": True,
        }),
        "closing._close_pr": (_step, {
            None: "_propose", "proposed": "_wait", "stale": "_propose", "merged": "_finish",
            "closed": "_say_closed", "direct": "_resume_direct",
        }),
        "closing._check_pr": (_checked, {
            None: (True, PROPOSING), "proposed": (False, []), "stale": (False, PROPOSING),
            "merged": (False, FINISHING), "closed": (False, []), "direct": (False, FINISHING),
        }),
        "closing._covered": (_covers, {
            None: (False, False), "proposed": (True, True), "stale": (True, False),
            "merged": (True, True), "closed": (True, True), "direct": (False, False),
        }),
        # Whether the drop goes on, and withdraws first: one with no record may still have one open.
        # One landing directly is no drop (682).
        "closing._close_dropped": (_withdrawn, {
            None: (True, True), "proposed": (True, True), "stale": (True, True),
            "merged": (False, False), "closed": (True, False), "direct": (False, False),
        }),
        "closing._base_moves": (_moving, {
            None: True, "proposed": False, "stale": True, "merged": True, "closed": True,
            "direct": True,
        }),
        "closing._step_archive": (_told_landed, {
            None: False, "proposed": False, "stale": False, "merged": True, "closed": False,
            "direct": True,
        }),''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 6 tests/test_proposal_lifecycle.py 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: closing._close_dropped in direct says (True, True), its cell (False, False)
    E         closing._step_archive in direct says False, its cell True
    E       assert not ['closing._close_dropped in direct says (True, True), its cell (False, False)', 'closing._step_archive in direct says False, its cell True']
    FAILED tests/test_proposal_lifecycle.py::test_every_reader_says_what_its_cell_does[direct-None]
    1 failed, 27 passed in 16.09s

### Call 70

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py")
    t = p.read_text()

    def sub(old, new):
        global t
        assert t.count(old) == 1, old[:80]
        t = t.replace(old, new, 1)

    sub('''    change["pull_request"] = c.state == "merged" or bool((c.entry or {}).get("direct"))
        change["direct"] = bool((c.entry or {}).get("direct"))''', '''    change["pull_request"] = c.state in ("merged", "direct")
        change["direct"] = c.state == "direct"''')
    sub('''        made = {k: made[k] for k in ("commit", "commits", "base")} | {"direct": made["close"]}
            if err := _save(c, **made, approved=ran):
                return _refuse(c, err)
        return _push_direct(c)''', '''        made = {k: made[k] for k in ("commit", "commits", "base")} | {"direct": made["close"]}
            if err := _save(c, **made, approved=ran):
                return _refuse(c, err)
        c.state = c.report["state"] = "direct"  # as the record now says
        return _push_direct(c)''')
    sub('''    if c.apart and (why := _no_issue(c)):
            return _refuse(c, why)
        unread = None if c.unavailable else _read_proposal(c)''', '''    if c.apart and (why := _no_issue(c)):
            return _refuse(c, why)
        if (c.entry or {}).get("direct"):
            return _refuse(c, f"{c.branch} is landing directly on {c.cfg['git']['base']}, so it isn't a "
                              f"drop: /sdlc:close {_number(c)} finishes it")  # fmt: skip
        unread = None if c.unavailable else _read_proposal(c)''')
    p.write_text(t)
    EOF
    grep -n "closed_because = \"its pull request has merged\"" scripts/trackers/github.py
Exit: 0
Output:
    1662:            self.closed_because = "its pull request has merged"

### Call 71

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/trackers/github.py")
    t = p.read_text()
    old = '''        if change.get("pull_request"):
                # Its `Close` commit is on the base branch already: GitHub closed the issue as the
                # pull request merged, and close closes one it left open.
                self.closed_because = "its pull request has merged"
                return False'''
    new = '''        if change.get("pull_request"):
                # Its `Close` commit is on the base branch already: GitHub closed the issue as the
                # pull request merged, or as a direct landing's push reached it (682), and close
                # closes one it left open.
                self.closed_because = (
                    "its Close commit was pushed to the base branch already"
                    if change.get("direct")
                    else "its pull request has merged"
                )
                return False'''
    assert t.count(old) == 1; t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    uv run --group dev ruff format scripts/closing.py scripts/trackers/github.py tests/test_proposal_lifecycle.py >/dev/null; uv run --group dev ruff check scripts tests/test_proposal_lifecycle.py tests/test_direct_landing.py && uv run --group dev pytest -q -n 6 tests/test_proposal_lifecycle.py tests/test_direct_landing.py tests/test_lifecycles.py 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head -30
Exit: 1
Stages: 1
Output:
    E501 Line too long (101 > 100)
        --> scripts/closing.py:3591:101
         |
    3589 |         return _refuse(c, why)
    3590 |     if (c.entry or {}).get("direct"):
    3591 |         return _refuse(c, f"{c.branch} is landing directly on {c.cfg['git']['base']}, so it isn't a "
         |                                                                                                     ^
    3592 |                           f"drop: /sdlc:close {_number(c)} finishes it")  # fmt: skip
    3593 |     unread = None if c.unavailable else _read_proposal(c)  # said below, with the rest
         |

    Found 1 error.

### Call 72

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py")
    t = p.read_text()
    old = '''        return _refuse(c, f"{c.branch} is landing directly on {c.cfg['git']['base']}, so it isn't a "
                              f"drop: /sdlc:close {_number(c)} finishes it")  # fmt: skip'''
    new = '''        return _refuse(c, f"{c.branch} is landing directly on {c.cfg['git']['base']}, so it "
                              f"isn't a drop: /sdlc:close {_number(c)} finishes it")  # fmt: skip'''
    assert t.count(old) == 1; t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    uv run --group dev ruff check scripts tests/test_proposal_lifecycle.py tests/test_direct_landing.py && uv run --group dev pytest -q -n 6 tests/test_proposal_lifecycle.py tests/test_direct_landing.py tests/test_lifecycles.py 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head -30
Exit: 0
Stages: 1 0 0
Output:
    All checks passed!
    E       AssertionError: say what puts it in ['direct'], above PROPOSAL_LIFECYCLE's diagram
    E       assert not ['direct']
    FAILED tests/test_lifecycles.py::test_every_table_is_drawn_in_the_process_doc[PROPOSAL_LIFECYCLE]
    1 failed, 92 passed in 40.39s

### Call 73

Command:
    sed -n 90,140p tests/test_lifecycles.py; cd tests && uv run --group dev python -c "
    import lifecycles, importlib.util
    spec = importlib.util.spec_from_file_location('rr', '../scripts/run_records.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    print(lifecycles.diagram(m.PROPOSAL_LIFECYCLE))"
Exit: 0
Output:
    @pytest.mark.parametrize("name", sorted(TABLES))
    def test_every_table_is_well_formed(name) -> None:
        """R2: every table in `run_records.py`, found by its `_LIFECYCLE` suffix, names only states it
    stateDiagram-v2
        proposed
        stale
        merged
        closed
        direct
        state "direct, merged, proposed, stale or closed" as any_1
        [*] --> proposed: close
        stale --> proposed: close
        [*] --> direct: close
        any_1 --> [*]: close
        proposed --> stale: by hand
        proposed --> merged: by hand
        stale --> merged: by hand
        proposed --> closed: by hand
        stale --> closed: by hand
        closed --> proposed: by hand

### Call 74

Command:
    cd <path-to-clone>/.claude/worktrees/682-qualifying-account-lands-directly-under-pr && grep -n "def test_every_table_is_drawn_in_the_process_doc" -A30 tests/test_lifecycles.py
Exit: 0
Output:
    147:def test_every_table_is_drawn_in_the_process_doc(name) -> None:
    148-    """R19: `docs/PROCESS.md`'s *Lifecycles* has each table's diagram, drawn from it, under text
    149-    that says what puts it in each state. To change one, paste the diagram this prints."""
    150-    text = (lifecycles.ROOT / "docs" / "PROCESS.md").read_text(encoding="utf-8")
    151-    section = text.partition("\n## Lifecycles\n")[2].split("\n## ")[0]
    152-    parts = [part for part in section.split("\n### ")[1:] if f"`{name}`" in part.splitlines()[0]]
    153-    wanted = f"```mermaid\n{lifecycles.diagram(TABLES[name])}```\n"
    154-    assert len(parts) == 1, f"give {name} one heading under ## Lifecycles, then:\n\n{wanted}"
    155-    said, _, drawn = parts[0].partition("```mermaid\n")
    156-    unsaid = [state for state in TABLES[name]["states"] if f"`{state}`" not in said]
    157-    assert not unsaid, f"say what puts it in {unsaid}, above {name}'s diagram"
    158-    assert "```mermaid\n" + drawn.partition("```\n")[0] + "```\n" == wanted, (
    159-        f"docs/PROCESS.md's diagram of {name} should be:\n\n{wanted}"
    160-    )

### Call 75

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/PROCESS.md")
    t = p.read_text()
    old = '''and `closed` are GitHub's word, and a closed one reopened is proposed again. Close finishes a merged
    change, and ends one in any other state only once it is dropped.

    ```mermaid
    stateDiagram-v2
        proposed
        stale
        merged
        closed
        state "merged, proposed, stale or closed" as any_1
        [*] --> proposed: close
        stale --> proposed: close
        proposed --> stale: by hand'''
    new = '''and `closed` are GitHub's word, and a closed one reopened is proposed again. Close finishes a merged
    change, and ends one in any other state only once it is dropped. Where `[git] direct` offers it,
    `yes, land it directly` makes a change `direct` instead: its `Close` recorded, then pushed to the
    base branch, and a rerun finishes it once the remote holds that commit, or forgets the record when
    the remote doesn't.

    ```mermaid
    stateDiagram-v2
        proposed
        stale
        merged
        closed
        direct
        state "direct, merged, proposed, stale or closed" as any_1
        [*] --> proposed: close
        stale --> proposed: close
        [*] --> direct: close
        any_1 --> [*]: close
        proposed --> stale: by hand'''
    assert t.count(old) == 1; t = t.replace(old, new, 1)
    old = '''    closed --> proposed: by hand
        any_1 --> [*]: close
    ```

    ### A release's pull request'''
    new = '''    closed --> proposed: by hand
    ```

    ### A release's pull request'''
    assert t.count(old) == 1; t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_lifecycles.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ...................................                                      [100%]
    35 passed in 10.41s

### Call 76

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/close/pull-request.md")
    t = p.read_text()

    def sub(old, new):
        global t
        assert t.count(old) == 1, old[:80]
        t = t.replace(old, new, 1)

    sub('''`author`, `subject` and `paths`, which this run folds into the change's own commit after a yes.
    ''', '''`author`, `subject` and `paths`, which this run folds into the change's own commit after a yes.

    `direct` is there when the base branch sets `[git] direct`: its `floor`, the `role` GitHub gave the
    signed-in account, whether the third answer, `yes, land it directly`, is `offered`, and `why` not.
    Offered, it holds that answer's own `approves` and `preview`. A `state` of `direct` is a direct
    landing an earlier run began: its `Close` is pushed, or was on its way, and this run finishes it
    once the remote holds it, or forgets it when the remote doesn't. Nothing is asked then.
    ''')
    sub('''## Step 2

    The script's `question` covers this run and the ones after it on the same change:''', '''## Step 2

    With `direct.offered` true, the `question` names both ways and its parentheses hold three answers:
    ask `yes`, with `preview`, `yes, land it directly`, with `direct.preview`, and `no`. The direct
    answer pushes the change to the base branch now, whatever `git.push` says; plain `yes` proposes it
    as for everyone. Without `direct.offered`, it is the two answers as below.

    The script's `question` covers this run and the ones after it on the same change:''')
    sub('''```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py close <NNN> --approved <approves>
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py close <NNN> --unrecorded --approved <approves>
    ```
    ''', '''```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py close <NNN> --approved <approves>
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py close <NNN> --unrecorded --approved <approves>
    ```

    After `yes, land it directly`, call `ExitWorktree` first, since the run removes the worktree, and give
    it that answer's own key:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py close <NNN> --way direct --approved <direct.approves>
    ```
    ''')
    sub('''## Step 4
    ''', '''## Step 4

    For a direct landing (`way` `direct` in the report), report as `SKILL.md` says for a landed change,
    and that close pushed the change's `Close` commit to the base branch itself (`push base` in
    `done`), never forced, with no pull request. When it refuses because the push was refused, say so in
    GitHub's words as the refusal quotes them, that nothing changed here or there, and the two ways on:
    `/sdlc:close <NNN>` again, or answer `yes` to propose it. A refusal for a change behind the remote's
    base branch has the same two, with shipping it again on the new base in place of closing again.
    ''')
    p.write_text(t)

    p = Path("skills/close/SKILL.md")
    t = p.read_text()
    old = '''When the JSON's `land` is `pr`, ask its `question` instead, word for word, with its `preview` as the
    `preview` of each yes option: the script words it from what that run and the ones after it do.'''
    new = '''When the JSON's `land` is `pr`, ask its `question` instead, word for word, with its `preview` as the
    `preview` of each yes option: the script words it from what that run and the ones after it do. With
    `direct.offered` true, it has a third answer, `yes, land it directly`, previewed with
    `direct.preview` (`pull-request.md`).'''
    assert t.count(old) == 1; t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 6 tests/test_skills.py 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert ['uv run --qu...ct.approves>'] == ['uv run --qu...d <approves>']
    E
    E         Left contains one more item: 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py close <NNN> --way direct --approved <direct.approves>'
    E         Use -v to get more diff
    FAILED tests/test_skills.py::test_a_pull_request_s_question_is_the_script_s
    1 failed, 729 passed in 1.67s

### Call 77

Command:
    grep -n "def test_a_pull_request_s_question_is_the_script_s" -A30 tests/test_skills.py
Exit: 0
Output:
    756-    assert "Only when its `asks` is `false` is there nothing to ask" in wait
    757-    # Worded once, by the script: every kind it asks, none of them in the skill.
    758-    body = _function((ROOT / "scripts" / "closing.py").read_text(encoding="utf-8"), "_question")
    759-    for start in ("Propose {b}:", "Propose {b} again:", "Keep {b} waiting", "Finish {b}, merged"):
    760-        assert start in body
    761-        assert start.replace("{b}", "NNN-slug") not in text + side
    762-    assert "`question`" in side and "`asks`" in side
    763-    # 532 R12: each run after a yes carries what the yes named, or a deploy it named is refused.
    764-    step3 = side.split("## Step 3")[1].split("## Step 4")[0]
    765-    script = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py close <NNN>'
    766-    assert [c for c in step3.splitlines() if c.startswith("uv run")] == [
    767-        f"{script} --approved <approves>",
    768-        f"{script} --unrecorded --approved <approves>",
    769-    ]
    770-
    771-
    772-def test_a_release_s_pull_request_question_is_the_script_s() -> None:
    773-    """534 R18: under release's one WAIT heading, a release that lands through a pull request asks
    774-    what `release --check` worded, whole, is skipped only on the script's `asks: false`, and after
    775-    a yes runs with the key that question gave; the skill words none of it. A local release's

### Call 78

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_skills.py")
    t = p.read_text()
    old = '''    assert [c for c in step3.splitlines() if c.startswith("uv run")] == [
            f"{script} --approved <approves>",
            f"{script} --unrecorded --approved <approves>",
        ]
    '''
    new = '''    assert [c for c in step3.splitlines() if c.startswith("uv run")] == [
            f"{script} --approved <approves>",
            f"{script} --unrecorded --approved <approves>",
            # 682 R20: `yes, land it directly` carries its own key.
            f"{script} --way direct --approved <direct.approves>",
        ]
        step2 = " ".join(side.split("## Step 2")[1].split("## Step 3")[0].split())
        assert "`yes, land it directly`, with `direct.preview`" in step2
    '''
    assert t.count(old) == 1; t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 6 tests/test_skills.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    730 passed in 1.08s

### Call 79

Command:
    git grep -n "nudge_after_changes" -- '*.md' | head; echo ---; git grep -n "git.land\b\|\`git.land\`\|git\.push.*git\.land\|land_deploy_handover.*git" -- '*.md' | head -20; echo ---; git grep -n "_push()" -- '*.md' 'scripts/*.py' | head -20
Exit: 0
Stages: 0 0
Output:
    README.md:38:instead ([Landing through a pull request](docs/REFERENCE.md#landing-through-a-pull-request-git-land)).
    docs/FEATURES.md:58:- **`land deploy`**: a host's deploy of a landed change, `[commands] land_deploy` with `{id}`, which `sdlc.py close` runs once from the main checkout after the push and before the cleanup, never retried, and nothing read
    docs/PROCESS.md:59:  wclose -.->|git.land is pr| proposed["a pull request, waiting on review<br/>GitHub merges it by rebase; a later close finishes the change"]
    docs/PROCESS.md:61:  plan -.->|won't ship| drop["/sdlc:drop<br/>calls: config, drop, close<br/>writes: stage: dropped, the Drop commit<br/>(git.land is pr: none, its closed issue)"]
    docs/PROCESS.md:79:  wrelease -.->|git.land is pr| prrelease["a pull request, waiting on review<br/>GitHub merges it by rebase; a later release tags the merged commit"]
    docs/REFERENCE.md:164:`archive.command`, `git.push` and `release.remote`, where it pushes, and `git.land`, whether it
    plugins/factory/README.md:323:  `git.land` (whether a close lands here at all) carries
    plugins/factory/skills/land/SKILL.md:164:`archive.command`, `git.push`, `git.land` or `release.remote`, each with its base and landed values, or a
    skills/close/SKILL.md:3:description: Close a shipped change from the session you're in — bring the session back to the main checkout, fast-forward main to the change's branch, mirror its folder to the tracker (its GitHub issue by default),
    skills/drop/SKILL.md:3:description: Drop a change that won't ship, from its worktree — record why in its intent, commit its folder on its branch, then close it - mirror it to the tracker (its GitHub issue, closed as not planned), record a "
    skills/publish/SKILL.md:47:with `git.land` at `pr`, only while the remote's `main` isn't where this one is), or no such remote. Once the tag is on the remote, `main` past it is landed work, pushed alone. With no
    skills/publish/SKILL.md:53:only `Release …` commits after it, another unit's release, unless `git.land` is `pr` as above.
    skills/release/SKILL.md:63:to Step 1. Otherwise, with `config`'s `git.land` at `pr`, read it before Step 1 all the same.
    skills/setup/SKILL.md:3:description: Set a repo up for the sdlc plugin, or check that it still is, and after a plugin update refresh what the update changed under it — first asks whether it's a lightweight repo or a product, run by one pers
    skills/setup/register.md:9:pull request of its own where `git.land` is `pr`. Draft nothing and edit no file here.
    ---
    AGENTS.md:146:**Closing: `cmd_close()`,** in `scripts/closing.py` with `_main_lock()` and `_push()`. Every git
    AGENTS.md:396:  `_push()`, never forced, is called only by `cmd_publish`, and through `_push_plan()` by
    scripts/closing.py:10:`LOCK_RELEASE_ENV`, `_hand_back()`), and `_push()` with `_push_plan()`. Landing through a pull
    scripts/closing.py:41:What it keeps: the core pushes in two functions. `_push()` is never forced, called only by

### Call 80

Command:
    sed -n 95,115p docs/REFERENCE.md; sed -n 158,170p docs/REFERENCE.md; grep -n "## Landing through a pull request" -A60 docs/REFERENCE.md | head -90
Exit: 0
Stages: 0 0
Output:
    402-its base` and `auto-merge is off`, or that it merged or was closed. Where several ask for something
    403-the step is the first of: resolve the conflict, make the changes, fix what CI found, bring it up to
    404-date, merge it by hand, wait. GitHub says a branch is behind only where the base branch requires it
    405-to be up to date; elsewhere the line says so once this checkout holds the newer base.
    406-
    407-They read it through the tracker: `status` and a running board each ask for a pull request at most
    408-once every five minutes (so at most twice with both in use), and again at once after close pushes,
    409-and as often for one list of the pull requests open into the base branch, the newest 100, for the
    410-teammates' changes among them (`■ On the remote`, *`.sdlc/work/` and worktrees*). `status` gives all its reads ten seconds together and keeps them in
    411-`sdlc-pull-requests.json` in the git common dir, in no checkout. The board writes nothing: it uses
    412-that cache, or its own reading in memory when newer, which it refreshes in the background, so a page
    413-never waits for GitHub. A pull request that couldn't be read keeps what close last saw, with
    414-`(GitHub couldn't be read: <why>)` after it, or `(not read yet)`. Close never uses these readings:
    415-it makes its own. With `land = "local"`, or a tracker that reads no pull requests, none is made.
    416-
    417-GitHub acts on a closing keyword anywhere in a pull request's text, so close quotes the reference
    418-after each one in the intent's prose and in a finding's title: "fixes #12" is sent as
    419-"fixes `#12`", and closes nothing. Only the `Closes #N` lines at the top do, for the change's own
    420-issue and those on its `closes:` line. Your `intent.md` isn't edited, and a commit's message goes as
    421-you approved it at ship.

### Call 81

Command:
    sed -n 421,520p docs/REFERENCE.md | grep -n "^###\|^####\|LandedVia" ; grep -n "LandedVia" docs/REFERENCE.md
Exit: 0
Output:
    47:record. The `Close` commit carries `Sdlc-LandedVia: way=pr commits=<n>`; its author date is the day
    467:record. The `Close` commit carries `Sdlc-LandedVia: way=pr commits=<n>`; its author date is the day
    3824:is measured from its commits as they landed, counted back from its `Close` by `Sdlc-LandedVia`'s

### Call 82

Command:
    sed -n 455,480p docs/REFERENCE.md; sed -n 3818,3830p docs/REFERENCE.md
Exit: 0
Output:
    **A factory landing.** With the factory installed, `/sdlc-factory:land` and autopilot land through
    pull requests too, behind their one question, which says the batch is proposed rather than landed.
    `land-check` and `train --begin` run `sdlc.py pr-check` first and refuse while a prerequisite isn't
    `met`. The train commits, stacks, gates, bisects and reviews the batch as it does locally. Then it
    proposes the changes one at a time, in order, each through close's own path above. Each one after
    the first is proposed only once GitHub has merged the one before and close has finished it:

    it is machine unknown, never a class, and never guessed.

    Where a change started is recorded as `Sdlc-Base: <sha>`: the base branch's tip just before close
    merged it, which close keeps in `refs/sdlc/base/<branch>` between its runs and removes with the
    branch. Retro's sizes, the rework `final` counts and `bugs --introduced` measure a change from
    it, so a commit the change made before its folder is counted. One that landed through a pull request
    is measured from its commits as they landed, counted back from its `Close` by `Sdlc-LandedVia`'s
    `commits=`, since GitHub gives each a new sha on a base that may have moved. A `Close` commit from before the
    trailer existed is measured from the parent of the commit that first holds the change's intent. A
    dropped change has none.

    `sdlc.py retro` reads all of them, and prints their medians; each change's own numbers it prints
    only with `--metrics`, as do `unreleased` and `release`. Measuring never stops a close: without

### Call 83

Command:
    grep -n "git.land\|\`git\.push\`\|key \`git" docs/FEATURES.md | head; sed -n 218,232p scripts/metrics.py; grep -n "Writing a tracker" -A40 docs/CONTRIBUTING.md | grep -n "land_facts\|optional\|proposal(" | head; grep -n "PROPOSAL_LIFECYCLE" -B2 -A6 docs/CONTRIBUTING.md | head -30
Exit: 0
Stages: 0 0
Output:
    it: `Sdlc-LandedVia: way=pr commits=<n>`, `n` the change's own commits, those before the `Close` on
    the base's first-parent line, so a reader counts back past them rather than trust a sha GitHub
    rewrote. That commit's author date is when the change was proposed, where its spans end, and its
    committer date when it landed. A line without it, every local close, landed here. Written by
    `closing.py`, not a function here, and read back as the dict `landedvia`.

    `Sdlc-Landed: by=<who>` has three values, each kept apart from the others: `person`, whose yes
    passed the batch's gate; `auto`, a batch with no risk signal that passed itself; and `autopilot`
    (216), a change the factory's autopilot landed while the person was away, signals and all. A
    15:606-- `ci(branch, sha, timeout)`, optional: CI on commit `sha` of `branch`, reading the network within
    23:614-- `issues_url(url)`, optional: what an issue's number goes after to link it, for the repo a git
    405-| `MEMBER_LIFECYCLE` | one change's in the train | `member_state()` | `tests/test_train_lifecycle.py` |
    406-| `DEPLOY_LIFECYCLE` | a landed change's deploy's | `deploy_state()` | `tests/test_deploy_lifecycle.py` |
    407:| `PROPOSAL_LIFECYCLE` | a change's pull request's | `proposal_state()` | `tests/test_proposal_lifecycle.py` |
    408-| `RELEASE_LIFECYCLE` | a release's pull request's | `release_state()` | `tests/test_release_lifecycle.py` |
    409-
    410-A table holds its `states`; its `transitions`, each from, to and the command that makes it, or
    411-`by hand` for an edit a person makes; and its guards. A guard is a key named for a step, holding the
    412-states the step may go ahead in, so a state nobody thought of is refused. A step with a guard in a
    413-table reads it from there and never lists the states again. A command no table has a guard for

### Call 84

Command:
    sed -n 590,640p docs/CONTRIBUTING.md
Exit: 0
Output:
    - `holders(labels, every=False, limit=500)`: the issues carrying any of `labels`, open ones (every
      one with `every`), each `{number, url, state, title, body, labels, comments}`, a comment `{id,
      url, author, association, body, created}`: `(holders, None)` or `(None, why)`;
    - `open_holder(title, labels, body)`, `post(number, body)`, `edit_comment(id, body)`,
      `edit_holder(number, add, remove, body)`, `block(number, on)` and `close_holder(number,
      reason)`: each one write, `post` giving the new comment's id and URL, each why it failed or None;
      `block` adds a "blocked by" link it finds missing, and is safe to repeat;
    - `verdict_comments()`: the issues a verdict comment may be on, in `holders()`' shape, for
      `_verdicts()`;
    - `issue(number)`: one issue in any state, in `holders()`' shape, `(issue, None)` or `(None,
      why)`. Read-only: `write()` reads the issue an idea's or a bug's `Issue:` line names, to hold the
      entry on it when someone filed it (585).

    `intake()` passes over every issue carrying a seed label (`SEED_LABELS`), which are the register's.

    A tracker whose host has pull requests also has these, all optional. `[git] land = "pr"` needs the
    first two, and close and release refuse a tracker without them by name:

    - `propose(change)`: open a pull request from the pushed `change["branch"]` into `change["base"]`

### Call 85

Command:
    sed -n 640,680p docs/CONTRIBUTING.md
Exit: 0
Output:
      others, for the teammates' changes `status` and the board show; a tracker without it shows none;
    - `closing(numbers)`: the lines that close those issues as the pull request holding them merges,
      since the keyword is the host's: core puts them at the top of its text. Reads no network;
    - `defused(text)`: `text` with nothing left in it that the host would close an issue by, and the rest
      as it was. Core passes a pull request's prose through it, the intent and the findings, before it
      adds `closing()`'s lines. Pure, and a second pass changes nothing;
    - `owns(change)`: why the issue with the change's number isn't the one it was numbered from, or
      None: a pull request that says `Closes #N` closes it as it merges. Read before a first proposal;
    - `land_facts(base, since, timeout, enough=2)`: the evidence setup's landing question shows, read
      and never set, each call within `timeout` seconds: `{requires_pr, protected, organisation,
      authors, capped, why}`, `requires_pr` whether a pull request is the only way onto `base`,
      `authors` the distinct people with commits on `base` since `since` (an ISO time), read until the
      window ends or `enough` are seen, `capped` when a bound on the reads stopped it short of both,
      and `why` the reason under each fact's name that couldn't be read, which is then None.
      A `base` the host doesn't have yet has none and needs no pull request. Only `pr-check --setup`
      calls it; a tracker without it gives every fact as None.

    `/sdlc:review-pr` needs five more, and refuses a tracker without them:

    - `pull(ref, into=None)`: one pull request by its number or its link: `{repo, number, url, author,

### Call 86

Command:
    python3 - <<'EOF'
    from pathlib import Path

    def edit(path, old, new):
        p = Path(path); t = p.read_text()
        assert t.count(old) == 1, (path, old[:80])
        p.write_text(t.replace(old, new, 1))

    edit("docs/CONTRIBUTING.md", '''  A `base` the host doesn't have yet has none and needs no pull request. Only `pr-check --setup`
      calls it; a tracker without it gives every fact as None.
    ''', '''  A `base` the host doesn't have yet has none and needs no pull request. Only `pr-check --setup`
      calls it; a tracker without it gives every fact as None;
    - `permission(timeout)`: the signed-in account's role on the repo, `{role, why}`, `role` one of
      `read`, `triage`, `write`, `maintain` or `admin`, or None with `why` for anything else, a failed
      read or one past `timeout` seconds. Close reads it, in the run itself, to offer a direct landing
      where `[git] direct` names a floor (682); a tracker without it offers none.
    ''')

    edit("docs/REFERENCE.md", '''land = "local"                              # the default: close and release land on the local base branch; "pr" = through a pull request; setup asks on GitHub
    ''', '''land = "local"                              # the default: close and release land on the local base branch; "pr" = through a pull request; setup asks on GitHub
    direct = "admin"                            # optional, with land = "pr": the lowest GitHub role close also offers "yes, land it directly"; unset = nobody
    ''')
    edit("docs/REFERENCE.md", '''`archive.command`, `git.push` and `release.remote`, where it pushes, and `git.land`, whether it
    lands here at all) carries''', '''`archive.command`, `git.push` and `release.remote`, where it pushes, `git.land`, whether it
    lands here at all, and `git.direct`, who may land one directly) carries''')
    edit("docs/REFERENCE.md", '''record. The `Close` commit carries `Sdlc-LandedVia: way=pr commits=<n>`; its author date is the day
    the change was proposed, where its measured time ends, and its committer date the day it landed. The
    retrospective reports how many changes landed this way and their median wait between the two.
    ''', '''record. The `Close` commit carries `Sdlc-LandedVia: way=pr commits=<n>`; its author date is the day
    the change was proposed, where its measured time ends, and its committer date the day it landed. The
    retrospective reports how many changes landed this way and their median wait between the two.

    **Landing directly: `[git] direct`.** A base branch on `land = "pr"` may also name the lowest GitHub
    role whose account may land a change directly: `"admin"`, `"maintain"` or `"write"`. Unset, nobody
    may, and close is as above; any other value is a config warning, and reads as unset. For an account
    at or above that role, close's question keeps `yes`, which proposes the change as for everyone, and
    adds `yes, land it directly`, previewed with what the push sends; every other account sees the
    question word for word as before. The key is read from the base branch as `land` is (the remote's
    tip once this repo holds it), never from the change's own config or an edit in the main checkout,
    and the factory's landing names a change that sets it. The role is read through the tracker (`gh
    repo view --json viewerPermission`, within ten seconds) by the run that asks and again by the run
    that lands, never from a cache; one that can't be read offers nothing. The key decides only who is
    offered the answer, and is no boundary: GitHub's reply to the push is the authority, so a ruleset
    that refuses the push is a refusal like any other, and a ruleset stays optional.

    The direct answer puts the change on the remote's base branch before anything here moves. It
    refuses a local base branch ahead of the remote's and a change behind it, which it never rebases,
    since ship's gate and review ran on the base it has; then it makes the `Close` commit on the
    change's own, with a `Closes #N` line for its issue and each on its `closes:` line and
    `Sdlc-LandedVia: way=direct` last, records it, and pushes it, unforced, to the base branch, whatever
    `[git] push` says. Only once the remote holds it does close fast-forward the base branch here,
    archive the change, run its deploy and cleanup, and remove the worktree and the branch. A refused
    push, because the remote moved or a rule refused it, changes nothing here or there: close says why
    in git's words, which carry GitHub's, and names the two ways on, closing again or answering `yes` to
    propose it. A run that stops past the push, or a push git called failed that landed, is finished by
    the next `/sdlc:close`, which reads the remote first and forgets a landing the remote lacks; until
    then `status` and the board say `landing directly: /sdlc:close NNN finishes it`, and `/sdlc:drop`
    refuses it. A change already proposed always finishes through its pull request. Release, the
    retrospective and the metrics count a direct landing as landed, from its `Sdlc-Base:`; the review
    wait leaves it out.
    ''')
    edit("docs/REFERENCE.md", '''is measured from its commits as they landed, counted back from its `Close` by `Sdlc-LandedVia`'s
    `commits=`, since GitHub gives each a new sha on a base that may have moved.''', '''is measured from its commits as they landed, counted back from its `Close` by `Sdlc-LandedVia`'s
    `commits=`, since GitHub gives each a new sha on a base that may have moved; one landed directly
    (`way=direct`) sits right on its `Sdlc-Base:`.''')

    edit("scripts/metrics.py", '''committer date when it landed. A line without it, every local close, landed here. Written by
    `closing.py`, not a function here, and read back as the dict `landedvia`.''', '''committer date when it landed. A change landed directly where its base branch takes pull requests
    (682) says `Sdlc-LandedVia: way=direct`, with nothing to count: its `Close` sits right on its
    `Sdlc-Base:`. A line without it, every local close, landed here. Written by `closing.py`, not a
    function here, and read back as the dict `landedvia`.''')

    edit("docs/FEATURES.md", '''- **`Sdlc-LandedVia`**: a change that landed through a pull request (`way=pr`), and how many commits of its own sit before its `Close` commit (`commits=`), so its size is counted from where it landed; none on a local close.''',
    '''- **`Sdlc-LandedVia`**: a change that landed through a pull request (`way=pr`), and how many commits of its own sit before its `Close` commit (`commits=`), so its size is counted from where it landed, or one a qualifying account landed directly on a base branch that takes pull requests (`way=direct`), its `Close` right on its `Sdlc-Base:`; none on a local close.''')
    EOF
    grep -n "Only the named steps push" -A25 AGENTS.md | head -30
Exit: 0
Stages: 0 0
Output:
    400-  through a pull request: by close's `_propose()`, for the change's own branch alone, and by
    401-  release's `_propose_release()` and `_drop_release_branch()`, for `sdlc-release` alone, which the
    402-  second deletes: once a release has merged, or, in the local release made after its pull request
    403-  was closed unmerged (`_leave_proposal()`), when `git.push` names release and the question named
    404-  the deletion; and by `_push_record()` and `_drop_record_branch()`, for a retrospective's, a
    405-  setup refresh's or a register move's own branch alone (`RECORD_BRANCH_RE`), which the second
    406-  deletes once merged, or as a new one replaces one closed unmerged, only while it holds the
    407-  commit pushed there. Each names in its lease the exact commit expected there, and the base
    408-  branch is always refused. Ship never pushes.
    409-- **Narrow `allowed-tools`** (`tests/test_skills.py`): a skill's `allowed-tools` *grants* each tool
    410-  without a prompt for the turn that runs it; it restricts nothing. So no skill lists plain `Bash`:
    411-  each lists a `Bash(...)` rule per command it runs, written exactly as the skill runs it (quotes
    412-  and `${CLAUDE_PLUGIN_ROOT}` included). Tests check every command in a bash block has a rule and
    413-  every rule is used. Keep bash blocks to plain commands joined by `&&`, `||`, `;` or `|`: no
    414-  `if`, loops or brace groups, which rules can't cover precisely; put that logic in `sdlc.py`.
    415-- **Nothing about a project or a workspace** (`tests/test_nothing_local.py`): nothing anywhere in
    416-  the repo, tests and docs included, may cite a project the plugin has been used in (by name, by
    417-  calling it the original host, or by citing a change from its history by folder number), or say
    418-  how the author's machine is laid out (a home directory path; write `<path-to-clone>`).
    419-  `PATTERNS` describe shapes and name nothing, since a name listed there would be the one mention

### Call 87

Command:
    python3 - <<'EOF'
    from pathlib import Path

    def edit(path, old, new):
        p = Path(path); t = p.read_text()
        assert t.count(old) == 1, (path, old[:80])
        p.write_text(t.replace(old, new, 1))

    edit("AGENTS.md", '''  `_push_tags()`, so each pushes only when `git.push` names it, behind the question it already
      asks. `_push_change()`, the one forced push,''', '''  `_push_tags()`, so each pushes only when `git.push` names it, behind the question it already
      asks; and by `_push_direct()`, called only by `_land_direct()`, which pushes a direct landing's
      `Close` to `refs/heads/<base>` alone whatever `git.push` says, behind close's own answer `yes,
      land it directly` (682). `_push_change()`, the one forced push,''')
    edit("AGENTS.md", '''One yes covers the later runs unless what it named changed
    (`_covered()`, `_question()`). A factory train proposes this way, one change at a time
    (`landing._pr_propose()`).''', '''One yes covers the later runs unless what it named changed
    (`_covered()`, `_question()`). A factory train proposes this way, one change at a time
    (`landing._pr_propose()`). Where the base branch's `[git] direct` names a role the account holds,
    close also offers `yes, land it directly` (682, `_land_direct()`): its `Close` recorded as `direct`
    in `PROPOSALS`, pushed unforced to the base branch, then finished as a merged one is.''')
    edit("scripts/closing.py", '''What it keeps: the core pushes in two functions. `_push()` is never forced, called only by
    `cmd_publish`, and by `cmd_close`, `cmd_release` and `_push_tags()` through `_push_plan()`.''',
    '''What it keeps: the core pushes in two functions. `_push()` is never forced, called only by
    `cmd_publish`, by `cmd_close`, `cmd_release` and `_push_tags()` through `_push_plan()`, and by
    `_push_direct()`, a direct landing's (682) one push of its `Close` to the base branch, behind close's
    own answer.''')
    edit("scripts/closing.py", '''a change to `_close_pr()`, which proposes it (`_propose()`), waits on it, or finishes it once GitHub
    merged it (`_finish()`, whose steps are `_finish_steps()`).''', '''a change to `_close_pr()`, which proposes it (`_propose()`), waits on it, or finishes it once GitHub
    merged it (`_finish()`, whose steps are `_finish_steps()`), or, on `yes, land it directly` (682),
    pushes its `Close` to the base branch itself and then finishes it (`_land_direct()`).''')
    edit("tests/test_skills.py", '''    (554), of `sdlc-retro-<date>` or `sdlc-setup-<date>` alone. Ship never pushes."""''',
    '''    (554), of `sdlc-retro-<date>` or `sdlc-setup-<date>` alone. `_push()` is called too by
        `_push_direct()` (682), of a direct landing's `Close` to the base branch alone, whatever
        `git.push` says, behind close's own answer. Ship never pushes."""''')
    EOF
    grep -n "git.land\` (whether" -B3 -A4 plugins/factory/README.md; sed -n 160,168p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    320-  a change whose own `.sdlc/config.toml` sets, changes or removes `land_deploy`,
    321-  `land_deploy_handover` (how its deploy's exit is read), `close_cleanup`, `close_cleanup_runs`,
    322-  `archive.target`, `archive.command`, `git.push`, `release.remote` (where a close pushes) or
    323:  `git.land` (whether a close lands here at all) carries
    324-  a `commands` signal naming each key with its value on the base and once it lands
    325-  (`What a close runs, as it sets it:` under the change), measured against where the
    326-  change forked, so a key only the base moved is never its; a config that won't parse is the same
    327-  signal, never an exclusion, but one the base branch's own commit holds refuses the landing,
    each change from a fresh checkout of the base branch, its reason in the host's words, shown under
    the change as `Host's probe:`, and which autopilot never lands), the base branch's deploy
    (`deploy`), the change's own config setting what a close runs (`commands`: `land_deploy`,
    `land_deploy_handover`, `close_cleanup`, `close_cleanup_runs`, `archive.target`,
    `archive.command`, `git.push`, `git.land` or `release.remote`, each with its base and landed values, or a
    config that won't parse; which autopilot never lands), undone notes, nits to file (and
    how many fell past the cap of 5), or `land.auto` off. A change landed with
    paths no review read says so on its commit (`Sdlc-Landed: by=person
    unreviewed=<n>`). A conflict resolved while landing is seen once every reviewer at the run's depth

### Call 88

Command:
    python3 - <<'EOF'
    from pathlib import Path

    def edit(path, old, new):
        p = Path(path); t = p.read_text()
        assert t.count(old) == 1, (path, old[:80])
        p.write_text(t.replace(old, new, 1))

    edit("plugins/factory/README.md", '''  `archive.target`, `archive.command`, `git.push`, `release.remote` (where a close pushes) or
      `git.land` (whether a close lands here at all) carries''', '''  `archive.target`, `archive.command`, `git.push`, `release.remote` (where a close pushes),
      `git.land` (whether a close lands here at all) or `git.direct` (who may land one directly)
      carries''')
    edit("plugins/factory/skills/land/SKILL.md", '''`archive.command`, `git.push`, `git.land` or `release.remote`, each with its base and landed values, or a''',
    '''`archive.command`, `git.push`, `git.land`, `git.direct` or `release.remote`, each with its base and landed values, or a''')
    EOF
    git grep -n "close_cleanup_runs\`, \`archive.target\`\|archive.command\`, \`git.push\`" -- '*.md' '*.py' | grep -v "git.direct" | head
Exit: 0
Stages: 0 0 0
Output:
    docs/REFERENCE.md:165:`archive.command`, `git.push` and `release.remote`, where it pushes, `git.land`, whether it
    plugins/factory/README.md:322:  `archive.target`, `archive.command`, `git.push`, `release.remote` (where a close pushes),
    plugins/factory/skills/land/SKILL.md:163:`land_deploy_handover`, `close_cleanup`, `close_cleanup_runs`, `archive.target`,

### Call 89

Command:
    git grep -n "\`merged\` or\s*\`closed\`\|merged or closed\b\|\"proposed\", \"stale\"" -- '*.md' '*.py' | head; git grep -n "\-\-unrecorded\b" -- 'docs/*.md' README.md | head -5; git grep -n "close <NNN>.*--approved\|--approved <key>" -- 'docs/*.md' README.md | head
Exit: 0
Stages: 0 0
Output:
    docs/PROCESS.md:363:branch moved or a run stopped, and `merged` or `closed` when GitHub says so.
    docs/PROCESS.md:388:base branch's register and then makes its commit again on it, and `merged` or `closed` when GitHub
    plugins/factory/scripts/landing.py:3926:    if stand in ("proposed", "stale"):
    scripts/run_records.py:1814:    "states": ("proposed", "stale", "merged", "closed", "direct"),
    scripts/run_records.py:1819:        ("proposed", "stale", "by hand"),  # another landed, this one shipped again, a fixup pushed
    scripts/run_records.py:1841:    proposed. An answer that couldn't be read never makes a change merged or closed. An entry
    scripts/run_records.py:1862:    "states": ("proposed", "stale", "merged", "closed"),
    scripts/run_records.py:1865:        ("proposed", "stale", "by hand"),  # the base branch moved
    scripts/run_records.py:1866:        ("proposed", "stale", "release"),  # another version or unit, its commit not pushed yet
    scripts/run_records.py:1884:    change's: an answer that couldn't be read never makes it merged or closed."""
    docs/REFERENCE.md:425:close pushes the new ones. Close then refuses to finish, `--unrecorded` too, lists what didn't merge
    docs/REFERENCE.md:467:it: close refuses it, says so, and `close <NNN> --unrecorded` then finishes the tidying without a
    docs/REFERENCE.md:394:commits it named, and the run that follows a yes takes it as `--approved <key>`. A finishing run
    docs/REFERENCE.md:2595:`approves`, a key to the plan it named, which the run after a yes takes as `--approved <key>`.
    docs/REFERENCE.md:2606:  question names and whose `approves` the run takes as `--approved <key>`. The branch stays, and

### Call 90

Command:
    uv run --group dev pytest -q -n 6 tests/test_feature_map.py tests/test_defaults.py tests/test_docs*.py tests/test_modules.py tests/test_skills.py tests/test_nothing_local.py tests/test_windows.py 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head -20
Exit: 0
Stages: 1 1 0
Output:
    (eval):1: no matches found: tests/test_docs*.py

### Call 91

Command:
    ls tests | grep -i "doc\|reference\|feature\|config" ; uv run --group dev pytest -q -n 6 tests/test_feature_map.py tests/test_defaults.py tests/test_modules.py tests/test_skills.py tests/test_nothing_local.py tests/test_windows.py 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head -20
Exit: 0
Stages: 1 0 0
Output:
    test_config_resolution.py
    test_factory_docs.py
    test_feature_map.py
    E       AssertionError: this repo's setup has drifted from defaults/; for each `record` line, bring .sdlc/ in step with defaults/, then run `uv run --quiet --script scripts/sdlc.py record` from this checkout
    E           git.direct (new): record
    E       assert not ['git.direct (new): record']
    E       assert [176, 403] == []
    E
    E         Left contains 2 more items, first extra item: 176
    E         Use -v to get more diff
    FAILED tests/test_defaults.py::test_this_repos_setup_record_is_current - Asse...
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [1...
    2 failed, 1503 passed in 16.21s

### Call 92

Command:
    sed -n 170,180p AGENTS.md; sed -n 396,406p AGENTS.md
Exit: 0
Output:
    another machine (`cmd_checkout()`). One yes covers the later runs unless what it named changed
    (`_covered()`, `_question()`). A factory train proposes this way, one change at a time
    (`landing._pr_propose()`). Where the base branch's `[git] direct` names a role the account holds,
    close also offers `yes, land it directly` (682, `_land_direct()`): its `Close` recorded as `direct`
    in `PROPOSALS`, pushed unforced to the base branch, then finished as a merged one is. REFERENCE.md, *Landing through a pull request*; `closing.py`'s docstring.

    **A train patches in place** (581), bar autopilot's, halting on a fourth round, a loop or new terms;
    a marshal's `FAULT` proving two changes patches both as paired rounds, gated once at the tip (614).

    - **Only the named steps push** (`tests/test_skills.py::test_only_the_named_steps_push`): no
      skill has a `push` rule or runs `git push`; the core's two git pushes are in `closing.py`.
      `_push()`, never forced, is called only by `cmd_publish`, and through `_push_plan()` by
      `cmd_close`, `cmd_release` and, for the tags of a release its pull request landed, release's
      `_push_tags()`, so each pushes only when `git.push` names it, behind the question it already
      asks; and by `_push_direct()`, called only by `_land_direct()`, which pushes a direct landing's
      `Close` to `refs/heads/<base>` alone whatever `git.push` says, behind close's own answer `yes,
      land it directly` (682). `_push_change()`, the one forced push, is called only for what lands, or was proposed,
      through a pull request: by close's `_propose()`, for the change's own branch alone, and by
      release's `_propose_release()` and `_drop_release_branch()`, for `sdlc-release` alone, which the
      second deletes: once a release has merged, or, in the local release made after its pull request

### Call 93

Command:
    python3 - <<'EOF'
    from pathlib import Path

    def edit(path, old, new):
        p = Path(path); t = p.read_text()
        assert t.count(old) == 1, (path, old[:80])
        p.write_text(t.replace(old, new, 1))

    edit("AGENTS.md", '''in `PROPOSALS`, pushed unforced to the base branch, then finished as a merged one is. REFERENCE.md, *Landing through a pull request*; `closing.py`'s docstring.''',
    '''in `PROPOSALS`, pushed unforced to the base branch, then finished as a merged one is.
    REFERENCE.md, *Landing through a pull request*; `closing.py`'s docstring.''')
    edit("AGENTS.md", '''  land it directly` (682). `_push_change()`, the one forced push, is called only for what lands, or was proposed,
      through a pull request:''', '''  land it directly` (682). `_push_change()`, the one forced push, is called only for what lands,
      or was proposed, through a pull request:''')
    EOF
    uv run --quiet --script scripts/sdlc.py record 2>&1 | tail -3; git status --short
Exit: 0
Output:
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M scripts/closing.py
     M scripts/metrics.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M skills/close/SKILL.md
     M skills/close/pull-request.md
     M tests/fake_gh.py
     M tests/test_archive.py
     M tests/test_checkout.py
     M tests/test_config_resolution.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_proposal_lifecycle.py
     M tests/test_pull_request.py
     M tests/test_skills.py
    ?? .sdlc/work/682-qualifying-account-lands-directly-under-pr/
    ?? tests/test_direct_landing.py

### Call 94

Command:
    git diff .sdlc/setup.json | head -30
Exit: 0
Stages: 0 0
Output:
    diff --git a/.sdlc/setup.json b/.sdlc/setup.json
    index d93eb764..40575920 100644
    --- a/.sdlc/setup.json
    +++ b/.sdlc/setup.json
    @@ -36,6 +36,7 @@
         "docs.reviewed",
         "git.attribution",
         "git.base",
    +    "git.direct",
         "git.land",
         "git.nudge_after_changes",
         "git.push",

### Call 95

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

### Call 96

Command:
    uv run --quiet --script scripts/sdlc.py accept 682 2>&1 | tail -25
Exit: 0
Stages: 0 0
Output:
          "command": "grep -qF 'Landing directly: `[git] direct`' docs/REFERENCE.md\ngrep -qzE 'is[[:space:]]+no[[:space:]]+boundary' docs/REFERENCE.md\ngrep -qzE 'a[[:space:]]+ruleset[[:space:]]+stays[[:space:]]+optional' docs/REFERENCE.md\ngr
          "exit": 0,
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
      "base": "b4fc0e9d3d5c774b57c7fbeb79ad5747b8b678f4",
      "problems": [],
      "warnings": [
        "checks.md: ## The close skill offers the direct answer: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>",
        "checks.md: ## The docs name the direct landing: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"
      ]
    }

### Call 97

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/682-qualifying-account-lands-directly-under-pr/checks.md")
    t = p.read_text()
    reps = {
    "grep -qF 'close <NNN> --way direct --approved <direct.approves>' skills/close/pull-request.md":
    "grep -qzE 'close[[:space:]]+<NNN>[[:space:]]+--way[[:space:]]+direct[[:space:]]+--approved[[:space:]]+<direct.approves>' skills/close/pull-request.md",
    "grep -qF 'Landing directly: `[git] direct`' docs/REFERENCE.md":
    "grep -qzE 'Landing[[:space:]]+directly:[[:space:]]+`\\[git\\][[:space:]]+direct`' docs/REFERENCE.md",
    "grep -qF 'Sdlc-LandedVia: way=direct' docs/REFERENCE.md":
    "grep -qzE 'Sdlc-LandedVia:[[:space:]]+way=direct' docs/REFERENCE.md",
    }
    for a, b in reps.items():
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t)
    EOF
    uv run --quiet --script scripts/sdlc.py accept 682 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], d['warnings'], [c['passed'] for c in d['checks']])"
Exit: 0
Stages: 0 0
Output:
    True [] [True, True]

### Call 98

Command:
    echo "cpus=${SDLC_CPUS:-unset}"; uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" tests/test_pull_request.py tests/test_checkout.py tests/test_proposal_lifecycle.py tests/test_direct_landing.py tests/test_archive.py tests/test_config_resolution.py tests/test_pr_reading.py tests/test_board.py 2>&1 | grep -E "^FAILED|passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    cpus=1
    1751 passed, 88 skipped in 436.70s (0:07:16)

### Call 99

Command:
    uv run --group dev pytest -q tests/test_config_resolution.py -k git_direct 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'triage' == None
    E       AssertionError: assert 'read' == None
    2 failed, 7 passed, 57 deselected in 10.92s

### Call 100

Command:
    uv run --group dev pytest -q tests/test_config_resolution.py -k git_direct 2>&1 | tail -1; uv run --group dev pytest -q tests/test_direct_landing.py -k key_is_read_from_the_base 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    9 passed, 57 deselected in 0.66s
    E           AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...est-4862/test_the_key_is_read_from_the_1/repo', 'archive': {'target': 'github', 'location':
    E           assert ('direct' not in {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...est-4862/test_the_key_is_read_from_the_1/repo', 'archive': {'target': 'github', 'lo
    1 failed, 2 passed, 27 deselected in 7.63s

### Call 101

Command:
    uv run --group dev pytest -q tests/test_direct_landing.py -k key_is_read_from_the_base 2>&1 | tail -1; uv run --group dev pytest -q tests/test_modules.py::test_close_keys_are_config_keys tests/test_land.py::test_a_change_that_sets_who_lands_directly_names_it 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    3 passed, 27 deselected in 1.18s
    E       AssertionError: (('commands', 'land_deploy'), ('commands', 'land_deploy_handover'), ('commands', 'close_cleanup'), ('commands', 'close_cleanup_runs'), ('archive', 'target'), ('archive', 'command'), ...)
    E       assert (9 == 10)
    E        +  where 9 = len((('commands', 'land_deploy'), ('commands', 'land_deploy_handover'), ('commands', 'close_cleanup'), ('commands', 'close_cleanup_runs'), ('archive', 'target'), ('archive', 'command'), ...))
    E       assert ([], None) == ([{'key': 'gi...ite"'}], None)
    E
    E         At index 0 diff: [] != [{'key': 'git.direct', 'base': 'unset', 'lands': '"write"'}]

### Call 102

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_close_keys_are_config_keys tests/test_land.py::test_a_change_that_sets_who_lands_directly_names_it 2>&1 | tail -1; uv run --group dev pytest -q tests/test_archive.py -k permission 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    2 passed in 0.21s
            or None with why for another value, a failed or signed-out `gh`, a timeout, or no JSON."""
    E       AssertionError: {'role': 'owner', 'why': None}
    E       assert ('owner' == None)
    1 failed, 10 passed, 216 deselected in 0.15s

### Call 103

Command:
    uv run --group dev pytest -q tests/test_archive.py -k permission 2>&1 | tail -1; uv run --group dev pytest -q tests/test_direct_landing.py -k "offered_by_rank" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    11 passed, 216 deselected in 0.12s
            never below it, and never on a role GitHub didn't give: another word, or a failed read."""
    E           AssertionError: ('TRIAGE', {'change': '001-thing', 'main_checkout': '<tmp>/pytest-o...st-4868/test_direct_is_offered_by_rank0/repo', 'archive': {'target': 'github', 'location':
    E           assert True is False
            never below it, and never on a role GitHub didn't give: another word, or a failed read."""
    E           AssertionError: ('WRITE', {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of...st-4868/test_direct_is_offered_by_rank1/repo', 'archive': {'target': 'github', 'location':
    E           assert True is False

### Call 104

Command:
    uv run --group dev pytest -q tests/test_direct_landing.py -k "offered_by_rank" 2>&1 | tail -1; uv run --group dev pytest -q tests/test_direct_landing.py -k "third_answer" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    3 passed, 27 deselected in 3.62s
    E       AssertionError: Propose 001-thing: push its branch with its "Close 001-thing" commit to origin and open a pull request into main, which GitHub merges by rebase once its rules pass; then, on a later /sdlc:close 001, bring that branch
    E       assert (True and False)
    E        +  where True = <built-in method startswith of str object at 0x7b80575c00>('Propose 001-thing: ')
    E        +    where <built-in method startswith of str object at 0x7b80575c00> = 'Propose 001-thing: push its branch with its "Close 001-thing" commit to origin and open a pull request into main, whi...ue, remove its worktree and delete its

### Call 105

Command:
    uv run --group dev pytest -q tests/test_direct_landing.py -k "third_answer" 2>&1 | tail -1; uv run --group dev pytest -q tests/test_pull_request.py::test_a_tag_named_as_the_base_branch_never_decides_the_route 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    1 passed, 29 deselected in 0.56s
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...est-4872/test_a_tag_named_as_the_base_b0/repo', 'archive': {'target': 'github', 'location': Non
    E       assert None == 'pr'
    E        +  where None = <built-in method get of dict object at 0x109a19780>('land')

### Call 106

Command:
    uv run --group dev pytest -q tests/test_pull_request.py::test_a_tag_named_as_the_base_branch_never_decides_the_route 2>&1 | tail -1; uv run --group dev pytest -q tests/test_direct_landing.py -k "reads_the_role_again" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    1 passed in 0.45s
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...ub.com/o/r/issues/1', 'closed_because': 'its Close commit was pushed to the base branch already
    E       assert (0 == 1)
    1 failed, 29 deselected in 0.83s

### Call 107

Command:
    uv run --group dev pytest -q tests/test_direct_landing.py -k "reads_the_role_again" 2>&1 | tail -1; uv run --group dev pytest -q tests/test_direct_landing.py -k "way_direct_refuses and proposed" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    1 passed, 29 deselected in 0.53s
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...est-4876/test_way_direct_refuses_what_n0/repo', 'archive': {'target': 'github', 'location': Non
    E       assert (0 == 1)
    1 failed, 29 deselected in 0.79s

### Call 108

Command:
    uv run --group dev pytest -q tests/test_direct_landing.py -k "way_direct_refuses" 2>&1 | tail -1; uv run --group dev pytest -q tests/test_direct_landing.py -k "behind_the_remote" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    6 passed, 24 deselected in 2.94s
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...h --help' for details.. Nothing changed here or there. Run /sdlc:close 001 again, or answer `ye
    E       assert (1 == 1 and 'ship it again' in "origin refused the push of 001-thing's Close commit to main: To /private/var/folders/77/7hp7dyv131s3j_278136t8cr0000g...git push --help' for details.. Nothing changed here or there. Run /sdlc:c
    1 failed, 29 deselected in 0.81s

### Call 109

Command:
    uv run --group dev pytest -q tests/test_direct_landing.py -k "behind_the_remote" 2>&1 | tail -1; uv run --group dev pytest -q tests/test_direct_landing.py -k "pushes_first_then_finishes" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    1 passed, 29 deselected in 0.64s
    E       AssertionError: ['Close 001-thing', 'Its artifacts are in the commit before it.', 'Sdlc-Mode: manual', 'Sdlc-Coverage: none: no transcripts for this repo', 'Sdlc-Totals: elapsed=570 required=3 target=4 allowance=1', 'Sdlc-Rework: fi
    E       assert ('Closes #1' in ['Close 001-thing', 'Its artifacts are in the commit before it.', 'Sdlc-Mode: manual', 'Sdlc-Coverage: none: no transcripts for this repo', 'Sdlc-Totals: elapsed=570 required=3 target=4 allowance=1', 'Sdlc-Rew
    1 failed, 29 deselected in 0.85s

### Call 110

Command:
    grep -n "            _forget_proposal(c)
    " scripts/closing.py | head; grep -n "_forget_proposal(c)" scripts/closing.py
Exit: 0
Output:
    3881:            _forget_proposal(c)
    1970:        _forget_proposal(c)
    3881:            _forget_proposal(c)
    3897:    _forget_proposal(c)

### Call 111

Command:
    uv run --group dev pytest -q tests/test_direct_landing.py -k "pushes_first_then_finishes" 2>&1 | tail -1; uv run --group dev pytest -q tests/test_direct_landing.py -k "refused_push_changes_nothing" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    1 passed, 29 deselected in 0.82s
    E       AssertionError: assert ((['refs/heads...cbedc', ...}}) == (['refs/heads...d2c42f6'], {})
    E
    E         At index 1 diff: {'001-thing': {'commit': 'b326aad71e2f3737fef3450e49647259f7b89b80', 'commits': 1, 'base': '36011006edecf0d195aee7874b8b05794d2c42f6', 'direct': 'ae4a7d43b186544f6f0728d1abc96c8b703cbedc', 'approved': {'deploy': N
    E         Use -v to get more diff)

### Call 112

Command:
    uv run --group dev pytest -q tests/test_direct_landing.py -k "refused_push_changes_nothing" 2>&1 | tail -1; uv run --group dev pytest -q tests/test_direct_landing.py -k "reported_failed_that_landed" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    2 passed, 28 deselected in 1.48s
    ____________ test_a_push_reported_failed_that_landed_still_finishes ____________
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-4885/test_a_push_reported_failed_th0')
    remote = PosixPath('<tmp>/pytest-of-<user>/pytest-4885/test_a_push_reported_failed_th0/github.com/o/r.git')

### Call 113

Command:
    uv run --group dev pytest -q tests/test_direct_landing.py -k "reported_failed_that_landed" 2>&1 | grep -E "^E   " | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...the connection dropped. Nothing changed here or there. Run /sdlc:close 001 again, or answer `ye
    E       assert (1 == 0)

### Call 114

Command:
    uv run --group dev pytest -q tests/test_direct_landing.py -k "reported_failed_that_landed or unreadable_remote" 2>&1 | tail -1; uv run --group dev pytest -q tests/test_direct_landing.py -k "stop_between_the_push" 2>&1 | grep -E "^E   |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    2 passed, 28 deselected in 1.54s
    E       AssertionError: assert None == 'direct'
    E        +  where None = <function proposal_state at 0x109509bc0>({'commit': '45748dc7af477c4873ae30862e583b3e912bc55f', 'commits': 1, 'base': '880fc37988d29af4bcaf26d77d64fa87e06ede58', 'direct': 'b126d135bb507df4c5eaf1f0166484d46a1febae',
    E        +    where <function proposal_state at 0x109509bc0> = <module 'sdlc_run_records' from '<path-to-clone>/.claude/worktrees/682-qualifying-account-lands-directly-under-pr/scripts/run_records.py'>.proposal_state

### Call 115

Command:
    uv run --group dev pytest -q tests/test_direct_landing.py -k "stop_between_the_push or record_the_remote_lacks" 2>&1 | tail -1; uv run --group dev pytest -q tests/test_direct_landing.py -k "moves_nothing_it_can_t" 2>&1 | grep -E "^E   |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    1 failed, 1 passed, 28 deselected in 1.80s
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...on main's own line with 001-thing's commits right before it, so release and the retrospective w
    E       assert (1 == 1 and 'merge' in ['verify', 'archive', 'record landing', 'remove worktree', 'delete branch'])
    1 failed, 29 deselected in 0.76s

### Call 116

Command:
    uv run --group dev pytest -q tests/test_direct_landing.py -k "stop_between_the_push or record_the_remote_lacks or moves_nothing_it_can_t" 2>&1 | tail -1; uv run --group dev pytest -q tests/test_direct_landing.py -k "survives_both_handoffs" 2>&1 | grep -E "^E   |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    3 passed, 27 deselected in 2.51s
    E       AssertionError: assert ['001-thing',...pproved', 'k'] == ['001-thing',...ay', 'direct']
    E
    E         Right contains 2 more items, first extra item: '--way'

### Call 117

Command:
    uv run --group dev pytest -q tests/test_direct_landing.py -k "survives_both_handoffs" 2>&1 | tail -1; uv run --group dev pytest -q tests/test_direct_landing.py -k "says_a_direct_landing_waits" 2>&1 | grep -E "^E   |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    1 passed, 29 deselected in 0.43s
    E       AssertionError: {'said': 'waiting on review: /sdlc:close 001 once it has merged', 'url': None}
    E       assert 'waiting on r...it has merged' == 'landing dire...1 finishes it'
    E

### Call 118

Command:
    grep -n 'way={way}' scripts/closing.py; grep -n 'refs/heads/{c.trunk}' scripts/closing.py
Exit: 0
Output:
    2852:    via = f"way=pr commits={count}" if way == "pr" else f"way={way}"
    1954:        tip = sdlc._git(main, "rev-parse", f"refs/heads/{c.trunk}")
    1981:    if err := _push(c.main, c.plan["remote"], f"refs/heads/{c.trunk}"):
    2437:    made = _ask_remote(c.main, "fetch", "-q", c.remote, f"+refs/heads/{c.trunk}:{ref}")
    3752:    ref, where = (c.tip, f"{c.remote}'s {c.trunk}") if held else (f"refs/heads/{c.trunk}", c.trunk)
    3869:    if err := _push(c.main, c.remote, f"{close}:refs/heads/{c.trunk}"):
    3871:        made = _ask_remote(c.main, "fetch", "-q", c.remote, f"+refs/heads/{c.trunk}:{ref}")

### Call 119

Command:
    uv run --group dev pytest -q tests/test_direct_landing.py -k "landed_to_release_and_retro" 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'stages': {}, 'roles': {}, 'blocked': {}, 'mode': 'manual', ...}
    E       assert {'way': 'pr', 'commits': 1} == {'way': 'direct'}
    E
    E         Differing items:

### Call 120

Command:
    uv run --group dev pytest -q tests/test_direct_landing.py -k "landed_to_release_and_retro" 2>&1 | tail -1; uv run --group dev pytest -q tests/test_skills.py -k "only_the_named_steps_push" 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    1 passed, 29 deselected in 0.85s
    E       AssertionError: c: _Close) -> int:
    E             """Push the change's recorded `Close` to the remote's base branch, unforced, whatever `git.push`
    E             says: the answer that ran this named the push. A push git calls failed is checked against the
    E             remote before anything is forgotten: the `Close` there finishes, absent it is forgotten and

### Call 121

Command:
    git diff --stat | tail -3; uv run --group dev pytest -q -n 1 tests/test_direct_landing.py tests/test_proposal_lifecycle.py tests/test_skills.py tests/test_config_resolution.py 2>&1 | tail -1; uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1
Exit: 1
Stages: 1
Output:
    12 | a change to `_close_pr()`, which proposes it (`_propose()`), waits on it, or finishes it once GitHub
    13 | merged it (`_finish()`, whose steps are `_finish_steps()`), or, on `yes, land it directly` (682),
    14 | pushes its `Close` to the base branch itself and then finishes it (`_land_direct()`). A local close runs none of it, and
       |                                                                                                     ^^^^^^^^^^^^^^^^^^^^
    15 | `cmd_pr_check()` says what a repo needs first. A release through one (534) is here for the same
    16 | reason, from `_release_pr()` down: `sdlc.cmd_release()` hands it a `_ReleasePr` and the plan, and it
       |

    E501 Line too long (101 > 100)
      --> scripts/closing.py:44:101
       |
    42 | What it keeps: the core pushes in two functions. `_push()` is never forced, called only by
    43 | `cmd_publish`, by `cmd_close`, `cmd_release` and `_push_tags()` through `_push_plan()`, and by
    44 | `_push_direct()`, a direct landing's (682) one push of its `Close` to the base branch, behind close's
       |                                                                                                     ^
    45 | own answer.
    46 | `_push_change()` is the one forced push, called by `_propose()` for a change's own branch, and by
       |

    Found 2 errors.

### Call 122

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1; awk 'length > 100 {print FILENAME": "FNR}' scripts/closing.py | head
Exit: 0
Stages: 0 0
Output:
       |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^
    16 | reason, from `_release_pr()` down: `sdlc.cmd_release()` hands it a `_ReleasePr` and the plan, and it
    17 | proposes (`_propose_release()`), waits (`_wait_release()`) or tags what GitHub merged
       |

    E501 Line too long (128 > 100)
      --> scripts/closing.py:46:101
       |
    44 | `_push_direct()`, a direct landing's (682) one push of its `Close` to the base branch, behind
    45 | close's own answer. `_push_change()` is the one forced push, called by `_propose()` for a
    46 | change's own branch, and by `_propose_release()` and `_drop_release_branch()` for `sdlc.RELEASE_BRANCH`, and by `_push_record()`
       |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    47 | and `_drop_record_branch()` for a record's own (`sdlc.RECORD_BRANCH_RE`): never the base's, with a
    48 | lease naming the exact commit expected there. The branch a release's closed pull request left is
       |

    Found 2 errors.
    scripts/closing.py: 15
    scripts/closing.py: 36
    scripts/closing.py: 46

### Call 123

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1 && uv run --group dev pytest -q tests/test_modules.py tests/test_skills.py -k "push or docstring or module" 2>&1 | tail -1
Exit: 1
Stages: 1
Output:
    15 | close runs none of it, and `cmd_pr_check()` says what a repo needs first. A release through one
    16 | (534) is here for the same reason, from `_release_pr()` down: `sdlc.cmd_release()` hands it a
    17 | `_ReleasePr` and the plan, and it proposes (`_propose_release()`), waits (`_wait_release()`) or tags what GitHub merged
       |                                                                                                     ^^^^^^^^^^^^^^^^^^^
    18 | (`_finish_release()`), or gives the release back to be made locally, which ends a closed one with
    19 | `_leave_proposal()` (543). A retrospective and a setup refresh through one (554) share one path,
       |

    E501 Line too long (148 > 100)
      --> scripts/closing.py:48:101
       |
    46 | …p_release_branch()` for
    47 | …record_branch()` for a record's own
    48 | …naming the exact commit expected there. The branch a release's closed pull request left is
       |                                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    49 | …named it and with `git.push` naming
    50 | …ain commits on top of what close pushed
       |

    Found 2 errors.

### Call 124

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1 && sed -n 3,60p scripts/closing.py
Exit: 1
Output:
    17 | `_ReleasePr` and the plan, and it proposes (`_propose_release()`), waits (`_wait_release()`) or
    18 | tags what GitHub merged (`_finish_release()`), or gives the release back to be made locally,
    19 | which ends a closed one with `_leave_proposal()` (543). A retrospective and a setup refresh through one (554) share one path,
       |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^
    20 | from `_record_pr()` down: `retro.cmd_retro_commit()` and `sdlc.cmd_setup_commit()` each hand it a
    21 | `_RecordPr`, and it proposes the commit (`_propose_record()`), waits (`_wait_record()`), makes it
       |

    E501 Line too long (151 > 100)
      --> scripts/closing.py:49:101
       |
    47 | …ecord_branch()` for a record's own
    48 | …aming the exact commit expected
    49 | …eleted only by the local release after it, on a yes that named it and with `git.push` naming
       |                                           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    50 | …in commits on top of what close pushed
    51 | … 533), only behind a yes that named each
       |

    Found 2 errors.

### Call 125

Command:
    python3 - <<'EOF'
    import textwrap, pathlib
    p = pathlib.Path("scripts/closing.py")
    text = p.read_text()
    head, rest = text.split('"""', 2)[1], None
    doc = text.split('"""')[1]
    paras = doc.split("\n\n")
    out = []
    for para in paras:
        if para.startswith("What lives here") or para.startswith("What it keeps"):
            para = textwrap.fill(" ".join(para.split()), width=100, break_long_words=False, break_on_hyphens=False)
        out.append(para)
    new = "\n\n".join(out)
    p.write_text(text.replace(doc, new, 1), newline="\n")
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1 && git diff scripts/closing.py | head -90
Exit: 0
Stages: 0 0
Output:
    -the local branch, whose folder every reader still needs; `sdlc.PROPOSALS` holds how far close got,
    -so any stop is safe to rerun, and close never merges, approves or rebases on GitHub. `sdlc.py
    -checkout` (535) writes that record too, on another machine: `proposed_entry()` reads it back from
    -the `Close` commit close made, and `adopt_proposal()` keeps it. Close holds `_main_lock()` from its
    -merge to its `Close` commit, reentrant within a thread and inherited by a handed-off close through
    -`LOCK_HELD_ENV` until that child's `Close` commit, when, asked by `LOCK_RELEASE_ENV`, it says so and
    -the parent lets its own lock go; `fcntl` and `msvcrt` are imported only inside the functions that
    -need them.
    -The measure step reads a factory run's files on the change's branch through
    -`sdlc.run_records` (`scripts/run_records.py`): the git reads are here (`_branch_files()`),
    -the parsing is the module's.
    -"""
    +`cmd_publish`, by `cmd_close`, `cmd_release` and `_push_tags()` through `_push_plan()`, and by
    +`_push_direct()`, a direct landing's (682) one push of its `Close` to the base branch, behind
    +close's own answer. `_push_change()` is the one forced push, called by `_propose()` for a change's
    +own branch, and by `_propose_release()` and `_drop_release_branch()` for `sdlc.RELEASE_BRANCH`, and
    +by `_push_record()` and `_drop_record_branch()` for a record's own (`sdlc.RECORD_BRANCH_RE`): never
    +the base's, with a lease naming the exact commit expected there. The branch a release's closed pull
    +request left is deleted only by the local release after it, on a yes that named it and with
    [This command modified 1 file you've previously read: scripts/closing.py. Call Read before editing.]

### Call 126

Command:
    git diff scripts/closing.py | sed -n 90,110p
Exit: 0
Stages: 0 0
Output:
    +`git.push` naming release. On a change's branch that may be a teammate's: plain commits on top of
    +what close pushed are folded into the change's own commit first (`_folded()`, 533), only behind a
    +yes that named each (`_agreed()`), and any other is refused (`_sort_fixups()`). While a change waits
    +on its pull request, its `Close` commit is on its remote branch and under `sdlc.PROPOSED_REF` alone,
    +never on the local branch, whose folder every reader still needs; `sdlc.PROPOSALS` holds how far
    +close got, so any stop is safe to rerun, and close never merges, approves or rebases on GitHub.
    +`sdlc.py checkout` (535) writes that record too, on another machine: `proposed_entry()` reads it
    +back from the `Close` commit close made, and `adopt_proposal()` keeps it. Close holds `_main_lock()`
    +from its merge to its `Close` commit, reentrant within a thread and inherited by a handed-off close
    +through `LOCK_HELD_ENV` until that child's `Close` commit, when, asked by `LOCK_RELEASE_ENV`, it
    +says so and the parent lets its own lock go; `fcntl` and `msvcrt` are imported only inside the
    +functions that need them. The measure step reads a factory run's files on the change's branch
    +through `sdlc.run_records` (`scripts/run_records.py`): the git reads are here (`_branch_files()`),
    +the parsing is the module's."""

     from __future__ import annotations

    @@ -1340,6 +1340,9 @@ class _Close:
             self.foreign: list[str] = []  # the refusal for commits there that can't be folded
             self.shown: dict = {}  # the deploy and cleanup plans `--check` could show

### Call 127

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1 && uv run --group dev pytest -q -n 1 tests/test_modules.py tests/test_skills.py tests/test_direct_landing.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    532 files already formatted
    971 passed in 26.92s

### Call 128

Command:
    git grep -n -E 'git\.land`?,? `?(git\.)?push|land_deploy.*close_cleanup.*git' -- README.md docs plugins/factory/README.md plugins/factory/skills | head; echo ---; git grep -n -E 'proposed, (open|waiting)|states? (are|is) .*merged.*closed' -- docs README.md | head; echo ---; git grep -n 'git.direct\|\[git\] direct' -- README.md docs plugins AGENTS.md skills | cut -c1-140
Exit: 0
Stages: 0 0
Output:
    ---
    ---
    AGENTS.md:174:(`landing._pr_propose()`). Where the base branch's `[git] direct` names a role the account holds,
    docs/CONTRIBUTING.md:680:  where `[git] direct` names a floor (682); a tracker without it offers none.
    docs/PROCESS.md:279:change, and ends one in any other state only once it is dropped. Where `[git] direct` offers it,
    docs/REFERENCE.md:166:lands here at all, and `git.direct`, who may land one directly) carries a `commands` signal at the factory's landing i
    docs/REFERENCE.md:472:**Landing directly: `[git] direct`.** A base branch on `land = "pr"` may also name the lowest GitHub
    plugins/factory/README.md:323:  `git.land` (whether a close lands here at all) or `git.direct` (who may land one directly)
    plugins/factory/scripts/landing.py:1317:# there (`git.direct`, 682), so an earlier
    plugins/factory/skills/land/SKILL.md:164:`archive.command`, `git.push`, `git.land`, `git.direct` or `release.remote`, each with its base and
    skills/close/pull-request.md:24:`direct` is there when the base branch sets `[git] direct`: its `floor`, the `role` GitHub gave the

### Call 129

Command:
    git grep -n -E 'way=(pr|local)' -- docs README.md scripts/*.py plugins | cut -c1-160 | head -20; echo ---; git grep -n -E 'git\.push.*git\.land|"push", "land"' -- '*.py' '*.md' | cut -c1-160 | head
Exit: 0
Stages: 0 0 0
Output:
    docs/FEATURES.md:228:- **`Sdlc-LandedVia`**: a change that landed through a pull request (`way=pr`), and how many commits of its own sit before its `Close` comm
    docs/REFERENCE.md:468:record. The `Close` commit carries `Sdlc-LandedVia: way=pr commits=<n>`; its author date is the day
    plugins/factory/scripts/landing.py:3954:    commit has one parent and `Sdlc-LandedVia: way=pr commits=<n>`, `n` the train's
    scripts/closing.py:2850:    via = f"way=pr commits={count}" if way == "pr" else f"way={way}"
    scripts/closing.py:3056:        return None, f"has no `{LANDED_VIA}: way=pr commits=<n>` line, so close never proposed it"
    scripts/metrics.py:224:it: `Sdlc-LandedVia: way=pr commits=<n>`, `n` the change's own commits, those before the `Close` on
    ---
    docs/REFERENCE.md:165:`archive.command`, `git.push` and `release.remote`, where it pushes, `git.land`, whether it
    plugins/factory/skills/land/SKILL.md:164:`archive.command`, `git.push`, `git.land`, `git.direct` or `release.remote`, each with its base and landed values, or a
    skills/close/SKILL.md:3:description: Close a shipped change from the session you're in — bring the session back to the main checkout, fast-forward main to the c

### Call 130

Command:
    sed -n 228,229p docs/FEATURES.md | cut -c1-400; sed -n 222,230p scripts/metrics.py
Exit: 0
Output:
    - **`Sdlc-LandedVia`**: a change that landed through a pull request (`way=pr`), and how many commits of its own sit before its `Close` commit (`commits=`), so its size is counted from where it landed, or one a qualifying account landed dire
    - **`Sdlc-Counted`**: on a retrospective proposed through a pull request, the base commit its figures were counted to, which the next retrospective's window starts from, so what landed while it waited is counted next time; none on a local o

    A change that landed through a pull request (527) says so on its `Close` commit, the last line of
    it: `Sdlc-LandedVia: way=pr commits=<n>`, `n` the change's own commits, those before the `Close` on
    the base's first-parent line, so a reader counts back past them rather than trust a sha GitHub
    rewrote. That commit's author date is when the change was proposed, where its spans end, and its
    committer date when it landed. A change landed directly where its base branch takes pull requests
    (682) says `Sdlc-LandedVia: way=direct`, with nothing to count: its `Close` sits right on its
    `Sdlc-Base:`. A line without it, every local close, landed here. Written by `closing.py`, not a
    function here, and read back as the dict `landedvia`.

### Call 131

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 682 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
    682-qualifying-account-lands-directly-under-pr: [commands] round_remote couldn't run (exit 75), so [commands] check runs here
    All checks passed!
    532 files already formatted
    F.......                                                                 [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [405] == []
    E
    E         Left contains one more item: 405
    E         Use -v to get more diff

    tests/test_feature_map.py:368: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [4...
    1 failed, 7 passed, 745 deselected in 1.85s

### Call 132

Command:
    sed -n 398,412p AGENTS.md
Exit: 0
Output:
      skill has a `push` rule or runs `git push`; the core's two git pushes are in `closing.py`.
      `_push()`, never forced, is called only by `cmd_publish`, and through `_push_plan()` by
      `cmd_close`, `cmd_release` and, for the tags of a release its pull request landed, release's
      `_push_tags()`, so each pushes only when `git.push` names it, behind the question it already
      asks; and by `_push_direct()`, called only by `_land_direct()`, which pushes a direct landing's
      `Close` to `refs/heads/<base>` alone whatever `git.push` says, behind close's own answer `yes,
      land it directly` (682). `_push_change()`, the one forced push, is called only for what lands,
      or was proposed, through a pull request: by close's `_propose()`, for the change's own branch alone, and by
      release's `_propose_release()` and `_drop_release_branch()`, for `sdlc-release` alone, which the
      second deletes: once a release has merged, or, in the local release made after its pull request
      was closed unmerged (`_leave_proposal()`), when `git.push` names release and the question named
      the deletion; and by `_push_record()` and `_drop_record_branch()`, for a retrospective's, a
      setup refresh's or a register move's own branch alone (`RECORD_BRANCH_RE`), which the second
      deletes once merged, or as a new one replaces one closed unmerged, only while it holds the
      commit pushed there. Each names in its lease the exact commit expected there, and the base

### Call 133

Command:
    awk 'length > 100 {print FILENAME": "FNR}' AGENTS.md docs/*.md skills/close/*.md plugins/factory/README.md; uv run --group dev pytest -q --static tests/test_feature_map.py 2>&1 | tail -1
Exit: 0
Stages: 4 0
Output:
    plugins/factory/README.md: 1321
    plugins/factory/README.md: 1536
    plugins/factory/README.md: 1581
    plugins/factory/README.md: 1833
    plugins/factory/README.md: 1914
    plugins/factory/README.md: 1934
    plugins/factory/README.md: 1950
    plugins/factory/README.md: 1988
    plugins/factory/README.md: 2024
    plugins/factory/README.md: 2026
    plugins/factory/README.md: 2027
    plugins/factory/README.md: 2028
    plugins/factory/README.md: 2029
    plugins/factory/README.md: 2049
    plugins/factory/README.md: 2077
    plugins/factory/README.md: 2091
    plugins/factory/README.md: 2092
    plugins/factory/README.md: 2177
    plugins/factory/README.md: 2183
    no tests ran in 0.02s

### Call 134

Command:
    python3 -c "
    for n,l in enumerate(open('AGENTS.md',encoding='utf-8').read().splitlines(),1):
        if len(l)>100: print(n,len(l))"; uv run --group dev pytest -q tests/test_feature_map.py -k 100_columns 2>&1 | tail -1
Exit: 0
Stages: 1 0
Output:
    407 114
    1 failed, 14 deselected in 0.30s

### Call 135

Command:
    sed -n 403,410p AGENTS.md
Exit: 0
Output:
      `Close` to `refs/heads/<base>` alone whatever `git.push` says, behind close's own answer `yes,
      land it directly` (682). `_push_change()`, the one forced push, is called only for what lands,
      or was proposed, through a pull request: by close's `_propose()`, for the change's own branch
      alone, and by release's `_propose_release()` and `_drop_release_branch()`, for `sdlc-release`
      alone, which the second deletes: once a release has merged, or, in the local release made after its pull request
      was closed unmerged (`_leave_proposal()`), when `git.push` names release and the question named
      the deletion; and by `_push_record()` and `_drop_record_branch()`, for a retrospective's, a
      setup refresh's or a register move's own branch alone (`RECORD_BRANCH_RE`), which the second

### Call 136

Command:
    python3 - <<'EOF'
    import textwrap, pathlib
    p = pathlib.Path("AGENTS.md")
    lines = p.read_text(encoding="utf-8").split("\n")
    start = next(i for i,l in enumerate(lines) if l.startswith("- **Only the named steps push**"))
    end = next(i for i in range(start+1, len(lines)) if not lines[i].startswith("  "))
    body = " ".join(" ".join(lines[start:end]).split())
    assert body.startswith("- ")
    new = textwrap.fill(body[2:], width=100, initial_indent="- ", subsequent_indent="  ", break_long_words=False, break_on_hyphens=False).split("\n")
    lines[start:end] = new
    p.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_skills.py -k "100_columns or named_steps_push or agents" 2>&1 | tail -1; git diff --stat AGENTS.md
Exit: 0
Output:
    20 passed, 725 deselected in 0.41s
     AGENTS.md | 35 ++++++++++++++++++++---------------
     1 file changed, 20 insertions(+), 15 deletions(-)

### Call 137

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 682 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 5.845 tests/test_setup_lifecycle.py
    remote-gate-time 3.376 tests/test_ship_marker.py
    remote-gate-time 3.358 tests/test_ship_rounds.py
    remote-gate-time 9.011 tests/test_skills.py
    remote-gate-time 0.373 tests/test_spawn_git.py
    remote-gate-time 17.570 tests/test_surface.py
    remote-gate-time 15.779 tests/test_train_lifecycle.py
    remote-gate-time 1.258 tests/test_upstream.py
    remote-gate-time 15.489 tests/test_windows.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses - AssertionError: drop the argument:
    FAILED tests/test_deploy_lifecycle.py::test_no_reader_of_the_state_is_left_out - AssertionError: ['closing._direct_preview reads the state: list it', 'closing._finish_direct reads the state: list it', 'closing._land...it', 'closing._step_ta
    Remote gate red (red at gate (3): pytest, gate (4): pytest): run 52655811621
    682-qualifying-account-lands-directly-under-pr: the remote gate warns: the gate mirror's Actions budget runs out in about 1.9 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $1 would carry it there

### Call 138

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py -k fixture_it_never_uses tests/test_deploy_lifecycle.py 2>&1 | grep -E "^E  " | head -20; grep -n "_proposal_refusals\|_landing_refusals\|READERS\|def test_no_reader_of_the_state" tests/test_deploy_lifecycle.py | head -20
Exit: 0
Stages: 0 0
Output:
    E       AssertionError: drop the argument:
    E         test_direct_landing.py: test_way_direct_survives_both_handoffs: capsys
    E       assert ['test_direct...offs: capsys'] == []
    E
    E         Left contains one more item: 'test_direct_landing.py: test_way_direct_survives_both_handoffs: capsys'
    E         Use -v to get more diff
    4:has its entry in `ENTRIES` and each reader in `READERS` its cell. `test_deploy.py` holds what each
    248:READERS = {
    306:    "closing._proposal_refusals": "adds `_open_deploys()`'s refusals to a proposal's",
    337:    gone = lifecycles.missing_cells(LIFECYCLE, READERS)
    351:    wrong = lifecycles.wrong_cells(READERS, state, answer)
    356:def test_no_reader_of_the_state_is_left_out() -> None:
    366:    left = lifecycles.unlisted(lifecycles.found_in_scripts(_reads), READERS, PASSES_ON)

### Call 139

Command:
    sed -n 240,380p tests/test_deploy_lifecycle.py; uv run --group dev pytest -q tests/test_deploy_lifecycle.py -k left_out 2>&1 | grep -E "^E  " | head
Exit: 0
Stages: 1 0 0
Output:
            "def other(d):\n    return d.get('state')\n"
        )
        assert lifecycles.found_in("m", sample, _reads) == {"m.asked", "m.shown", "m.deploy_of"}
        left = lifecycles.unlisted(lifecycles.found_in_scripts(_reads), READERS, PASSES_ON)
        assert not left, left


    # ---------------------------------------------------------------- the guard on a close (R6)


    def _held(root: Path, ident: str, check: bool, capsys, monkeypatch) -> bool:
        """Whether `close` is refused for 009's deploy; for any other reason is a failure."""
        monkeypatch.chdir(root)
        out = _out(capsys, sdlc.closing.cmd_close, root, ident, check)[1]
        held = [why for why in out["refusals"] if "no other change closes until then" in why]
        assert out["refusals"] == held, out["refusals"]
        return bool(held)

    E       AssertionError: ['closing._direct_preview reads the state: list it', 'closing._finish_direct reads the state: list it', 'closing._land...it', 'closing._step_take_direct reads the state: list it', 'closing._proposal_refusals is liste
    E       assert not ['closing._direct_preview reads the state: list it', 'closing._finish_direct reads the state: list it', 'closing._land...it', 'closing._step_take_direct reads the state: list it', 'closing._proposal_refusals is listed and

### Call 140

Command:
    uv run --group dev pytest -q tests/test_deploy_lifecycle.py -k left_out -vv 2>&1 | grep -oE "'closing\.[a-z_]+ [^']*'" | sort -u; for f in _direct_preview _finish_direct _land_direct _step_take_direct _landing_refusals _check_direct; do echo "== $f"; awk "/^def $f\\(/,/^def [a-z_]+\\(/" scripts/closing.py | grep -nE "deploy|_open_deploys|_commands" | head -5; done
Exit: 0
Output:
    'closing._direct_preview reads the state: list it'
    'closing._finish_direct reads the state: list it'
    'closing._land_direct reads the state: list it'
    'closing._landing_refusals reads the state: list it'
    'closing._proposal_refusals is listed and reads it no more'
    'closing._step_take_direct reads the state: list it'
    == _direct_preview
    == _finish_direct
    == _land_direct
    == _step_take_direct
    == _landing_refusals
    == _check_direct

### Call 141

Command:
    for f in _direct_preview _finish_direct _land_direct _step_take_direct _landing_refusals; do echo "== $f"; python3 - "$f" <<'EOF'
    import ast,sys
    src=open("scripts/closing.py").read()
    for n in ast.walk(ast.parse(src)):
        if isinstance(n,ast.FunctionDef) and n.name==sys.argv[1]:
            seg=ast.get_source_segment(src,n)
            for i,l in enumerate(seg.splitlines()):
                if "deploy" in l: print(i,l.strip())
    EOF
    done
Exit: 0
Output:
    == _direct_preview
    3 then the deploy and the cleanup it runs."""
    8 lines += [f"Then runs its deploy: {ran['deploy']}"] if ran["deploy"] else []
    == _finish_direct
    4 the deploy and the cleanup the yes named, read from the base before the change. It pushes and
    9 if ran != (entry.get("approved") or {"deploy": None, "cleanup": None}):
    10 return _refuse(c, f"{c.trunk} came with another deploy or cleanup than the yes named: "
    12 c.deploy, c.wipe = plans["deploy"], plans["cleanup"]
    35 _let_deploy_go(c)
    == _land_direct
    9 "or names another deploy or cleanup. Nothing was written: close --check "
    28 if held := _open_deploys(c):
    == _step_take_direct
    2 if not c.entry.get("landed") and (held := _open_deploys(c)):
    == _landing_refusals
    2 any commit or push: an issue it wasn't numbered from, another change's open deploy, a branch
    12 found += _open_deploys(c)

### Call 142

Command:
    grep -n "def test_way_direct_survives_both_handoffs" -A3 tests/test_direct_landing.py; grep -n "capsys" tests/test_direct_landing.py | sed -n 1,3p
Exit: 0
Stages: 0 0
Output:
    473:def test_way_direct_survives_both_handoffs(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    474-    """R16: the handoff to main's script and the one to the merged script both carry
    475-    `--way direct`."""
    476-    root = pr._repo(tmp_path, DIRECT)
    22:def _check(root, capsys, monkeypatch, **flags) -> tuple[int, dict]:
    23:    return pr._close(root, "001", capsys, monkeypatch, check_only=True, **flags)
    26:def _direct(root, capsys, monkeypatch, **flags) -> tuple[int, dict]:

### Call 143

Command:
    uv run --group dev pytest -q -n 1 tests/test_deploy_lifecycle.py tests/test_suite_shape.py tests/test_direct_landing.py 2>&1 | tail -2; for t in tests/test_*lifecycle*.py; do :; done; uv run --group dev pytest -q -n 1 tests/test_*lifecycle*.py -k "left_out" 2>&1 | tail -1; uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1
Exit: 0
Output:
    ...................................................                      [100%]
    51 passed in 27.65s
    7 passed in 5.46s
    All checks passed!
    533 files already formatted

### Call 144

Command:
    git status --short | grep -v '^ M'
Exit: 0
Stages: 0 0
Output:
    ?? .sdlc/work/682-qualifying-account-lands-directly-under-pr/
    ?? tests/test_direct_landing.py

### Call 145

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 682 2>&1 | grep -vE '^remote-gate-time' | tail -12
Exit: 0
Stages: 0 0 0
Output:
    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    682-qualifying-account-lands-directly-under-pr: the remote gate warns: the gate mirror's Actions budget runs out in about 1.9 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $1 would carry it there

### Call 146

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 682 2>&1 | grep -vE '^remote-gate-time' | tail -4; git diff --stat | tail -1
Exit: 0
Stages: 0 0
Output:
    682-qualifying-account-lands-directly-under-pr: this code already passed an earlier check (2026-12-30T01:51:18Z), which the round's snapshot takes as its gate; nothing ran
     26 files changed, 733 insertions(+), 120 deletions(-)

