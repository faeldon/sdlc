# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 68154964-926d-4297-a83e-515807256dfc
Task: build

### Call 1

Command:
    ls .sdlc/work/795-guide-file-names-the-process/ && cat .sdlc/work/795-guide-file-names-the-process/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Reading "leave one out" at the WAIT as the no.** Today that answer means "not this run" (a `direct` line left out is offered again). Making it permanent for one edit would change what the answer means.
    - **Leaving the wording to `drafts.md` for the model to compose.** The text would vary from run to run, no test could pin that it names the configured path or satisfies its own check, and uninstall couldn't find its lines.
    - **A template in `templates/`.** Templates are the shape of files the plugin writes. The passage is a few lines in the host's file, which the host overrides by rewording it in place.
    - **Naming `/sdlc-factory:build` when the factory is enabled.** Turning the factory off would make the guide false, and `/sdlc:intent` works either way.
    - **The subtraction: changing the `context` item instead of adding one.** `context` says whether a session gets any context. The passage says whether a session gets the rule. They are different answers, and current tests and status rely on

    ## Verification

    - `./check.sh`: ruff, the format check, `pytest --static`, the suite and both validates all green. In the suite, the new tests R1 to R10 name and `test_the_set_up_fixture_is_complete` pass, and no test is reported as collecting nothing.
    - `uv run --group dev pytest -q tests/test_readiness.py tests/test_setup_lifecycle.py tests/test_evals.py tests/test_factory_docs.py tests/test_feature_map.py -n auto --dist worksteal`: all pass.
    - `uv run --quiet --script scripts/sdlc.py readiness` in this repo: the `passage` item is `ok`, naming `AGENTS.md`.
    - `uv run --quiet --script scripts/sdlc.py accept` through `/sdlc:ship`: the four `checks.md` sections (R12 to R15) exit 0.
    - The person's, never a requirement's check:
      - `sdlc.py run-cases` for the setup cases. It is a paid run; the `set-up` fixture should still read as complete there.
      - One `/sdlc:setup` by hand in a scratch repo with an existing guide file, to see the Step 2 question and the diff. Then a second run after a no, to see that it isn't asked again.

    ?? .sdlc/work/
    332fcbe7 Close 784-unowned-pull-requests-in-status
    cf0ca39c Status and the board list open pull requests that no change owns
    196e7c39 Close 783-a-filed-entry-shows-at-once

### Call 2

