# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 74834959-754e-472a-8ff2-5bbdc2699ae4
Task: build

### Call 1

Command:
    cd .sdlc/work/547-closing-list-markers-and-board-alias && ls -R . && cat intent.md spec.md plan.md; cat decisions.md notes.md 2>/dev/null; git status --short | head
Exit: 0
Output:
    - Does the board reach the tracker for the alias rule, as 536 now has it do for pull-request
      state, or does the rule move to core so the board needs no tracker loaded for a link?
    - Does the person's throwaway-repo check that 2026-12-23-3 names gain these shapes, and where is
      that check written down?

    ## Approach

    For 2026-12-23-3, allow between keyword and reference a list marker at a line start (`-`, `+`,
    `*`, `\d+[.)]`), `&nbsp;` and other HTML entities, and a markdown link's `[text](` before a URL
    reference, with one test per shape beside `defused()`'s existing ones. For 2026-12-23-22, have
    `_issue_base()` take owner and repo from the same reading the tracker uses for an SSH alias
    (`github.py`'s `SSH_URL_RE` and its `ssh -G` host check, reached as 536 has the board reach the
    tracker, or a shared helper), drop the board's `GITHUB_RE`, and add a test with a fake `ssh` on
    `PATH`.

    Nits taken in: 2026-12-23-3, 2026-12-23-22
    cat: spec.md: No such file or directory
    cat: plan.md: No such file or directory
    ?? ./

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/547-closing-list-markers-and-board-alias; git log --oneline -5; git log --oneline main -5; git log --oneline HEAD..main | wc -l; grep -n "CLOSING_PAIR_RE\|def defused\|SSH_URL_RE\|ssh\|github.com\|^def \|^[A-Z_]* = " scripts/trackers/github.py; grep -n "GITHUB_RE\|_issue_base\|tracker\|issue_base\|github" scripts/board.py; grep -rn "GITHUB_RE\|_issue_base\|CLOSING_PAIR_RE" --include=* . | grep -v "^./.git/" | cut -c1-200
Exit: 0
Output:
    502:def _issue_base(home: Path, cfg: dict) -> str | None:
    503:    """`https://github.com/<owner>/<repo>/issues/` when changes take their GitHub issue's number,
    506:        if sdlc.ids_mode(home, cfg) != "github":
    511:    m = GITHUB_RE.search(url)
    512:    return f"https://github.com/{m.group(1)}/{m.group(2)}/issues/" if m else None
    tests/test_board.py:570:    assert board._issue_base(repo, cfg) is None, "local numbering has no issue to link"
    tests/test_board.py:572:    assert board._issue_base(repo, cfg) == "https://github.com/someone/drafts/issues/"
    .sdlc/work/547-closing-list-markers-and-board-alias/intent.md:25:- **2026-12-23-3.** `CLOSING_PAIR_RE` in `scripts/trackers/github.py` decides which references
    .sdlc/work/547-closing-list-markers-and-board-alias/intent.md:34:  (`GITHUB_RE` and `_issue_base()` in `scripts/board.py`). 542 taught the tracker to know a remote
    .sdlc/work/547-closing-list-markers-and-board-alias/intent.md:61:- **Files & components:** `scripts/trackers/github.py` (`CLOSING_PAIR_RE`, `defused()`, its SSH
    .sdlc/work/547-closing-list-markers-and-board-alias/intent.md:62:  alias reading), `scripts/board.py` (`GITHUB_RE`, `_issue_base()`), and their tests.
    .sdlc/work/547-closing-list-markers-and-board-alias/intent.md:89:`_issue_base()` take owner and repo from the same reading the tracker uses for an SSH alias
    .sdlc/work/547-closing-list-markers-and-board-alias/intent.md:91:tracker, or a shared helper), drop the board's `GITHUB_RE`, and add a test with a fake `ssh` on
    .sdlc/work/inbox.md:181:Left undone by 542-github-remote-through-ssh-alias, filed as a nit when it landed: The board builds its issue links from the remote's URL by its own pattern (`GITHUB_RE` in `sc
    scripts/board.py:95:GITHUB_RE = re.compile(r"github\.com[:/]([^/\s]+)/([^/\s]+?)(?:\.git)?/?$")
    scripts/board.py:176:    issues = _issue_base(home, cfg)
    scripts/board.py:502:def _issue_base(home: Path, cfg: dict) -> str | None:
    scripts/board.py:511:    m = GITHUB_RE.search(url)
    scripts/trackers/github.py:58:CLOSING_PAIR_RE = re.compile(
    scripts/trackers/github.py:378:        return CLOSING_PAIR_RE.sub(lambda m: f"{m[1]}`{m[2]}`" if m[1] else m[0], text)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/547-closing-list-markers-and-board-alias; grep -rn "defused\|ssh" tests/*.py | cut -c1-170; grep -rn -i "alias" docs README.md plugins/factory/README.md scripts/*.py | cut -c1-200; grep -n "2026-12-23-3\b\|2026-12-23-22" -A14 .sdlc/work/inbox.md; grep -rn -i "throwaway" docs .sdlc/*.md scripts tests | cut -c1-200 | head
Exit: 0
Output:
    179:## [2026-12-23-22] [nit] The board shows no issue links for a remote reached through an SSH alias
    180-
    181-Left undone by 542-github-remote-through-ssh-alias, filed as a nit when it landed: The board builds its issue links from the remote's URL by its own pattern (`GITHUB_RE` in `scripts/board.py`, `_issue_base()`), so a repo reached through
    182-See .sdlc/work/542-github-remote-through-ssh-alias/notes.md in its commit.
    183-
    184-Theme: robustness
    185-Paths: scripts/board.py
    186-Cost: S
    187-Value: low
    188-Raised by: 542-github-remote-through-ssh-alias
    189-
    190-## [2026-12-23-24] [idea] A major release is the person's decision, never added up from changes
    191-
    192-Today a change's `impact: major` (anything renamed, removed or moved) makes the next release a
    193-major one, so retiring one skill made 2.2.0 a computed 3.0.0. A major version should mark a
    docs/PROCESS.md:127:`ship` one a person marks as being shipped. `spike` is a throwaway, set and left by hand, and
    scripts/pull_review.py:162:    """`commit`'s files in `work`'s `tree/`, as `_base_tree()` makes one, from a throwaway index
    scripts/sdlc.py:6367:    which a change can't edit. Made under the system temp dir from a throwaway index
    tests/test_git_reads.py:200:# reads and writes each classed by `_git_class()` (326), and the landing probe's throwaway-index
    tests/test_train.py:5763:    memo and writes only a throwaway index under the temp dir (`_base_tree()`)."""

### Call 4

Command:
    sed -n 44,80p scripts/trackers/github.py; sed -n 178,255p scripts/trackers/github.py; sed -n 365,380p scripts/trackers/github.py; sed -n 480,520p scripts/trackers/github.py; echo ------; sed -n 1,95p scripts/board.py; sed -n 165,200p scripts/board.py; sed -n 495,515p scripts/board.py; echo -----; sed -n 385,425p tests/test_pull_request.py; echo ----; sed -n 545,580p tests/test_board.py; sed -n 280,475p tests/test_pull_review.py
Exit: 0
Output:
        re.I,
    )
    # A workflow run's conclusions that make CI red: a clear failure, and a workflow that failed to
    # start. A cancelled, neutral or skipped run, or one awaiting approval, is not one. Core's copy is
    # `CI_FAILED`, pinned by `tests/test_base_ci.py`.
    CI_RED = ("failure", "timed_out", "startup_failure")
    CI_FIELDS = "databaseId,workflowName,status,conclusion,url,headSha"
    CI_LIMIT = 50
    # A remote ssh reaches, `ssh://[user@]host[:port]/path` or git's `[user@]host:path`: its host and
    # its path. A host never starts with a dash, so ssh can't read one as an option.
    SSH_URL_RE = re.compile(
        r"(?:ssh://(?:[^@/]*@)?(?P<host>\w[\w.-]*)(?::\d+)?/+"
        r"|(?:[^@/:]+@)?(?P<alias>\w[\w.-]*):(?!//)/*)(?P<path>.+)"
    )
    SSH_TIMEOUT = 5
    # The hosts an alias's `ssh -G` hostname may name to be GitHub's: its own, and its port-443 one.
    GITHUB_SSH_HOSTS = ("github.com", "ssh.github.com")

    ...
    </persisted-output>

### Call 5

Command:
    cat scripts/pr_reading.py | head -230; grep -n "def tracker\|def _tracker_module\|def ids_mode\|\.has_remote\|\.repo_known\|unavailable" scripts/*.py scripts/trackers/*.py; sed -n 1785,1805p docs/REFERENCE.md; grep -n "issue link\|links" docs/REFERENCE.md docs/CONTRIBUTING.md | head -30
Exit: 0
Output:
    nothing needs `gh`. Only Tier 1 and 2 changes reach one: Tier 0 has no folder and no issue.

    - **`github`**: it needs `gh` and a remote on github.com. A remote whose host is an SSH alias from
      your `~/.ssh/config` (`git@github-work:o/r.git`) counts when `ssh -G` gives its `hostname` as
      `github.com` or `ssh.github.com`, GitHub's port-443 host; that reads your configuration and
      connects to nothing. One issue per change,
      labelled `sdlc`, `tier: N`, `stage: <stage>`
      and, once ship settles it, `impact: <impact>`, and assigned to whoever opened it. The body is
      rendered from `templates/issue.md`: a table of the frontmatter, the intent's Problem and Outcome,
      then each artifact in its own collapsed section. It is rewritten after the approvals of
      `/sdlc:intent`, `/sdlc:spec` and `/sdlc:ship`, so it shows the change as it is, its title the
      intent's heading without the number; edit the artifacts, never the issue, which the next sync
      overwrites. A change listed in the intent's
      `depends_on:` line shows as blocking it. `/sdlc:close` renders it a last time, labels it
      `landed` and reads it back before it removes the folder. The issue stays open until the change is
    docs/REFERENCE.md:117:  checkout's, where it runs: a setup that links untracked data into the worktree names both.
    docs/REFERENCE.md:2120:splits the links by the reworked change, `by_approval` over each approval class's closed changes
    docs/REFERENCE.md:2593:or more declared rework links (C `reworks` B, which `reworks` A), oldest first; blame's questions
    docs/REFERENCE.md:2678:rework links per closed change, the escape rate, the person's median response by tier, questions
    docs/CONTRIBUTING.md:372:agent wrote it: no `Co-Authored-By` naming Claude, no session links (`AGENTS.md` has the rule).

### Call 6

Command:
    sed -n 170,255p scripts/trackers/github.py; sed -n 365,380p scripts/trackers/github.py; sed -n 480,520p scripts/trackers/github.py; echo; echo -----; sed -n 385,425p tests/test_pull_request.py
Exit: 0
Output:
                assert _closers(out) == [], out
                assert out.replace("`", "") == text.replace("`", "") and defused(out) == out


    @pytest.mark.portable
    @pytest.mark.parametrize(
        "text",
        [
            "see #12", "the fix for drafts", "## Fix\n\nA fixed width.\n", "prefixes #12",
            "closing #12", "fixture/repo#12", "fix #12abc", "fixes `#12`", "close it, as #12 says",
            "Fixed: 12 of them", "https://github.com/o/fix/issues/12", "",
        ],
    )  # fmt: skip
    def test_prose_with_no_pair_is_sent_as_it_is(text) -> None:
        """532 R4: byte for byte, where no keyword stands right before a reference."""
        assert sdlc._tracker_module("github").Tracker.defused(text) == text


    def test_the_plugin_never_names_a_merge_or_a_review() -> None:
        """R5, R6: no script calls `gh pr merge` or `gh pr review`, and none but the GitHub tracker

