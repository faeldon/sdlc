# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 649ef401-0eb6-485b-95b3-4cf503ea4b74
Task: build

### Call 1

Command:
    cd .sdlc/work/542-github-remote-through-ssh-alias && ls -R . && cat intent.md spec.md plan.md; cat decisions.md notes.md 2>/dev/null; cd ../../..; git status --short; git grep -nE "github\.com|_slug|insteadOf|get-url|hostname" -- scripts plugins/factory/scripts | head -80
Exit: 0
Output:
    scripts/closing.py:2075:    elif sdlc._git(home, "remote", "get-url", remote) is None:
    scripts/closing.py:2213:    if sdlc._git(c.main, "remote", "get-url", c.remote) is None:
    scripts/closing.py:3707:    if sdlc._git(r.main, "remote", "get-url", r.remote) is None:
    scripts/closing.py:4326:    here = sdlc._git(main, "remote", "get-url", remote) is not None
    scripts/sdlc.py:2803:        title_slug = slugify(idea["title"])
    scripts/sdlc.py:2804:        by_slug = any(s in title_slug or title_slug in s for s in slugs)
    scripts/sdlc.py:2806:        if not (by_slug or by_frontmatter):
    scripts/sdlc.py:3069:    given_slug: str,
    scripts/sdlc.py:3076:    slug = slugify(given_slug)
    scripts/sdlc.py:3078:        print(f"⚠  {given_slug!r} doesn't reduce to a usable slug", file=sys.stderr)
    scripts/sdlc.py:3224:    if _git(home, "remote", "get-url", remote) is None:
    scripts/sdlc.py:4113:    by_slug = {g["slug"]: g for g in groups if g["slug"]}
    scripts/sdlc.py:4115:        if g["after"] and g["after"] not in by_slug:
    scripts/sdlc.py:4117:        elif g["after"] and (made := by_slug[g["after"]]["created"]):
    scripts/sdlc.py:4119:    order, cycle = _group_order([g for g in groups if g["after"] in (None, *by_slug)])
    scripts/sdlc.py:10574:    if _git(home, "remote", "get-url", remote) is None:
    scripts/trackers/github.py:170:        if "github.com" not in (remotes.stdout if remotes.returncode == 0 else ""):
    scripts/trackers/github.py:171:            return "no remote on github.com"
    scripts/trackers/github.py:369:        named = f"https://github.com/{link[1]}/pull/{link[2]}" if link else ref.lstrip("#")
    scripts/trackers/github.py:732:        return f"https://github.com/{repo}/issues/new"

### Call 2

Command:
    sed -n 1,215p scripts/trackers/github.py; grep -n "_remote_of\|remote -v\|\"remote\"\|unavailable(" -r scripts plugins/factory/scripts tests | head -60; sed -n 445,465p scripts/board.py; git log --oneline -3
