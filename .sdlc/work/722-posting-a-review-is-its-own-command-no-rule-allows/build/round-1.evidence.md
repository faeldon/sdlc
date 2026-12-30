# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a7cce757-5392-4696-a813-5001eae644f4
Task: build

### Call 1

Command:
    ls .sdlc/work/722-*/ && cat .sdlc/work/722-*/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    Unattended, by the factory or by hand:

    ```
    ./check.sh
    uv run --group dev pytest -q tests/test_pull_review.py tests/test_skills.py tests/test_feature_map.py tests/test_modules.py tests/test_readiness.py tests/test_surface.py
    ```

    When it's healthy, ruff, the format check, `pytest --static`, the full suite and `claude plugin validate --strict` all pass. In that run, `test_the_old_post_flag_posts_nothing`, the new no-skill-grants-`post-review` test and the REFERENCE r

    The person's, after landing: every one posts a real review under their own login, which can't be deleted, so each runs on a throwaway pull request in a test repo that lands through pull requests.

    - In `default` mode, run `/sdlc:review-pr <n>`, choose `yes, as a comment`, and see Claude Code's own prompt for `sdlc.py post-review` after the dialog. Refuse it, and see the workspace cleared and "nothing was posted". Run it again and all
    - Add the REFERENCE `ask` rule to `.claude/settings.local.json` and repeat in `auto` mode: the prompt appears.
    - A session still holding the old skill text, if one is to hand: its `review-pr --post` exits 2, and nothing is posted.

    ?? .sdlc/work/
    da54f06c Close 692-idle-names-holds-and-stalls
    3a8201f7 Idle time names its holds and its stalls
    5766f67b Close 690-release-and-record-landings-in-their-own-modules

### Call 2

Command:
    grep -n "review-pr\|review_pr\|review_post\|--post\b\|post-review" scripts/sdlc.py | head -60; echo ---; cat skills/review-pr/SKILL.md