### Call 7

Command:
    sed -n 1,95p scripts/board.py; sed -n 165,235p scripts/board.py; sed -n 495,515p scripts/board.py; grep -n "tracker\|pull_readings" scripts/board.py
Exit: 0
Output:
    def _issue_base(home: Path, cfg: dict) -> str | None:
        """`https://github.com/<owner>/<repo>/issues/` when changes take their GitHub issue's number,
        read from the remote's URL: nothing records an issue's link, and no call is made for one."""
        try:
            if sdlc.ids_mode(home, cfg) != "github":
                return None
        except Exception:
            return None
        url = sdlc._git(home, "remote", "get-url", cfg["release"]["remote"] or "origin") or ""
        m = GITHUB_RE.search(url)
        return f"https://github.com/{m.group(1)}/{m.group(2)}/issues/" if m else None


    def _entry(
    46:A proposed change's card says what GitHub says of its pull request now (`pull_readings()`, 536):
    48:background thread refreshes at most once in `pr_reading.PR_EVERY`, through the tracker, so no poll
    183:    pulls = pull_readings(home, cfg, [f.name for f in folders if sdlc._stage(f) == "shipped"])
    211:def pull_readings(home: Path, cfg: dict, names: list[str]) -> dict[str, dict | None]:
    232:    """Read what is due again and keep it in memory: `pull_readings()`'s one thread."""
    529:    GitHub says of its pull request, `pull_readings()`'s."""

### Call 8

Command:
    sed -n 540,580p tests/test_board.py; sed -n 1,75p tests/test_board.py; sed -n 280,475p tests/test_pull_review.py; sed -n 9005,9045p scripts/sdlc.py;  sed -n 9282,9310p scripts/sdlc.py
Exit: 0
Output:
    def _read_text(path: Path) -> str | None:
        try:
            return path.read_text(encoding="utf-8").strip()
        except OSError:
            return None


    # ---------------------------------------------------------------- release
    #
    # The release loop runs after a batch of closed changes, from the main checkout. History is the
    # source: every `Close NNN-slug` commit since the current version's tag names a change, and the
    # commit before it, the change's own, holds the intent.md whose `impact:` ship settled. `release`
    # bumps the version files, commits and tags, undoable until pushed; `publish` pushes and runs the
    # host's command. Close and release push too when `git.push` names them, behind their questions.

    # One `version` line per version file: JSON's `"version": "1.2.0",`, TOML's `version = "1.2.0"`
    # or Python's `__version__ = "1.2.0"`. Not `target-version = ...` or `my__version__ = ...`: the
    # key must open the line.
    VERSION_RE = re.compile(
        r'^([ \t]*(?:"?version"?|__version__)[ \t]*[:=][ \t]*")([^"\n]+)(".*)$', re.M

### Call 9

Command:
    sed -n 335,392p tests/test_pull_request.py; grep -n "numbers\b" scripts/trackers/command.py; grep -n "Writing a tracker" docs/CONTRIBUTING.md; awk '/^## .*Writing a tracker|^### Writing a tracker/{f=1} f{print} /^## /&&f&&c++>1{exit}' docs/CONTRIBUTING.md | head -150; grep -n -i "backtick\|closing keyword\|closes nothing" docs/*.md README.md | cut -c1-200; grep -n "setInterval\|setTimeout" scripts/board.html | head; grep -n "GITHUB_RE\|issue link\|issues/" docs/*.md scripts/board.html| head
    c=$(git log --format=%h --grep='^Close 532' -1); git show $c^ --stat | grep work; for f in spec notes checks findings; do git show $c^:.sdlc/work/532-pr-landing-hardening/$f.md 2>/dev/null | grep -n -i "throwaway\|scratch repo\|by hand\|real GitHub"; done
Exit: 0
Output:
     .../work/532-pr-landing-hardening/build/round-1.md |   68 +
     .sdlc/work/532-pr-landing-hardening/checks.md      |   47 +
     .sdlc/work/532-pr-landing-hardening/decision.md    |   26 +
     .sdlc/work/532-pr-landing-hardening/decisions.md   |    8 +
     .sdlc/work/532-pr-landing-hardening/entries.md     |   35 +
     .sdlc/work/532-pr-landing-hardening/findings.md    |   75 +
     .sdlc/work/532-pr-landing-hardening/intent.md      |  115 +
     .sdlc/work/532-pr-landing-hardening/notes.md       |    6 +
     .sdlc/work/532-pr-landing-hardening/plan.md        |   82 +
     .../work/532-pr-landing-hardening/runs/costs.jsonl |   13 +
     .../work/532-pr-landing-hardening/runs/mend-causes |    3 +
     .sdlc/work/532-pr-landing-hardening/runs/mended    |    3 +
     .sdlc/work/532-pr-landing-hardening/runs/owed.md   |    5 +
     .sdlc/work/532-pr-landing-hardening/runs/step.md   |    6 +
     .sdlc/work/532-pr-landing-hardening/runs/unrun     |    0
     .sdlc/work/532-pr-landing-hardening/spec.md        |  293 +++
    288:- **GitHub's own reading of a quoted reference.** In a throwaway repo, open a pull request whose body
    6:  it beside the quoted reference in the throwaway repo the spec's Verification names.
    25:scripts/trackers/github.py:57: the characters allowed between keyword and reference leave out list markers, so "Fixes:\n- #12" and "Fixes:\n1. #12" are sent unquoted, as are `fixes&nbsp;#12` and `fixes [the bug](https://github.com/o/r/is
    47:scripts/closing.py:3047: `_landed_drop()` lists commits from `drop..branch`, so it doesn't list the drop commit itself, which the printed `reset --keep <drop>^` also discards. If someone committed the drop by hand together with other fil

### Call 10

Command:
    grep -n "^def repo\|^def _cards" -A28 tests/test_board.py | head -80; grep -n "config.toml" tests/test_board.py | head; grep -n "_PULLS\b\|_PULLS_LOCK" scripts/board.py; grep -rn "open_proposals" docs AGENTS.md tests/*.py | cut -c1-160 | head -20; cat templates/plan.md; sed -n 1,20p .sdlc/work/<542>*/plan.md 2>/dev/null
Exit: 1
Output:
    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
    built tested before anything depends on its new shape.>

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
    (eval):1: no matches found: .sdlc/work/<542>*/plan.md

### Call 11

Command:
    sed -n 396,410p docs/REFERENCE.md; git show $(git log --format=%h --grep='^Close 532' -1)^:.sdlc/work/532-pr-landing-hardening/spec.md | sed -n 280,293p; sed -n 155,166p scripts/board.py; grep -n "POLL_MS =" scripts/board.html; ls .sdlc/work/547-closing-list-markers-and-board-alias; cat templates/notes.md 2>/dev/null; grep -n "def _tracker\b\|def fake\|tracker(" tests/test_board.py tests/conftest.py | head
Exit: 0
Output:
    _HISTORY: dict[tuple[str, str], tuple[str, dict]] = {}
    _HISTORY_LOCK = threading.Lock()

    # What GitHub said of each proposed change, and its listing (536), by main checkout, as
    # `pr_reading.newest()` gives it: this process's own, never written. And the main checkouts whose
    # reading is under way.
    _PULLS: dict[str, dict] = {}
    _PULLS_READING: set[str] = set()
    _PULLS_LOCK = threading.Lock()


    544:const POLL_MS = 2000;
    intent.md
    runs
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

### Call 12

Command:
    cat > .sdlc/work/547-closing-list-markers-and-board-alias/plan.md <<'E'
    ---
    id: 547
    slug: closing-list-markers-and-board-alias
    kind: plan
    created: 2026-12-24
    updated: 2026-12-24
    ---

    # 547 — Closing keywords before a list marker, and the board's issue links through an SSH alias · plan

    > The change is Tier 1, so the intent's Approach is its spec; this is the work order, written after
    > reading the code.

    ## Files to change

    - `scripts/trackers/github.py`: `CLOSING_PAIR_RE` takes three more things between keyword and
      reference; `defused()` runs to a fixed point, since `fixes [#12](<issue URL>)` holds two
      references. New `issues_url(url)`, reusing `_alias_path()`; the pattern of a github.com URL moves
      out of `_remote_of()` so both read it.
    - `scripts/board.py`: `_issue_base()` asks the tracker, `GITHUB_RE` goes, and the answer is kept in
      memory by URL, since the page polls every 2 seconds and `ssh -G` can take up to `SSH_TIMEOUT`.
    - `tests/test_pull_request.py`, `tests/test_board.py`.
    - `docs/CONTRIBUTING.md` (*Writing a tracker*: `issues_url`), `docs/REFERENCE.md` (*Trackers*: the
      alias counts for the board's links too).

    ## Work order

    1. The shapes: tests, then the pattern and `defused()`.
    2. The board's links: tests, then `issues_url()` and `_issue_base()`, then the docs.

    ## Tests

    - Outcome 1: `test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused`, a case per shape, and
      new cases in `test_prose_with_no_pair_is_sent_as_it_is` for what stays as it was.
    - Outcome 2: `test_the_issue_link_reads_the_remote_as_the_tracker_does` with a fake `ssh`, and the
      existing issue-link test for a plain remote.
    - Outcome 3: `ssh -G` alone is run, once per remote (the same test reads the fake's log); the
      board's existing no-write tests stand.

    ## Rollback

    `git revert` covers it: no data is written and nothing is published.
    E
    python3 - <<'E'
    p='tests/test_pull_request.py'; s=open(p).read()
    a='''@pytest.mark.portable
    @pytest.mark.parametrize(
        "text",
        [
            "see #12",'''
    assert s.count(a)==1
    s=s.replace(a,'''ISSUE = "https://github.com/o/r/issues/12"


    @pytest.mark.portable
    @pytest.mark.parametrize(
        "text, sent",
        [
            ("Fixes:\\n- #12", "Fixes:\\n- `#12`"),
            ("Fixes:\\n+ #12", "Fixes:\\n+ `#12`"),
            ("Fixes:\\n* #12", "Fixes:\\n* `#12`"),
            ("Fixes:\\n1. #12", "Fixes:\\n1. `#12`"),
            ("Fixes:\\n1) #12", "Fixes:\\n1) `#12`"),
            ("Fixes:\\r\\n\\r\\n  - #12", "Fixes:\\r\\n\\r\\n  - `#12`"),
            ("> Fixes:\\n> - #12", "> Fixes:\\n> - `#12`"),
            ("Fixes:\\n- 1. #12", "Fixes:\\n- 1. `#12`"),
            ("fixes&nbsp;#12", "fixes&nbsp;`#12`"),
            ("fixes&#160;&#xA0;#12", "fixes&#160;&#xA0;`#12`"),
            (f"fixes [the bug]({ISSUE})", f"fixes [the bug](`{ISSUE}`)"),
            (f"fixes [the [old] bug](<{ISSUE}>)", f"fixes [the [old] bug](<`{ISSUE}`>)"),
            (f"fixes [#12]({ISSUE})", f"fixes [`#12`](`{ISSUE}`)"),
        ],
    )
    def test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused(text, sent) -> None:
        """547: a list marker at a line start, an HTML entity and a link's text stand between a keyword
        and its reference as white space does, and a second pass still adds nothing."""
        defused = sdlc._tracker_module("github").Tracker.defused
        assert defused(text) == sent
        assert defused(sent) == sent


    '''+a)
    b='''"Fixed: 12 of them", "https://github.com/o/fix/issues/12", "",
    '''
    assert b in s
    s=s.replace(b,'''"Fixed: 12 of them", "https://github.com/o/fix/issues/12", "",
            "the fix - #12", "a fix 1. #12", "Fix:\\n1.5 #12", "Fix:\\n- see #12", "fix & #12",
            "fixes [the bug](#12)", "fixes [the bug](https://example.com) in #12",
    ''')
    open(p,'w').write(s)

    p='tests/test_board.py'; s=open(p).read()
    a='''    cfg = sdlc.load_config(repo)[0]
        assert board._issue_base(repo, cfg) is None, "local numbering has no issue to link"
        monkeypatch.setattr(sdlc, "ids_mode", lambda home, cfg: "github")
    '''
    assert a in s
    s=s.replace(a,'''    cfg = sdlc.load_config(repo)[0]
        assert board._issue_base(repo, cfg) is None, "local numbering has no issue to link"
        _write(repo / ".sdlc" / "config.toml", '[archive]\\ntarget = "github"\\n')
        cfg = sdlc.load_config(repo)[0]
    ''').replace('''    repo, monkeypatch
    ) -> None:
        _git(repo, "remote", "add", "origin", "git@github.com:someone/drafts.git")''','''    repo,
    ) -> None:
        _git(repo, "remote", "add", "origin", "git@github.com:someone/drafts.git")''')
    c='''

    # ---------------------------------------------------------------- the server
    '''
    assert s.count(c)==1
    s=s.replace(c,'''

    # `ssh -G <host>` for a config with two aliases; each call is a line of its log.
    FAKE_SSH = """\\
    #!/bin/sh
    echo "$*" >> "$FAKE_SSH_LOG"
    case "$2" in
      gh-work) name=github.com ;;
      gitlab-work) name=gitlab.com ;;
      *) name=$2 ;;
    esac
    printf 'host %s\\\\nhostname %s\\\\n' "$2" "$name"
    """


    @pytest.mark.parametrize(
        "url, linked, asked",
        [
            ("git@gh-work:o/r.git", True, ["-G gh-work"]),
            ("ssh://git@gh-work:22/o/r", True, ["-G gh-work"]),
            ("git@github.com:o/r.git", True, []),
            ("ssh://git@github.com:22/o/r", True, []),
            ("https://github.com/o/r", True, []),
            ("git@gitlab-work:o/r.git", False, ["-G gitlab-work"]),
            ("https://notgithub.com/o/r.git", False, []),
            ("git@gh-work:x/o/r.git", False, ["-G gh-work"]),
        ],
    )
    def test_the_issue_link_reads_the_remote_as_the_tracker_does(
        repo, tmp_path, monkeypatch, url, linked, asked
    ) -> None:
        """547: an SSH alias of github.com's links as github.com does, and another host has no link.
        `ssh` is asked for its configuration alone, once however often the page polls."""
        log, fake = tmp_path / "ssh.log", tmp_path / "bin" / "ssh"
        _write(fake, FAKE_SSH)
        fake.chmod(0o755)
        monkeypatch.setenv("FAKE_SSH_LOG", str(log))
        monkeypatch.setenv("PATH", f"{fake.parent}{os.pathsep}{os.environ['PATH']}")
        monkeypatch.setattr(board, "_ISSUES", {}, raising=False)
        _git(repo, "remote", "add", "origin", url)
        _write(repo / ".sdlc" / "config.toml", '[archive]\\ntarget = "github"\\n')
        for _ in range(2):
            issue = _cards(repo)["002-draft-history"]["issue"]
            assert issue == ("https://github.com/o/r/issues/2" if linked else None)
        assert (log.read_text(encoding="utf-8").splitlines() if log.exists() else []) == asked
    '''+c)
    open(p,'w').write(s)
    E
    grep -n "^def _write" -A6 tests/test_board.py
    uv run --group dev pytest -q tests/test_pull_request.py tests/test_board.py -k "marker_an_entity or no_pair or issue_link" 2>&1 | grep -v "^  " | tail -40
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[Fixes:\n- #12-Fixes:\n- `#12`]
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[Fixes:\n+ #12-Fixes:\n+ `#12`]
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[Fixes:\n1. #12-Fixes:\n1. `#12`]
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[Fixes:\n1) #12-Fixes:\n1) `#12`]
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[Fixes:\r\n\r\n  - #12-Fixes:\r\n\r\n  - `#12`]
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[> Fixes:\n> - #12-> Fixes:\n> - `#12`]
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[Fixes:\n- 1. #12-Fixes:\n- 1. `#12`]
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[fixes&nbsp;#12-fixes&nbsp;`#12`]
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[fixes&#160;&#xA0;#12-fixes&#160;&#xA0;`#12`]
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[fixes [the bug](https://github.com/o/r/issues/12)-fixes [the bug](`https://github.com/o/r/issues/12`)]
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[fixes [the [old] bug](<https://github.com/o/r/issues/12>)-fixes [the [old] bug](<`https://github.com/o/r/issues/12`>)]
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[fixes [#12](https://github.com/o/r/issues/12)-fixes [`#12`](`https://github.com/o/r/issues/12`)]
    FAILED tests/test_board.py::test_the_issue_link_reads_the_remote_as_the_tracker_does[git@gh-work:o/r.git-True-asked0]
    FAILED tests/test_board.py::test_the_issue_link_reads_the_remote_as_the_tracker_does[ssh://git@gh-work:22/o/r-True-asked1]
    FAILED tests/test_board.py::test_the_issue_link_reads_the_remote_as_the_tracker_does[ssh://git@github.com:22/o/r-True-asked3]
    FAILED tests/test_board.py::test_the_issue_link_reads_the_remote_as_the_tracker_does[git@gitlab-work:o/r.git-False-asked5]
    FAILED tests/test_board.py::test_the_issue_link_reads_the_remote_as_the_tracker_does[https://notgithub.com/o/r.git-False-asked6]
    FAILED tests/test_board.py::test_the_issue_link_reads_the_remote_as_the_tracker_does[git@gh-work:x/o/r.git-False-asked7]
    18 failed, 23 passed, 1023 deselected in 5.91s

### Call 13

Command:
    python3 - <<'E'
    def sub(p, pairs):
        s=open(p).read()
        for a,b in pairs:
            assert s.count(a)==1,(p,a,s.count(a)); s=s.replace(a,b)
        open(p,'w').write(s)
    sub('scripts/trackers/github.py',[
    ('''# it, and the reference right behind (532). Between them it takes white space, a colon, markdown's
    # marks and an HTML tag, and it errs towards a match: that costs a pair of backticks, where a miss
    # closes somebody's issue.
    ''','''# it, and the reference right behind (532). Between them it takes white space, a colon, markdown's
    # marks, an HTML tag or entity, a list's markers at a line start, and a link's text before a URL
    # (547), and it errs towards a match: that costs a pair of backticks, where a miss closes somebody's
    # issue.
    LIST_MARKERS = r"[\\r\\n](?:[ \\t>*]*(?:[-+]|[0-9]{1,9}[.)])(?=\\s))+"
    ENTITY = r"&(?:[a-z][a-z0-9]*|#[0-9]+|#x[0-9a-f]+);"
    LINK_TEXT = r"\\[(?:[^\\[\\]]|\\[[^\\[\\]]*\\])*\\]\\((?=\\s*<?https?://)"
    '''),
    ('''    rf"(?:\\\\?[\\s:*_~\\[(<>]|<[/!a-z][^<>]*>)+)({REFERENCE})",
    ''','''    rf"(?:\\\\?[\\s:*_~\\[(<>]|<[/!a-z][^<>]*>|{LIST_MARKERS}|{ENTITY}|{LINK_TEXT})+)({REFERENCE})",
    '''),
    ('''SSH_TIMEOUT = 5
    ''','''SSH_TIMEOUT = 5
    # A repo's path in a remote, `owner/name`, and a remote whose URL says github.com itself.
    REPO_PATH = r"(?P<repo>[^/\\s]+/[^/\\s]+?)(?:\\.git)?/?"
    GITHUB_URL_RE = re.compile(rf"(?<![\\w-])github\\.com(?::\\d+)?[:/]+{REPO_PATH}\\Z", re.I)
    '''),
    ('''        A second pass changes nothing. Pure, so it is tested on every platform."""
            return CLOSING_PAIR_RE.sub(lambda m: f"{m[1]}`{m[2]}`" if m[1] else m[0], text)
    ''','''        A second pass changes nothing: this makes passes until one does, since a link can hold a
            reference in its text and another as its URL. Pure, so it is tested on every platform."""
            while True:
                out = CLOSING_PAIR_RE.sub(lambda m: f"{m[1]}`{m[2]}`" if m[1] else m[0], text)
                if out == text:
                    return out
                text = out
    '''),
    ('''        path = rf"{re.escape(repo)}(?:\\.git)?/?"
            at = re.compile(rf"(?<![\\w-])github\\.com(?::\\d+)?[:/]+{path}\\Z", re.I)
            fetched = [(name, url) for name, url, way in self._remotes() if way == "fetch"]
            for name, url in fetched:
                if at.search(url):
                    return name
            for name, url in fetched:
                if re.fullmatch(path, self._alias_path(url) or "", re.I):
                    return name
            return None
    ''','''        fetched = [(name, url) for name, url, way in self._remotes() if way == "fetch"]
            for read in (self._named_repo, self._alias_repo):
                for name, url in fetched:
                    if (read(url) or "").lower() == repo.lower():
                        return name
            return None

        def _named_repo(self, url: str) -> str | None:
            """The `owner/name` of a remote whose URL says github.com, else None."""
            m = GITHUB_URL_RE.search(url)
            return m["repo"] if m else None

        def _alias_repo(self, url: str) -> str | None:
            """The `owner/name` of a remote whose host is an SSH alias of GitHub's, else None."""
            m = re.fullmatch(REPO_PATH, self._alias_path(url) or "")
            return m["repo"] if m else None

        def issues_url(self, url: str) -> str | None:
            """What the number of an issue of the repo a remote's `url` names goes after to link it, or
            None where that isn't a repo on GitHub, by its URL or by the SSH alias in it. Reads no
            network."""
            repo = self._named_repo(url) or self._alias_repo(url)
            return f"https://github.com/{repo}/issues/" if repo else None
    '''),
    ])
    sub('scripts/board.py',[
    ('''GITHUB_RE = re.compile(r"github\\.com[:/]([^/\\s]+)/([^/\\s]+?)(?:\\.git)?/?$")
    ''',''),
    ('''_PULLS_LOCK = threading.Lock()
    ''','''_PULLS_LOCK = threading.Lock()

    # The issue links' base by the remote's URL, None for one with none (`_issue_base()`), kept because
    # the page polls every two seconds and an SSH alias is read by running `ssh`.
    _ISSUES: dict[str, str | None] = {}
    '''),
    ('''    """`https://github.com/<owner>/<repo>/issues/` when changes take their GitHub issue's number,
        read from the remote's URL: nothing records an issue's link, and no call is made for one."""
    ''','''    """`https://github.com/<owner>/<repo>/issues/` when changes take their GitHub issue's number,
        read from the remote's URL by the tracker, which knows an SSH alias of GitHub's (547): nothing
        records an issue's link, and no call to the network is made for one. A URL is asked about once,
        so a changed `~/.ssh/config` shows once the board restarts."""
    '''),
    ('''    m = GITHUB_RE.search(url)
        return f"https://github.com/{m.group(1)}/{m.group(2)}/issues/" if m else None
    ''','''    if url not in _ISSUES:
            found = sdlc.tracker(home, cfg)
            _ISSUES[url] = found.issues_url(url) if hasattr(found, "issues_url") else None
        return _ISSUES[url]
    '''),
    ])
    sub('docs/CONTRIBUTING.md',[
    ('''  reads no CI, and nothing new is shown.

    ''','''  reads no CI, and nothing new is shown;
    - `issues_url(url)`, optional: what an issue's number goes after to link it, for the repo a git
      remote's `url` names, or None when that isn't on the tracker's host. Reads no network. The board
      calls it, once per URL, where the tracker numbers changes; without it no card links its issue.

    '''),
    ])
    sub('docs/REFERENCE.md',[
    ('''  `github.com` or `ssh.github.com`, GitHub's port-443 host; that reads your configuration and
      connects to nothing. One issue per change,
    ''','''  `github.com` or `ssh.github.com`, GitHub's port-443 host; that reads your configuration and
      connects to nothing. The board links each change's issue by the same rule. One issue per change,
    '''),
    ])
    E
    grep -n "\bre\.\|^import re" scripts/board.py | head -4
    uv run --group dev ruff check . ; uv run --group dev ruff format --check .
    uv run --group dev pytest -q tests/test_pull_request.py tests/test_board.py -k "defus or defused or no_pair or issue_link" 2>&1 | tail -15
Exit: 0
Output:
    78:import re
    152:RUN_ID_RE = re.compile(r"^\d{8}T\d{6}Z$")
    756:        count = sum(1 for line in outcome.splitlines() if re.match(r"^[-*+]\s+", line))
    899:        item = re.match(r"^(?:[-*+]|\d+[.)])\s+", line)
    All checks passed!
    459 files already formatted
    ........................................................................ [ 48%]
    ........................................................................ [ 96%]
    .....                                                                    [100%]
    149 passed, 915 deselected in 49.18s
    [This command modified 2 files you've previously read: scripts/board.py, scripts/trackers/github.py. Call Read before editing.]

### Call 14

Command:
    cat > /tmp/perf547.py <<'E'
    import importlib.util,time
    s=importlib.util.spec_from_file_location("g","scripts/trackers/github.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    d=m.Tracker.defused
    n=20000
    for t in ["fix"+"\n"*n,"fix\n"+"- "*n,"fix\n"+"*"*n,"fix\n"+"* "*n,"fix"+" "*n,"fix "+"["*n,"fix [a"*n,"fix ["+"[a]"*n,"fix"+"&a;"*n,"fix\n"+"\n> "*n, "fix "+"[a]("*n,"fix"+"[a](https://"*n]:
        a=time.time();d(t);print(repr(t[:14]),round(time.time()-a,3))
    E
    python3 /tmp/perf547.py; git show HEAD:scripts/trackers/github.py > /tmp/old547.py; sed 's#scripts/trackers/github.py#/tmp/old547.py#' /tmp/perf547.py | python3 -
Exit: 0
Output:
    'fix           ' 0.004
    'fix [[[[[[[[[[' 0.005
    'fix [afix [afi' 0.005
    'fix [[a][a][a]' 0.004
    'fix&a;&a;&a;&a' 0.007
    'fix\n\n> \n> \n> \n' 0.017
    'fix [a]([a]([a' 0.004
    'fix[a](https:/' 0.012
    'fix\n\n\n\n\n\n\n\n\n\n\n' 0.004
    'fix\n- - - - - ' 0.002
    'fix\n**********' 0.004
    'fix\n* * * * * ' 0.01
    'fix           ' 0.004
    'fix [[[[[[[[[[' 0.004
    'fix [afix [afi' 0.005
    'fix [[a][a][a]' 0.003
    'fix&a;&a;&a;&a' 0.003
    'fix\n\n> \n> \n> \n' 0.014
    'fix [a]([a]([a' 0.004
    'fix[a](https:/' 0.013

### Call 15

Command:
    uv run --group dev pytest -q tests/test_pull_request.py tests/test_board.py -k "marker_an_entity or issue_link" 2>&1 | grep -E "^E  +(Asser|assert)|^FAILED|passed|failed"
Exit: 0
Output:
    E           AssertionError: assert None == 'https://github.com/o/r/issues/2'
    E       AssertionError: assert [] == ['-G gitlab-work']
    E       AssertionError: assert [] == ['-G gh-work']
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[Fixes:\n- #12-Fixes:\n- `#12`]
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[Fixes:\n+ #12-Fixes:\n+ `#12`]
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[Fixes:\n1. #12-Fixes:\n1. `#12`]
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[Fixes:\n1) #12-Fixes:\n1) `#12`]
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[Fixes:\r\n\r\n  - #12-Fixes:\r\n\r\n  - `#12`]
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[> Fixes:\n> - #12-> Fixes:\n> - `#12`]
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[Fixes:\n- 1. #12-Fixes:\n- 1. `#12`]
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[fixes&nbsp;#12-fixes&nbsp;`#12`]
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[fixes&#160;&#xA0;#12-fixes&#160;&#xA0;`#12`]
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[fixes [the bug](https://github.com/o/r/issues/12)-fixes [the bug](`https://github.com/o/r/issues/12`)]
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[fixes [the [old] bug](<https://github.com/o/r/issues/12>)-fixes [the [old] bug](<`https://github.com/o/r/issues/12`>)]
    FAILED tests/test_pull_request.py::test_a_pair_apart_by_a_marker_an_entity_or_a_link_is_defused[fixes [#12](https://github.com/o/r/issues/12)-fixes [`#12`](`https://github.com/o/r/issues/12`)]
    FAILED tests/test_board.py::test_the_issue_link_reads_the_remote_as_the_tracker_does[git@gh-work:o/r.git-True-asked0]
    FAILED tests/test_board.py::test_the_issue_link_reads_the_remote_as_the_tracker_does[ssh://git@gh-work:22/o/r-True-asked1]
    FAILED tests/test_board.py::test_the_issue_link_reads_the_remote_as_the_tracker_does[git@gitlab-work:o/r.git-False-asked5]
    FAILED tests/test_board.py::test_the_issue_link_reads_the_remote_as_the_tracker_does[git@gh-work:x/o/r.git-False-asked7]
    16 failed, 6 passed, 1042 deselected in 3.91s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_board.py -k "issue_link" 2>&1 | grep -E "^E  +(Asser|assert)|^FAILED|passed|failed"
Exit: 0
Output:
    E       AssertionError: assert ['-G gh-work', '-G gh-work'] == ['-G gh-work']
    E       AssertionError: assert ['-G gh-work', '-G gh-work'] == ['-G gh-work']
    E       AssertionError: assert ['-G gitlab-w... gitlab-work'] == ['-G gitlab-work']
    E       AssertionError: assert ['-G gh-work', '-G gh-work'] == ['-G gh-work']
    FAILED tests/test_board.py::test_the_issue_link_reads_the_remote_as_the_tracker_does[git@gh-work:o/r.git-True-asked0]
    FAILED tests/test_board.py::test_the_issue_link_reads_the_remote_as_the_tracker_does[ssh://git@gh-work:22/o/r-True-asked1]
    FAILED tests/test_board.py::test_the_issue_link_reads_the_remote_as_the_tracker_does[git@gitlab-work:o/r.git-False-asked5]
    FAILED tests/test_board.py::test_the_issue_link_reads_the_remote_as_the_tracker_does[git@gh-work:x/o/r.git-False-asked7]
    4 failed, 5 passed, 719 deselected in 4.28s

### Call 17

Command:
    cat > .sdlc/work/547-closing-list-markers-and-board-alias/notes.md <<'E'
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

    - The board's old pattern matched any host whose name ends in `github.com`, so
      `https://notgithub.com/o/r` linked to GitHub's `o/r`. Read by the tracker's rule, it links nothing.
    - The throwaway-repo check 2026-12-23-3 names is in the Verification of 532's spec, in history: a
      pull request whose body quotes a reference is merged, and the issue should stay open.
    - [ ] A task list's box between the marker and the reference (`Fixes:\n- [ ] #12`) is still sent
      unquoted: the intent names list markers alone. Not tried on GitHub either.
    E
    git diff scripts docs; git status --short; rm /tmp/perf547.py /tmp/old547.py
Exit: 0
Output:
    +        m = re.fullmatch(REPO_PATH, self._alias_path(url) or "")
    +        return m["repo"] if m else None
    +
    +    def issues_url(self, url: str) -> str | None:
    +        """What the number of an issue of the repo a remote's `url` names goes after to link it, or
    +        None where that isn't a repo on GitHub, by its URL or by the SSH alias in it. Reads no
    +        network."""
    +        repo = self._named_repo(url) or self._alias_repo(url)
    +        return f"https://github.com/{repo}/issues/" if repo else None
    +
         def _fetch(self, remote: str, *specs: str) -> str | None:
             """Fetch `specs` alone: None, or what git said. No tracking ref, tag, `FETCH_HEAD` or
             remote `HEAD` moves, nothing is pruned, and no hook runs, whatever the person's config
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M scripts/board.py
     M scripts/trackers/github.py
     M tests/test_board.py
     M tests/test_pull_request.py
    ?? .sdlc/work/547-closing-list-markers-and-board-alias/

### Call 18

Command:
    uv run --group dev pytest -q tests/test_pull_request.py tests/test_board.py -k "marker_an_entity or survives_defusing or no_pair or issue_link"
Exit: 0
Output:
    ........................................................................ [ 48%]
    ........................................................................ [ 96%]
    .....                                                                    [100%]
    149 passed, 915 deselected in 4.13s

### Call 19

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" --dist worksteal tests/test_pull_review.py tests/test_board.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py
Exit: 0
Output:
    ........................................................................ [ 10%]
    ........................................................................ [ 15%]
    .........................sss.........ss................................. [ 20%]
    ss...s.sssssssss..s.........................s........................... [ 25%]
    ...............s...s.s.....sss..s.......sssssssss..s..ss.........ss..... [ 30%]
    s.........ss..............ss......sssssssss..s................sssss.ss.. [ 35%]
    s......sss..s.....sss..s....sss..s...sss..s..sss..s..ss..s..s........... [ 40%]
    ........................................................................ [ 45%]
    ........................................................................ [ 50%]
    ........................................................................ [ 56%]
    ........................................................................ [ 61%]
    ........................................................................ [ 66%]
    ........................................................................ [ 71%]
    ........................................................................ [ 76%]
    ........................................................................ [ 81%]
    ........................................................................ [ 86%]
    ........................................................................ [ 91%]
    ........................................................................ [ 96%]
    .............................................                            [100%]
    1326 passed, 87 skipped in 283.34s (0:04:43)

### Call 20

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 75
Output:
    547-closing-list-markers-and-board-alias: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 21

Command:
    ! git grep -n "GITHUB_RE" -- scripts tests docs AGENTS.md README.md plugins
Exit: 0
Output:
    (Bash completed with no output)

### Call 22

Command:
    git status --short; git log --oneline -1
Exit: 75
Output:
    547-closing-list-markers-and-board-alias: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 23

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 75
Output:
    547-closing-list-markers-and-board-alias: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 24

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 75
Output:
    547-closing-list-markers-and-board-alias: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 25

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 75
Output:
    547-closing-list-markers-and-board-alias: the machine's slots stayed short for 302.6s, so the command didn't run

## Run 2

Session: 74834959-754e-472a-8ff2-5bbdc2699ae4
Task: fix

### Call 1

Command:
    cat .sdlc/work/547-closing-list-markers-and-board-alias/build/round-1.gate.md | cut -c1-600 | tail -150
Exit: 0
Output:
        [gw3] darwin -- Python 3.14.11 <path-to-clone>/.claude/worktrees/547-closing-list-markers-and-board-alias/.venv/bin/python

            def test_every_module_cache_is_reset_or_named() -> None:
                """349 R5: every module-level cache a fresh process starts empty is emptied before each
                in-process call (`RESET`), or named with its reason (`EXEMPT`); and each reset one is
                emptied."""
                reset = {name for _, name in in_process.RESET}
                named = reset | set(in_process.EXEMPT)
                unnamed = [(f, n) for f, n in _module_empties() if n not in named]
        >       assert unnamed == [], "reset it in in_process.RESET, or name why not in EXEMPT"
        E       AssertionError: reset it in in_process.RESET, or name why not in EXEMPT
        E       assert [('board.py', '_ISSUES')] == []
        E
        E         Left contains one more item: ('board.py', '_ISSUES')
        E         Use -v to get more diff

        tests/test_land.py:236: AssertionError
        =========================== short test summary info ============================
        FAILED tests/test_land.py::test_every_module_cache_is_reset_or_named - Assert...
        1 failed, 8067 passed, 108 skipped in 480.10s (0:08:00)

### Call 2

Command:
    grep -rln "^EXEMPT" tests; f=$(grep -rl "^EXEMPT" tests | grep in_process | head -1); grep -n "^RESET" -B12 -A60 $f; sed -n 195,260p tests/test_land.py
Exit: 0
Output:
        seeded = [(sdlc, "_COMMON_DIRS"), (factory, "_COMMON_DIRS"), (factory, "_MAIN_CHECKOUTS")]
        for module, name in seeded:
            getattr(module, name)[Path("/nowhere")] = Path("/elsewhere")
        # 388 R6: the base branch's `factory.toml`, kept by commit.
        factory._BASE_FILES[(Path("/nowhere"), "0" * 40, "f")] = "mode = 'auto'"
        seeded.append((factory, "_BASE_FILES"))
        in_process.sdlc_stand_in(factory, sdlc)(["config"], ROOT)
        assert sdlc._TRUNKS.get(Path("/nowhere")) is None and ("x",) not in sdlc.retro._READERS
        kept = [
            name
            for module, name in seeded
            if any(
                Path("/nowhere") in (k if isinstance(k, tuple) else (k,)) for k in getattr(module, name)
            )
        ]
        assert kept == [], f"an in-process call kept {kept}"


    def test_an_in_process_step_answers_in_the_loops_shapes(tmp_path, monkeypatch) -> None:
        """349 R3: `_run_one` answers `(exit, JSON, stderr or stdout)`; `_run_group` one

### Call 3

Command:
    python3 - <<'E'
    p='tests/in_process.py'; s=open(p).read()
    a='    ("board", "_PULLS_READING"),\n'
    assert s.count(a)==1
    open(p,'w').write(s.replace(a,a+'    ("board", "_ISSUES"),\n'))
    p='.sdlc/work/547-closing-list-markers-and-board-alias/plan.md'; s=open(p).read()
    a="- `tests/test_pull_request.py`, `tests/test_board.py`.\n"
    assert a in s
    open(p,'w').write(s.replace(a,a+"- `tests/in_process.py`: the board's new cache, emptied before each in-process call.\n"))
    E
    git diff tests/in_process.py
Exit: 0
Output:
    diff --git a/tests/in_process.py b/tests/in_process.py
    index 87a653f4..bdaa036e 100644
    --- a/tests/in_process.py
    +++ b/tests/in_process.py
    @@ -57,6 +57,7 @@ RESET = (
         ("board", "_HISTORY"),
         ("board", "_PULLS"),
         ("board", "_PULLS_READING"),
    +    ("board", "_ISSUES"),
         ("retro", "_READERS"),
     )
     # The module-level names bound to an empty value that are no cache, each with its reason;

### Call 4

Command:
    uv run --group dev pytest -q tests/test_land.py::test_every_module_cache_is_reset_or_named tests/test_board.py -k "module_cache or issue_link"
Exit: 0
Output:
    ..........                                                               [100%]
    10 passed, 719 deselected in 5.26s