Command:
    wc -l scripts/sdlc.py && grep -n "def cmd_readiness\|def setup_nudge\|def land_unchosen\|def direct_unchosen\|def _resolve_docs\|def _config_data\|def _apply_config\|^CONFIG_KEYS\|^BOOL_KEYS\|def uninstall_plan\|^MENTIONS_RE\|def setup_writable\|def drift_pending\|def load_config\|def _check_config\|must be true or false" scripts/*.py
Exit: 0
Output:
       18844 scripts/sdlc.py
    scripts/sdlc.py:272:CONFIG_KEYS: dict[str, dict[str, object]] = {
    scripts/sdlc.py:526:BOOL_KEYS = ("transcripts", "attribution", "close_cleanup_runs")
    scripts/sdlc.py:708:def load_config(root: Path) -> tuple[dict, list[str], bool]:
    scripts/sdlc.py:735:def _config_data(root: Path) -> tuple[dict | None, str | None]:
    scripts/sdlc.py:747:def _apply_config(cfg: dict, data: dict) -> list[str]:
    scripts/sdlc.py:811:                    warnings.append(f"{section}.{key} must be true or false")
    scripts/sdlc.py:867:def _resolve_docs(root: Path, cfg: dict, chosen: set[str]) -> dict:
    scripts/sdlc.py:16360:def land_unchosen(root: Path) -> bool:
    scripts/sdlc.py:16373:def direct_unchosen(root: Path) -> bool:
    scripts/sdlc.py:16442:def cmd_readiness(root: Path) -> int:
    scripts/sdlc.py:16729:MENTIONS_RE = re.compile(r"/sdlc:|\.sdlc/|(?<![\w.])work/")
    scripts/sdlc.py:16835:def setup_writable(home: Path, cfg: dict) -> set[str]:
    scripts/sdlc.py:17479:def drift_pending(found: dict) -> bool:
    scripts/sdlc.py:17495:def setup_nudge(root: Path) -> str | None:
    scripts/sdlc.py:17769:def uninstall_plan(root: Path) -> dict:

### Call 3

Command:
    sed -n 260,340p scripts/sdlc.py && echo ---- && sed -n 500,560p scripts/sdlc.py && echo ---- && sed -n 700,960p scripts/sdlc.py
Exit: 0
Output:
        that writes asks this before anything else, so nothing is half made on a branch that isn't
        there."""
        if not trunk and source.startswith(BASE_REFUSED):
            return f"git.base {source.removeprefix(BASE_REFUSED)}; set {TRUNK_KEY} to a branch's name"
        if not trunk:
            return f"no base branch: there is no main and origin/HEAD names none; set {TRUNK_KEY}"
        if _git(home, "rev-parse", "--verify", "-q", f"refs/heads/{trunk}") is None:
            return f"base branch {trunk!r} doesn't exist here (git.base, {source}); set {TRUNK_KEY}"
        return None


    def template_path(root: Path, name: str) -> tuple[Path, str]:
        """The template `new` scaffolds `name` from: the host's, else the plugin's."""
        host = root / HOST_DIR / "templates" / name
        return (host, "host") if host.is_file() else (TEMPLATE_DIR / name, "plugin")


    def register_path(work: Path) -> Path:
        """The register in this change folder, the one file every reader and writer names."""
        return work / INBOX

### Call 4

Command:
    sed -n 16340,16620p scripts/sdlc.py
Exit: 0
Output:
                "drift",
                "warn" if changed else "ok",
                f"{len(found['breaking'])} breaking, {len(found['refresh'])} doc(s) to refresh, "
                f"{len(found['report'])} to look at"
                if changed
                else "setup matches this plugin's defaults",
            )

        unset = [i["name"] for i in items if i["name"] in UNSET_IS_A_CHOICE and i["status"] != "ok"]
        # A repo tracked locally archives nowhere by its own answer: a warning, never a gap.
        chosen = {*unset, *(["archive"] if cfg["archive"]["target"] == "none" else [])}
        out = {
            "ready": all(i["status"] in ("ok", "n/a") for i in items if i["required"]),
            # Nothing for setup to draft: every item answered, and nothing the plugin changed under it.
            "complete": found is not None
            and all(i["status"] in ("ok", "n/a") or i["name"] in chosen for i in items)
            and not drift_pending(found),
            # The commands a repo usually sets, left unset, which a complete run lists.
            "unset": unset,
            # The refresh waiting on its pull request (554), which setup goes on with before anything.

### Call 5

Command:
    sed -n 16620,16660p scripts/sdlc.py && echo ---- && sed -n 16720,16900p scripts/sdlc.py && echo ---- && sed -n 17470,17540p scripts/sdlc.py && echo ---- && sed -n 17760,17860p scripts/sdlc.py
Exit: 0
Output:
                        "why": f"no record that setup added "
                        f"{WORKTREES_LINE}: remove the line yourself if it did",
                    }
                )
        plan["left"].append({"path": f"{work_rel(home)}/", "why": "the repo's record of its changes"})
        for rel in ISSUE_FORMS:
            if (home / rel).is_file():
                plan["left"].append({"path": rel, "why": "an issue form: the repo's once written"})
        if cfg["archive"]["target"] != "none":
            plan["left"].append(
                {
                    "path": f"{cfg['archive']['target']} issues",
                    "why": "the archive: nothing on the tracker is touched",
                }
            )
        mentions = []
        for rel in dict.fromkeys([cfg["docs"]["policy"], *cfg["docs"]["context"]]):
            path = home / rel if rel else None
            if path and path.is_file():
                for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):

### Call 6

Command:
    sed -n 17860,17880p scripts/sdlc.py; cat skills/setup/drafts.md; wc -l skills/setup/SKILL.md
Exit: 0
Output:
    With a `direct` line drafted and `pr_defaults`' `auto_merge.offer` not null:

    - **Step 4:** `offer` goes into `<commit>`, and the yes options' `preview` says it changes a
      setting on GitHub at once, for the whole repo, and that git can't undo it: it is turned off in
      the repo's settings. "Leave one out" of the `direct` line drops the clause with it.
    - **Step 5:** after `setup-commit`, and only when the chosen yes carried `offer`, turn it on. A
      refusal leaves the commit as it is, and Step 6 says its `why`:

      ```bash
      uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py allow-auto-merge
      ```

    - **Step 6:** say who may land directly (`readiness`'s `direct`: the floor, or nobody; a `direct`
      line left out is offered again on the next run), and whether auto-merge will work: on and
      waiting on something (`auto-merge waits on` met), on with nothing to wait on (that line's `do`),
      or off (`allow-auto-merge`'s `why`, or `pr_defaults`' `do`).

    Then Step 4 in `SKILL.md`: the WAIT that approves every draft above.
         150 skills/setup/SKILL.md

### Call 7

Command:
    grep -n "def test_an_unchosen_land_keeps_the_nudge\|def test_the_set_up_fixture_is_complete\|complete\"\]\|\[\"complete\"\]" tests/*.py | head -50; ls tests | head -100; grep -n "^def \|^import\|^from\|^sdlc\|^[A-Z_]* =" tests/test_readiness.py | head -60
Exit: 0
Stages: 0 0
Output:
    332:SET_UP = ROOT / "evals" / "fixtures" / "set-up" / "change"
    335:def _set_up(tmp_path: Path, capsys) -> Path:
    345:def test_a_set_up_repo_is_complete(tmp_path: Path, capsys) -> None:
    353:def test_a_task_named_for_evals_is_a_cases_candidate(tmp_path: Path, capsys) -> None:
    365:def test_unset_empties_once_both_commands_are_set(tmp_path: Path, capsys) -> None:
    377:def _drop_policy(root: Path) -> None:
    381:def _unfill_process(root: Path) -> None:
    387:def _unknown_key(root: Path) -> None:
    393:def _no_config(root: Path) -> None:
    406:def test_anything_left_to_draft_is_not_complete(
    416:def _refused_base(root: Path) -> None:
    422:def _no_base(root: Path) -> None:
    430:def test_a_base_branch_setup_must_ask_for_is_missing(spoil, said, tmp_path, capsys) -> None:
    442:def _base_set(root: Path, name: str) -> None:
    448:def test_a_set_base_branch_that_isn_t_here_is_not_setup_s_to_ask(tmp_path, capsys) -> None:
    459:def test_a_repo_with_no_commits_and_its_base_set_is_complete(tmp_path, capsys) -> None:
    474:def test_setup_asks_for_a_base_branch_unset_or_refused() -> None:
    484:def test_anything_drift_finds_is_not_complete(
    500:def test_readiness_lists_the_uncommitted_paths_setup_owns(tmp_path: Path, capsys) -> None:
    529:def _on_github(root: Path, land: str | None = None) -> None:

### Call 8

Command:
    sed -n 1,62p tests/test_readiness.py && sed -n 330,420p tests/test_readiness.py && sed -n 520,640p tests/test_readiness.py && ls -la evals/fixtures/set-up/change/ && cat evals/fixtures/set-up/change/AGENTS.md evals/fixtures/set-up/change/.sdlc/config.toml; ls evals/fixtures/set-up/change/.sdlc evals/fixtures/set-up/change/.claude 2>/dev/null
Exit: 0
Output:
    check = "python3 -c 'import drafts'"

    [docs]
    # The invariants are in AGENTS.md; there is no CLAUDE.md.
    policy = "AGENTS.md"

    [archive]
    # Tracked locally: the counter numbers changes, and nothing is mirrored.
    target = "none"

    [git]
    # Asked at setup: no agent attribution in commits.
    attribution = false
    evals/fixtures/set-up/change/.claude:
    settings.json

    evals/fixtures/set-up/change/.sdlc:
    config.toml
    REVIEW.md
    SDLC.md

### Call 9

Command:
    sed -n 1,60p tests/test_setup_lifecycle.py && sed -n 420,445p tests/test_setup_lifecycle.py && sed -n 840,1000p tests/test_setup_lifecycle.py && sed -n 80,100p tests/test_evals.py
Exit: 0
Output:
        assert code == 0, out + err


    @SCAFFOLDS[0]
    @SCAFFOLDS[1]
    def test_the_set_up_fixture_is_complete(tmp_path: Path) -> None:
        """The setup case runs on a repo `readiness` calls complete, or the run it grades is a first
        setup: checked here for free, not found out in a paid run."""
        repo = tmp_path / "set-up"
        _scaffold("set-up", repo)
        env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
        code, said, err = _sdlc(["readiness"], repo, env)
        assert code == 0, said + err
        out = json.loads(said)
        assert out["complete"], [i for i in out["items"] if i["status"] not in ("ok", "n/a")]
        assert out["unset"] == ["commands.build", "commands.scan"]


    @pytest.mark.parametrize(
        "settings",

### Call 10

Command:
    grep -n "^def repo\|^def plugin\|^def _record\|@pytest.fixture" -A22 tests/test_setup_lifecycle.py | sed -n 1,120p
Exit: 0
Stages: 0 0
Output:
    589-    root = tmp_path / "bare"
    590-    (root / ".claude").mkdir(parents=True)
    591-    (root / "README.md").write_text("a repo\n", encoding="utf-8", newline="\n")
    592-    (root / ".gitignore").write_text("node_modules/\n", encoding="utf-8", newline="\n")
    593-    settings = {"model": "x", "permissions": {"allow": ["Bash(ls *)"], "deny": ["Bash(rm *)"]}}
    594-    (root / ".claude" / "settings.json").write_text(
    595-        json.dumps(settings, indent=2) + "\n", encoding="utf-8", newline="\n"
    596-    )
    597-    _git(root, "init", "-q", "-b", "main")
    598-    _git(root, "add", "-A")
    599-    _git(root, "commit", "-q", "-m", "init")
    600-    return root
    601-
    602-
    603-def _set_up(root: Path) -> None:
    604-    (root / ".sdlc").mkdir(exist_ok=True)
    605-    (root / ".sdlc" / "config.toml").write_text(
    606-        '[commands]\ncheck = "true"\n', encoding="utf-8", newline="\n"
    607-    )
    608-    (root / ".sdlc" / "HEALTH.md").write_text(REVIEW, encoding="utf-8", newline="\n")

### Call 11

Command:
    grep -n "mentions\|AGENTS\|CLAUDE.md" tests/test_setup_lifecycle.py | head -40; grep -rn "setup_nudge\|land_unchosen" tests/*.py | grep -v "test_setup_lifecycle" | head; grep -n "setup_nudge\|land_unchosen\|direct_unchosen" scripts/*.py plugins/factory/scripts/*.py | grep -v "^scripts/sdlc.py:1636\|def "
Exit: 0
Stages: 0 0
Output:
    1274:    assert "+My own line." in out["dirty"]["AGENTS.md"]
    tests/test_modules.py:130:    "setup_nudge", "cli_update",
    tests/test_skills.py:3725:def test_status_and_intent_pass_the_setup_nudge_on(name: str) -> None:
    tests/test_update.py:531:    assert sdlc.setup_nudge(host), "setup is behind"
    tests/test_update.py:547:    monkeypatch.setattr(sdlc, "setup_nudge", broken)
    scripts/sdlc.py:16376:    there. Read as `land_unchosen()` reads, the file alone, so the hook can afford it:
    scripts/sdlc.py:16377:    `readiness`'s `direct` item and `setup_nudge()` both read it."""
    scripts/sdlc.py:16451:    (`land_unchosen()`), and, landing through them, a `direct` item asks for the pull request
    scripts/sdlc.py:16452:    defaults until the file names a `direct` (`direct_unchosen()`, 782); `setup_nudge()` shares
    scripts/sdlc.py:16573:        if land_unchosen(root):
    scripts/sdlc.py:16583:        if direct_unchosen(root):
    scripts/sdlc.py:17480:    """Whether `drift()` found anything setup would draft from: with `land_unchosen()` and
    scripts/sdlc.py:17481:    `direct_unchosen()`, the rule `readiness`'s `complete` and `setup_nudge()` share, so setup
    scripts/sdlc.py:17498:    `drift_pending()`, the landing question still unasked (`land_unchosen()`, 603) or the pull
    scripts/sdlc.py:17499:    request defaults still unoffered (`direct_unchosen()`, 782). None when
    scripts/sdlc.py:17518:        unasked = land_unchosen(root) or direct_unchosen(root)
    scripts/sdlc.py:18791:    a["setup"] = setup_nudge(root)
    scripts/updates.py:5:broken check included. The line is the release's, else setup's (`sdlc.setup_nudge()`). The check
    scripts/updates.py:241:    """The hook's one line, or None: the release's line, else setup's (`setup_nudge()`), worked
    scripts/updates.py:250:        nudge = sdlc.setup_nudge(root)

### Call 12

Command:
    sed -n 600,660p tests/test_setup_lifecycle.py; sed -n 515,550p tests/test_update.py; cat tests/test_config_resolution.py | head -80
Exit: 0
Stages: 0 0
Output:
            ".claude/CLAUDE.md",
            "AGENTS.md",
        ]
        assert not any("docs.context" in w for w in out["warnings"]), "a repo has one, not all"
        assert "docs.policy: CLAUDE.md doesn't exist" in out["warnings"]


    def test_the_process_docs_default_to_sdlc(tmp_path: Path, capsys):
        _, out = _config(tmp_path, capsys)
        for key, name in (
            ("process", "SDLC"),
            ("direction", "DIRECTION"),
            ("project", "PROJECT"),
            ("product", "PRODUCT"),
        ):
            assert out["docs"][key]["path"] == f".sdlc/{name}.md", key
        (tmp_path / ".sdlc").mkdir(exist_ok=True)
        (tmp_path / ".sdlc" / "REVIEW.md").write_text("# review\n", encoding="utf-8")
        _, out = _config(tmp_path, capsys)
        assert out["docs"]["review"] == {

### Call 13

Command:
    grep -n "def cmd_config" scripts/sdlc.py && sed -n "$(grep -n 'def cmd_config' scripts/sdlc.py | cut -d: -f1),+75p" scripts/sdlc.py; sed -n 340,420p scripts/sdlc.py
Exit: 0
Output:
            # misread the host's layout: `dir/` prefixes or globs. Unset, the conventions.
            "test_paths": [],
            "doc_paths": [],
        },
        # What /sdlc:close records about a change, as trailers on its Close commit (scripts/metrics.py).
        "metrics": {
            "transcripts": True,  # read this repo's Claude Code transcripts, for numbers only
            "idle_minutes": 30,  # a wait longer than this is the person away, not answering
            # The stops beyond a change's gates its person should expect: each change's target is the
            # gates its tier and way of running pass, plus this.
            "stop_allowance": 1,
        },
        "review": {
            # Paths whose changes always get /sdlc:ship's deep review: the slow gate whatever
            # `build_when` says, a fresh-context reviewer, and the paths named in its question.
            "sensitive": [],
            # Paths a revert doesn't undo (data, a published artifact, what setup copies into hosts),
            # for which ship's commit says how to recover. Both: `dir/` prefixes or fnmatch globs.
            "irreversible": [],
        },

### Call 14

Command:
    grep -n "^DOC_FILES\|^HOST_DOCS\|CONFIG_KEYS\[\"docs\"\]\|\[\"docs\"\]\.items()\|\[\"docs\"\]\.values()\|for key in cfg\[\"docs\"\]\|CONFIG_KEYS\['docs'\]" scripts/*.py plugins/factory/scripts/*.py tests/*.py | head -30; grep -n "def test_reference_names_every_docs_key" -A25 tests/test_factory_docs.py
Exit: 0
Output:
    337-    assert named == list(sdlc.CONFIG_KEYS["docs"])
    338-    assert "`docs.reviewed`" in text and "\nreviewed = [" in example
    339-
    340-
    341-def test_the_factory_readme_has_a_row_for_every_reviewer() -> None:
    342-    """R12.3."""
    343-    rows = {
    344-        line.split("|")[1].strip(): line
    345-        for line in (ROOT / "plugins" / "factory" / "README.md").read_text("utf-8").splitlines()
    346-        if line.startswith("| `")
    347-    }
    348-    assert [r for r in factory.run_records.REVIEWERS if f"`reviewer-{r}`" not in rows] == []
    349-    docs = rows["`reviewer-docs`"]
    350-    assert "sonnet" in docs and "joins on its own" in docs, docs
    351-    assert "context docs" not in rows["`reviewer-code`"], "the code reviewer reads no docs now"
    352-
    353-
    354-def test_the_build_skill_says_docs_joins_on_its_own() -> None:
    355-    """R12.5."""
    356-    assert "`docs`, which joins on its own" in _read("plugins/factory/skills/build/SKILL.md")

### Call 15

Command:
    sed -n 485,500p scripts/sdlc.py; grep -rn "close_cleanup_runs" plugins/factory/scripts/*.py tests/*.py | head; grep -rn "BOOL_KEYS" scripts tests plugins | head
Exit: 0
Stages: 0 0
Output:
    PROJECT_FIELDS = ("milestone", "project", "assignees")
    SINGLE_FIELDS = ("milestone",)
    # Templates `config` names besides the change artifacts: the direction doc /sdlc:retro drafts, the
    # layout of a change's tracker issue, and the files a skill starts when a change first needs one:
    # `.sdlc/work/inbox.md`, a change's `notes.md`, its `checks.md` and its `findings.md`; and the
    # section release adds to `release.changelog`.
    DOC_TEMPLATES = (
        "direction.md",
    plugins/factory/scripts/landing.py:1416:    in, only while its `close_cleanup_runs` is TOML `true`, as `sdlc.py` keeps a non-bool as off;
    plugins/factory/scripts/landing.py:1431:    if commands.get("close_cleanup_runs") is not True or not isinstance(command, str):
    plugins/factory/scripts/landing.py:1446:    ("commands", "close_cleanup"), ("commands", "close_cleanup_runs"),
    tests/test_adoption.py:183:    assert commands.pop("close_cleanup_runs") is False, "the one switch, off"
    tests/test_base_pull.py:854:    "cleanup": ("close_cleanup = 'echo {}'\nclose_cleanup_runs = true\n", "echo {}"),
    tests/test_autopilot.py:4445:    """452 R9: with the base branch's `close_cleanup_runs` true, the question names the cleanup
    tests/test_autopilot.py:4460:    assert asked(cleanup + "close_cleanup_runs = false\n") == unset
    tests/test_autopilot.py:4465:    on = asked(cleanup + "close_cleanup_runs = true\n")
    tests/test_autopilot.py:4468:    both = asked(cleanup + "close_cleanup_runs = true\nland_deploy = 'make deploy {id}'\n")
    tests/test_config_resolution.py:43:    assert commands.pop("close_cleanup_runs") is False, "the one switch, off"
    scripts/sdlc.py:526:BOOL_KEYS = ("transcripts", "attribution", "close_cleanup_runs")
    scripts/sdlc.py:807:            elif key in BOOL_KEYS:

### Call 16

Command:
    grep -rn 'set(out\["docs"\])\|\["docs"\]) ==\|docs\.keys()' tests plugins/factory/scripts scripts | head; grep -rn '"docs"\]\[' plugins/factory/scripts/*.py | head -20
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 17

Command:
    grep -rln "budget" tests/*.py | head; grep -rn "def test.*budget" tests/*.py | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_board.py
    tests/test_factory_park.py
    tests/test_factory_gate.py
    tests/test_gate_queue.py
    tests/test_git_reads.py
    tests/test_host_cases.py
    tests/test_modules.py
    tests/test_autopilot.py:2560:def test_a_spent_budget_starts_nothing_and_lands_nothing_more(
    tests/test_autopilot.py:4722:def test_a_budget_or_cancel_reached_mid_train_stops_it_once(
    tests/test_autopilot.py:4783:def test_a_spent_budget_never_reads_the_proposed_train_again(tmp_path, monkeypatch) -> None:
    tests/test_machine.py:100:def test_a_set_gate_jobs_changes_no_budget(tmp_path, capsys, monkeypatch, base) -> None:
    tests/test_remote_gate.py:1325:def test_a_spent_budget_cancels_and_falls_back(world, capsys, fake_time) -> None:
    tests/test_remote_gate.py:1336:def test_the_budget_fits_the_gate_timeout() -> None:
    tests/test_remote_gate.py:1969:def test_billing_readers_take_each_shape(shape, budgets, usage, read) -> None:
    tests/test_remote_gate.py:2167:def test_budget_prints_the_figures_and_fresh_rereads(world, capsys, monkeypatch) -> None:
    tests/test_skills.py:1642:def test_survey_s_skill_stays_under_its_budget() -> None:
    tests/test_skills.py:1925:def test_setup_s_skill_stays_under_its_budget() -> None:
    tests/test_skills.py:2086:def test_ship_s_skill_stays_under_its_budget() -> None:
    tests/test_skills.py:2104:def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
    tests/test_skills.py:2119:def test_the_supervisor_s_prose_stays_under_its_budgets() -> None:

### Call 18

Command:
    grep -n "budget" tests/test_modules.py tests/static_gate.py | head -20
Exit: 0
Stages: 0 0
Output:
    tests/test_modules.py:418:# 491 R1: the machine's pool: the budget, the gate queue and its slots, the holds, the fit, and
    tests/static_gate.py:3:Each test in `STATIC` reads this repo's files and nothing else: the skills' budgets, AGENTS.md's
    tests/static_gate.py:17:    "tests/test_skills.py::test_setup_s_skill_stays_under_its_budget",
    tests/static_gate.py:19:    "tests/test_skills.py::test_ship_s_skill_stays_under_its_budget",
    tests/static_gate.py:20:    "tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets",
    tests/static_gate.py:21:    "tests/test_skills.py::test_the_supervisor_s_prose_stays_under_its_budgets",

### Call 19

Command:
    grep -n "def _setup_commit\|def _setup\b\|def _setup(" -A20 tests/test_setup_lifecycle.py | head -60; sed -n 1250,1285p tests/test_setup_lifecycle.py; tail -30 tests/test_readiness.py
Exit: 0
Output:
        assert item["status"] == "missing" and item["detail"].startswith("not chosen"), item
        assert "auto-merge" in item["detail"] and not item["required"], item
        assert out["complete"] is False
        _with_direct(root, "admin")
        item = _by_name(root, capsys)["direct"]
        assert item["status"] == "ok" and item["detail"].startswith("admin:"), item
        _rewrite(root, 'direct = "admin"', 'direct = "none"')
        item = _by_name(root, capsys)["direct"]
        assert item == {**item, "status": "ok", "detail": "none: nobody lands directly"}, item


    @pytest.mark.portable
    def test_each_task_file_is_read_once_under_the_name_the_folder_holds(tmp_path: Path) -> None:
        """741 (nit 2026-12-30-68): a case-insensitive disk answers `makefile` and `Justfile` for a
        `Makefile` and a `justfile`, so each task is listed once, from the file as it is named."""
        root = tmp_path / "repo"
        root.mkdir()
        (root / "Makefile").write_text("check:\n\ttrue\n", encoding="utf-8")
        (root / "justfile").write_text("scan:\n    echo\n", encoding="utf-8")
        assert sdlc._task_names(root) == [("make check", "Makefile"), ("just scan", "justfile")]

### Call 20

Command:
    cat >> tests/test_readiness.py <<'EOF'


    # ---------------------------------------------------------------- 795: the guide's passage


    def _write(root: Path, rel: str, text: str) -> None:
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")


    def _tree(root: Path, files: dict[str, str]) -> Path:
        root.mkdir(parents=True, exist_ok=True)
        for rel, text in files.items():
            _write(root, rel, text)
        return root


    @pytest.mark.portable
    def test_the_passage_check_reads_files_alone(tmp_path: Path, monkeypatch) -> None:
        """795 R1: `guide_passage()` gives its four keys from the files alone: no git, so the
        session-start hook can afford it."""
        _tree(tmp_path, {
            "CLAUDE.md": "@AGENTS.md\n",
            "AGENTS.md": "# Guide\n\nStart with `/sdlc:intent`.\n",
            ".sdlc/config.toml": '[docs]\nprocess = "docs/PROCESS.md"\n',
        })  # fmt: skip

        def run(*args, **kwargs):
            raise AssertionError(f"guide_passage ran {args}")

        with monkeypatch.context() as m:
            m.setattr(sdlc.subprocess, "run", run)
            found = sdlc.guide_passage(tmp_path)
        assert set(found) == {"present", "target", "declined", "text"}, found
        assert (found["present"], found["target"], found["declined"]) == ("AGENTS.md", "AGENTS.md", False)


    PASSAGE_ROWS = {
        "only the process doc's path": ({"AGENTS.md": "# Guide\n\nSee `.sdlc/SDLC.md`.\n"}, "", None),
        "the repo's own words": (
            {"CLAUDE.md": "# Guide\n\nWe open every change here with /sdlc:intent, typos aside.\n"},
            "",
            "CLAUDE.md",
        ),
        "a README in docs.context": (
            {"README.md": "Run `/sdlc:intent` first.\n", "AGENTS.md": "# Guide\n"},
            '[docs]\ncontext = ["README.md", "AGENTS.md"]\n',
            None,
        ),
        "an import from .claude/": (
            {".claude/CLAUDE.md": "@../AGENTS.md\n", "AGENTS.md": "# Guide\n\n`/sdlc:intent` first.\n"},
            "",
            "AGENTS.md",
        ),
        "an import outside the repo": ({"CLAUDE.md": "@../../outside.md\n"}, "", None),
        "an import from home": ({"CLAUDE.md": "@~/outside.md\n"}, "", None),
        "an absolute import": ({"CLAUDE.md": "@{outside}\n"}, "", None),
        "a skill of another name": ({"AGENTS.md": "# Guide\n\nRun `/sdlc:intention`.\n"}, "", None),
    }


    @pytest.mark.portable
    @pytest.mark.parametrize("row", list(PASSAGE_ROWS))
    def test_what_counts_as_the_passage(tmp_path: Path, row: str) -> None:
        """795 R2: a line naming `/sdlc:intent` in a guide file, or in a file an import-only guide
        imports from inside the repo, is the passage; a path to the process doc, a README, and any
        import that leaves the repo are not."""
        files, config, want = PASSAGE_ROWS[row]
        outside = tmp_path / "outside.md"
        outside.write_text("Run /sdlc:intent first.\n", encoding="utf-8", newline="\n")
        root = tmp_path / "a" / "repo"
        files = {k: v.replace("{outside}", outside.as_posix()) for k, v in files.items()}
        _tree(root, {**files, **({".sdlc/config.toml": config} if config else {})})
        assert sdlc.guide_passage(root)["present"] == want, row


    TARGET_ROWS = {
        "a CLAUDE.md importing AGENTS.md": ({"CLAUDE.md": "@AGENTS.md\n", "AGENTS.md": "# G\n"}, ""),
        "this repo's layout": ({".claude/CLAUDE.md": "@../AGENTS.md\n", "AGENTS.md": "# G\n"}, ""),
        "a CLAUDE.md alone": ({"CLAUDE.md": "# G\n"}, ""),
        "no guide file": ({}, ""),
        "a CLAUDE.md importing a guide elsewhere": ({"CLAUDE.md": "@docs/GUIDE.md\n"}, ""),
        "the policy before AGENTS.md": ({"CLAUDE.md": "# G\n", "AGENTS.md": "# Other\n"}, ""),
        "a policy no session loads": (
            {"AGENTS.md": "# G\n", "docs/RULES.md": "# Rules\n"},
            '[docs]\npolicy = "docs/RULES.md"\n',
        ),
    }
    TARGETS = {
        "a CLAUDE.md importing AGENTS.md": "AGENTS.md",
        "this repo's layout": "AGENTS.md",
        "a CLAUDE.md alone": "CLAUDE.md",
        "no guide file": "AGENTS.md",
        "a CLAUDE.md importing a guide elsewhere": "docs/GUIDE.md",
        "the policy before AGENTS.md": "CLAUDE.md",
        "a policy no session loads": "AGENTS.md",
    }


    @pytest.mark.portable
    @pytest.mark.parametrize("row", list(TARGET_ROWS))
    def test_the_passage_goes_in_the_file_that_holds_the_guide(tmp_path: Path, row: str) -> None:
        """795 R3: the one file a proposal goes in, never a `CLAUDE.md` that only imports it."""
        files, config = TARGET_ROWS[row]
        _tree(tmp_path, {**files, **({".sdlc/config.toml": config} if config else {})})
        assert sdlc.guide_passage(tmp_path)["target"] == TARGETS[row], row


    @pytest.mark.portable
    @pytest.mark.parametrize("files", [{}, {"CLAUDE.md": "@docs/GUIDE.md\n"}])
    def test_the_passage_names_the_configured_process_doc(tmp_path: Path, files) -> None:
        """795 R4: the passage names the process doc the config gives, `/sdlc:intent` and Tier 0,
        never the factory, and once added to its target, it is what the check finds."""
        _tree(tmp_path, {**files, ".sdlc/config.toml": '[docs]\nprocess = "docs/PROCESS.md"\n'})
        found = sdlc.guide_passage(tmp_path)
        text = found["text"]
        assert "`docs/PROCESS.md`" in text and ".sdlc/SDLC.md" not in text, text
        assert "/sdlc:intent" in text and "Tier 0" in text and "/sdlc-factory:" not in text, text
        assert found["present"] is None
        _write(tmp_path, found["target"], "# Guide\n\n" + text)
        assert sdlc.guide_passage(tmp_path)["present"] == found["target"]


    @pytest.mark.portable
    def test_a_declined_passage_is_an_answer(tmp_path: Path, capsys) -> None:
        """795 R5: `[docs] guide_passage` is a boolean, true unless set; `false` declines the
        passage, `config` shows it, and a value that isn't a boolean is warned and read as unset."""
        assert sdlc.CONFIG_KEYS["docs"]["guide_passage"] is True
        assert "guide_passage" in sdlc.BOOL_KEYS
        assert sdlc.guide_passage(tmp_path)["declined"] is False
        _write(tmp_path, ".sdlc/config.toml", "[docs]\nguide_passage = false\n")
        assert sdlc.guide_passage(tmp_path)["declined"] is True
        capsys.readouterr()
        assert sdlc.cmd_config(tmp_path) == 0
        assert json.loads(capsys.readouterr().out)["docs"]["guide_passage"] is False
        _write(tmp_path, ".sdlc/config.toml", '[docs]\nguide_passage = "no"\n')
        assert "docs.guide_passage must be true or false" in sdlc.load_config(tmp_path)[1]
        assert sdlc.guide_passage(tmp_path)["declined"] is False


    POLICY_TREES = {
        "AGENTS.md with no CLAUDE.md": ({"AGENTS.md": "", ".claude/CLAUDE.md": ""}, ""),
        "a policy the host chose": (
            {"AGENTS.md": "", ".claude/CLAUDE.md": ""},
            '[docs]\npolicy = ".claude/CLAUDE.md"\n',
        ),
        "a CLAUDE.md beside AGENTS.md": ({"AGENTS.md": "", "CLAUDE.md": ""}, ""),
        "a policy no session loads": (
            {"AGENTS.md": "", "docs/RULES.md": ""},
            '[docs]\npolicy = "docs/RULES.md"\n',
        ),
    }


    @pytest.mark.portable
    @pytest.mark.parametrize("tree", list(POLICY_TREES))
    def test_the_passage_reads_the_policy_as_config_does(tmp_path: Path, tree: str) -> None:
        """795 R6: every file here names `/sdlc:intent`, so the one found first is the policy doc
        `guide_passage()` read, which is the one `load_config()` resolves for the same tree."""
        files, config = POLICY_TREES[tree]
        named = {rel: "# Guide\n\nRun `/sdlc:intent` first.\n" for rel in files}
        _tree(tmp_path, {**named, **({".sdlc/config.toml": config} if config else {})})
        policy = sdlc.load_config(tmp_path)[0]["docs"]["policy"]
        assert sdlc.guide_passage(tmp_path)["present"] == policy, tree
    EOF
    uv run --group dev pytest -q tests/test_readiness.py -k "passage" -p no:randomly 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_readiness.py::test_the_passage_goes_in_the_file_that_holds_the_guide[a CLAUDE.md importing AGENTS.md]
    FAILED tests/test_readiness.py::test_the_passage_goes_in_the_file_that_holds_the_guide[this repo's layout]
    FAILED tests/test_readiness.py::test_the_passage_goes_in_the_file_that_holds_the_guide[a CLAUDE.md alone]
    FAILED tests/test_readiness.py::test_the_passage_goes_in_the_file_that_holds_the_guide[no guide file]
    FAILED tests/test_readiness.py::test_the_passage_goes_in_the_file_that_holds_the_guide[a CLAUDE.md importing a guide elsewhere]
    FAILED tests/test_readiness.py::test_the_passage_goes_in_the_file_that_holds_the_guide[the policy before AGENTS.md]
    FAILED tests/test_readiness.py::test_the_passage_goes_in_the_file_that_holds_the_guide[a policy no session loads]
    FAILED tests/test_readiness.py::test_the_passage_names_the_configured_process_doc[files0]
    FAILED tests/test_readiness.py::test_the_passage_names_the_configured_process_doc[files1]
    FAILED tests/test_readiness.py::test_a_declined_passage_is_an_answer - KeyErr...
    FAILED tests/test_readiness.py::test_the_passage_reads_the_policy_as_config_does[AGENTS.md with no CLAUDE.md]
    FAILED tests/test_readiness.py::test_the_passage_reads_the_policy_as_config_does[a policy the host chose]
    FAILED tests/test_readiness.py::test_the_passage_reads_the_policy_as_config_does[a CLAUDE.md beside AGENTS.md]
    FAILED tests/test_readiness.py::test_the_passage_reads_the_policy_as_config_does[a policy no session loads]
    23 failed, 62 deselected in 0.62s

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''        "insights": ".sdlc/INSIGHTS.md",
        },''', '''        "insights": ".sdlc/INSIGHTS.md",
            # Whether setup offers the guide's passage on the process (`GUIDE_PASSAGE`): `false` is
            # the host's no, so it is never offered again (795).
            "guide_passage": True,
        },''')
    rep('BOOL_KEYS = ("transcripts", "attribution", "close_cleanup_runs")',
        'BOOL_KEYS = ("transcripts", "attribution", "close_cleanup_runs", "guide_passage")')
    rep('''    agents_only = not (root / "CLAUDE.md").is_file() and (root / "AGENTS.md").is_file()
        if "policy" not in chosen and agents_only:
            cfg["docs"]["policy"] = "AGENTS.md"
        cfg["git"]["base"]''', '''    cfg["docs"]["policy"] = _policy_doc(root, cfg["docs"]["policy"], "policy" in chosen)
        cfg["git"]["base"]''')
    rep('''def _resolve_trunk(root: Path, given: str | None)''', '''def _policy_doc(root: Path, given: str, chosen: bool) -> str:
        """The policy doc: `given`, or with no CLAUDE.md an AGENTS.md if there is one, unless the host
        set `docs.policy` (`chosen`). `_resolve_docs()` and `guide_passage()` both read it from here."""
        agents_only = not (root / "CLAUDE.md").is_file() and (root / "AGENTS.md").is_file()
        return "AGENTS.md" if agents_only and not chosen else given


    def _resolve_trunk(root: Path, given: str | None)''')
    rep('''    docs: dict[str, object] = {"explore": cfg["docs"]["explore"]}''',
        '''    docs: dict[str, object] = {
            "explore": cfg["docs"]["explore"],
            "guide_passage": cfg["docs"]["guide_passage"],
        }''')
    p.write_text(s)
    EOF
    grep -n "def _resolve_docs" -A6 scripts/sdlc.py
Exit: 0
Output:
    870:def _resolve_docs(root: Path, cfg: dict, chosen: set[str]) -> dict:
    871-    """With no CLAUDE.md, the policy is an AGENTS.md if there is one, unless the host set
    872-    `docs.policy` (`chosen`). Every reader takes `cfg["docs"]`, so this is the one place it is
    873-    decided. The base branch is resolved here too, for the same reason (`_resolve_trunk`), and
    874-    `git.push`'s default, which follows the tracker."""
    875-    cfg["docs"]["policy"] = _policy_doc(root, cfg["docs"]["policy"], "policy" in chosen)
    876-    cfg["git"]["base"], cfg["git"]["base_source"] = _resolve_trunk(root, cfg["git"]["base"])

### Call 22

Command:
    grep -n "^from pathlib\|PurePosixPath" scripts/sdlc.py | head -3; uv run --group dev pytest -q tests/test_readiness.py -k "passage" -p no:randomly 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    72:from pathlib import Path, PurePosixPath, PureWindowsPath
    15386:        for parent in PurePosixPath(c).parents:
    15393:    names = {p for c in changed for p in (c, PurePosixPath(c).name)}
    .......................                                                  [100%]
    23 passed, 62 deselected in 0.39s

### Call 23

Command:
    uv run --group dev pytest -q "tests/test_readiness.py::test_the_passage_check_reads_files_alone" 2>&1 | grep -E "Error|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
                raise AssertionError(f"guide_passage ran {args}")
    >       raise AssertionError(f"guide_passage ran {args}")
    E       AssertionError: guide_passage ran (['git', '-C', '<tmp>/pytest-of-<user>/pytest-7482/test_the_passage_check_reads_f0', 'rev-parse', 'HEAD'],)
    tests/test_readiness.py:673: AssertionError
    1 failed in 0.54s

### Call 24

Command:
    uv run --group dev pytest -q tests/test_readiness.py -k "what_counts" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 0 0 0
Output:
    8 passed, 77 deselected in 0.21s

### Call 25

Command:
    uv run --group dev pytest -q tests/test_readiness.py -k "what_counts" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: an import of a file no session loads by name
    E       assert None == 'docs/GUIDE.md'
    1 failed, 8 passed, 77 deselected in 0.10s

### Call 26

Command:
    uv run --group dev pytest -q tests/test_readiness.py -k "what_counts" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: an import outside the repo
    E       assert '../../outside.md' == None
    E       AssertionError: an absolute import
    E       assert '../../outside.md' == None
    2 failed, 7 passed, 77 deselected in 0.24s

### Call 27

Command:
    uv run --group dev pytest -q tests/test_readiness.py -k "file_that_holds" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: the policy before AGENTS.md
    E       assert 'AGENTS.md' == 'CLAUDE.md'
    E
    E         - CLAUDE.md
    E         + AGENTS.md
    1 failed, 6 passed, 79 deselected in 0.23s

### Call 28

Command:
    uv run --group dev pytest -q tests/test_readiness.py -k "configured_process" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ## Changes go through sdlc
    E
    E         A change to this repo's code, config or tooling starts with `/sdlc:intent`, which sizes it and
    E         opens it as a change. Only a Tier 0 change (a typo, a comment, formatting) goes without, and

### Call 29

Command:
    uv run --group dev pytest -q tests/test_readiness.py -k "declined_passage" 2>&1 | grep -E "^E  |^>|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    >       assert sdlc.guide_passage(tmp_path)["declined"] is True
    E       assert False is True
    1 failed, 85 deselected in 0.20s

### Call 30

Command:
    uv run --group dev pytest -q tests/test_readiness.py -k "policy_as_config" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: AGENTS.md with no CLAUDE.md
    E       assert '.claude/CLAUDE.md' == 'AGENTS.md'
    E
    E         - AGENTS.md

### Call 31

Command:
    uv run --group dev pytest -q tests/test_readiness.py tests/test_config_resolution.py -n 4 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 47%]
    ........................................................................ [ 94%]
    .........                                                                [100%]
    153 passed in 2.11s

### Call 32

Command:
    cat >> tests/test_readiness.py <<'EOF'


    def test_a_guide_without_the_passage_is_not_complete(tmp_path: Path, capsys) -> None:
        """795 R7, R11: the `set-up` fixture's guide holds the passage, so it is complete; with the
        passage taken out, the `passage` item is `missing`, naming where setup would put it, and setup
        isn't complete; the host's `false` is an answer, and `context` is as it was throughout."""
        root = _set_up(tmp_path, capsys)
        out = _readiness(root, capsys)
        item = _by_name(root, capsys)["passage"]
        assert (item["status"], item["detail"], item["required"]) == ("ok", "AGENTS.md", False), item
        assert out["complete"] is True and out["passage"]["present"] == "AGENTS.md", out["passage"]
        guide = root / "AGENTS.md"
        text = guide.read_text(encoding="utf-8")
        assert out["passage"]["text"] in text, "the fixture holds the passage as setup renders it"
        guide.write_text(text.replace(out["passage"]["text"], ""), encoding="utf-8", newline="\n")
        out = _readiness(root, capsys)
        item = _by_name(root, capsys)["passage"]
        assert item["status"] == "missing" and "AGENTS.md" in item["detail"], item
        assert out["complete"] is False and _items(out)["context"] == "ok"
        _rewrite(root, "[docs]\n", "[docs]\nguide_passage = false\n")
        item = _by_name(root, capsys)["passage"]
        assert item["status"] == "ok" and item["detail"] == "left out: `docs.guide_passage = false`"
        assert _readiness(root, capsys)["complete"] is True
    EOF
    uv run --group dev pytest -q tests/test_readiness.py -k "guide_without" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'passage'
    1 failed, 86 deselected in 0.14s

### Call 33

Command:
    uv run --quiet --script scripts/sdlc.py readiness 2>/dev/null | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passage']['text']); print(d['passage']['present'], d['passage']['target'])"; awk '{ if (length($0) > 100) print FILENAME": "length($0) }' AGENTS.md
Exit: 0
Output:
    ## Changes go through sdlc

    A change to this repo's code, config or tooling starts with `/sdlc:intent`, which sizes it and
    opens it as a change. Only a Tier 0 change (a typo, a comment, formatting) goes without, and
    `.sdlc/SDLC.md` has the tiers. Asked for work with no word about the process, offer `/sdlc:intent`
    first, and go without it only when told to.

    None AGENTS.md
    AGENTS.md: 103

### Call 34

Command:
    awk 'length($0) > 100 {print NR": "$0}' AGENTS.md; echo '`.sdlc/SDLC.md` has the tiers. Asked for work with no word about the process, offer `/sdlc:intent`' | awk '{print length($0)}'; grep -n "def test_agents_md_fits_100_columns" -A15 tests/test_feature_map.py
Exit: 0
Output:
    12: stages (intent → spec → plan → build → ship → close), with a person's approval at every stage
    98
    373:def test_agents_md_fits_100_columns() -> None:
    374-    """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
    375-    lines = _text(ROOT / "AGENTS.md").splitlines()
    376-    assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    377-
    378-
    379-# 507 R1: how long the map may grow, a block of it and the whole of it.
    380-MAP_BLOCK_LINES = 30
    381-MAP_LINES = 400
    382-
    383-
    384-def test_agents_md_architecture_stays_a_map() -> None:
    385-    """507 R1: under `## Architecture`, up to `## Invariants the tests enforce`, no block between
    386-    blank lines runs past 30 lines, and the section runs to at most 400: a rule's detail goes where
    387-    its pointer leads, so the map never regrows into the rules themselves."""
    388-    lines = _text(ROOT / "AGENTS.md").splitlines()

### Call 35

Command:
    uv run --group dev pytest -q tests/test_readiness.py -n 4 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...

    ........................................................................ [ 82%]
    ...............                                                          [100%]
    87 passed in 1.33s

### Call 36

Command:
    uv run --group dev pytest -q tests/test_readiness.py -k "guide_without" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'name': 'passage', 'status': 'ok', 'detail': 'no guide file says changes start with /sdlc:intent: setup offers the passage for AGENTS.md', 'required': False}
    E       assert ('ok' == 'missing'
    E

### Call 37

Command:
    sed -n "$(grep -n '^HOST_DOCS' scripts/sdlc.py | cut -d: -f1),+10p" scripts/sdlc.py; grep -n "def test_setup_commit\|def test_.*writable" tests/test_setup_lifecycle.py | head
Exit: 0
Output:
    HOST_DOCS = {
        "process": "SDLC.md",
        "review": "REVIEW.md",
        "project": "PROJECT.md",
        "product": "PRODUCT.md",
        "health": "HEALTH.md",
    }
    # The issue forms setup offers a repo tracked on GitHub, by where each goes, from `defaults/`, so
    # a person filing a bug gives what a `[bug]` entry needs. The host's once written: never drifted,
    # never removed by uninstall.
    ISSUE_FORMS = {
    1141:def test_setup_commit_commits_only_its_paths(bare: Path, plugin: Path, capsys) -> None:
    1160:def test_setup_commit_subject_first_and_refresh(bare: Path, plugin: Path, capsys) -> None:
    1182:def test_setup_commit_carries_no_attribution(bare: Path, plugin: Path, capsys) -> None:
    1229:def test_setup_commit_refuses(bare: Path, plugin: Path, tmp_path: Path, capsys, case) -> None:
    1245:def test_setup_commit_failed_commit_leaves_the_index(bare: Path, plugin: Path, capsys) -> None:
    1259:def test_setup_commit_check_writes_nothing(bare: Path, plugin: Path, capsys) -> None:

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_setup_lifecycle.py")
    s = p.read_text()
    old = '''    """A host set up with a health doc copied from the fake plugin's default, committed."""
        root = tmp_path / "repo"
        (root / ".sdlc").mkdir(parents=True)
        (root / "README.md").write_text("a repo\\n", encoding="utf-8")
        (root / ".gitignore").write_text(".claude/worktrees/\\n", encoding="utf-8")
        (root / ".sdlc" / "config.toml").write_text('[commands]\\ncheck = "true"\\n', encoding="utf-8")
        (root / ".sdlc" / "HEALTH.md").write_text(REVIEW, encoding="utf-8")
    '''
    new = '''    """A host set up with a health doc copied from the fake plugin's default, and a guide holding
        the passage (795), committed."""
        root = tmp_path / "repo"
        (root / ".sdlc").mkdir(parents=True)
        (root / "README.md").write_text("a repo\\n", encoding="utf-8")
        (root / ".gitignore").write_text(".claude/worktrees/\\n", encoding="utf-8")
        (root / ".sdlc" / "config.toml").write_text('[commands]\\ncheck = "true"\\n', encoding="utf-8")
        (root / ".sdlc" / "HEALTH.md").write_text(REVIEW, encoding="utf-8")
        (root / "AGENTS.md").write_text(_guide(root), encoding="utf-8", newline="\\n")
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old2 = '''def _default(plugin: Path, text: str) -> None:'''
    new2 = '''def _guide(root: Path) -> str:
        """A guide file holding the passage as setup renders it for `root`."""
        return "# Guide\\n\\n" + sdlc.guide_passage(root)["text"]


    def _default(plugin: Path, text: str) -> None:'''
    assert s.count(old2) == 1
    s = s.replace(old2, new2)
    # R8 beside the direct nudge test
    anchor = '''def test_a_release_that_changed_a_default_nudges_until_setup_records('''
    r8 = '''def test_a_missing_passage_keeps_the_nudge_until_setup_records(
        repo: Path, plugin: Path, monkeypatch
    ) -> None:
        """795 R8: with an older record and nothing else to draft, a guide without the passage keeps
        today's line, no new wording; the passage back, the host's `false` or a current record leaves
        none."""
        _record(repo)
        monkeypatch.setattr(sdlc, "plugin_version", lambda: "1.2.0")
        assert not sdlc.drift_pending(sdlc.drift(repo))
        assert sdlc.setup_nudge(repo) is None, "the fixture's guide holds the passage"
        guide = repo / "AGENTS.md"
        guide.write_text("# Guide\\n", encoding="utf-8", newline="\\n")
        assert sdlc.setup_nudge(repo) == "set up with 1.1.0, the plugin is 1.2.0  /sdlc:setup"
        guide.write_text("# Guide\\n\\nWe start each change with /sdlc:intent.\\n", encoding="utf-8")
        assert sdlc.setup_nudge(repo) is None, "the host's own words count"
        guide.write_text("# Guide\\n", encoding="utf-8", newline="\\n")
        config = repo / ".sdlc" / "config.toml"
        text = config.read_text(encoding="utf-8")
        config.write_text(text + "\\n[docs]\\nguide_passage = false\\n", encoding="utf-8", newline="\\n")
        assert sdlc.setup_nudge(repo) is None, "the host's no is an answer"
        config.write_text(text, encoding="utf-8", newline="\\n")
        _record(repo)
        assert sdlc.setup_nudge(repo) is None, "once setup records, the nudge goes"
        for name in ("drift_pending", "setup_nudge", "cmd_readiness"):
            assert "passage_unasked()" in getattr(sdlc, name).__doc__, name


    '''
    assert s.count(anchor) == 1
    s = s.replace(anchor, r8 + anchor)
    # R9 after the uninstall mentions test
    anchor9 = '''def _answer_off(root: Path, settings_value: object) -> None:'''
    r9 = '''def test_uninstall_lists_the_passage_s_lines(bare: Path, plugin, capsys) -> None:
        """795 R9: each non-blank line of the passage as setup renders it is listed among the lines
        naming the plugin, its heading and the lines naming no skill and no path included."""
        _set_up(bare)
        passage = sdlc.guide_passage(bare)["text"]
        guide = bare / "AGENTS.md"
        text = guide.read_text(encoding="utf-8") + "\\n" + passage
        guide.write_text(text, encoding="utf-8", newline="\\n")
        capsys.readouterr()
        sdlc.cmd_uninstall(bare, check_only=True)
        listed = {m["text"] for m in json.loads(capsys.readouterr().out)["mentions"]}
        lines = [line.strip() for line in passage.splitlines() if line.strip()]
        assert "## Changes go through sdlc" in lines
        assert [line for line in lines if line not in listed] == []
        assert "# Guide" not in listed


    '''
    assert s.count(anchor9) == 1
    s = s.replace(anchor9, r9 + anchor9)
    # R10 after setup_commit_check_writes_nothing: append at the end of file
    s += '''

    def test_setup_may_commit_the_passage_s_target(bare: Path, plugin: Path, capsys) -> None:
        """795 R10: a guide a `CLAUDE.md` only imports, outside `docs.context`, is the passage's
        target, which setup may commit."""
        _ident(bare)
        (bare / "CLAUDE.md").write_text("@docs/GUIDE.md\\n", encoding="utf-8", newline="\\n")
        paths = _first_setup(bare)
        assert sdlc.guide_passage(bare)["target"] == "docs/GUIDE.md"
        (bare / "docs").mkdir()
        (bare / "docs" / "GUIDE.md").write_text(_guide(bare), encoding="utf-8", newline="\\n")
        code, out = _setup_commit(bare, capsys, *paths, "CLAUDE.md", "docs/GUIDE.md", check=True)
        assert code == 0, out["refusals"]
        assert "docs/GUIDE.md" in out["dirty"], out
    '''
    p.write_text(s)
    EOF
    grep -n "def _ident" tests/test_setup_lifecycle.py; uv run --group dev pytest -q tests/test_setup_lifecycle.py -n 4 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_setup_lifecycle.py::test_uninstall_lists_the_passage_s_lines
    FAILED tests/test_setup_lifecycle.py::test_setup_may_commit_the_passage_s_target
    ERROR tests/test_setup_lifecycle.py::test_drift_added - TypeError: _guide() m...
    ERROR tests/test_setup_lifecycle.py::test_drift_own - TypeError: _guide() mis...
    ERROR tests/test_setup_lifecycle.py::test_record_writes_the_manifest_shape - ...
    ERROR tests/test_setup_lifecycle.py::test_drift_without_manifest_is_two_way
    ERROR tests/test_setup_lifecycle.py::test_drift_refreshed - TypeError: _guide...
    ERROR tests/test_setup_lifecycle.py::test_drift_host_removed - TypeError: _gu...
    ERROR tests/test_setup_lifecycle.py::test_a_downgrade_proposes_nothing - Type...
    ERROR tests/test_setup_lifecycle.py::test_record_twice_is_identical - TypeErr...
    ERROR tests/test_setup_lifecycle.py::test_drift_removed - TypeError: _guide()...
    ERROR tests/test_setup_lifecycle.py::test_drift_edited_is_left_alone - TypeEr...
    ERROR tests/test_setup_lifecycle.py::test_retired_key_is_breaking - TypeError...
    ERROR tests/test_setup_lifecycle.py::test_record_keeps_created_and_ignore_line
    ERROR tests/test_setup_lifecycle.py::test_unknown_key_is_reported - TypeError...
    ERROR tests/test_setup_lifecycle.py::test_drift_conflict_both - TypeError: _g...
    ERROR tests/test_setup_lifecycle.py::test_a_refresh_keeps_every_other_block_as_written
    ERROR tests/test_setup_lifecycle.py::test_record_refuses_without_a_config_or_with_a_path_outside
    ERROR tests/test_setup_lifecycle.py::test_whitespace_alone_is_not_drift - Typ...
    ERROR tests/test_setup_lifecycle.py::test_drift_conflict_removed_but_edited

### Call 39

Command:
    grep -n "def _guide\|_guide(" tests/test_setup_lifecycle.py | head
Exit: 0
Stages: 0 0
Output:
    91:    (root / "AGENTS.md").write_text(_guide(root), encoding="utf-8", newline="\n")
    98:def _guide(root: Path) -> str:
    1122:def _guide(plugin: Path, text: str) -> None:
    1146:    _guide(plugin, REVIEW.replace("The contract.", "The contract, now longer."))
    1341:    (bare / "docs" / "GUIDE.md").write_text(_guide(bare), encoding="utf-8", newline="\n")

### Call 40

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_setup_lifecycle.py")
    s = p.read_text()
    s = s.replace('write_text(_guide(root), encoding', 'write_text(_with_passage(root), encoding')
    s = s.replace('def _guide(root: Path) -> str:', 'def _with_passage(root: Path) -> str:')
    s = s.replace('write_text(_guide(bare), encoding', 'write_text(_with_passage(bare), encoding')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_setup_lifecycle.py -n 4 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_setup_lifecycle.py::test_uninstall_lists_the_passage_s_lines
    FAILED tests/test_setup_lifecycle.py::test_a_missing_passage_keeps_the_nudge_until_setup_records
    FAILED tests/test_setup_lifecycle.py::test_setup_may_commit_the_passage_s_target
    3 failed, 86 passed in 2.03s

### Call 41

Command:
    uv run --group dev pytest -q tests/test_setup_lifecycle.py -k "passage" 2>&1 | grep -E "^E  |^>" | head -20
Exit: 0
Stages: 1 0 0
Output:
    >       assert [line for line in lines if line not in listed] == []
    E       AssertionError: assert ['## Changes ...hen told to.'] == []
    E
    E         Left contains 3 more items, first extra item: '## Changes go through sdlc'
    E         Use -v to get more diff
    >       assert sdlc.setup_nudge(repo) == "set up with 1.1.0, the plugin is 1.2.0  /sdlc:setup"
    E       AssertionError: assert None == 'set up with 1.1.0, the plugin is 1.2.0  /sdlc:setup'
    E        +  where None = <function setup_nudge at 0x10aed9b20>(PosixPath('<tmp>/pytest-of-<user>/pytest-7499/test_a_missing_passage_keeps_t0/repo'))
    E        +    where <function setup_nudge at 0x10aed9b20> = sdlc.setup_nudge
    >       assert code == 0, out["refusals"]
    E       AssertionError: ['docs/GUIDE.md: not a path setup writes']
    E       assert 1 == 0

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''def permissions_status(root: Path) -> tuple[str, str, str]:''',
    '''def passage_unasked(root: Path) -> bool:
        """Whether setup still has the passage to offer here (795): no guide file has it and the host
        hasn't declined it. Read as `guide_passage()` reads, the files alone, so the hook can afford it:
        `readiness`'s `passage` item and `setup_nudge()` both read it."""
        found = guide_passage(root)
        return found["present"] is None and not found["declined"]


    def permissions_status(root: Path) -> tuple[str, str, str]:''')
    rep('''    """Whether `drift()` found anything setup would draft from: with `land_unchosen()` and
        `direct_unchosen()`, the rule''', '''    """Whether `drift()` found anything setup would draft from: with `land_unchosen()`,
        `direct_unchosen()` and `passage_unasked()`, the rule''')
    rep('''    request defaults still unoffered (`direct_unchosen()`, 782). None when''',
        '''    request defaults still unoffered (`direct_unchosen()`, 782), or the guide's passage still
        unoffered (`passage_unasked()`, 795). None when''')
    rep('''        unasked = land_unchosen(root) or direct_unchosen(root)
    ''', '''        unasked = land_unchosen(root) or direct_unchosen(root) or passage_unasked(root)
    ''')
    rep('''    defaults until the file names a `direct` (`direct_unchosen()`, 782); `setup_nudge()` shares
        every rule."""''', '''    defaults until the file names a `direct` (`direct_unchosen()`, 782); a `passage` item asks
        until a guide file says changes start with `/sdlc:intent` or the host declines it
        (`passage_unasked()`, 795); `setup_nudge()` shares every rule."""''')
    # readiness: use passage_unasked's rule? keep item from guide_passage dict.
    # R10
    rep('''    `setup_owned()`), each doc of
        `HOST_DOCS` the config names (which `record` names once it exists: `--check` runs before
        it), `.sdlc/factory.toml`, the context docs it proposes edits to, the issue forms it offers,
        and a template override''', '''    `setup_owned()`), each doc of
        `HOST_DOCS` the config names (which `record` names once it exists: `--check` runs before
        it), `.sdlc/factory.toml`, the context docs it proposes edits to, the guide file it proposes
        the passage in (`guide_passage()`'s `target`), the issue forms it offers, and a template
        override''')
    rep('''    named = [docs.get("policy"), *(docs.get("context") or []), *(docs.get(k) for k in HOST_DOCS)]
    ''', '''    named = [docs.get("policy"), *(docs.get("context") or []), *(docs.get(k) for k in HOST_DOCS)]
        named.append(guide_passage(home)["target"])
    ''')
    # R9
    rep('''    mentions = []
        for rel in dict.fromkeys([cfg["docs"]["policy"], *cfg["docs"]["context"]]):
            path = home / rel if rel else None
            if path and path.is_file():
                for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                    if MENTIONS_RE.search(line):''', '''    mentions = []
        passage = {ln.strip() for ln in guide_passage(home)["text"].splitlines() if ln.strip()}
        for rel in dict.fromkeys([cfg["docs"]["policy"], *cfg["docs"]["context"]]):
            path = home / rel if rel else None
            if path and path.is_file():
                for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                    if MENTIONS_RE.search(line) or line.strip() in passage:''')
    p.write_text(s)
    EOF
    grep -n "def setup_writable" -A3 scripts/sdlc.py | head -4; uv run --group dev pytest -q tests/test_setup_lifecycle.py tests/test_readiness.py -n 4 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 33, in <module>
      File "<stdin>", line 6, in rep
    AssertionError:     `setup_owned()`), each doc of
        `HOST_DOCS` the config names (which `record` names once it exists: `--check` runs before
        it), `.sdlc/factory.toml`, the context docs it proposes edits to, the issue forms it offers,
        and a template override
    16939:def setup_writable(home: Path, cfg: dict) -> set[str]:
    16940-    """Every path setup may commit (436): what it owns (`setup_owned()`), each doc of
    16941-    `HOST_DOCS` the config names (which `record` names once it exists: `--check` runs before
    16942-    it), `.sdlc/factory.toml`, the context docs it proposes edits to, the issue forms it offers,
    FAILED tests/test_setup_lifecycle.py::test_uninstall_lists_the_passage_s_lines
    FAILED tests/test_setup_lifecycle.py::test_setup_may_commit_the_passage_s_target
    FAILED tests/test_setup_lifecycle.py::test_a_missing_passage_keeps_the_nudge_until_setup_records
    3 failed, 173 passed in 2.88s

### Call 43

Command:
    git diff --stat scripts/sdlc.py && python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''def permissions_status(root: Path) -> tuple[str, str, str]:''',
    '''def passage_unasked(root: Path) -> bool:
        """Whether setup still has the passage to offer here (795): no guide file has it and the host
        hasn't declined it. Read as `guide_passage()` reads, the files alone, so the hook can afford it:
        `readiness`'s `passage` item and `setup_nudge()` both read it."""
        found = guide_passage(root)
        return found["present"] is None and not found["declined"]


    def permissions_status(root: Path) -> tuple[str, str, str]:''')
    rep('''    """Whether `drift()` found anything setup would draft from: with `land_unchosen()` and
        `direct_unchosen()`, the rule''', '''    """Whether `drift()` found anything setup would draft from: with `land_unchosen()`,
        `direct_unchosen()` and `passage_unasked()`, the rule''')
    rep('''    request defaults still unoffered (`direct_unchosen()`, 782). None when''',
        '''    request defaults still unoffered (`direct_unchosen()`, 782), or the guide's passage still
        unoffered (`passage_unasked()`, 795). None when''')
    rep('''        unasked = land_unchosen(root) or direct_unchosen(root)
    ''', '''        unasked = land_unchosen(root) or direct_unchosen(root) or passage_unasked(root)
    ''')
    rep('''    defaults until the file names a `direct` (`direct_unchosen()`, 782); `setup_nudge()` shares
        every rule."""''', '''    defaults until the file names a `direct` (`direct_unchosen()`, 782); a `passage` item asks
        until a guide file says changes start with `/sdlc:intent` or the host declines it
        (`passage_unasked()`, 795); `setup_nudge()` shares every rule."""''')
    rep('''    it), `.sdlc/factory.toml`, the context docs it proposes edits to, the issue forms it offers,
        and a template override''', '''    it), `.sdlc/factory.toml`, the context docs it proposes edits to, the guide file it proposes
        the passage in (`guide_passage()`'s `target`), the issue forms it offers, and a template
        override''')
    rep('''    named = [docs.get("policy"), *(docs.get("context") or []), *(docs.get(k) for k in HOST_DOCS)]
    ''', '''    named = [docs.get("policy"), *(docs.get("context") or []), *(docs.get(k) for k in HOST_DOCS)]
        named.append(guide_passage(home)["target"])
    ''')
    rep('''    mentions = []
        for rel in dict.fromkeys([cfg["docs"]["policy"], *cfg["docs"]["context"]]):
            path = home / rel if rel else None
            if path and path.is_file():
                for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                    if MENTIONS_RE.search(line):''', '''    mentions = []
        passage = {ln.strip() for ln in guide_passage(home)["text"].splitlines() if ln.strip()}
        for rel in dict.fromkeys([cfg["docs"]["policy"], *cfg["docs"]["context"]]):
            path = home / rel if rel else None
            if path and path.is_file():
                for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                    if MENTIONS_RE.search(line) or line.strip() in passage:''')
    p.write_text(s)
    EOF
    sed -n "$(grep -n 'def setup_writable' scripts/sdlc.py | cut -d: -f1),+14p" scripts/sdlc.py; uv run --group dev pytest -q tests/test_setup_lifecycle.py tests/test_readiness.py -n 4 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed" | head -20
Exit: 0
Output:
     scripts/sdlc.py | 120 ++++++++++++++++++++++++++++++++++++++++++++++++++++----
     1 file changed, 112 insertions(+), 8 deletions(-)
    def setup_writable(home: Path, cfg: dict) -> set[str]:
        """Every path setup may commit (436): what it owns (`setup_owned()`), each doc of
        `HOST_DOCS` the config names (which `record` names once it exists: `--check` runs before
        it), `.sdlc/factory.toml`, the context docs it proposes edits to, the guide file it proposes
        the passage in (`guide_passage()`'s `target`), the issue forms it offers, and a template
        override `reset` deletes. Never anything under `work_rel()`: the register and
        the change folders are `inbox-commit`'s and close's."""
        docs = cfg["docs"]
        found = setup_owned(home) | {FACTORY_CONFIG.as_posix(), *ISSUE_FORMS}
        named = [docs.get("policy"), *(docs.get("context") or []), *(docs.get(k) for k in HOST_DOCS)]
        named.append(guide_passage(home)["target"])
        found |= {Path(p).as_posix() for p in named if isinstance(p, str) and p}
        work = work_rel(home)
        return {p for p in found if p != work and not p.startswith(f"{work}/")}

    176 passed in 3.36s

### Call 44

Command:
    uv run --group dev pytest -q tests/test_setup_lifecycle.py::test_a_missing_passage_keeps_the_nudge_until_setup_records 2>&1 | grep -E "^E  |^>|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    >       assert sdlc.setup_nudge(repo) == "set up with 1.1.0, the plugin is 1.2.0  /sdlc:setup"
    E       AssertionError: assert None == 'set up with 1.1.0, the plugin is 1.2.0  /sdlc:setup'
    E        +  where None = <function setup_nudge at 0x1080f34c0>(PosixPath('<tmp>/pytest-of-<user>/pytest-7502/test_a_missing_passage_keeps_t0/repo'))

### Call 45

Command:
    uv run --group dev pytest -q tests/test_setup_lifecycle.py::test_uninstall_lists_the_passage_s_lines 2>&1 | grep -E "^E  |^>|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    >       assert [line for line in lines if line not in listed] == []
    E       AssertionError: assert ['## Changes ...hen told to.'] == []
    E

### Call 46

Command:
    uv run --group dev pytest -q tests/test_setup_lifecycle.py::test_setup_may_commit_the_passage_s_target 2>&1 | grep -E "^E  |^>|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    >       assert code == 0, out["refusals"]
    E       AssertionError: ['docs/GUIDE.md: not a path setup writes']
    E       assert 1 == 0

### Call 47

Command:
    uv run --group dev pytest -q tests/test_setup_lifecycle.py tests/test_readiness.py tests/test_evals.py tests/test_update.py tests/test_config_resolution.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_modules.py -n 6 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_factory_docs.py::test_reference_names_every_docs_key - Asse...
    1 failed, 640 passed in 10.24s

### Call 48

Command:
    grep -n "^\[docs\]" -A40 docs/REFERENCE.md | head -60; grep -n "AGENTS.md" docs/REFERENCE.md | head -30; grep -n "^## \|^### " docs/REFERENCE.md | head -60
Exit: 0
Stages: 0 0
Output:
    805:### Whether the factory is enabled: `config`'s `factory`
    822:### The environment a host's command gets
    839:### The machine's share: `SDLC_CPUS`
    924:### A host resource the check waits on: the factory's `[park]`
    962:## The docs
    1119:## Templates: `.sdlc/templates/`
    1155:## After an update: refresh, reset, uninstall
    1329:### Fitting the settings to your history: `/sdlc:setup tune`
    1372:## `.sdlc/work/` and worktrees
    1528:## [2026-10-04-1] [idea] The entry as it becomes
    1532:## [2026-10-05-1] [idea] A new entry
    2441:### Going on with a change on another machine: `sdlc.py checkout`
    2480:## Numbering
    2507:## Trackers
    2571:## The project doc
    2600:## The product doc
    2648:## Releases
    2848:## Retrospectives
    3607:### A survey of tests and structure: `/sdlc:survey`
    3644:## Metrics

### Call 49

Command:
    sed -n 1090,1118p docs/REFERENCE.md; sed -n 1310,1330p docs/REFERENCE.md
Exit: 0
Output:
    missing from a settings file written before: readiness reports it under `permissions.missing`, and
    setup proposes it on its next run. The old `check` rule allows nothing that exists, and setup
    leaves it. The factory's agent that weighs each round's findings is now the arbiter, and
    `[models] verifier` is now `[models] arbiter`, with no shim: the old line is an unknown role,
    warned about, and the arbiter runs on `[models] arbiter` or its default, `sonnet`.

    **`/sdlc:setup reset <doc | template | all>`** puts the default back: a doc with its prompts
    filled as a first setup fills them, after a diff of every block of yours it loses; a template
    override by deleting it (`sdlc.py reset <name>`, which refuses any other path, and an override with
    uncommitted edits).

    **`/sdlc:uninstall`** removes what setup wrote: the committed files in `.sdlc/`, the plugin's
    allow rules in `.claude/settings.json` (every other key and rule kept), and the
    `.claude/worktrees/` line when the record says setup added it. It refuses while a change is open,
    stands in a worktree, or is shipped and not closed, and while anything it would remove has
    uncommitted edits, so history keeps everything it removes. It leaves `.sdlc/work/`, `AGENTS.md` and
    `CLAUDE.md` (listing their lines that name the plugin), the tracker's issues, tags and history,
    and commits nothing. A later setup numbers on from that history.

    ### Fitting the settings to your history: `/sdlc:setup tune`

### Call 50

Command:
    grep -rn "def .*read_only\|READONLY\|SAFE_COMMANDS\|def check_refusal\|def _readonly" plugins/factory/scripts/*.py scripts/*.py | head; ls .sdlc/work/ | tail -5; find .sdlc/work -name checks.md | tail -3
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:2779:def read_only_command(text: str, checkout: Path) -> str | None:
    795-guide-file-names-the-process

### Call 51

Command:
    sed -n "$(grep -n 'def read_only_command' plugins/factory/scripts/landing.py | cut -d: -f1),+60p" plugins/factory/scripts/landing.py; grep -n "^READ_ONLY_TOOLS\|^CHECK_TOOLS\|READ_ONLY_[A-Z]* = " plugins/factory/scripts/landing.py | head
Exit: 0
Output:
                    or (short and follows & set(word[1:]))
                    or (word.startswith("-") and GREP_FOLLOWS_ACTION in word)
                    or word == GREP_FOLLOWS_ACTION
                ):
                    return f"`{word}` makes grep follow symlinks, which can lead out of the checkout"
                if program in GREPS and (name in GREP_REFUSED_LONG or word.startswith("---")):
                    return (
                        f"`{word}` makes grep (ugrep) run a program, write a file, or read options "
                        f"or file names from one"
                    )
                values = [word]
                if word.startswith("-"):
                    values = [word.partition("=")[2]] if "=" in word else []
                    if not values and not word.startswith("--") and len(word) > 2:
                        values = [word[2:]]
                    if program in GREPS and short:
                        values += [word[i + 1 :].lstrip("=") for i in range(2, len(word))
    2692:READ_ONLY_PROGRAMS = frozenset({"grep", "ugrep", "cat", "head", "tail", "wc", "test", "[", "true",
    2694:READ_ONLY_GIT = frozenset({"log", "show", "diff"})
    2721:READ_ONLY_REFUSED = frozenset(">`$\\(){}<")

### Call 52

Command:
    sed -n 2685,2725p plugins/factory/scripts/landing.py
Exit: 0
Output:
    # characters after its `--` (`GREP_FOLLOWS_MIN`) that begins one of these is refused (`--der` on,
    # ugrep's own `--dereference` among them), with `=value` or not.
    GREP_FOLLOWS_LONG = ("--dereference-recursive", "--dereference-files")
    GREP_FOLLOWS_MIN = 3
    # ugrep's `-d`/`--directories` action that follows links: refused wherever a word holds it, as
    # the option's value or the word after `-d`, a pattern of that text included.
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

### Call 53

Command:
    grep --version | head -1; grep -qzE '## Step 2 — Ask only about the gaps.*Propose an answer for each.*## Step 3 — Draft everything' skills/setup/drafts.md && echo spans; grep -qzE '## Step 3 — Draft everything.*Propose an answer for each.*## The auto' skills/setup/drafts.md && echo WRONG || echo ordered; git grep -n "grep -qzE" -- '.sdlc/work' | head -3; git log --all --oneline -S"grep -qzE" -- '*checks.md' | head -3
Exit: 0
Stages: 141 0
Output:
    ugrep 7.8.4 aarch64-apple-macosx +neon/AArch64; -P:pcre2jit; -z:zlib,bzip2,zstd,brotli,7z,tar/pax/cpio/zip
    ordered
    332fcbe7 Close 784-unowned-pull-requests-in-status
    cf0ca39c Status and the board list open pull requests that no change owns
    82fb5255 Close 782-setup-applies-pull-request-defaults

### Call 54

Command:
    git show 82fb5255^2:.sdlc/work/782-setup-applies-pull-request-defaults/checks.md 2>/dev/null | head -60 || git show 82fb5255 --stat | head
Exit: 0
Stages: 128 0
Output:
    (Bash completed with no output)

### Call 55

Command:
    git show 82fb5255 --stat | grep checks; git show 82fb5255^:.sdlc/work/782-setup-applies-pull-request-defaults/checks.md | sed -n 1,80p
Exit: 0
Stages: 0 0
Output:
    grep -qzE 'sdlc\.py[[:space:]]+allow-auto-merge' skills/setup/drafts.md
    grep -qzE 'turns[[:space:]]+the[[:space:]]+setting[[:space:]]+on[[:space:]]+at[[:space:]]+once' skills/setup/pull-request.md
    ```

    ## the docs name the pull request defaults

    R12: REFERENCE.md's landing, switch and update paragraphs and CONTRIBUTING.md's tracker list are
    prose only a revert could lose.

    ```sh
    grep -qzE 'Unset,[[:space:]]+or[[:space:]]+`"none"`,[[:space:]]+nobody[[:space:]]+may' docs/REFERENCE.md
    grep -qzE '"none"[[:space:]]+or[[:space:]]+unset[[:space:]]+=[[:space:]]+nobody' docs/REFERENCE.md
    grep -qF '`pr_defaults`' docs/REFERENCE.md
    grep -qzE 'allow-auto-merge`[[:space:]]+after' docs/REFERENCE.md
    grep -qzE '`auto-merge[[:space:]]+waits[[:space:]]+on`' docs/REFERENCE.md
    grep -qzE 'offered[[:space:]]+the[[:space:]]+same[[:space:]]+defaults[[:space:]]+once' docs/REFERENCE.md
    grep -qzE '`direct`[[:space:]]+question' docs/REFERENCE.md
    grep -qzE '`merge_requirements\(base,[[:space:]]+timeout\)`' docs/CONTRIBUTING.md
    grep -qF '`allow_auto_merge(timeout)`' docs/CONTRIBUTING.md
    ```

### Call 56

Command:
    sed -n 1,40p docs/FEATURES.md; grep -n "setup\b\|landing question\|direct" docs/FEATURES.md | head -20
Exit: 0
Stages: 0 0
Output:
    61:- **`allow-auto-merge`**: `sdlc.py allow-auto-merge`, which turns on GitHub's *Allow auto-merge* for the whole repo, the one setting on GitHub the plugin changes: run by `/sdlc:setup` alone, after a yes whose question named it, where a `
    62:- **`checkout`**: `sdlc.py checkout <NNN>`, which makes the worktree of a change whose branch is on the remote, so it goes on from this machine: it checks that the branch holds the change, makes close's record of a pull request it waits
    70:- **`validation`**: did we build the right thing: the milestones and the product's outcomes, which the retro judges. Never a check of the code. Specified: `guide/process.md`. Depends on: `retro`, `direction`, `outcome`.
    75:- **`proposed:`**: the proposed intents a change opens, on its intent (`proposed: [I3]`), written by `/sdlc:intent I3` from a `- I3.` line of the direction doc, which the next retrospective's follow-through reads to score the proposal. S
    79:- **`retro`**: the outermost loop: a look across every change and release since the last retrospective, ending in one `Retrospective` commit. Specified: `guide/process.md`. Depends on: `change`, `direction`.
    80:- **`direction`**: the doc of goals, milestones and the next major release that the retro keeps. Specified: `templates/direction.md`. Depends on: `outcome`.
    82:- **`drift`**: what a newer plugin changed in a doc setup copied, told apart from what the host changed, so setup can propose a refresh. Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:setup`.
    83:- **`tune`**: `sdlc.py tune`, which prints each config key with its value, its default and the figures the last 30 closed changes hold for it, each with its `n` or why it is unmeasured. `/sdlc:setup tune` reads it and proposes config edi
    87:- **`tell`**: the person's words written into a running factory change's `decisions.md` while it builds, by `factory.py tell`: a direction (`- [x] R<n> (person, direction): …`), or their answer to a finding an agent raised (`- FINDING:`)
    92:- **`command-run`**: the wrapper each factory session's `CLAUDE_CODE_SHELL_PREFIX` hands every shell command to, since agents hold per command by default: a Bash call, a heredoc or a `<` redirect included, holds an agent's slot of the ma
    115:- **`/sdlc:retro`**: runs the retrospective's passes over history and commits the direction doc, the register and its report. Specified: `skills/retro/SKILL.md`. Depends on: `retro`, `surface`.
    117:- **`/sdlc:setup`**: sets a repo up for the plugin, or refreshes what an update changed under it, and commits what it wrote behind its one yes; with `tune`, it fits the settings to what the repo's history shows; with `register`, it move
    118:- **`/sdlc:uninstall`**: takes setup's files and lines back out of a repo. Specified: `skills/uninstall/SKILL.md`. Depends on: `/sdlc:setup`.
    119:- **`/sdlc:update`**: prints the steps that take a newer release in this repo (`sdlc.py update`), and runs its `claude plugin update` commands after its WAIT. Specified: `skills/update/SKILL.md`. Depends on: `/sdlc:setup`, `the update c
    120:- **`the update check`**: the plugin's one hook, at a session's start: it prints one line when a newer release is out (`sdlc.py update --hook`), else when this repo's setup has something to draft, checks at most once a day, and only adv
    128:- **`/sdlc-factory:autopilot`**: runs the factory from seed to landing while the person is away, behind one approval of the run's goal (from the direction doc, a register theme, or the person's own) and bounds: it plans the register's s
    130:- **`/sdlc-factory:tune`**: puts each `.sdlc/factory.toml` setting beside what the factory's own run records show over the last 30 closed changes (`factory.py tune`, read-only: each reviewer's kept and dropped lines, rounds by depth, ea
    146:- **`Tier 0`**: trivial: a typo or a one-line fix; no folder, committed directly. Specified: `guide/process.md`. Depends on: nothing.
    204:- **`direction doc`**: the goals, milestones and next major release the retro keeps. Specified: `templates/direction.md`. Depends on: `direction`.
    231:- **`Sdlc-LandedVia`**: a change that landed through a pull request (`way=pr`), and how many commits of its own sit before its `Close` commit (`commits=`), so its size is counted from where it landed, or one a qualifying account landed

### Call 57

Command:
    git status --short && uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -15
Exit: 0
Stages: 0 0
Output:
     M evals/fixtures/set-up/change/AGENTS.md
     M scripts/sdlc.py
     M tests/test_readiness.py
     M tests/test_setup_lifecycle.py
    ?? .sdlc/work/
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

### Call 58

Command:
    uv run --quiet --script scripts/sdlc.py accept 795 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
          "exit": 1,
          "passed": false,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": false,
      "timed_out": false,
      "base": "332fcbe78a55060dd33e8d66fe5be4d846efd18d",
      "problems": [],
      "warnings": [
        "checks.md: ## The reference names the passage: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>",
        "checks.md: ## This repo has the passage: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>",
        "checks.md: ## The feature map names the passage: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"
      ]
    }

### Call 59

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/795-guide-file-names-the-process/checks.md")
    s = p.read_text()
    old13 = s[s.index("grep -qF 'guide_passage = true ' docs/REFERENCE.md"):s.index("```\n\n## This repo")]
    new13 = """grep -qzE 'guide_passage[[:space:]]+=[[:space:]]+true[[:space:]]+#' docs/REFERENCE.md
    grep -qzE '\\*\\*The[[:space:]]+guide[[:space:]]+passage\\.\\*\\*' docs/REFERENCE.md
    grep -qzE '##[[:space:]]+Changes[[:space:]]+go[[:space:]]+through[[:space:]]+sdlc' docs/REFERENCE.md
    grep -qzE '`passage`[[:space:]]+item' docs/REFERENCE.md
    grep -qF '`docs.guide_passage = false`' docs/REFERENCE.md
    grep -qzE 'only[[:space:]]+imports' docs/REFERENCE.md
    grep -qzE "the[[:space:]]+passage's[[:space:]]+lines" docs/REFERENCE.md
    """
    s = s.replace(old13, new13)
    old14 = s[s.index("grep -qxF '## Changes go through sdlc' AGENTS.md"):s.index("```\n\n## The feature map")]
    new14 = """grep -qzE '##[[:space:]]+Changes[[:space:]]+go[[:space:]]+through[[:space:]]+sdlc' AGENTS.md
    grep -qzE "A[[:space:]]+change[[:space:]]+to[[:space:]]+this[[:space:]]+repo's[[:space:]]+code,[[:space:]]+config[[:space:]]+or[[:space:]]+tooling[[:space:]]+starts[[:space:]]+with[[:space:]]+\\`/sdlc:intent\\`,[[:space:]]+which[[:space:]]+sizes[[:space:]]+it[[:space:]]+and" AGENTS.md
    grep -qzE 'opens[[:space:]]+it[[:space:]]+as[[:space:]]+a[[:space:]]+change\\.[[:space:]]+Only[[:space:]]+a[[:space:]]+Tier[[:space:]]+0[[:space:]]+change' AGENTS.md
    grep -qzE '`\\.sdlc/SDLC\\.md`[[:space:]]+has[[:space:]]+the[[:space:]]+tiers\\.[[:space:]]+Asked[[:space:]]+for[[:space:]]+work[[:space:]]+with[[:space:]]+no[[:space:]]+word[[:space:]]+about[[:space:]]+the[[:space:]]+process,[[:space:]]+offer[[:space:]]+`/sdlc:intent`' AGENTS.md
    grep -qzE 'first,[[:space:]]+and[[:space:]]+go[[:space:]]+without[[:space:]]+it[[:space:]]+only[[:space:]]+when[[:space:]]+told[[:space:]]+to\\.' AGENTS.md
    """
    s = s.replace(old14, new14)
    s = s.replace("""grep -F -- '- **`guide passage`**: ' docs/FEATURES.md | grep -qF 'Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:setup`'""",
    """grep -qzE '\\*\\*`guide[[:space:]]+passage`\\*\\*:.*Specified:[[:space:]]+`docs/REFERENCE\\.md`\\.[[:space:]]+Depends[[:space:]]+on:[[:space:]]+`/sdlc:setup`' docs/FEATURES.md""")
    p.write_text(s)
    EOF
    sed -n '/## This repo/,$p' .sdlc/work/795-guide-file-names-the-process/checks.md
Exit: 0
Output:
    R14: this repo's own `AGENTS.md` holds the passage as setup renders it for `.sdlc/SDLC.md`, a few
    lines only a revert could take out. `readiness` reads the passage as present wherever a guide file
    names `/sdlc:intent` (`test_the_passage_names_the_configured_process_doc`), so these lines are what
    keeps its `passage` item `ok` here.

    ```sh
    grep -qzE '##[[:space:]]+Changes[[:space:]]+go[[:space:]]+through[[:space:]]+sdlc' AGENTS.md
    grep -qzE "A[[:space:]]+change[[:space:]]+to[[:space:]]+this[[:space:]]+repo's[[:space:]]+code,[[:space:]]+config[[:space:]]+or[[:space:]]+tooling[[:space:]]+starts[[:space:]]+with[[:space:]]+\`/sdlc:intent\`,[[:space:]]+which[[:space:]]+si
    grep -qzE 'opens[[:space:]]+it[[:space:]]+as[[:space:]]+a[[:space:]]+change\.[[:space:]]+Only[[:space:]]+a[[:space:]]+Tier[[:space:]]+0[[:space:]]+change' AGENTS.md
    grep -qzE '`\.sdlc/SDLC\.md`[[:space:]]+has[[:space:]]+the[[:space:]]+tiers\.[[:space:]]+Asked[[:space:]]+for[[:space:]]+work[[:space:]]+with[[:space:]]+no[[:space:]]+word[[:space:]]+about[[:space:]]+the[[:space:]]+process,[[:space:]]+offer
    grep -qzE 'first,[[:space:]]+and[[:space:]]+go[[:space:]]+without[[:space:]]+it[[:space:]]+only[[:space:]]+when[[:space:]]+told[[:space:]]+to\.' AGENTS.md
    ```

    ## The feature map names the passage

    R15: the `guide passage` entry in `docs/FEATURES.md` is a few lines only a revert could take out.

    ```sh
    grep -qzE '\*\*`guide[[:space:]]+passage`\*\*:.*Specified:[[:space:]]+`docs/REFERENCE\.md`\.[[:space:]]+Depends[[:space:]]+on:[[:space:]]+`/sdlc:setup`' docs/FEATURES.md
    ```

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/795-guide-file-names-the-process/checks.md")
    s = p.read_text()
    old = """grep -qzE "A[[:space:]]+change[[:space:]]+to[[:space:]]+this[[:space:]]+repo's[[:space:]]+code,[[:space:]]+config[[:space:]]+or[[:space:]]+tooling[[:space:]]+starts[[:space:]]+with[[:space:]]+\\`/sdlc:intent\\`,[[:space:]]+which[[:space:]]+sizes[[:space:]]+it[[:space:]]+and" AGENTS.md"""
    assert old in s
    s = s.replace(old, """grep -qzE 'A[[:space:]]+change[[:space:]]+to[[:space:]]+this[[:space:]]+repo.s[[:space:]]+code,[[:space:]]+config[[:space:]]+or[[:space:]]+tooling[[:space:]]+starts[[:space:]]+with[[:space:]]+`/sdlc:intent`,[[:space:]]+which[[:space:]]+sizes[[:space:]]+it[[:space:]]+and' AGENTS.md""")
    old = '''grep -qzE "the[[:space:]]+passage's[[:space:]]+lines" docs/REFERENCE.md'''
    assert old in s
    s = s.replace(old, "grep -qzE 'the[[:space:]]+passage.s[[:space:]]+lines' docs/REFERENCE.md")
    p.write_text(s)
    EOF
    uv run --quiet --script plugins/factory/scripts/factory.py --help >/dev/null 2>&1; uv run --quiet --script scripts/sdlc.py accept 795 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); [print(c['name'], c['exit']) for c in d['checks']]; print(d['warnings'], d['problems'])"
Exit: 0
Stages: 1 0
Output:
    Setup drafts and asks about the passage 1
    The reference names the passage 1
    This repo has the passage 1
    The feature map names the passage 1
    ["checks.md: ## The reference names the passage: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"] []

### Call 61

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/795-guide-file-names-the-process/checks.md")
    s = p.read_text()
    old = "grep -qF '`docs.guide_passage = false`' docs/REFERENCE.md"
    assert old in s
    s = s.replace(old, "grep -qzE '`docs\\.guide_passage[[:space:]]+=[[:space:]]+false`' docs/REFERENCE.md")
    p.write_text(s)
    EOF
    grep -n "read_only_command" tests/*.py | head -3
Exit: 0
Stages: 0 0
Output:
    tests/test_acceptance.py:522:    assert factory.landing.read_only_command(shape, ROOT) is None, shape
    tests/test_autopilot.py:2504:    """R21, 635 R1: acceptance checks every one of which `read_only_command()` passes run
    tests/test_defaults.py:317:        assert factory.landing.read_only_command(shape, ROOT) is None, shape

### Call 62

Command:
    sed -n 300,320p tests/test_defaults.py; grep -n "^factory = \|def _load_factory\|^def _factory" tests/test_defaults.py | head
Exit: 0
Stages: 1 0
Output:
        block = re.search(r"```sh\n(.*?)\n```", _text("templates/checks.md"), re.DOTALL)
        assert block, "templates/checks.md has no sh block"
        return re.findall(r"`([^`\n]+)`", block.group(1))


    def test_the_checks_templates_shapes_pass_the_read_only_list() -> None:
        """652 R1: every shape the template prescribes is one the factory's precheck runs unattended,
        so a builder following it writes a check no person has to run; none is a `tr` pipeline."""
        path = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
        spec = importlib.util.spec_from_file_location("factory_shapes", path)
        factory = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(factory)
        shapes = [s.replace("<file>", "README.md") for s in _check_shapes()]
        assert len(shapes) >= 3, shapes
        for shape in shapes:
            assert "tr " not in shape, shape
            assert factory.landing.read_only_command(shape, ROOT) is None, shape


    def test_the_prescribed_check_shapes_behave(tmp_path: Path) -> None:

### Call 63

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, re
    from pathlib import Path
    ROOT = Path.cwd()
    spec = importlib.util.spec_from_file_location("f", ROOT/"plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
    text = (ROOT/".sdlc/work/795-guide-file-names-the-process/checks.md").read_text()
    for name, block in re.findall(r"^## (.+?)\n.*?```sh\n(.*?)\n```", text, re.S|re.M):
        print(name, "->", f.landing.read_only_command(block, ROOT))
    EOF
Exit: 0
Output:
    Setup drafts and asks about the passage -> None
    The reference names the passage -> None
    This repo has the passage -> None
    The feature map names the passage -> None

### Call 64

Command:
    uv run --quiet --script scripts/sdlc.py readiness | python3 -c "import json,sys; d=json.load(sys.stdin); print([i for i in d['items'] if i['name']=='passage'])"; grep -n "drift\|setup" docs/FEATURES.md | sed -n 1,5p | cut -c1-120; grep -n "^## \|^### " docs/FEATURES.md
Exit: 0
Output:
    [{'name': 'passage', 'status': 'ok', 'detail': 'AGENTS.md', 'required': False}]
    61:- **`allow-auto-merge`**: `sdlc.py allow-auto-merge`, which turns on GitHub's *Allow auto-merge* for the whole repo,
    62:- **`checkout`**: `sdlc.py checkout <NNN>`, which makes the worktree of a change whose branch is on the remote, so it
    82:- **`drift`**: what a newer plugin changed in a doc setup copied, told apart from what the host changed, so setup can
    83:- **`tune`**: `sdlc.py tune`, which prints each config key with its value, its default and the figures the last 30 cl
    116:- **`/sdlc:survey`**: reads the costliest test files and the code units they pay for, from the last committed retros
    52:## Vocabulary
    97:## Skills
    133:## Stages
    144:## Tiers
    150:## Impacts
    157:## Nits
    164:## Review passes
    177:## The board
    192:## Tracking documents
    207:## Trailers
    243:## The retro's figures

### Call 65

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/FEATURES.md")
    s = p.read_text()
    anchor = "- **`tune`**: `sdlc.py tune`"
    assert s.count(anchor) == 1
    entry = ("- **`guide passage`**: the few lines `/sdlc:setup` drafts into a repo's guide file (`AGENTS.md` or "
    "`CLAUDE.md`, never one that only imports another) saying a change starts with `/sdlc:intent`, Tier 0 "
    "aside, and naming the process doc; `readiness` reads it as there once a guide file names `/sdlc:intent` "
    "in any words, setup offers it once, and `[docs] guide_passage = false` is the host's no. "
    "Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:setup`, `Tier 0`.\n")
    s = s.replace(anchor, entry + anchor)
    p.write_text(s)
    EOF
    sed -n "$(grep -n 'def test_the_feature_map_points_at_real_things' tests/test_feature_map.py | cut -d: -f1),+30p" tests/test_feature_map.py
Exit: 0
Output:
                named = re.findall(r"`([^`]+)`", depends[1])
                assert named, f"{term}: Depends on: names no term"
                assert set(named) <= set(entries) - {term}, f"{term}: {set(named) - set(entries)}"
        text = _text(FEATURES)
        graph = re.search(r"```mermaid\n(graph [A-Z]{2}\n.*?)```", text, re.S)
        assert graph, "one Mermaid graph"
        sections = re.findall(r"^## (.+)$", text, re.M)
        assert sorted(NODE_RE.findall(graph[1])) == sorted(sections)


    def test_every_overlap_marker_parses() -> None:
        """431 R12: every `Overlaps:` clause in the map reads through `overlap_markers()`, the one
        reader, with no problem; and the reader refuses an unknown kind or state, a malformed marker,
        a clause not right before `Specified:`, and a built-in named twice on one entry."""
        text = _text(FEATURES)
        rows, problems = sdlc.retro.overlap_markers(text)
        assert problems == []
        assert len(rows) == text.count("` (unevaluated)") + text.count("` (keep)") + text.count(
            "` (wrap)"
        )

### Call 66

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''insights = ".sdlc/INSIGHTS.md"              # the default: your own synthesis questions for /sdlc:retro; off while absent
    ''', '''insights = ".sdlc/INSIGHTS.md"              # the default: your own synthesis questions for /sdlc:retro; off while absent
    guide_passage = true                        # the default: setup offers the guide passage; false = you said no, never offered again
    ''')
    rep('''`/sdlc:setup` writes in a repo with neither. Then set `docs.policy = "AGENTS.md"`, since the
    `CLAUDE.md` holds no invariants of its own.
    ''', '''`/sdlc:setup` writes in a repo with neither. Then set `docs.policy = "AGENTS.md"`, since the
    `CLAUDE.md` holds no invariants of its own.

    **The guide passage.** Setup also drafts a short section into the guide, so a session (Claude
    Code or another agent) knows changes here go through the process before it is asked for one. With
    your process doc named by the path `docs.process` gives, it reads:

    ```markdown
    ## Changes go through sdlc

    A change to this repo's code, config or tooling starts with `/sdlc:intent`, which sizes it and
    opens it as a change. Only a Tier 0 change (a typo, a comment, formatting) goes without, and
    `.sdlc/SDLC.md` has the tiers. Asked for work with no word about the process, offer `/sdlc:intent`
    first, and go without it only when told to.
    ```

    It goes in one file, the one that holds the guide: `docs.policy` when a session loads it, else
    `AGENTS.md`, `CLAUDE.md` or `.claude/CLAUDE.md`, whichever first holds more than `@path` imports,
    else the file an import-only one names, else the `AGENTS.md` setup creates. Never also in a
    `CLAUDE.md` that only imports it. In a repo with no guide file it is a section of the new
    `AGENTS.md`; in one with a guide it is a proposed addition, shown as a diff, which you accept,
    reword or leave out. A guide has it when any line of `docs.policy`, `CLAUDE.md`,
    `.claude/CLAUDE.md` or `AGENTS.md` names `/sdlc:intent`, in any words, or a line of a file one of
    them only imports, read from that file's folder and never outside the repo; a guide that only
    names the process doc's path doesn't count, and nor does a README in `docs.context`. `readiness`
    reports it as its `passage` item: `ok` with the file that has it, `missing` with where setup would
    put it, which keeps setup from `complete`, or `ok` when you said no. A no is written as
    `docs.guide_passage = false` under `[docs]`, so neither a later setup nor an update offers it
    again; a passage you reworded, still naming `/sdlc:intent`, is never proposed back. A repo set up
    before the passage existed is offered it on its next `/sdlc:setup`, and `/sdlc:status` points there
    once, with the setup line it shows after an update.
    ''')
    rep('''uncommitted edits, so history keeps everything it removes. It leaves `.sdlc/work/`, `AGENTS.md` and
    `CLAUDE.md` (listing their lines that name the plugin), the tracker's issues, tags and history,
    and commits nothing.''', '''uncommitted edits, so history keeps everything it removes. It leaves `.sdlc/work/`, `AGENTS.md` and
    `CLAUDE.md` (listing their lines that name the plugin, the passage's lines among them, *The guide
    passage*), the tracker's issues, tags and history, and commits nothing.''')
    p.write_text(s)
    EOF
    uv run --quiet --script scripts/sdlc.py accept 795 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); [print(c['name'], c['exit']) for c in d['checks']]; print(d['warnings'], d['problems'])"
Exit: 0
Stages: 1 0
Output:
    Setup drafts and asks about the passage 1
    The reference names the passage 0
    This repo has the passage 0
    The feature map names the passage 0
    [] []

### Call 67

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/setup/drafts.md")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''no: a yes adds one prompt to every change. A no writes nothing.
    ''', '''no: a yes adds one prompt to every change. A no writes nothing.

    **Then the guide passage, whenever `readiness`'s `passage` item is `missing`**, a first setup
    included: show `passage.text`, then ask "Should `<passage.target>` say that changes here start
    with `/sdlc:intent`? (yes / no)". Propose yes: a session given a plain request reads the guide, and
    the skills' descriptions alone didn't stop one going round the process. A no drafts
    `guide_passage = false` under `[docs]` in `.sdlc/config.toml`, with a comment saying it was asked
    at setup, so it is never asked again. This question approves nothing: it decides what Step 3
    drafts, and Step 6 says which answer was given.
    ''')
    rep('''additions to that one as a diff. If the human would rather keep invariants out of it, set
      `docs.policy` to a separate file instead.
    ''', '''additions to that one as a diff. If the human would rather keep invariants out of it, set
      `docs.policy` to a separate file instead. On a yes to the guide passage, Step 3 drafts
      `passage.text` into `passage.target`: as its own section of a new `AGENTS.md`, or as a diff adding
      it as its own section to the existing file. Never also into a `CLAUDE.md` that only imports it,
      and never again while `passage.present` is set. A rewording the human asks for keeps
      `/sdlc:intent`, which is what `readiness` reads it by.
    ''')
    p.write_text(s)
    EOF
    grep -n "drafts" .sdlc/work/795-guide-file-names-the-process/checks.md | head -3; uv run --quiet --script scripts/sdlc.py accept 795 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); [print(c['name'], c['exit']) for c in d['checks']]; print(d['warnings'], d['problems'])"
Exit: 0
Stages: 1 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 19, in <module>
      File "<stdin>", line 6, in rep
    AssertionError: additions to that one as a diff. If the human would rather keep invariants out of it, set
      `docs.policy` to a separate file instead.

    13:## Setup drafts and asks about the passage
    19:grep -qzE 'Should[[:space:]]+`<passage\.target>`[[:space:]]+say[[:space:]]+that[[:space:]]+changes[[:space:]]+here[[:space:]]+start[[:space:]]+with[[:space:]]+`/sdlc:intent`\?[[:space:]]+\(yes[[:space:]]+/[[:space:]]+no\)' skills/setup/d
    20:grep -qzE 'guide_passage[[:space:]]+=[[:space:]]+false' skills/setup/drafts.md
    Setup drafts and asks about the passage 1
    The reference names the passage 0
    This repo has the passage 0
    The feature map names the passage 0
    [] []

### Call 68

Command:
    grep -n "keep invariants out" -B2 -A2 skills/setup/drafts.md
Exit: 0
Output:
    243-  in `.sdlc/config.toml`, since that `CLAUDE.md` holds no invariants. When the repo has either
    244-  file, never rewrite it and never add the other: propose the Invariants section, or other
    245:  additions, to that one as a diff. If the human would rather keep invariants out of it, set
    246-  `docs.policy` to a separate file instead.
    247-- **`.claude/settings.json`**: the rules `readiness` lists under `permissions.missing`, merged into

### Call 69

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/setup/drafts.md")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''no: a yes adds one prompt to every change. A no writes nothing.
    ''', '''no: a yes adds one prompt to every change. A no writes nothing.

    **Then the guide passage, whenever `readiness`'s `passage` item is `missing`**, a first setup
    included: show `passage.text`, then ask "Should `<passage.target>` say that changes here start
    with `/sdlc:intent`? (yes / no)". Propose yes: a session given a plain request reads the guide, and
    the skills' descriptions alone didn't stop one going round the process. A no drafts
    `guide_passage = false` under `[docs]` in `.sdlc/config.toml`, with a comment saying it was asked
    at setup, so it is never asked again. This question approves nothing: it decides what Step 3
    drafts, and Step 6 says which answer was given.
    ''')
    rep('''  additions, to that one as a diff. If the human would rather keep invariants out of it, set
      `docs.policy` to a separate file instead.
    ''', '''  additions, to that one as a diff. If the human would rather keep invariants out of it, set
      `docs.policy` to a separate file instead. On a yes to the guide passage, Step 3 drafts
      `passage.text` into `passage.target`: as its own section of a new `AGENTS.md`, or as a diff adding
      it as its own section to the existing file. Never also into a `CLAUDE.md` that only imports it,
      and never again while `passage.present` is set. A rewording the human asks for keeps
      `/sdlc:intent`, which is what `readiness` reads it by.
    ''')
    p.write_text(s)
    EOF
    uv run --quiet --script scripts/sdlc.py accept 795 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); [print(c['name'], c['exit'], c['left']) for c in d['checks']]; print(d['warnings'], d['problems'])"
Exit: 0
Stages: 0 0
Output:
    Setup drafts and asks about the passage 0 []
    The reference names the passage 0 []
    This repo has the passage 0 []
    The feature map names the passage 0 []
    [] []

### Call 70

Command:
    uv run --quiet --script scripts/sdlc.py drift | python3 -c "import json,sys; d=json.load(sys.stdin); print({k: d[k] for k in ('breaking','refresh','report')})"; grep -rn "def test.*drift" tests/test_defaults.py | head -5
Exit: 0
Stages: 0 0
Output:
    {'breaking': [], 'refresh': [], 'report': [{'what': 'config', 'where': 'docs.guide_passage', 'class': 'new', 'default': True, 'detail': 'new since 2.4.0; docs/REFERENCE.md says what it does'}]}
    tests/test_defaults.py:418:def test_drift_lines_name_each_fix() -> None:

### Call 71

Command:
    grep -rn "sdlc.py drift\|drift(ROOT)\|\"drift\"" tests/*.py check.sh | head -10; git log --oneline -3 -- .sdlc/setup.json
Exit: 0
Output:
    tests/test_adoption.py:912:    found = run("drift")
    tests/test_defaults.py:395:            fix = e.get("detail") or "see `sdlc.py drift`"
    tests/test_defaults.py:404:    found = sdlc.drift(ROOT)
    tests/test_metrics.py:2736:    assert fields["revisions"] == 2 and fields["drift"] == 5
    tests/test_metrics.py:2740:    assert "model=unknown " in unknown and "drift" not in unknown and "revisions" not in unknown
    tests/test_metrics.py:2763:        "requirements": 7, "model": "model-a,model-b", "revisions": 0, "drift": 2,
    tests/test_metrics.py:2796:    assert both["spec"]["drift"] > 0
    tests/test_readiness.py:177:        "unreleased", "drift", "next-entry", "bugs", "intake", "closes", "preflight", "nits",
    tests/test_readiness.py:403:        (_no_config, "drift", "n/a"),
    tests/test_readiness.py:496:    monkeypatch.setattr(sdlc, "drift", drift)
    26e8c322 A pull-request landing lets the remote check be its gate
    511984ff A qualifying account may land directly under land = "pr"
    32ba7f70 The retrospective's figures name code and keep test time

### Call 72

Command:
    sed -n 385,425p tests/test_defaults.py; git show 511984ff --stat | grep -E "setup.json|sdlc.py"
Exit: 0
Stages: 0 0
Output:
            f"; for each `record` line, bring .sdlc/ in step with defaults/, then run {RECORD} from "
            "this checkout"
            if needs_record
            else ""
        )
        assert not lines, (
            "this repo's setup has drifted from defaults/" + advice + "\n  " + "\n  ".join(lines)
        )


    def test_drift_lines_name_each_fix() -> None:
        unknown = {"what": "config", "where": "commands.foo", "class": "unknown", "detail": "unread"}
        retired = {"what": "config", "where": "metrics.x", "detail": "retired", "fix": "Delete it."}
        conflict = {"what": "doc", "where": ".sdlc/REVIEW.md", "unit": "## B", "class": "conflict"}
        refresh = [{"path": ".sdlc/SDLC.md", "units": [{"unit": "## A", "class": "refreshed"}]}]
        found = {"refresh": refresh, "breaking": [retired], "report": [conflict, unknown]}
        assert _drift_lines(found) == (
            [
     .sdlc/setup.json                                   |    1 +
     scripts/sdlc.py                                    |   38 +-

### Call 73

Command:
    grep -n "^RECORD" tests/test_defaults.py; uv run --quiet --script scripts/sdlc.py record && git diff .sdlc/setup.json
Exit: 0
Output:
    377:RECORD_CLEARS = {
    381:RECORD = "`uv run --quiet --script scripts/sdlc.py record`"
      wrote  .sdlc/setup.json  (plugin 2.4.0, 3 doc(s))
    diff --git a/.sdlc/setup.json b/.sdlc/setup.json
    index ef177550..a5bc80eb 100644
    --- a/.sdlc/setup.json
    +++ b/.sdlc/setup.json
    @@ -26,6 +26,7 @@
         "docs.context",
         "docs.direction",
         "docs.explore",
    +    "docs.guide_passage",
         "docs.health",
         "docs.insights",
         "docs.policy",

### Call 74

Command:
    git grep -n "land_unchosen\|direct_unchosen\|drift_pending\|landing question still\|true or false\|\`direct\` item\|\`land\` item" -- README.md docs/ AGENTS.md plugins/factory/README.md skills/ | cut -c1-220
Exit: 0
Stages: 0 0
Output:
    skills/setup/drafts.md:85:GitHub, or whenever `readiness`'s `land` item says `not chosen`; never on a repo tracked locally.
    skills/setup/drafts.md:106:**Then the pull request defaults, once, where `readiness`'s `direct` item says `not chosen`**: a

### Call 75

Command:
    git grep -n -i "setup_nudge\|nudge" -- README.md docs/ AGENTS.md | cut -c1-260 | head -20; git grep -n "lines that name the plugin\|MENTIONS_RE\|name the plugin" -- README.md docs/ skills/ AGENTS.md | cut -c1-220
Exit: 0
Stages: 0 0
Output:
    AGENTS.md:248:block the host changed is never proposed. `status`'s nudge (`setup_nudge()`) and `complete` share
    AGENTS.md:249:one rule (`setup_nudge()`'s docstring), so a release that changed nothing leaves no nudge but the
    AGENTS.md:254:The `setup` case's fixture must stay complete (`test_the_set_up_fixture_is_complete`). A nudge in
    docs/CONTRIBUTING.md:57:A host gets no `status` nudge between releases either: `setup_nudge()` compares versions, and
    docs/REFERENCE.md:113:nudge_after_changes = 1                     # the default: status says Unpushed once this many closed changes aren't on the remote; 0 = off
    docs/REFERENCE.md:175:close` runs it once for a shipped change, from the main checkout, after the push (or the nudge)
    docs/REFERENCE.md:1193:through a pull request*, To switch), so that repo's setup nudge shows after an update even when the
    docs/REFERENCE.md:1283:tracked locally, there is no nudge, and the record keeps the version setup
    docs/REFERENCE.md:2700:`/sdlc:status` recommends what's next instead. It is a nudge: `/sdlc:release` runs whenever you
    docs/REFERENCE.md:1356:`CLAUDE.md` (listing their lines that name the plugin, the passage's lines among them, *The guide
    docs/REFERENCE.md:2590:path outside the plugin's own layout, and every name the plugin can see that would identify the
    skills/uninstall/SKILL.md:3:description: Take the sdlc plugin's setup back out of a repo — lists everything /sdlc:setup wrote (the committed files in .sdlc/, the plugin's allow rules, and the ask rule setup offered, in .

### Call 76

Command:
    sed -n 1185,1200p docs/REFERENCE.md; sed -n 1270,1290p docs/REFERENCE.md; grep -n "mentions\|name the plugin\|naming" skills/uninstall/SKILL.md | head; grep -n "readiness" skills/setup/SKILL.md | head -20
Exit: 0
Stages: 0 0
Output:
    request*, To switch): the same rule that makes `readiness` say `complete: false`. So after a
    release that changed nothing under your setup, and with both questions answered or the repo
    tracked locally, there is no nudge, and the record keeps the version setup
    last wrote at: setup stops at `complete` and writes nothing.

    **`sdlc.py setup-commit`** is how setup commits what it wrote, behind its one yes: one commit on
    the base branch, in the main checkout, of exactly the paths that run wrote and `.sdlc/setup.json`,
    never another path in the checkout, never pushed. It refuses, committing and staging nothing, from
    a change's worktree, with no base branch or the main checkout off it, for a path that isn't
    setup's (anything under `.sdlc/work/` included) or that holds staged changes, and when nothing
    3:description: Take the sdlc plugin's setup back out of a repo — lists everything /sdlc:setup wrote (the committed files in .sdlc/, the plugin's allow rules, and the ask rule setup offered, in .claude/settings.json, the .claude/worktrees/ l
    22:`CLAUDE.md` (other agents read them; the lines naming the plugin are listed for the human to
    48:- **`mentions`**: each line in the policy doc (`docs.policy`) or a context doc (`docs.context`)
    54:`left` and `mentions`. Say that `.claude/settings.json` is shared: the rules go for everyone who
    86:Say what was removed and what was left, and the mentions still to edit. End with the commit for
    87:the human to run, naming exactly the paths it touched, and then how to remove the plugin itself:
    14:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py readiness *)'
    42:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py readiness && \
    48:`readiness` lists each item with `ok`, `missing`, `warn` or `n/a`, and says `complete` when there is
    118:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py readiness && \

### Call 77

Command:
    sed -n 46,52p skills/uninstall/SKILL.md; wc -l skills/uninstall/SKILL.md; grep -n "uninstall" tests/test_skills.py | grep -i budget
Exit: 0
Output:
      kept, and the `.claude/worktrees/` line in `.gitignore` when the record says setup added it.
    - **`left`**: what stays, and why.
    - **`mentions`**: each line in the policy doc (`docs.policy`) or a context doc (`docs.context`)
      that names `/sdlc:`, `.sdlc/` or `.sdlc/work/`, by path and line number.

    ## Step 1 — Show it

          99 skills/uninstall/SKILL.md

### Call 78

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/uninstall/SKILL.md")
    s = p.read_text()
    old = '''  that names `/sdlc:`, `.sdlc/` or `.sdlc/work/`, by path and line number.
    '''
    assert s.count(old) == 1
    s = s.replace(old, '''  that names `/sdlc:`, `.sdlc/` or `.sdlc/work/`, or is a line of the guide passage setup drafts,
      by path and line number.
    ''')
    p.write_text(s)
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''`direct` question once, whether an admin may land directly and auto-merge be turned on (*Landing
    through a pull request*, To switch), so that repo's setup nudge shows after an update even when the
    release changed nothing under its docs.''', '''`direct` question once, whether an admin may land directly and auto-merge be turned on (*Landing
    through a pull request*, To switch), and on any repo whose guide doesn't have it and that never
    said no, the guide passage once (*The docs*, The guide passage), so that repo's setup nudge shows
    after an update even when the release changed nothing under its docs.''')
    rep('''with `land = "pr"` and `[git] direct` unset, the `direct` question (*Landing through a pull
    request*, To switch): the same rule that makes `readiness` say `complete: false`. So after a
    release that changed nothing under your setup, and with both questions answered or the repo
    tracked locally, there is no nudge,''', '''with `land = "pr"` and `[git] direct` unset, the `direct` question (*Landing through a pull
    request*, To switch), or no guide file has the guide passage and `docs.guide_passage` isn't
    `false`: the same rule that makes `readiness` say `complete: false`. So after a release that
    changed nothing under your setup, with both questions answered or the repo tracked locally, and
    with the passage in a guide or declined, there is no nudge,''')
    p.write_text(s)
    EOF
    git grep -n "complete\b.*readiness\|readiness.*items\|\`context\` item" -- README.md docs/ | cut -c1-200 | head
Exit: 0
Stages: 0 0 0
Output:
    docs/CONTRIBUTING.md:617:- `readiness()`: `(name, status, detail)` items for `sdlc.py readiness`;

### Call 79

Command:
    git grep -n "AGENTS.md" -- README.md docs/CONTRIBUTING.md docs/PROCESS.md | cut -c1-220 | head; uv run --group dev pytest -q tests/test_skills.py tests/test_defaults.py tests/test_feature_map.py tests/test_factory_docs.py tests/test_nothing_local.py tests/test_output_checks.py -n 6 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    README.md:83:- `AGENTS.md`, with a one-line `CLAUDE.md` importing it, when the repo has neither. When it has
    docs/CONTRIBUTING.md:4:way this repo makes every change, through its own pipeline. [`AGENTS.md`](../AGENTS.md) is the
    docs/CONTRIBUTING.md:214:the skills' budgets, AGENTS.md's shape and the term scan, which read files alone and take about
    docs/CONTRIBUTING.md:403:same (AGENTS.md, *The factory*), and each side is a separate definition in its own file, so a
    docs/CONTRIBUTING.md:559:it, not only a sentence in a skill. [`AGENTS.md`](../AGENTS.md), *Invariants the tests enforce*,
    docs/CONTRIBUTING.md:564:agent wrote it: no `Co-Authored-By` naming Claude, no session links (`AGENTS.md` has the rule).
    docs/CONTRIBUTING.md:590:| `templates/` | the shape of a file the plugin writes itself, each time it creates or rewrites one (the change artifacts, direction doc, issue, `inbox.md`, `notes.md`); a host overrides one in `
    docs/CONTRIBUTING.md:591:| `guide/` | the process and review guides, read in place from the plugin and never copied; a host's `.sdlc/SDLC.md` and `REVIEW.md` hold only its answers to them; one shape, see `AGENTS.md` |
    docs/CONTRIBUTING.md:592:| `defaults/` | a doc `/sdlc:setup` copies into a host once, after which the host owns it: the plugin reads it, and a rerun of setup only proposes what a newer default changed (`drift`, against `
    1029 passed in 3.57s

### Call 80

Command:
    sed -n 76,92p README.md
Exit: 0
Output:
    - `.sdlc/config.toml`: the commands the skills run, such as your test-and-lint gate;
    - `.sdlc/SDLC.md`, your answers to the plugin's process guide: the failure your process stops,
      what is always Tier 2 here, your gate, how a commit reaches your users. The guide itself (tiers,
      stages and gates) is read from the plugin, so an update reaches you without a setup diff;
    - `.sdlc/REVIEW.md`, what you add to the review passes `/sdlc:ship` works through: the ways your
      code has failed;
    - `AGENTS.md`, with a one-line `CLAUDE.md` importing it, when the repo has neither. When it has
      either, setup proposes additions to that file instead;
    - a `.claude/worktrees/` line in `.gitignore`, and read-only permission rules in
      `.claude/settings.json`;
    - for a product, `.sdlc/PRODUCT.md`, from a short interview about your users and outcomes; for a
      team on GitHub, `.sdlc/PROJECT.md`, with assignees on. A lightweight repo gets neither, and a
      local one is numbered by a counter, with no issues.

    It writes after one approval, and that yes also commits what it wrote, only those paths, on your
    base branch (`Set the repo up for the sdlc plugin`); it never pushes the base branch. Run

### Call 81

Command:
    uv run --group dev ruff check scripts/sdlc.py tests/test_readiness.py tests/test_setup_lifecycle.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_readiness.py tests/test_setup_lifecycle.py
Exit: 1
Output:
    E501 Line too long (118 > 100)
         --> scripts/sdlc.py:17596:101
          |
    17594 | def drift_pending(found: dict) -> bool:
    17595 |     """Whether `drift()` found anything setup would draft from: with `land_unchosen()`,
    17596 |     `direct_unchosen()` and `passage_unasked()`, the rule `readiness`'s `complete` and `setup_nudge()` share, so setup
          |                                                                                                     ^^^^^^^^^^^^^^^^^^
    17597 |     never says complete while status sends the person to it."""
    17598 |     return bool(found["breaking"] or found["refresh"] or found["report"])
          |

    E501 Line too long (102 > 100)
       --> tests/test_readiness.py:679:101
        |
    677 |         found = sdlc.guide_passage(tmp_path)
    678 |     assert set(found) == {"present", "target", "declined", "text"}, found
    679 |     assert (found["present"], found["target"], found["declined"]) == ("AGENTS.md", "AGENTS.md", False)
        |                                                                                                     ^^

    Found 4 errors.

### Call 82

Command:
    sed -n 868,876p scripts/sdlc.py
Exit: 0
Output:
    def _resolve_docs(root: Path, cfg: dict, chosen: set[str]) -> dict:
        """The policy doc by `_policy_doc()`'s rule, `chosen` the `[docs]` keys the host set. Every
        reader takes `cfg["docs"]`, so this is the one place it is decided. The base branch is resolved here too, for the same reason (`_resolve_trunk`), and
        `git.push`'s default, which follows the tracker."""
        cfg["docs"]["policy"] = _policy_doc(root, cfg["docs"]["policy"], "policy" in chosen)
        cfg["git"]["base"], cfg["git"]["base_source"] = _resolve_trunk(root, cfg["git"]["base"])
        if cfg["git"]["push"] is None:

### Call 83

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''    """The policy doc by `_policy_doc()`'s rule, `chosen` the `[docs]` keys the host set. Every
        reader takes `cfg["docs"]`, so this is the one place it is decided. The base branch is resolved here too, for the same reason (`_resolve_trunk`), and
        `git.push`'s default, which follows the tracker."""''', '''    """The policy doc by `_policy_doc()`'s rule, `chosen` the `[docs]` keys the host set. Every
        reader takes `cfg["docs"]`, so this is the one place it is decided. The base branch is
        resolved here too, for the same reason (`_resolve_trunk`), and `git.push`'s default, which
        follows the tracker."""''')
    rep('''    order = [policy] if policy in loaded else []
        target = next((g for g in [*order, "AGENTS.md", "CLAUDE.md", ".claude/CLAUDE.md"] if g in holds),
                      None)  # fmt: skip
    ''', '''    order = [policy] if policy in loaded else []
        order += ["AGENTS.md", "CLAUDE.md", ".claude/CLAUDE.md"]
        target = next((g for g in order if g in holds), None)
    ''')
    rep('''    `direct_unchosen()` and `passage_unasked()`, the rule `readiness`'s `complete` and `setup_nudge()` share, so setup
        never says complete while status sends the person to it."""''', '''    `direct_unchosen()` and `passage_unasked()`, the rule `readiness`'s `complete` and
        `setup_nudge()` share, so setup never says complete while status sends the person to it."""''')
    p.write_text(s)
    p = Path("tests/test_readiness.py")
    s = p.read_text()
    rep('''    assert (found["present"], found["target"], found["declined"]) == ("AGENTS.md", "AGENTS.md", False)''',
    '''    got = (found["present"], found["target"], found["declined"])
        assert got == ("AGENTS.md", "AGENTS.md", False), found''')
    p.write_text(s)
    EOF
    uv run --group dev ruff check scripts/sdlc.py tests/test_readiness.py tests/test_setup_lifecycle.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_readiness.py tests/test_setup_lifecycle.py
Exit: 0
Output:
    All checks passed!
    3 files already formatted
    [This command modified 2 files you've previously read: tests/test_readiness.py, scripts/sdlc.py. Call Read before editing.]

### Call 84

Command:
    sed -n "$(grep -n '^GUIDE_PASSAGE' scripts/sdlc.py | cut -d: -f1),+85p" scripts/sdlc.py
Exit: 0
Output:
        loaded = {*GUIDE_FILES, *(p for g in GUIDE_FILES for p in imports.get(g) or [])}
        order = [policy] if policy in loaded else []
        order += ["AGENTS.md", "CLAUDE.md", ".claude/CLAUDE.md"]
        target = next((g for g in order if g in holds), None)
        target = target or next((p for g in guides for p in imports.get(g) or []), "AGENTS.md")
        process = docs["process"] or CONFIG_KEYS["docs"]["process"]
        return {
            "present": present,
            "target": Path(target).as_posix(),
            "declined": docs["guide_passage"] is False,
            "text": GUIDE_PASSAGE.replace("{process}", process),
        }


    def passage_unasked(root: Path) -> bool:
        """Whether setup still has the passage to offer here (795): no guide file has it and the host
        hasn't declined it. Read as `guide_passage()` reads, the files alone, so the hook can afford it:
        `readiness`'s `passage` item and `setup_nudge()` both read it."""
        found = guide_passage(root)
        return found["present"] is None and not found["declined"]

### Call 85

Command:
    uv run --group dev pytest -q tests/test_readiness.py tests/test_setup_lifecycle.py tests/test_evals.py tests/test_update.py tests/test_config_resolution.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_modules.py tests/test_defaults.py tests/test_skills.py -n 6 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    1541 passed in 22.24s

### Call 86

Command:
    uv run --group dev pytest -q tests/test_readiness.py -k "guide_without" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'name': 'passage', 'status': 'ok', 'detail': 'left out: `docs.guide_passage = false`', 'required': False}
    E       assert ('ok' == 'missing'
    E

### Call 87

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 795 2>&1 | tail -30
Exit: 0
Stages: 0 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/795-guide-file-names-the-process/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    795-guide-file-names-the-process: the remote gate warns: the gate mirror's Actions budget runs out in about 0.6 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $5 would carry it there

### Call 88

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 795 2>&1 | grep -E "passed|failed|green|red|ruff|All checks|exit|already" | head -15
Exit: 0
Stages: 0 0 0
Output:
    795-guide-file-names-the-process: this code already passed an earlier check (2026-12-31T05:03:05Z), which the round's snapshot takes as its gate; nothing ran

### Call 89

Command:
    git status --short && git diff --stat && git rev-parse --short HEAD
Exit: 0
Output:
     M evals/fixtures/set-up/change/AGENTS.md
     M scripts/sdlc.py
     M skills/setup/drafts.md
     M skills/uninstall/SKILL.md
     M tests/test_readiness.py
     M tests/test_setup_lifecycle.py
    ?? .sdlc/work/
     .sdlc/setup.json                       |   1 +
     AGENTS.md                              |   7 ++
     README.md                              |   3 +-
     docs/FEATURES.md                       |   1 +
     docs/REFERENCE.md                      |  46 ++++++--
     evals/fixtures/set-up/change/AGENTS.md |   7 ++
     scripts/sdlc.py                        | 156 ++++++++++++++++++++++----
     skills/setup/drafts.md                 |  14 ++-
     skills/uninstall/SKILL.md              |   3 +-
     tests/test_readiness.py                | 194 +++++++++++++++++++++++++++++++++
     tests/test_setup_lifecycle.py          |  67 +++++++++++-
     11 files changed, 469 insertions(+), 30 deletions(-)
    332fcbe7