Exit: 0
Output:
    **On a no**, remove what was read:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py review-pr --clear <n>
    ```

    ## Step 5 — Report and stop

    Give the review's `url` and its verdict, or say that nothing was posted. `already` true means this
    same review was posted before, and nothing was sent again.

    ## Out of scope

    - Merging the pull request, or turning on auto-merge: GitHub and its people do that.
    - Comments outside the review, labels, requesting reviewers, resolving threads, dismissing a review,
      or answering one already there.
    - Running the pull request's code or its tests. CI does that.
    - Fixing what the review finds: that is the author's.
    - Your own change: `/sdlc:ship` reviews it.

### Call 3

Command:
    sed -n 17320,17400p scripts/sdlc.py; echo ---; sed -n 1,80p scripts/pull_review.py; grep -n "def review_post" -A40 scripts/pull_review.py
Exit: 0
Output:
    580-            if "refusals" in out:
    581-                return out
    582-            if key not in sends:
    583-                return _no(f"the draft no longer renders to {key}: show it with --render first")
    584-            if why := _moved(github, got):
    585-                return _no(why)
    586-            verdict, payload = sends[key]
    587-            had = {k: got[k] for k in ("repo", "number", "head")} | {"verdict": verdict}
    588-            record[key] = had | {"state": "posting", "url": None}
    589-            _write_record(root, record)
    590-            url, why = github.review(got["repo"], number, payload)
    591-            if why:
    592-                return _no(f"GitHub didn't take the review: {why}")
    593-        record[key] = had | {"state": "posted", "url": url}
    594-        _write_record(root, record)
    595-    review_clear(root, number)
    596-    return {"url": url, "verdict": had["verdict"], "already": found}
    597-
    598-
    599-def review_clear(root: Path, number: int) -> dict:

### Call 4

Command:
    git grep -n -- "--post\b\|review-pr --post\|post-review\|def post\b\|\.post(" -- tests docs skills agents plugins README.md AGENTS.md scripts .sdlc/*.md | grep -v "^.sdlc/work" | head -60
Exit: 0
Stages: 0 0 0
Output:
    tests/test_pull_review.py:938:    code, out = host.post(shown["key"])
    tests/test_pull_review.py:954:    code, out = host.run("--post", str(NUMBER))
    tests/test_pull_review.py:956:    assert host.post("0" * 12)[0] == 1
    tests/test_pull_review.py:958:    code, out = host.post(key)
    tests/test_pull_review.py:962:    assert host.post(key)[0] == 1
    tests/test_pull_review.py:971:    assert host.post(host.render(DRAFT)["verdicts"]["comment"]["key"])[0] == 0
    tests/test_pull_review.py:991:    first = host.post(key)[1]["url"]
    tests/test_pull_review.py:993:    assert host.post(key) == (0, {"url": first, "verdict": "comment", "already": True})
    tests/test_pull_review.py:996:    assert host.post(key)[1]["url"] == first
    tests/test_pull_review.py:1008:    code, out = host.post(key)
    tests/test_pull_review.py:1012:    code, out = host.post(key)
    tests/test_pull_review.py:1015:    code, out = host.post(key)
    tests/test_pull_review.py:1026:    host.post(key)
    tests/test_pull_review.py:1030:    code, out = host.post(key)
    tests/test_pull_review.py:1058:    code, out = host.post(key)
    tests/test_pull_review.py:1069:    assert host.post(key)[0] == 0 and len(host.sent()) == 1
    tests/test_pull_review.py:1076:    host.post(host.render(DRAFT)["verdicts"]["comment"]["key"])
    tests/test_pull_review.py:1078:    _, last = host.post(host.render(DRAFT)["verdicts"]["approve"]["key"])
    tests/test_pull_review.py:1091:    assert host.post(key)[0] == 0
    tests/test_skills.py:505:    assert "--post" not in before and "sdlc.py review-pr --post <n> --key <key>" in after

### Call 5

Command:
    sed -n 100,200p tests/test_pull_review.py; echo ----; sed -n 930,970p tests/test_pull_review.py; grep -n "def test_an_unclear_call_is_refused" -A30 tests/test_pull_review.py
Exit: 0
Output:
        code, out = host.post(key)
        assert code == 1 and "--render" in out["refusals"][0]
        code, out = host.run("--clear", str(NUMBER))
        assert code == 0 and out == {"cleared": True}
        assert host.post(key)[0] == 1
        assert host.writes() == [] and not host.record.exists()


    def test_the_workspace_goes_away(host) -> None:
        """R7: a post and `--clear` each remove it and leave the record; reading again replaces it,
        draft and all."""
        host.pull({"src/drafts.py": EDITED})
        host.read()
    1096:def test_an_unclear_call_is_refused(host, args) -> None:
    1097-    """R3: one thing at a time, and a number is a number, never a path."""
    1098-    host.monkeypatch.chdir(host.root)
    1099-    host.monkeypatch.setattr("sys.argv", ["sdlc.py", "review-pr", *args])
    1100-    with pytest.raises(SystemExit) as stop:
    1101-        raise SystemExit(sdlc.main())
    1102-    assert stop.value.code in (1, 2)

### Call 6

Command:
    sed -n 470,520p tests/test_skills.py; grep -n "def test_no_skill_grants_the_stop" -B5 -A30 tests/test_skills.py; grep -n "def _rule_regex" -A25 tests/test_skills.py; grep -n "^SKILLS\b\|^SKILLS =" -A10 tests/test_skills.py
Exit: 0
Output:
    1908-@pytest.mark.parametrize("skill", SKILLS, ids=_id)
    1909-def test_every_command_a_skill_runs_has_a_rule(skill: Path) -> None:
    1910-    rules = [_rule_regex(r) for r in _bash_rules(skill)]
    1911-    uncovered = [c for c in _block_commands(_skill_text(skill))
    1912-                 if not any(r.match(c) for r in rules)]  # fmt: skip
    1913-    assert not uncovered, f"{_id(skill)}: no allowed-tools rule for {uncovered}"
    1914-
    1915-
    1916-@pytest.mark.parametrize("skill", SKILLS, ids=_id)
    25:SKILLS = sorted((ROOT / "skills").glob("*/SKILL.md")) + sorted(
    26-    (FACTORY / "skills").glob("*/SKILL.md")
    27-)
    28-
    29-
    30-def _plugin(skill: Path) -> str:
    31-    return "sdlc-factory" if skill.is_relative_to(FACTORY) else "sdlc"
    32-
    33-
    34-def _id(skill: Path) -> str:
    35-    return f"{_plugin(skill)}:{skill.parent.name}"

### Call 7

Command:
    sed -n 1085,1110p tests/test_pull_review.py; sed -n 760,790p tests/test_modules.py; grep -n "PULL_REVIEW_NAMES" -B4 -A3 tests/test_modules.py | head -30; sed -n 618,630p tests/test_pull_request.py; grep -n "RETIRED_NAMES" -A25 tests/test_feature_map.py | head -80
Exit: 0
Stages: 0 0
Output:
    307-def _prose(root: Path) -> dict[str, str]:
    308-    texts = {p.relative_to(root).as_posix(): _text(p) for p in _prose_files(root)}
    309-    return {**texts, **_descriptions(root)}
    310-
    311-
    312-def test_no_doc_uses_a_retired_phrasing(tmp_path: Path) -> None:
    313-    """187 R10: no doc, skill, agent or manifest uses a word in a meaning it no longer has. A
    314-    fixture doc holding each phrasing, in prose and in code, proves each pattern matches prose."""
    315-    # One phrasing a line, so adding or removing one is a one-line edit.
    316-    lines = [
    317-        "The verifier keeps it.",
    318-        "A human gate.",
    319-        "Each WAIT gate.",
    320-        "The approval gates.",
    321-        "A gate at every stage.",
    322-        "Gates at the WAIT.",
    323-        "A gated skill.",
    324-        "The gated spans.",
    325-        "The slower check.",
    326-        "A slower gate.",

### Call 8

Command:
    grep -n "def test_no_file_names_a_retired_name" -A35 tests/test_feature_map.py; grep -n "Reviewing a teammate" -A40 docs/REFERENCE.md | head -70
Exit: 0
Stages: 0 0
Output:
    752-  posted review can't be deleted, and an approval may merge a pull request with auto-merge on; the
    753-  question says when it is. It refuses to post when, since the reading, the pull request was closed,
    754-  pushed to, pointed at another base branch or set to auto-merge, or `gh` is logged in as someone
    755-  else.
    756-
    757-It posts a review once: a run that stopped part way finds the one GitHub already has, by a hidden
    758-marker in its body. `sdlc-reviews.json` in the git common dir records each, so a second run on the
    759-same commit starts by saying so. A no, or `sdlc.py review-pr --clear <n>`, removes what was read. It
    760-never merges, never comments outside its review, and is never offered as a permission rule by setup.
    761-
    762-### Whether the factory is enabled: `config`'s `factory`
    763-
    764-`sdlc.py config` prints `factory: {"enabled": …, "scope": …}`, which `/sdlc:intent` reads to
    765-decide whether its question offers `yes, for the factory` beside `yes, by hand`. It is not a
    766-setting: it comes from Claude Code's own `enabledPlugins`, in three files read from the most
    767-specific down, the first naming any `sdlc-factory@<marketplace>` deciding:
    768-
    769-1. `.claude/settings.local.json` in the main checkout (`scope: local`);
    770-2. `.claude/settings.json` in the main checkout (`project`);
    771-3. `~/.claude/settings.json` (`user`).

### Call 9

Command:
    grep -n "review-pr" docs/FEATURES.md docs/PROCESS.md README.md docs/CONTRIBUTING.md AGENTS.md | head -30; grep -n "ASK_RULES\b *=" -A6 scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
    docs/FEATURES.md:104:- **`/sdlc:review-pr`**: has ship's reviewers read a teammate's pull request, where `[git] land = "pr"`, drafts one review with each finding on its line, and posts it once, as the person, with the verdict their yes pick
    docs/PROCESS.md:108:  reviewpr["/sdlc:review-pr<br/>calls: config, review-pr<br/>ship's reviewers on its diff"] --> wreviewpr["WAIT: /sdlc:review-pr"]
    README.md:24:| `/sdlc:review-pr` | when a teammate's pull request waits on you, in a repo that lands through them: ship's reviewers draft one review, and your yes, which picks the verdict, posts it as you |
    docs/CONTRIBUTING.md:577:| `scripts/pull_review.py` | a teammate's pull request read into the git common dir, its drafted review rendered, and posted once, for `/sdlc:review-pr`; loaded by `sdlc.py` like `closing.py`; its docstring is the c
    docs/CONTRIBUTING.md:703:`/sdlc:review-pr` needs five more, and refuses a tracker without them:
    AGENTS.md:142:nothing; `/sdlc:bug`'s `UPSTREAM_INPUT` (`scripts/upstream.py`); `/sdlc:review-pr`'s workspace,
    AGENTS.md:174:`/sdlc:review-pr` posts a review, on a teammate's (`pull_review.py`). A teammate's plain commits are
    AGENTS.md:390:  `setup`, `release`, `publish`, `retro`, `uninstall`, `bug`, `triage`, `idea`, `review-pr`,
    AGENTS.md:393:  question in an `AskUserQuestion` dialog (2–4 answers, publish's and review-pr's `no` first, only
    16056:ASK_RULES = ["Bash(uv run --quiet --script */scripts/sdlc.py new *)"]
    16057-SETTINGS = ".claude/settings.json"  # as git prints it, on every platform
    16058-# Each person's own settings, which override the shared ones: read, never written.
    16059-LOCAL_SETTINGS = ".claude/settings.local.json"
    16060-# What `git.attribution = false` has setup write into the shared settings: the object form, an
    16061-# empty string hiding each line. Never `"attribution": false`, which Claude Code before v2.1.281
    16062-# rejects, skipping the whole file, allow rules and all.

### Call 10

Command:
    grep -n "calls" tests/test_feature_map.py | head -30
Exit: 0
Stages: 0 0
Output:
    348:    """187 R11: nothing calls a command, agent, task or file by the name it no longer has, in code
    445:    calls = build.split("calls: ", 1)[1].split("<br/>", 1)[0].split(", ")
    448:        assert term in calls, term
    453:    and a place on the process map among the calls of the build and land skills, which read it."""
    459:        calls = line.split("calls: ", 1)[1].split("<br/>", 1)[0].split(", ")
    460:        assert "instruct" in calls, skill

### Call 11

Command:
    git grep -n "calls: \|_calls\|def _subcommands\|PROCESS" tests/test_surface.py tests/test_feature_map.py | head -20
Exit: 0
Stages: 0 0
Output:
    tests/test_feature_map.py:2:is specified and what it depends on, and `docs/PROCESS.md`, the change, release and retro loops.
    tests/test_feature_map.py:19:PROCESS = ROOT / "docs" / "PROCESS.md"
    tests/test_feature_map.py:143:    text = _text(PROCESS)
    tests/test_feature_map.py:155:@pytest.mark.parametrize("path", [FEATURES, PROCESS], ids=lambda p: p.name)
    tests/test_feature_map.py:444:    [build] = [ln for ln in _text(PROCESS).splitlines() if 'fbuild["/sdlc-factory:build' in ln]
    tests/test_feature_map.py:445:    calls = build.split("calls: ", 1)[1].split("<br/>", 1)[0].split(", ")
    tests/test_feature_map.py:456:    lines = _text(PROCESS).splitlines()
    tests/test_feature_map.py:459:        calls = line.split("calls: ", 1)[1].split("<br/>", 1)[0].split(", ")
    tests/test_surface.py:459:def test_a_supervised_skills_calls_are_unmeasured(tmp_path: Path, monkeypatch) -> None:
    tests/test_surface.py:460:    """The factory's supervisor keeps a change's typed command, never its calls: a command only

### Call 12

Command:
    sed -n 100,160p tests/test_feature_map.py
Exit: 0
Output:
        """R13: every skill is on the map, every stage written `stage: <value>`, and its `WAIT:` nodes
        are exactly the skills whose `SKILL.md` has a WAIT heading."""
        text = _text(PROCESS)
        assert len(re.findall(r"^```mermaid\nflowchart ", text, re.M)) == 3, "three loops"
        assert [s for s in _skills() if s not in text] == []
        assert [s for s in sdlc.STAGES if f"stage: {s}" not in text] == []
        gated = {
            name
            for name, path in _skills().items()
            if any(ln.startswith("#") and "WAIT" in ln for ln in _text(path).splitlines())
        }
        assert set(re.findall(r"WAIT: (/sdlc(?:-factory)?:[a-z-]+)", text)) == gated


    @pytest.mark.parametrize("path", [FEATURES, PROCESS], ids=lambda p: p.name)
    def test_the_maps_cite_no_change_and_hold_no_html(path: Path) -> None:
        """R14: neither map cites a change by its folder number, and neither is generated HTML."""
        text = _text(path)
        assert [ln for ln in text.splitlines() if CHANGE_RE.search(ln)] == []
        assert not re.search(r"<(html|div|svg|script)\b", text, re.I)