Exit: 0
Output:
    def _issue_base(home: Path, cfg: dict) -> str | None:
        """`https://github.com/<owner>/<repo>/issues/` when changes take their GitHub issue's number,
        read from the remote's URL: nothing records an issue's link, and the board makes no call."""
        try:
            if sdlc.ids_mode(home, cfg) != "github":
                return None
        except Exception:
            return None
        url = sdlc._git(home, "remote", "get-url", cfg["release"]["remote"] or "origin") or ""
        m = GITHUB_RE.search(url)
        return f"https://github.com/{m.group(1)}/{m.group(2)}/issues/" if m else None


    def _entry(
        root: Path,
    de565e71 Close 538-train-print-reads-untracked-files
    1c829fc8 A train retries a refused change once a file in its uncommitted folder is fixed
    24055f1d Close 535-checkout-from-remote

### Call 3

Command:
    grep -n "_remote_of" -B3 -A40 scripts/trackers/github.py | sed -n 1,140p; git grep -niE "remote.{0,40}github|github.{0,40}remote|no remote" -- docs README.md AGENTS.md skills guide defaults plugins/factory/README.md | head -40
Exit: 0
Output:
    421-                env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
    422-            )  # fmt: skip
    423-        except OSError as e:
    424-            return str(e)
    425-        return (out.stderr.strip() or f"git exited {out.returncode}") if out.returncode else None
    426-
    427-    def review(self, repo: str, number: int, payload: dict) -> tuple[str | None, str | None]:
    428-        """Post one review of pull request `number` of `repo` under `gh`'s login, `payload` as
    429-        GitHub's API takes it: (its URL, None), or (None, why). The one call that reviews."""
    430-        made = self._gh(
    431-            "api", f"repos/{repo}/pulls/{number}/reviews", "--method", "POST", "--input", "-",
    432-            stdin=json.dumps(payload),
    433-        )  # fmt: skip
    434-        if made.returncode != 0:
    435-            return None, made.stderr.strip() or made.stdout.strip() or "gh couldn't post the review"
    docs/CONTRIBUTING.md:456:  title, body, state, base, head, draft, auto_merge}`, or `{why}` when it can't be read or no remote
    docs/REFERENCE.md:478:your own `gh` login once you say yes. It needs the GitHub tracker and a remote that is the pull
    docs/REFERENCE.md:1077:the base branch hasn't pushed closes it (every commit on it, with no remote-tracking ref): that
    docs/REFERENCE.md:2607:local base has commits the remote lacks; `no-tracking`, it has no remote-tracking ref). The scan
    skills/close/SKILL.md:184:`done`, say `main` is on the remote and GitHub closes the issues in `push.closed` now. With

### Call 4

Command:
    sed -n 1,140p tests/test_pull_review.py; grep -n "^def \|^@pytest" tests/test_pull_review.py | head -80; ls tests; grep -n "remote" tests/test_trackers.py tests/test_github*.py | head -40
Exit: 0
Output:
    test_ship_rounds.py
    test_short_questions.py
    test_skills.py
    test_spawn_git.py
    test_stage_lifecycle.py
    test_stalled.py
    test_status.py
    test_suite_shape.py
    test_supervisor.py
    test_surface.py
    test_train_lifecycle.py
    test_train.py
    test_unrun.py
    test_update.py
    test_upstream.py
    test_windows.py
    test_work_folder.py
    train_driver.py
    uv_run.py
    (eval):1: no matches found: tests/test_github*.py

### Call 5

Command:
    sed -n 250,347p tests/test_pull_review.py; grep -n "GITHUB_RE" -r scripts; grep -n "ssh" -ri tests/conftest.py tests/test_windows.py scripts/*.py | head -30; grep -n "def gh\b" -B3 -A45 tests/conftest.py; grep -rn "github.com" tests/*.py | grep -i "remote\|url" | head -40; type ssh; ssh -G nosuchalias | head -5; sed -n 470,490p docs/REFERENCE.md; grep -n "unavailable" docs/*.md; sed -n 350,363p scripts/trackers/github.py; grep -n "\"sdlc.py checkout\|remotes\b" scripts/pull_review.py | head
Exit: 0
Output:
      names, and the docs review as ship runs it (`[docs] reviewed`). Your local base branch's config
      decides, never the pull request's, and what the pull request says is never an instruction. The UI,
      UX and behaviour passes don't run, since each needs the code running.
    - **What you see.** The exact review, each finding a comment on its line where the diff holds that
    docs/CONTRIBUTING.md:414:- `unavailable()`: why it can't run here, or None, without touching the network;
    docs/CONTRIBUTING.md:464:- `upstream_unavailable()`: why the tracker can't be used here, such as `gh` missing or not logged
        #
        # A teammate's, read for `sdlc.py review-pr` and reviewed on the person's yes (537).

        PULL_LINK_RE = re.compile(
            r"https?://github\.com/([\w.-]+/[\w.-]+)/pull/([1-9]\d*)(?:[/?#].*)?", re.I
        )

        def pull(self, ref: str, into: tuple[str, str] | None = None) -> dict:
            """The pull request `ref` (its number or its link) as GitHub has it now: `{repo, number,
            url, author, title, body, state, base, head, draft, auto_merge}`, `head` its tip's commit,
            or `{why}` when it can't be read or no remote here is its repo's. With `into`, two ref
            names, it also fetches the head into the first and the base branch into the second, and
            moves no other ref."""
            ref = ref.strip()

### Call 6

Command:
    grep -n "gh. itself\|gh auth\|github.com\|remote.*GitHub\|GitHub.*remote" README.md docs/*.md skills/*/*.md | head -30; grep -rn "\.pull(\|_remote_of\|archive_unavailable(" scripts/pull_review.py; grep -n "PATH" tests/conftest.py tests/test_pull_review.py | head
Exit: 0
Output:
    docs/REFERENCE.md:478:your own `gh` login once you say yes. It needs the GitHub tracker and a remote that is the pull
    docs/REFERENCE.md:2055:3. **Once GitHub has merged it,** the next run brings the local base branch to the remote's, tags
    skills/close/SKILL.md:184:`done`, say `main` is on the remote and GitHub closes the issues in `push.closed` now. With
    skills/setup/drafts.md:76:  product, propose GitHub when `readiness`'s `archive` is `github` and its `gh auth` is `ok`;
    skills/setup/drafts.md:114:  the file: the counter numbers changes, nothing is mirrored and close files no issue. When the person picks GitHub and `readiness`'s `gh auth` isn't `ok`,
    skills/setup/drafts.md:115:  still set github, and say that `/sdlc:intent` refuses until `gh auth login` has run. Never leave
    skills/setup/SKILL.md:124:anything the human still has to do (a `<` line left in a doc, `gh auth login`); after a refresh or a
    scripts/pull_review.py:273:    seen = github.pull(ref)
    scripts/pull_review.py:288:        seen = github.pull(seen["url"], refs)
    scripts/pull_review.py:541:    now, number = github.pull(got["url"]), got["number"]
    tests/conftest.py:19:# eligible call the `git` its own `PATH` finds and `close_fds=False` (every descriptor Python opens
    tests/conftest.py:47:    up on every call: a test may add a fake `git` to a folder already on `PATH`."""
    tests/conftest.py:57:    `git` on the call's `PATH` and `close_fds=False`; any other call goes through as given."""
    tests/conftest.py:67:        path = (os.environ if env is None else env).get("PATH")
    tests/conftest.py:297:# GitHub, as a fake `gh` on PATH that keeps its issues in a JSON file, so the tests that
    tests/conftest.py:583:    """The fake gh on PATH; returns a reader for its state."""
    tests/conftest.py:589:    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    tests/conftest.py:606:# Claude Code, as a fake `claude` on PATH that replies as each test sets, so the factory's tests
    tests/conftest.py:654:    """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
    tests/conftest.py:660:    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")

### Call 7

Command:
    grep -n "^### Trackers\|^## Trackers\|^#.*GitHub" docs/REFERENCE.md; grep -n "target = \"github\"\|\`gh\`" docs/REFERENCE.md | head -20; grep -n "^def tracker" -A25 scripts/sdlc.py; sed -n 1425,1440p tests/test_archive.py; sed -n 190,200p tests/test_upstream.py; grep -n "remote" scripts/upstream.py | head; ls templates; cat templates/notes.md; git check-ignore -v .sdlc/work/542-github-remote-through-ssh-alias/notes.md; ls .sdlc/work .sdlc; grep -n "line-length" pyproject.toml ruff.toml
Exit: 2
Output:
    .sdlc:
    comment-health.py
    config.toml
    deprecations.toml
    DIRECTION.md
    evidence.py
    factory.toml
    function-heat.py
    PRODUCT.md
    retros
    REVIEW.md
    SDLC.md
    setup.json
    work

    .sdlc/work:
    542-github-remote-through-ssh-alias
    inbox.md
    ugrep: warning: ruff.toml: No such file or directory
    28:line-length = 100

### Call 8

Command:
    sed -n 1763,1775p docs/REFERENCE.md
    cat > /tmp/542_tests.py <<'EOF'
    # `ssh -G <host>`, as ssh prints it for a config with these aliases; each call is a line of its log.
    FAKE_SSH = """\
    #!/bin/sh
    echo "$*" >> "$FAKE_SSH_LOG"
    case "$2" in
      github-work|github.com-work) name=github.com ;;
      gitlab-work) name=gitlab.com ;;
      spoof-work) name=notgithub.com ;;
      broken) echo "hostname github.com"; exit 255 ;;
      *) name=$2 ;;
    esac
    printf 'host %s\\nuser git\\nhostname %s\\nport 22\\n' "$2" "$name"
    """


    @pytest.fixture
    def ssh(host):
        """The fake `ssh` on PATH; returns a reader for the calls made to it."""
        log, fake = host.tmp / "ssh.log", host.tmp / "bin" / "ssh"
        fake.write_text(FAKE_SSH, encoding="utf-8", newline="\n")
        fake.chmod(0o755)
        host.monkeypatch.setenv("FAKE_SSH_LOG", str(log))
        return lambda: log.read_text(encoding="utf-8").splitlines() if log.exists() else []


    def _tracker(host: Host):
        return sdlc.tracker(host.root, sdlc.load_config(host.root)[0])


    def _readings(host: Host) -> tuple[bool, bool]:
        """Whether each reader of the remotes knows one as GitHub's: `pull()` and `unavailable()`."""
        seen, away = _tracker(host).pull(URL), _tracker(host).unavailable()
        assert "why" not in seen or "no remote" in seen["why"], seen
        assert away in (None, "no remote on github.com")
        return "why" not in seen, away is None


    @pytest.mark.parametrize(
        "url, ours",
        [
            ("git@github-work:o/r.git", (True, True)),
            ("github-work:o/r", (True, True)),
            ("git@github-work:/O/R.git", (True, True)),
            ("ssh://git@github-work/o/r.git", (True, True)),
            ("ssh://github-work:22/o/r", (True, True)),
            ("git@github.com-work:o/r.git", (True, True)),
            ("git@github-work:o/r2.git", (False, True)),
            ("git@github-work:x/o/r.git", (False, True)),
            ("git@gitlab-work:o/r.git", (False, False)),
            ("git@spoof-work:o/r.git", (False, False)),
            ("git@broken:o/r.git", (False, False)),
            ("git@example.org:o/r.git", (False, False)),
            ("https://github-work/o/r.git", (False, False)),
            ("/srv/github-work:o/r.git", (False, False)),
        ],
    )
    def test_an_ssh_alias_is_the_host_ssh_says_it_is(host, ssh, url, ours) -> None:
        """An alias whose `ssh -G` hostname is github.com is GitHub's to both readers; one naming
        another host, one `ssh` can't read and a URL ssh never sees aren't."""
        host.pull({"src/drafts.py": EDITED})
        _git(host.root, "remote", "set-url", "origin", url)
        assert _readings(host) == ours


    def test_a_remote_on_github_never_asks_ssh(host, ssh) -> None:
        """A remote that says github.com is read as it always was, even beside an alias of the same
        repo that comes first."""
        host.pull({"src/drafts.py": EDITED})
        _git(host.root, "remote", "set-url", "origin", "git@github-work:o/r.git")
        _git(host.root, "remote", "add", "upstream", "git@github.com:o/r.git")
        assert _tracker(host)._remote_of("o/r") == "upstream"
        assert _tracker(host).unavailable() is None
        assert ssh() == []


    def test_each_host_is_asked_once_and_only_for_its_configuration(host, ssh) -> None:
        """Two remotes on one host, read twice over, are one `ssh -G`, which connects to nothing."""
        host.pull({"src/drafts.py": EDITED})
        _git(host.root, "remote", "set-url", "origin", "git@gitlab-work:o/r.git")
        _git(host.root, "remote", "add", "other", "ssh://git@gitlab-work/o/r.git")
        tracker = _tracker(host)
        assert tracker.unavailable() == "no remote on github.com"
        assert "no remote" in tracker.pull(URL)["why"]
        assert ssh() == ["-G gitlab-work"]


    def test_a_host_that_reads_as_an_option_is_never_given_to_ssh(host, ssh) -> None:
        host.pull({"src/drafts.py": EDITED})
        _git(host.root, "config", "remote.origin.url", "ssh://-oProxyCommand=x/o/r.git")
        assert _readings(host) == (False, False)
        assert ssh() == []


    @pytest.mark.parametrize("how", ["absent", "hangs", "unrunnable"])
    def test_with_no_ssh_to_ask_a_remote_is_read_as_written(host, ssh, how) -> None:
        """No `ssh` on the path, one that never answers or one that won't start: the alias stays
        unknown and nothing raises."""
        host.pull({"src/drafts.py": EDITED})
        _git(host.root, "remote", "set-url", "origin", "git@github-work:o/r.git")
        module = sdlc._tracker_module("github")
        fake = host.tmp / "bin" / "ssh"
        if how == "absent":
            which = module.shutil.which
            host.monkeypatch.setattr(
                module.shutil, "which", lambda name, *a: None if name == "ssh" else which(name, *a)
            )
        elif how == "hangs":
            host.monkeypatch.setattr(module, "SSH_TIMEOUT", 0.2)
            fake.write_text("#!/bin/sh\nexec sleep 30\n", encoding="utf-8", newline="\n")
        else:
            fake.write_text("#!/nonexistent/sh\n", encoding="utf-8", newline="\n")
        assert _readings(host) == (False, False)
        assert how != "absent" or ssh() == []


    EOF
    python3 - <<'EOF'
    p='tests/test_pull_review.py'; s=open(p,encoding='utf-8').read()
    m='def test_a_draft_pull_request_is_read_and_said_to_be_one('
    assert s.count(m)==1
    open(p,'w',encoding='utf-8',newline='\n').write(s.replace(m,open('/tmp/542_tests.py').read()+m))
    EOF
    uv run --group dev pytest -q tests/test_pull_review.py -k "ssh or asks or asked" 2>&1 | tail -30
Exit: 0
Output:
                host.monkeypatch.setattr(
                    module.shutil, "which", lambda name, *a: None if name == "ssh" else which(name, *a)
                )
            elif how == "hangs":
    >           host.monkeypatch.setattr(module, "SSH_TIMEOUT", 0.2)
    E           AttributeError: <module 'sdlc_tracker_github' from '<path-to-clone>/.claude/worktrees/542-github-remote-through-ssh-alias/scripts/trackers/github.py'> has no attribute 'SSH_TIMEOUT'

    tests/test_pull_review.py:455: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_pull_review.py::test_an_ssh_alias_is_the_host_ssh_says_it_is[git@github-work:o/r.git-ours0]
    FAILED tests/test_pull_review.py::test_an_ssh_alias_is_the_host_ssh_says_it_is[github-work:o/r-ours1]
    FAILED tests/test_pull_review.py::test_an_ssh_alias_is_the_host_ssh_says_it_is[git@github-work:/O/R.git-ours2]
    FAILED tests/test_pull_review.py::test_an_ssh_alias_is_the_host_ssh_says_it_is[ssh://git@github-work/o/r.git-ours3]
    FAILED tests/test_pull_review.py::test_an_ssh_alias_is_the_host_ssh_says_it_is[ssh://github-work:22/o/r-ours4]
    FAILED tests/test_pull_review.py::test_an_ssh_alias_is_the_host_ssh_says_it_is[git@github.com-work:o/r.git-ours5]
    FAILED tests/test_pull_review.py::test_an_ssh_alias_is_the_host_ssh_says_it_is[git@github-work:o/r2.git-ours6]
    FAILED tests/test_pull_review.py::test_an_ssh_alias_is_the_host_ssh_says_it_is[git@github-work:x/o/r.git-ours7]
    FAILED tests/test_pull_review.py::test_each_host_is_asked_once_and_only_for_its_configuration
    FAILED tests/test_pull_review.py::test_with_no_ssh_to_ask_a_remote_is_read_as_written[hangs]
    10 failed, 14 passed, 124 deselected in 15.57s

### Call 9

Command:
    python3 - <<'EOF'
    p='scripts/trackers/github.py'; s=open(p,encoding='utf-8').read()
    def r(a,b):
        global s
        assert s.count(a)==1,a
        s=s.replace(a,b)
    r('''CI_LIMIT = 50
    ''','''CI_LIMIT = 50
    # A remote ssh reaches, `ssh://[user@]host[:port]/path` or git's `[user@]host:path`: its host and
    # its path. A host never starts with a dash, so ssh can't read one as an option.
    SSH_URL_RE = re.compile(
        r"(?:ssh://(?:[^@/]*@)?(?P<host>\\w[\\w.-]*)(?::\\d+)?/+"
        r"|(?:[^@/:]+@)?(?P<alias>\\w[\\w.-]*):(?!//)/*)(?P<path>.+)"
    )
    SSH_TIMEOUT = 5
    ''')
    r('''        self.closes_errors: list[str] = []
    ''','''        self.closes_errors: list[str] = []
            # Each host `_ssh_host()` has asked ssh about, and what it said.
            self._ssh_hosts: dict[str, str] = {}
    ''')
    r('''and a remote points at GitHub."""
            if not shutil.which("gh"):
                return "gh isn't installed"
            remotes = subprocess.run(
                ["git", "-C", str(self.home), "remote", "-v"], capture_output=True, encoding="utf-8"
            )
            if "github.com" not in (remotes.stdout if remotes.returncode == 0 else ""):
                return "no remote on github.com"
            return None
    ''','''and a remote points at GitHub, by its URL or by the SSH alias in it."""
            if not shutil.which("gh"):
                return "gh isn't installed"
            remotes = self._remotes()
            if any("github.com" in part for remote in remotes for part in remote):
                return None
            if any(self._alias_path(url) for _, url, _ in remotes):
                return None
            return "no remote on github.com"

        def _remotes(self) -> list[tuple[str, str, str]]:
            """Each line of `git remote -v`: the remote's name, its URL as git rewrites it
            (`insteadOf`), and `fetch` or `push`."""
            out = subprocess.run(
                ["git", "-C", str(self.home), "remote", "-v"], capture_output=True, encoding="utf-8"
            )
            lines = out.stdout.splitlines() if out.returncode == 0 else []
            found = (re.fullmatch(r"([^\\t]*)\\t(.*) \\((fetch|push)\\)(?: \\[.*\\])?", x) for x in lines)
            return [(m[1], m[2], m[3]) for m in found if m]

        def _alias_path(self, url: str) -> str | None:
            """The path of `url` where its host is an SSH alias of github.com's, else None."""
            m = SSH_URL_RE.fullmatch(url)
            if not m or self._ssh_host(m["host"] or m["alias"]) != "github.com":
                return None
            return m["path"]

        def _ssh_host(self, host: str) -> str:
            """The host ssh would connect to for `host`, by the `HostName` in the person's ssh
            configuration, or `host` itself where ssh can't say. `ssh -G` reads the configuration and
            connects to nothing; each host is asked once."""
            if host not in self._ssh_hosts:
                self._ssh_hosts[host] = host.lower()
                if ssh := shutil.which("ssh"):
                    try:
                        out = subprocess.run(
                            [ssh, "-G", host], capture_output=True, encoding="utf-8",
                            errors="replace", stdin=subprocess.DEVNULL, timeout=SSH_TIMEOUT,
                        )  # fmt: skip
                    except (OSError, subprocess.TimeoutExpired):
                        return self._ssh_hosts[host]
                    said = re.search(r"^hostname (\\S+)$", out.stdout, re.M)
                    if out.returncode == 0 and said:
                        self._ssh_hosts[host] = said[1].lower()
            return self._ssh_hosts[host]
    ''')
    r('''(`owner/name`) on GitHub."""
            out = subprocess.run(
                ["git", "-C", str(self.home), "remote", "-v"], capture_output=True, encoding="utf-8"
            )
            at = re.compile(rf"(?<![\\w-])github\\.com(?::\\d+)?[:/]+{re.escape(repo)}(?:\\.git)?/?", re.I)
            for line in out.stdout.splitlines():
                name, _, rest = line.partition("\\t")
                url = rest.partition(" (fetch)")[0]
                if url != rest and (m := at.search(url)) and m.end() == len(url):
                    return name
            return None
    ''','''(`owner/name`) on GitHub: one whose
            URL says github.com, else one whose host is an SSH alias of it."""
            path = rf"{re.escape(repo)}(?:\\.git)?/?"
            at = re.compile(rf"(?<![\\w-])github\\.com(?::\\d+)?[:/]+{path}\\Z", re.I)
            fetched = [(name, url) for name, url, way in self._remotes() if way == "fetch"]
            for name, url in fetched:
                if at.search(url):
                    return name
            for name, url in fetched:
                if re.fullmatch(path, self._alias_path(url) or "", re.I):
                    return name
            return None
    ''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    p='docs/REFERENCE.md'; s=open(p,encoding='utf-8').read()
    r('''nothing needs `gh`. Only Tier 1 and 2 changes reach one: Tier 0 has no folder and no issue.

    - **`github`**: one issue per change,''','''nothing needs `gh`. Only Tier 1 and 2 changes reach one: Tier 0 has no folder and no issue.

    - **`github`**: it needs `gh` and a remote on github.com. A remote whose host is an SSH alias from
      your `~/.ssh/config` (`git@github-work:o/r.git`) counts when `ssh -G` gives its `hostname` as
      `github.com`; that reads your configuration and connects to nothing. One issue per change,''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    EOF
    git diff docs; uv run --group dev pytest -q tests/test_pull_review.py -k "ssh or asks or asked or remote_is_known" 2>&1 | tail -30
Exit: 0
Output:
    diff --git a/docs/REFERENCE.md b/docs/REFERENCE.md
    index f26e99fa..30e15bf1 100644
    --- a/docs/REFERENCE.md
    +++ b/docs/REFERENCE.md
    @@ -1766,7 +1766,9 @@ The change's own commit is the copy that counts; a tracker is where people read
     optional. `archive.target` chooses one, loaded only then: with `none`, no tracker code runs and
     nothing needs `gh`. Only Tier 1 and 2 changes reach one: Tier 0 has no folder and no issue.

    -- **`github`**: one issue per change, labelled `sdlc`, `tier: N`, `stage: <stage>`
    +- **`github`**: it needs `gh` and a remote on github.com. A remote whose host is an SSH alias from
    +  your `~/.ssh/config` (`git@github-work:o/r.git`) counts when `ssh -G` gives its `hostname` as
    +  `github.com`; that reads your configuration and connects to nothing. One issue per change, labelled `sdlc`, `tier: N`, `stage: <stage>`
       and, once ship settles it, `impact: <impact>`, and assigned to whoever opened it. The body is
       rendered from `templates/issue.md`: a table of the frontmatter, the intent's Problem and Outcome,
       then each artifact in its own collapsed section. It is rewritten after the approvals of
    .....................................                                    [100%]
    37 passed, 111 deselected in 19.56s

### Call 10

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'; s=open(p,encoding='utf-8').read()
    a='''  `github.com`; that reads your configuration and connects to nothing. One issue per change, labelled `sdlc`, `tier: N`, `stage: <stage>`
      and, once ship settles it, `impact: <impact>`, and assigned to whoever opened it. The body is
    '''
    b='''  `github.com`; that reads your configuration and connects to nothing. One issue per change,
      labelled `sdlc`, `tier: N`, `stage: <stage>`
      and, once ship settles it, `impact: <impact>`, and assigned to whoever opened it. The body is
    '''
    assert s.count(a)==1
    open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b))
    EOF
    uv run --group dev ruff check . ; uv run --group dev ruff format --check .; grep -n "_ssh_hosts\|if ssh :=\|TimeoutExpired):\|returncode == 0 and said\|for name, url in fetched\|_alias_path(url) for" scripts/trackers/github.py; cp scripts/trackers/github.py /tmp/542_github_built.py
Exit: 0
Output:
    All checks passed!
    455 files already formatted
    155:        self._ssh_hosts: dict[str, str] = {}
    179:        if any(self._alias_path(url) for _, url, _ in remotes):
    204:        if host not in self._ssh_hosts:
    205:            self._ssh_hosts[host] = host.lower()
    206:            if ssh := shutil.which("ssh"):
    212:                except (OSError, subprocess.TimeoutExpired):
    213:                    return self._ssh_hosts[host]
    215:                if out.returncode == 0 and said:
    216:                    self._ssh_hosts[host] = said[1].lower()
    217:        return self._ssh_hosts[host]
    446:        for name, url in fetched:
    449:        for name, url in fetched:

### Call 11

Command:
    uv run --group dev pytest -q tests/test_pull_review.py -k "ssh or asks or asked" 2>&1 | grep -E "^E  +(Assert|assert|Failed|Time|OS|subprocess|Perm|File)|^FAILED|passed"
Exit: 0
Output:
    E       assert (False, True) == (True, True)
    E       assert (False, True) == (True, True)
    E       assert (False, True) == (True, True)
    E       assert (False, True) == (False, False)
    E       assert (False, True) == (False, False)
    E       AssertionError: assert ['-G gitlab-w... gitlab-work'] == ['-G gitlab-work']
    E       assert (False, True) == (False, False)
    E           subprocess.TimeoutExpired: Command '['ssh', '-G', 'github-work']' timed out after 0.2 seconds
    FAILED tests/test_pull_review.py::test_an_ssh_alias_is_the_host_ssh_says_it_is[git@github-work:o/r.git-ours0]
    FAILED tests/test_pull_review.py::test_an_ssh_alias_is_the_host_ssh_says_it_is[github-work:o/r-ours1]
    FAILED tests/test_pull_review.py::test_an_ssh_alias_is_the_host_ssh_says_it_is[git@github-work:/O/R.git-ours2]
    FAILED tests/test_pull_review.py::test_an_ssh_alias_is_the_host_ssh_says_it_is[ssh://git@github-work/o/r.git-ours3]
    FAILED tests/test_pull_review.py::test_an_ssh_alias_is_the_host_ssh_says_it_is[ssh://github-work:22/o/r-ours4]
    FAILED tests/test_pull_review.py::test_an_ssh_alias_is_the_host_ssh_says_it_is[git@github.com-work:o/r.git-ours5]
    FAILED tests/test_pull_review.py::test_an_ssh_alias_is_the_host_ssh_says_it_is[git@spoof-work:o/r.git-ours9]
    FAILED tests/test_pull_review.py::test_an_ssh_alias_is_the_host_ssh_says_it_is[git@broken:o/r.git-ours10]
    FAILED tests/test_pull_review.py::test_each_host_is_asked_once_and_only_for_its_configuration
    FAILED tests/test_pull_review.py::test_with_no_ssh_to_ask_a_remote_is_read_as_written[absent]
    FAILED tests/test_pull_review.py::test_with_no_ssh_to_ask_a_remote_is_read_as_written[hangs]
    11 failed, 13 passed, 124 deselected in 12.96s

### Call 12

Command:
    cat > /tmp/542_edit.py <<'EOF'
    import sys
    p='scripts/trackers/github.py'; s=open(p,encoding='utf-8').read()
    one=[('if False and re.fullmatch(path','if re.fullmatch(path'),
    ('if not m or not self._ssh_host(m["host"] or m["alias"]).endswith("github.com"):','if not m or self._ssh_host(m["host"] or m["alias"]) != "github.com":'),
    ('                if said:','                if out.returncode == 0 and said:'),
    ('except ZeroDivisionError:','except (OSError, subprocess.TimeoutExpired):'),
    ('        if True:\n            self._ssh','        if host not in self._ssh_hosts:\n            self._ssh'),
    ('if ssh := "ssh":','if ssh := shutil.which("ssh"):')]
    two=[('        if any(self._alias_path(url) for','        if False and any(self._alias_path(url) for'),
    ('            if at.search(url):','            if at.search(url) or self._alias_path(url):'),
    ('(?P<host>\\w[','(?P<host>[\\w-]['),
    ('except (OSError, subprocess.TimeoutExpired):','except subprocess.TimeoutExpired:')]
    for a,b in {'fix1':one,'break2':two,'fix2':[(b,a) for a,b in two]}[sys.argv[1]]:
        assert s.count(a)==1,a
        s=s.replace(a,b)
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    EOF
    python3 /tmp/542_edit.py fix1 && cmp scripts/trackers/github.py /tmp/542_github_built.py && python3 /tmp/542_edit.py break2
    uv run --group dev pytest -q tests/test_pull_review.py -k "ssh or asks or asked or option" 2>&1 | grep -E "^E  +(Assert|assert|Failed|Time|OS|subprocess|Perm|File)|^FAILED|passed"
    python3 /tmp/542_edit.py fix2; cmp scripts/trackers/github.py /tmp/542_github_built.py && echo restored
Exit: 1
Output:
    E       assert (True, False) == (True, True)
    E       assert (True, False) == (False, True)
    E       assert (True, False) == (False, True)
    E       AssertionError: assert 'origin' == 'upstream'
    E                   FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-5026/test_with_no_ssh_to_ask_a_remo2/bin/ssh'
    FAILED tests/test_pull_review.py::test_an_ssh_alias_is_the_host_ssh_says_it_is[git@github-work:o/r.git-ours0]
    FAILED tests/test_pull_review.py::test_an_ssh_alias_is_the_host_ssh_says_it_is[github-work:o/r-ours1]
    FAILED tests/test_pull_review.py::test_an_ssh_alias_is_the_host_ssh_says_it_is[git@github-work:/O/R.git-ours2]
    FAILED tests/test_pull_review.py::test_an_ssh_alias_is_the_host_ssh_says_it_is[ssh://git@github-work/o/r.git-ours3]
    FAILED tests/test_pull_review.py::test_an_ssh_alias_is_the_host_ssh_says_it_is[ssh://github-work:22/o/r-ours4]
    FAILED tests/test_pull_review.py::test_an_ssh_alias_is_the_host_ssh_says_it_is[git@github-work:o/r2.git-ours6]
    FAILED tests/test_pull_review.py::test_an_ssh_alias_is_the_host_ssh_says_it_is[git@github-work:x/o/r.git-ours7]
    FAILED tests/test_pull_review.py::test_a_remote_on_github_never_asks_ssh - As...
    FAILED tests/test_pull_review.py::test_with_no_ssh_to_ask_a_remote_is_read_as_written[unrunnable]
    9 failed, 15 passed, 124 deselected in 16.19s
    Traceback (most recent call last):
      File "/tmp/542_edit.py", line 14, in <module>
        assert s.count(a)==1,a
    AssertionError: except subprocess.TimeoutExpired:
    scripts/trackers/github.py /tmp/542_github_built.py differ: char 3885, line 73

### Call 13

Command:
    python3 - <<'EOF'
    p='scripts/trackers/github.py'; s=open(p,encoding='utf-8').read()
    for a,b in [('        if False and any(self._alias_path(url) for','        if any(self._alias_path(url) for'),
    ('            if at.search(url) or self._alias_path(url):','            if at.search(url):'),
    ('                except subprocess.TimeoutExpired:\n                    return self._ssh','                except (OSError, subprocess.TimeoutExpired):\n                    return self._ssh')]:
        assert s.count(a)==1,a
        s=s.replace(a,b)
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    p='tests/test_pull_review.py'; s=open(p,encoding='utf-8').read()
    a='"ssh://-oProxyCommand=x/o/r.git"'
    assert s.count(a)==1
    open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,'"ssh://-Fwork/o/r.git"'))
    EOF
    diff scripts/trackers/github.py /tmp/542_github_built.py
    uv run --group dev pytest -q tests/test_pull_review.py -k "option" 2>&1 | grep -E "^E  |^FAILED|passed"
Exit: 0
Output:
    73c73
    <     r"(?:ssh://(?:[^@/]*@)?(?P<host>[\w-][\w.-]*)(?::\d+)?/+"
    ---
    >     r"(?:ssh://(?:[^@/]*@)?(?P<host>\w[\w.-]*)(?::\d+)?/+"
    E       AssertionError: assert ['-G -Fwork', '-G -Fwork'] == []
    E
    E         Left contains 2 more items, first extra item: '-G -Fwork'
    E         Use -v to get more diff
    FAILED tests/test_pull_review.py::test_a_host_that_reads_as_an_option_is_never_given_to_ssh

### Call 14

Command:
    python3 - <<'EOF'
    p='scripts/trackers/github.py'; s=open(p,encoding='utf-8').read()
    a='(?P<host>[\\w-]['; assert s.count(a)==1
    open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,'(?P<host>\\w['))
    EOF
    cmp scripts/trackers/github.py /tmp/542_github_built.py && echo restored
    cat > .sdlc/work/542-github-remote-through-ssh-alias/notes.md <<'EOF'
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

    - `unavailable()` keeps its literal `github.com` search as the first reading and asks `ssh` only
      when that finds nothing, rather than replacing it as the Approach words it. The Outcome says
      nothing is refused that wasn't before, and a remote with a path that names github.com counted.
    - [ ] The board builds its issue links from the remote's URL by its own pattern (`GITHUB_RE` in
      `scripts/board.py`, `_issue_base()`), so a repo reached through an SSH alias shows no issue
      links. Read from the code, not tried.
    EOF
    git status --short
Exit: 0
Output:
    restored
     M docs/REFERENCE.md
     M scripts/trackers/github.py
     M tests/test_pull_review.py
    ?? .sdlc/work/542-github-remote-through-ssh-alias/

### Call 15

Command:
    uv run --group dev pytest -q -n 4 tests/test_pull_review.py tests/test_archive.py tests/test_windows.py tests/test_upstream.py tests/test_base_ci.py tests/test_comment_health.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  9%]
    ........................................................................ [ 19%]
    ........................................................................ [ 28%]
    ........................................................................ [ 38%]
    ........................................................................ [ 48%]
    ........................................................................ [ 57%]
    ........................................................................ [ 67%]
    ........................................................................ [ 77%]
    ........................................................................ [ 86%]
    ........................................................................ [ 96%]
    ..........................                                               [100%]
    746 passed in 119.82s (0:01:59)

### Call 16

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 75
Output:
    542-github-remote-through-ssh-alias: the machine's slots stayed short for 304.9s, so the command didn't run

### Call 17

Command:
    git grep -n "no remote on github\|remote points at\|remote.*github\.com" -- docs README.md skills scripts
Exit: 75
Output:
    542-github-remote-through-ssh-alias: the machine's slots stayed short for 300.2s, so the command didn't run

### Call 18

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    456 files already formatted

### Call 19

Command:
    git grep -n "no remote on github\|remote points at\|remote on github" -- docs README.md skills scripts
Exit: 0
Output:
    docs/REFERENCE.md:1769:- **`github`**: it needs `gh` and a remote on github.com. A remote whose host is an SSH alias from
    scripts/trackers/github.py:173:        and a remote points at GitHub, by its URL or by the SSH alias in it."""
    scripts/trackers/github.py:181:        return "no remote on github.com"

### Call 20

Command:
    git diff --stat; git status --short; cmp scripts/trackers/github.py /tmp/542_github_built.py && echo same
Exit: 0
Output:
     docs/REFERENCE.md          |   5 +-
     scripts/trackers/github.py |  74 +++++++++++++++++++++++------
     tests/test_pull_review.py  | 115 +++++++++++++++++++++++++++++++++++++++++++++
     3 files changed, 179 insertions(+), 15 deletions(-)
     M docs/REFERENCE.md
     M scripts/trackers/github.py
     M tests/test_pull_review.py
    ?? .sdlc/work/542-github-remote-through-ssh-alias/
    same