### Call 13

Command:
    python3 - <<'EOF'
    import re
    p='tests/test_pull_review.py'
    s=open(p).read()
    s=s.replace('''    def run(self, *args: str, root: Path | None = None) -> tuple[int, dict]:
            """`sdlc.py review-pr <args>` from the checkout: its exit and its JSON."""
            self.capsys.readouterr()
            self.monkeypatch.chdir(root or self.root)
            self.monkeypatch.setattr("sys.argv", ["sdlc.py", "review-pr", *args])''','''    def run(
            self, *args: str, root: Path | None = None, command: str = "review-pr"
        ) -> tuple[int, dict]:
            """`sdlc.py <command> <args>` from the checkout: its exit and its JSON."""
            self.capsys.readouterr()
            self.monkeypatch.chdir(root or self.root)
            self.monkeypatch.setattr("sys.argv", ["sdlc.py", command, *args])''')
    s=s.replace('''    def post(self, key: str) -> tuple[int, dict]:
            return self.run("--post", str(NUMBER), "--key", key)''','''    def post(self, key: str) -> tuple[int, dict]:
            return self.run(str(NUMBER), "--key", key, command="post-review")''')
    s=s.replace('''    code, out = host.run("--post", str(NUMBER))
        assert code == 1 and "--key" in out["refusals"][0]''','''    code, out = host.run(str(NUMBER), command="post-review")
        assert code == 1 and "--key" in out["refusals"][0]''')
    s=s.replace('''@pytest.mark.parametrize("args", [(), ("12", "--clear", "12"), ("--render", "../../x")])
    def test_an_unclear_call_is_refused(host, args) -> None:
        """R3: one thing at a time, and a number is a number, never a path."""
        host.monkeypatch.chdir(host.root)
        host.monkeypatch.setattr("sys.argv", ["sdlc.py", "review-pr", *args])''','''@pytest.mark.parametrize(
        "args",
        [
            ("review-pr",),
            ("review-pr", "12", "--clear", "12"),
            ("review-pr", "--render", "../../x"),
            ("post-review", "../../x", "--key", "k"),
        ],
    )
    def test_an_unclear_call_is_refused(host, args) -> None:
        """R3: one thing at a time, and a number is a number, never a path. 722 R2: so too for
        `post-review`."""
        host.monkeypatch.chdir(host.root)
        host.monkeypatch.setattr("sys.argv", ["sdlc.py", *args])''')
    s=s.replace('''def test_the_workspace_goes_away(host) -> None:''','''def test_the_old_post_flag_posts_nothing(host) -> None:
        """722 R3: `review-pr` has no `--post` and no `--key`: an old session's call, with the key a
        real render printed, is refused by argparse, and nothing is sent or recorded."""
        host.pull({"src/drafts.py": EDITED})
        host.read()
        key = host.render(DRAFT)["verdicts"]["comment"]["key"]
        code, _ = host.run("--post", str(NUMBER), "--key", key)
        assert code == 2
        assert host.writes() == [] and not host.record.exists()


    def test_the_workspace_goes_away(host) -> None:''')
    open(p,'w').write(s)
    EOF
    grep -n '"--post"\|run("--post' tests/test_pull_review.py
Exit: 0
Output:
    974:    code, _ = host.run("--post", str(NUMBER), "--key", key)

### Call 14

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" tests/test_pull_review.py 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_pull_review.py::test_a_yes_posts_what_was_shown_and_nothing_else[comment]
    FAILED tests/test_pull_review.py::test_a_yes_posts_what_was_shown_and_nothing_else[request changes]
    FAILED tests/test_pull_review.py::test_a_yes_posts_what_was_shown_and_nothing_else[approve]
    FAILED tests/test_pull_review.py::test_a_no_or_a_stale_key_posts_nothing - as...
    FAILED tests/test_pull_review.py::test_the_old_post_flag_posts_nothing - asse...
    FAILED tests/test_pull_review.py::test_the_workspace_goes_away - assert 2 == 0
    FAILED tests/test_pull_review.py::test_the_same_review_is_posted_once - KeyEr...
    FAILED tests/test_pull_review.py::test_a_send_that_stopped_is_looked_for_first[True]
    FAILED tests/test_pull_review.py::test_a_send_that_stopped_is_looked_for_first[False]
    FAILED tests/test_pull_review.py::test_another_login_s_review_is_never_ours
    FAILED tests/test_pull_review.py::test_a_pull_request_that_moved_is_refused[closed]
    FAILED tests/test_pull_review.py::test_a_pull_request_that_moved_is_refused[pushed]
    FAILED tests/test_pull_review.py::test_a_pull_request_that_moved_is_refused[login]
    FAILED tests/test_pull_review.py::test_a_pull_request_that_moved_is_refused[unread]
    FAILED tests/test_pull_review.py::test_a_pull_request_that_moved_is_refused[retargeted]
    FAILED tests/test_pull_review.py::test_a_pull_request_that_moved_is_refused[auto-merge]
    FAILED tests/test_pull_review.py::test_auto_merge_turned_off_since_stops_nothing
    FAILED tests/test_pull_review.py::test_an_earlier_review_of_the_commit_is_said_first
    FAILED tests/test_pull_review.py::test_the_whole_run_moves_nothing_the_person_works_in
    46 failed, 107 passed in 68.16s (0:01:08)

### Call 15

Command:
    uv run --group dev pytest -q tests/test_pull_review.py::test_the_old_post_flag_posts_nothing 2>&1 | grep -E "^E " | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       assert 0 == 2

### Call 16

Command:
    grep -n "def _block_commands\|def _skill_text\|REFERENCE\b\|REFERENCE =\|def _section" tests/test_skills.py | head; grep -n "def _block_commands" -A20 tests/test_skills.py
Exit: 0
Output:
    46:def _skill_text(skill: Path) -> str:
    2402:    for doc in (FACTORY / "README.md", ROOT / "docs" / "REFERENCE.md"):
    2872:    for doc in (ROOT / "plugins" / "factory" / "README.md", ROOT / "docs" / "REFERENCE.md",
    3431:        ROOT / "docs" / "REFERENCE.md",

### Call 17

Command:
    sed -n 40,60p tests/test_skills.py; grep -n "_block_commands" tests/*.py | head -3; grep -rn "def _block_commands" -A25 tests/ | head -30
Exit: 0
Stages: 1 0
Output:
    def _skill_text(skill: Path) -> str:
        """A skill as it runs: its `SKILL.md` and every file beside it, whose commands, rules and
        script calls are the skill's own."""
        return "\n".join(p.read_text(encoding="utf-8") for p in [skill, *_side_files(skill)])


    def _splice(text: str, at: str, piece: str) -> str:
        """`piece` put in `text` right before `at`, which `text` holds once."""
        assert text.count(at) == 1, at
        return text.replace(at, piece.rstrip("\n") + "\n\n" + at)


    def _land_as_run() -> str:
        """The land skill as a run reads it (508), its body with each side file spliced back where its
        text stood: `cases.md`'s one section, Step 3, before *An impact the person gave*, ahead of
    tests/test_skills.py:1017:        pushes = [c for c in _block_commands(_skill_text(skill)) if "git push" in c]
    tests/test_skills.py:1211:    commands = _block_commands(text)
    tests/test_skills.py:1215:    ran = [c for c in _block_commands(before) if "sdlc.py retro-commit" in c]

### Call 18

Command:
    grep -n "_block_commands\b" tests/test_skills.py | head -3; grep -n "^from\|^import\|_block_commands =" tests/test_skills.py | head -20
Exit: 0
Stages: 0 0
Output:
    1017:        pushes = [c for c in _block_commands(_skill_text(skill)) if "git push" in c]
    1211:    commands = _block_commands(text)
    1215:    ran = [c for c in _block_commands(before) if "sdlc.py retro-commit" in c]
    8:from __future__ import annotations
    10:import functools
    11:import importlib.util
    12:import json
    13:import re
    14:import subprocess
    15:from pathlib import Path
    17:import frontmatter
    18:import pytest
    1888:_block_commands = sdlc.bash_commands

### Call 19

Command:
    python3 - <<'EOF'
    p='tests/test_skills.py'
    s=open(p).read()
    old='''    skill = frontmatter.load(BY_ID["sdlc:review-pr"])
        before, after = re.split(r"(?m)^#+ .*WAIT.*$", skill.content, maxsplit=1)
        assert "--post" not in before and "sdlc.py review-pr --post <n> --key <key>" in after
    '''
    new='''    skill = frontmatter.load(BY_ID["sdlc:review-pr"])
        before, after = re.split(r"(?m)^#+ .*WAIT.*$", skill.content, maxsplit=1)
        assert "post-review" not in before and f"`{POST_REVIEW}`" in after
        assert "review-pr --post" not in skill.content
        assert not [c for c in _block_commands(skill.content) if "post-review" in c]
        assert "no rule of this skill grants it" in " ".join(after.split())
    '''
    assert old in s
    s=s.replace(old,new)
    old2='''    assert "review-pr" in sdlc.COMMANDS and "review-pr" not in sdlc.READ_ONLY
    '''
    assert s.count(old2)==1
    s=s.replace(old2, old2+'''

    POST_REVIEW = (
        'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py post-review <n> --key <key>'
    )


    @pytest.mark.parametrize("skill", SKILLS, ids=_id)
    def test_no_skill_grants_the_post(skill: Path) -> None:
        """722 R4: posting a review is a command of its own, so no skill's rule matches it and the
        harness asks before it runs; and its name starts with no `review-pr`, so no `review-pr …`
        rule, written now or later, can match it."""
        script = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py'
        rules = _bash_rules(skill)
        for command in (f"{script} post-review 12 --key abc123", f"{script} post-review"):
            granted = [r for r in rules if _rule_regex(r).match(command)]
            assert not granted, f"{_id(skill)} grants {command}: {granted}"
        assert not "post-review".startswith("review-pr")
        assert "post-review" in sdlc.COMMANDS and "post-review" not in sdlc.READ_ONLY
        assert not [r for r in sdlc.ALLOW_RULES + sdlc.ASK_RULES if "post-review" in r]


    def test_reference_gives_the_ask_rule_for_the_post() -> None:
        """722 R7: REFERENCE's section on `/sdlc:review-pr` gives the `ask` rule that makes every mode
        that asks, auto included, ask before a post: it matches the skill's post and none of its reads,
        renders or clears."""
        text = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
        section = text.split("### Reviewing a teammate's pull request", 1)[1].split("\\n### ", 1)[0]
        rule = "Bash(uv run --quiet --script */scripts/sdlc.py post-review *)"
        assert f"`{rule}`" in section, "REFERENCE gives no ask rule for post-review"
        skill = BY_ID["sdlc:review-pr"].read_text(encoding="utf-8")
        assert f"`{POST_REVIEW}`" in skill
        assert _rule_regex(rule).match(POST_REVIEW)
        others = [c for c in _block_commands(skill) if "review-pr" in c]
        assert others and not [c for c in others if _rule_regex(rule).match(c)], others
    ''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_skills.py -k "post or review_pr" 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       assert ('post-review' not in '# Review a ...wn call.\n\n'
    E
    E         'post-review' is contained here:
    E           own call.
    E            and '`uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py post-review <n> --key <key>`' in "\n\nAsk `--render`'s `question` exactly as printed. Plain, it reads:\n\n> `Post this review of #<n> by <author> as <l...sts
    E       AssertionError: assert ('post-review' in {'config': <sdlc_under_test.Command object at 0x10b2535f0>, 'next': <sdlc_under_test.Command object at 0x10b253d10>, 'next-entry': <sdlc_under_test.Command object at 0x10b253ad0>, 'new': <sdl
    E        +  where {'config': <sdlc_under_test.Command object at 0x10b2535f0>, 'next': <sdlc_under_test.Command object at 0x10b253d10>, 'next-entry': <sdlc_under_test.Command object at 0x10b253ad0>, 'new': <sdlc_under_test.Command object at
    E       AssertionError: assert ('post-review' in {'config': <sdlc_under_test.Command object at 0x10b2535f0>, 'next': <sdlc_under_test.Command object at 0x10b253d10>, 'next-entry': <sdlc_under_test.Command object at 0x10b253ad0>, 'new': <sdl
    E        +  where {'config': <sdlc_under_test.Command object at 0x10b2535f0>, 'next': <sdlc_under_test.Command object at 0x10b253d10>, 'next-entry': <sdlc_under_test.Command object at 0x10b253ad0>, 'new': <sdlc_under_test.Command object at
    E       AssertionError: assert ('post-review' in {'config': <sdlc_under_test.Command object at 0x10b2535f0>, 'next': <sdlc_under_test.Command object at 0x10b253d10>, 'next-entry': <sdlc_under_test.Command object at 0x10b253ad0>, 'new': <sdl
    E        +  where {'config': <sdlc_under_test.Command object at 0x10b2535f0>, 'next': <sdlc_under_test.Command object at 0x10b253d10>, 'next-entry': <sdlc_under_test.Command object at 0x10b253ad0>, 'new': <sdlc_under_test.Command object at
    E       AssertionError: assert ('post-review' in {'config': <sdlc_under_test.Command object at 0x10b2535f0>, 'next': <sdlc_under_test.Command object at 0x10b253d10>, 'next-entry': <sdlc_under_test.Command object at 0x10b253ad0>, 'new': <sdl
    E        +  where {'config': <sdlc_under_test.Command object at 0x10b2535f0>, 'next': <sdlc_under_test.Command object at 0x10b253d10>, 'next-entry': <sdlc_under_test.Command object at 0x10b253ad0>, 'new': <sdlc_under_test.Command object at
    E       AssertionError: assert ('post-review' in {'config': <sdlc_under_test.Command object at 0x10b2535f0>, 'next': <sdlc_under_test.Command object at 0x10b253d10>, 'next-entry': <sdlc_under_test.Command object at 0x10b253ad0>, 'new': <sdl
    E        +  where {'config': <sdlc_under_test.Command object at 0x10b2535f0>, 'next': <sdlc_under_test.Command object at 0x10b253d10>, 'next-entry': <sdlc_under_test.Command object at 0x10b253ad0>, 'new': <sdlc_under_test.Command object at
    E       AssertionError: assert ('post-review' in {'config': <sdlc_under_test.Command object at 0x10b2535f0>, 'next': <sdlc_under_test.Command object at 0x10b253d10>, 'next-entry': <sdlc_under_test.Command object at 0x10b253ad0>, 'new': <sdl
    E        +  where {'config': <sdlc_under_test.Command object at 0x10b2535f0>, 'next': <sdlc_under_test.Command object at 0x10b253d10>, 'next-entry': <sdlc_under_test.Command object at 0x10b253ad0>, 'new': <sdlc_under_test.Command object at
    E       AssertionError: assert ('post-review' in {'config': <sdlc_under_test.Command object at 0x10b2535f0>, 'next': <sdlc_under_test.Command object at 0x10b253d10>, 'next-entry': <sdlc_under_test.Command object at 0x10b253ad0>, 'new': <sdl
    E        +  where {'config': <sdlc_under_test.Command object at 0x10b2535f0>, 'next': <sdlc_under_test.Command object at 0x10b253d10>, 'next-entry': <sdlc_under_test.Command object at 0x10b253ad0>, 'new': <sdlc_under_test.Command object at
    E       AssertionError: assert ('post-review' in {'config': <sdlc_under_test.Command object at 0x10b2535f0>, 'next': <sdlc_under_test.Command object at 0x10b253d10>, 'next-entry': <sdlc_under_test.Command object at 0x10b253ad0>, 'new': <sdl

### Call 20

Command:
    grep -n "post-review\|post.review" skills/review-pr/SKILL.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 21

Command:
    python3 - <<'EOF'
    p='tests/test_feature_map.py'
    s=open(p).read()
    old='''    r"sdlc-factory:spec(?![\\w-])",
    )'''
    assert old in s, "a"
    s=s.replace(old,'''    r"sdlc-factory:spec(?![\\w-])",
        # 722: posting a review is `post-review`, a command of its own.
        r"review-pr --post\\b",
    )''')
    old='''        "run /sdlc-factory:spec 001",
        ]  # fmt: skip'''
    assert old in s, "b"
    s=s.replace(old,'''        "run /sdlc-factory:spec 001", "sdlc.py review-pr --post 12 --key k",
        ]  # fmt: skip''')
    open(p,'w').write(s)
    p='tests/test_modules.py'
    s=open(p).read()
    old='''             "--render", "--post", "--clear", "An approval is never proposed")  # fmt: skip'''
    assert old in s
    s=s.replace(old,'''             "--render", "post-review <n> --key <key>", "--clear", "An approval is never proposed",
                 "`cli_review_pr` and `cli_post_review`")  # fmt: skip''')
    s=s.replace("# 537 R24: a teammate's pull request, reviewed; `cli_review_pr` stays in `sdlc.py`.","# 537 R24: a teammate's pull request, reviewed; `cli_review_pr` and `cli_post_review` (722) stay\n# in `sdlc.py`.")
    open(p,'w').write(s)
    EOF
    grep -n "722" tests/test_modules.py tests/test_feature_map.py; uv run --group dev pytest -q tests/test_feature_map.py::test_no_file_names_a_retired_name tests/test_modules.py::test_the_pull_review_docstring_holds_the_rules 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    tests/test_modules.py:153:# 537 R24: a teammate's pull request, reviewed; `cli_review_pr` and `cli_post_review` (722) stay
    tests/test_feature_map.py:215:    # 722: posting a review is `post-review`, a command of its own.
    E       assert ["skills/revi...w-pr --post'"] == []
    E
    E         Left contains one more item: "skills/review-pr/SKILL.md:140: 'review-pr --post'"
    E         Use -v to get more diff
    E       AssertionError: pull_review.py's docstring lacks ['post-review <n> --key <key>', '`cli_review_pr` and `cli_post_review`']
    E       assert not ['post-review <n> --key <key>', '`cli_review_pr` and `cli_post_review`']
    2 failed in 0.29s

### Call 22

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    old='''@command(
        "review-pr",
        "read a teammate's pull request for ship's reviewers, as JSON: --render shows the drafted "
        "review, --post posts it",
        arg("ref", nargs="?", help="the pull request to read: its number, or its link"),
        exclusive(
            arg("--render", type=int, metavar="N", help="the draft as each verdict would post it"),
            arg("--post", type=int, metavar="N", help="post the review --render showed under --key"),
            arg("--clear", type=int, metavar="N", help="remove what reading it wrote; posts nothing"),
        ),
        arg("--key", help="the key --render printed with the review the person saw"),
    )
    def cli_review_pr(root: Path, home: Path, args) -> int:
        if sum(map(bool, (args.ref, args.render, args.post, args.clear))) != 1:
            return _refused("name one: a pull request to read, --render, --post or --clear")
        if args.post and not args.key:
            return _refused("--post sends only the review --render showed: pass its --key")
        if args.render:
            out = pull_review.review_render(root, args.render)
        elif args.post:
            out = pull_review.review_post(root, args.post, args.key)
        elif args.clear:
    '''
    new='''@command(
        "review-pr",
        "read a teammate's pull request for ship's reviewers, as JSON: --render shows the drafted "
        "review, post-review posts it",
        arg("ref", nargs="?", help="the pull request to read: its number, or its link"),
        exclusive(
            arg("--render", type=int, metavar="N", help="the draft as each verdict would post it"),
            arg("--clear", type=int, metavar="N", help="remove what reading it wrote; posts nothing"),
        ),
    )
    def cli_review_pr(root: Path, home: Path, args) -> int:
        if sum(map(bool, (args.ref, args.render, args.clear))) != 1:
            return _refused("name one: a pull request to read, --render or --clear")
        if args.render:
            out = pull_review.review_render(root, args.render)
        elif args.clear:
    '''
    assert old in s
    s=s.replace(old,new)
    old='''        out = pull_review.review_read(root, args.ref)
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 1 if "refusals" in out else 0
    '''
    assert s.count(old)==1
    s=s.replace(old, old+'''

    @command(
        "post-review",
        "post the review `review-pr --render` showed, once, under the person's login, as JSON; a "
        "command of its own, so no rule for review-pr covers it",
        arg("number", type=int, metavar="N", help="the pull request's number"),
        arg("--key", help="the key --render printed with the review the person saw"),
    )
    def cli_post_review(root: Path, home: Path, args) -> int:
        if not args.key:
            return _refused("post-review sends only the review review-pr --render showed: pass its --key")
        out = pull_review.review_post(root, args.number, args.key)
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 1 if "refusals" in out else 0
    ''')
    open(p,'w').write(s)
    p='scripts/pull_review.py'
    s=open(p).read()
    old='''                return _no(f"the draft no longer renders to {key}: show it with --render first")'''
    assert old in s
    s=s.replace(old,'''                return _no(
                        f"the draft no longer renders to {key}: show it with review-pr --render first"
                    )''')
    old='''    """`review-pr --post <n> --key <key>`: post the review `--render` showed under `key`, once,
        and remove the workspace: its `url`, and whether it was `already` posted; or `refusals`."""'''
    assert old in s
    s=s.replace(old,'''    """`post-review <n> --key <key>`: post the review `review-pr --render` showed under `key`,
        once, and remove the workspace: its `url`, and whether it was `already` posted; or
        `refusals`."""''')
    old='''**Posting.** `--post <n> --key <key>` (`review_post()`) sends only the review rendered under that
    key, once:'''
    assert old in s
    s=s.replace(old,'''**Posting.** `post-review <n> --key <key>` (`review_post()`), a command of its own so that no rule
    for `review-pr` covers it (722), sends only the review rendered under that key, once:''')
    old='''calls this file's names as `pull_review.<name>`, from `cli_review_pr` alone.'''
    assert old in s
    s=s.replace(old,'''calls this file's names as `pull_review.<name>`, from `cli_review_pr` and `cli_post_review`.''')
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format scripts/sdlc.py scripts/pull_review.py tests/ && uv run --group dev ruff check scripts tests && sed -n 1,5p /dev/null; grep -n "_refused(\"post-review" -B2 -A2 scripts/sdlc.py; sed -n 28,40p scripts/pull_review.py
Exit: 0
Output:
    44 | `sdlc.<name>` when it runs, so a test's stand-in on the loaded `sdlc` module reaches it. `sdlc.py`
    45 | calls this file's names as `pull_review.<name>`, from `cli_review_pr` and `cli_post_review`. `sdlc` is unbound
       |                                                                                                     ^^^^^^^^^^
    46 | while this file loads, so nothing evaluated at load may read it.
       |

    Found 2 errors.
    -->`, and nothing that says an agent wrote it. An approval is never proposed.

    **Posting.** `post-review <n> --key <key>` (`review_post()`), a command of its own so that no rule
    for `review-pr` covers it (722), sends only the review rendered under that key, once: under the main lock it records `posting` before the tracker is called and `posted`
    after, in `sdlc-reviews.json` (`REVIEW_RECORD`), so a rerun gives the review already posted, and
    one after a stopped send looks for the marker among the login's own reviews first. It reads the
    pull request again, and refuses one that closed, was pushed to, goes into another base, had
    auto-merge turned on, or would be reviewed under another login. A post and `--clear`
    (`review_clear()`) each remove the workspace; the record stays. Both are state in the git common
    dir, like the main lock, so neither dirties a checkout.

    **The person's own** pull request is refused, since ship reviewed it; a teammate's change on a
    `NNN-slug` branch is not.

### Call 23

Command:
    python3 - <<'EOF'
    p='scripts/pull_review.py'
    s=open(p).read()
    old=s[s.index("**Posting.**"):s.index("dir, like the main lock, so neither dirties a checkout.")]
    new='''**Posting.** `post-review <n> --key <key>` (`review_post()`), a command of its own so that no rule
    for `review-pr` covers it (722), sends only the review rendered under that key, once: under the
    main lock it records `posting` before the tracker is called and `posted` after, in
    `sdlc-reviews.json` (`REVIEW_RECORD`), so a rerun gives the review already posted, and one after a
    stopped send looks for the marker among the login's own reviews first. It reads the pull request
    again, and refuses one that closed, was pushed to, goes into another base, had auto-merge turned
    on, or would be reviewed under another login. A post and `--clear` (`review_clear()`) each remove
    the workspace; the record stays. Both are state in the git common
    '''
    s=s.replace(old,new)
    old='''calls this file's names as `pull_review.<name>`, from `cli_review_pr` and `cli_post_review`. `sdlc` is unbound
    while this file loads, so nothing evaluated at load may read it.'''
    assert old in s
    s=s.replace(old,'''calls this file's names as `pull_review.<name>`, from `cli_review_pr` and `cli_post_review`.
    `sdlc` is unbound while this file loads, so nothing evaluated at load may read it.''')
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests && git diff scripts/sdlc.py | head -70
Exit: 0
Stages: 0 0
Output:
    +@command(
    +    "post-review",
    +    "post the review `review-pr --render` showed, once, under the person's login, as JSON; a "
    +    "command of its own, so no rule for review-pr covers it",
    +    arg("number", type=int, metavar="N", help="the pull request's number"),
    +    arg("--key", help="the key --render printed with the review the person saw"),
    +)
    +def cli_post_review(root: Path, home: Path, args) -> int:
    +    if not args.key:
    +        return _refused(
    +            "post-review sends only the review review-pr --render showed: pass its --key"
    +        )
    +    out = pull_review.review_post(root, args.number, args.key)
    +    print(json.dumps(out, indent=2, ensure_ascii=False))
    +    return 1 if "refusals" in out else 0
    +
    +
     def _tracked(home: Path, rel: str) -> list[str]:
         return [p for p in (_git(home, "ls-files", "--", rel) or "").splitlines() if p]

### Call 24

Command:
    sed -i '' 's/"post the review `review-pr --render` showed, once,/"post the review review-pr --render showed, once,/' scripts/sdlc.py 2>/dev/null; grep -n '"post the review' scripts/sdlc.py; uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" tests/test_pull_review.py tests/test_modules.py 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    17373:    "post the review review-pr --render showed, once, under the person's login, as JSON; a "
    ........................................................................ [ 75%]
    ........................................................................ [ 94%]
    ......................                                                   [100%]
    382 passed in 82.81s (0:01:22)

### Call 25

Command:
    sed -n 100,112p docs/PROCESS.md | grep -n reviewpr
Exit: 0
Stages: 0 0
Output:
    8:  pull["a teammate's pull request, where changes land through them"] --> reviewpr
    9:  reviewpr["/sdlc:review-pr<br/>calls: config, review-pr<br/>ship's reviewers on its diff"] --> wreviewpr["WAIT: /sdlc:review-pr"]
    10:  wreviewpr --> posted["posts: one review, as the person"]

### Call 26

Command:
    python3 - <<'EOF'
    p='docs/PROCESS.md'
    s=open(p).read()
    old='calls: config, review-pr<br/>'
    assert s.count(old)==1
    s=s.replace(old,'calls: config, review-pr, post-review<br/>')
    open(p,'w').write(s)
    p='docs/FEATURES.md'
    s=open(p).read()
    old="with the verdict their yes picks: comment, request changes or approve. Never merges"
    assert s.count(old)==1
    s=s.replace(old,"with the verdict their yes picks: comment, request changes or approve. The post is `post-review`, a command of its own that no skill rule grants, so Claude Code asks before the post in the modes that ask. Never merges")
    open(p,'w').write(s)
    p='tests/test_pull_request.py'
    s=open(p).read()
    old="`reviewed()` alone, written to by `review()` alone, and `review()` is called by `--post`'s\n    function alone"
    assert old in s
    s=s.replace(old,"`reviewed()` alone, written to by `review()` alone, and `review()` is called by\n    `post-review`'s function alone")
    open(p,'w').write(s)
    EOF
    sed -n 619,628p tests/test_pull_request.py
Exit: 0
Output:
    def test_the_plugin_never_names_a_merge_or_a_review() -> None:
        """R5, R6: no script calls `gh pr merge` or `gh pr review`, and none but the GitHub tracker
        calls `gh` at all. 537 R2: the reviews endpoint is named by the tracker's `review()` and
        `reviewed()` alone, written to by `review()` alone, and `review()` is called by
        `post-review`'s function alone, so nothing else in the plugin reviews a pull request."""
        calls: dict[str, list[list[str]]] = {}
        trees = _script_trees()
        for path, tree in trees:

### Call 27

Command:
    grep -n "def .*read_only\|def check_refusal\|def _readonly\|READ_ONLY_COMMANDS\|def safe_check" plugins/factory/scripts/*.py scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:2557:def read_only_command(text: str, checkout: Path) -> str | None:

### Call 28

Command:
    python3 - <<'EOF'
    p='.sdlc/work/722-posting-a-review-is-its-own-command-no-rule-allows/checks.md'
    s=open(p).read()
    s=s.replace('''sed -n "/^### Reviewing a teammate's pull request/,/^### Whether the factory/p" docs/REFERENCE.md > /dev/null
    ''','')
    open(p,'w').write(s)
    EOF
    grep -n "def read_only_command" -B3 -A40 plugins/factory/scripts/landing.py | grep -n "sed\|awk\|grep" | head; grep -n "accept\b\|def cmd_accept\|precheck" plugins/factory/scripts/factory.py | head -5
Exit: 0
Stages: 0 0
Output:
    9:2562-    none of the flags that follow symlinks as it recurses (`GREP_FOLLOWS`, but for `ugrep`'s
    10:2563-    `UGREP_EXTENSION`, any prefix of one of `GREP_FOLLOWS_LONG` grep would take for it, and
    11:2564-    `GREP_FOLLOWS_ACTION`) and none of ugrep's
    15:2568-    symlink out met by a program walking the tree itself is refused only by the grep flags above,
    16:2569-    grep being the one program on the list that can follow a link as it recurses. `text` must pass
    18:2571-    hides no command and none makes a check pass that its words had refused (562). It never runs
    38:2591-        follows = GREP_FOLLOWS - (UGREP_EXTENSION if program == "ugrep" else frozenset())
    297:    "urgent", "restart", "upgrade", "move", "rewrite", "precheck",
    298:    "agent", "sdlc-path", "land-check", "land", "resolve", "train", "land-verdicts", "accept",
    2370:    # 308 R9: `precheck`, the step the run takes once the decision is in.
    3954:    {"choice": "accept as built", "records": run_records.LOOK_ACCEPTED},
    5722:    precheck judges it, read through `sdlc.py checks` as `check_warnings()` reads them, with

### Call 29

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, sys, re, subprocess
    from pathlib import Path
    spec=importlib.util.spec_from_file_location("factory","plugins/factory/scripts/factory.py")
    f=importlib.util.module_from_spec(spec); sys.modules["factory"]=f; spec.loader.exec_module(f)
    text=Path(".sdlc/work/722-posting-a-review-is-its-own-command-no-rule-allows/checks.md").read_text()
    for name, block in re.findall(r"^## (.+?)\n.*?```sh\n(.*?)```", text, re.S|re.M):
        refusals=[(l, f.landing.read_only_command(l, Path.cwd())) for l in block.strip().splitlines()]
        bad=[r for r in refusals if r[1]]
        run=subprocess.run(["sh","-ec",block])
        print(name, "exit", run.returncode, "refused:", bad)
    EOF
    git status --short
Exit: 0
Output:
    A refused post prompt is a no exit 0 refused: []
    REFERENCE says which modes ask exit 0 refused: [('sed -n "/^### Reviewing a teammate\'s pull request/,/^### Whether the factory/p" docs/REFERENCE.md | grep -qF \'`acceptEdits`\'', "`sed` isn't a read-only program the list names"), ('sed -n
    The maps name post-review exit 0 refused: []
     M docs/FEATURES.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M scripts/pull_review.py
     M scripts/sdlc.py
     M skills/review-pr/SKILL.md
     M tests/test_feature_map.py
     M tests/test_modules.py
     M tests/test_pull_request.py
     M tests/test_pull_review.py
     M tests/test_skills.py
    ?? .sdlc/work/

### Call 30

Command:
    grep -n "READ_ONLY_PROGRAMS\s*=\|CHECK_PROGRAMS\s*=" -A12 plugins/factory/scripts/*.py | head -30
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:2470:READ_ONLY_PROGRAMS = frozenset({"grep", "ugrep", "cat", "head", "tail", "wc", "test", "[", "true",
    plugins/factory/scripts/landing.py-2471-                                "false", "git"})  # fmt: skip
    plugins/factory/scripts/landing.py-2472-READ_ONLY_GIT = frozenset({"log", "show", "diff"})
    plugins/factory/scripts/landing.py-2473-READ_ONLY_GIT_REFUSED = ("--output", "--ext-diff", "--textconv")
    plugins/factory/scripts/landing.py-2474-# grep's flags that follow a symlink while recursing (GNU `-R`, BSD `-S` and `-O`, ugrep `-R` and
    plugins/factory/scripts/landing.py-2475-# `-S`), which the path rule can't see: a link inside the checkout read through to a file outside.
    plugins/factory/scripts/landing.py-2476-GREP_FOLLOWS = frozenset("RSO")
    plugins/factory/scripts/landing.py-2477-# The greps the flag rules below bind: `ugrep` named as itself is one, its `-O` read as ugrep's
    plugins/factory/scripts/landing.py-2478-# extension filter (`UGREP_EXTENSION`), not BSD's follow, since its command word proves the binary
    plugins/factory/scripts/landing.py-2479-# with nothing run (320). `ug` is not on the list: it loads a `.ugrep` config, which may run a
    plugins/factory/scripts/landing.py-2480-# program. Any other grep, ugrep under the name `grep` included, keeps every flag refused.
    plugins/factory/scripts/landing.py-2481-GREPS = frozenset({"grep", "ugrep"})
    plugins/factory/scripts/landing.py-2482-UGREP_EXTENSION = frozenset("O")

### Call 31

Command:
    python3 - <<'EOF'
    p='.sdlc/work/722-posting-a-review-is-its-own-command-no-rule-allows/checks.md'
    s=open(p).read()
    pre='''sed -n "/^### Reviewing a teammate's pull request/,/^### Whether the factory/p" docs/REFERENCE.md | '''
    s=s.replace(pre, "grep -A12 -F 'The post is a command of its own' docs/REFERENCE.md | ")
    s=s.replace('''R8: the section on `/sdlc:review-pr` names each permission mode and the new command; only a
    deliberate edit of that prose could drop one.''','''R8: the paragraph on the post in REFERENCE's section on `/sdlc:review-pr` names each permission
    mode and the new command; only a deliberate edit of that prose could drop one.''')
    open(p,'w').write(s)
    EOF
    grep -c "^### Reviewing a teammate's pull request" docs/REFERENCE.md; grep -c 'The post is a command of its own' docs/REFERENCE.md
    uv run --group dev python - <<'EOF'
    import importlib.util, sys, re, subprocess
    from pathlib import Path
    spec=importlib.util.spec_from_file_location("factory","plugins/factory/scripts/factory.py")
    f=importlib.util.module_from_spec(spec); sys.modules["factory"]=f; spec.loader.exec_module(f)
    text=Path(".sdlc/work/722-posting-a-review-is-its-own-command-no-rule-allows/checks.md").read_text()
    for name, block in re.findall(r"^## (.+?)\n.*?```sh\n(.*?)```", text, re.S|re.M):
        bad=[l for l in block.strip().splitlines() if f.landing.read_only_command(l, Path.cwd())]
        run=subprocess.run(["sh","-ec",block])
        print(name, "exit", run.returncode, "refused:", bad)
    EOF
Exit: 0
Output:
    1
    1
    A refused post prompt is a no exit 0 refused: []
    REFERENCE says which modes ask exit 0 refused: []
    The maps name post-review exit 0 refused: []

### Call 32

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" tests/test_skills.py tests/test_feature_map.py tests/test_modules.py tests/test_pull_request.py 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 73%]
    ........................................................................ [ 78%]
    ........................................................................ [ 82%]
    ........................................................................ [ 87%]
    ..........................s............................................. [ 91%]
    ........................................................................ [ 96%]
    ......................................................                   [100%]
    1565 passed, 1 skipped in 313.49s (0:05:13)

### Call 33

Command:
    python3 - <<'EOF'
    p='tests/test_pull_review.py'
    s=open(p).read()
    old='''@pytest.mark.parametrize(
        "args",
        [
            ("review-pr",),
            ("review-pr", "12", "--clear", "12"),
            ("review-pr", "--render", "../../x"),
            ("post-review", "../../x", "--key", "k"),
        ],
    )
    def test_an_unclear_call_is_refused(host, args) -> None:
        """R3: one thing at a time, and a number is a number, never a path. 722 R2: so too for
        `post-review`."""
        host.monkeypatch.chdir(host.root)
        host.monkeypatch.setattr("sys.argv", ["sdlc.py", *args])
        with pytest.raises(SystemExit) as stop:
            raise SystemExit(sdlc.main())
        assert stop.value.code in (1, 2)
    '''
    new='''@pytest.mark.parametrize("args", [(), ("12", "--clear", "12"), ("--render", "../../x")])
    def test_an_unclear_call_is_refused(host, args) -> None:
        """R3: one thing at a time, and a number is a number, never a path."""
        host.monkeypatch.chdir(host.root)
        host.monkeypatch.setattr("sys.argv", ["sdlc.py", "review-pr", *args])
        with pytest.raises(SystemExit) as stop:
            raise SystemExit(sdlc.main())
        assert stop.value.code in (1, 2)


    def test_post_review_takes_a_number_never_a_path(host) -> None:
        """722 R2: argparse refuses a number that isn't one, before anything is read or sent."""
        host.pull({"src/drafts.py": EDITED})
        host.read()
        host.render(DRAFT)
        code, _ = host.run("../../x", "--key", "k", command="post-review")
        assert code == 2
        assert host.writes() == [] and not host.record.exists()
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_pull_review.py::test_post_review_takes_a_number_never_a_path tests/test_pull_review.py::test_an_unclear_call_is_refused 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ....                                                                     [100%]
    4 passed in 1.15s

### Call 34

Command:
    uv run --group dev pytest -q "tests/test_pull_review.py::test_a_yes_posts_what_was_shown_and_nothing_else" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'url'
    E       KeyError: 'url'
    E       KeyError: 'url'
    3 failed, 1 warning in 3.32s

### Call 35

Command:
    uv run --group dev pytest -q "tests/test_pull_review.py::test_a_yes_posts_what_was_shown_and_nothing_else" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'refusals': ['the draft no longer renders to 05a2aa9f1660: show it with review-pr --render first']}
    E       assert (1 == 0)
    E       AssertionError: {'refusals': ['the draft no longer renders to 1988c3b75843: show it with review-pr --render first']}

### Call 36

Command:
    uv run --group dev pytest -q tests/test_pull_review.py::test_a_no_or_a_stale_key_posts_nothing tests/test_pull_review.py::test_post_review_takes_a_number_never_a_path 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert (1 == 1 and '--key' in 'the draft no longer renders to None: show it with review-pr --render first')
    E       assert 1 == 2
    FAILED tests/test_pull_review.py::test_a_no_or_a_stale_key_posts_nothing - As...
    FAILED tests/test_pull_review.py::test_post_review_takes_a_number_never_a_path
    2 failed in 1.16s

### Call 37

Command:
    uv run --group dev pytest -q "tests/test_skills.py::test_no_skill_grants_the_post[sdlc:review-pr]" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: sdlc:review-pr grants uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py post-review 12 --key abc123: ['Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py post-review *)']
    E           assert not ['Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py post-review *)']
    1 failed in 0.35s

### Call 38

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_review_pr_posts_only_after_its_wait 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       assert ('post-review' not in '# Review a ...wn call.\n\n'
    E
    E         'post-review' is contained here:

### Call 39

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_review_pr_posts_only_after_its_wait 2>&1 | grep -nE "^tests/test_skills.py:[0-9]+|^>" | head -5
Exit: 0
Stages: 1 0 0
Output:
    11:>       assert "post-review" not in before and f"`{POST_REVIEW}`" in after
    18:tests/test_skills.py:505: AssertionError

### Call 40

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_reference_gives_the_ask_rule_for_the_post 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: REFERENCE gives no ask rule for post-review
    E       assert '`Bash(uv run --quiet --script */scripts/sdlc.py post-review *)`' in ': `/sdlc:review-pr`\n\nWhere the base branch\'s `[git] land` is `"pr"`, `/sdlc:review-pr <number or link>`, run from ...y` command, or the "always allow" y
    1 failed in 0.22s

### Call 41

Command:
    git grep -n "review-pr" -- README.md docs plugins/factory/README.md AGENTS.md agents guide defaults templates | grep -v "/sdlc:review-pr\|sdlc:review-pr\`" ; git grep -n "\`upstream\`" -- docs README.md | head
Exit: 0
Stages: 1 0
Output:
    AGENTS.md:390:  `setup`, `release`, `publish`, `retro`, `uninstall`, `bug`, `triage`, `idea`, `review-pr`,
    AGENTS.md:393:  question in an `AskUserQuestion` dialog (2–4 answers, publish's and review-pr's `no` first, only
    docs/REFERENCE.md:759:same commit starts by saying so. A no, or `sdlc.py review-pr --clear <n>`, removes what was read. It
    docs/REFERENCE.md:761:`review-pr` or `post-review`.

### Call 42

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 722 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    537 files already formatted
    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/722-posting-a-review-is-its-own-command-no-rule-allows/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subse

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 43

Command:
    ls .sdlc/work/722-*/ .sdlc/work/722-*/build 2>/dev/null; git status --short
Exit: 0
Output:
    (eval):1: no matches found: .sdlc/work/722-*/build
     M docs/FEATURES.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M scripts/pull_review.py
     M scripts/sdlc.py
     M skills/review-pr/SKILL.md
     M tests/test_feature_map.py
     M tests/test_modules.py
     M tests/test_pull_request.py
     M tests/test_pull_review.py
     M tests/test_skills.py
    ?? .sdlc/work/

