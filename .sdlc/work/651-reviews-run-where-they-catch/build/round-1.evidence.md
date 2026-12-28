# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7a3da204-1c4a-4948-8d06-49e98999227e
Task: build

### Call 1

Command:
    ls .sdlc/work/651-reviews-run-where-they-catch/ && cat .sdlc/work/651-reviews-run-where-they-catch/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    uv run --group dev pytest -q -n auto --dist worksteal tests/test_land.py tests/test_patch_round.py tests/test_factory_depth.py tests/test_factory_ui.py tests/test_board.py tests/test_preflight.py
    ```

    Healthy: every check and test passes. The new tests named in R1–R16 are among those collected, and
    `sdlc.py accept` on the change runs *The docs name the trimmed panels* to `PASS`.

    The person's, after landing, from the next factory runs on this repo:

    - The next full-depth change that lands with a clean rebase and a first green gate shows
      `left_out: behaviour` in `land-verdicts` and on its board card, with no `reviews/land-1/behaviour.md`
      and a shorter landing time.
    - The next Tier 2 light run's build question names no test reviewer.
    - The next board change: whether its base set's shots match a round's byte for byte. The board's
      fixture may render times that differ between shots, in which case the ui and ux reviewers run as
      today. That is the safe direction, but it would mean this repo gets none of the UI saving.

    ?? .sdlc/work/651-reviews-run-where-they-catch/
    5b9a93ae A reviewer's default that echoes the builder's opens no patch round
    9fbc4108 Close 648-checks-and-skips-read-what-they-say
    36f28b13 An acceptance check fails on any failing command, and a kept review is never read as a skip

### Call 2

Command:
    wc -l plugins/factory/scripts/*.py scripts/run_records.py scripts/board.py && ls tests/ | head -100 && echo $SDLC_CPUS
Exit: 0
Output:
    test_pr_reading.py
    test_preflight.py
    test_prompt_paths.py
    test_prompts.py
    test_proposal_lifecycle.py
    test_pull_request.py
    test_pull_review.py
    test_push.py
    test_readiness.py
    test_record_lifecycle.py
    test_record_pull_request.py
    test_records_ledger.py
    test_register_edits.py
    test_register_github.py
    test_register_lands.py
    test_register_move.py
    test_registry.py
    test_release_lifecycle.py
    test_release_pull_request.py
    1

### Call 3

Command:
    grep -n "def light_reviewers\|def skippable_reviewers\|def depth\b\|def depth(\|beyond\|def build_question\|def run_clauses\|JOINING\b" plugins/factory/scripts/factory.py | head -50
Exit: 0
Stages: 0 0
Output:
    14468:    if beyond := start.get("nits_beyond"):
    14469:        # Each nit taken in beyond the group, which the yes takes off the register (371 R13).
    14470:        parts.append(f"taking in nit{'s' if len(beyond) > 1 else ''} {_listed(beyond)} from "
    14501:    (`run_eye()`), each nit taken in beyond the group, the `setup` command its yes runs, and what
    14515:    eye += [f"Takes nit {n} in from the register." for n in start.get("nits_beyond") or []]
    14604:def nits_beyond(folder: Path, tier: int) -> list[str]:
    14617:def beyond_refusals(
    14620:    """The nits the seed's drafts take in beyond the group (`nits_beyond()`), and why each can't
    14626:    beyond = nits_beyond(folder, tier)
    14627:    if not beyond:
    14631:        return beyond, [f"sdlc.py nits couldn't be read: {said.strip()[-300:] or f'exit {code}'}"]
    14634:    return beyond, [
    14637:        for i in beyond if i not in held or held[i]
    14729:    # A nit the drafts take in beyond the group must be free (371 R14): `sdlc.py nits` is read
    14731:    beyond, held = beyond_refusals(main, folder, tier, seed) if not refusals else ([], [])
    14732:    out["nits_beyond"] = beyond
    14960:    (`_group_closed()`), or a nit its drafts take in beyond the group is no longer free
    14961:    (`beyond_refusals()`, 412), the two reading `sdlc.py nits` once between them (423). Then
    14996:            # A nit beyond the group claimed between `start`'s question and the yes (412).
    14997:            out["refusals"] += beyond_refusals(main, folder, int(meta["tier"]), seed, nits)[1]

### Call 4

Command:
    sed -n 300,330p plugins/factory/scripts/factory.py && sed -n 1455,1530p plugins/factory/scripts/factory.py && sed -n 1820,1890p plugins/factory/scripts/factory.py
Exit: 0
Output:
            level, why = "light", "the diff touches no sensitive path"
        chosen = cfg if level == "full" else light
        return {"depth": level, "sensitive": hit, "why": why, "changed": changed,
                "reviewers": list(chosen["reviewers"]), "rounds": chosen["rounds"]}  # fmt: skip


    def snapshot_path(folder: Path, n: int) -> Path:
        return folder / "build" / f"round-{n}.files"


    def read_snapshot(folder: Path, n: int) -> dict[str, str] | None:
        """`build/round-<N>.files` as path → hash, or None when there is none."""
        return read_snapshot_file(snapshot_path(folder, n))


    def read_snapshot_file(path: Path) -> dict[str, str] | None:
        """A snapshot file as path → hash, or None when there is none."""
        if not path.is_file():
            return None
        found = {}

### Call 5

Command:
    grep -n "^def test_\|^from\|^import\|light_reviewers\|skippable_reviewers\|build_question" tests/test_factory_depth.py | head -80
Exit: 0
Stages: 0 0
Output:
    899:    light = len(factory.light_reviewers(cfg, 2)) + 1  # the docs reviewer joins every round
    906:def test_the_docs_round_rework_prompt_names_only_doc_paths(tmp_path, capsys) -> None:
    925:def test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full(tmp_path, capsys):
    944:def test_readme_names_the_docs_round() -> None:
    976:def test_a_first_report_s_skips_narrow_a_light_run_s_panel(tmp_path, capsys) -> None:
    990:def test_a_skip_of_the_floor_or_a_joining_reviewer_is_refused(tmp_path, capsys) -> None:
    1007:def test_a_host_s_light_list_is_its_whole_panel(tmp_path, capsys) -> None:
    1020:def test_a_change_s_own_factory_toml_never_narrows_its_review_panel(tmp_path, capsys) -> None:
    1051:def test_a_change_that_drops_the_base_floor_can_skip_no_reviewer(tmp_path, capsys) -> None:
    1074:def test_a_panel_that_can_t_be_read_runs_today_s(tmp_path, capsys, case) -> None:
    1105:def test_a_full_run_never_reads_the_panel(tmp_path, capsys) -> None:
    1124:def test_a_later_report_s_skips_are_never_read(tmp_path, capsys) -> None:
    1135:def test_a_restart_reads_its_own_first_round_s_record(tmp_path, capsys) -> None:
    1153:def test_a_skipped_panel_judges_beyond_against_the_panel_before_skips(tmp_path, capsys) -> None:
    1176:def test_an_answered_round_narrows_from_the_skipped_panel(tmp_path, capsys, monkeypatch):
    1188:def test_a_docs_round_stays_the_docs_reviewer_alone(tmp_path, capsys) -> None:
    1199:def test_a_resolved_conflict_s_landing_runs_the_panel_before_skips(tmp_path, capsys) -> None:
    1213:def test_the_build_question_names_what_the_builder_may_skip(tmp_path, capsys) -> None:
    1230:def test_the_run_digest_holds_what_the_builder_may_skip(tmp_path) -> None:
    1256:def test_the_first_build_prompt_names_what_may_be_skipped(tmp_path, capsys, monkeypatch):

### Call 6

Command:
    sed -n 1,60p tests/test_factory_depth.py && sed -n 150,230p tests/test_factory_depth.py && sed -n 270,290p tests/test_factory_depth.py && sed -n 1195,1260p tests/test_factory_depth.py
Exit: 0
Output:
    def _first_prompt(root: Path, capsys, monkeypatch) -> str:
        """The prompt `agent --task build` sends a stand-in builder session."""
        seen: list[str] = []

        def session(argv, cwd):
            seen.append(argv[argv.index("-p") + 1])
            return 0, ["Built it.\n" + EVIDENCE], None, None, said_calls("Built it.\n" + EVIDENCE)

        monkeypatch.setattr(factory, "_claude", session)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0, out
        return seen[-1]


    def test_the_first_build_prompt_names_what_may_be_skipped(tmp_path, capsys, monkeypatch):
        """569 R14: the run's first build prompt names the skippable reviewers and the line's shape
        when there are any, and says nothing about skipping when there are none: a host's own
        `[light] reviewers`, or no sensitive list."""
        root = _change(tmp_path / "default", 1, "plan", config=LISTED)

### Call 7

Command:
    grep -n "^def _\|^SKIP\|^[A-Z_]* = " tests/test_factory_depth.py && sed -n 140,153p tests/test_factory_depth.py && sed -n 395,445p tests/test_factory_depth.py && sed -n 955,1010p tests/test_factory_depth.py
Exit: 0
Output:
        """569 R4: a skip of `code`, the floor, or of `docs`, which joins by its own rule, is refused
        with its fixed why and that reviewer stays; the skip of `behaviour` still stands."""
        root = _tests_only(tmp_path)
        _panel_round(
            root, 1, "- SKIP REVIEW: code: a one-line change\n", SKIP_BEHAVIOUR,
            "- SKIP REVIEW: docs: no doc changed\n",
        )  # fmt: skip
        out = _verdicts(root, capsys)
        assert out["missing"] == ["code"]
        assert out["panel"]["refused"] == [
            {"role": "code", "why": "in [light] reviewers"},
            {"role": "docs", "why": "joins by its own rule"},
        ]
        assert [s["role"] for s in out["panel"]["skipped"]] == ["behaviour"]


    def test_a_host_s_light_list_is_its_whole_panel(tmp_path, capsys) -> None:
        """569 R4: with the base branch's `[light] reviewers = ["code", "behaviour"]`, the host's list
        is the floor, so a skip of `behaviour` is refused and the panel is the host's."""
        root = _tests_only(tmp_path)

### Call 8

Command:
    cat >> tests/test_factory_depth.py <<'EOF'


    # ---------------------------------------------------------------- the light depth's test review (651)


    def test_the_light_depth_runs_no_test_review(tmp_path, capsys) -> None:
        """651 R9: unset, the light depth gives `code` and `behaviour` at either tier, so the builder
        may skip `behaviour` alone, and `start`'s question names no test reviewer at the light depth."""
        config = '[commands]\ncheck = "./check.sh"\n\n[review]\nsensitive = ["src/auth/"]\n'
        for tier in (1, 2):
            root = _change(tmp_path / f"tier-{tier}", tier, "plan", config=config)
            cfg = factory.load_config(root)[0]
            assert factory.light_reviewers(cfg, tier) == ["code", "behaviour"], tier
            assert factory.skippable_reviewers(cfg, tier) == ["behaviour"], tier
            said = _question(root, capsys)
            assert "(or code and behaviour in up to 2 rounds, less any of behaviour its" in said, said


    def test_a_host_s_light_list_keeps_its_test_reviewer(tmp_path, capsys) -> None:
        """651 R10: a host's own `[light] reviewers = ["code", "test"]` is kept whole at Tier 2."""
        root = _light_round(tmp_path, 2)
        _on_base(root, '[light]\nreviewers = ["code", "test"]\n')
        cfg = factory.load_config(root)[0]
        assert factory.light_reviewers(cfg, 2) == ["code", "test"]
        assert _verdicts(root, capsys)["missing"] == ["code", "test", "docs"]


    def test_a_light_runs_old_test_replies_never_deepen_it(tmp_path, capsys) -> None:
        """651 R11: a Tier 2 light run under way, whose round 1 holds a test reply as the old default
        asked, stays light into its next round, and the new panel expects no test reviewer."""
        root = _light_round(tmp_path, 2)
        for role in ("code", "test", "behaviour"):
            _review(root, 1, role, "VERDICT: CHANGES", f"src/a.py:1: {role} fix")
        _verified(root, 1, kept=[f"{r}: src/a.py:1: {r} fix" for r in ("code", "test", "behaviour")])
        _build_report(root, 2)
        out = _verdicts(root, capsys)
        assert (out["depth"], out["missing"], out["limit"]) == ("light", ["code", "behaviour", "docs"], 2), out
    EOF
    uv run --group dev pytest -q tests/test_factory_depth.py -k "runs_no_test_review or keeps_its_test_reviewer or old_test_replies" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            _verified(root, 1, kept=[f"{r}: src/a.py:1: {r} fix" for r in ("code", "test", "behaviour")])
            _build_report(root, 2)
            out = _verdicts(root, capsys)
    >       assert (out["depth"], out["missing"], out["limit"]) == ("light", ["code", "behaviour", "docs"], 2), out
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [{'round': 1, 'kind': 'round', 'reviews': {'code': {'verdict': 'CHANGES', 'c...: behaviour fix'], 'preexisting': [], 'nits': []}}, 'complete': False, ...}], 'decision': None,
    E       assert ('light', ['c...', 'docs'], 2) == ('light', ['c...', 'docs'], 2)
    E
    E         At index 1 diff: ['code', 'test', 'behaviour', 'docs'] != ['code', 'behaviour', 'docs']
    E         Use -v to get more diff

    tests/test_factory_depth.py:1306: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_depth.py::test_the_light_depth_runs_no_test_review
    FAILED tests/test_factory_depth.py::test_a_light_runs_old_test_replies_never_deepen_it
    2 failed, 1 passed, 92 deselected in 1.27s

### Call 9

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = '''    """The reviewers the light depth expects of a change at `tier`: `[light] reviewers` as a host
        set them, at either tier; unset, the default with the behaviour reviewer added at either tier,
        the landing's own first check, and the test reviewer for a Tier 2, whose spec numbers
        requirements for it to read the tests against, each only when the full depth runs it too, in
        `REVIEWERS` order."""
        light = cfg["light"]
        if light.get("chosen"):
            return list(light["reviewers"])
        extra = {"behaviour"} | ({"test"} if tier == 2 else set())
        wanted = {*light["reviewers"], *(extra & set(cfg["reviewers"]))}'''
    new = '''    """The reviewers the light depth expects of a change at `tier`: `[light] reviewers` as a host
        set them, at either tier; unset, the default with the behaviour reviewer added at either tier,
        only when the full depth runs it too, in `REVIEWERS` order. No test reviewer at either tier
        (651 R9): it caught nothing at the light depth."""
        light = cfg["light"]
        if light.get("chosen"):
            return list(light["reviewers"])
        wanted = {*light["reviewers"], *({"behaviour"} & set(cfg["reviewers"]))}'''
    assert old in t
    t = t.replace(old, new)
    old2 = '''    `[light]`'s rounds is its place in its own run, counted from the newest restart at or before
        it (`starts`, the restarts' rounds), so a restart never deepens a light run. The tier says only
        which reviewers the light depth expects (`light_reviewers()`), never which depth runs, so a
        Tier 2's own test reviewer never counts as beyond `[light]`. Round'''
    new2 = '''    `[light]`'s rounds is its place in its own run, counted from the newest restart at or before
        it (`starts`, the restarts' rounds), so a restart never deepens a light run. The tier says only
        which reviewers the light depth expects (`light_reviewers()`), never which depth runs, and a
        test reply never counts as beyond `[light]`, so a Tier 2 light run started while the light
        depth still asked for one stays light (651 R11). Round'''
    assert old2 in t
    t = t.replace(old2, new2)
    old3 = '''        or set(r["reviews"]) - set(light["reviewers"]) - set(JOINING)
            for r in rounds'''
    new3 = '''        or set(r["reviews"]) - set(light["reviewers"]) - set(JOINING) - {"test"}
            for r in rounds'''
    assert old3 in t
    t = t.replace(old3, new3)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_depth.py 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    E         Right contains one more item: 'behaviour'
    E         Use -v to get more diff

    tests/test_factory_depth.py:1210: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_depth.py::test_a_tier_2_light_round_includes_the_test_reviewer
    FAILED tests/test_factory_depth.py::test_a_light_round_includes_the_behaviour_reviewer
    FAILED tests/test_factory_depth.py::test_the_test_reviewer_never_deepens_a_tier_2_light_run
    FAILED tests/test_factory_depth.py::test_the_landing_review_judges_a_tier_2_light_run_with_its_test_reviewer
    FAILED tests/test_factory_depth.py::test_the_build_question_carries_on_an_upgraded_run
    FAILED tests/test_factory_depth.py::test_a_first_report_s_skips_narrow_a_light_run_s_panel
    FAILED tests/test_factory_depth.py::test_a_later_report_s_skips_are_never_read
    FAILED tests/test_factory_depth.py::test_an_answered_round_narrows_from_the_skipped_panel
    FAILED tests/test_factory_depth.py::test_a_resolved_conflict_s_landing_runs_the_panel_before_skips
    9 failed, 86 passed in 22.07s

### Call 10

Command:
    uv run --group dev pytest -q tests/test_factory_depth.py 2>&1 | grep -E "^E   |^tests/" | head -60; sed -n 484,500p tests/test_factory_depth.py; sed -n 1110,1200p tests/test_factory_depth.py
Exit: 0
Output:
        _answered_round(root, capsys, monkeypatch, "src/b.py")
        out = _verdicts(root, capsys)
        assert out["depth"] == "light" and out["answered"]["narrowed"] is True, out["why"]
        assert out["round"] == 2 and "code" in out["missing"] and "test" in out["missing"]
        assert "behaviour" not in out["missing"], out["missing"]


    def test_a_docs_round_stays_the_docs_reviewer_alone(tmp_path, capsys) -> None:
        """569 R9: a light run's docs round is reviewed by `docs` alone, whatever its first report
        skipped."""
        root = _docs_run(tmp_path, capsys, [README_KEPT])
        _skip_record(root, 1, "SKIP: behaviour: only prose changed\n")
        _docs_rework(root, capsys, "README.md")
        out = _verdicts(root, capsys)
        assert (out["next"], out["round"], out["missing"]) == ("review", 3, ["docs"]), out
        assert out["depth"] == "light", out["why"]


    def test_a_resolved_conflict_s_landing_runs_the_panel_before_skips(tmp_path, capsys) -> None:
        """569 R9: the build rounds ran `code` alone, but after a resolved conflict the landing round

### Call 11

Command:
    sed -n 3222,3300p plugins/factory/scripts/factory.py
Exit: 0
Output:
        """Set `run["panel"]` and take its skipped reviewers out of `run["reviewers"]`, in place, at
        the light depth alone (569 R3, R6): at the full depth the panel is empty and the reviewers
        are `cfg["reviewers"]` as `depth()` gave them."""
        if run["depth"] != "light" or reading is None:
            run["panel"] = {"skipped": [], "refused": [], "why": None, "before": None}
            return
        run["panel"] = reading
        gone = {s["role"] for s in reading["skipped"]}
        run["reviewers"] = [r for r in run["reviewers"] if r not in gone]


    def _rounds_at_depth(root: Path, folder: Path, cfg: dict) -> tuple[list[dict], list[str], dict]:
        """The rounds, their problems and the run's depth, each round's `complete` judged against the
        reviewers that depth expects, the UI reviewers among them when they join (`ui_review()`) and
        the docs reviewer when it does (`docs_review()`), and
        its `start` whether a restart or the upgrade starts a run there; and the newest restart
        (`restart`, or None) and the upgrade (`upgrade`, or None), whose round starts the run, the
        newer of the two; and the docs round's reading (`docs_round`, or None, 271), a round complete
        once its docs reviewer replied and never beyond `[light]`; and the replies `runs/unrun` lists
        (`unrun`, 419), each left out of its round, an unvouched note a problem (`UNRUN_FORGED`,

### Call 12

Command:
    grep -n "^REFUSED_" plugins/factory/scripts/factory.py && sed -n 976,990p tests/test_factory_depth.py
Exit: 0
Output:
    3215:REFUSED_FLOOR = "in [light] reviewers"
    3216:REFUSED_JOINS = "joins by its own rule"
    3217:REFUSED_ABSENT = "not in the light panel"
    3218:REFUSED_UNFLOORED = "the run's light panel lacks the base branch's floor"
    def test_a_first_report_s_skips_narrow_a_light_run_s_panel(tmp_path, capsys) -> None:
        """569 R3: at Tier 2 with the default config, round 1 skipping `behaviour` and `test` expects
        `code` alone, and the round is complete once it replied."""
        root = _tests_only(tmp_path, 2)
        _panel_round(root, 1, SKIP_BEHAVIOUR, SKIP_TEST)
        out = _verdicts(root, capsys)
        assert (out["depth"], out["missing"], out["reviewers"]) == ("light", ["code"], ["code"])
        assert [s["role"] for s in out["panel"]["skipped"]] == ["behaviour", "test"]
        assert out["panel"]["skipped"][0]["why"] == "only a test's fixture changed"
        _review(root, 1, "code", "VERDICT: PASS")
        out = _verdicts(root, capsys)
        assert out["rounds"][0]["complete"] and out["next"] == "approve", out["next"]


    def test_a_skip_of_the_floor_or_a_joining_reviewer_is_refused(tmp_path, capsys) -> None:

### Call 13

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_depth.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''def test_a_tier_2_light_round_includes_the_test_reviewer(tmp_path, capsys) -> None:
        """R1, R2, R3, R7: a Tier 2's light rounds expect the test reviewer; a Tier 1's, or one whose
        tier won't read, don't; `start` names the same list for the run's one question."""
        both = ["code", "behaviour"]
        for tier, want in ((2, ["code", "test", "behaviour"]), (1, both), ("", both)):''',
    '''def test_a_light_round_expects_the_same_panel_at_every_tier(tmp_path, capsys) -> None:
        """R1, R2, R3, R7, and 651 R9: a light round at Tier 2, Tier 1, or a tier that won't read
        expects `code` and `behaviour`; `start` names the same list for the run's one question."""
        both = ["code", "behaviour"]
        for tier, want in ((2, both), (1, both), ("", both)):''')
    rep('''    assert (out["next"], out["missing"]) == ("review", ["test"]), "code alone is incomplete"
        _review(root, 1, "test", "VERDICT: PASS")
        assert _verdicts(root, capsys)["next"] == "approve"


    def test_a_set_light_list''', '''    assert _verdicts(root, capsys)["next"] == "approve", "no test reviewer is expected"


    def test_a_set_light_list''')
    rep('''    """R4, R5: a host's own `[light] reviewers` is used as set, and the Tier 2 default adds
        `test` only when the full depth runs it."""''', '''    """R4, R5: a host's own `[light] reviewers` is used as set, and the default adds
        `behaviour` only when the full depth runs it."""''')
    rep('''    assert factory.light_reviewers(cfg, 2) == ["code", "test", "behaviour"], "REVIEWERS order"''',
        '''    assert factory.light_reviewers(cfg, 2) == ["code", "behaviour"], "no test at Tier 2 (651)"''')
    rep('''def test_the_test_reviewer_never_deepens_a_tier_2_light_run(tmp_path, capsys) -> None:
        """R6: a Tier 2 light round holding `code`, `test` and `behaviour` keeps the run light."""
        root = _light_round(tmp_path, 2)
        for role in ("code", "test", "behaviour"):
            _review(root, 1, role, "VERDICT: CHANGES", f"src/a.py:1: {role} fix")
        _verified(root, 1, kept=[f"{r}: src/a.py:1: {r} fix" for r in ("code", "test", "behaviour")])
        _build_report(root, 2)
        out = _verdicts(root, capsys)
        want = ["code", "test", "behaviour", "docs"]
        assert (out["depth"], out["missing"], out["limit"]) == ("light", want, 2), out


    ''', '')
    rep('''def test_the_landing_review_judges_a_tier_2_light_run_with_its_test_reviewer(
        tmp_path, capsys
    ) -> None:
        """R8: after a resolved conflict, the landing review asks for the same tier's reviewers."""''',
    '''def test_the_landing_review_judges_a_tier_2_light_run_with_its_light_panel(tmp_path, capsys):
        """R8: after a resolved conflict, the landing review asks for the same tier's reviewers."""''')
    rep('''    assert out["missing"] == ["code", "test", "behaviour", "docs"], out


    def test_a_builder_report''', '''    assert out["missing"] == ["code", "behaviour", "docs"], out


    def test_a_builder_report''')
    rep('''"test and behaviour review it in up to 3 more rounds (or code, test and behaviour in up "
            "to 2 rounds, less any of test and behaviour its builder's first report skips with a "
            "reason, plus''', '''"test and behaviour review it in up to 3 more rounds (or code and behaviour in up "
            "to 2 rounds, less any of behaviour its builder's first report skips with a "
            "reason, plus''')
    rep('''    """569 R3: at Tier 2 with the default config, round 1 skipping `behaviour` and `test` expects
        `code` alone, and the round is complete once it replied."""
        root = _tests_only(tmp_path, 2)
        _panel_round(root, 1, SKIP_BEHAVIOUR, SKIP_TEST)
        out = _verdicts(root, capsys)
        assert (out["depth"], out["missing"], out["reviewers"]) == ("light", ["code"], ["code"])
        assert [s["role"] for s in out["panel"]["skipped"]] == ["behaviour", "test"]''',
    '''    """569 R3: at Tier 2 with the default config, round 1 skipping `behaviour` expects `code`
        alone, and the round is complete once it replied; its skip of `test`, in no light panel since
        651, is refused."""
        root = _tests_only(tmp_path, 2)
        _panel_round(root, 1, SKIP_BEHAVIOUR, SKIP_TEST)
        out = _verdicts(root, capsys)
        assert (out["depth"], out["missing"], out["reviewers"]) == ("light", ["code"], ["code"])
        assert [s["role"] for s in out["panel"]["skipped"]] == ["behaviour"]
        assert out["panel"]["refused"] == [{"role": "test", "why": factory.REFUSED_ABSENT}]''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_depth.py 2>&1 | grep -E "^E   |^tests/|passed|failed" | head -40
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['code', 'behaviour']
    E       assert (2, ['code', 'behaviour']) == (2, ['code', ... 'behaviour'])
    E
    E         At index 1 diff: ['code', 'behaviour'] != ['code', 'test', 'behaviour']
    E         Use -v to get more diff
    tests/test_factory_depth.py:1118: AssertionError
    E       AssertionError: assert (2 == 2 and 'code' in ['code', 'docs'] and 'test' in ['code', 'docs'])
    tests/test_factory_depth.py:1170: AssertionError
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'reviews': {}, 'missing': ['code', 'behaviour'], ...}
    E       assert ['code', 'behaviour'] == ['code', 'test', 'behaviour']
    E
    E         At index 1 diff: 'behaviour' != 'test'
    E         Right contains one more item: 'behaviour'
    E         Use -v to get more diff
    tests/test_factory_depth.py:1196: AssertionError
    3 failed, 91 passed in 19.53s

### Call 14

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_depth.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''    """569 R7: the panel is the run's first report's; round 2's skip of `test`, even with a
        vouched record beside it, leaves `test` expected."""
        root = _tests_only(tmp_path, 2)
        _panel_round(root, 1)
        _kept_light(root, 1, "test", "behaviour")
        _panel_round(root, 2, SKIP_TEST)
        out = _verdicts(root, capsys)
        assert (out["round"], out["missing"]) == (2, ["code", "test", "behaviour"]), out["missing"]''',
    '''    """569 R7: the panel is the run's first report's; round 2's skip of `behaviour`, even with a
        vouched record beside it, leaves `behaviour` expected."""
        root = _tests_only(tmp_path, 2)
        _panel_round(root, 1)
        _kept_light(root, 1, "behaviour")
        _panel_round(root, 2, SKIP_BEHAVIOUR)
        out = _verdicts(root, capsys)
        assert (out["round"], out["missing"]) == (2, ["code", "behaviour"]), out["missing"]''')
    rep('''    assert out["round"] == 2 and "code" in out["missing"] and "test" in out["missing"]
    ''', '''    assert out["round"] == 2 and "code" in out["missing"]
    ''')
    rep('''    _, out = _run(capsys, factory.landing.cmd_land_verdicts, root, "008")
        assert out["missing"] == ["code", "test", "behaviour"], out''', '''    _, out = _run(capsys, factory.landing.cmd_land_verdicts, root, "008")
        assert out["missing"] == ["code", "behaviour"], out''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_depth.py 2>&1 | tail -2; grep -rln "light_reviewers\|\"code\", \"test\", \"behaviour\"\|code, test and behaviour" tests/ | head
Exit: 0
Stages: 0 0
Output:
    ......................                                                   [100%]
    94 passed in 20.11s
    tests/test_factory_depth.py
    tests/test_holding.py
    tests/test_short_questions.py
    tests/test_skills.py
    tests/test_factory_loop.py
    tests/test_factory_seed.py

### Call 15

Command:
    timeout 600 uv run --group dev pytest -q -x tests/test_holding.py tests/test_short_questions.py tests/test_factory_loop.py tests/test_factory_seed.py tests/test_factory_tune.py 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            assert _verdicts(root, capsys)["answered"]["why"] == "round 1 isn't a settled round of this run"
            _review(root, 1, "security", "VERDICT: PASS")
            out = _verdicts(root, capsys)
            assert out["missing"] == out["reviewers"] and "security" in out["missing"]
    >       assert out["answered"]["why"] == "the delta touches sensitive path(s) src/secret/key.py"
    E       assert "round 1 isn'...d of this run" == 'the delta to...secret/key.py'
    E
    E         - the delta touches sensitive path(s) src/secret/key.py
    E         + round 1 isn't a settled round of this run

    tests/test_factory_loop.py:2341: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_an_answer_touching_a_sensitive_path_brings_security_back
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed, 313 passed in 53.65s

### Call 16

Command:
    sed -n 2310,2345p tests/test_factory_loop.py; git stash list | head -2; git diff --stat
Exit: 0
Output:
    def test_an_answer_touching_a_sensitive_path_brings_security_back(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """257 R4: the delta matched against the base branch's `[review] sensitive`."""
        root = _change(tmp_path, config='[review]\nsensitive = ["src/secret/"]\n')
        _answered_round(root, capsys, monkeypatch, "src/secret/key.py")
        # Round 1 ran light; the run is full now, so round 1 owes security to be settled.
        assert _verdicts(root, capsys)["answered"]["why"] == "round 1 isn't a settled round of this run"
        _review(root, 1, "security", "VERDICT: PASS")
        out = _verdicts(root, capsys)
        assert out["missing"] == out["reviewers"] and "security" in out["missing"]
        assert out["answered"]["why"] == "the delta touches sensitive path(s) src/secret/key.py"
        assert out["answered"]["narrowed"] is False


    def test_an_answer_past_the_size_reviews_in_full(tmp_path, capsys, monkeypatch) -> None:
     plugins/factory/scripts/factory.py | 15 +++---
     tests/test_factory_depth.py        | 99 +++++++++++++++++++++++---------------
     2 files changed, 68 insertions(+), 46 deletions(-)

### Call 17

Command:
    grep -n "def _answered_round" -A40 tests/factory_helpers.py
Exit: 0
Output:
    496-    _build_report(root, 1)
    497-    _run(capsys, factory.cmd_snapshot, root, "008", 1)
    498-    for role in _verdicts(root, capsys)["missing"]:
    499-        _review(root, 1, role, "VERDICT: PASS")
    500-    (folder / "decisions.md").write_text(ANSWER_LEDGER, encoding="utf-8")
    501-    (folder / "runs").mkdir(exist_ok=True)
    502-    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    503-
    504-    def session(argv, cwd):
    505-        for p in paths:
    506-            (root / p).parent.mkdir(parents=True, exist_ok=True)
    507-            (root / p).write_text("answered\n", encoding="utf-8")
    508-        reply = "Answered it.\n" + EVIDENCE
    509-        return 0, [reply], None, None, said_calls(reply)
    510-
    511-    monkeypatch.setattr(factory, "_claude", session)
    512-    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
    513-    assert code == 0 and out["answered"], out
    514-    _run(capsys, factory.cmd_snapshot, root, "008", 2)
    515-    return folder

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_loop.py")
    t = p.read_text()
    old = '''    # Round 1 ran light; the run is full now, so round 1 owes security to be settled.
        assert _verdicts(root, capsys)["answered"]["why"] == "round 1 isn't a settled round of this run"
        _review(root, 1, "security", "VERDICT: PASS")
    '''
    new = '''    # Round 1 ran light; the run is full now, so round 1 owes security and test to be settled.
        assert _verdicts(root, capsys)["answered"]["why"] == "round 1 isn't a settled round of this run"
        _review(root, 1, "security", "VERDICT: PASS")
        _review(root, 1, "test", "VERDICT: PASS")
    '''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new))
    EOF
    timeout 800 uv run --group dev pytest -q tests/test_factory_loop.py tests/test_factory_seed.py tests/test_factory_tune.py tests/test_skills.py tests/test_factory_docs.py 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 68%]
    ........................................................................ [ 74%]
    ........................................................................ [ 80%]
    ........................................................................ [ 87%]
    ........................................................................ [ 93%]
    ........................................................................ [ 99%]
    .....                                                                    [100%]
    1157 passed in 175.71s (0:02:55)

### Call 19

Command:
    uv run --group dev pytest -q tests/test_factory_depth.py::test_the_light_depth_runs_no_test_review 2>&1 | grep -E "^E  " | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: 1
    E           assert ['code', 'test', 'behaviour'] == ['code', 'behaviour']
    E
    E             At index 1 diff: 'test' != 'behaviour'

### Call 20

Command:
    uv run --group dev pytest -q tests/test_factory_depth.py::test_a_light_runs_old_test_replies_never_deepen_it 2>&1 | grep -E "^E  " | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [{'round': 1, 'kind': 'round', 'reviews': {'code': {'verdict': 'CHANGES', 'c...: behaviour fix'], 'preexisting': [], 'nits': []}}, 'complete': False, ...}], 'decision': None,
    E       assert ('full', ['co...', 'docs'], 3) == ('light', ['c...', 'docs'], 2)
    E
    E         At index 0 diff: 'full' != 'light'

### Call 21

Command:
    uv run --group dev pytest -q tests/test_factory_depth.py -k "runs_no_test_review or keeps_its_test_reviewer or old_test_replies" 2>&1 | tail -1; grep -n "def patch_review_due\|def patch_reviews\|def train_round_reviewers\|def patch_verdicts\|def _train_verdicts\|def patch_question\|def patch_preview\|PATCHED_SAID\|PATCHED_KEPT_SAID\|def _patch_diff\|def docs_review\|def patch_kept" plugins/factory/scripts/*.py
Exit: 0
Output:
    3 passed, 91 deselected in 0.66s
    plugins/factory/scripts/factory.py:1647:def docs_review(docs: list[str], rounds: list[dict], changed: list[str], root: Path) -> bool:
    plugins/factory/scripts/landing.py:1852:    review keeps changes, patched in place (`PATCHED_SAID`, 581 R16), a conflict resolved by one
    plugins/factory/scripts/landing.py:1932:        f"gated once at the tip ({REUSE_SAID}; {PATCHED_SAID.format(n=factory.TRAIN_PATCHES)}; "
    plugins/factory/scripts/landing.py:1936:        f"{PATCHED_KEPT_SAID.format(n=factory.TRAIN_PATCHES)})"
    plugins/factory/scripts/landing.py:1965:PATCHED_SAID = (
    plugins/factory/scripts/landing.py:1971:PATCHED_KEPT_SAID = (
    plugins/factory/scripts/patch_round.py:57:def _patch_diff(root: Path, base_tree: str) -> tuple[str | None, list[str] | None]:
    plugins/factory/scripts/patch_round.py:106:def patch_review_due(
    plugins/factory/scripts/patch_round.py:144:def patch_reviews(folder: Path, k: int, roles: list[str]) -> dict[str, dict]:
    plugins/factory/scripts/patch_round.py:163:def patch_kept(root: Path, folder: Path, asks: dict[int, dict]) -> list[str]:
    plugins/factory/scripts/patch_round.py:263:def patch_question(name: str, patch: dict, check: str | None) -> str:
    plugins/factory/scripts/patch_round.py:283:def patch_preview(name: str, patch: dict, check: str | None) -> str:
    plugins/factory/scripts/patch_round.py:369:def patch_verdicts(root: Path, folder: Path, cfg: dict) -> dict:
    plugins/factory/scripts/patch_round.py:464:def _train_verdicts(
    plugins/factory/scripts/patch_round.py:593:def train_round_reviewers(

### Call 22

Command:
    grep -n "def patch_asks" -A60 plugins/factory/scripts/factory.py | head -80; grep -n "round {n}\"\|f\"{role} round\|round {rnd}\"\|source.*round" plugins/factory/scripts/factory.py | head -20
Exit: 0
Stages: 0 0
Output:
    4585-            run_records.PATCH_REPORT_RE.match(path.name),
    4586-        )
    4587-        if not (m or (p and int(p.group(1)) in done)):
    4588-            continue
    4589-        for line in run_records.unfenced_lines(path.read_text(encoding="utf-8", errors="replace")):
    4590-            if b := run_records.BUILT_RE.match(line):
    4591-                if p:
    4592-                    patched.add(b.group(1))
    3175:    label = f"land-{n}" if path.parent.name == f"land-{n}" else f"round {n}"
    3469:            found.append((f"builder round {n}", "blocking", text, options, why, text, None))
    3998:    sources = [(p, f"builder round {p.stem[6:]}") for p in rounds(folder / "build", "round-*.md")]
    4000:        sources += [(f, f"{f.stem} round {path.name[6:]}") for f in sorted(path.glob("*.md"))]
    4094:    sourced `approver round <R>` with `text`, stands for a reason of the current decision: R is the
    4223:    """The role a ledger line's `source` names, its round dropped: `builder round 3` is
    4225:    return source.rsplit(" round ", 1)[0]
    4376:    source = f"approver round {run_records.newest_round(folder)}"
    4437:    """The reply a ledger line's `source` names, relative to the change folder: `builder round 3`
    4666:    report of a round past the one its `source` names, or a `done` patch round's report
    4703:        # A source naming no round (a supervisor's) reads as round 0: any `- BUILT:` line counts.
    5671:    that ran out of time (`timed_out`, None when absent, 529), its `source` (`check` for a round's

### Call 23

Command:
    sed -n 3990,4010p plugins/factory/scripts/factory.py; sed -n 4218,4230p plugins/factory/scripts/factory.py; grep -n "def read_patch_ask" -A50 plugins/factory/scripts/factory.py | head -60
Exit: 0
Stages: 0 0
Output:
    4515-        if m := run_records.PATCH_ANSWER_RE.match(line):
    4516-            out["answers"].append(m.group(1))
    4517-        elif m := run_records.PATCH_KEPT_RE.match(line):
    4518-            out["kept"].append({"round": m.group(1), "role": m.group(2), "change": m.group(3)})
    4519-        elif m := run_records.PATCH_DIRECTION_RE.match(line):
    4520-            out["directions"].append(m.group(1))
    4521-        elif m := run_records.PATCH_BASE_RE.match(line):
    4522-            if out["base"] is not None:
    4523-                return None
    4524-            out["base"] = m.group(1)
    4525-        elif m := run_records.PATCH_UNTRACKED_RE.match(line):
    4526-            out["untracked"].append(m.group(1))
    4527-        else:
    4528-            return None
    4529-    return out if out["base"] is not None else None
    4530-
    4531-
    4532-def patch_asks(root: Path, folder: Path) -> dict[int, dict]:
    4533-    """Every patch round's ask record the records ledger vouches for, by round."""
    4534-    found = {}

### Call 24

Command:
    grep -n "land-{.*}\"\| land-\" \|look" plugins/factory/scripts/factory.py | grep -in "source" | head -10; grep -n "\"kind\": \"look\"\|kind == \"look\"\|def read_ledger" plugins/factory/scripts/factory.py scripts/run_records.py | head
Exit: 0
Stages: 0 0
Output:
    11:3921:    return d["kind"] == "look" or is_reconsider(d["source"], d["kind"], d["text"])
    21:4092:def look_current(folder: Path, source: str, text: str) -> bool:
    34:4380:        if d["kind"] == "look" or is_reconsider(d["source"], d["kind"], d["text"])
    plugins/factory/scripts/factory.py:3858:def read_ledger(folder: Path) -> list[dict]:
    plugins/factory/scripts/factory.py:4085:            {"kind": "look", "text": said, "risk": run_records.look_risk(line, lines[i + 1 :])}
    scripts/run_records.py:994:        found.append({"kind": "look", "text": said, "risk": look_risk(line, lines[i + 1 :])})
    scripts/run_records.py:1068:    return kind == "look" or (

### Call 25

Command:
    sed -n 3858,3925p plugins/factory/scripts/factory.py; sed -n 4060,4100p plugins/factory/scripts/factory.py
Exit: 0
Output:
                found.append({"kind": word, "text": text})
                continue
            said = text if word == "look" else f"{word}: {text}"
            found.append(
                {"kind": "look", "text": said, "risk": run_records.look_risk(line, lines[i + 1 :])}
            )
        if look := run_records.reconsider_look(raw):
            found.append({"kind": "reconsider", "text": look})
        return found


    def look_current(folder: Path, source: str, text: str) -> bool:
        """Whether a `look` line, or the blocking line a reconsider section is filed as (465 R9),
        sourced `approver round <R>` with `text`, stands for a reason of the current decision: R is the
        newest round, and the current `decision.md` gives that look, or that section, word for word. A
        look line from before 465 that a reconsider section was filed as reads the same. Any other is
        history (a restart's, or an older decision's)."""
        m = run_records.LOOK_SOURCE_RE.match(source)
        if not m or int(m.group(1)) != run_records.newest_round(folder):
            return False

### Call 26

Command:
    grep -n "^LEDGER_RE\|^LOOK_SOURCE_RE\|^PATCH_KEPT_RE\|^PATCH_ANSWER_RE\|^REVIEWERS" -A3 scripts/run_records.py; grep -n "^def \|^[A-Z_]* = " tests/test_patch_round.py | head -80
Exit: 0
Stages: 0 0
Output:
    669:def _core():
    680:def test_the_decision_stands(tmp_path, capsys, monkeypatch, no_evidence_check) -> None:
    713:def test_a_carried_fix_is_offered_as_a_patch(tmp_path, capsys, no_evidence_check) -> None:
    740:TRAIN_ASK = (
    748:def test_a_train_round_reads_as_the_train_s(tmp_path) -> None:
    800:def test_train_round_reviewers_by_kind(cause, kept, paths, due, joins, want) -> None:
    812:BEGAN = "2026-12-26T01:00:00Z"
    813:NO_TERMS = {"risk": {"sensitive": [], "irreversible": []}, "cases": {"scope": []}}
    817:def terms(monkeypatch) -> dict:
    826:def _train_round(root: Path, capsys, cause: str = "review", kept: tuple[str, ...] = ()) -> Path:
    845:def _reviewed(root: Path, capsys, roles: list[str], asks: dict[str, str] | None = None) -> None:
    861:def _arbitrated(root: Path, text: str) -> Path:
    871:def test_a_train_round_s_asks_are_arbitrated(tmp_path, capsys, terms, no_evidence_check) -> None:
    901:def test_a_train_rounds_unreadable_arbiter_reply_is_mended_once(
    935:def test_a_round_paired_below_is_gated_at_the_tip(
    977:def test_a_reply_rewritten_after_its_record_counts_for_nothing(
    1004:def test_agent_records_a_train_round_s_mend_and_verdict(
    1036:def test_a_patch_that_changes_the_terms_stops(
    1102:def test_fixed_lines_read_in_several_shapes(line, want) -> None:
    1111:def test_a_second_train_round_asks_the_marshal_first(tmp_path, capsys) -> None:

### Call 27

Command:
    sed -n 30,125p tests/test_patch_round.py; sed -n 340,480p tests/test_patch_round.py
Exit: 0
Output:
        root = _ready(tmp_path)
        _on_main(root, "[patch]\nreview_lines = 0\n")
        assert _patch(root, capsys)[0] == 0
        _report(root, 1, "D1")
        _run(capsys, factory.cmd_gate, root, "008", False, False, True)
        where = factory.patch_path(_folder(root), 1, "reviews")
        where.mkdir(parents=True)
        for role in ("code", "security", "test", "behaviour"):
            (where / f"{role}.md").write_text("VERDICT: PASS\n", encoding="utf-8")
        (where / "code.md").write_text("VERDICT: CHANGES\n- CHANGE: a.py:1: say more\n", "utf-8")
        assert _verdicts(root, capsys, record=True)["next"] == "stop"
        code, out = _start(root, capsys)
        assert out["patch"]["kept"] == ["patch-1: code: a.py:1: say more"], out["patch"]
        assert out["patch"]["round"] == 2
        assert _patch(root, capsys)[0] == 0
        ask = factory.read_patch_ask(_folder(root), 2)
        assert ask["kept"] == [{"round": "patch-1", "role": "code", "change": "a.py:1: say more"}]


    def _stop_on_a_red_gate(root: Path, capsys, k: int) -> None:

### Call 28

Command:
    grep -n "REVIEWED\|\[\"review\"\]" plugins/factory/scripts/*.py scripts/run_records.py scripts/board.py | head -30; sed -n 740,870p tests/test_patch_round.py
Exit: 0
Output:
        where = factory.patch_path(folder, 1, "reviews")
        where.mkdir(parents=True, exist_ok=True)
        for role in roles:
            said = (asks or {}).get(role)
            text = f"VERDICT: CHANGES\n- CHANGE: {said}\n" if said else "VERDICT: PASS\n"
            (where / f"{role}.md").write_text(text, encoding="utf-8")
            assert (
                factory.patch_round.record_review_build(root, folder, where / f"{role}.md", read)
                is None
            )


    def _arbitrated(root: Path, text: str) -> Path:
        """The arbiter's `verified.md` for round 1, as `cmd_agent` writes and records it (581 R8)."""
        folder = _folder(root)
        target = factory.patch_path(folder, 1, "reviews") / factory.run_records.VERIFIED
        target.write_text(text, encoding="utf-8")
        read = factory.patch_round.review_build(root, folder)
        assert factory.patch_round.record_review_build(root, folder, target, read) is None
        return target

### Call 29

Command:
    sed -n 820,1000p plugins/factory/scripts/patch_round.py
Exit: 0
Output:
            listed = ", ".join(paths or []) or "none"
            reviews = patch_reviews(folder, k, v["review"]["roles"])
            asked = [f"- {i}: {name}: {c}" for i, name, c in factory.asked_changes(reviews)]
            told = factory.prompt_part(
                "land-arbitrate", "patch", round=k, base=ask["base"], paths=listed
            )
            return head + told + "\n" + "\n".join(asked), where / factory.run_records.VERIFIED, False
        if role == "arbiter":
            # Its `verified.md` that won't read, as a landing round's `land-mend` tells it (614 R12).
            rel = f"reviews/patch-{k}/{factory.run_records.VERIFIED}"
            gone = [p for p in v["problems"] if p.startswith(rel)]
            told = factory.prompt_part("mend", "arbitrate", problems="; ".join(gone))
            return told, where / factory.run_records.VERIFIED, False
        reply = report if role == "builder" else where / f"{role}.md"
        told = (
            factory.reviewer_told(v["problems"], folder, reply)
            if role != "builder"
            else factory.evidence_mend(v["problems"], reply.relative_to(folder).as_posix())
        )
        return told, reply, False

### Call 30

Command:
    sed -n 1140,1175p plugins/factory/scripts/landing.py; sed -n 1720,1750p plugins/factory/scripts/landing.py
Exit: 0
Output:
        if unread := [d["id"] for d in ledger if d["open"] and d["kind"] == "finding"]:
            add("finding", *(f"a finding no person has read: {i}" for i in unread))
        assumed = [d["id"] for d in ledger if d["open"] and d["kind"] == "default"]
        if assumed:
            add("assumed", f"assumed decisions to confirm: {', '.join(assumed)}")
        if settled := [d["id"] for d in ledger if d["settled"]]:
            add("settled", f"defaults settled by the approver: {', '.join(settled)}")
        add("resolved", *resolution_signals(worktree, folder, cfg))
        # What the build doesn't follow yet, which a patch round builds before the landing (456 R7).
        add("unbuilt", *unbuilt_signals(worktree, folder))
        if unreviewed is None:
            add("unreviewed", UNREVIEWED_UNKNOWN)
        elif unreviewed:
            add("unreviewed", f"changed since its last review: {', '.join(unreviewed)}")
        if not cfg["land"]["auto"]:
            add("auto_off", "land.auto is off on the base branch")
        if n := len((pre.get("undone") or {}).get("items") or []):
            add("undone", f"undone notes to dispose of: {n}")
        # Checks that passed on the build as it stands are no signal (308 D3): the train still runs
        # them again as stacked.

### Call 31

Command:
    sed -n 871,1000p tests/test_patch_round.py; grep -n "def open_train_round" -A40 plugins/factory/scripts/patch_round.py | head -60
Exit: 0
Stages: 0 0
Output:
    797-        return None, why
    798-    tree = factory.worktree_tree(root)
    799-    if tree is None:
    800-        return None, "git couldn't write the worktree's tree"
    801-    untracked = factory._git_z(root, "ls-files", "-z", "--others", "--exclude-standard") or []
    802-    work = factory.work_rel(root) + "/"
    803-    k = max(factory.patch_rounds(folder), default=0) + 1
    804-    if check_only:
    805-        return {"change": folder.name, "round": k, "cause": need["cause"]}, ""
    806-    lines = [f"OPENED-BY: train {began}", f"CAUSE: {need['cause']}"]
    807-    lines += [f"PAIRED-{side.upper()}: {need[f'paired_{side}']}" for side in ("above", "below")
    808-              if need.get(f"paired_{side}")]  # fmt: skip
    809-    lines += [f"KEPT: {line}" for line in need.get("kept") or []]
    810-    if red := need.get("gate"):
    811-        lines.append(f"GATE: {red['file']} attempt {red['attempt']}")
    812-    lines += [
    813-        f"TERMS: {kind}: {item}" for kind in factory.TERMS_SAID for item in sorted(terms[kind])
    814-    ]
    815-    lines.append(f"BASE-TREE: {tree}")
    816-    lines += [f"UNTRACKED: {p}" for p in sorted(untracked) if not p.startswith(work)]

### Call 32

Command:
    sed -n 1915,1985p plugins/factory/scripts/landing.py; grep -rn "PATCHED_SAID\|PATCHED_KEPT_SAID\|reviewed by what it changes\|reviewed at full depth" plugins/ scripts/ tests/ docs/ README.md | grep -v "^plugins/factory/scripts/landing.py:19[0-9][0-9]"
Exit: 0
Stages: 0 0
Output:
        "round, a loop, or a patch that changes these terms"
    )
    PATCHED_SHORT = "A red or a kept change is patched in place, up to {n} rounds a change."


    # What the landing's yes covers of the marshal (596 R17), for a batch of two or more alone: the
    # long form's clause and the short form's line.
    MARSHAL_SAID = (
        "a marshal agent able to change this order (each change kept after what it depends on), put "
        "back a change that can't land on these terms, or stop the train for you"
    )
    MARSHAL_SHORT = (
    plugins/factory/scripts/landing.py:12:branch, so a change touching it is reviewed at full depth with the security reviewer, while a
    plugins/factory/scripts/landing.py:1852:    review keeps changes, patched in place (`PATCHED_SAID`, 581 R16), a conflict resolved by one
    plugins/factory/scripts/patch_round.py:271:        "reviewed at full depth"
    scripts/closing.py:24:`[review] sensitive`, read from the base branch, so a change touching it is reviewed at full depth
    tests/test_factory_depth.py:135:    landing runs, so a diff that loosens it is reviewed at full depth."""
    tests/test_land.py:1455:    "to 3 patch rounds a change, each gated and, beside its gate, reviewed by what it changes; "
    tests/test_land.py:1625:        "change, each reviewed by what it changes; the train stopping for you on a fourth round, "
    docs/RETRO-SCORECARD.md:201:- **What:** the share of changes reviewed at full depth, security findings, changes landed with

### Call 33

Command:
    sed -n 1,29p tests/test_patch_round.py; sed -n 1440,1460p tests/test_land.py; sed -n 1610,1630p tests/test_land.py
Exit: 0
Output:
        decided = factory.landing.land_question(
            [_entry("001-a", assumed=[{"id": "D1", "text": "t"}])], "main"
        )
        assert "its assumed decisions confirmed as shown," in decided and "undone" not in decided
        assert "recover" not in decided
        # 217 R7: on a base with no check, the question says the tip isn't gated, and why; a kept
        # change is still patched in place (581 R16).
        ungated = factory.landing.land_question([_entry("001-a")], "main", gated=False)
        assert ungated == (
            "Land 1 change in this order, 001-a, each shipped with its approver's impact as shown, "
            "or the one you give, "
            "committed, stacked in this order on main, not gated, since main names no [commands] "
            "check (a conflict resolved by one landing agent and reviewed again; a change whose "
            "landing review keeps changes patched in place by the builder; up to 3 patch rounds a "
            "change, each reviewed by what it changes; the train stopping for you on a fourth round, "
            "a loop, or a patch that changes these terms), brought up to date "
            "as often as main moves while landing, up to 3 times (a move that touches only the "
            "register rebased as each change closes, never gated or reviewed again), and closed in "
            "order, pushed as "
            "git.push says? (yes / yes, with a change / leave one out / no)"

### Call 34

Command:
    cat >> tests/test_patch_round.py <<'EOF'


    # ---------------------------------------------------------------- 651: who reviews a patch round

    UI_ASKED = "- [x] D2 (ui round 1, default): Grey the button? → decided: yes\n"


    def _hand_ask(root: Path, *lines: str) -> Path:
        """Patch round 1's ask record holding `lines` and the worktree's tree, vouched as `cmd_patch`
        writes it, so a test names exactly what the round builds."""
        folder = _folder(root)
        text = "".join(f"{line}\n" for line in lines) + f"BASE-TREE: {factory.worktree_tree(root)}\n"
        path = factory.patch_path(folder, 1, "ask")
        factory._vouch(root, folder, path, text)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        return folder


    def _built_and_gated(root: Path, capsys) -> dict:
        """Round 1's builder writes `src/a.py` and its report, the gate passes: the next verdict."""
        (root / "src").mkdir(exist_ok=True)
        (root / "src" / "a.py").write_text("NAME = 'keep_drafts'\n", encoding="utf-8")
        _report(root, 1)
        assert _run(capsys, factory.cmd_gate, root, "008", False, False, True)[0] == 0
        return _verdicts(root, capsys)


    def test_a_patch_round_is_reviewed_by_the_roles_it_answers(
        tmp_path, capsys, no_evidence_check
    ) -> None:
        """651 R5: a due round building a `code` kept line and the answer to a line the `ui` reviewer
        raised wants `code` and `ui` alone; a due round of the person's words alone wants the run's
        full panel; a round under the limit touching no sensitive path wants none."""
        root = _ready(tmp_path / "raised", ledger=LEDGER + UI_ASKED)
        _on_main(root, "[patch]\nreview_lines = 0\n")
        _hand_ask(root, "ANSWER: D2", "KEPT: land-1: code: src/a.py:1: say more")
        v = _verdicts(root, capsys)
        v = v if v["next"] != "build" else _built_and_gated(root, capsys)
        assert (v["next"], v["missing"], v["review"]["roles"]) == (
            "review", ["code", "ui"], ["code", "ui"]
        ), v  # fmt: skip
        assert factory.patch_round.raised_roles(
            factory.patch_asks(root, _folder(root))[1], factory.read_ledger(_folder(root))
        ) == ["code", "ui"]

        words = _ready(tmp_path / "words", ledger=LEDGER + WORDS)
        _on_main(words, "[patch]\nreview_lines = 0\n")
        _hand_ask(words, "DIRECTION: R1")
        v = _built_and_gated(words, capsys)
        full = ["code", "security", "test", "behaviour"]
        assert (v["next"], v["missing"], v["review"]["roles"]) == ("review", full, full), v

        small = _ready(tmp_path / "small")
        _hand_ask(small, "ANSWER: D1")
        v = _built_and_gated(small, capsys)
        assert (v["next"], v["review"]["due"], v["review"]["roles"]) == ("done", False, []), v


    def test_a_train_round_is_reviewed_by_its_kept_roles(tmp_path, capsys, terms) -> None:
        """651 R6: a train round is reviewed by the roles of the kept lines it builds, plus `docs`
        where it joins, and never by the full panel because it is due, nor by `code` for a code path,
        `test` for a test path or `test` for a red."""
        pick = factory.patch_round.train_round_reviewers
        assert pick(["behaviour"], False) == ["behaviour"]
        assert pick(["behaviour", "code"], True) == ["code", "behaviour", "docs"], "REVIEWERS order"
        assert pick([], False) == []
        root = _ready(tmp_path)
        _on_main(root, "[patch]\nreview_lines = 0\n")
        _train_round(root, capsys, kept=("land-1: behaviour: name the flag",))
        (root / "tests").mkdir()
        (root / "tests" / "test_a.py").write_text("def test_a(): pass\n", encoding="utf-8")
        v = _verdicts(root, capsys)
        assert v["review"]["due"] is True, v["review"]
        assert v["review"]["roles"] == ["behaviour", "docs"], v["review"]


    def test_an_empty_or_gate_fault_patch_round_is_not_reviewed(
        tmp_path, capsys, terms, no_evidence_check
    ) -> None:
        """651 R7: no reviewer runs on a round that changes nothing outside the change folders (a
        person's round, with `[patch] review_lines` 0, and a train round building a kept line), nor
        on a train round opened for a red gate that builds no kept line: each goes from a green gate
        to `done`, its why naming the case."""
        empty = _ready(tmp_path / "empty")
        _on_main(empty, "[patch]\nreview_lines = 0\n")
        _hand_ask(empty, "ANSWER: D1")
        _report(empty, 1)
        assert _run(capsys, factory.cmd_gate, empty, "008", False, False, True)[0] == 0
        v = _verdicts(empty, capsys)
        assert (v["next"], v["review"]["roles"]) == ("done", []), v
        assert "changes nothing outside the change folders" in v["review"]["why"], v["review"]

        train = _ready(tmp_path / "train-empty")
        out, why = factory.patch_round.open_train_round(
            train, _folder(train), BEGAN, {"cause": "review", "kept": ["land-1: code: say more"]}
        )
        assert out is not None, why
        _report(train, 1)
        assert _run(capsys, factory.cmd_gate, train, "008", False, False, True)[0] == 0
        v = _verdicts(train, capsys)
        assert (v["next"], v["review"]["roles"]) == ("done", []), v
        assert "changes nothing outside the change folders" in v["review"]["why"], v["review"]

        red = _ready(tmp_path / "red")
        _on_main(red, "[patch]\nreview_lines = 0\n")
        v = _verdicts(red, capsys) if False else None
        folder = _train_round(red, capsys, cause="gate")
        v = _verdicts(red, capsys)
        assert (v["next"], v["review"]["roles"], v["missing"]) == ("done", [], []), v
        assert "answers a red gate and builds no kept line" in v["review"]["why"], v["review"]
        v = _verdicts(red, capsys, record=True)
        assert v["recorded"] and factory.patch_state(red, folder)["state"] == "done", v


    def test_the_patch_question_and_preview_say_who_reviews(tmp_path, capsys) -> None:
        """651 R8: the patch round's question and preview name the roles that raised what the round
        builds, the full panel when none did, and none for a round that changes no code."""
        root = _ready(tmp_path)
        _on_main(root, "[patch]\nreview_lines = 0\n")
        _, out = _start(root, capsys)
        said = out["details"]
        assert "full depth" not in said and "reviewed by what it changes" not in said, said
        assert "reviewed by code, which raised what it builds" in said, said
        assert "none if it changes no code" in said, said
        assert "Review: by code, which raised what it builds" in out["preview"], out["preview"]
        assert "full depth" not in out["preview"], out["preview"]
        (_folder(root) / "decisions.md").write_text("# Decisions\n", encoding="utf-8")
        _, out = _start(root, capsys)
        assert "reviewed by the run's full panel, since no reviewer raised what it builds" in (
            out["details"]
        ), out["details"]
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_patch_round.py -k "roles_it_answers or kept_roles or gate_fault or say_who_reviews" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'roles'
    E       TypeError: train_round_reviewers() missing 5 required positional arguments: 'paths', 'due', 'docs', 'docs_joins', and 'full'
    E       KeyError: 'roles'
    E       AssertionError: Patch 008-reopen-drafts in patch round 1: the builder, resumed, builds the answers D1, the base branch's round check (true) gates it (up to 2 fixes), reviewed at full depth, the decision and the stage stand, all left
    E       assert ('full depth' not in 'Patch 008-r...uncommitted?'
    E
    E         'full depth' is contained here:
    E           viewed at full depth, the decision and the stage stand, all left uncommitted?
    E         ?           ++++++++++)
    4 failed, 58 deselected in 1.56s

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_patch_round.py")
    t = p.read_text()
    for old, new in [
        ('''    v = _verdicts(root, capsys)
        v = v if v["next"] != "build" else _built_and_gated(root, capsys)
    ''', '''    v = _built_and_gated(root, capsys)
    '''),
        ('''    v = _verdicts(red, capsys) if False else None
    ''', ''),
    ]:
        assert t.count(old) == 1
        t = t.replace(old, new)
    p.write_text(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/patch_round.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)

    rep('''def patch_mended(folder: Path, k: int) -> set[str]:''', '''# A ledger line's source as a reviewer's round writes it (`_reply_sources()`): `code round 2`.
    RAISED_SOURCE_RE = re.compile(r"^([a-z]+) round \\d+$")
    # Why a patch round with no code to read, or a train round on a red alone, runs no review (651 R7).
    NO_CODE_WHY = "it changes nothing outside the change folders, so there is no code to read"
    RED_ONLY_WHY = "it answers a red gate and builds no kept line, which the gate itself judges"


    def raised_roles(ask: dict, ledger: list[dict]) -> list[str]:
        """The reviewer roles that raised what a patch round builds (651 R5), in `REVIEWERS` order:
        the role of each `KEPT:` line, and the raising role of each `ANSWER:` line, read from its
        ledger line's `source` (`<role> round <N>`). A builder's, an approver's, the person's words
        and a carried fix name no reviewer. Pure."""
        sources = {d["id"]: d["source"] for d in ledger}
        roles = {c["role"] for c in ask["kept"]}
        for ident in ask["answers"]:
            if m := RAISED_SOURCE_RE.match(sources.get(ident, "")):
                roles.add(m.group(1))
        return [r for r in factory.run_records.REVIEWERS if r in roles]


    def no_review_why(ask: dict, paths: list[str]) -> str | None:
        """Why a patch round runs no reviewer whatever is due (651 R7), or None: its diff outside the
        change folders is empty (`NO_CODE_WHY`), or a train opened it for a red gate and it builds no
        kept line (`RED_ONLY_WHY`)."""
        if not paths:
            return NO_CODE_WHY
        if ask["cause"] == "gate" and not ask["kept"]:
            return RED_ONLY_WHY
        return None


    def patch_mended(folder: Path, k: int) -> set[str]:''')

    # patch_verdicts
    rep('''    due, why = patch_review_due(root, cfg, paths, patch_lines(root, ask["base"], now))
        out["review"] = {"due": due, "why": why}
        if due:
            roles = list(cfg["reviewers"])
            where''', '''    if none := no_review_why(ask, paths):
            out["review"] = {"due": False, "why": none, "roles": []}
            return {**out, "next": "done"}
        due, why = patch_review_due(root, cfg, paths, patch_lines(root, ask["base"], now))
        roles = (raised_roles(ask, factory.read_ledger(folder)) or list(cfg["reviewers"])) if due else []
        out["review"] = {"due": due, "why": why, "roles": roles}
        if due:
            where''')
    rep('''    (`patch_review_due()`) lacks a reviewer at the run's full depth; `done` once the report reads,''',
        '''    (`patch_review_due()`) lacks a reviewer: the roles that raised what the round builds
        (`raised_roles()`), or the run's full panel when none did (651 R5), and none on a round with no
        code to read (`no_review_why()`, R7); `done` once the report reads,''')

    # train
    rep('''    due, why = patch_review_due(root, cfg, paths, patch_lines(root, ask["base"], now))
        base = factory._base(root)
        docs = factory.reviewed_docs(root, base) if base else []
        joins = factory.docs_review(docs, [], paths, root)
        full = list(cfg["reviewers"])
        roles = train_round_reviewers(ask["cause"], ask["kept"], paths, due, docs, joins, full)
        where = factory.patch_path(folder, k, "reviews")
        missing = [r for r in roles if not _reply_current(root, folder, where, r, built)]
        out.update(review={"due": due, "why": why, "roles": roles}, missing=missing)''',
    '''    if none := no_review_why(ask, paths):
            due, why, roles = False, none, []
        else:
            due, why = patch_review_due(root, cfg, paths, patch_lines(root, ask["base"], now))
            base = factory._base(root)
            docs = factory.reviewed_docs(root, base) if base else []
            joins = factory.docs_review(docs, [], paths, root)
            roles = train_round_reviewers(raised_roles(ask, factory.read_ledger(folder)), joins)
        where = factory.patch_path(folder, k, "reviews")
        missing = [r for r in roles if not _reply_current(root, folder, where, r, built)]
        out.update(review={"due": due, "why": why, "roles": roles}, missing=missing)''')
    rep('''    builder's report reads: its reviewers by kind (`train_round_reviewers()`), each reply counted''',
        '''    builder's report reads: its reviewers (`train_round_reviewers()`), none on a round with no
        code to read or on a red alone (`no_review_why()`, 651 R7), each reply counted''')
    rep('''def train_round_reviewers(
        cause: str | None, kept: list[dict], paths: list[str], due: bool, docs: list[str],
        docs_joins: bool, full: list[str],
    ) -> list[str]:  # fmt: skip
        """The reviewers of a round a landing train opened (581 R7), in `REVIEWERS` order, from its
        `cause`, its `kept` lines (`{round, role, change}`), its `paths`, whether `patch_review_due()`
        said `due`, the reviewed `docs` and whether the docs reviewer joins on them (`docs_joins`,
        `docs_review()` with no rounds behind), and the run's `full` depth: each role whose kept line
        it builds, `test` for a red; `docs` where it joins, `test` for a test path, `code` for a path
        neither a test nor a reviewed doc; every role of `full` where due. Pure."""
        roles = {c["role"] for c in kept}
        if cause == "gate":
            roles.add("test")
        if docs_joins:
            roles.add("docs")
        if any(factory.TEST_PATH_RE.search(p) for p in paths):
            roles.add("test")
        if any(not factory.TEST_PATH_RE.search(p) and p not in docs for p in paths):
            roles.add("code")
        if due:
            roles |= set(full)
        return [r for r in factory.run_records.REVIEWERS if r in roles]''',
    '''def train_round_reviewers(raised: list[str], docs_joins: bool) -> list[str]:
        """The reviewers of a round a landing train opened (581 R7, 651 R6), in `REVIEWERS` order:
        the roles that raised the kept lines it builds (`raised_roles()`), and `docs` where the docs
        reviewer joins on its paths (`docs_joins`, `docs_review()` with no rounds behind). Never the
        full panel because a review is due, nor a role for its paths or its red alone. Pure."""
        roles = {*raised, *(["docs"] if docs_joins else [])}
        return [r for r in factory.run_records.REVIEWERS if r in roles]''')
    p.write_text(t)
    EOF
    grep -n "TEST_PATH_RE" plugins/factory/scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:4455:TEST_PATH_RE = re.compile(

### Call 37

Command:
    grep -rn "TEST_PATH_RE" --include=*.py --include=*.md . | grep -v "^./.claude" ; sed -n 4450,4462p plugins/factory/scripts/factory.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:4455:TEST_PATH_RE = re.compile(
    # undone-lines check; its `KEPT:` lines are `run_records.PATCH_KEPT_RE`'s.
    PATCH_DONE_TREE_RE = re.compile(r"^DONE-TREE: ([0-9a-f]{40,64})\s*$")
    # A path that reads as a test, which a train round's `test` reviewer reads (581 R7): under a
    # `test`, `tests`, `spec` or `__tests__` directory, or a file named `test_*`, `*_test.*`,
    # `*.test.*` or `*.spec.*`.
    TEST_PATH_RE = re.compile(
        r"(?:^|/)(?:tests?|spec|__tests__)/|(?:^|/)test_[^/]*$|(?:^|/)[^/]*_test\.[^/]*$"
        r"|(?:^|/)[^/]*\.(?:test|spec)\.[^/]*$"
    )
    # A builder's line naming a failure its round fixed (581 R12 (a)).
    FIXED_RE = re.compile(r"^\s*-\s*FIXED:\s*(.+?)\s*$")
    # The terms the landing showed, by kind, as `land_signals()` words each (581 R13).
    TERMS_SAID = {

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/patch_round.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''    rnd = state["round"] if running else max(factory.patch_rounds(folder), default=0) + 1
        out = {
            "round": rnd, "answers": answers, "kept": kept, "carried": carried,
            "words_required": not (answers or kept or carried), "running": running,
            "review": {"sensitive": sensitive, "lines": factory._patch_cfg(root)[0]["review_lines"]},
        }  # fmt: skip''', '''    rnd = state["round"] if running else max(factory.patch_rounds(folder), default=0) + 1
        offered = {"answers": [u["id"] for u in answers],
                   "kept": [{"role": line.split(": ")[1]} for line in kept]}  # fmt: skip
        roles = raised_roles(offered, list(ledger.values()))
        out = {
            "round": rnd, "answers": answers, "kept": kept, "carried": carried,
            "words_required": not (answers or kept or carried), "running": running,
            "review": {"sensitive": sensitive, "lines": factory._patch_cfg(root)[0]["review_lines"],
                       "roles": roles},
        }  # fmt: skip''')
    rep('''    """The patch round `start --for build` offers (R9), or None and why not, writing nothing:
        `{round, answers, kept, carried, words_required, review, running}`.''',
        '''    """The patch round `start --for build` offers (R9), or None and why not, writing nothing:
        `{round, answers, kept, carried, words_required, review, running}`, `review`'s `roles` those
        that raised what it offers (`raised_roles()`, 651 R8).''')
    rep('''def patch_question(name: str, patch: dict, check: str | None) -> str:
        """The build skill's question for a patch round (R9), worded by the script."""
        if patch["running"]:
            return (f"Go on with patch round {patch['round']} on {name}, where its steps stopped? "
                    "(yes / no)")  # fmt: skip
        builds = factory.patch_builds(patch)
        gate = f"the base branch's round check ({check})" if check else "no gate"
        review = (
            "reviewed at full depth"
            if patch["review"]["sensitive"] or patch["review"]["lines"] == 0
            else f"reviewed only past {patch['review']['lines']} lines or on a sensitive path"
        )''', '''def reviewed_by(patch: dict) -> str:
        """Who reviews a patch round `patch_offer()` offers (651 R8): the roles that raised what it
        builds, or the run's full panel when none did."""
        roles = patch["review"].get("roles") or []
        if roles:
            return f"by {factory._listed(roles)}, which raised what it builds"
        return "by the run's full panel, since no reviewer raised what it builds"


    def patch_question(name: str, patch: dict, check: str | None) -> str:
        """The build skill's question for a patch round (R9), worded by the script."""
        if patch["running"]:
            return (f"Go on with patch round {patch['round']} on {name}, where its steps stopped? "
                    "(yes / no)")  # fmt: skip
        builds = factory.patch_builds(patch)
        gate = f"the base branch's round check ({check})" if check else "no gate"
        when = (
            ""
            if patch["review"]["sensitive"] or patch["review"]["lines"] == 0
            else f" only past {patch['review']['lines']} lines or on a sensitive path"
        )
        review = f"reviewed {reviewed_by(patch)}{when} (none if it changes no code)"''')
    rep('''        f"Review: full depth on a sensitive path or past {patch['review']['lines']} lines "
            "(0: always)",''', '''        f"Review: {reviewed_by(patch)}, on a sensitive path or past "
            f"{patch['review']['lines']} lines (0: always); none when it changes no code",''')
    p.write_text(t)
    EOF
    grep -n "def _listed" -A8 plugins/factory/scripts/factory.py | head -10
    timeout 600 uv run --group dev pytest -q tests/test_patch_round.py 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       TypeError: train_round_reviewers() takes 2 positional arguments but 7 were given
    E       TypeError: train_round_reviewers() takes 2 positional arguments but 7 were given
    E       TypeError: train_round_reviewers() takes 2 positional arguments but 7 were given
    E       TypeError: train_round_reviewers() takes 2 positional arguments but 7 were given
    E       TypeError: train_round_reviewers() takes 2 positional arguments but 7 were given
    E       TypeError: train_round_reviewers() takes 2 positional arguments but 7 were given
    E       TypeError: train_round_reviewers() takes 2 positional arguments but 7 were given
    E       TypeError: train_round_reviewers() takes 2 positional arguments but 7 were given
    E       TypeError: train_round_reviewers() takes 2 positional arguments but 7 were given
    E       AssertionError: []
    E       assert 'test' in []
    E       AssertionError: [('marshal', 'plan', None), ('commit', None, None), ('commit', None, None), ('stack', None, None), ('gate', None, None), ('review', None, None), ...]
    E       assert 2 == 3
    E        +  where 2 = len([7, 13])
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'next': 'mend', 'why': None, ...}
    E       assert ('mend', None, False) == ('check', True, True)
    E
    E         At index 0 diff: 'mend' != 'check'
    E         Use -v to get more diff
    FAILED tests/test_patch_round.py::test_patch_verdicts_walks_a_round_to_done_and_to_each_stop

### Call 39

Command:
    timeout 600 uv run --group dev pytest -q tests/test_patch_round.py 2>&1 | grep -E "^FAILED" 
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_patch_round.py::test_patch_verdicts_walks_a_round_to_done_and_to_each_stop
    FAILED tests/test_patch_round.py::test_a_stopped_reviews_changes_are_offered_as_the_next_rounds_kept
    FAILED tests/test_patch_round.py::test_train_round_reviewers_by_kind[gate-kept0-paths0-False-False-want0]
    FAILED tests/test_patch_round.py::test_train_round_reviewers_by_kind[review-kept1-paths1-False-False-want1]
    FAILED tests/test_patch_round.py::test_train_round_reviewers_by_kind[review-kept2-paths2-False-False-want2]
    FAILED tests/test_patch_round.py::test_train_round_reviewers_by_kind[review-kept3-paths3-False-False-want3]
    FAILED tests/test_patch_round.py::test_train_round_reviewers_by_kind[review-kept4-paths4-False-False-want4]
    FAILED tests/test_patch_round.py::test_train_round_reviewers_by_kind[review-kept5-paths5-False-False-want5]
    FAILED tests/test_patch_round.py::test_train_round_reviewers_by_kind[review-kept6-paths6-False-True-want6]
    FAILED tests/test_patch_round.py::test_train_round_reviewers_by_kind[review-kept7-paths7-False-True-want7]
    FAILED tests/test_patch_round.py::test_train_round_reviewers_by_kind[review-kept8-paths8-False-True-want8]
    FAILED tests/test_patch_round.py::test_train_round_reviewers_by_kind[gate-kept9-paths9-True-False-want9]
    FAILED tests/test_patch_round.py::test_a_round_paired_below_is_gated_at_the_tip
    FAILED tests/test_patch_round.py::test_a_second_train_round_asks_the_marshal_first
    FAILED tests/test_patch_round.py::test_a_train_round_is_reviewed_by_its_kept_roles

### Call 40

Command:
    timeout 600 uv run --group dev pytest -q tests/test_patch_round.py -k "kept_roles or marshal_first" 2>&1 | grep -E "^E  |^tests" | head; sed -n 1111,1180p tests/test_patch_round.py
Exit: 0
Output:
    ) -> None:
        """651 R5: a due round building a `code` kept line and the answer to a line the `ui` reviewer
        raised wants `code` and `ui` alone; a due round of the person's words alone wants the run's
        full panel; a round under the limit touching no sensitive path wants none."""
        root = _ready(tmp_path / "raised", ledger=LEDGER + UI_ASKED)
        _on_main(root, "[patch]\nreview_lines = 0\n")
        _hand_ask(root, "ANSWER: D2", "KEPT: land-1: code: src/a.py:1: say more")
        v = _built_and_gated(root, capsys)
        assert (v["next"], v["missing"], v["review"]["roles"]) == (
            "review", ["code", "ui"], ["code", "ui"]
        ), v  # fmt: skip
        assert factory.patch_round.raised_roles(
            factory.patch_asks(root, _folder(root))[1], factory.read_ledger(_folder(root))
        ) == ["code", "ui"]

        words = _ready(tmp_path / "words", ledger=LEDGER + WORDS)
        _on_main(words, "[patch]\nreview_lines = 0\n")
        _hand_ask(words, "DIRECTION: R1")
        v = _built_and_gated(words, capsys)
        full = ["code", "security", "test", "behaviour"]

### Call 41

Command:
    grep -n "def _round_called" -A60 tests/test_train.py
Exit: 0
Output:
    8354-    assert "OUTCOME: acted" in _checked(root, name, said["call"])
    8355-
    8356-
    8357-@needs_uv
    8358-def test_a_put_back_lands_the_rest_without_it(tmp_path, capsys, monkeypatch) -> None:
    8359-    """596 R10, R14, R15: `PUT BACK 002` at a `round` call ejects change 2, `cause` `marshal`, its
    8360-    reason the marshal's `WHY` naming `/sdlc-factory:build 002` then `/sdlc-factory:land 002`; the
    8361-    loop takes that ejection itself; the rest re-stack and are gated again before any close and
    8362-    land; the call's checked record says it acted; the change's `eject` record and its
    8363-    `ejections.jsonl` row (`cause` `marshal`) are amended in, and `status` puts it under Needs
    8364-    you."""
    8365-    why = "its review keeps asking for more, and it holds the others up"
    8366-    marshal = _ruling(round=f"RULING: PUT BACK 002\nWHY: {why}\n")
    8367-    root, trees, readings = _round_called(tmp_path, capsys, marshal)
    8368-    names = [t.name for t in trees]
    8369-    at, after = _after_round_call(readings)
    8370-    reason = factory.train.MARSHAL_PUT_BACK.format(why=why, num="002")
    8371-    assert (after["next"], after["change"], after["cause"]) == ("eject", names[1], "marshal")
    8372-    assert (
    8373-        after["reason"] == reason

### Call 42

Command:
    grep -n "def _saying_more\|def _asking_more\|def _keeping_all\|def _keeping_once" -A18 tests/test_train.py | head -90
Exit: 0
Stages: 0 0
Output:
    8301-
    8302:def _asking_more(folder: Path, k: int, role: str) -> None:
    8303-    """A patch round's reviewers: behaviour asks for something new each round, never what an
    8304-    earlier round asked, so no loop of 581's halts the train."""
    8305-    asks = role == "behaviour"
    8306-    text = (
    8307-        verdict(factory, role, "CHANGES", (f"bb.txt:1: say more, part {k + 1}",)) if asks else None
    8308-    )
    8309-    reply = factory.patch_path(folder, k, "reviews") / f"{role}.md"
    8310-    reply.write_text(text or verdict(factory, role), encoding="utf-8")
    8311-
    8312-
    8313-def _round_called(tmp_path: Path, capsys, marshal, n: int = 3, **more) -> tuple[Path, list, list]:
    8314-    """A person's train of `n` whose change 2's landing round keeps a line, and whose patch round
    8315-    for it keeps a new one: the reading asks the marshal (`round`) before a second round."""
    8316-    root, trees = _three(tmp_path, check="true", n=n)
    8317-    _begin(root, capsys, "person")
    8318-    review, arbitrate = _keeping_once(trees[1].name)
    8319-    readings = drive_train(
    8320-        factory, root, capsys, review=review, arbitrate=arbitrate, builder=_saying_more,

### Call 43

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import re
    p = Path("tests/test_patch_round.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''        one = _ready(tmp_path / name)
            _on_main(one, "[patch]\\nreview_lines = 0\\n")
            assert _patch(one, capsys)[0] == 0
            _report(one, 1, "D1")
            _run(capsys, factory.cmd_gate, one, "008", False, False, True)
            out = _verdicts(one, capsys)
            assert out["next"] == "review" and out["missing"] == ["code", "security", "test",
                                                                  "behaviour"], out  # fmt: skip''',
    '''        one = _ready(tmp_path / name)
            _on_main(one, "[patch]\\nreview_lines = 0\\n")
            assert _patch(one, capsys)[0] == 0
            _src(one)
            _report(one, 1, "D1")
            _run(capsys, factory.cmd_gate, one, "008", False, False, True)
            out = _verdicts(one, capsys)
            assert out["next"] == "review" and out["missing"] == ["code"], "D1 is code's (651)"''')
    rep('''    _on_main(root, "[patch]\\nreview_lines = 0\\n")
        assert _patch(root, capsys)[0] == 0
        _report(root, 1, "D1")
        _run(capsys, factory.cmd_gate, root, "008", False, False, True)
        where = factory.patch_path(_folder(root), 1, "reviews")
        where.mkdir(parents=True)
        for role in ("code", "security", "test", "behaviour"):''', '''    _on_main(root, "[patch]\\nreview_lines = 0\\n")
        assert _patch(root, capsys)[0] == 0
        _src(root)
        _report(root, 1, "D1")
        _run(capsys, factory.cmd_gate, root, "008", False, False, True)
        where = factory.patch_path(_folder(root), 1, "reviews")
        where.mkdir(parents=True)
        for role in ("code",):''')
    rep('''def _report(root: Path, k: int, *built: str) -> Path:''', '''def _src(root: Path) -> None:
        """The round's builder writes `src/a.py`, so the round has code to read (651 R7)."""
        (root / "src").mkdir(exist_ok=True)
        (root / "src" / "a.py").write_text("NAME = 'keep_drafts'\\n", encoding="utf-8")


    def _report(root: Path, k: int, *built: str) -> Path:''')
    # drop the old parametrised test
    start = t.index('@pytest.mark.parametrize(\n    "cause, kept, paths, due, joins, want",')
    end = t.index('BEGAN = "2026-12-26T01:00:00Z"')
    t = t[:start] + t[end:]
    rep('''    builder is told the change below has its own round beside it, gated at the tip."""''',
        '''    builder is told the change below has its own round beside it, gated at the tip. Neither,
        on a red alone, is reviewed (651 R7)."""''')
    rep('''    unpaired = _verdicts(plain, capsys)["missing"]
        assert "test" in unpaired, unpaired''', '''    unpaired = _verdicts(plain, capsys)["missing"]
        assert unpaired == [], unpaired''')
    rep('''def test_a_train_round_is_reviewed_by_its_kept_roles(tmp_path, capsys, terms) -> None:''',
        '''def test_a_train_round_is_reviewed_by_its_kept_roles(
        tmp_path, capsys, terms, no_evidence_check
    ) -> None:''')
    rep('''def _built_and_gated(root: Path, capsys) -> dict:
        """Round 1's builder writes `src/a.py` and its report, the gate passes: the next verdict."""
        (root / "src").mkdir(exist_ok=True)
        (root / "src" / "a.py").write_text("NAME = 'keep_drafts'\\n", encoding="utf-8")
        _report(root, 1)''', '''def _built_and_gated(root: Path, capsys) -> dict:
        """Round 1's builder writes `src/a.py` and its report, the gate passes: the next verdict."""
        _src(root)
        _report(root, 1)''')
    p.write_text(t)
    EOF
    grep -n "581 R7" tests/test_patch_round.py; timeout 600 uv run --group dev pytest -q tests/test_patch_round.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'next': 'done', 'why': None, ...}
    E       assert ('done', None) == ('check', False)
    E
    E         At index 0 diff: 'done' != 'check'
    E         Use -v to get more diff
    E       AssertionError: [('marshal', 'plan', None), ('commit', None, None), ('commit', None, None), ('stack', None, None), ('gate', None, None), ('review', None, None), ...]
    E       assert 2 == 3
    E        +  where 2 = len([7, 13])
    FAILED tests/test_patch_round.py::test_a_round_paired_below_is_gated_at_the_tip
    FAILED tests/test_patch_round.py::test_a_second_train_round_asks_the_marshal_first

### Call 44

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_patch_round.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''    a red check on the base branch and a red attempt on its build; its reviewers are those of an
        unpaired round on the same red, `test` among them; done, its record says `GATE: tip`; its
        builder is told the change below has its own round beside it, gated at the tip. Neither,
        on a red alone, is reviewed (651 R7)."""''', '''    a red check on the base branch and a red attempt on its build; its reviewers are those of an
        unpaired round on the same red and kept line, `code` among them; done, its record says `GATE:
        tip`; its builder is told the change below has its own round beside it, gated at the tip."""''')
    rep('''        plain, _folder(plain), BEGAN, {"cause": "gate", "kept": [], "gate": red}''',
        '''        plain, _folder(plain), BEGAN, {"cause": "gate", "kept": KEPT_FLAG, "gate": red}''')
    rep('''    unpaired = _verdicts(plain, capsys)["missing"]
        assert unpaired == [], unpaired''', '''    unpaired = _verdicts(plain, capsys)["missing"]
        assert "code" in unpaired, unpaired''')
    rep('''    need = {"cause": "gate", "kept": [], "paired_below": "007-low", "gate": red}''',
        '''    need = {"cause": "gate", "kept": KEPT_FLAG, "paired_below": "007-low", "gate": red}''')
    rep('''BEGAN = "2026-12-26T01:00:00Z"''', '''BEGAN = "2026-12-26T01:00:00Z"
    KEPT_FLAG = ["land-1: code: name the flag"]''')
    p.write_text(t)

    p = Path("tests/test_train.py")
    t = p.read_text()
    rep('''def _round_called(tmp_path: Path, capsys, marshal, n: int = 3, **more) -> tuple[Path, list, list]:
        """A person's train of `n` whose change 2's landing round keeps a line, and whose patch round
        for it keeps a new one: the reading asks the marshal (`round`) before a second round."""
        root, trees = _three(tmp_path, check="true", n=n)
        _begin(root, capsys, "person")
        review, arbitrate = _keeping_once(trees[1].name)
        readings = drive_train(
            factory, root, capsys, review=review, arbitrate=arbitrate, builder=_saying_more,''',
    '''def _adding_more(tree: Path, folder: Path, k: int, reading: dict) -> str:
        """A builder that makes each round's kept change as a line of its own in `bb.txt`, so every
        round has code for its reviewers to read (651 R7)."""
        with (tree / "bb.txt").open("a", encoding="utf-8", newline="\\n") as f:
            f.write(f"more, part {k}\\n")
        return "Said more in bb.txt.\\n\\n## Evidence\\n\\n$ true\\nexit: 0\\n"


    def _round_called(tmp_path: Path, capsys, marshal, n: int = 3, **more) -> tuple[Path, list, list]:
        """A person's train of `n` whose change 2's landing round keeps a line, and whose patch round
        for it keeps a new one: the reading asks the marshal (`round`) before a second round."""
        root, trees = _three(tmp_path, check="true", n=n)
        _begin(root, capsys, "person")
        review, arbitrate = _keeping_once(trees[1].name)
        readings = drive_train(
            factory, root, capsys, review=review, arbitrate=arbitrate, builder=_adding_more,''')
    p.write_text(t)
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_patch_round.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    52 passed in 33.29s

### Call 45

Command:
    time timeout 890 uv run --group dev pytest -q tests/test_train.py -x -q 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -20
Exit: 0
Stages: 0
Output:
    E       AssertionError: [{'under_way': True, 'next': 'patch-check', 'change': '002-bb', 'worktree': '/private/var/folders/77/7hp7dyv131s3j_278...78136t8cr0000gn/T/pytest-of-<term>/pytest-3131/test_a_fix_after_a_review_revi0/host/.claude/
    E       assert ([])
    FAILED tests/test_train.py::test_a_fix_after_a_review_reviews_again - Asserti...
    timeout 890 uv run --group dev pytest -q tests/test_train.py -x -q 2>&1  303.03s user 281.99s system 81% cpu 11:55.84 total
    grep -E "^E  |^FAILED|passed|failed"  0.25s user 0.42s system 0% cpu 11:55.83 total
    head -20  0.00s user 0.00s system 0% cpu 11:55.83 total

### Call 46

Command:
    grep -n "def test_a_fix_after_a_review_reviews_again" -A40 tests/test_train.py
Exit: 0
Output:
    7165-    assert checks[0]["roles"] and checks[1]["roles"] == checks[0]["roles"], checks
    7166-    assert checks[1]["gate"] is True, "the fixed build gated afresh"
    7167-    assert calls == ["patch-build", "patch-fix"]
    7168-
    7169-
    7170-@needs_uv
    7171-def test_a_done_round_is_amended_then_the_stack_moves(tmp_path, capsys) -> None:
    7172-    """581 R9: while change 2's train round runs, or is done and not yet amended, every reading
    7173-    names change 2's round; `patch-end` amends it into the landing commit, change 3 restacks on
    7174-    the new commit next, and the tip's old red reads for no stacked commit: the new tip is gated
    7175-    afresh, green."""
    7176-    root, trees = _red_middle(tmp_path)
    7177-    names = [t.name for t in trees]
    7178-    _begin(root, capsys, "person")
    7179-    readings = drive_train(factory, root, capsys, until=_named)
    7180-    before = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"]
    7181-    ending = drive_train(
    7182-        factory, root, capsys, builder=_fixing, until=lambda r: r["next"] == "patch-end"
    7183-    )
    7184-    # Its round recorded done but not yet amended in, as a loop killed between the two leaves it.

### Call 47

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    t = p.read_text()
    old = '''def test_a_fix_after_a_review_reviews_again(tmp_path, capsys) -> None:
        """581 R6: a round whose gate goes red after its reviewers read the build sends the builder
        its record (`patch-fix`); the fix changes the build, so the next `patch-check` gates it and
        names every reviewer again: a reply counts only for the build its session read."""'''
    new = '''def test_a_fix_after_a_red_round_gates_again(tmp_path, capsys) -> None:
        """581 R6: a round whose gate goes red sends the builder its record (`patch-fix`); the fix
        changes the build, so the next `patch-check` gates it afresh. A round opened for a red that
        builds no kept line names no reviewer (651 R7); a reply counting only for the build its
        session read is `test_a_train_round_is_reviewed_by_its_kept_roles`'."""'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old = '''    assert checks[0]["roles"] and checks[1]["roles"] == checks[0]["roles"], checks'''
    new = '''    assert checks[0]["roles"] == checks[1]["roles"] == [], checks'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)

    p = Path("tests/test_patch_round.py")
    t = p.read_text()
    old = '''    v = _verdicts(root, capsys)
        assert v["review"]["due"] is True, v["review"]
        assert v["review"]["roles"] == ["behaviour", "docs"], v["review"]
    '''
    new = '''    v = _verdicts(root, capsys)
        assert v["review"]["due"] is True, v["review"]
        assert v["review"]["roles"] == ["behaviour", "docs"], v["review"]
        _reviewed(root, capsys, v["missing"])
        assert _verdicts(root, capsys)["missing"] == [], "each replied for the build as it stands"
        (root / "tests" / "test_a.py").write_text("def test_a(): assert 1\\n", encoding="utf-8")
        v = _verdicts(root, capsys)
        assert v["missing"] == ["behaviour", "docs"], "a reply counts only for the build it read"
    '''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_patch_round.py -k kept_roles 2>&1 | tail -2; grep -n "def _red_middle\|def _fixing" -A3 tests/test_train.py | head
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed, 51 deselected in 18.84s
    6953:def _red_middle(tmp_path: Path) -> tuple[Path, list[Path]]:
    6954-    """Three ready changes, the middle one adding `bad.txt`, which the base branch's check
    6955-    refuses: a red tip the bisection lays on change 2."""
    6956-    root = _repo(tmp_path, "test ! -f bad.txt")
    --
    6965:def _fixing(tree: Path, folder: Path, k: int, reading: dict) -> str:
    6966-    """A builder that removes what the gate refuses, and says so."""
    6967-    (tree / "bad.txt").unlink(missing_ok=True)
    6968-    return FIXED_REPORT
    --

### Call 48

Command:
    timeout 3000 uv run --group dev pytest -q tests/test_train.py -p no:cacheprovider > /tmp/651-train.log 2>&1; tail -30 /tmp/651-train.log | grep -E "^FAILED|passed|failed"
Exit: none (it ran in the background)
Output:
    Command running in background with ID: b5srupvhs. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-651-reviews-run-where-they-catch/7a3da204-1c4a-4948-8d06-49e98999227e/tasks/b5sr

### Call 49

Command:
    grep -n "def land_verdict\|def unskipped\|def _land_gate_state\|def land_parts\|def land_blocks\|def kept_at_landing\|def read_land_step\|land-step\|def cmd_land_verdicts\|def _rounds_at_depth\|def land_signals" plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py scripts/run_records.py | head -30
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:177:def _land_gate_state(root: Path, folder: Path, n: int, settled: bool = False) -> dict | None:
    plugins/factory/scripts/landing.py:648:def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:
    plugins/factory/scripts/landing.py:873:def land_blocks(batch: list[dict]) -> list[str]:
    plugins/factory/scripts/landing.py:1622:def land_signals(
    plugins/factory/scripts/landing.py:2546:    a landing step: no `runs/land-step.md`, no landing time. Exit 0 for any attempt recorded, 1
    plugins/factory/scripts/landing.py:4216:def cmd_land_verdicts(root: Path, ident: str, record: bool = False) -> int:
    plugins/factory/scripts/landing.py:4233:    `runs/land-step.md` with its problems, for the board. git's answers are kept for this call
    plugins/factory/scripts/landing.py:4253:def unskipped(run: dict) -> list[str]:
    plugins/factory/scripts/landing.py:4264:def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:
    plugins/factory/scripts/landing.py:4440:def kept_at_landing(folder: Path) -> dict | None:
    plugins/factory/scripts/factory.py:75:they take to `runs/land-step.md` (`_record_land()`), for the board's landing track; `land --close`
    plugins/factory/scripts/factory.py:3292:def _rounds_at_depth(root: Path, folder: Path, cfg: dict) -> tuple[list[dict], list[str], dict]:
    plugins/factory/scripts/factory.py:5119:    """`runs/land-step.md`'s text: the step, the landing round, the moves followed and their
    plugins/factory/scripts/factory.py:5145:    """Write `runs/land-step.md` for landing step `step`, keeping `SINCE:` while the step and
    scripts/run_records.py:277:LAND_STEP = Path("runs") / "land-step.md"
    scripts/run_records.py:705:    """The stop a factory landing recorded in `folder`'s `runs/land-step.md`, a `stop` or a train's
    scripts/run_records.py:728:    `test` or `shipped`, a `runs/land-step.md` opening with a `STEP:` line that names a step of
    scripts/run_records.py:2413:def read_land_step(text: str) -> dict | None:
    scripts/run_records.py:2414:    """`runs/land-step.md`'s fields, as `factory.py`'s `read_land_step()` reads them (a test pins

### Call 50

Command:
    sed -n 4216,4460p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def kept_at_landing(folder: Path) -> dict | None:
        """What the newest landing round with a reply kept (311 R1), for a patch round to build (456
        R9): `{round, lines}`, each line `<role>: <change>` as the reviewer asked it
        (`read_verified()`). None when that round kept nothing, or its `verified.md` is missing or
        doesn't read (the mend's business). An empty round a stack opened is passed over."""
        found = [p for p in (folder / "reviews").glob("land-*") if p.is_dir() and p.name[5:].isdigit()]
        for path in sorted(found, key=lambda p: int(p.name[5:]), reverse=True):
            roles = sorted(p.stem for p in path.glob("*.md") if p.name != factory.run_records.VERIFIED)
            if not roles:
                continue
            k = int(path.name[5:])
            reviews = land_reviews(path, roles)
            verified, wrong = factory.read_verified(path / factory.run_records.VERIFIED, k, reviews)
            if wrong or not verified or not verified["kept"]:
                return None
            lines = [" ".join(f"{a['role']}: {a['change']}".split()) for a in verified["kept"]]
            return {"round": k, "lines": lines}
        return None

### Call 51

Command:
    sed -n 3292,3420p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def person_step(line: str) -> tuple[str, bool] | None:
        """A `- PERSON:` line's step, its whitespace collapsed and its `[before build]` marker
        (`BEFORE_BUILD_RE`) dropped, and whether it had one (448 R15); None for no step."""
        m = PERSON_RE.match(line)
        if not m:
            return None
        text = m.group(1)
        marked = BEFORE_BUILD_RE.match(text)
        step = " ".join(text[marked.end() :].split()) if marked else " ".join(text.split())
        return (step, bool(marked)) if step else None


    def person_lines(folder: Path) -> list[tuple[int, str, bool]]:
        """Each person's step the current run's builder reports name, once, as (the round that first
        names it, its step, whether it is marked before build), in round then line order: from
        `build/round-<N>.md` alone, N from the run's first round (the newer of the newest restart's
        and the upgrade's, as `_rounds_at_depth()` reads them) to the newest; an earlier run's were
        sent back with its code, and a gate's or a landing's record is no builder report (250 R2)."""
        restarts, upgrade = read_restarts(folder)[0], read_upgrade(folder)[0]

### Call 52

Command:
    sed -n 150,260p plugins/factory/scripts/landing.py; grep -n "def read_gate_file" -A40 plugins/factory/scripts/factory.py | head -60
Exit: 0
Stages: 0 0
Output:
    5677-                             "bisects": None, "source": None, "tail": []})  # fmt: skip
    5678-            in_tail = False
    5679-        elif in_tail and line.startswith("    "):
    5680-            attempts[-1]["tail"].append(line[4:])
    5681-        elif attempts and line.startswith("Command: "):
    5682-            attempts[-1]["command"] = line[len("Command: ") :].strip()
    5683-        elif attempts and (m := run_records.SCOPE_RE.match(line)):
    5684-            attempts[-1]["scope"] = m.group(1)
    5685-        elif attempts and (m := WORKTREE_RE.match(line)):
    5686-            attempts[-1]["worktree"] = m.group(1)
    5687-        elif attempts and (m := CHANGED_RE.match(line)):
    5688-            attempts[-1]["changed"] = m.group(1)
    5689-        elif attempts and (m := UNTRACKED_RE.match(line)):
    5690-            attempts[-1]["untracked"] = int(m.group(1))
    5691-        elif attempts and (m := REUSED_LINE_RE.match(line)):
    5692-            attempts[-1]["reused"] = m.group(1)
    5693-        elif attempts and (m := BISECTS_RE.match(line)):
    5694-            attempts[-1]["bisects"] = m.group(1)
    5695-        elif attempts and (m := run_records.TIMED_OUT_RE.match(line)):
    5696-            attempts[-1]["timed_out"] = m.group(1)

### Call 53

Command:
    sed -n 5685,5730p plugins/factory/scripts/factory.py; grep -n "bisect" plugins/factory/scripts/factory.py | head -30
Exit: 0
Stages: 0 0
Output:
    5694:            attempts[-1]["bisects"] = m.group(1)
    7373:    `BISECT_ENV`, set there only for a bisected prefix's gate (564 R5). It starts
    7459:    `check` and `bisect_remote` before a bisected prefix's `bisect_check` (572). The host's other
    7694:    "bisect": ("bisect_remote", "bisect_check"),
    7704:    "bisect": ("gate", "land", "bisect"),
    7898:    bisects, report = None, None
    7919:        # the tip of a train of one, or at a bisected prefix. Its record goes where round 1's
    7940:            # branch's `bisect_check`, told the tip's red record.
    7941:            if cut := train.bisect_for(root, named[0], folder.name):
    7942:                (command, extra, bisects), scope = cut, "bisect"
    7965:    # that first: a round's `round_check`, a landing's full `check` (no remainder, no bisect, no
    7966:    # leak, whose red runs nothing) and a bisected prefix's `bisect_check`, each only where its
    8074:    # 564 R3: the red a bisect was told, by a path from the change folders, never this machine's.
    8075:    if bisects is not None:
    8076:        said += f"Bisects: {bisects}\n"
    8146:    `Reused:` line (R4). At a bisected prefix below a red train tip that no reuse settles, the
    8147:    base branch's `[commands] bisect_check` runs in `check`'s place (`train.bisect_for()`), told
    8148:    the tip's red record in `BISECT_ENV`, its attempt `Scope: bisect` with a `Bisects:` line
    8149:    naming that red (564 R3). A landing's full `check` and a prefix's `bisect_check` try the base
    8150:    branch's `[commands] land_remote` and `bisect_remote` first, as a round's `round_check` tries

### Call 54

Command:
    grep -n "def covers\|def train_names" -A22 plugins/factory/scripts/train.py | head -60; grep -n '"gates"\]\.append\|gates.append\|\["gates"\] +=' plugins/factory/scripts/train.py | head
Exit: 0
Stages: 0 0
Output:
    2288-
    2289-
    2290-def _red_on(state: dict, name: str) -> dict | None:
    2291-    """The newest gate entry on change `name`'s stacked commit that isn't a bisect, when it is a
    2292-    FAIL; else None."""
    2293-    stacked = state["changes"][name].get("stacked")
    2294-    mine = [
    2295-        g
    2296-        for g in state["gates"]
    2297-        if g["change"] == name and g["commit"] == stacked and g.get("scope") != "bisect"
    2298-    ]
    2299-    return mine[-1] if stacked and mine and mine[-1]["verdict"] != "PASS" else None
    2300-
    2301-
    2302-def _gating(state: dict) -> list[str]:
    2303-    """The live changes the gate reads: every one, but the changes the marshal added on top of a
    2304-    red tip (604), never yet gated, wait above it, out of the gate's reading, until that red is
    2305-    settled (a patch or an ejection re-stacks what is below them); the tip is then gated with
    2521:            state["gates"].append({
    4042:            reused_gates.append(reused)

### Call 55

Command:
    sed -n 5100,5200p plugins/factory/scripts/factory.py; sed -n 2400,2470p scripts/run_records.py; grep -n "def read_land_step" -A30 plugins/factory/scripts/factory.py
Exit: 0
Output:
                continue
            if not isinstance(seconds, int | float) or isinstance(seconds, bool) or seconds < 0:
                continue
            rows.append({"step": row["step"], "round": rnd, "seconds": float(seconds)})
        return rows


    def cost(folder: Path) -> dict | None:
        """What the run's agents cost, from `runs/costs.jsonl`, as `factory.py`'s `run_cost()` sums
        it (each session's last reported total; a test pins the two), plus their time: None without
        the file. Read as bytes, each line parsed by `json.loads()`, so a line holding a byte that
        won't decode is a `ValueError`, counted unknown like a line that won't parse (401)."""
        path = folder / COSTS
        if not path.is_file():
            return None
        last: dict[str, dict] = {}
        duration = runs = unknown = 0
        for line in path.read_bytes().splitlines():
            try:
                row = json.loads(line)

### Call 56

Command:
    grep -n "skipped\|land_step\|land-step\|left_out" scripts/board.py | head -40; grep -n "_record_land(root, folder, \"" plugins/factory/scripts/*.py | head -30
Exit: 0
Stages: 0 0
Output:
    1082:                label += f", builder skipped {', '.join(s['role'] for s in skipped)}"
    1083:                title = "; ".join(f"{s['role']}: {s['why']}" for s in skipped)
    1201:    """A landing's track, from the step its last command recorded (`runs/land-step.md`): the
    1209:    rec = sdlc.run_records.read_land_step(path.read_text(encoding="utf-8", errors="replace"))
    1351:    an integer `duration_ms` is skipped. The landing's other steps (`LAND_TIMES_STEPS`) come from
    plugins/factory/scripts/factory.py:7949:        _record_land(root, folder, "build" if build else "gate")
    plugins/factory/scripts/factory.py:13114:            _record_land(root, folder, "checks" if _before_commit(folder) else "recheck")
    plugins/factory/scripts/factory.py:13325:            _record_land(root, folder, "cases")
    plugins/factory/scripts/factory.py:13330:        _record_land(root, folder, "cases")
    plugins/factory/scripts/landing.py:162:    factory._record_land(root, folder, "stop", [plain, why] if plain and plain != why else [why])
    plugins/factory/scripts/landing.py:3100:        factory._record_land(root, folder, "ship")
    plugins/factory/scripts/landing.py:3124:        factory._record_land(root, folder, "ship")
    plugins/factory/scripts/landing.py:3497:    factory._record_land(root, folder, "stop", [plain, why] if plain and plain != why else [why])
    plugins/factory/scripts/landing.py:3521:    factory._record_land(root, folder, "stack")
    plugins/factory/scripts/landing.py:3576:    factory._record_land(root, folder, "close")
    plugins/factory/scripts/landing.py:3685:        factory._record_land(root, folder, "stop", plain)
    plugins/factory/scripts/landing.py:4249:        factory._record_land(root, folder, "stop", out["problems"])
    plugins/factory/scripts/patch_round.py:864:    factory._record_land(root, folder, "patch")
    plugins/factory/scripts/train.py:4334:            factory._record_land(root, folder, "stack")
    plugins/factory/scripts/train.py:4338:        factory._record_land(root, folder, "stack")

### Call 57

Command:
    sed -n 110,140p scripts/board.py; sed -n 1050,1100p scripts/board.py; sed -n 1195,1300p scripts/board.py; grep -n "_record_land(" plugins/factory/scripts/factory.py | head -30
Exit: 0
Stages: 0 0
Output:
                    table[name] = {"seconds": round(statistics.median(values)), "samples": len(by)}
            _HISTORY[key] = (tip, table)
            return table


    def history_samples(
        home: Path, trunk: str
    ) -> dict[tuple[str, int, str | None], dict[str, list[float]]]:
        """Each step's seconds at each tier and review depth, by change, from the newest `WINDOW`
        `Close` commits on the base branch's first-parent line that removed a `runs/costs.jsonl`: the
    75:they take to `runs/land-step.md` (`_record_land()`), for the board's landing track; `land --close`
    5137:def _record_land(
    7949:        _record_land(root, folder, "build" if build else "gate")
    12234:            _record_land(root, folder, LAND_TASK_STEP[task])
    13097:    commit it records the landing step `checks` (`_record_land()`), for the board;
    13114:            _record_land(root, folder, "checks" if _before_commit(folder) else "recheck")
    13311:    commit it records the landing step `cases` (`_record_land()`), for the board. It runs after
    13325:            _record_land(root, folder, "cases")
    13330:        _record_land(root, folder, "cases")
    13490:# cost line, its step and the time of the step it left, `_record_land()`'s `LAND_TIMES`, a fresh

### Call 58

Command:
    grep -n "land_verdict(" plugins/factory/scripts/*.py scripts/*.py | head; grep -n "land-verdicts" skills/*/SKILL.md plugins/factory/skills/*/SKILL.md plugins/factory/skills/*/*.md | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:11703:    its prompt is built from (`state`, the build loop's; `land_verdict()`'s for a landing) that
    plugins/factory/scripts/factory.py:11706:        state = landing.land_verdict(root, folder, cfg, land_round(folder))
    plugins/factory/scripts/factory.py:11832:        state = landing.land_verdict(root, folder, cfg, n)
    plugins/factory/scripts/factory.py:11855:        state = landing.land_verdict(root, folder, cfg, n)
    plugins/factory/scripts/landing.py:318:    `land_verdict()` for the round its marker names (`runs/land-resolved`'s first line) says
    plugins/factory/scripts/landing.py:346:        if not n or land_verdict(root, folder, cfg, n, settled=True)["next"] != "pass":
    plugins/factory/scripts/landing.py:2487:        # Removed since the yes: nothing runs (`land_verdict()` reads no file as a PASS), and
    plugins/factory/scripts/landing.py:4247:    out = land_verdict(root, folder, cfg, n)
    plugins/factory/scripts/landing.py:4264:def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:
    plugins/factory/scripts/train.py:1362:    write_train(main, state)  # the gates read, for `_land_gate_state()` under `land_verdict()`
    plugins/factory/skills/land/steps.md:79:- **`review`**, **`arbitrate`**, **`mend`**: the change's landing round, as `land-verdicts` reads it:

### Call 59

Command:
    sed -n 1340,1420p plugins/factory/scripts/train.py; sed -n 60,110p plugins/factory/skills/land/steps.md
Exit: 0
Output:
      commit; the rest re-stack and the new tip is gated again. When the first change is at fault
      twice in a row, the base branch's own check is the likelier fault: the train stops.
    - **`review`**, **`arbitrate`**, **`mend`**: the change's landing round, as `land-verdicts` reads it:
      each missing reviewer, started together (`agent <NNN> --task land-review --role <role>`), the
      arbiter when one asks for changes (`--task land-arbitrate`), or each role a mend names, once a
      round (`--task land-mend --role <role>`).
    - **`accept`**: the change's acceptance checks again on its commit as stacked (`accept <NNN>`),
      only while the reading clears them, read again from `checks.md` just before the run; a check
      that fails is the landing round's to read, an ejection with `cause` `review`. One only
      out of time stops there too, for the person to run again (`resume.md`).
    - **`checks`**: a `checks.md` changed since the yes whose every added or edited command passes the
      read-only list: the approver, in a fresh session, judges the changes (`agent <NNN> --task
      land-checks`), its reply filed in `build/land-<n>.checks.md` under the hash
      of the file it judged; `CHECKS: HARMLESS` clears them, anything else stops at `accept`.
    - **`close`**: `land <NNN> --close`, from the main checkout: its own commits rebased onto the base
      past the `Close` commits before it, its `runs/land-train.md` and the landing's record amended
      in, and `sdlc.py close` merges, archives, removes its folder, worktree and branch, and pushes as
      `git.push` says. When the base branch moved since the train last stacked (`moved`), every change
      not landed re-stacks and is gated again, up to `land.moves` times, but past a move that touches
      only the register it rebases each change as it closes, with no new gate or review.

### Call 60

Command:
    grep -n "read_land_step\|SKIPPED_RE" plugins/factory/scripts/*.py scripts/*.py tests/*.py | head -20; grep -n "land-verdicts" plugins/factory/skills/land/*.md | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:23:record (`_record_land()`, `read_land_step()`, which the board's copies follow) and the review's
    plugins/factory/scripts/train.py:1818:            old = factory.run_records.read_land_step(
    plugins/factory/scripts/train.py:1852:            old = factory.run_records.read_land_step(
    scripts/board.py:1209:    rec = sdlc.run_records.read_land_step(path.read_text(encoding="utf-8", errors="replace"))
    scripts/run_records.py:228:SKIPPED_RE = re.compile(r"^SKIPPED: ([a-z]+): (.+?)\s*$")
    scripts/run_records.py:794:        rec = read_land_step((folder / LAND_STEP).read_text(encoding="utf-8", errors="replace"))
    scripts/run_records.py:2409:                    for m in map(SKIPPED_RE.match, lines) if m],
    scripts/run_records.py:2413:def read_land_step(text: str) -> dict | None:
    scripts/run_records.py:2414:    """`runs/land-step.md`'s fields, as `factory.py`'s `read_land_step()` reads them (a test pins
    scripts/run_records.py:2917:    land = read_land_step(step_text or "")
    scripts/sdlc.py:6024:                step = run_records.read_land_step(
    tests/test_board.py:2192:        rec = factory.run_records.read_land_step(text)
    tests/test_board.py:3376:        got = sdlc.run_records.read_land_step(text)
    tests/test_board.py:4210:        assert factory.run_records.read_land_step(text)["waits"] == out.get("waits"), out
    tests/test_land.py:2381:    step = factory.run_records.read_land_step(
    tests/test_land.py:5360:    step = factory.run_records.read_land_step(
    tests/test_land.py:5948:    step = factory.run_records.read_land_step(
    tests/test_land.py:6302:    step = factory.run_records.read_land_step(
    tests/test_land.py:6396:        factory.run_records.read_land_step(path.read_text(encoding="utf-8"))
    plugins/factory/skills/land/steps.md:79:- **`review`**, **`arbitrate`**, **`mend`**: the change's landing round, as `land-verdicts` reads it:

### Call 61

Command:
    sed -n 1805,1865p plugins/factory/scripts/train.py
Exit: 0
Output:
        for other in live[: live.index(folder.name)]:
            where = state["changes"][other].get("worktree")
            if not where or not _stacked(state, other):
                continue
            mine = Path(where) / factory.work_rel(Path(where)) / other
            try:
                old = factory.run_records.read_land_step(
                    (mine / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
                )
            except OSError:
                old = None
            if not mine.is_dir() or (old and old["step"] in ("stop", "eject")):
                continue
            factory._record_land(root, mine, step)


    def _ungated(main: Path, base: str) -> str | None:
        """Why the train gates nothing, or None while the base branch names a `[commands] check`
        (217 R6): read from the base branch each time, never stored in the train's state."""
        if factory._base_check(main, base) is not None:

### Call 62

Command:
    grep -n "^def _\|^[A-Z_]* = " tests/test_land.py | head -80; grep -n "behaviour alone\|\[\"behaviour\"\]" tests/test_land.py | head -20
Exit: 0
Stages: 0 0
Output:
    5003:def _landing(tmp_path: Path, capsys, config: str | None = None) -> tuple[Path, Path]:
    5019:def _replies(
    5380:def _move(root: Path, n: int) -> None:
    5387:def _bound(root: Path, moves: int) -> None:
    5394:def _behind_by(root: Path, n: int, start: int = 0) -> None:
    5405:def _behind_entry(root: Path, capsys) -> dict:
    595:    assert (out["next"], out["missing"]) == ("review", ["behaviour"]), out
    4757:    assert out["next"] == "accept" and out["missing"] == ["behaviour"], out
    5089:    assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), out
    5093:    assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), "no section at all"
    5110:    assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), out
    5114:    assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), "no verdict: asked for one"
    5132:    assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), out
    5140:    assert (out["next"], out["reask"]) == ("reask", ["behaviour"]), out
    5165:    assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), out
    5173:    assert (out["next"], out["reask"]) == ("reask", ["behaviour"]), out
    5196:    assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), out
    5344:    assert (out["next"], out["mend"], out["reask"]) == ("mend", ["behaviour"], []), out
    5348:    assert (out["next"], out["mend"], out["reask"]) == ("reask", [], ["behaviour"]), out
    7185:    assert L.land_verdict(tmp_path, fresh, {}, 1)["missing"] == ["behaviour"], "an old ask: none"

### Call 63

Command:
    sed -n 440,600p tests/test_land.py; sed -n 2852,2880p tests/test_land.py; sed -n 5003,5040p tests/test_land.py
Exit: 0
Output:
    ) -> list[list[str]]:
        """A stand-in for `claude -p` that replies `reply`, reporting `figures`, its session's stream
        the calls `ran` says it ran (`reply`'s own when None, `said_calls()`); the argv of each call,
        in order."""
        calls: list[list[str]] = []

        def fake(argv: list[str], cwd: Path):
            calls.append(argv)
            return 0, [reply], None, figures, said_calls(reply if ran is None else ran)

        monkeypatch.setattr(factory, "_claude", fake)
        return calls


    @needs_uv
    def test_a_landing_review_reads_the_change_from_its_rounds_own_base(tmp_path, capsys) -> None:
        """121: a commit that reaches the base branch after the landing rebased the change is never
        in the diff its reviewers and arbiter are told to read, so it never reads as the change's."""
        root, tree = _landing(tmp_path, capsys)
        folder = _folder(tree)

### Call 64

Command:
    grep -n "def land_round\|def unrun_replies\|def land_gate_path\|def landed_build" -A14 plugins/factory/scripts/factory.py | head -80; grep -n "def _stack\b\|def _stack(" -A20 tests/test_land.py | head -30; sed -n 796,804p tests/test_land.py
Exit: 0
Output:
    4791-        return reading
    4792-    code, out = _run(capsys, factory.train.cmd_resolve, tree, num, False, onto=reading["onto"])
    4793-    assert code == 0, out
    4794-    return out
    4795-
    4796-
    4797-@needs_uv
    4798-def test_a_batch_with_checks_a_note_and_an_irreversible_path_lands_through_factory_alone(
    4799-    tmp_path, capsys
    4800-) -> None:
    4801-    """103 R13: a batch with acceptance checks, an undone note and an irreversible path (two
    def _config(root: Path, text: str) -> None:
        """The base branch's `.sdlc/config.toml`, committed on main before any change is made."""
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "config")


    def _with_cases(monkeypatch, scope: list[str]) -> None:

### Call 65

Command:
    grep -n "^ATTEMPT_VERDICT_RE\|^BUILD_RE\|^SCOPE_RE\|^UNRUN\b\|^UNRUN =" -A1 scripts/run_records.py; sed -n 3032,3060p plugins/factory/scripts/factory.py; grep -n "def _train\b\|def _train(" -A8 tests/test_land.py
Exit: 0
Output:
            old = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
            lines = [line for line in old if not line.startswith(f"{rel}: ")]
            fresh = not path.exists() and not ever_vouched(root, folder, run_records.UNRUN.as_posix())
            trusted = fresh or vouched(root, folder, path) or (bool(old) and not lines)
            if why is not None:
                lines.append(f"{rel}: {why}")
            if lines or path.is_file():
                text = "".join(f"{line}\n" for line in lines)
                if trusted:
                    with suppress(OSError):
                        _vouch(root, folder, path, text)
    4773:def _train(root: Path, capsys, trees: list[Path], by: str = "auto") -> None:
    4774-    """Begin a train over `trees`' changes, unless one is under way."""
    4775-    if factory.read_train(root) is not None:
    4776-        return
    4777-    code, out = _run(capsys, factory.train.cmd_train, root, begin=[t.name for t in trees], by=by)
    4778-    assert code == 0 and out["state"] == "begun", out
    4779-
    4780-
    4781-def _stack(root: Path, tree: Path, capsys, by: str = "auto") -> dict:

### Call 66

Command:
    sed -n 2510,2535p plugins/factory/scripts/train.py; grep -n "def write_train\|def read_train" plugins/factory/scripts/*.py
Exit: 0
Output:
                if (name, stacked, i) in seen:
                    continue
                seen.add((name, stacked, i))
                state["gates"].append({
                    "change": name, "commit": stacked, "attempt": i, "verdict": attempt["verdict"],
                    "exit": attempt["exit"], "prefix": train_live(state).index(name) + 1,
                    "file": f"{name}/{path.relative_to(folder).as_posix()}",
                    "scope": attempt["scope"], "command": attempt["command"],
                    "reused": attempt["reused"], "bisects": attempt.get("bisects"),
                })  # fmt: skip
                if said := _gate_reused(state["gates"][-1]):
                    state["gate_reused"] = said  # said once, in the reading that first reads it
        return forged


    def _gate_reused(gate: dict) -> dict | None:
        """What a train's gate entry says of a reuse (484 R6): for a PASS that stands on a round
        attempt (its `Reused:` line), `{change, from, attempt, tree, ran}`, `ran` the `land_rest`
    plugins/factory/scripts/factory.py:13390:def read_train(root: Path) -> dict | None:
    plugins/factory/scripts/train.py:243:def write_train(root: Path, state: dict | None) -> None:

### Call 67

Command:
    sed -n 648,960p plugins/factory/scripts/landing.py | grep -n "Review\|skip\|panel\|def \|signals" | head -40
Exit: 0
Stages: 0 0 0
Output:
    157:def _cases_part(root: Path, folder: Path, cases: dict) -> dict:
    162:    `skipped`, whether a host's run was `inconclusive` (from its record), and the `run`. An
    174:        "skipped": note["skipped"] if note else None, "run": note["run"] if note else None,
    175:    }  # fmt: skip
    178:def _usd(amount: float) -> str:
    183:def escalation_lines(root: Path, folder: Path, ledger: list[dict] | None = None) -> list[str]:
    207:def intent_parts(folder: Path) -> dict:
    220:def land_shown(batch: list[dict]) -> str:
    226:def land_blocks(batch: list[dict]) -> list[str]:
    229:    proposed) right under it (275 R1), the reviewers its builder skipped with their reasons on
    230:    one `Review:` line (569 R12), then each part `land_parts()` gives it, only those it
    243:    def listed(head: str, items: list[str]) -> list[str]:
    254:        if skipped := c.get("skipped"):
    255:            said = ", ".join(f"{s['role']} ({s['why']})" for s in skipped)
    256:            lines.append(f"  Review: the builder skipped {said}")
    262:        ])  # fmt: skip
    279:                         for k in c.get("commands") or []])  # fmt: skip
    285:        ]  # fmt: skip
    290:                         for d in c.get("settled") or []])  # fmt: skip
    299:                         for f in c.get("findings") or []])  # fmt: skip

### Call 68

Command:
    sed -n 648,745p plugins/factory/scripts/landing.py; sed -n 873,910p plugins/factory/scripts/landing.py; grep -n "def skipped_reviewers" -A25 plugins/factory/scripts/landing.py
Exit: 0
Output:
    644-        return []
    645-    return (factory.run_records.read_step(text) or {}).get("skipped") or []
    646-
    647-
    648-def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:
    649-    """What the batch's yes approves for change `folder`, each part empty when it has none: its
    650-    acceptance checks, each `passed` when its accept record is a vouched, current `PASS`
    651-    (`_accept_state()`, 308 R11; after a refused commit too, 308 D3), its `warning`, the
    652-    line `sdlc.py` wrote of it, else None (`warnings_by_check()`, 511 R7), and its `timeout` when
    653-    it sets its own (`own_limit()`, 529), its person's steps
    654-    (`factory.person_steps()`, never a check), its skills' cases with the cap, its undone notes,
    655-    each with its whole text (`note_items()`) and the disposition the approver proposed for its
    656-    first line or its whole text (a seed titled by the note's first sentence when none was; a bug
    657-    with what the question shows of it; a nit with its weights and what the question shows of it,
    658-    or, when it can't be filed, a seed saying why, 371), its assumed decisions (the open
    659-    defaults, each with what the build assumed, its first `- OPTION:`, and the approver's
    660-    `- CONFIRM:` reason, each None when it has none), the defaults the approver settled, each
    661-    with its reason, never among those to confirm, the `How to recover:` lines its commit will
    662-    carry, and, read from its worktree `root` with `cfg`, the agents' nits to file as `[nit]`
    663-    entries (`nit_findings()`'s `file`, with the line the question shows of each); the reviewers

### Call 69

Command:
    grep -n "land_parts(" plugins/factory/scripts/*.py tests/*.py | head; grep -n "def _close_guards" -A40 plugins/factory/scripts/landing.py | grep -n "review\|land_verdict\|pass" | head
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/scripts/landing.py:648:def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:
    plugins/factory/scripts/landing.py:877:    one `Review:` line (569 R12), then each part `land_parts()` gives it, only those it
    plugins/factory/scripts/landing.py:1116:    approver: <reason>)`, each of the last two only when `land_parts()` has it."""
    plugins/factory/scripts/landing.py:1638:    checks only when they haven't passed on the build as it stands (`land_parts()`, 308 D3) or
    plugins/factory/scripts/landing.py:1693:    parts = land_parts(folder, pre, worktree, cfg)
    plugins/factory/scripts/landing.py:2117:        "intent": intent_parts(folder), **land_parts(folder, pre or {}, worktree, cfg),
    plugins/factory/scripts/landing.py:2141:    with its signals, what it is (`intent_parts()`), what the yes approves for it (`land_parts()`),
    plugins/factory/scripts/landing.py:2779:    (`land_parts()`'s `nits`) as a `[nit]` with its
    plugins/factory/scripts/landing.py:2781:    `file as …` (`land_parts()`'s `filed`, 465 R7) as an `[idea]` or a `[bug]`, opening with
    plugins/factory/scripts/landing.py:2789:    parts = land_parts(folder, pre, root, cfg)
    3:3572-    recorded, the landing made the person's, the rule for a resolution no review passed, carry's
    8:3577-    # A batch that passed itself closes a change resolved while landing only once its review
    9:3578-    # passed: the script's rule, never only the skill's. Read before the amend moves `HEAD`. Only
    15:3584-    # Autopilot's landings are held to the same rule as a batch that passed itself (216): no one
    23:3592-            why = f"landed by={by_}, and {LANDING_RESOLVED}: no landing review has passed it"
    25:3594-                "the landing passed itself, but it resolved a conflict that no landing "
    26:3595-                "review has passed: read the resolution (runs/land-resolved names the files), "
    30:3599-    # The base branch moved since the change was gated and reviewed: close would only refuse (it
    34:3603-    # The landing's review rounds join carry's record before it is amended in, every rerun
    35:3604-    # included; with none reviewed, carry's file stands as it is.

### Call 70

Command:
    grep -n '"## Attempt 1' tests/*.py | head -3; grep -n "^needs_uv\|needs_uv =" tests/test_land.py tests/factory_helpers.py tests/conftest.py | head; grep -n "^PATCH_DONE\b\|^PATCH_DONE =" plugins/factory/scripts/factory.py
Exit: 0
Output:
    tests/test_hand_gate.py:711:    assert _masked(_record(repo))[2:4] == ["## Attempt 1", ""], "the record's shape is the same"
    tests/test_hand_gate.py:1020:    attempts = "## Attempt 1\n\nVerdict: FAIL\n\n## Attempt 2\n\nVerdict: PASS\n"
    tests/test_land.py:3178:        f"## Attempt 1\n\nVerdict: PASS\nBuild: {first}\n\n- It runs: exit 0, passed\n    three\n"
    tests/test_land.py:54:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    tests/factory_helpers.py:386:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    9243:PATCH_DONE, PATCH_STOP = "DONE", "STOP"

### Call 71

Command:
    tail -5 tests/test_land.py; grep -n "^import\|^from" tests/test_land.py | head -20
Exit: 0
Stages: 0 0
Output:
        )
        assert "issue" not in kinds, signals
    9:from __future__ import annotations
    11:import ast
    12:import contextlib
    13:import importlib.util
    14:import io
    15:import json
    16:import os
    17:import re
    18:import shutil
    19:import subprocess
    20:import sys
    21:from pathlib import Path
    23:import in_process
    24:import intents
    25:import pytest
    26:from factory_helpers import _recorded, git_calls, said_calls
    27:from in_process import REAL_PROCESS_TESTS, InProcessRefused
    28:from train_driver import drive_train

### Call 72

Command:
    cat >> tests/test_land.py <<'EOF'


    # ---------------------------------------------------------------- 651: the landing's behaviour review

    CLEAN_CHECK = '[commands]\ncheck = "test ! -f broken.txt"\n'
    TRIMMED = (
        "a full-depth behaviour review passed round 1, the rebase was clean and the gate green on its "
        "first run"
    )


    def _vouched(tree: Path, folder: Path, rel: str, text: str) -> None:
        """`rel` in the change folder holding `text`, vouched as the script writes its records."""
        path = folder / rel
        factory._vouch(tree, folder, path, text)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")


    @needs_uv
    def test_a_clean_full_depth_landing_runs_no_behaviour_review(tmp_path, capsys) -> None:
        """651 R1, R3: a full-depth run whose last round's behaviour review passed, landed with a clean
        rebase, no patch round and a gate green on its first run, wants no reviewer: `land-verdicts`
        goes from `gate` to `pass`, naming the behaviour review it left out and why, and with
        `--record` the landing's step record carries it."""
        _, tree = _landing(tmp_path, capsys, CLEAN_CHECK)
        folder = _folder(tree)
        _, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert (out["next"], out["missing"], out["left_out"]) == ("gate", ["behaviour"], []), out
        _, gated = _run(capsys, factory.cmd_gate, tree, "001", True)
        assert gated["verdict"] == "PASS", gated
        _, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001", True)
        assert (out["next"], out["missing"]) == ("pass", []), out
        assert out["left_out"] == [{"role": "behaviour", "why": TRIMMED}], out
        assert not (folder / "reviews" / "land-1" / "behaviour.md").exists()
        step = factory.run_records.read_land_step(
            (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
        )
        assert step["left_out"] == [{"role": "behaviour", "why": TRIMMED}], step
        factory._record_land(tree, folder, "close")
        step = factory.run_records.read_land_step(
            (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
        )
        assert step["left_out"] == [{"role": "behaviour", "why": TRIMMED}], "kept while the round is"


    def _break(case: str, root: Path, tree: Path, folder: Path) -> None:
        """Break one of 651 R1's conditions in a landing stacked and not yet gated."""
        rnd = folder / "reviews" / "round-1"
        base = "a" * 40
        if case == "resolved":
            _vouched(tree, folder, "runs/land-resolved", "land-1\nREADME.md\n")
            (folder / "runs" / "land-resolved").write_text("land-1\nREADME.md\n", encoding="utf-8")
        elif case == "light":
            _config(root, CLEAN_CHECK + '\n[review]\nsensitive = ["src/secret/"]\n')
            for role in ("security", "test"):
                (rnd / f"{role}.md").unlink()
        elif case == "changes":
            (rnd / "behaviour.md").write_text(
                _verdict("behaviour", "CHANGES", ("README.md:1: say more",)), encoding="utf-8"
            )
            _recorded(rnd / "behaviour.md")
        elif case == "no-reply":
            (rnd / "behaviour.md").unlink()
        elif case == "unrun":
            factory._note_unrun(tree, folder, rnd / "behaviour.md", "the machine had no room")
        elif case in ("patched-by-person", "patched-by-train"):
            opened = "OPENED-BY: train 2026-12-26T01:00:00Z\nCAUSE: gate\n" * (case[11:] == "train")
            _vouched(tree, folder, "build/patch-1.ask.md", f"{opened}ANSWER: D1\nBASE-TREE: {base}\n")
            _vouched(tree, folder, "build/patch-1.done.md", f"{factory.PATCH_DONE}\nREVIEWED: no\n")
        elif case == "red-earlier-round":
            red = "## Attempt 1\n\nVerdict: FAIL\nBuild: 0123456789abcdef\nExit: 1\n"
            _vouched(tree, folder, "build/land-1.gate.md", red)
            (folder / "reviews" / "land-2").mkdir(parents=True)
        elif case == "red-train-entry":
            state = factory.read_train(root)
            state["gates"].append({
                "change": folder.name, "commit": base, "attempt": 1, "verdict": "FAIL", "exit": "1",
                "prefix": 1, "file": f"{folder.name}/build/land-1.gate.md", "scope": "full",
                "command": "test ! -f broken.txt", "reused": None, "bisects": None,
            })  # fmt: skip
            factory.train.write_train(root, state)


    @needs_uv
    @pytest.mark.parametrize(
        "case",
        ["resolved", "light", "changes", "no-reply", "unrun", "patched-by-person", "patched-by-train",
         "no-gate", "red-earlier-round", "red-train-entry"],
    )  # fmt: skip
    def test_the_landing_behaviour_review_still_runs_when(tmp_path, capsys, case) -> None:
        """651 R2: each case breaks one of R1's conditions, and the behaviour review still runs, every
        reviewer of the panel after a resolved conflict; nothing is left out."""
        root, tree = _landing(tmp_path, capsys, None if case == "no-gate" else CLEAN_CHECK)
        folder = _folder(tree)
        _break(case, root, tree, folder)
        if case != "no-gate":
            _, gated = _run(capsys, factory.cmd_gate, tree, "001", True)
            assert gated["verdict"] == "PASS", gated
        _, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "review" and "behaviour" in out["missing"], out
        assert out["left_out"] == [], out
        if case == "resolved":
            assert set(out["missing"]) == set(REVIEWED), out


    @needs_uv
    def test_the_landing_question_says_when_behaviour_reviews_at_landing(tmp_path, capsys) -> None:
        """651 R4: `land-check`'s block for a change meeting R1's depth, round and patch conditions
        says when the landing's behaviour review runs, naming the round; one that doesn't gets no such
        line; and the line is never a risk signal."""
        root = _gated(tmp_path)
        trimmed = _ready(root, "trimmed", "trimmed's one")
        kept = _ready(root, "kept", "kept's one")
        (_folder(kept) / "reviews" / "round-1" / "behaviour.md").unlink()
        code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert code == 0, out
        blocks = factory.landing.land_blocks(out["batch"])
        line = (
            "  Review: behaviour at landing only after a resolved conflict or a red gate (a full-depth "
            "behaviour review passed round 1)"
        )
        assert line in blocks[0].splitlines(), blocks[0]
        assert "Review: behaviour at landing" not in blocks[1], blocks[1]
        by = {c["change"]: c for c in out["batch"]}
        assert by[trimmed.name]["signals"] == by[kept.name]["signals"], out["batch"]
        assert by[trimmed.name]["trim"] == 1 and by[kept.name]["trim"] is None
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 73

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    t = p.read_text()
    old = '''        _vouched(tree, folder, "runs/land-resolved", "land-1\\nREADME.md\\n")
            (folder / "runs" / "land-resolved").write_text("land-1\\nREADME.md\\n", encoding="utf-8")'''
    new = '''        (folder / "runs").mkdir(exist_ok=True)
            (folder / "runs" / "land-resolved").write_text("land-1\\nREADME.md\\n", encoding="utf-8")'''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new))
    EOF
    timeout 800 uv run --group dev pytest -q tests/test_land.py -k "clean_full_depth_landing or still_runs_when or says_when_behaviour" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'left_out'
    E       KeyError: 'left_out'
                "behaviour review passed round 1)"
    E       AssertionError: 001-trimmed — trimmed
    E           Impact: minor (its approver's)
    E       assert '  Review: behaviour at landing only after a resolved conflict or a red gate (a full-depth behaviour review passed round 1)' in ['001-trimmed — trimmed', "  Impact: minor (its approver's)"]
    E        +  where ['001-trimmed — trimmed', "  Impact: minor (its approver's)"] = <built-in method splitlines of str object at 0x10b163680>()
    E        +    where <built-in method splitlines of str object at 0x10b163680> = "001-trimmed — trimmed\n  Impact: minor (its approver's)".splitlines
    FAILED tests/test_land.py::test_a_clean_full_depth_landing_runs_no_behaviour_review
    FAILED tests/test_land.py::test_the_landing_behaviour_review_still_runs_when[resolved]
    FAILED tests/test_land.py::test_the_landing_behaviour_review_still_runs_when[light]
    FAILED tests/test_land.py::test_the_landing_behaviour_review_still_runs_when[changes]
    FAILED tests/test_land.py::test_the_landing_behaviour_review_still_runs_when[no-reply]
    FAILED tests/test_land.py::test_the_landing_behaviour_review_still_runs_when[unrun]
    FAILED tests/test_land.py::test_the_landing_behaviour_review_still_runs_when[patched-by-person]
    FAILED tests/test_land.py::test_the_landing_behaviour_review_still_runs_when[patched-by-train]
    FAILED tests/test_land.py::test_the_landing_behaviour_review_still_runs_when[no-gate]
    FAILED tests/test_land.py::test_the_landing_behaviour_review_still_runs_when[red-earlier-round]
    FAILED tests/test_land.py::test_the_landing_behaviour_review_still_runs_when[red-train-entry]
    FAILED tests/test_land.py::test_the_landing_question_says_when_behaviour_reviews_at_landing

### Call 74

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)

    rep('''def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:''',
    '''# Why a landing leaves its behaviour review out (651 R3), naming the round whose review passed.
    TRIMMED_WHY = (
        "a full-depth behaviour review passed round {n}, the rebase was clean and the gate green on "
        "its first run"
    )
    # The landing question's line for a change that meets 651 R1 but for its gate (R4).
    TRIMMED_SAID = (
        "Review: behaviour at landing only after a resolved conflict or a red gate (a full-depth "
        "behaviour review passed round {n})"
    )


    def trim_round(root: Path, folder: Path, run: dict, rounds: list[dict]) -> int | None:
        """The round whose behaviour review lets the landing leave its own out (651 R1), as far as the
        build's records say before any rebase: the run reviewed at the full depth, the newest round of
        the run (from its restart or upgrade, `_rounds_at_depth()`'s `run`) holds a behaviour reply
        whose verdict reads `PASS` and that `runs/unrun` doesn't list, and no patch round of the
        change is done, a person's or a train's. None when any of them fails, or can't be read."""
        if run["depth"] != "full":
            return None
        first = max((run.get(k) or {}).get("round") or 1 for k in ("restart", "upgrade"))
        newest = max([factory.build_round(folder), *(r["round"] for r in rounds)])
        if newest < first:
            return None
        found = next((r for r in rounds if r["round"] == newest), None)
        reply = ((found or {}).get("reviews") or {}).get("behaviour")
        if not reply or reply.get("verdict") != "PASS":
            return None
        if f"reviews/round-{newest}/behaviour.md" in (run.get("unrun") or {}):
            return None
        if factory.done_patches(root, folder):
            return None
        return newest


    def red_at_landing(root: Path, folder: Path) -> bool:
        """Whether any gate attempt on change `folder` at landing read other than `PASS` (651 R1), a
        bisect's left out: in any landing round's `build/land-<n>.gate.md`, or among the live train's
        gate entries for the change."""
        for path in (folder / "build").glob("land-*.gate.md"):
            if not path.name[5:-8].isdigit():
                continue
            record = factory.read_gate_file(path) or {"attempts": []}
            if any(a["scope"] != "bisect" and a["verdict"] != "PASS" for a in record["attempts"]):
                return True
        named = factory.train.train_names(root, folder)
        gates = named[0]["gates"] if named else []
        return any(
            g["change"] == folder.name and g.get("scope") != "bisect" and g["verdict"] != "PASS"
            for g in gates
        )


    def landing_reviewers(
        root: Path, folder: Path, run: dict, rounds: list[dict], resolved: bool, gate: dict | None
    ) -> tuple[list[str], list[dict]]:
        """The reviewers landing round wants and those it leaves out, each `{"role", "why"}`: every
        reviewer of the panel before skips after a resolved conflict (`unskipped()`); none when 651
        R1 holds (`trim_round()`, the base branch's gate a current `PASS`, no red at landing,
        `red_at_landing()`); else the behaviour review. Before the gate has run it isn't a `PASS`, so
        behaviour is wanted until the reading after it."""
        if resolved:
            return unskipped(run), []
        n = trim_round(root, folder, run, rounds)
        if n is None or not gate or gate["current"] != "PASS" or red_at_landing(root, folder):
            return ["behaviour"], []
        return [], [{"role": "behaviour", "why": TRIMMED_WHY.format(n=n)}]


    def record_left_out(root: Path, folder: Path, left_out: list[dict]) -> None:
        """The reviewers a passed landing round left out (651 R3), on its step record as the landing's
        `review` step, for the board: once, a record already naming them, or a stop, left as it is."""
        try:
            text = (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
        except OSError:
            text = ""
        old = factory.run_records.read_land_step(text)
        if old and (old["left_out"] == left_out or old["step"] in ("stop", "eject")):
            return
        factory._record_land(root, folder, "review", left_out=left_out)


    def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:''')

    rep('''    resolved = (folder / "runs" / "land-resolved").is_file()
        rounds, _, run = factory._rounds_at_depth(root, folder, cfg)
        # The panel before the builder's skips (569 R9): its reasons never covered the resolver's code.
        wanted = unskipped(run) if resolved else ["behaviour"]
        problems = []''', '''    resolved = (folder / "runs" / "land-resolved").is_file()
        rounds, _, run = factory._rounds_at_depth(root, folder, cfg)
        # The rebased change is gated by the script before any reviewer reads it, as each build was.
        gate = _land_gate_state(root, folder, n, settled)
        # The panel before the builder's skips (569 R9): its reasons never covered the resolver's code.
        # A clean landing of a change a full-depth behaviour review passed wants none (651 R1).
        wanted, left_out = landing_reviewers(root, folder, run, rounds, resolved, gate)
        problems = []''')
    rep('''    # The rebased change is gated by the script before any reviewer reads it, as each build was.
        # Red is a stop, never a fix: the landing has no builder round, so the person ships it.
        gate = _land_gate_state(root, folder, n, settled)
        if gate and gate["current"] == "FAIL":''', '''    # Red is a stop, never a fix: the landing has no builder round, so the person ships it.
        if gate and gate["current"] == "FAIL":''')
    rep('''           "resolved": resolved, "gate": gate, "accept": accept, "timed_out": timed_out,
               "problems": problems, "mend": [], "reask": [], "kept": []}  # fmt: skip''',
    '''           "resolved": resolved, "gate": gate, "accept": accept, "timed_out": timed_out,
               "problems": problems, "mend": [], "reask": [], "kept": [],
               "left_out": left_out}  # fmt: skip''')
    rep('''    out = land_verdict(root, folder, cfg, n)
        if record and out["next"] == "stop":
            factory._record_land(root, folder, "stop", out["problems"])''', '''    out = land_verdict(root, folder, cfg, n)
        if record and out["next"] == "stop":
            factory._record_land(root, folder, "stop", out["problems"])
        if record and out["next"] == "pass" and out["left_out"]:
            record_left_out(root, folder, out["left_out"])''')
    rep('''    `runs/land-step.md` with its problems, for the board. git's answers are kept for this call''',
        '''    `runs/land-step.md` with its problems, for the board, and a pass that left a reviewer out
        (`left_out`, 651 R3) its `review` step naming it. git's answers are kept for this call''')
    rep('''    `review` for the `missing` reviewers (behaviour alone after a clean rebase, every reviewer at
        the run's depth after a resolved conflict or a fix the person asked for, `fixed`), `arbitrate`''',
        '''    `review` for the `missing` reviewers (behaviour alone after a clean rebase, every reviewer at
        the run's depth after a resolved conflict or a fix the person asked for, `fixed`; none, each
        named in `left_out` with why, where a full-depth behaviour review already passed the code and
        the gate was green on its first run, `landing_reviewers()`, 651), `arbitrate`''')

    # land_parts trim
    rep('''    warned = warnings_by_check(checks, (pre.get("checks") or {}).get("warnings") or [])
        return {''', '''    warned = warnings_by_check(checks, (pre.get("checks") or {}).get("warnings") or [])
        # Whether the landing would leave its behaviour review out, but for the gate (651 R4).
        try:
            rounds, _, run = factory._rounds_at_depth(where, folder, cfg or factory.load_config(where)[0])
            trim = trim_round(where, folder, run, rounds)
        except (OSError, ValueError, KeyError):
            trim = None
        return {''')
    rep('''        "skipped": skipped_reviewers(folder),
            "escalations"''', '''        "skipped": skipped_reviewers(folder),
            "trim": trim,
            "escalations"''')
    rep('''    its builder's panel skipped, each with its reason (`skipped_reviewers()`, 569 R12): shown,
        never a risk signal; and for an ESCALATE''', '''    its builder's panel skipped, each with its reason (`skipped_reviewers()`, 569 R12), and the
        round whose full-depth behaviour review lets the landing leave its own out after a clean
        rebase and a green gate (`trim`, `trim_round()`, 651 R4, else None): shown, never a risk
        signal; and for an ESCALATE''')
    rep('''        if skipped := c.get("skipped"):
                said = ", ".join(f"{s['role']} ({s['why']})" for s in skipped)
                lines.append(f"  Review: the builder skipped {said}")''', '''        if skipped := c.get("skipped"):
                said = ", ".join(f"{s['role']} ({s['why']})" for s in skipped)
                lines.append(f"  Review: the builder skipped {said}")
            if c.get("trim"):
                lines.append(f"  {TRIMMED_SAID.format(n=c['trim'])}")''')
    rep('''    proposed) right under it (275 R1), the reviewers its builder skipped with their reasons on
        one `Review:` line (569 R12), then each part''', '''    proposed) right under it (275 R1), the reviewers its builder skipped with their reasons on
        one `Review:` line (569 R12), when its landing behaviour review runs on a `Review:` line of
        its own (`TRIMMED_SAID`, 651 R4), then each part''')
    p.write_text(t)
    EOF
    grep -n "def _rounds_at_depth\|except" plugins/factory/scripts/landing.py | head -3
Exit: 0
Stages: 0 0
Output:
    256:    except (OSError, ValueError):
    643:    except OSError:
    722:    except (OSError, ValueError, KeyError):

### Call 75

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    t = p.read_text()
    old = '''    try:
            rounds, _, run = factory._rounds_at_depth(where, folder, cfg or factory.load_config(where)[0])
            trim = trim_round(where, folder, run, rounds)
        except (OSError, ValueError, KeyError):
            trim = None
    '''
    new = '''    rounds, _, run = factory._rounds_at_depth(where, folder, cfg or factory.load_config(where)[0])
        trim = trim_round(where, folder, run, rounds)
    '''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new))

    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''    if after:
            lines.append(f"AFTER: {after}")
        lines += [f"- PROBLEM: {' '.join(p.split())}" for p in problems]
        return "\\n".join(line.rstrip() for line in lines) + "\\n"''', '''    if after:
            lines.append(f"AFTER: {after}")
        lines += [f"LEFT-OUT: {s['role']}: {' '.join(s['why'].split())}" for s in out.get("left_out") or []]
        lines += [f"- PROBLEM: {' '.join(p.split())}" for p in problems]
        return "\\n".join(line.rstrip() for line in lines) + "\\n"''')
    rep('''    """`runs/land-step.md`'s text: the step, the landing round, the moves followed and their
        bound, since when, the change's place in a train (`TRAIN: k of n`, when `out` has `train`),
        and on a stop the step it stopped after and why, each problem one line."""''',
    '''    """`runs/land-step.md`'s text: the step, the landing round, the moves followed and their
        bound, since when, the change's place in a train (`TRAIN: k of n`, when `out` has `train`),
        each reviewer the round left out (`LEFT-OUT: <role>: <why>`, 651 R3), and on a stop the step
        it stopped after and why, each problem one line."""''')
    rep('''    waits: str | None = None,
        after: str | None = None,
    ) -> None:
        """Write `runs/land-step.md` for landing step `step`, keeping `SINCE:` while the step and
        round hold (the reviewers started together share one start); a `stop` or an `eject` records''',
    '''    waits: str | None = None,
        after: str | None = None,
        left_out: list[dict] | None = None,
    ) -> None:
        """Write `runs/land-step.md` for landing step `step`, keeping `SINCE:` while the step and
        round hold (the reviewers started together share one start), and the reviewers the round left
        out (`left_out`, 651 R3) while the round holds, unless given anew; a `stop` or an `eject` records''')
    rep('''    if waits:
            out["waits"] = waits
        same = old and old["step"] == step and old["round"] == out["round"]''', '''    if waits:
            out["waits"] = waits
        if left_out is None and old and old["round"] == out["round"]:
            left_out = old["left_out"]
        out["left_out"] = left_out or []
        same = old and old["step"] == step and old["round"] == out["round"]''')
    p.write_text(t)

    p = Path("scripts/run_records.py")
    t = p.read_text()
    rep('''SKIPPED_RE = re.compile(r"^SKIPPED: ([a-z]+): (.+?)\\s*$")''', '''SKIPPED_RE = re.compile(r"^SKIPPED: ([a-z]+): (.+?)\\s*$")
    # A reviewer a round left out by the script's own reading (651): a landing's behaviour review
    # after a clean rebase, in `runs/land-step.md`, or a UI reviewer whose screenshots matched the
    # base's, in `runs/step.md`, each with why.
    LEFT_OUT_RE = re.compile(r"^LEFT-OUT: ([a-z]+): (.+?)\\s*$")''')
    rep('''        "train": {"k": int(train.group(1)), "n": int(train.group(2))} if train else None,
            "waits": field(WAITS_RE),
        }  # fmt: skip''', '''        "train": {"k": int(train.group(1)), "n": int(train.group(2))} if train else None,
            "waits": field(WAITS_RE),
            "left_out": [{"role": m.group(1), "why": m.group(2)}
                         for m in map(LEFT_OUT_RE.match, lines) if m],
        }  # fmt: skip''')
    p.write_text(t)
    EOF
    uv run --group dev ruff format plugins/factory/scripts scripts tests >/dev/null; timeout 800 uv run --group dev pytest -q tests/test_land.py -k "clean_full_depth_landing or still_runs_when or says_when_behaviour" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
                "behaviour review passed round 1)"
    E       AssertionError: [{'change': '001-trimmed', 'worktree': '<tmp>/pytest-of-<user>/p...st-3146/test_the_landing_question_says0/host/.claude/worktrees/002-kept', 'decision': 'READY',
    E       assert [] == ['no snapshot... last review']
    E
    E         Right contains one more item: 'no snapshot of its last review'
    E         Use -v to get more diff
    FAILED tests/test_land.py::test_the_landing_question_says_when_behaviour_reviews_at_landing
    1 failed, 11 passed, 349 deselected in 55.67s
    [This command modified 5 files you've previously read: plugins/factory/scripts/patch_round.py, plugins/factory/scripts/landing.py, plugins/factory/scripts/factory.py, tests/test_patch_round.py, tests/test_factory_depth.py. Call Read before

### Call 76

Command:
    git diff --stat && python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    t = p.read_text()
    old_start = t.index("def test_the_landing_question_says_when_behaviour_reviews_at_landing")
    t = t[:old_start] + '''def test_the_landing_question_says_when_behaviour_reviews_at_landing(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """651 R4: `land-check`'s block for a change meeting R1's depth, round and patch conditions
        says when the landing's behaviour review runs, naming the round; one that doesn't gets no such
        line; and the line is never a risk signal: the change's signals, and whether the batch may
        land `by=auto`, are the same with it or without it."""
        root = _gated(tmp_path)
        trimmed = _ready(root, "trimmed", "trimmed's one")
        kept = _ready(root, "kept", "kept's one")
        (_folder(kept) / "reviews" / "round-1" / "behaviour.md").unlink()
        code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert code == 0, out
        blocks = factory.landing.land_blocks(out["batch"])
        line = (
            "  Review: behaviour at landing only after a resolved conflict or a red gate (a full-depth "
            "behaviour review passed round 1)"
        )
        assert line in blocks[0].splitlines(), blocks[0]
        assert "Review: behaviour at landing" not in blocks[1], blocks[1]
        by = {c["change"]: c for c in out["batch"]}
        assert by[trimmed.name]["trim"] == 1 and by[kept.name]["trim"] is None, out["batch"]
        monkeypatch.setattr(factory.landing, "trim_round", lambda *a: None)
        code, without = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert [c["signals"] for c in without["batch"]] == [c["signals"] for c in out["batch"]]
        assert without["clear"] == out["clear"], (without["clear"], out["clear"])
        assert "Review: behaviour at landing" not in factory.landing.land_blocks(without["batch"])[0]
    '''
    p.write_text(t)
    EOF
    timeout 800 uv run --group dev pytest -q tests/test_land.py -k "says_when_behaviour" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -10
Exit: 0
Stages: 0 0 0
Output:
     plugins/factory/scripts/factory.py     |  35 +++---
     plugins/factory/scripts/landing.py     | 116 +++++++++++++++++--
     plugins/factory/scripts/patch_round.py | 117 ++++++++++++-------
     scripts/run_records.py                 |   6 +
     tests/test_factory_depth.py            | 103 ++++++++++-------
     tests/test_factory_loop.py             |   3 +-
     tests/test_land.py                     | 127 +++++++++++++++++++++
     tests/test_patch_round.py              | 202 +++++++++++++++++++++++++--------
     tests/test_train.py                    |  21 +++-
     9 files changed, 572 insertions(+), 158 deletions(-)
    1 passed, 360 deselected in 2.20s

### Call 77

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    t = p.read_text()
    old = '''        verdict = factory.landing.land_verdict(tree, folder, cfg, n)
            if verdict["next"] == "pass":
                continue'''
    new = '''        verdict = factory.landing.land_verdict(tree, folder, cfg, n)
            if verdict["next"] == "pass":
                if verdict["left_out"]:
                    # For the board alone (651 R3): the reviewers the round left out, and why.
                    factory.landing.record_left_out(tree, folder, verdict["left_out"])
                continue'''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new))

    p = Path("scripts/board.py")
    t = p.read_text()
    old = '''    steps = []
        for i, name in enumerate(LAND_TRACK):
            state = "done" if i < at else "todo" if i > at else "stopped" if stopped else "current"
            label = LAND_LABEL.get(named or "", name) if i == at else name
            steps.append({"name": name, "state": state, "label": label})'''
    new = '''    steps = []
        for i, name in enumerate(LAND_TRACK):
            state = "done" if i < at else "todo" if i > at else "stopped" if stopped else "current"
            label = LAND_LABEL.get(named or "", name) if i == at else name
            row = {"name": name, "state": state, "label": label}
            # The reviewers the landing round left out by the script's reading (651 R3), named as a
            # builder's skip is, their reasons the step's title.
            if name == "review" and (out := rec.get("left_out")):
                row["label"] = f"{label}, left out {', '.join(s['role'] for s in out)}"
                row["title"] = "; ".join(f"{s['role']}: {s['why']}" for s in out)
            steps.append(row)'''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new))
    EOF
    grep -n "def test.*land.*track\|_land_progress\|def _land_card\|land-step.md" tests/test_board.py | head -20
Exit: 0
Stages: 0 0
Output:
    3293:def test_a_landing_card_shows_its_landing_track(repo, step) -> None:
    3317:def test_a_landing_before_its_commit_is_tracked_in_landing(repo) -> None:
    3648:def test_the_page_labels_a_landing_track_and_says_why_it_stopped() -> None:
    3793:    """141: `run_records.py`'s reading of a stop in `runs/land-step.md`, the one reader,
    4136:        found = board._land_progress(entry, folder, [], history, 1e9)
    4142:        bare = board._land_progress(entry, folder, [], {}, 1e9)
    4150:    """456 R21: a `runs/land-step.md` an old landing left naming `fix`, a step the landing no
    4275:def test_factory_land_steps_match_the_boards_track() -> None:
    4323:    problem = "runs/land-step.md doesn't open with STEP:"
    6971:    found = board._land_progress({"stage": "shipped", "tier": 1}, land, [], history, start + 60)
    6975:    assert board._land_progress({"stage": "shipped", "tier": 1}, land, [], {}, 1e9)["basis"] is None

### Call 78

Command:
    sed -n 3270,3320p tests/test_board.py; grep -n "builder skipped" tests/test_board.py | head
Exit: 0
Stages: 0 0
Output:
            assert progress["elapsed"] > 0 and progress["problems"] == []
        labels = {s["name"]: s["label"] for s in progress["steps"]}
        if step in LABELS:
            assert labels[LABELS[step][0]] == LABELS[step][1]
        # 141: a stopped landing (a train's ejection too) needs the person; else it waits on close.
        assert card["column"] == ("needs-you" if step in STOPS else "landing"), step
        assert progress["plan"] is None


    @pytest.mark.portable
    def test_a_landing_before_its_commit_is_tracked_in_landing(repo) -> None:
        """133, 145 R15: a landing at its first step, before its commit, shows in Landing."""
        _landing_at(repo, "ship", stage="test", rnd=None, moves=0)
        card = _cards(repo)["030-draft-land"]
    977:    """569 R11: a run whose builder skipped reviewers labels its review step `reviews k/n,
    978:    builder skipped <roles>`, the reasons its title; without skips the label is today's."""
    990:    assert step["label"] == "reviews 0/1, builder skipped behaviour, test"
    999:    `builder skipped <role>: <why>`, then what the reviewers said; with no skips, what they said
    1002:              "label": "reviews 2/2, builder skipped behaviour"}  # fmt: skip
    1022:    assert skipped == f"builder skipped behaviour: only README prose changed · {said}", skipped

### Call 79

Command:
    grep -n "def _landing_at" -A30 tests/test_board.py; sed -n 970,1030p tests/test_board.py
Exit: 0
Output:
                "steps": [{"name": "build", "state": "done", "label": "build"}, step],
            }
            got = _run_cards(
                "roundRows(input)",
                {**CARD, "progress": progress, "rounds": [ROUND_ONE], "land_rounds": []},
            )
            [cell] = [n for n in _nodes(got, "span") if "reviews" in _text(n)]
            return cell["attrs"].get("title")  # fmt: skip

        said = "code: CHANGES 2, test: PASS"
        skipped = hover({**review, "title": "behaviour: only README prose changed"})
        assert skipped == f"builder skipped behaviour: only README prose changed · {said}", skipped
        assert hover({**review, "label": "reviews 2/2"}) == said


    @needs_node
    def test_an_early_stop_is_a_state_line_never_a_flag() -> None:
        """2026-11-18-33, 283: the page says an early stop on a neutral state line, never red, since
        the approver weighs it: one reason in full, stuck or untestable, more counted, folding under
        the card."""

### Call 80

Command:
    ls scripts/ | head -40; grep -rn "s.title\|step.title\|\.title)" scripts/board* 2>/dev/null | head
Exit: 0
Stages: 0 0
Output:
    pr_reading.py
    pull_review.py
    register_file.py
    register_github.py
    retro.py
    run_records.py
    sdlc.py
    trackers
    updates.py
    upstream.py
    scripts/board.py:1080:            # step's title.
    scripts/board.py:1227:        # builder's skip is, their reasons the step's title.
    scripts/board.html:359:/* The change's head (457 R13): its number and two neutral pills over its title, then the card's
    scripts/board.html:708:      // The drawer's title is an h3, so the file's # is an h4.
    scripts/board.html:812:// What a run cost (455 R17): `$<usd>`, and as its title the API-equivalent words and the minutes.
    scripts/board.html:862:// A round's reviews, each reviewer's verdict, as the reviews cell's title.
    scripts/board.html:930:    // on the `→ now:` line; the review step's title leads with the builder's skips (569 R11).
    scripts/board.html:934:        s.name === "review" ? [s.title ? `builder skipped ${s.title}` : null, reviewsSaid(r)].filter(Boolean).join(" · ")
    scripts/board.html:1008:// to its first words, its whole text the span's title: nothing of it is lost, only folded away.
    scripts/board.html:1107:// number with two neutral lowercase pills, its mode and its column; its title, its number left to

### Call 81

Command:
    sed -n 900,1000p scripts/board.html
Exit: 0
Output:
      // state line, never red. One reason is said in full; more are counted, and fold under the card.
      const reasons = earlyReasons(p);
      if (reasons.length === 1) parts.push(h("div", { class: "state" }, `stopped early: ${reasons[0]}`));
      if (reasons.length > 1) parts.push(h("div", { class: "state" }, `stopped early, for the approver: ${reasons.length} reasons`));
      return parts;
    }

    // The drawer's rounds table (455 R20): rounds down, `B<n>` then `L<n>`, and across the gate,
    // each reviewer seen and the arbiter, each cell its verdict in words; a reviewer's CHANGES and an
    // arbiter that kept anything in the changes tone too (568).
    function roundsTable(c) {
      const rows = [...(c.rounds || []).map((r) => [`B${r.round}`, r]), ...(c.land_rounds || []).map((r) => [`L${r.round}`, r])];
      if (!rows.length) return null;
      const roles = [...new Set(rows.flatMap(([, r]) => Object.keys(r.reviews)))];
      const said = (v) => !v ? "–" : v.verdict === "CHANGES" ? `CHANGES ${v.changes}` : v.verdict;
      return h("table", { class: "rounds-table" },
        h("thead", {}, h("tr", {}, h("th", { scope: "col" }, "round"), h("th", { scope: "col" }, "gate"),
          roles.map((role) => h("th", { scope: "col" }, role)), h("th", { scope: "col" }, "arbiter"))),
        h("tbody", {}, rows.map(([label, r]) => h("tr", {}, h("th", { scope: "row" }, label),
          h("td", {}, r.gate || "–"),

### Call 82

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    t = p.read_text()
    anchor = '''@pytest.mark.portable
    def test_a_landing_before_its_commit_is_tracked_in_landing(repo) -> None:'''
    new = '''@pytest.mark.portable
    def test_a_landing_card_names_the_review_it_left_out(repo) -> None:
        """651 R3: a landing round that left its behaviour review out labels the landing's review step
        `review, left out <roles>`, the reasons its title, as a builder's skip is named; without one
        the step reads as before."""
        folder = _landing_at(repo, "close")
        step = next(s for s in _cards(repo)["030-draft-land"]["progress"]["steps"]
                    if s["name"] == "review")  # fmt: skip
        assert step["label"] == "review" and "title" not in step
        why = "a full-depth behaviour review passed round 1, the rebase was clean and the gate green"
        out = {"step": "close", "round": 1, "moves": 1, "limit": 3,
               "left_out": [{"role": "behaviour", "why": why}]}  # fmt: skip
        _write(folder / factory.run_records.LAND_STEP,
               factory.land_step_text(out, "2000-01-01T00:00:00Z"))  # fmt: skip
        step = next(s for s in _cards(repo)["030-draft-land"]["progress"]["steps"]
                    if s["name"] == "review")  # fmt: skip
        assert (step["label"], step["title"]) == ("review, left out behaviour", f"behaviour: {why}")


    ''' + anchor
    assert t.count(anchor) == 1
    p.write_text(t.replace(anchor, new))
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_board.py -k "left_out or landing_card_shows or land_step" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .......................                                                  [100%]
    23 passed, 731 deselected in 8.03s

### Call 83

Command:
    cat /tmp/651-train.log | grep -E "^FAILED|passed|failed" | head -30
Exit: 0
Stages: 0 1 0
Output:
    (Bash completed with no output)

### Call 84

Command:
    grep -n "def shots\|def ui_review\|def cmd_shots\|def ui_ready\|def _ui_\|shots_dir\|SHOTS\b\|def step_text\|def record_panel\|def panel_path" plugins/factory/scripts/factory.py | head -30; grep -n "def _current_shots" -A30 scripts/sdlc.py
Exit: 0
Output:
    5045-    touched = [p for p in risk_paths(changed, ui["paths"]) if (checkout / p).is_file()]
    5046-
    5047-    def stamp(path: Path) -> float:
    5048-        try:
    5049-            return path.stat().st_mtime
    5050-        except OSError:
    5051-            return 0.0
    5052-
    5053-    why = None
    5054-    for record in sorted(records, key=stamp, reverse=True):
    5055-        try:
    5056-            data = json.loads(record.read_text(encoding="utf-8"))
    5057-        except (OSError, UnicodeDecodeError, ValueError):
    5058-            data = {"problem": "its shots.json can't be read"}
    5059-        problem = data.get("problem", "no record") if isinstance(data, dict) else "no record"
    5060-        missing = [n for n in names if not (record.parent / n).is_file()]
    5061-        newer = [p for p in touched if stamp(checkout / p) >= stamp(record)]
    5062-        if problem is not None:
    5063-            wrong = f"screenshots that didn't finish: {problem}"
    5064-        elif missing:

### Call 85

Command:
    sed -n 5064,5080p scripts/sdlc.py; sed -n 15880,16010p plugins/factory/scripts/factory.py; sed -n 3202,3220p plugins/factory/scripts/factory.py
Exit: 0
Output:
    @command(
        "report-dir",
    def ui_review(cfg: dict, rounds: list[dict], changed: list[str]) -> bool:
        """Whether the UI reviewers join: `[ui]` is complete and the diff touches one of its `paths`,
        or an earlier round already ran them, so a run that looked at the page keeps looking."""
        ui = cfg.get("ui", {})
        if not ui_complete(ui):
            return False
        ran = any(set(r["reviews"]) & set(UI_REVIEWERS) for r in rounds)
        return ran or bool(risk_paths(changed, ui["paths"]))


    # Why a skip a builder's first report names is refused (569 R4), fixed: the floor's, the joining
    # reviewers', any other reviewer the light panel doesn't hold, and every skip of a run whose own
    # light panel, read from the change's config, lacks a reviewer of the base branch's floor.
    REFUSED_FLOOR = "in [light] reviewers"
    REFUSED_JOINS = "joins by its own rule"
    REFUSED_ABSENT = "not in the light panel"
    REFUSED_UNFLOORED = "the run's light panel lacks the base branch's floor"

### Call 86

Command:
    grep -n "shots(" plugins/factory/scripts/factory.py | head -20; grep -n "def named_paths" -A25 plugins/factory/scripts/holding.py
Exit: 0
Output:
    345-    paths = [p for p in tracked if not p.startswith(work)]
    346-    have = set(paths)
    347-    by_name: dict[str, list[str]] = {}
    348-    for p in paths:
    349-        by_name.setdefault(p.rsplit("/", 1)[-1], []).append(p)
    350-    files: set[str] = set()
    351-    dirs: set[str] = set()
    352-    for text in texts:
    353-        tokens = factory.NAMED_SPAN_RE.findall(text) + [
    354-            t for t in factory.NAMED_TOKEN_RE.findall(text)
    355-            if "/" in t or factory.NAMED_EXT_RE.search(t.rstrip("."))
    356-        ]  # fmt: skip
    357-        for raw in tokens:
    358-            t = raw.strip().rstrip(".,;:)").lstrip("(").removeprefix("./")
    359-            slash, t = "/" in t, t.rstrip("/")
    360-            if not t or (t + "/").startswith(work):
    361-                continue
    362-            if not slash:
    363-                # A bare name: only the one tracked path with that basename.
    364-                if len(by_name.get(t, [])) == 1:

### Call 87

Command:
    sed -n 364,380p plugins/factory/scripts/holding.py; grep -n "def touches_sensitive" -A30 plugins/factory/scripts/holding.py | head -40; sed -n 12150,12260p plugins/factory/scripts/factory.py
Exit: 0
Output:
            # Once nothing is left to refuse it, the landing's step this session takes.
            if task in LAND_TASK_STEP:
                _record_land(root, folder, LAND_TASK_STEP[task])
            elif task in ("mend", REASK):
                step_before = _record_mend(folder, mend_round(state, role), role)
            argv = ["claude", "-p", prompt, "--agent", f"sdlc-factory:{agent_name(role)}"]
            argv += ["--model", model, *effort_args(effort), "--permission-mode", cfg["mode"]]
            argv += ["--output-format", "stream-json", "--verbose", how, session]
            # What the run is for, fixed now, from the task, its round and the rows before it (174).
            where = {"land": land_round(folder)} if task in LAND_TASKS else {"round": rnd}
            if patching is not None:
                where = {"round": None, "patch": patching}
            first = state.get("first") or 1
            rnd, land = where.get("round"), where.get("land")
            purpose = purpose_of(task, role, rnd, first, land, cost_rows(folder))
            tagged = {"purpose": purpose, "task": task, **where}
            # What the person and the script alone write, as the session finds it, for an agent that
            # can edit: read again the moment it ends, before the script writes anything (276).
            watched = watched_texts(folder) if role in EDITS_ROLES else None
            # The person's writes so far, so words told during the session and removed by it are seen.

### Call 88

Command:
    grep -n "shooting =" -B3 -A3 plugins/factory/scripts/factory.py; grep -n "^def cmd_agent" plugins/factory/scripts/factory.py; grep -n '"ui"\] = \|cfg\["ui"\]\|out\["ui"\]' plugins/factory/scripts/factory.py | head -20
Exit: 0
Stages: 0 0
Output:
    12089-        prompt += "\n\n" + autopilot_part(task, policy_doc(root))
    12090-    # The file the approver judges, hashed before it reads it: the record's first line.
    12091-    judged = landing.checks_sha(folder)[:16] if task == "land-checks" else None
    12092:    shooting = role in UI_REVIEWERS and task in ("review", "land-review", REASK, "land-reask")
    12093-    if shooting and not ui_complete(cfg["ui"]):
    12094-        return emit({"refusals": ["the base branch's [ui] needs serve, shoot and paths"]}, 1)
    12095-    # The docs reviewer reads the base branch's list, and the lines the diff left stale.
    11981:def cmd_agent(
    1041:    cfg["ui"], ui_warnings = _ui(root)
    1116:    if "ui" in data and _ui_table(data.get("ui"))[0] != cfg["ui"]:
    2252:        "models_at": models_at, "max_runs": max_runs(cfg), "mode": cfg["mode"], "ui": cfg["ui"],
    3362:    run["ui"] = ui_review(cfg, rounds, run["changed"])
    12093:    if shooting and not ui_complete(cfg["ui"]):
    12198:                    paths, record = shots(root, folder, label, cfg["ui"], role)

### Call 89

Command:
    sed -n 1035,1045p plugins/factory/scripts/factory.py; sed -n 11981,12090p plugins/factory/scripts/factory.py
Exit: 0
Output:
        # A build whose last session failed and filed no report resumes it, once a round (643).
        again = task == "build" and report_again(root, folder, state)
        # A mend's causes are the stop it answers, read before its session changes the reply (290).
        mending = task in ("mend", "land-mend", REASK, "land-reask", "patch-mend")
        # The patch round a patch task works on (456).
        patching = (patch_state(root, folder) or {}).get("round") if task in PATCH_TASKS else None
        if mending:
            causes = mend_causes(role, mend_problems(root, folder, cfg, state, task, target))
        # A mend or reask of a reply whose session couldn't run its commands holds its session whole,
        # so it waits for room and none of its commands can be refused for it (419 R11).
        starved = (
            mending
            and role in run_records.REVIEWERS
            and target.relative_to(folder).as_posix() in unrun_replies(root, folder)[0]
        )
        # Under autopilot alone, the spec-writer, builder and approver are asked to name a contract
        # they'd break or relax (R20), which holds the change.
        if task in CONTRACT_TASKS and autopilot_running(root):
            prompt += "\n\n" + autopilot_part(task, policy_doc(root))
        # The file the approver judges, hashed before it reads it: the record's first line.

### Call 90

Command:
    grep -n "named_paths(" -B8 -A14 plugins/factory/scripts/holding.py | sed -n 1,80p | grep -v "^--$" | head -70
Exit: 0
Stages: 0 0 0 0
Output:
    397-        )
    398-    return found
    610-            found.setdefault(name, []).append("depends_on")
    611-        elif state == "dropped":
    612-            warnings.append(f"depends_on: {ident} names {name}, a dropped change: nothing waits")
    613-        elif state == "self":
    614-            warnings.append(f"depends_on: {ident} names this change itself")
    615-        elif state == "unknown":
    616-            warnings.append(f"depends_on: {ident} names no open or closed change")
    617-    tracked = _tracked(root, base)
    618:    files, dirs = named_paths(tracked, texts)
    619-    if files or dirs:
    620-        symbols = named_symbols(texts, tracked)
    621-        sensitive = factory._sensitive(root, base)
    622-        closed = factory.closes(root, base)[0]
    623-        for name, t in _change_trees(root).items():
    624-            if name == me or name in closed or t["stage"] == "dropped":
    625-                continue
    626-            if me and any(factory.names_change(me, d) for d in t["depends_on"]):
    627-                continue

### Call 91

Command:
    grep -n "def touches_sensitive" -A30 plugins/factory/scripts/*.py | head -40; grep -n "def _tracked" -A10 plugins/factory/scripts/holding.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py-1464-    were taken."""
    plugins/factory/scripts/factory.py-1465-    taken = False
    plugins/factory/scripts/factory.py-1466-    reviewers = data.get("reviewers", into["reviewers"])
    plugins/factory/scripts/factory.py-1467-    if not isinstance(reviewers, list) or not all(isinstance(r, str) for r in reviewers):
    plugins/factory/scripts/factory.py-1468-        warnings.append(f"{prefix}reviewers must be a list of names")
    plugins/factory/scripts/factory.py-1469-    else:
    plugins/factory/scripts/factory.py-1470-        chosen = [r for r in run_records.REVIEWERS if r not in JOINING]
    plugins/factory/scripts/factory.py-1471-        unknown = [r for r in reviewers if r not in chosen]
    plugins/factory/scripts/factory.py-1472-        warnings += [
    571:def _tracked(root: Path, base: str) -> list[str]:
    572-    return factory._git_z(root, "ls-tree", "-r", "-z", "--name-only", base) or []
    573-
    574-
    575-def change_texts(folder: Path) -> list[str]:
    576-    """What a change says it touches: its `intent.md`, and its `spec.md`, or the spec-writer's
    577-    draft while `spec.md` is the scaffold."""
    578-    texts = [(folder / "intent.md").read_text(encoding="utf-8")]
    579-    spec = folder / "spec.md"
    580-    text = spec.read_text(encoding="utf-8") if spec.is_file() else ""
    581-    if (not text or factory._scaffold(text)) and (

### Call 92

Command:
    sed -n 1,40p tests/test_factory_ui.py; grep -n "^def \|^[A-Z_]* = " tests/test_factory_ui.py | head -60
Exit: 0
Stages: 0 0
Output:
    144:def _ui(tmp_path: Path, serve: str | None = None, **more) -> dict:
    157:def test_shots_start_the_declared_server_shoot_each_page_and_stop_it(tmp_path) -> None:
    182:def test_shots_wait_for_the_server_where_the_url_says(tmp_path) -> None:
    192:def test_a_failed_shot_or_a_silent_server_still_stops_the_server(tmp_path, monkeypatch) -> None:
    207:def test_a_ui_review_never_runs_blind(tmp_path, capsys, claude, monkeypatch) -> None:
    232:FIXTURE_SERVE = """\
    243:def _fixture_ui(tmp_path: Path, root: Path, fixture: str = "fixtures/drafts") -> dict:
    250:def test_shots_serve_a_fresh_copy_of_the_fixture(tmp_path) -> None:
    285:def test_a_missing_fixture_refuses_the_ui_review(tmp_path, capsys, claude) -> None:
    306:BUILDING_SERVE = """\
    315:def test_the_ui_and_ux_reviews_of_a_round_run_at_once(
    376:def _held(listening: bool):
    388:def test_shots_take_a_new_port_when_theirs_is_lost(tmp_path, monkeypatch) -> None:
    418:def test_a_port_is_lost_only_when_it_wont_bind_whichever_way_the_server_ended() -> None:
    451:def test_a_server_that_answered_and_closed_first_has_not_lost_its_port() -> None:
    486:PROC_HEAD = "  sl  local_address rem_address   st tx_queue rx_queue tr tm->when retrnsmt\n"
    490:def test_only_time_wait_reads_the_proc_tables(tmp_path) -> None:
    519:def test_a_port_a_wildcard_listener_holds_is_lost() -> None:
    532:def test_a_server_that_fails_on_its_own_is_started_once(tmp_path, monkeypatch) -> None:
    549:def test_a_refused_bind_is_lost_only_when_more_than_a_time_wait_holds_it(monkeypatch) -> None:

### Call 93

Command:
    cat /tmp/651-train.log | grep -E "^FAILED|passed|failed" | head -30
Exit: 0
Stages: 0 1 0
Output:
    (Bash completed with no output)

### Call 94

Command:
    sed -n 110,232p tests/test_factory_ui.py; sed -n 306,376p tests/test_factory_ui.py; grep -n "def claude\b\|def claude(" -A25 tests/conftest.py tests/factory_helpers.py tests/test_factory_ui.py | head -40
Exit: 0
Stages: 0 0
Output:
    # ---------------------------------------------------------------- the shots' ports


    def _held(listening: bool):
    tests/conftest.py:895:def claude(tmp_path: Path, monkeypatch):
    tests/conftest.py-896-    """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
    tests/conftest.py-897-    bin_dir = tmp_path / "claude-bin"
    tests/conftest.py-898-    bin_dir.mkdir()
    tests/conftest.py-899-    (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
    tests/conftest.py-900-    (bin_dir / "claude").chmod(0o755)
    tests/conftest.py-901-    log = tmp_path / "claude.jsonl"
    tests/conftest.py-902-    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    tests/conftest.py-903-    monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
    tests/conftest.py-904-    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
    tests/conftest.py-905-    monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
    tests/conftest.py-906-    monkeypatch.delenv("FAKE_CLAUDE_FIGURES", raising=False)
    tests/conftest.py-907-    monkeypatch.delenv("FAKE_CLAUDE_REPLIES", raising=False)
    tests/conftest.py-908-    return lambda: [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []

### Call 95

Command:
    grep -n "def _changed_paths" -A25 plugins/factory/scripts/factory.py; grep -n "def _reports" -A8 plugins/factory/scripts/factory.py
Exit: 0
Output:
    1776-    joined = "\n".join(paths)
    1777-    if fork is None:
    1778-        why = "no merge base with the base branch"
    1779-    elif any("\n" in p for p in paths):
    1780-        why = "a changed path holds a newline"
    1781-    elif len(joined.encode("utf-8")) > CHANGED_MAX:
    1782-        why = f"the changed paths are longer than {CHANGED_MAX} bytes"
    1783-    else:
    1784-        return fast, "round", None, dict(zip(ROUND_ENV, (joined, fork), strict=True))
    1785-    return check, "full", f"ran [commands] check: {why}", None
    1786-
    13702:def _reports(root: Path) -> Path:
    13703-    """`.sdlc/reports/`, made with the `.gitignore` that keeps everything in it out of git."""
    13704-    reports = root / run_records.REPORTS
    13705-    reports.mkdir(parents=True, exist_ok=True)
    13706-    ignore = reports / ".gitignore"
    13707-    if not ignore.is_file():
    13708-        ignore.write_text("*\n", encoding="utf-8", newline="\n")
    13709-    return reports
    13710-

### Call 96

Command:
    grep -n "def _changed_with_fork" -A30 plugins/factory/scripts/factory.py | head -35
Exit: 0
Stages: 0 0
Output:
    1754-
    1755-def changed_digest(changed: str) -> str:
    1756-    """The sha256 of a round check's exact `SDLC_CHANGED` text (484 R1): what its attempt's
    1757-    `Changed:` line holds, and what a landing's own list must match to run `land_rest` (R4)."""
    1758-    return hashlib.sha256(changed.encode("utf-8")).hexdigest()
    1759-
    1760-
    1761-def _changed_paths(root: Path, base: str) -> list[str]:
    1762-    """The paths `_changed_with_fork()` gives."""
    1763-    return _changed_with_fork(root, base)[1]
    1764-
    1765-
    1766-def _round_command(root: Path, base: str, check: str) -> tuple[str, str, str | None, dict | None]:
    1767-    """What a build round's gate runs (321): the base branch's `[commands] round_check`, told the
    1768-    round's changed paths and fork in `ROUND_ENV`, as `(command, "round", None, env)`; else
    1769-    `check`, as `(check, "full", why, None)`, `why` None when no `round_check` is set, and saying
    1770-    which rule sent it back when a path holds a newline, the list is over `CHANGED_MAX` bytes or
    1771-    there is no merge base."""
    1772-    fast = _base_command(root, base, "round_check")
    1773-    if fast is None:

### Call 97

Command:
    grep -n "missing\|panel" plugins/factory/scripts/run_state.py | head -40
Exit: 0
Stages: 0 0
Output:
    250:    out.update(head_moved=moved, problems=problems, warnings=warnings, round=None, missing=[])
    255:    # The panel the builder laid out (569 R10): empty at the full depth.
    256:    out["panel"] = {k: run["panel"][k] for k in ("skipped", "refused", "why")}
    329:    # Kept apart as they're added, so a stop knows whether a mend alone can move it on: a missing
    346:    # (468 R13): no problem, so the round reads `review` with the role missing.
    473:        out["next"], out["round"], out["missing"] = "review", built, list(expected)
    478:        out["missing"] = [r for r in expected if r not in last["reviews"]]

### Call 98

Command:
    sed -n 236,262p plugins/factory/scripts/run_state.py; sed -n 440,500p plugins/factory/scripts/run_state.py; sed -n 4977,5000p plugins/factory/scripts/factory.py
Exit: 0
Output:
        depth it reviews at (`DEPTH:`, when the reading has one), on a `mend` the role it mends
        (`ROLE:`), each reviewer the builder's panel skipped and why (`SKIPPED:`, 569 R10), and on a
        run stopped early why (`early_lines()`, from the reading's `stuck` and `untestable`)."""
        rnd = "" if out.get("round") is None else str(out["round"])
        lines = [
            f"STEP: {out['next']}", f"ROUND: {rnd}", f"LIMIT: {out.get('limit') or ''}",
            f"REVIEWERS: {', '.join(out.get('reviewers') or [])}", f"SINCE: {since}",
        ]  # fmt: skip
        if after:
            lines.append(f"AFTER: {after}")
        if out.get("depth") in ("full", "light"):
            lines.append(f"DEPTH: {out['depth']}")
        if out.get("role"):
            lines.append(f"ROLE: {out['role']}")
        lines += [
            f"SKIPPED: {s['role']}: {' '.join(s['why'].split())}"
            for s in (out.get("panel") or {}).get("skipped") or []
        ]
        lines += early_lines(out.get("stuck") or [], out.get("untestable") or [])
        return "\n".join(line.rstrip() for line in lines) + "\n"

### Call 99

Command:
    sed -n 5776,5830p plugins/factory/scripts/factory.py; grep -rn "round-\*\.\|\"round-\*" plugins/factory/scripts/*.py scripts/*.py | grep -v "reviews" | head -20
Exit: 0
Stages: 0 0 0
Output:
    def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
        """`vouched()` for a record's `text` read from anywhere, a commit included: a ledger line
    plugins/factory/scripts/autopilot.py:1023:    for path in sorted((folder / "build").glob("round-*.md")):
    plugins/factory/scripts/factory.py:1941:    for path in (folder / "build").glob("round-*.answered.md"):
    plugins/factory/scripts/factory.py:2000:    for path in (folder / "build").glob("round-*.directed.md"):
    plugins/factory/scripts/factory.py:3398:    names = [p.stem[6:] for p in (folder / "build").glob("round-*.md")]
    plugins/factory/scripts/factory.py:3517:        p for p in (folder / "build").glob(f"round-*{suffix}") if p.name[6 : -len(suffix)].isdigit()
    plugins/factory/scripts/factory.py:3778:    for path in (folder / "build").glob("round-*.upgraded.md"):
    plugins/factory/scripts/factory.py:3998:    sources = [(p, f"builder round {p.stem[6:]}") for p in rounds(folder / "build", "round-*.md")]
    plugins/factory/scripts/factory.py:4726:    for path in sorted((folder / "build").glob("round-*.md")):
    plugins/factory/scripts/factory.py:5723:    "build/round-*.gate.md",
    plugins/factory/scripts/factory.py:5729:    "build/round-*.answered.md",
    plugins/factory/scripts/factory.py:5730:    "build/round-*.directed.md",
    plugins/factory/scripts/factory.py:12889:        for p in (folder / "build").glob("round-*.upgraded.md")
    scripts/run_records.py:964:    names = [p.stem[6:] for p in (folder / "build").glob("round-*.md")]
    scripts/run_records.py:1428:    for path in (folder / "build").glob("round-*.md"):
    scripts/run_records.py:2153:    dirs = [p for p in base.glob("round-*") if p.is_dir() and p.name[6:].isdigit()]
    scripts/run_records.py:2168:        int(p.stem[6:]) for p in (folder / "build").glob("round-*.md") if p.stem[6:].isdigit()

### Call 100

Command:
    sed -n 1020,1030p plugins/factory/scripts/autopilot.py; sed -n 4722,4732p plugins/factory/scripts/factory.py; sed -n 1425,1435p scripts/run_records.py
Exit: 0
Output:
        Each as `{"id", "approved", "named", "round"}`, `named` and `round` None when none names it."""
        named: dict[str, tuple[int, str]] = {}
        for path in sorted((folder / "build").glob("round-*.md")):
            m = re.fullmatch(r"round-(\d+)\.md", path.name)
            if not m or int(m.group(1)) > rnd:
                continue
            r = int(m.group(1))
            for line in run_records.unfenced_lines(path.read_text(encoding="utf-8")):
                # Files sort as text (`round-10` before `round-2`): the higher round wins.
        """The ids a vouched directed or answered record names: `factory.py`'s `directed_ids()` and
        `answered_ids()` together, the answers a builder was sent in the loop."""
        found: set[str] = set()
        for path in (folder / "build").glob("round-*.md"):
            name = path.name
            if name.endswith(".directed.md"):
                text = _vouched_record(folder, f"build/{name}", ledger)
                ids = [DIRECTED_RE.match(x) for x in (text or "").splitlines() if x]
                if ids and None not in ids:
                    found |= {m.group(1) for m in ids}
            elif name.endswith(".answered.md"):

### Call 101

Command:
    sed -n 2316,2380p plugins/factory/scripts/factory.py | grep -n "ui\|UI" ; grep -n "ui and ux\|the ui and ux" plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
    4:    return f", less any of {_listed(skippable)} its builder's first report skips with a reason"
    8:    """The build gate's run clauses, from the gate to `stage: test`, as `build_question()` and
    17:        f", the base branch's gate {check} runs on each build before any reviewer "
    36:    ui = start["ui"]
    37:    if ui.get("serve") and ui.get("shoot") and ui.get("paths"):
    39:            f", and, on a diff touching {', '.join(ui['paths'])}, the ui and ux reviewers, "
    40:            f"which start {ui['serve']}"
    56:def build_preview(
    60:    """The build gate's dialog preview (210), from the same `start` output and base-branch check
    61:    `build_question()` words the question from, so the two never disagree: the gate, each depth's
    2354:            f", and, on a diff touching {', '.join(ui['paths'])}, the ui and ux reviewers, "
    15917:    of its own, so a round's ui and ux reviewers can take theirs at once. With `fixture` set, the

### Call 102

Command:
    sed -n 2348,2362p plugins/factory/scripts/factory.py; sed -n 440,460p tests/test_factory_depth.py; grep -rn "which start " tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    def test_the_build_question_asks_to_write_a_spec_draft(tmp_path, capsys) -> None:
        root = _change(tmp_path, 2, "plan")
        assert _question(root, capsys) == (
            f"Write this spec and run the factory on {NAME}: the builder plans and builds it, with no "
            "gate configured, code, security, test and behaviour review it in up to 3 rounds, " + TAIL
        )


    def test_the_build_question_sends_an_escalated_change_back(tmp_path, capsys) -> None:
        root = _change(tmp_path, 1, "test")
        _escalated(root)
        assert _question(root, capsys) == (
            f"Send {NAME} back to the factory: decision.md kept as decision-1.md, the builder rebuilds "
            "from round 4 with the approver's reasons, with no gate configured, code, security, test "
            "and behaviour review it in up to 3 more rounds, an arbiter weighs each round's findings, "
            "the approver decides again, its acceptance checks run before stage: test when every "
            "command is on the read-only list, at most 29 agent runs, agents in auto, all left "
    tests/test_factory_depth.py:439:        "reviewers, which start npm run dev, an arbiter"
    tests/test_skills.py:2423:        "<ui paths>, the ui and ux reviewers, which start <serve>, an arbiter weighs each "

### Call 103

Command:
    sed -n 2400,2440p tests/test_skills.py; grep -rn "which start <serve>" plugins/ skills/ docs/ README.md | head
Exit: 0
Stages: 0 0
Output:
            "diff touches no sensitive path), and, on a diff touching "
            "<ui paths>, the ui and ux reviewers, which start <serve>, an arbiter weighs each "
            "round's findings, the approver decides, its acceptance checks run before stage: test "
            "when every command is on the read-only list, at most <max_runs> agent runs" in question
        )
        assert "Ask `start`'s `question` literally, as printed; never word your own." in question
        builder = (FACTORY / "agents" / "builder.md").read_text(encoding="utf-8")
        assert "build/round-N.gate.md" in builder and "## A red gate" in builder
        assert "- KEPT:" in builder and "`- DROPPED:` line is not yours" in builder
        for role in ("code", "security", "test", "ui", "ux"):
            text = (FACTORY / "agents" / f"reviewer-{role}.md").read_text(encoding="utf-8")
            assert "- PREEXISTING:" in text and "never raise a settled point again" in text, role
        approver = (FACTORY / "agents" / "approver.md").read_text(encoding="utf-8")
        assert "## Reconsider the approach" in approver and "verified.md" in approver


    def test_the_script_gates_each_build_before_any_reviewer() -> None:
        """073: `verdicts` names `gate` before `review`; the script runs it, a red one is the builder's
        `fix`, and the question's details name the gate the person's yes lets run, its short form
    plugins/factory/skills/build/SKILL.md:211:> ux reviewers, which start <serve>, an arbiter weighs each round's findings, the approver decides,

### Call 104

Command:
    grep -n "def _change\b\|def _change(" -A30 tests/factory_helpers.py | head -45; grep -n "def _first_prompt" tests/*.py
Exit: 0
Output:
    135-        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    136-    _git(root, "init", "-q", "-b", "main")
    137-    _git(root, "add", "-A")
    138-    _git(root, "commit", "-q", "-m", "init")
    139-    _git(root, "checkout", "-q", "-b", branch)
    140-    folder = root / ".sdlc" / "work" / NAME
    141-    folder.mkdir(parents=True)
    142-    (folder / "intent.md").write_text(INTENT.format(tier=tier, stage=stage), encoding="utf-8")
    143-    # Each as its writer leaves it, so the output checks (428) pass: a spec holds a requirement.
    144-    (folder / "spec.md").write_text(
    145-        "# 008 — spec.md\n\nWritten.\n\n## Requirements\n\nR1. It holds.\n", encoding="utf-8"
    146-    )
    147-    (folder / "plan.md").write_text("# 008 — plan.md\n\nWritten.\n", encoding="utf-8")
    148-    return root
    149-
    150-
    151-def _run(capsys, fn, *args) -> tuple[int, dict]:
    152-    code = fn(*args)
    153-    return code, json.loads(capsys.readouterr().out)
    tests/test_factory_depth.py:1228:def _first_prompt(root: Path, capsys, monkeypatch) -> str:

### Call 105

Command:
    grep -n "def _on_main\|def _commit_on_main\|def _on_base\|def _touch\|def _build_report" -A16 tests/factory_helpers.py | head -90
Exit: 0
Stages: 0 0
Output:
    327-    whose own checkout then has no config of its own."""
    328-    _git(root, "checkout", "-q", "main")
    --
    389:def _commit_on_main(root: Path, name: str, text: str) -> None:
    390-    (root / name).write_text(text, encoding="utf-8")
    391-    _git(root, "add", name)
    392-    _git(root, "commit", "-q", "-m", f"main changes {name}")
    393-
    394-
    395-def _files(folder: Path) -> dict[str, bytes]:
    396-    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*")
    397-            if p.is_file()}  # fmt: skip
    398-
    399-
    400-# ---------------------------------------------------------------- gates share the machine (101)
    401-
    402-
    403-FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    404-
    405-

### Call 106

Command:
    grep -n "_current_shots" -B3 -A30 tests/test_preflight.py | head -80
Exit: 0
Stages: 0 0
Output:
    651-    shots = ".sdlc/reports/shots/001-reopen-drafts/round-2/ux"
    652-    assert out["shots"] == [f"{shots}/index-1280x800.png", f"{shots}/drafts-1280x800.png"]
    653-    assert out["why"] is None
    654-
    655-
    656-@pytest.mark.parametrize(
    657-    "kw, why",
    658-    [
    659-        ({"problem": "the dev server came up on none of 3 ports"}, "didn't finish: the dev server"),
    660-        ({"skip": "drafts-1280x800.png"}, "screenshots missing drafts-1280x800.png"),
    661-    ],
    662-    ids=["problem", "missing-png"],
    663-)
    664-def test_a_set_that_didn_t_finish_is_never_listed(change, capsys, kw, why) -> None:
    665-    import os
    666-
    667-    root, _ = change
    668-    _on_main(root, {".sdlc/factory.toml": UI})
    669-    os.utime(_web(root), (1_000_000_000, 1_000_000_000))
    670-    _shoot(root, "round-1", **kw)

### Call 107

Command:
    sed -n 600,640p tests/test_preflight.py; sed -n 670,700p tests/test_preflight.py
Exit: 0
Output:
        root, _ = change
        _on_main(root, {".sdlc/factory.toml": UI})
        css = _web(root)
        os.utime(css, (1_000_000_000, 1_000_000_000))
        _shoot(root, "round-1", when=1_500_000_000)
        assert _passes_of(capsys, root)["passes"]["ui"]["shots"], "current before the edit"
        os.utime(css, (1_700_000_000, 1_700_000_000))
        out = _passes_of(capsys, root)["passes"]["ui"]
        assert out["shots"] == [] and out["why"] == "screenshots older than web/drafts.css"


    # ---------------------------------------------------------------- ship's preview (210)

    TWO_FINDINGS = (
        "# Findings\n\n> The note.\n\n"
        "## F1. [nit] [cost] A helper with one caller\n\nEvidence: a.py:1\nClass: c\n"
        "Disposition: fix\nFix: inline it\n\n"
        "## F2. [important] [correctness] The empty list crashes\n\nEvidence: b.py:2\nClass: c\n"
        "Disposition: fixed\n"
    )

### Call 108

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_ui.py")
    t = p.read_text()
    old = '''FAKE_SHOOT = """\\
    import os, sys
    code = int(os.environ.get("FAKE_SHOOT_EXIT", "0"))
    if not code:
        open(sys.argv[2], "wb").write(b"\\\\x89PNG fake " + sys.argv[1].encode())'''
    new = '''FAKE_SHOOT = """\\
    import os, sys
    code = int(os.environ.get("FAKE_SHOOT_EXIT", "0"))
    salt = os.environ.get("FAKE_SHOOT_SALT", "").encode()
    if not code:
        open(sys.argv[2], "wb").write(b"\\\\x89PNG fake " + sys.argv[1].encode() + salt)'''
    assert t.count(old) == 1, "shoot"
    t = t.replace(old, new)
    t += '''

    # ---------------------------------------------------------------- 651: a base set, and the UI trim

    NAMES_PAGE = "\\nIt changes `web/page.html`.\\n"
    MATCHED = "its screenshots match the base's on every page and width"


    def _ui_base(tmp_path: Path, named: bool = True) -> tuple[Path, Path]:
        """A change whose base branch holds `web/page.html` and a complete `[ui]` over `web/`, its
        branch at the base's tip with nothing changed, its intent naming the page when `named`."""
        root = _change(tmp_path)
        ui = _ui(tmp_path, pages=["/"], widths=[[390, 844], [1280, 800]])
        toml = "[ui]\\n" + "".join(f"{k} = {json.dumps(v)}\\n" for k, v in ui.items() if v is not None)
        _git(root, "checkout", "-q", "main")
        _touch(root, "web/page.html")
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "factory.toml").write_text(toml, encoding="utf-8")
        _git(root, "add", "web/page.html", ".sdlc/factory.toml")
        _git(root, "commit", "-q", "-m", "a page")
        _git(root, "checkout", "-q", NAME)
        _git(root, "merge", "-q", "--ff-only", "main")
        folder = root / ".sdlc" / "work" / NAME
        if named:
            with (folder / "intent.md").open("a", encoding="utf-8") as f:
                f.write(NAMES_PAGE)
        return root, folder


    def _builder(monkeypatch, seen: list) -> None:
        """A stand-in builder session, noting whether the base set was there as it started."""
        from factory_helpers import EVIDENCE, said_calls

        def session(argv, cwd):
            seen.append(factory.base_shots_dir(cwd, cwd / ".sdlc" / "work" / NAME).is_dir())
            return 0, ["Built it.\\n" + EVIDENCE], None, None, said_calls("Built it.\\n" + EVIDENCE)

        monkeypatch.setattr(factory, "_claude", session)


    def test_a_ui_change_shoots_its_base_once(tmp_path, capsys, monkeypatch) -> None:
        """651 R12: a change whose intent names a `[ui] paths` path has its base set shot by its first
        build session, before the builder starts, every page at every width under
        `shots/<change>/base/`; never again; never when the diff is no longer empty or no such path
        is named; and a failing shoot is recorded and still starts the builder."""
        root, folder = _ui_base(tmp_path / "once")
        seen: list = []
        _builder(monkeypatch, seen)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0 and seen == [True], out
        where = factory.base_shots_dir(root, folder)
        assert where == root / ".sdlc" / "reports" / "shots" / NAME / "base"
        record = json.loads((where / "shots.json").read_text(encoding="utf-8"))
        assert record["problem"] is None, record
        assert sorted(p.name for p in where.glob("*.png")) == ["index-1280x800.png",
                                                                "index-390x844.png"]  # fmt: skip
        assert not list(where.parent.glob("*/*/shots.json")), "no <label>/<role>/ layout"
        (tmp_path / "server.pid").unlink()
        cfg = factory.load_config(root)[0]
        assert factory.take_base_shots(root, folder, cfg) is None, "shot once"
        assert not (tmp_path / "server.pid").exists()

        changed, folder = _ui_base(tmp_path / "changed")
        (changed / "web" / "page.html").write_text("changed\\n", encoding="utf-8")
        assert factory.take_base_shots(changed, folder, factory.load_config(changed)[0]) is None
        assert not factory.base_shots_dir(changed, folder).exists()

        unnamed, folder = _ui_base(tmp_path / "unnamed", named=False)
        assert factory.take_base_shots(unnamed, folder, factory.load_config(unnamed)[0]) is None
        assert not factory.base_shots_dir(unnamed, folder).exists()

        failing, folder = _ui_base(tmp_path / "failing")
        monkeypatch.setenv("FAKE_SHOOT_EXIT", "3")
        seen.clear()
        code, out = _run(capsys, factory.cmd_agent, failing, "008", "build", None, None)
        assert code == 0 and seen == [True], out
        record = json.loads((factory.base_shots_dir(failing, folder) / "shots.json").read_text())
        assert "exited 3" in record["problem"], record


    def _shot_base_then_built(tmp_path: Path, capsys) -> tuple[Path, Path]:
        """A UI change's base set shot, then its round 1 built: a page under `web/` changed, which
        the fake shooter's PNGs never show."""
        root, folder = _ui_base(tmp_path)
        record = factory.take_base_shots(root, folder, factory.load_config(root)[0])
        assert record is not None and record["problem"] is None, record
        (root / "web" / "page.html").write_text("a comment the page never shows\\n", encoding="utf-8")
        _build_report(root, 1)
        return root, folder


    def test_a_ui_review_whose_shots_match_the_base_is_left_out(
        tmp_path, capsys, claude, monkeypatch
    ) -> None:
        """651 R13, R14: a build round's ui and ux reviews whose shots match the base's byte for byte
        start no session: each writes a vouched left-out record and emits `left_out`, and `verdicts`
        expects neither, naming them in `panel.left_out`, the round complete without them. One
        changed byte, no base set, or a landing round runs the session as today."""
        root, folder = _shot_base_then_built(tmp_path / "same", capsys)
        for role in ("ui", "ux"):
            code, out = _run(capsys, factory.cmd_agent, root, "008", "review", role, None)
            assert code == 0 and out["left_out"] == {"role": role, "why": MATCHED}, out
        assert not claude(), "no session started"
        record = folder / "build" / "round-1.left-out.md"
        assert record.read_text(encoding="utf-8") == f"LEFT-OUT: ui: {MATCHED}\\nLEFT-OUT: ux: {MATCHED}\\n"
        assert factory.vouched(root, folder, record)
        out = _verdicts(root, capsys)
        assert "ui" not in out["missing"] and "ux" not in out["missing"], out["missing"]
        assert [s["role"] for s in out["panel"]["left_out"]] == ["ui", "ux"], out["panel"]
        assert out["panel"]["left_out"][0]["why"] == MATCHED
        for role in out["missing"]:
            _review(root, 1, role, "VERDICT: PASS")
        out = _verdicts(root, capsys)
        assert out["rounds"][0]["complete"] and out["next"] == "approve", out
        step = factory.run_records.read_step(factory.step_text(_verdicts(root, capsys), "now"))
        assert [s["role"] for s in step["left_out"]] == ["ui", "ux"], step

        root, folder = _shot_base_then_built(tmp_path / "byte", capsys)
        monkeypatch.setenv("FAKE_SHOOT_SALT", "!")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "ui", None)
        assert code == 0 and "left_out" not in out and len(claude()) == 1, out
        monkeypatch.delenv("FAKE_SHOOT_SALT")

        root, folder = _ui_base(tmp_path / "no-base")
        (root / "web" / "page.html").write_text("a comment the page never shows\\n", encoding="utf-8")
        _build_report(root, 1)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "ui", None)
        assert code == 0 and "left_out" not in out and len(claude()) == 2, out


    def test_a_landing_round_s_ui_review_is_never_left_out(tmp_path, capsys, claude) -> None:
        """651 R13: a landing round's UI review always runs, its shots matching the base's or not."""
        root, folder = _shot_base_then_built(tmp_path, capsys)
        assert factory.shots_left_out(root, folder, "land-review", "ui", []) is None
        paths, record = factory.shots(root, folder, "round-1", factory.load_config(root)[0]["ui"], "ui")
        assert record["problem"] is None, record
        assert factory.shots_left_out(root, folder, "review", "ui", paths) == MATCHED
        for task in ("land-review", factory.REASK, "land-reask", "mend"):
            assert factory.shots_left_out(root, folder, task, "ui", paths) is None, task


    def test_a_forged_left_out_record_reads_as_none(tmp_path, capsys) -> None:
        """651 R14: a left-out record the records ledger doesn't vouch for leaves its role expected."""
        root, folder = _shot_base_then_built(tmp_path, capsys)
        (folder / "build" / "round-1.left-out.md").write_text(
            f"LEFT-OUT: ui: {MATCHED}\\n", encoding="utf-8"
        )
        out = _verdicts(root, capsys)
        assert "ui" in out["missing"] and out["panel"]["left_out"] == [], out


    def test_the_build_question_says_when_the_ui_reviewers_are_left_out(tmp_path, capsys) -> None:
        """651 R16: the build question's UI clause says the ui and ux reviewers are each left out of a
        round whose screenshots match the base's."""
        root = _change(tmp_path, 1, "plan")
        _on_main(root, UI)
        _, out = _run(capsys, factory.cmd_start, root, "008", "build")
        assert (
            "the ui and ux reviewers, which start serve {port}, each left out of a round whose "
            "screenshots match the base's" in out["details"]
        ), out["details"]
    '''
    p.write_text(t)
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AttributeError: module 'factory_under_test' has no attribute 'base_shots_dir'
    E       AttributeError: module 'factory_under_test' has no attribute 'take_base_shots'
    E       AttributeError: module 'factory_under_test' has no attribute 'take_base_shots'
    E       AttributeError: module 'factory_under_test' has no attribute 'take_base_shots'
    E       AssertionError: Run the factory on 008-reopen-drafts: the builder plans and builds it, with no gate configured, code, security, test and behaviour review it in up to 3 rounds, and, on a diff touching web/, the ui and ux reviewers, w
    E       assert "the ui and ux reviewers, which start serve {port}, each left out of a round whose screenshots match the base's" in 'Run the factory on 008-reopen-drafts: the builder plans and builds it, with no gate configured, code, securi
    FAILED tests/test_factory_ui.py::test_a_ui_change_shoots_its_base_once - Attr...
    FAILED tests/test_factory_ui.py::test_a_ui_review_whose_shots_match_the_base_is_left_out
    FAILED tests/test_factory_ui.py::test_a_landing_round_s_ui_review_is_never_left_out
    FAILED tests/test_factory_ui.py::test_a_forged_left_out_record_reads_as_none
    FAILED tests/test_factory_ui.py::test_the_build_question_says_when_the_ui_reviewers_are_left_out
    5 failed, 20 passed in 8.18s

### Call 109

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)

    # shots(): where override
    rep('''def shots(root: Path, folder: Path, label: str, ui: dict, role: str) -> tuple[list[Path], dict]:
        """Each page of `[ui]` at each width, as PNGs under
        `.sdlc/reports/shots/<change>/<label>/<role>/`, with `shots.json` saying what ran and how it
        ended: `problem` is None only when every shot was written. A label already shot for the role
        without a problem is reused, not shot again. Each role has its folder, fixture copy and server
        of its own, so a round's ui and ux reviewers can take theirs at once. With `fixture` set, the
        server is given a fresh copy of it (`_fixture_copy()`), or isn't started at all."""
        where = _reports(root) / "shots" / folder.name / label / role''',
    '''def shots(
        root: Path, folder: Path, label: str, ui: dict, role: str, where: Path | None = None
    ) -> tuple[list[Path], dict]:
        """Each page of `[ui]` at each width, as PNGs under
        `.sdlc/reports/shots/<change>/<label>/<role>/`, or `where` (the base set's,
        `base_shots_dir()`, 651), with `shots.json` saying what ran and how it
        ended: `problem` is None only when every shot was written. A label already shot for the role
        without a problem is reused, not shot again. Each role has its folder, fixture copy and server
        of its own, so a round's ui and ux reviewers can take theirs at once. With `fixture` set, the
        server is given a fresh copy of it (`_fixture_copy()`), or isn't started at all."""
        where = where or _reports(root) / "shots" / folder.name / label / role''')

    rep('''@memo_call
    def cmd_shots(root: Path, ident: str, n: int, role: str) -> int:''', '''def base_shots_dir(root: Path, folder: Path) -> Path:
        """The change's base screenshot set (651 R12): `.sdlc/reports/shots/<change>/base/`, its PNGs
        and `shots.json` in the folder itself, a layout no `<label>/<role>/shots.json` glob matches, so
        neither a UI reviewer nor ship's `_current_shots()` reads it as the change's."""
        return root / run_records.REPORTS / "shots" / folder.name / "base"


    def names_ui_path(root: Path, folder: Path, ui: dict) -> bool:
        """Whether change `folder`'s intent or spec names a tracked path under `[ui] paths`, as
        `touches_sensitive()` reads named paths (`holding.named_paths()`)."""
        base = _base(root)
        if not base:
            return False
        tracked = holding._tracked(root, base)
        files, dirs = holding.named_paths(tracked, holding.change_texts(folder))
        named = files | {p for p in tracked if any(p.startswith(d + "/") for d in dirs)}
        return bool(risk_paths(sorted(named), ui["paths"]))


    def base_shots_due(root: Path, folder: Path, cfg: dict) -> bool:
        """Whether the change's first build session shoots its base set first (651 R12): the base
        branch's `[ui]` is complete, its intent or spec names a `[ui] paths` path (`names_ui_path()`),
        no builder report is filed yet, no path outside the change folders differs from the merge base,
        so the worktree still is the base, and no base set was ever recorded."""
        ui = cfg["ui"]
        if not ui_complete(ui) or build_round(folder) != 0:
            return False
        if (base_shots_dir(root, folder) / "shots.json").exists():
            return False
        base = _base(root)
        if not base or _changed_paths(root, base) or _git(root, "merge-base", base, "HEAD") is None:
            return False
        return names_ui_path(root, folder, ui)


    def take_base_shots(root: Path, folder: Path, cfg: dict) -> dict | None:
        """Shoot the change's base set once (651 R12), every page at every width of the worktree as it
        stands, while `base_shots_due()`: the set's record, its `problem` saying why a shot failed, or
        None when none was due. Never refuses: a failure is only the record's."""
        if not base_shots_due(root, folder, cfg):
            return None
        return shots(root, folder, "base", cfg["ui"], "base", where=base_shots_dir(root, folder))[1]


    # Why a build round's UI reviewer is left out (651 R13).
    SHOTS_MATCH = "its screenshots match the base's on every page and width"


    def shots_left_out(
        root: Path, folder: Path, task: str, role: str, paths: list[Path]
    ) -> str | None:
        """Why a build round's `role` UI review starts no session (651 R13), or None: its task is a
        build round's `review` (never a landing's, a mend's or a reask's), the base set finished
        (`problem` null), and each of the round's `paths` is byte for byte the base set's file of the
        same name. A missing base file, an unreadable one, or any differing byte runs the review."""
        if task != "review" or role not in UI_REVIEWERS or not paths:
            return None
        where = base_shots_dir(root, folder)
        try:
            record = json.loads((where / "shots.json").read_text(encoding="utf-8"))
            same = all(p.read_bytes() == (where / p.name).read_bytes() for p in paths)
        except (OSError, ValueError):
            return None
        if not isinstance(record, dict) or record.get("problem", "no record") is not None:
            return None
        return SHOTS_MATCH if same else None


    def left_out_path(folder: Path, n: int) -> Path:
        """Round `n`'s left-out record (651 R13), beside its panel record, never under
        `reviews/round-<N>/`, whose every `.md` is read as a reply."""
        return folder / "build" / f"round-{n}.left-out.md"


    def record_ui_left_out(root: Path, folder: Path, n: int, role: str, why: str) -> str | None:
        """Add `role`'s `LEFT-OUT: <role>: <why>` line to round `n`'s left-out record, vouched before it
        is written (651 R13), the role's earlier line replaced. Why it couldn't, or None."""
        path = left_out_path(folder, n)
        old = [x for x in path.read_text(encoding="utf-8").splitlines()] if path.is_file() else []
        lines = [x for x in old if not x.startswith(f"LEFT-OUT: {role}: ")]
        text = "".join(f"{x}\\n" for x in [*lines, f"LEFT-OUT: {role}: {why}"])
        try:
            _vouch(root, folder, path, text)
        except OSError as e:
            return f"couldn't vouch for {path.relative_to(folder).as_posix()}: {e}"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\\n")
        return None


    def left_out_of(root: Path, folder: Path, n: int | None) -> list[dict]:
        """The UI reviewers round `n` left out (651 R14), each `{"role", "why"}`, from its left-out
        record the records ledger vouches for; none for a record it doesn't, so the role is expected."""
        path = left_out_path(folder, n) if n else None
        if path is None or not vouched(root, folder, path):
            return []
        lines = path.read_text(encoding="utf-8").splitlines()
        return [{"role": m.group(1), "why": m.group(2)}
                for m in map(run_records.LEFT_OUT_RE.match, lines) if m]  # fmt: skip


    @memo_call
    def cmd_shots(root: Path, ident: str, n: int, role: str) -> int:''')

    # cmd_agent: R13 after shots problem
    rep('''            if record["problem"]:
                    why = f"the screenshots failed, so the {role} review doesn't run blind: "
                    return emit({"refusals": [why + record["problem"]], "shots": record}, 1)
                base = _base(root)''', '''            if record["problem"]:
                    why = f"the screenshots failed, so the {role} review doesn't run blind: "
                    return emit({"refusals": [why + record["problem"]], "shots": record}, 1)
                # Shots byte for byte the base's leave the review out, with no session (651 R13).
                if (same := shots_left_out(root, folder, task, role, paths)) and not (
                    record_ui_left_out(root, folder, rnd, role, same)
                ):
                    out = {"change": folder.name, "task": task, "role": role, "round": rnd}
                    return emit({**out, "left_out": {"role": role, "why": same}})
                base = _base(root)''')

    # cmd_agent: R12 base shots before builder session. Insert at start of `with hold:` block.
    rep('''    with hold:
            if shooting:
                rnd = state["round"] if task == "review" else mend_round(state, role)''', '''    with hold:
            if task == "build" and base_shots_due(root, folder, cfg):
                # The base set, shot once before the change's first build (651 R12), under the shots'
                # own hold as a UI reviewer's are; a wait past its bound skips it, never the builder.
                with suppress(SlotWaitExpired):
                    with (
                        machine_pool.machine_slots(
                            root, cfg["machine"], folder.name, "ui-agent", level, step="shots",
                            record=folder,
                        )  # fmt: skip
                        if AGENT_HOLD.get("commands") is not None
                        else nullcontext()
                    ):
                        take_base_shots(root, folder, cfg)
            if shooting:
                rnd = state["round"] if task == "review" else mend_round(state, role)''')

    # _judge_rounds: subtract left-out
    rep('''        expected = reading["reviewers"] if reading else run["reviewers"]
            for r in rounds:
                if r["round"] == n:
                    r["complete"] = set(expected) <= set(r["reviews"])''', '''        expected = reading["reviewers"] if reading else run["reviewers"]
            # A UI reviewer whose shots matched the base's is no reviewer of the round (651 R14).
            gone = {s["role"] for s in left_out_of(root, folder, n)}
            for r in rounds:
                if r["round"] == n:
                    r["complete"] = set(expected) - gone <= set(r["reviews"])''')
    rep('''    reviewer (`docs_review()`), and each answer's round's reading (`answered`), and judge each
        round's `complete` against them, in place."""''', '''    reviewer (`docs_review()`), and each answer's round's reading (`answered`), and judge each
        round's `complete` against them, less the UI reviewers its left-out record names
        (`left_out_of()`, 651 R14), in place."""''')

    # step_text
    rep('''    lines += [
            f"SKIPPED: {s['role']}: {' '.join(s['why'].split())}"
            for s in (out.get("panel") or {}).get("skipped") or []
        ]
        lines += early_lines''', '''    lines += [
            f"SKIPPED: {s['role']}: {' '.join(s['why'].split())}"
            for s in (out.get("panel") or {}).get("skipped") or []
        ]
        lines += [
            f"LEFT-OUT: {s['role']}: {' '.join(s['why'].split())}"
            for s in (out.get("panel") or {}).get("left_out") or []
        ]
        lines += early_lines''')
    rep('''    (`ROLE:`), each reviewer the builder's panel skipped and why (`SKIPPED:`, 569 R10), and on a
        run stopped early why''', '''    (`ROLE:`), each reviewer the builder's panel skipped and why (`SKIPPED:`, 569 R10), each UI
        reviewer the round left out and why (`LEFT-OUT:`, 651 R14), and on a run stopped early why''')

    # run_clauses
    rep('''            f", and, on a diff touching {', '.join(ui['paths'])}, the ui and ux reviewers, "
                f"which start {ui['serve']}"''', '''            f", and, on a diff touching {', '.join(ui['paths'])}, the ui and ux reviewers, "
                f"which start {ui['serve']}, each left out of a round whose screenshots match the "
                "base's"''')
    p.write_text(t)

    p = Path("plugins/factory/scripts/run_state.py")
    t = p.read_text()
    rep('''        expected = (_docs_at(docs, built) or run["answered"].get(built) or run)["reviewers"]
            out["next"], out["round"], out["missing"] = "review", built, list(expected)''', '''        expected = (_docs_at(docs, built) or run["answered"].get(built) or run)["reviewers"]
            gone = {s["role"] for s in factory.left_out_of(root, folder, built)}
            out["next"], out["round"] = "review", built
            out["missing"] = [r for r in expected if r not in gone]''')
    rep('''        expected = (reading or run)["reviewers"]
            out["missing"] = [r for r in expected if r not in last["reviews"]]''', '''        expected = (reading or run)["reviewers"]
            gone = {s["role"] for s in factory.left_out_of(root, folder, last["round"])}
            out["missing"] = [r for r in expected if r not in last["reviews"] and r not in gone]''')
    rep('''    # The round's reading as an answer's round, at a review alone (257).
        out["answered"] = run["answered"].get(out["round"]) if out["next"] == "review" else None''', '''    # The round's reading as an answer's round, at a review alone (257).
        out["answered"] = run["answered"].get(out["round"]) if out["next"] == "review" else None
        # The UI reviewers the round left out, their shots the base's (651 R14).
        out["panel"]["left_out"] = factory.left_out_of(root, folder, out["round"])''')
    p.write_text(t)

    p = Path("scripts/run_records.py")
    t = p.read_text()
    rep('''        "skipped": [{"role": m.group(1), "why": m.group(2)}
                        for m in map(SKIPPED_RE.match, lines) if m],
        }  # fmt: skip''', '''        "skipped": [{"role": m.group(1), "why": m.group(2)}
                        for m in map(SKIPPED_RE.match, lines) if m],
            "left_out": [{"role": m.group(1), "why": m.group(2)}
                         for m in map(LEFT_OUT_RE.match, lines) if m],
        }  # fmt: skip''')
    p.write_text(t)
    EOF
    grep -n "^from contextlib\|^import json\|suppress" plugins/factory/scripts/factory.py | head -3; grep -n "def loop_state" plugins/factory/scripts/run_state.py; grep -n "LEFT_OUT_RE\|SKIPPED_RE = " scripts/run_records.py
Exit: 0
Output:
    126:import json
    143:from contextlib import ExitStack, contextmanager, nullcontext, redirect_stderr, suppress
    864:        with suppress(AttributeError, ValueError, OSError):
    215:def loop_state(
    228:SKIPPED_RE = re.compile(r"^SKIPPED: ([a-z]+): (.+?)\s*$")
    232:LEFT_OUT_RE = re.compile(r"^LEFT-OUT: ([a-z]+): (.+?)\s*$")
    2415:                     for m in map(LEFT_OUT_RE.match, lines) if m],
    2441:                     for m in map(LEFT_OUT_RE.match, lines) if m],

### Call 110

Command:
    sed -n 215,232p plugins/factory/scripts/run_state.py; uv run --group dev ruff format plugins scripts tests -q; timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
        folder, refusal = factory.find_change(root, ident)
        if refusal:
            return {}, refusal
        rounds, problems, run = factory._rounds_at_depth(root, folder, cfg)
        last = rounds[-1] if rounds else None
        changes = last and any(v["verdict"] == "CHANGES" for v in last["reviews"].values())
        kept = bool(last and last["verified"] and last["verified"]["kept"])
        # A restarted or upgraded run's rounds count from its restart or its upgrade, the newer: round
        # R or P is its first.
        restart, upgrade = run["restart"], run["upgrade"]
    E           FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-3158/test_a_ui_change_shoots_its_ba0/server.pid'
    E           KeyError: 'left_out'
    E       assert None == "its screenshots match the base's on every page and width"
    E        +  where None = <function shots_left_out at 0x107665e40>(PosixPath('<tmp>/pytest-of-<user>/pytest-3158/test_a_landing_round_s_ui_revi0/repo'), PosixPath('/private/var/folders/77
    E        +    where <function shots_left_out at 0x107665e40> = factory.shots_left_out
    FAILED tests/test_factory_ui.py::test_a_ui_change_shoots_its_base_once - File...
    FAILED tests/test_factory_ui.py::test_a_ui_review_whose_shots_match_the_base_is_left_out
    FAILED tests/test_factory_ui.py::test_a_landing_round_s_ui_review_is_never_left_out
    3 failed, 22 passed in 10.97s
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 111

Command:
    grep -rn "PNG fake\|FAKE_SHOOT\b" tests/*.py | grep -v "^tests/test_factory_ui.py:1[23][0-9]:" | head
Exit: 0
Stages: 0 0 0
Output:
    tests/test_factory_ui.py:148:    (tmp_path / "shoot.py").write_text(FAKE_SHOOT)

### Call 112

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_ui.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''FAKE_SHOOT = """\\
    import os, sys
    code = int(os.environ.get("FAKE_SHOOT_EXIT", "0"))
    salt = os.environ.get("FAKE_SHOOT_SALT", "").encode()
    if not code:
        open(sys.argv[2], "wb").write(b"\\\\x89PNG fake " + sys.argv[1].encode() + salt)''',
    '''FAKE_SHOOT = """\\
    import os, sys, urllib.parse
    code = int(os.environ.get("FAKE_SHOOT_EXIT", "0"))
    salt = os.environ.get("FAKE_SHOOT_SALT", "").encode()
    page = urllib.parse.urlsplit(sys.argv[1]).path.encode()
    if not code:
        open(sys.argv[2], "wb").write(b"\\\\x89PNG fake " + page + salt)''')
    rep('''# pid, then serves; the shooter writes a PNG to its `out` unless `FAKE_SHOOT_EXIT` says to fail.''',
        '''# pid, then serves; the shooter writes a PNG of the page's path, whatever port served it, and
    # `FAKE_SHOOT_SALT`, to its `out`, unless `FAKE_SHOOT_EXIT` says to fail.''')
    rep('''    (tmp_path / "server.pid").unlink()
        cfg = factory.load_config(root)[0]
        assert factory.take_base_shots(root, folder, cfg) is None, "shot once"
        assert not (tmp_path / "server.pid").exists()''', '''    (tmp_path / "once" / "server.pid").unlink()
        cfg = factory.load_config(root)[0]
        assert factory.take_base_shots(root, folder, cfg) is None, "shot once"
        assert not (tmp_path / "once" / "server.pid").exists()''')
    p.write_text(t)
    EOF
    grep -n "pages to shoot\|the shooter writes" tests/test_factory_ui.py | head -3; timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    116:# pid, then serves; the shooter writes a PNG of the page's path, whatever port served it, and
    25 passed in 11.95s

### Call 113

Command:
    grep -n "Review: the builder skipped" tests/test_land.py | head -5
Exit: 0
Stages: 0 0
Output:
    8793:        "  Review: the builder skipped behaviour (only README prose changed), test (no "
    8847:        said = "  Review: the builder skipped behaviour (only README prose changed)"

### Call 114

Command:
    sed -n 8760,8860p tests/test_land.py
Exit: 0
Output:
            step = (tree / ".sdlc" / "work" / tree.name / factory.run_records.STEP).read_text()
            assert ("SKIPPED: behaviour:" in step) is skip, step
            code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
            assert code == 0, batch
            [entry] = batch["batch"]
            clears[skip] = (batch["clear"], entry["signals"])
            said = "  Review: the builder skipped behaviour (only README prose changed)"
            assert (said in factory.landing.land_shown(batch["batch"])) is skip, tree.name
        assert clears[True] == clears[False] == (True, []), clears


    # ------------------------------------------------------- the filed issue (585)


    @pytest.mark.parametrize(
        "closes", [{"closes": [], "filed": [12]}, {"closes": [], "filed_unread": "GitHub couldn't"}]
    )
    def test_a_filed_own_issue_is_an_issue_signal(tmp_path, closes) -> None:
        """585 R11: a change whose own issue someone filed, or whose register on issues can't be read
        to say, carries the `issue` signal, so it never lands `Sdlc-Landed: by=auto`; with neither,

### Call 115

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    t = p.read_text()
    anchor = '''def _light_ready(root: Path, slug: str, skip: bool) -> Path:'''
    new = '''def test_the_shown_text_names_the_ui_reviewers_left_out() -> None:
        """651 R14: the landing's `Review:` line names the UI reviewers the run's last round left out,
        each with why, beside the builder's skips; alone when the builder skipped none."""
        why = "its screenshots match the base's on every page and width"
        left = [{"role": "ui", "why": why}, {"role": "ux", "why": why}]
        skipped = [{"role": "behaviour", "why": "only README prose changed"}]
        shown = factory.landing.land_shown(
            [_entry("007-a", skipped=skipped, left_out=left), _entry("008-b", left_out=left[:1])]
        )
        assert shown.splitlines()[2] == (
            f"  Review: the builder skipped behaviour (only README prose changed); left out ui ({why}),"
            f" ux ({why})"
        ), shown
        assert f"  Review: left out ui ({why})" in shown.splitlines(), shown


    ''' + anchor
    assert t.count(anchor) == 1
    t = t.replace(anchor, new)
    p.write_text(t)

    p = Path("tests/test_board.py")
    t = p.read_text()
    anchor = '''@needs_node
    def test_the_review_cell_s_hover_leads_with_what_the_builder_skipped() -> None:'''
    new = '''def test_the_review_step_names_the_ui_reviewers_left_out(repo) -> None:
        """651 R14: a round whose UI reviewers were left out, their shots the base's, labels its review
        step `left out <roles>` as it names a builder's skip, each reason in its title."""
        folder = _run_at(repo, "review", rnd=1)
        why = "its screenshots match the base's on every page and width"
        skipped = [{"role": "behaviour", "why": "only README prose changed"}]
        left = [{"role": "ui", "why": why}, {"role": "ux", "why": why}]
        out = {"next": "review", "round": 1, "limit": 2, "reviewers": ["code"], "depth": "light",
               "panel": {"skipped": skipped, "left_out": left}}  # fmt: skip
        _write(folder / factory.run_records.STEP, factory.step_text(out, "2026-11-17T10:00:00Z"))
        step = next(s for s in _cards(repo)["016-draft-tags"]["progress"]["steps"]
                    if s["name"] == "review")  # fmt: skip
        assert step["label"] == "reviews 0/1, builder skipped behaviour, left out ui, ux", step
        assert step["title"] == f"behaviour: only README prose changed; ui: {why}; ux: {why}", step


    ''' + anchor
    assert t.count(anchor) == 1
    t = t.replace(anchor, new)
    p.write_text(t)

    p = Path("tests/test_preflight.py")
    t = p.read_text()
    anchor = '''@pytest.mark.parametrize(
        "kw, why",
        [
            ({"problem": "the dev server came up on none of 3 ports"}, "didn't finish: the dev server"),'''
    new = '''def test_a_base_set_is_never_read_as_the_change_s_shots(change, capsys) -> None:
        """651 R15: the factory's base set, `shots/<change>/base/`, newer than a round's set, never
        stands in for it: the round's set is listed; with the base set alone, none is."""
        import os

        root, _ = change
        _on_main(root, {".sdlc/factory.toml": UI})
        os.utime(_web(root), (1_000_000_000, 1_000_000_000))
        base = root / ".sdlc" / "reports" / "shots" / "001-reopen-drafts" / "base"
        base.mkdir(parents=True)
        for name in ("index-1280x800.png", "drafts-1280x800.png"):
            (base / name).write_bytes(b"\\x89PNG\\r\\n\\x1a\\n")
        (base / "shots.json").write_text(json.dumps({"problem": None, "shots": []}), "utf-8")
        os.utime(base / "shots.json", (1_900_000_000, 1_900_000_000))
        out = _passes_of(capsys, root)["passes"]["ui"]
        assert out["shots"] == [], out
        _shoot(root, "round-1", when=1_500_000_000)
        out = _passes_of(capsys, root)["passes"]["ui"]
        shots = ".sdlc/reports/shots/001-reopen-drafts/round-1/ui"
        assert out["shots"] == [f"{shots}/index-1280x800.png", f"{shots}/drafts-1280x800.png"], out


    ''' + anchor
    assert t.count(anchor) == 1
    t = t.replace(anchor, new)
    p.write_text(t)
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_land.py::test_the_shown_text_names_the_ui_reviewers_left_out tests/test_board.py::test_the_review_step_names_the_ui_reviewers_left_out tests/test_preflight.py::test_a_base_set_is_never_read_as_the_change_s_shots 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: 007-a
    E           Impact: none proposed
    E           Review: the builder skipped behaviour (only README prose changed)
    E
    E         008-b
    E           Impact: none proposed
    E       assert '  Review: th...rose changed)' == '  Review: th...ge and width)'
    E
    E         Skipping 56 identical leading characters in diff, use -v to show
    E         - se changed); left out ui (its screenshots match the base's on every page and width), ux (its screenshots match the base's on every page and width)

### Call 116

Command:
    timeout 600 uv run --group dev pytest -q tests/test_land.py::test_the_shown_text_names_the_ui_reviewers_left_out tests/test_board.py::test_the_review_step_names_the_ui_reviewers_left_out tests/test_preflight.py::test_a_base_set_is_never_read_as_the_change_s_shots 2>&1 | grep -E "^FAILED|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_land.py::test_the_shown_text_names_the_ui_reviewers_left_out
    FAILED tests/test_board.py::test_the_review_step_names_the_ui_reviewers_left_out
    2 failed, 1 passed in 1.50s

### Call 117

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path); t = p.read_text()
        for old, new in pairs:
            assert t.count(old) == 1, old
            t = t.replace(old, new)
        p.write_text(t)

    edit("scripts/board.py", [('''            if skipped := rec.get("skipped"):
                    label += f", builder skipped {', '.join(s['role'] for s in skipped)}"
                    title = "; ".join(f"{s['role']}: {s['why']}" for s in skipped)''',
    '''            if skipped := rec.get("skipped"):
                    label += f", builder skipped {', '.join(s['role'] for s in skipped)}"
                # The UI reviewers the round left out, their shots the base's (651 R14), named the same
                # way, after the builder's skips.
                if left := rec.get("left_out"):
                    label += f", left out {', '.join(s['role'] for s in left)}"
                if skipped or left:
                    title = "; ".join(f"{s['role']}: {s['why']}" for s in [*(skipped or []), *left])''')])

    edit("plugins/factory/scripts/landing.py", [
    ('''def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:''',
    '''def left_out_reviewers(folder: Path) -> list[dict]:
        """The UI reviewers the run's last round left out, their shots the base's (651 R14), each
        `{"role", "why"}`, from the `LEFT-OUT:` lines of `runs/step.md`; none without one."""
        try:
            text = (folder / factory.run_records.STEP).read_text(encoding="utf-8", errors="replace")
        except OSError:
            return []
        return (factory.run_records.read_step(text) or {}).get("left_out") or []


    def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:'''),
    ('''        "skipped": skipped_reviewers(folder),
            "trim": trim,''', '''        "skipped": skipped_reviewers(folder),
            "left_out": left_out_reviewers(folder),
            "trim": trim,'''),
    ('''        if skipped := c.get("skipped"):
                said = ", ".join(f"{s['role']} ({s['why']})" for s in skipped)
                lines.append(f"  Review: the builder skipped {said}")''', '''        said = []
            if skipped := c.get("skipped"):
                said.append("the builder skipped " + ", ".join(f"{s['role']} ({s['why']})" for s in skipped))
            if left := c.get("left_out"):
                said.append("left out " + ", ".join(f"{s['role']} ({s['why']})" for s in left))
            if said:
                lines.append(f"  Review: {'; '.join(said)}")'''),
    ('''    one `Review:` line (569 R12), when its landing behaviour review runs''', '''    one `Review:` line (569 R12), with the UI reviewers its last round left out (651 R14), when
        its landing behaviour review runs'''),
    ('''    its builder's panel skipped, each with its reason (`skipped_reviewers()`, 569 R12), and the''',
    '''    its builder's panel skipped, each with its reason (`skipped_reviewers()`, 569 R12), the UI
        reviewers its last round left out (`left_out_reviewers()`, 651 R14), and the'''),
    ])
    EOF
    uv run --group dev ruff format plugins scripts tests -q; timeout 600 uv run --group dev pytest -q tests/test_land.py::test_the_shown_text_names_the_ui_reviewers_left_out tests/test_board.py::test_the_review_step_names_the_ui_reviewers_left_out tests/test_board.py::test_the_review_step_names_the_reviewers_the_builder_skipped tests/test_land.py::test_the_shown_text_names_the_reviewers_the_builder_skipped 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    4 passed in 1.21s
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 118

Command:
    cat /tmp/651-train.log | grep -E "^FAILED|passed|failed" | head -30; tail -c 300 /tmp/651-train.log
Exit: 0
Output:
    .......................... [ 43%]
    ........................................................................ [ 58%]
    ........................................................................ [ 72%]
    ..........................................F............................. [ 87%]
    ..........................

### Call 119

Command:
    sed -n 200,220p plugins/factory/skills/build/SKILL.md; grep -n "a Tier 2's add the test reviewer too\|and \"test\" for a Tier 2\|the run's full-depth reviewers read its diff\|screenshots match" plugins/factory/README.md plugins/factory/scripts/tuning.py .sdlc/factory.toml docs/*.md README.md
Exit: 0
Output:
    and `paths`):

    > `Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command>
    > runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it in up to
    > <rounds> rounds (or <light reviewers> in up to <light rounds>, less any of <skippable> its
    > builder's first report skips with a reason, plus one docs-only round when the last keeps only doc
    > changes, when the diff touches no sensitive path), and, on a diff touching <ui paths>, the ui and
    > ux reviewers, which start <serve>, an arbiter weighs each round's findings, the approver decides,
    > its acceptance checks run before stage: test when every command is on the read-only list, at most
    > <max_runs> agent runs, agents in <mode>, all left uncommitted at stage: test?`

    With a spec draft, or `upgraded`, it opens by asking to write the spec and offers `revise a
    requirement` too; with a `restart`, it sends the change back and names the archive and the round.
    For a seed group it opens the change first, every id, its tier, what it serves and where it came
    from, the GitHub issue a yes opens with `ids_from: github`, the worktree and the repo's
    `worktree_setup` command that runs on it, and a Tier 2's spec, then names the same run; its
    details:
    plugins/factory/README.md:970:  either tier, the check every landing runs first, and a Tier 2's add the test reviewer too, which
    plugins/factory/README.md:1051:branch's `round_check` gates the round's own paths, the run's full-depth reviewers read its diff
    plugins/factory/README.md:1659:reviewers = ["code"]                       # unset, "behaviour" is added, and "test" for a Tier 2,

### Call 120

Command:
    sed -n 955,985p plugins/factory/README.md; sed -n 1040,1065p plugins/factory/README.md; sed -n 1650,1665p plugins/factory/README.md; grep -n "light\] reviewers\|Tier 2" plugins/factory/scripts/tuning.py | head
Exit: 0
Stages: 0 0
Output:
    the train stacks it next.


    ```toml
    reviewers = ["code", "security", "test", "behaviour"]   # the full depth: which reviewers run
    rounds = 3                                 # review rounds before the approver decides anyway (1-5)
    mode = "auto"                              # the permission mode agent sessions run in, read from
                                               # the base branch; one of acceptEdits, auto,
                                               # bypassPermissions, manual, dontAsk, plan

    [light]                                    # the depth a diff touching no sensitive path gets
    reviewers = ["code"]                       # unset, "behaviour" is added, and "test" for a Tier 2,
    rounds = 2                                 # each when the full depth has it, and the run's first
                                               # builder report may skip either, with a reason; set,
                                               # it is used as written at either tier, its whole list
                                               # the floor, so nothing is skipped

    [machine]                                  # the machine's budget, read from the base branch
    12:`[light] reviewers` adds the behaviour reviewer, and the test reviewer at Tier 2.
    89:    "unset, so the light depth adds the behaviour reviewer, and the test reviewer at Tier 2, "

### Call 121

Command:
    grep -n "behaviour" plugins/factory/README.md | grep -in "land\|rebase" | head -20; grep -n "by kind\|reviewed by what\|test.*for a red\|role whose\|the role that raised\|code.*for a code path" plugins/factory/README.md | head; grep -n "^## \|^### " plugins/factory/README.md | head -60
Exit: 0
Stages: 0 0
Output:
    9:1390:                                likewise for the behaviour check's and the landing's replies,
    13:1971:- **The behaviour reviewer joins the light depth**, since 125's miss was its own: the landing runs
    15:1984:  wrote, and the landing still runs behaviour on every change, so a skipped build-round behaviour
    767:  holding it, and how many are in use, by kind of step and by measured fit or fixed weight (each
    1072:| `check` | a train's round alone: `gate --patch` and each of its reviewers by kind (`agent --task patch-review`), started together, each reply counted for the build its session read and only as `agent` wrote it (`<role>.build` holds b
    16:## Where it sits
    460:## Rounds that converge
    992:### The loop's states
    1025:### The patch round
    1082:## Decisions that are yours
    1271:## The agents
    1350:### Each agent's effort, and Fable on your word
    1382:## What it leaves in the change's folder
    1647:## Configuration: `.sdlc/factory.toml`
    1790:### Tuning the settings
    1812:## Autopilot
    1958:### Why these defaults
    1992:## Mechanism
    2166:### What sdlc reads and writes of the factory's
    2240:## License

### Call 122

Command:
    grep -n "landing round\|land-1\|behaviour check\|after a clean rebase\|after every rebase" plugins/factory/README.md | head -30; sed -n 1965,1990p plugins/factory/README.md; grep -n "^\[ui\]\|\[ui\]" plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    - **The builder may skip the added light reviewers, never `code`** (569): reviewers were the
      window's largest cost after the builder (2026-12-24: behaviour 103 runs, test 63 at Tier 2),
      and a diff that only edits prose or a test needs fewer of them. The builder has read the diff it
      wrote, and the landing still runs behaviour on every change, so a skipped build-round behaviour
      review moves a catch to the landing rather than losing it. The retrospective's escape rate by
      panel (`chosen` against `light` and `full`) is the measure: a rise is the case for setting
      `[light] reviewers`, which makes nothing skippable.

    `/sdlc:retro` counts how often this holds, as `Landing catches: k of n factory-reviewed changes`,
    so the next change to these defaults can be decided from a window of runs.
    879:  `[ui] paths`: never security, and each is told the answer and those paths. The run's whole list
    1329:**The UI and UX reviewers** run only in a repo that declares a front end (`[ui]`, below), and only
    1332:the dev server `[ui]` names on a free port (on a new one, up to three tries, when another process
    1742:[ui]                                       # a front end, read from the base branch; unset, no
    1755:`[land]`, `[autopilot]` and `[ui]` are read from the base branch's copy of the file, never a
    1787:gate; two more a round with `[ui]` set), and the build skill shows the number before you approve
    2007:and never under autopilot, `_run_setup()`, and `shots`, which starts `[ui] serve` and runs
    2008:`[ui] shoot` for a UI reviewer's screenshots, `shots()`, and `land-check`, which runs the base
    2020:review reads, from `[ui]`'s own commands (`shots`, which `agent` runs first); the changes ready
    2235:- **The base branch's `[ui]` and the screenshot sets** under `.sdlc/reports/shots/<change>/`, for

### Call 123

Command:
    sed -n 325,345p plugins/factory/README.md; sed -n 1325,1345p plugins/factory/README.md; sed -n 1740,1756p plugins/factory/README.md; sed -n 2230,2240p plugins/factory/README.md; grep -n "behaviour" plugins/factory/README.md | sed -n 1,60p | grep -i "landing\|land " 
Exit: 0
Stages: 0 0 0
Output:
    # fixture = "fixtures/demo"                # data in the checkout serve is given, as {fixture}
    ```

    `reviewers`, `[light]`, `mode`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[effort]`,
    `[land]`, `[autopilot]` and `[ui]` are read from the base branch's copy of the file, never a
    change's own, so a change can't narrow its own review panel at either depth, widen what its agents
      still holds (on GitHub issues, its issue still holds them, so none is put back). The factory's
      `spike --end` appends its section to the filed ones, never rewriting what is there.
    - **A change's spike rows**, `runs/spike.jsonl` on its branch, which close reads through
      `run_records.spike_rows()` into `Sdlc-Spike`'s seed keys (584); and `sdlc.py branch-figures`,
      which `spike --end` runs for a row's figures, so transcripts are read by `metrics.py` alone.
    - **The base branch's `[ui]` and the screenshot sets** under `.sdlc/reports/shots/<change>/`, for
      ship's UI review (`_ui_at()`, `_current_shots()`).
    - **Its skill folders' names and `factory.py`'s `@command` names**, as text, for the
      retrospective's `surface` (`COMMAND_RE`).

    ## License
    1390:                                likewise for the behaviour check's and the landing's replies,
    1971:- **The behaviour reviewer joins the light depth**, since 125's miss was its own: the landing runs
    1984:  wrote, and the landing still runs behaviour on every change, so a skipped build-round behaviour

### Call 124

Command:
    grep -n "behaviour" plugins/factory/README.md | head -40
Exit: 0
Stages: 0 0
Output:
    877:  round is reviewed by the code, test and behaviour reviewers, the docs reviewer when the paths
    947:  a resolver report and a behaviour check each end with `## Evidence` saying in prose what was run
    951:  shows its session ran nothing (`evidence_problems()`): a behaviour check's latest run, or any of
    969:  Unless you set `[light] reviewers` yourself, the light rounds add the behaviour reviewer at
    972:  a Tier 1's light rounds run the code and behaviour reviewers. The tier picks the reviewers,
    1257:a reviewer's or the behaviour check's reply, `verified.md`. A finding is read with its continued
    1280:| `reviewer-behaviour` | runs the spec's end-to-end path on a gated build; reads `checks.md`, never runs it | no |
    1389:                                build/round-<N>.behaviour.evidence.md and build/land-<n>…
    1390:                                likewise for the behaviour check's and the landing's replies,
    1652:reviewers = ["code", "security", "test", "behaviour"]   # the full depth: which reviewers run
    1659:reviewers = ["code"]                       # unset, "behaviour" is added, and "test" for a Tier 2,
    1967:| 125 | 1 | 1 | code on haiku | behaviour: "no gate configured" said when no base branch was read | the behaviour reviewer, absent from the light depth |
    1971:- **The behaviour reviewer joins the light depth**, since 125's miss was its own: the landing runs
    1982:  window's largest cost after the builder (2026-12-24: behaviour 103 runs, test 63 at Tier 2),
    1984:  wrote, and the landing still runs behaviour on every change, so a skipped build-round behaviour

### Call 125

Command:
    grep -n "landing review\|reviewed again\|rebased change\|after the rebase\|the rebase" plugins/factory/README.md | head -20; sed -n 870,885p plugins/factory/README.md
Exit: 0
Output:
    400:  it, and a rebased change runs its acceptance checks again, by the loop itself: unattended only
    937:  approved spec. Round P is gated, reviewed against the spec and decided like any, its round limit
    1028:and a change its landing review kept changes in, or that carries a fix from an earlier landing,
    1968:| 129 | 2 | 1 | code, test on sonnet | test: no test for a rule the landing's rebase added | none: the code it named came with the rebase |
      again word for word any still true, and a role's nits are filed from its last round only: one
      a later round of its review doesn't raise again is taken as fixed (or as reworded, when a later
      nit names its path), whatever its weights. Of what is left, an `S` or `M` of `med` value is
      filed at landing, five a change at most, and one of `low` value is only recorded.
    - **An answer's round reads what the answer changed.** When `agent --task decided` writes a
      round's report itself, it records `build/round-<N>.answered.md` (each answer's id and the
      report's hash, vouched by the records ledger), and adds to it for each answer after. Such a
      round is reviewed by the code, test and behaviour reviewers, the docs reviewer when the paths
      the answer changed since round `N-1`'s snapshot call it in, and the UI reviewers when they touch
      `[ui] paths`: never security, and each is told the answer and those paths. The run's whole list
      returns, its `why` in `verdicts`' `answered`, whenever the record is missing, unvouched or no
      longer matches the report (a gate fix or a mend added to it), a snapshot is missing, round
      `N-1` isn't settled in this run or kept a change, the delta touches a `[review] sensitive`
      path, it changes more than `ANSWER_DELTA_PATHS` (5) paths, or no reviewer is left. A restart's
      round, a fresh build, is always reviewed in full. The run's depth and rounds never change.
    - **At the cap, step back.** When the rounds run out with changes still kept, the approver must

### Call 126

Command:
    sed -n 280,300p plugins/factory/README.md; grep -n "behaviour check\b\|its behaviour check\|the behaviour reviewer reads" plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
      (its way on `/sdlc-factory:land <NNN>`, which shows the result and asks; the rest lands) and
      brings each far-behind change up to date, then the acceptance checks `--begin` names as still to
      run on the tree that will be committed (one not already passed on the build as it stands, the
      build's `precheck`, or a far-behind change's, whose bring-up moved it), each behind its own
      prompt, so each check runs once before the commit, then
      starts `factory.py train --run` in the background and ends its turn: the loop takes every
      step itself and starts the landing's agents, patches in place a change the gate found at fault
      or whose landing review kept changes, as your yes approved, runs each change's acceptance checks
      again as stacked while its `checks.md` is the
      one your yes covered (told the commit below the change's own as `SDLC_BASE`), runs the base
      branch's `[commands] build` once at the tip when a change
      calls for it (a path its `build_when` matches, or a `[review] sensitive` one, as `/sdlc:ship`
      does by hand), reusing an earlier landing's green build instead when the tip differs from it
      only by paths (a patch round's, amended in) that `build_when` and `[review] sensitive` both miss, on the same
      base commit with the same changes in the same order (its build record says `build: reused from
      land-<n>`, and the loop's output says so), and stops only where you're needed (any other ejection, a train stop, a red
    947:  a resolver report and a behaviour check each end with `## Evidence` saying in prose what was run
    951:  shows its session ran nothing (`evidence_problems()`): a behaviour check's latest run, or any of
    1257:a reviewer's or the behaviour check's reply, `verified.md`. A finding is read with its continued
    1390:                                likewise for the behaviour check's and the landing's replies,

### Call 127

Command:
    git grep -n 'for a Tier 2\|test reviewer at Tier 2\|test reviewer for a Tier 2\|Tier 2.s add the test\|reviewed by what it changes\|reviewers by kind\|by what it changes' -- ':!*.sdlc/work/*' | grep -v "^tests/" | head -20
Exit: 0
Stages: 0 0 0
Output:
    README.md:113:2. **`/sdlc:spec`**, for a Tier 2 change only: numbered, checkable requirements, the design and
    README.md:211:  `yes, by hand` (plan mode for a Tier 1, `/sdlc:spec` for a Tier 2, the session moving into the
    docs/FEATURES.md:134:- **`stage: build`**: the code is being written, to `plan.md` for a Tier 2 built by hand. Specified: `guide/process.md`. Depends on: `plan.md`.
    docs/REFERENCE.md:1710:and `approve its spec` for a Tier 2 at `plan` whose `spec.md` is written but whose stage never
    docs/REFERENCE.md:1873:builder patches it, its gate and its reviewers by what it changes run together, and the done round
    plugins/factory/README.md:85:and for a Tier 2 through `write-spec` and `stage design`. It then runs `hold <NNN> --on <numbers>
    plugins/factory/README.md:337:  its reviewers by what it changes run together, its arbiter weighs what they ask, and `land
    plugins/factory/README.md:970:  either tier, the check every landing runs first, and a Tier 2's add the test reviewer too, which
    plugins/factory/README.md:1072:| `check` | a train's round alone: `gate --patch` and each of its reviewers by kind (`agent --task patch-review`), started together, each reply counted for the build its session read and only as `agent` wrote
    plugins/factory/README.md:1659:reviewers = ["code"]                       # unset, "behaviour" is added, and "test" for a Tier 2,
    plugins/factory/agents/builder.md:24:The change folder `.sdlc/work/NNN-slug/`: `intent.md` always, `spec.md` for a Tier 2 change (its
    plugins/factory/scripts/factory.py:8443:            f"write-spec is for a Tier 2 change at stage: plan, not tier {meta.get('tier')} at "
    plugins/factory/scripts/factory.py:14612:    the spec draft's `## Requirements` for a Tier 2, each id matched whole, as `named_nits()`
    plugins/factory/scripts/factory.py:14627:    `## Approach` for a Tier 1, the spec draft's `## Requirements` for a Tier 2."""
    plugins/factory/scripts/holding.py:16:approved the run (303), `APPROVES:` (`build`, or `spec` for a Tier 2 at `stage: plan`), `RUN:` (the
    plugins/factory/scripts/holding.py:826:    `APPROVES:` (`build`, or `spec` for a Tier 2 at `stage: plan`, whose spec-writer alone it
    plugins/factory/scripts/holding.py:865:            f"--approves spec is for a Tier 2 at stage: plan, whose spec is drafted once the hold "
    plugins/factory/scripts/landing.py:1996:    "gated and, beside its gate, reviewed by what it changes; the train stopping for you on a "
    plugins/factory/scripts/landing.py:2001:    "rounds a change, each reviewed by what it changes; the train stopping for you on a fourth "
    plugins/factory/scripts/tuning.py:12:`[light] reviewers` adds the behaviour reviewer, and the test reviewer at Tier 2.

### Call 128

Command:
    git grep -n "after every rebase\|behaviour on every change\|behaviour alone after\|behaviour reviewer alone\|a Tier 2.s light\|light rounds add" -- ':!.sdlc/work/*' | head -20; sed -n 1865,1880p docs/REFERENCE.md
Exit: 0
Output:
    plugins/factory/README.md:969:  Unless you set `[light] reviewers` yourself, the light rounds add the behaviour reviewer at
    plugins/factory/README.md:1972:  it after every rebase, so in a build round its catch costs a rework, not a change shipped by
    plugins/factory/README.md:1984:  wrote, and the landing still runs behaviour on every change, so a skipped build-round behaviour
    plugins/factory/scripts/landing.py:4250:    `review` for the `missing` reviewers (behaviour alone after a clean rebase, every reviewer at
    (`landing stopped at <step>`), its reasons in the drawer's Yours section, and names the way
    on: fix what it names, then `/sdlc-factory:land`, or by hand `/sdlc:ship` before its commit and
    `/sdlc:close` after; a change `train --begin` left out, whose branch is behind, names instead the
    stop's own reason and way on, then `/sdlc-factory:land`. After the landing's yes no session acts on it: `factory.py train --run`,
    started in the background by `/sdlc-factory:land`, takes each step itself and lands the batch. The
    train patches in place: the landing's scripts never edit code, but under the person's yes, or an
    auto batch's, a change the gate found at fault, or whose landing review kept changes, keeps its
    place, and the train opens a patch round on it (`build/patch-<k>.ask.md`, `OPENED-BY: train`): its
    builder patches it, its gate and its reviewers by what it changes run together, and the done round
    is amended into its landing commit before the train moves on; the tip is gated again. Up to 3
    rounds a change; a fourth, a loop (the same failure again, a finding kept again, a round undoing
    another) or a round that changes the terms the landing showed stops the train for the person, an
    ejection with `cause` `patch`. Two changes the marshal's `FAULT` proves at fault in one red are
    patched side by side in paired rounds (`build/patch-<k>.ask.md`'s `PAIRED-ABOVE:` and
    `PAIRED-BELOW:`), the tip gated once after both; an upper round sharing a path with the lower's is
    set aside (`build/patch-<k>.aside.md`) and runs again. A put-back keeps the rounds' code. Autopilot's train ejects a

### Call 129

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path); t = p.read_text()
        for old, new in pairs:
            assert t.count(old) == 1, (path, old)
            t = t.replace(old, new)
        p.write_text(t)

    edit("plugins/factory/README.md", [
    ('''  Unless you set `[light] reviewers` yourself, the light rounds add the behaviour reviewer at
      either tier, the check every landing runs first, and a Tier 2's add the test reviewer too, which
      reads the tests against the spec's numbered requirements, each only when the full depth runs it:
      a Tier 1's light rounds run the code and behaviour reviewers. The tier picks the reviewers,
      never the depth.''',
    '''  Unless you set `[light] reviewers` yourself, the light rounds add the behaviour reviewer at
      either tier, the check a light change's landing runs again, only when the full depth runs it:
      a light round runs the code and behaviour reviewers, and the light depth runs no test reviewer
      at either tier, since it caught nothing there (651). The tier never picks the depth.'''),
    ('''branch's `round_check` gates the round's own paths, the run's full-depth reviewers read its diff
    only when it touches a `[review] sensitive` path or passes `[patch] review_lines`, and''',
    '''branch's `round_check` gates the round's own paths, and its diff is reviewed only when it touches
    a `[review] sensitive` path or passes `[patch] review_lines`, by the reviewers that raised what it
    builds (each kept line's role, and the role whose line each answer answers), or the run's full
    panel when none did (your words alone, a carried fix, a builder's or an approver's question); a
    round that changes nothing outside the change folders is never reviewed (651). Then'''),
    ('''  its reviewers by what it changes run together, its arbiter weighs what they ask, and `land''',
    '''  the reviewers whose kept lines it builds (and the docs reviewer where it joins; none on a round
      that answers a red alone, or changes no code, 651) run together, its arbiter weighs what they
      ask, and `land'''),
    ('''| `check` | a train's round alone: `gate --patch` and each of its reviewers by kind (`agent --task patch-review`), started together,''',
    '''| `check` | a train's round alone: `gate --patch` and each of its reviewers, the roles whose kept lines it builds (`agent --task patch-review`), started together,'''),
    ('''reviewers = ["code"]                       # unset, "behaviour" is added, and "test" for a Tier 2,
    rounds = 2                                 # each when the full depth has it, and the run's first
                                               # builder report may skip either, with a reason; set,
                                               # it is used as written at either tier, its whole list
                                               # the floor, so nothing is skipped''',
    '''reviewers = ["code"]                       # unset, "behaviour" is added when the full depth
    rounds = 2                                 # has it, and the run's first builder report may skip
                                               # it, with a reason; set, it is used as written at
                                               # either tier, its whole list the floor, so nothing is
                                               # skipped'''),
    ('''- **The behaviour reviewer joins the light depth**, since 125's miss was its own: the landing runs
      it after every rebase, so in a build round its catch costs a rework, not a change shipped by
      hand.''',
    '''- **The behaviour reviewer joins the light depth**, since 125's miss was its own: the landing runs
      it after a rebase, so in a build round its catch costs a rework, not a change shipped by hand.
    - **The landing's behaviour review runs only where it can catch something** (651): after every
      rebase, but where a full-depth behaviour review passed the run's last round, no patch round is
      done and the gate is green on its first run, no red at landing before it. Its one catch in 81
      landing rounds (556–644) came on a light change, which keeps it; `land-verdicts` names the
      review left out, and why, and the landing question and the board say so.
    - **The light depth runs no test reviewer** (651): it caught nothing there in the window, and its
      one catch came at the full depth.'''),
    ('''  wrote, and the landing still runs behaviour on every change, so a skipped build-round behaviour
      review moves a catch to the landing rather than losing it.''',
    '''  wrote, and the landing still runs behaviour on every light change, so a skipped build-round
      behaviour review moves a catch to the landing rather than losing it.'''),
    ('''under `.sdlc/reports/shots/<change>/round-<N>/<role>/` with a `shots.json` of what ran, a folder
    that ignores itself, so none is committed. Each reviewer has its own folder, fixture copy and
    server, so a round's two start together.''',
    '''under `.sdlc/reports/shots/<change>/round-<N>/<role>/` with a `shots.json` of what ran, a folder
    that ignores itself, so none is committed. Each reviewer has its own folder, fixture copy and
    server, so a round's two start together. **A review whose page didn't change is left out** (651):
    when a change's intent or spec names a path under `[ui] paths`, its first build session first
    shoots a base set, once, of every page at every width while its worktree still is the base, under
    `.sdlc/reports/shots/<change>/base/` (a failed shot is only its record's, never the builder's
    stop); a build round's ui or ux review whose screenshots match the base's on every page and width,
    byte for byte, then starts no session, and `agent` writes the vouched
    `build/round-<N>.left-out.md` instead, which `verdicts`, the board's review step and the landing
    question name with its reason. Any byte that differs, a base set missing or failed, and a landing
    round's review run as before.'''),
    ('''- **The base branch's `[ui]` and the screenshot sets** under `.sdlc/reports/shots/<change>/`, for
      ship's UI review (`_ui_at()`, `_current_shots()`).''',
    '''- **The base branch's `[ui]` and the screenshot sets** under `.sdlc/reports/shots/<change>/`, for
      ship's UI review (`_ui_at()`, `_current_shots()`), never the base set in its `base/` folder,
      whose layout no `<label>/<role>/shots.json` glob matches.'''),
    ])

    edit("docs/REFERENCE.md", [('''builder patches it, its gate and its reviewers by what it changes run together, and the done round''',
    '''builder patches it, its gate and the reviewers whose kept lines it builds run together, and the done round''')])

    edit("plugins/factory/scripts/tuning.py", [('''`[light] reviewers` adds the behaviour reviewer, and the test reviewer at Tier 2.''',
    '''`[light] reviewers` adds the behaviour reviewer, at either tier.''')])

    edit("plugins/factory/scripts/landing.py", [
    ('''    "landing review keeps changes patched in place too; up to {n} patch rounds a change, each "
        "gated and, beside its gate, reviewed by what it changes; the train stopping for you on a "
        "fourth round, a loop, or a patch that changes these terms"''',
    '''    "landing review keeps changes patched in place too; up to {n} patch rounds a change, each "
        "gated and, beside its gate, reviewed by the reviewers that raised what it builds (none for "
        "one that answers a red alone or changes no code); the train stopping for you on a fourth "
        "round, a loop, or a patch that changes these terms"'''),
    ('''    "rounds a change, each reviewed by what it changes; the train stopping for you on a fourth "
        "round, a loop, or a patch that changes these terms"''',
    '''    "rounds a change, each reviewed by the reviewers that raised what it builds (none for one "
        "that changes no code); the train stopping for you on a fourth round, a loop, or a patch "
        "that changes these terms"'''),
    ])

    edit("plugins/factory/skills/build/SKILL.md", [('''> changes, when the diff touches no sensitive path), and, on a diff touching <ui paths>, the ui and
    > ux reviewers, which start <serve>, an arbiter weighs each round's findings, the approver decides,''',
    '''> changes, when the diff touches no sensitive path), and, on a diff touching <ui paths>, the ui and
    > ux reviewers, which start <serve>, each left out of a round whose screenshots match the base's,
    > an arbiter weighs each round's findings, the approver decides,''')])

    edit("tests/test_skills.py", [('''        "<ui paths>, the ui and ux reviewers, which start <serve>, an arbiter weighs each "''',
    '''        "<ui paths>, the ui and ux reviewers, which start <serve>, each left out of a round "
            "whose screenshots match the base's, an arbiter weighs each "''')])
    EOF
    sed -n 80,95p plugins/factory/scripts/tuning.py
Exit: 0
Output:
        "patch.review_lines", "land.auto", "land.behind", "land.probe", "ui.serve", "ui.paths",
        "ui.shoot", "ui.pages", "ui.widths", "autopilot.enabled", "autopilot.guards",
        "autopilot.debt", "autopilot.risk", "autopilot.debt_weights.*", "autopilot.risk_weights.*",
    )  # fmt: skip
    FULL_DEPTH_NOTE = (
        "the base branch's [review] sensitive is empty, so every run reviews at the full depth and "
        "[light] is never used"
    )
    LIGHT_UNSET_NOTE = (
        "unset, so the light depth adds the behaviour reviewer, and the test reviewer at Tier 2, "
        "each where the full depth runs it"
    )
    ESCAPES_FIGURE = "escapes each reviewer let through"
    ESCAPES_WHY = "no run record holds them: run /sdlc-factory:eval to replay the reviewers on them"
    NO_CLOSE = "no change has closed here yet"
    NO_BASE = "no base branch: set [git] base in .sdlc/config.toml"

### Call 130

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/tuning.py"); t = p.read_text()
    old = '''    "unset, so the light depth adds the behaviour reviewer, and the test reviewer at Tier 2, "
        "each where the full depth runs it"'''
    new = '''    "unset, so the light depth adds the behaviour reviewer where the full depth runs it"'''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new))
    EOF
    git grep -n "LIGHT_UNSET_NOTE\|test reviewer at Tier 2" -- tests plugins | head; cat /tmp/651-train.log | grep -E "^FAILED|passed|failed"
Exit: 0
Output:
    plugins/factory/scripts/tuning.py:88:LIGHT_UNSET_NOTE = (
    plugins/factory/scripts/tuning.py:222:        notes.setdefault("light.reviewers", []).append(LIGHT_UNSET_NOTE)
    tests/test_factory_tune.py:532:    assert tuning.LIGHT_UNSET_NOTE in found["light.reviewers"]
    tests/test_factory_tune.py:536:    assert notes() == {"light.reviewers": tuning.LIGHT_UNSET_NOTE}

### Call 131

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/651-reviews-run-where-they-catch/checks.md")
    t = p.read_text()
    start = t.index("```sh\n") + len("```sh\n")
    end = t.index("```", start)
    block = '''for file in plugins/factory/README.md plugins/factory/scripts/tuning.py; do
      text=$(tr -s '[:space:]' ' ' < "$file")
      for gone in "a Tier 2's add the test reviewer too" 'and "test" for a Tier 2' \\
        "the run's full-depth reviewers read its diff" "the test reviewer at Tier 2"; do
        if printf '%s' "$text" | grep -qF "$gone"; then
          echo "$file still says: $gone" >&2
          exit 1
        fi
      done
    done
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF "screenshots match the base's"
    '''
    p.write_text(t[:start] + block + t[end:])
    EOF
    sh -ec "$(sed -n '/^```sh$/,/^```$/p' .sdlc/work/651-reviews-run-where-they-catch/checks.md | sed '1d;$d')" && echo PASS
Exit: 0
Output:
    PASS

### Call 132

Command:
    for i in $(seq 60); do grep -qE "passed|failed" /tmp/651-train.log && break; sleep 10; done; grep -E "^FAILED|passed|failed" /tmp/651-train.log
Exit: 0
Output:
    FAILED tests/test_train.py::test_a_killed_round_resumes_from_its_records - As...
    FAILED tests/test_train.py::test_independent_faults_are_patched_together_and_gated_once
    FAILED tests/test_train.py::test_a_pair_ends_on_every_way_out[stop] - Asserti...
    FAILED tests/test_train.py::test_a_pair_ends_on_every_way_out[--stop] - Asser...
    4 failed, 491 passed, 1 skipped in 1248.03s (0:20:48)

### Call 133

Command:
    grep -E "^E  " /tmp/651-train.log | head -30; grep -n "def test_a_killed_round_resumes_from_its_records\|def test_independent_faults_are_patched_together\|def test_a_pair_ends_on_every_way_out" tests/test_train.py
Exit: 0
Output:
    E             train: gate reused from patch-1 on 002-bb
    E             train: review 002-bb
    E             train: close 001-aa
    E             train: close 002-bb
    E             {
    E               "landed": [
    E                 "001-aa",
    E                 "002-bb"
    E               ],
    E               "live": [],
    E               "moves": 0,
    E               "register_moves": 0,
    E               "gates": 3,
    E               "ungated": null,
    E               "ejected": [],
    E               "proposed": [],
    E               "joined": [],
    7419:def test_a_killed_round_resumes_from_its_records(tmp_path, capsys, monkeypatch) -> None:
    9473:def test_independent_faults_are_patched_together_and_gated_once(tmp_path, capsys) -> None:
    9779:def test_a_pair_ends_on_every_way_out(tmp_path, capsys, way) -> None:

### Call 134

Command:
    sed -n 7419,7470p tests/test_train.py; grep -n "^tests/test_train.py:[0-9]*: AssertionError\|test_train.py:[0-9]*: in test" /tmp/651-train.log | head
Exit: 0
Stages: 0 0
Output:
            loop.wait(30)
        folder = _folder(trees[1])
        assert factory.patch_state(trees[1], folder)["state"] == "running"
        code, out = _run(capsys, factory.train.cmd_train, root)
        assert (out["next"], out["change"], out.get("round")) == ("patch-check", name, 1), out
        code, out, _ = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True), out
        assert out["landed"] == [t.name for t in trees] and out["ejected"] == [], out
        own = _closes(root)[name]
        built = _git(root, "ls-tree", "-r", "--name-only", own, f".sdlc/work/{name}/build/")
        asks = [p for p in built.splitlines() if p.endswith(".ask.md") and "/patch-" in p]
        assert asks == [f".sdlc/work/{name}/build/patch-1.ask.md"], "no second round"
        builders = [c for c in calls() if c["agent"] == "builder"]
        assert len(builders) == 1, builders
        assert not (root / "bad.txt").exists()


    120:tests/test_train.py:7450: AssertionError
    180:tests/test_train.py:9791: AssertionError
    206:tests/test_train.py:9791: AssertionError

### Call 135

Command:
    grep -n "def fake_claude" -A40 tests/*.py | head -60; grep -rn "\"block\"" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    tests/train_driver.py-417-    bin_dir.mkdir(exist_ok=True)
    tests/train_driver.py-418-    (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
    tests/train_driver.py-419-    (bin_dir / "claude").chmod(0o755)
    tests/train_driver.py-420-    (tmp_path / "agents.json").write_text(json.dumps(plan or {}), encoding="utf-8")
    tests/train_driver.py-421-    log = tmp_path / "agents.jsonl"
    tests/train_driver.py-422-    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    tests/train_driver.py-423-    monkeypatch.setenv("TRAIN_AGENTS", str(tmp_path / "agents.json"))
    tests/train_driver.py-424-    monkeypatch.setenv("TRAIN_AGENTS_LOG", str(log))
    tests/train_driver.py-425-
    tests/train_driver.py-426-    def calls() -> list[dict]:
    tests/train_driver.py-427-        if not log.exists():
    tests/train_driver.py-428-            return []
    tests/train_driver.py-429-        return [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()]
    tests/train_driver.py-430-
    tests/train_driver.py-431-    return calls
    tests/test_train.py:3895:            f"{trees[1].name}:reviewer-behaviour": {"block": str(flag)},
    tests/test_train.py:7434:        f"{name}:reviewer-test": {"block": str(flag)},
    tests/train_driver.py:373:if entry.get("block"):
    tests/train_driver.py:374:    flag = Path(entry["block"])
    tests/train_driver.py:377:        Path(entry["block"] + ".started").write_text("started\\n", encoding="utf-8")

### Call 136

Command:
    sed -n 300,404p tests/train_driver.py; sed -n 3880,3900p tests/test_train.py; grep -n "\"once\"" tests/test_train.py | head -5
Exit: 0
Stages: 0 0
Output:
    @pytest.mark.real_processes
    def test_a_killed_train_run_resumes(tmp_path, capsys, monkeypatch) -> None:
        """147 R8: a loop killed while a stand-in reviewer blocks leaves state a second `train --run`
        resumes from: every change closed once, and no branch carries another change's commit.
        147 R1: that `train --run`, its agents stood in for by a fake `claude`, ends `done` with three
        `Close` commits on the base branch's first-parent line, in order, gated once."""
        root, trees = _three(tmp_path, check="true")
        flag = tmp_path / "blocked"
        calls = fake_claude(
            tmp_path,
            monkeypatch,
            {
                f"{trees[1].name}:reviewer-behaviour": {"block": str(flag)},
            },
        )
        _begin(root, capsys)
        loop = subprocess.Popen(
            [sys.executable, str(SCRIPT), "train", "--run"],
    6746:    assert _git(root, "log", "-1", "--format=%B") == after, "once"
    8584:    assert [s for s in steps if s[2] == "resolution"] == [steps[at]], "once"

### Call 137

Command:
    grep -n "def _run_check" -A60 plugins/factory/scripts/factory.py | grep -n "Popen\|start_new_session\|group\|process_group" | head
Exit: 0
Stages: 0 0 0
Output:
    14:7480-    git hook it fires, may move a ref (326). It runs in a process group of its own, which a timeout
    19:7485-    proc = subprocess.Popen(
    21:7487-        stdin=subprocess.DEVNULL, env={**child_env(cpus), **(extra or {})}, **_own_group(),

### Call 138

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/train_driver.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''    `sleep`, seconds; `run`, a command (an argv) to run before it replies; `block`, a flag file:
        the first call writes it and `<flag>.started`, then waits for good; `once`, the entry used''',
    '''    `sleep`, seconds; `run`, a command (an argv) to run before it replies; `block`, a flag file:
        the first call writes it and `<flag>.started`, then waits for good, or the `block_call`th call
        (1-based, counting the agent's finished calls in that worktree) when set; `replies`, a reply
        for each finished call before it, the last for every later one; `once`, the entry used''')
    rep('''if entry.get("block"):
        flag = Path(entry["block"])
        if not flag.exists():''', '''done = sum(c["agent"] == agent and c["change"] == cwd.name for c in calls)
    if entry.get("replies"):
        entry = {**entry, "reply": entry["replies"][min(done, len(entry["replies"]) - 1)]}
    if entry.get("block") and done + 1 >= entry.get("block_call", 1):
        flag = Path(entry["block"])
        if not flag.exists():''')
    p.write_text(t)

    p = Path("tests/test_train.py"); t = p.read_text()
    rep('''def test_a_killed_round_resumes_from_its_records(tmp_path, capsys, monkeypatch) -> None:
        """581 R14: a `train --run` killed with its process group while a train round's reviewer
        blocks, after the round's builder reported, resumes from the round's records: the second run
        takes the round's next step, opens no second round and calls the builder no second time, and
        the batch lands whole."""
        root = _repo(tmp_path, "test ! -f bad.txt")
        trees = [_ready(root, "aa", {"aa.txt": "aa\\n"}),
                 _ready(root, "bb", {"bb.txt": "bb\\n", "bad.txt": "bad\\n"})]  # fmt: skip
        name = trees[1].name
        # The build's builder session, which a patch round resumes, as a factory run leaves it.
        (_folder(trees[1]) / "runs").mkdir(exist_ok=True)
        (_folder(trees[1]) / "runs" / "builder.sessions").write_text("s-b\\n", encoding="utf-8")
        flag = tmp_path / "blocked"
        calls = fake_claude(tmp_path, monkeypatch, {
            f"{name}:builder": {"run": ["rm", "-f", "bad.txt"], "reply": FIXED_REPORT},
            f"{name}:reviewer-test": {"block": str(flag)},
        })  # fmt: skip''',
    '''def test_a_killed_round_resumes_from_its_records(tmp_path, capsys, monkeypatch) -> None:
        """581 R14: a `train --run` killed with its process group while a train round's reviewer
        blocks, after the round's builder reported, resumes from the round's records: the second run
        takes the round's next step, opens no second round and calls the builder no second time, and
        the batch lands whole. The round builds the line change 2's landing review kept, so its
        behaviour reviewer reads it (651 R6)."""
        root = _repo(tmp_path, "true")
        trees = [_ready(root, "aa", {"aa.txt": "aa\\n"}), _ready(root, "bb", {"bb.txt": "bb\\n"})]
        name = trees[1].name
        # The build's builder session, which a patch round resumes, as a factory run leaves it.
        (_folder(trees[1]) / "runs").mkdir(exist_ok=True)
        (_folder(trees[1]) / "runs" / "builder.sessions").write_text("s-b\\n", encoding="utf-8")
        flag = tmp_path / "blocked"
        asks = "VERDICT: CHANGES\\n- CHANGE: bb.txt:1: say more\\n\\n## Evidence\\n$ true\\nexit: 0\\n"
        passes = "VERDICT: PASS\\n\\n## Evidence\\n$ true\\nexit: 0\\n"
        calls = fake_claude(tmp_path, monkeypatch, {
            f"{name}:builder": {"write": {"bb.txt": "bb, and more\\n"}, "reply": FIXED_REPORT},
            f"{name}:reviewer-behaviour": {"replies": [asks, passes], "block": str(flag),
                                           "block_call": 2},
            f"{name}:arbiter": {"reply": "- KEPT: behaviour: bb.txt:1: say more\\n"},
        })  # fmt: skip''')
    rep('''    builders = [c for c in calls() if c["agent"] == "builder"]
        assert len(builders) == 1, builders
        assert not (root / "bad.txt").exists()
    ''', '''    builders = [c for c in calls() if c["agent"] == "builder"]
        assert len(builders) == 1, builders
        assert (root / "bb.txt").read_text(encoding="utf-8") == "bb, and more\\n"
    ''')
    p.write_text(t)
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_train.py::test_a_killed_round_resumes_from_its_records 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: train: marshal 001-aa
    E             train: marshal call 1 (plan) on 001-aa: no ruling, fell back: its reply holds no RULING: line that reads
    E             train: commit 001-aa
    E             train: commit 002-bb
    E             train: stack 002-bb
    E             train: gate 002-bb
    E             train: close 001-aa
    E             train: close 002-bb
    E             {
    E               "landed": [
    E                 "001-aa",
    E                 "002-bb"
    E               ],
    E               "live": [],
    E               "moves": 0,
    E               "register_moves": 0,
    E               "gates": 1,
    E               "ungated": null,
    E               "ejected": [],
    E               "proposed": [],

### Call 139

Command:
    grep -n "^def _ready" -A40 tests/test_train.py | head -50
Exit: 0
Stages: 0 0
Output:
    868-            f"# {tree.name} — spec\n\n## Requirements\n\n1. R1. It does what {slug} says.\n",
    869-            encoding="utf-8",
    870-            newline="\n",
    871-        )
    872-        (folder / "plan.md").write_text(
    873-            "# plan\n\n## Files to change\n\n- README.md\n", "utf-8", newline="\n"
    874-        )
    875-    (folder / "decision.md").write_text(
    876-        "DECISION: READY\n\nIt does what it says.\n\n- IMPACT: minor — a test change\n",
    877-        encoding="utf-8",
    878-        newline="\n",
    879-    )
    880-    for path, content in edit.items():
    881-        (tree / path).parent.mkdir(parents=True, exist_ok=True)
    882-        (tree / path).write_text(content, encoding="utf-8", newline="\n")
    883-    for path in gone:
    884-        (tree / path).unlink()
    885-    if not reported:
    886-        return tree
    887-    (folder / "build").mkdir()

### Call 140

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py"); t = p.read_text()
    old = '''    trees = [_ready(root, "aa", {"aa.txt": "aa\\n"}), _ready(root, "bb", {"bb.txt": "bb\\n"})]
        name = trees[1].name
    '''
    new = '''    trees = [_ready(root, "aa", {"aa.txt": "aa\\n"}), _ready(root, "bb", {"bb.txt": "bb\\n"})]
        name = trees[1].name
        # No behaviour reply in its last round, so its landing round runs one (651 R1).
        (_folder(trees[1]) / "reviews" / "round-1" / "behaviour.md").unlink()
    '''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new))
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_train.py::test_a_killed_round_resumes_from_its_records 2>&1 | grep -E "^E  |passed|failed" | head -30
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 13.73s

### Call 141

Command:
    sed -n 9473,9560p tests/test_train.py; sed -n 9779,9800p tests/test_train.py; awk '/test_independent_faults_are_patched_together_and_gated_once/,0' /tmp/651-train.log | grep -E "^E  |test_train.py:[0-9]+" | head -12
Exit: 0
Stages: 0 0 0
Output:
        _paired_at(root, capsys)
        at = "patch-build" if way in ("eject", "put back") else "patch-check"
        readings = drive_train(factory, root, capsys, builder=_raising if way == "stop" else _own_fix,
                               until=lambda r: r["next"] == at)  # fmt: skip
        assert readings[-1].get("with"), readings[-1]
        if way == "stop":
            after = drive_train(factory, root, capsys, builder=_raising,
                                until=lambda r: r["next"] == "eject")  # fmt: skip
    E       ValueError: ('patch-arbitrate', '003-cc') is not in list
    tests/test_train.py:9496: ValueError
    E       AssertionError: {'under_way': True, 'next': 'patch-check', 'change': '001-aa', 'worktree': '<tmp>/pytest-of-<user>/pytest-3143/test_a_pair_ends_on_every_way_0/host/.claude/worktr
    E       assert None
    E        +  where None = <built-in method get of dict object at 0x10b8f09c0>('with')
    E        +    where <built-in method get of dict object at 0x10b8f09c0> = {'under_way': True, 'next': 'patch-check', 'change': '001-aa', 'worktree': '<tmp>/pytest-of-<user>/pytest-3143/t
    tests/test_train.py:9791: AssertionError
    E       AssertionError: {'under_way': True, 'next': 'patch-check', 'change': '001-aa', 'worktree': '<tmp>/pytest-of-<user>/pytest-3143/test_a_pair_ends_on_every_way_3/host/.claude/worktr
    E       assert None
    E        +  where None = <built-in method get of dict object at 0x10bdd3540>('with')
    E        +    where <built-in method get of dict object at 0x10bdd3540> = {'under_way': True, 'next': 'patch-check', 'change': '001-aa', 'worktree': '<tmp>/pytest-of-<user>/pytest-3143/t
    tests/test_train.py:9791: AssertionError

### Call 142

Command:
    sed -n 9800,9870p tests/test_train.py; grep -n "def _raising\|def _own_fix\|def _paired_at\|def _two_faults" -A14 tests/test_train.py | head -70
Exit: 0
Stages: 0 0
Output:
    9279-@pytest.mark.portable
    9280-def test_a_two_change_fault_proves_each_change_alone(monkeypatch) -> None:
    9281-    """614 R2, R19: each `EVIDENCE:` line of a two-change `FAULT` is given to the one named change
    9282-    it proves, by that change's own vouched reds or a path only it edits: both proven, the pair;
    --
    9773:def _raising(tree: Path, folder: Path, k: int, reading: dict) -> str:
    9774-    """The lower's builder fixes nothing and raises a decision, so its round stops; the upper
    9775-    fixes its own."""
    9776-    if tree.name == "001-aa":
    9777-        return (
    9778-            "Can't.\n\n- DECISION: [blocking] Keep bad-a.txt?\n\n## Evidence\n\n$ true\nexit: 0\n"
    9779-        )
    9780-    return _own_fix(tree, folder, k, reading)
    9781-
    9782-
    9783-@needs_uv
    9784-@pytest.mark.parametrize("way", ["stop", "eject", "put back", "--stop"])
    9785-def test_a_pair_ends_on_every_way_out(tmp_path, capsys, way) -> None:
    9786-    """614 R11: a round that stops leaves the other read alone, a done one amended first and the
    9787-    stop halting the train; a change ejected or put back leaves the other's round read alone, gated

### Call 143

Command:
    sed -n 9460,9510p tests/test_train.py; echo ----; sed -n 9785,9800p tests/test_train.py
Exit: 0
Output:
        assert not (root / "bad-a.txt").exists() and not (root / "bad-b.txt").exists()


    ----
    def test_a_pair_ends_on_every_way_out(tmp_path, capsys, way) -> None:
        """614 R11: a round that stops leaves the other read alone, a done one amended first and the
        stop halting the train; a change ejected or put back leaves the other's round read alone, gated
        at the tip if it was the upper; `train --stop` records each running round stopped. After any of
        these no reading names a `with` step or holds back a `patch-end`. An ejection is taken before
        the builders run, so neither round has edits to carry (634 covers a put-back that does)."""
        root, trees = _two_faults(tmp_path)
        names = [t.name for t in trees]
        _paired_at(root, capsys)
        at = "patch-build" if way in ("eject", "put back") else "patch-check"
        readings = drive_train(factory, root, capsys, builder=_raising if way == "stop" else _own_fix,
                               until=lambda r: r["next"] == at)  # fmt: skip
        assert readings[-1].get("with"), readings[-1]
        if way == "stop":
            after = drive_train(factory, root, capsys, builder=_raising,
                                until=lambda r: r["next"] == "eject")  # fmt: skip

### Call 144

Command:
    cat > /tmp/dbg651.py <<'EOF'
    import tests.test_train as t
    def test_dbg(tmp_path, capsys):
        root, trees = t._two_faults(tmp_path)
        names=[x.name for x in trees]
        t._paired_at(root, capsys)
        r = t.drive_train(t.factory, root, capsys, builder=t._own_fix, marshal=t._ruling())
        for x in r: print("STEP", x["next"], x.get("change"), bool(x.get("with")) and x["with"].get("next"), x["with"].get("change") if isinstance(x.get("with"),dict) else None)
        assert 0
    EOF
    cp /tmp/dbg651.py tests/test_dbg651.py && uv run --group dev pytest -q tests/test_dbg651.py -x 2>&1 | grep -E "STEP|passed|failed|Error" | head -40; rm tests/test_dbg651.py
Exit: 0
Output:
    ImportError while importing test module '<path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch/tests/test_dbg651.py'.
    E   ModuleNotFoundError: No module named 'tests'

### Call 145

Command:
    sed -i '' 's/^import tests.test_train as t/import test_train as t/' /tmp/dbg651.py && cp /tmp/dbg651.py tests/test_dbg651.py && uv run --group dev pytest -q tests/test_dbg651.py -x 2>&1 | grep -E "STEP|passed|failed|Error" | head -40; rm tests/test_dbg651.py
Exit: 0
Output:
    >       for x in r: print("STEP", x["next"], x.get("change"), bool(x.get("with")) and x["with"].get("next"), x["with"].get("change") if isinstance(x.get("with"),dict) else None)
    E       AttributeError: 'str' object has no attribute 'get'
    tests/test_dbg651.py:7: AttributeError
    FAILED tests/test_dbg651.py::test_dbg - AttributeError: 'str' object has no a...
    1 failed in 12.69s

### Call 146

Command:
    sed -i '' 's/^    for x in r: .*/    for x in r: print("STEP", x["next"], x.get("change"), repr(x.get("with"))[:120])/' /tmp/dbg651.py && cp /tmp/dbg651.py tests/test_dbg651.py && uv run --group dev pytest -q tests/test_dbg651.py -x 2>&1 | grep -E "STEP|passed|failed|Error" | head -40; rm tests/test_dbg651.py
Exit: 0
Output:
            for x in r: print("STEP", x["next"], x.get("change"), repr(x.get("with"))[:120])
    tests/test_dbg651.py:8: AssertionError
    STEP patch 001-aa '003-cc'
    STEP patch-build 001-aa {'change': '003-cc', 'worktree': '<tmp>/pytest-of-<user>/pytest-31
    STEP patch-check 001-aa None
    STEP patch-end 001-aa None
    STEP patch-end 003-cc None
    STEP stack 002-bb None
    STEP stack 003-cc None
    STEP gate 003-cc None
    STEP review 003-cc None
    STEP close 001-aa None
    STEP close 002-bb None
    STEP close 003-cc None
    STEP done None None
    1 failed in 12.15s

### Call 147

Command:
    grep -n '"with"' plugins/factory/scripts/train.py | head -20
Exit: 0
Stages: 0 0
Output:
    1180:            need = {**need, "with": upper}
    1266:                if beside := step.get("with"):
    1380:            }, failure, gate.get("with"), bool(gate.get("rerun")))  # fmt: skip
    1653:        return {"change": lower, "step": {**step, "with": beside}}
    1775:    upper = need.get("with")
    1785:    plain = {k: v for k, v in need.items() if k != "with"}
    1804:    return factory.emit({**said[0], "with": said[1]})
    1996:                    "with": faults[1] if len(faults) == 2 else None}  # fmt: skip
    3730:    beside = reading.get("with")
    3732:        mine, stopped = _run_plan(main, {**reading, "with": None})
    3735:        theirs, stopped = _run_plan(main, {**reading, **beside, "with": None})

### Call 148

Command:
    sed -n 1615,1660p plugins/factory/scripts/train.py
Exit: 0
Output:
        (none when git couldn't compare them, a doubt); a stopped or stopping round, each read alone,
        the lower's first but that a done one beside it is amended first; once the lower is amended,
        the upper's. None when neither owes a step."""
        utree = trees[upper]
        other = _round_step(utree, utree / factory.work_rel(utree) / upper, state, cfg)
        mine, theirs = (step or {}).get("next"), (other or {}).get("next")

        def stopping(s: dict | None) -> bool:
            return bool(s) and (s["next"] == "eject" or _ends(s, "stop"))

        if mine in RUNNING_ROUND and theirs in RUNNING_ROUND:
            beside = {"change": upper, "worktree": str(utree), **other}
            return {"change": lower, "step": {**step, "with": beside}}
        if stopping(step) and _ends(other, "done"):
            return {"change": upper, "step": other}
        if stopping(step) or stopping(other):
            return {"change": lower, "step": step} if step else {"change": upper, "step": other}
        if _ends(step, "done") and theirs in RUNNING_ROUND:
            return {"change": upper, "step": other}
        if _ends(step, "done") and _ends(other, "done"):

### Call 149

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    """614 R5, R7: the two rounds take their steps side by side, the upper's under `with`; neither
        is amended until both are done (the lower, done, waits for the upper's arbiter), then the
        lower's `patch-end`, then the upper's, with no gate between; the changes above restack and the
        tip is gated once, green, and the batch lands."""
        root, trees = _two_faults(tmp_path)
        names = [t.name for t in trees]

        def review(folder: Path, k: int, role: str) -> None:
            asks = folder.name == names[2]
            text = verdict(factory, role, "CHANGES", ("cc.txt:1: say why",)) if asks else None
            reply = factory.patch_path(folder, k, "reviews") / f"{role}.md"
            reply.write_text(text or verdict(factory, role), encoding="utf-8")

        readings = _paired_at(root, capsys)
        readings += drive_train(factory, root, capsys, builder=_own_fix, marshal=_ruling(),
                                patch_review=review)  # fmt: skip
    '''
    new='''    """614 R5, R7: the two rounds take their steps side by side, the upper's under `with`; neither
        is amended until both are done, then the lower's `patch-end`, then the upper's, with no gate
        between; the changes above restack and the tip is gated once, green, and the batch lands.
        651 R7: each round answers a red and builds no kept line, so neither is reviewed."""
        root, trees = _two_faults(tmp_path)
        names = [t.name for t in trees]
        readings = _paired_at(root, capsys)
        readings += drive_train(factory, root, capsys, builder=_own_fix, marshal=_ruling())
    '''
    assert old in s; s=s.replace(old,new)
    old='''    assert steps.index(("patch-arbitrate", names[2])) < ends[0], ("none amended early", steps)
    '''
    new='''    reviewed = [s for s in steps if s[0] in ("patch-review", "patch-arbitrate")]
        assert reviewed == [], ("a red alone is reviewed by none", steps)
    '''
    assert old in s; s=s.replace(old,new)
    old='''    at = "patch-build" if way in ("eject", "put back") else "patch-check"
        readings = drive_train(factory, root, capsys, builder=_raising if way == "stop" else _own_fix,
                               until=lambda r: r["next"] == at)  # fmt: skip
    '''
    new='''    readings = drive_train(factory, root, capsys, builder=_raising if way == "stop" else _own_fix,
                               until=lambda r: r["next"] == "patch-build")  # fmt: skip
    '''
    assert old in s; s=s.replace(old,new)
    open(p,'w',newline='\\n').write(s)
    EOF
    grep -n "An ejection is taken before" tests/test_train.py
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 44, in <module>
    ValueError: illegal newline value: \n

### Call 150

Command:
    uv run --group dev pytest -q tests/test_train.py -k "independent_faults_are_patched or pair_ends_on_every_way_out" -p no:randomly 2>&1 | tail -15
Exit: 0
Stages: 5 0
Output:
    no tests ran in 0.01s

### Call 151

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    """614 R5, R7: the two rounds take their steps side by side, the upper's under `with`; neither
        is amended until both are done (the lower, done, waits for the upper's arbiter), then the
        lower's `patch-end`, then the upper's, with no gate between; the changes above restack and the
        tip is gated once, green, and the batch lands."""
        root, trees = _two_faults(tmp_path)
        names = [t.name for t in trees]

        def review(folder: Path, k: int, role: str) -> None:
            asks = folder.name == names[2]
            text = verdict(factory, role, "CHANGES", ("cc.txt:1: say why",)) if asks else None
            reply = factory.patch_path(folder, k, "reviews") / f"{role}.md"
            reply.write_text(text or verdict(factory, role), encoding="utf-8")

        readings = _paired_at(root, capsys)
        readings += drive_train(factory, root, capsys, builder=_own_fix, marshal=_ruling(),
                                patch_review=review)  # fmt: skip
    '''
    new='''    """614 R5, R7: the two rounds take their steps side by side, the upper's under `with`; neither
        is amended until both are done, then the lower's `patch-end`, then the upper's, with no gate
        between; the changes above restack and the tip is gated once, green, and the batch lands.
        651 R7: each round answers a red and builds no kept line, so neither is reviewed."""
        root, trees = _two_faults(tmp_path)
        names = [t.name for t in trees]
        readings = _paired_at(root, capsys)
        readings += drive_train(factory, root, capsys, builder=_own_fix, marshal=_ruling())
    '''
    assert old in s; s=s.replace(old,new)
    old='''    assert steps.index(("patch-arbitrate", names[2])) < ends[0], ("none amended early", steps)
    '''
    new='''    reviewed = [s for s in steps if s[0] in ("patch-review", "patch-arbitrate")]
        assert reviewed == [], ("a red alone is reviewed by none", steps)
    '''
    assert old in s; s=s.replace(old,new)
    old='''    at = "patch-build" if way in ("eject", "put back") else "patch-check"
        readings = drive_train(factory, root, capsys, builder=_raising if way == "stop" else _own_fix,
                               until=lambda r: r["next"] == at)  # fmt: skip
    '''
    new='''    readings = drive_train(factory, root, capsys, builder=_raising if way == "stop" else _own_fix,
                               until=lambda r: r["next"] == "patch-build")  # fmt: skip
    '''
    assert old in s; s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "independent_faults_are_patched or pair_ends_on_every_way_out" 2>&1 | tail -15
Exit: 0
Stages: 5 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 29, in <module>
    AssertionError

    no tests ran in 0.01s

### Call 152

Command:
    grep -n 'patch-arbitrate", names\[2\]' tests/test_train.py | cat -A | head; uv run --group dev pytest -q tests/test_train.py -k "pair_ends" --co 2>&1 | tail -5
Exit: 0
Stages: 5 0
Output:
    no tests collected in 0.01s

### Call 153

Command:
    wc -l tests/test_train.py; git diff --stat tests/test_train.py
Exit: 0
Output:
           0 tests/test_train.py
     tests/test_train.py | 10199 --------------------------------------------------
     1 file changed, 10199 deletions(-)

### Call 154

Command:
    python3 - <<'EOF'
    import json
    p='<home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-651-reviews-run-where-they-catch/7a3da204-1c4a-4948-8d06-49e98999227e.jsonl'
    n=0
    for line in open(p):
        try: d=json.loads(line)
        except: continue
        m=d.get('message') or {}
        c=m.get('content')
        if not isinstance(c,list): continue
        for b in c:
            if b.get('type')=='tool_use':
                i=b.get('input',{})
                s=json.dumps(i)
                if 'test_train.py' in s or 'train_driver' in s:
                    n+=1
                    print(n, b['name'], s[:200])
    EOF
Exit: 0
Output:
    24 Bash {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && grep -n \"^def _ready\" -A40 tests/test_train.py | head -50", "description": "Read test_tr
    25 Bash {"command": "python3 - <<'EOF'\nfrom pathlib import Path\np = Path(\"tests/test_train.py\"); t = p.read_text()\nold = '''    trees = [_ready(root, \"aa\", {\"aa.txt\": \"aa\\\\n\"}), _ready(root, \"bb
    26 Bash {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && python3 - <<'EOF'\nfrom pathlib import Path\np = Path(\"tests/test_train.py\"); t = p.read
    27 Bash {"command": "sed -n 9473,9560p tests/test_train.py; sed -n 9779,9800p tests/test_train.py; awk '/test_independent_faults_are_patched_together_and_gated_once/,0' /tmp/651-train.log | grep -E \"^E  |tes
    28 Bash {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && sed -n 9473,9560p tests/test_train.py; sed -n 9779,9800p tests/test_train.py; awk '/test_i
    29 Bash {"command": "sed -n 9800,9870p tests/test_train.py; grep -n \"def _raising\\|def _own_fix\\|def _paired_at\\|def _two_faults\" -A14 tests/test_train.py | head -70", "description": "Read the pair way-o
    30 Bash {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && sed -n 9800,9870p tests/test_train.py; grep -n \"def _raising\\|def _own_fix\\|def _paired
    31 Bash {"command": "sed -n 9460,9510p tests/test_train.py; echo ----; sed -n 9785,9800p tests/test_train.py", "description": "Read the two failing tests"}
    32 Bash {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && sed -n 9460,9510p tests/test_train.py; echo ----; sed -n 9785,9800p tests/test_train.py",
    33 Bash {"command": "python3 - <<'EOF'\np='tests/test_train.py'\ns=open(p).read()\nold='''    \"\"\"614 R5, R7: the two rounds take their steps side by side, the upper's under `with`; neither\n    is amended
    34 Bash {"command": "uv run --group dev pytest -q tests/test_train.py -k \"independent_faults_are_patched or pair_ends_on_every_way_out\" -p no:randomly 2>&1 | tail -15", "description": "Run the two updated t
    35 Bash {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && python3 - <<'EOF'\np='tests/test_train.py'\ns=open(p).read()\nold='''    \"\"\"614 R5, R7:
    36 Bash {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && uv run --group dev pytest -q tests/test_train.py -k \"independent_faults_are_patched or pa
    37 Bash {"command": "python3 - <<'EOF'\np='tests/test_train.py'\ns=open(p).read()\nold='''    \"\"\"614 R5, R7: the two rounds take their steps side by side, the upper's under `with`; neither\n    is amended
    38 Bash {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && python3 - <<'EOF'\np='tests/test_train.py'\ns=open(p).read()\nold='''    \"\"\"614 R5, R7:
    39 Bash {"command": "grep -n 'patch-arbitrate\", names\\[2\\]' tests/test_train.py | cat -A | head; uv run --group dev pytest -q tests/test_train.py -k \"pair_ends\" --co 2>&1 | tail -5", "description": "Chec
    40 Bash {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && grep -n 'patch-arbitrate\", names\\[2\\]' tests/test_train.py | cat -A | head; uv run --gr
    41 Bash {"command": "wc -l tests/test_train.py; git diff --stat tests/test_train.py", "description": "Check whether test_train.py was truncated"}
    42 Bash {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && wc -l tests/test_train.py; git diff --stat tests/test_train.py", "description": "Check whe
    43 Bash {"command": "python3 - <<'EOF'\nimport json\np='<home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-651-reviews-run-where-they-catch/7a3da204-1c4a-4948-8d06-49e

### Call 155

Command:
    python3 - <<'EOF'
    import json
    p='<home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-651-reviews-run-where-they-catch/7a3da204-1c4a-4948-8d06-49e98999227e.jsonl'
    n=0; out=[]
    for line in open(p):
        try: d=json.loads(line)
        except: continue
        m=d.get('message') or {}
        c=m.get('content')
        if not isinstance(c,list): continue
        for b in c:
            if b.get('type')=='tool_use':
                s=json.dumps(b.get('input',{}))
                if 'test_train.py' in s or 'train_driver' in s:
                    n+=1
                    if n in (6,12,26): out.append(b['input']['command'])
    for i,cmd in enumerate(out):
        open(f'/tmp/651-replay-{i}.sh','w').write(cmd)
        print('=====',i, len(cmd)); print(cmd[:3000])
    EOF
Exit: 0
Output:
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_patch_round.py -k kept_roles 2>&1 | tail -2; grep -n "def _red_middle\|def _fixing" -A3 tests/test_train.py | head
    ===== 2 831
    cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py"); t = p.read_text()
    old = '''    trees = [_ready(root, "aa", {"aa.txt": "aa\\n"}), _ready(root, "bb", {"bb.txt": "bb\\n"})]
        name = trees[1].name
    '''
    new = '''    trees = [_ready(root, "aa", {"aa.txt": "aa\\n"}), _ready(root, "bb", {"bb.txt": "bb\\n"})]
        name = trees[1].name
        # No behaviour reply in its last round, so its landing round runs one (651 R1).
        (_folder(trees[1]) / "reviews" / "round-1" / "behaviour.md").unlink()
    '''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new))
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_train.py::test_a_killed_round_resumes_from_its_records 2>&1 | grep -E "^E  |passed|failed" | head -30

### Call 156

Command:
    ls -la <home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-651-reviews-run-where-they-catch/; python3 - <<'EOF'
    import json,glob
    for p in glob.glob('<home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-651-reviews-run-where-they-catch/*.jsonl'):
      for line in open(p):
        try: d=json.loads(line)
        except: continue
        c=(d.get('message') or {}).get('content')
        if not isinstance(c,list): continue
        for b in c:
            if b.get('type')=='tool_use' and b['name'] in ('Edit','Write','MultiEdit'):
                fp=b['input'].get('file_path','')
                if 'test_train' in fp or 'train_driver' in fp: print(p[-20:], b['name'], fp, len(json.dumps(b['input'])))
    EOF
Exit: 0
Output:
    total 14328
    drwx------@   5 <term>  staff      160 28 Dec 12:38 .
    drwx------@ 947 <term>  staff    30304 28 Dec 12:38 ..
    drwx------@   3 <term>  staff       96 28 Dec 12:38 7a3da204-1c4a-4948-8d06-49e98999227e
    -rw-------@   1 <term>  staff  4650798 28 Dec 12:41 7a3da204-1c4a-4948-8d06-49e98999227e.jsonl
    -rw-------@   1 <term>  staff  1807447 28 Dec 11:44 d9c82dcb-5283-4c4c-85d4-f4ea48348c86.jsonl

### Call 157

Command:
    python3 - <<'EOF'
    import json,glob
    for p in sorted(glob.glob('<home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-651-reviews-run-where-they-catch/*.jsonl')):
      for ln,line in enumerate(open(p)):
        try: d=json.loads(line)
        except: continue
        c=(d.get('message') or {}).get('content')
        if not isinstance(c,list): continue
        for b in c:
            if b.get('type')=='tool_use':
                s=json.dumps(b['input'])
                if ('block_call' in s or 'killed' in s or '_adding_more' in s) :
                    print(p[-12:], ln, b['name'], s[:150])
    EOF
Exit: 0
Output:
    99227e.jsonl 608 Bash {"command": "python3 - <<'EOF'\nfrom pathlib import Path\np = Path(\"tests/test_patch_round.py\")\nt = p.read_text()\ndef rep(old, new):\n    global t
    99227e.jsonl 611 Bash {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && python3 - <<'EOF'\nfrom pathlib import P
    99227e.jsonl 1604 Bash {"command": "grep -E \"^E  \" /tmp/651-train.log | head -30; grep -n \"def test_a_killed_round_resumes_from_its_records\\|def test_independent_faults_
    99227e.jsonl 1606 Bash {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && grep -E \"^E  \" /tmp/651-train.log | he
    99227e.jsonl 1610 Bash {"command": "sed -n 7419,7470p tests/test_train.py; grep -n \"^tests/test_train.py:[0-9]*: AssertionError\\|test_train.py:[0-9]*: in test\" /tmp/651-t
    99227e.jsonl 1612 Bash {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && sed -n 7419,7470p tests/test_train.py; g
    99227e.jsonl 1661 Bash {"command": "python3 - <<'EOF'\nfrom pathlib import Path\np = Path(\"tests/train_driver.py\"); t = p.read_text()\ndef rep(old, new):\n    global t\n
    99227e.jsonl 1672 Bash {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && python3 - <<'EOF'\nfrom pathlib import P
    99227e.jsonl 1691 Bash {"command": "python3 - <<'EOF'\nfrom pathlib import Path\np = Path(\"tests/test_train.py\"); t = p.read_text()\nold = '''    trees = [_ready(root, \"a
    99227e.jsonl 1695 Bash {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && python3 - <<'EOF'\nfrom pathlib import P
    99227e.jsonl 1927 Bash {"command": "python3 - <<'EOF'\nimport json,glob\nfor p in sorted(glob.glob('<home>/.claude/projects/-Users-<user>-<term>-sdlc

### Call 158

Command:
    python3 - <<'EOF'
    import json
    p='<home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-651-reviews-run-where-they-catch/7a3da204-1c4a-4948-8d06-49e98999227e.jsonl'
    lines=open(p).readlines()
    for ln in (611,1672):
        d=json.loads(lines[ln])
        for b in d['message']['content']:
            if b.get('type')=='tool_use':
                open(f'/tmp/651-r{ln}.sh','w').write(b['input']['command'])
                print('=====',ln); print(b['input']['command'][3000:] if ln==611 else b['input']['command'])
    EOF
Exit: 0
Output:
        (_folder(trees[1]) / "runs" / "builder.sessions").write_text("s-b\\n", encoding="utf-8")
        flag = tmp_path / "blocked"
        asks = "VERDICT: CHANGES\\n- CHANGE: bb.txt:1: say more\\n\\n## Evidence\\n$ true\\nexit: 0\\n"
        passes = "VERDICT: PASS\\n\\n## Evidence\\n$ true\\nexit: 0\\n"
        calls = fake_claude(tmp_path, monkeypatch, {
            f"{name}:builder": {"write": {"bb.txt": "bb, and more\\n"}, "reply": FIXED_REPORT},
            f"{name}:reviewer-behaviour": {"replies": [asks, passes], "block": str(flag),
                                           "block_call": 2},
            f"{name}:arbiter": {"reply": "- KEPT: behaviour: bb.txt:1: say more\\n"},
        })  # fmt: skip''')
    rep('''    builders = [c for c in calls() if c["agent"] == "builder"]
        assert len(builders) == 1, builders
        assert not (root / "bad.txt").exists()
    ''', '''    builders = [c for c in calls() if c["agent"] == "builder"]
        assert len(builders) == 1, builders
        assert (root / "bb.txt").read_text(encoding="utf-8") == "bb, and more\\n"
    ''')
    p.write_text(t)
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_train.py::test_a_killed_round_resumes_from_its_records 2>&1 | grep -E "^E  |passed|failed" | head -20

### Call 159

Command:
    python3 - <<'EOF'
    import json,re
    p='<home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-651-reviews-run-where-they-catch/7a3da204-1c4a-4948-8d06-49e98999227e.jsonl'
    lines=open(p).readlines()
    def cmd(ln):
        d=json.loads(lines[ln])
        for b in d['message']['content']:
            if b.get('type')=='tool_use': return b['input']['command']
    # find line numbers of n12 actual run
    ids=[]
    for ln,line in enumerate(lines):
        if 'test_a_fix_after_a_review_reviews_again(tmp_path, capsys) -> None:' in line and '"tool_use"' in line and 'cd /Users' in line: ids.append(ln)
    print(ids)
    parts=[]
    for ln in (611, ids[-1], 1672, 1695):
        c=cmd(ln)
        body=c.split("<<'EOF'\n",1)[1].split("\nEOF\n",1)[0]
        i=body.index('p = Path("tests/test_train.py")')
        j=body.index('p.write_text(t', i)
        seg=body[i:j]+'p.write_text(t'+body[j+len('p.write_text(t'):].split('\n',1)[0]
        parts.append(seg)
    helper='''from pathlib import Path
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    '''
    open('/tmp/651-replay.py','w').write(helper+'\n'.join(parts)+'\n')
    print(open('/tmp/651-replay.py').read()[:400])
    for s in parts: print('---', s[:80].replace('\n','|'), '...', s[-40:])
    EOF
Exit: 0
Output:
    [646, 649, 1951]
    from pathlib import Path
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    p = Path("tests/test_train.py")
    t = p.read_text()
    rep('''def _round_called(tmp_path: Path, capsys, marshal, n: int = 3, **more) -> tuple[Path, list, list]:
        """A person's train of `n` whose change 2's landing round keeps a line, and whose patch round
        for it keeps a new one:
    --- p = Path("tests/test_train.py")|t = p.read_text()|rep('''def _round_called(tmp_p ... uilder=_adding_more,''')
    p.write_text(t)
    --- p = Path("tests/test_train.py")')|    j=body.index('p.write_text(t', i) ... ')
        j=body.index('p.write_text(t', i)
    --- p = Path("tests/test_train.py"); t = p.read_text()|rep('''def test_a_killed_roun ... = "bb, and more\\n"
    ''')
    p.write_text(t)
    --- p = Path("tests/test_train.py"); t = p.read_text()|old = '''    trees = [_ready( ... ) == 1
    p.write_text(t.replace(old, new))

### Call 160

Command:
    python3 - <<'EOF'
    import json
    p='<home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-651-reviews-run-where-they-catch/7a3da204-1c4a-4948-8d06-49e98999227e.jsonl'
    lines=open(p).readlines()
    def cmd(ln):
        d=json.loads(lines[ln])
        for b in d['message']['content']:
            if b.get('type')=='tool_use': return b['input']['command']
    parts=[]
    for ln in (611, 649, 1672, 1695):
        c=cmd(ln)
        body=c.split("<<'EOF'\n",1)[1].split("\nEOF\n",1)[0]
        i=body.index('p = Path("tests/test_train.py")')
        j=body.index('p.write_text(t', i)
        seg=body[i:j]+'p.write_text(t'+body[j+len('p.write_text(t'):].split('\n',1)[0]
        parts.append(seg)
    helper='''from pathlib import Path
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    '''
    open('/tmp/651-replay.py','w').write(helper+'\n'.join(parts)+'\n')
    for s in parts: print('---', s[:80].replace('\n','|'), '...', repr(s[-60:]))
    EOF
    git show HEAD:tests/test_train.py > tests/test_train.py && python3 /tmp/651-replay.py && git diff --stat tests/test_train.py
Exit: 0
Output:
    --- p = Path("tests/test_train.py")|t = p.read_text()|rep('''def _round_called(tmp_p ... "bitrate=arbitrate, builder=_adding_more,''')\np.write_text(t)"
    --- p = Path("tests/test_train.py")|t = p.read_text()|old = '''def test_a_fix_after_ ... 'rt t.count(old) == 1\nt = t.replace(old, new)\np.write_text(t)'
    --- p = Path("tests/test_train.py"); t = p.read_text()|rep('''def test_a_killed_roun ... '(encoding="utf-8") == "bb, and more\\\\n"\n\'\'\')\np.write_text(t)'
    --- p = Path("tests/test_train.py"); t = p.read_text()|old = '''    trees = [_ready( ... "'\nassert t.count(old) == 1\np.write_text(t.replace(old, new))"
     tests/test_train.py | 41 ++++++++++++++++++++++++++++-------------
     1 file changed, 28 insertions(+), 13 deletions(-)

### Call 161

Command:
    git diff tests/test_train.py | head -120
Exit: 0
Stages: 0 0
Output:
    +def _adding_more(tree: Path, folder: Path, k: int, reading: dict) -> str:
    +    """A builder that makes each round's kept change as a line of its own in `bb.txt`, so every
    +    round has code for its reviewers to read (651 R7)."""
    +    with (tree / "bb.txt").open("a", encoding="utf-8", newline="\n") as f:
    +        f.write(f"more, part {k}\n")
    +    return "Said more in bb.txt.\n\n## Evidence\n\n$ true\nexit: 0\n"
    +
    +
     def _round_called(tmp_path: Path, capsys, marshal, n: int = 3, **more) -> tuple[Path, list, list]:
         """A person's train of `n` whose change 2's landing round keeps a line, and whose patch round
         for it keeps a new one: the reading asks the marshal (`round`) before a second round."""
    @@ -8317,7 +8332,7 @@ def _round_called(tmp_path: Path, capsys, marshal, n: int = 3, **more) -> tuple[
         _begin(root, capsys, "person")
         review, arbitrate = _keeping_once(trees[1].name)
         readings = drive_train(
    -        factory, root, capsys, review=review, arbitrate=arbitrate, builder=_saying_more,
    +        factory, root, capsys, review=review, arbitrate=arbitrate, builder=_adding_more,
             patch_review=_asking_more, patch_arbitrate=_keeping_all, marshal=marshal, **more,
         )  # fmt: skip
         return root, trees, readings

### Call 162

Command:
    timeout 900 uv run --group dev pytest -q tests/test_train.py -k "independent_faults_are_patched or pair_ends_on_every_way_out or killed_round or fix_after_a_red or round_called or called_round" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    7 passed, 489 deselected in 52.49s

### Call 163

Command:
    timeout 3000 uv run --group dev pytest -q tests/test_train.py -p no:cacheprovider > /tmp/651-train.log 2>&1; tail -3 /tmp/651-train.log; grep -E "^FAILED" /tmp/651-train.log
Exit: none (it ran in the background)
Output:
    Command running in background with ID: b3b7quswt. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-651-reviews-run-where-they-catch/7a3da204-1c4a-4948-8d06-49e98999227e/tasks/b3b7

### Call 164

Command:
    grep -n "reviewed by what it changes\|ONE_ASKED\|reviewed by the reviewers\|PATCHED_SAID\|PATCHED_KEPT_SAID" tests/*.py plugins/factory/scripts/*.py docs/*.md plugins/factory/README.md plugins/factory/skills/*/*.md | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_land.py:1449:ONE_ASKED = (
    tests/test_land.py:1455:    "to 3 patch rounds a change, each gated and, beside its gate, reviewed by what it changes; "
    tests/test_land.py:1490:    assert landing.land_question(one, "main") == ONE_ASKED
    tests/test_land.py:1511:    assert landing.land_question(one, "main", joins=True) == ONE_ASKED, "one: no marshal"
    tests/test_land.py:1625:        "change, each reviewed by what it changes; the train stopping for you on a fourth round, "
    tests/test_patch_round.py:1224:    assert "full depth" not in said and "reviewed by what it changes" not in said, said
    plugins/factory/scripts/landing.py:1880:    review keeps changes, patched in place (`PATCHED_SAID`, 581 R16), a conflict resolved by one
    plugins/factory/scripts/landing.py:1960:        f"gated once at the tip ({REUSE_SAID}; {PATCHED_SAID.format(n=factory.TRAIN_PATCHES)}; "
    plugins/factory/scripts/landing.py:1964:        f"{PATCHED_KEPT_SAID.format(n=factory.TRAIN_PATCHES)})"
    plugins/factory/scripts/landing.py:1993:PATCHED_SAID = (
    plugins/factory/scripts/landing.py:1996:    "gated and, beside its gate, reviewed by the reviewers that raised what it builds (none for "
    plugins/factory/scripts/landing.py:2000:PATCHED_KEPT_SAID = (
    plugins/factory/scripts/landing.py:2002:    "rounds a change, each reviewed by the reviewers that raised what it builds (none for one "

### Call 165

Command:
    sed -n 1990,2006p plugins/factory/scripts/landing.py; sed -n 1449,1460p tests/test_land.py; sed -n 1618,1630p tests/test_land.py
Exit: 0
Output:
        "place by the builder; a change whose landing review keeps changes patched in place too; up "
        "to 3 patch rounds a change, each gated and, beside its gate, reviewed by what it changes; "
        "the train stopping for you on a fourth round, a loop, or a patch that changes these terms; "
        "a conflict resolved by one landing agent and reviewed again), brought up to date as often "
        "as main moves while landing, up to 3 times (a move that touches only the register rebased "
        "as each change closes, never gated or reviewed again), and closed in order, pushed as "
        "git.push says? (yes / yes, with a change / leave one out / no)"
        ungated = factory.landing.land_question([_entry("001-a")], "main", gated=False)
        assert ungated == (
            "Land 1 change in this order, 001-a, each shipped with its approver's impact as shown, "
            "or the one you give, "
            "committed, stacked in this order on main, not gated, since main names no [commands] "
            "check (a conflict resolved by one landing agent and reviewed again; a change whose "
            "landing review keeps changes patched in place by the builder; up to 3 patch rounds a "
            "change, each reviewed by what it changes; the train stopping for you on a fourth round, "
            "a loop, or a patch that changes these terms), brought up to date "
            "as often as main moves while landing, up to 3 times (a move that touches only the "
            "register rebased as each change closes, never gated or reviewed again), and closed in "
            "order, pushed as "
            "git.push says? (yes / yes, with a change / leave one out / no)"

### Call 166

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py"); t = p.read_text(encoding="utf-8")
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''    "to 3 patch rounds a change, each gated and, beside its gate, reviewed by what it changes; "
        "the train stopping for you on a fourth round, a loop, or a patch that changes these terms; "''',
    '''    "to 3 patch rounds a change, each gated and, beside its gate, reviewed by the reviewers that "
        "raised what it builds (none for one that answers a red alone or changes no code); the train "
        "stopping for you on a fourth round, a loop, or a patch that changes these terms; "''')
    rep('''        "change, each reviewed by what it changes; the train stopping for you on a fourth round, "''',
    '''        "change, each reviewed by the reviewers that raised what it builds (none for one that "
            "changes no code); the train stopping for you on a fourth round, "''')
    with open(p, "w", encoding="utf-8", newline="\\n") as f:
        f.write(t)
    EOF
    wc -l tests/test_land.py; git diff --stat tests/test_land.py
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 15, in <module>
    ValueError: illegal newline value: \n
           0 tests/test_land.py
     tests/test_land.py | 8875 ----------------------------------------------------
     1 file changed, 8875 deletions(-)

### Call 167

Command:
    python3 - <<'EOF'
    import json,glob
    for p in sorted(glob.glob('<home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-651-reviews-run-where-they-catch/*.jsonl')):
      for ln,line in enumerate(open(p)):
        try: d=json.loads(line)
        except: continue
        c=(d.get('message') or {}).get('content')
        if not isinstance(c,list): continue
        for b in c:
            if b.get('type')=='tool_use':
                i=b['input']; s=json.dumps(i)
                if 'test_land.py' in s and (b['name'] in ('Edit','Write') or 'write_text' in s or "open(p" in s):
                    print(p[-12:], ln, b['name'], i.get('file_path',''), s[:160])
    EOF
Exit: 0
Output:
    99227e.jsonl 911 Bash  {"command": "cat >> tests/test_land.py <<'EOF'\n\n\n# ---------------------------------------------------------------- 651: the landing's behaviour review\n\nCL
    99227e.jsonl 914 Bash  {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && cat >> tests/test_land.py <<'EOF'\n\n\n# ---------
    99227e.jsonl 926 Bash  {"command": "python3 - <<'EOF'\nfrom pathlib import Path\np = Path(\"tests/test_land.py\")\nt = p.read_text()\nold = '''        _vouched(tree, folder, \"runs/la
    99227e.jsonl 930 Bash  {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && python3 - <<'EOF'\nfrom pathlib import Path\np = P
    99227e.jsonl 958 Bash  {"command": "python3 - <<'EOF'\nfrom pathlib import Path\np = Path(\"plugins/factory/scripts/landing.py\")\nt = p.read_text()\nold = '''    try:\n        rounds
    99227e.jsonl 962 Bash  {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && python3 - <<'EOF'\nfrom pathlib import Path\np = P
    99227e.jsonl 974 Bash  {"command": "git diff --stat && python3 - <<'EOF'\nfrom pathlib import Path\np = Path(\"tests/test_land.py\")\nt = p.read_text()\nold_start = t.index(\"def test
    99227e.jsonl 978 Bash  {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && git diff --stat && python3 - <<'EOF'\nfrom pathlib
    99227e.jsonl 1391 Bash  {"command": "python3 - <<'EOF'\nfrom pathlib import Path\np = Path(\"tests/test_land.py\")\nt = p.read_text()\nanchor = '''def _light_ready(root: Path, slug: st
    99227e.jsonl 1394 Bash  {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && python3 - <<'EOF'\nfrom pathlib import Path\np = P
    99227e.jsonl 1413 Bash  {"command": "python3 - <<'EOF'\nfrom pathlib import Path\ndef edit(path, pairs):\n    p = Path(path); t = p.read_text()\n    for old, new in pairs:\n        ass
    99227e.jsonl 1416 Bash  {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && python3 - <<'EOF'\nfrom pathlib import Path\ndef e
    99227e.jsonl 2078 Bash  {"command": "python3 - <<'EOF'\nfrom pathlib import Path\np = Path(\"tests/test_land.py\"); t = p.read_text(encoding=\"utf-8\")\ndef rep(old, new):\n    global
    99227e.jsonl 2087 Bash  {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && python3 - <<'EOF'\nfrom pathlib import Path\np = P
    99227e.jsonl 2093 Bash  {"command": "python3 - <<'EOF'\nimport json,glob\nfor p in sorted(glob.glob('<home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-w

### Call 168

Command:
    python3 - <<'EOF'
    import json
    p='<home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-651-reviews-run-where-they-catch/7a3da204-1c4a-4948-8d06-49e98999227e.jsonl'
    lines=open(p).readlines()
    for ln in (914,930,962,978,1394,1416):
        d=json.loads(lines[ln])
        for b in d['message']['content']:
            if b.get('type')=='tool_use':
                c=b['input']['command']
                open(f'/tmp/651-land-{ln}.sh','w').write(c)
                print('=====',ln,len(c), c.count('test_land.py'))
    EOF
    cat /tmp/651-land-930.sh; echo; grep -n "test_land\|Path(" /tmp/651-land-962.sh /tmp/651-land-1416.sh
Exit: 0
Output:
    ===== 1394 4328 2
    ===== 1416 3560 2
    cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    t = p.read_text()
    old = '''        _vouched(tree, folder, "runs/land-resolved", "land-1\\nREADME.md\\n")
            (folder / "runs" / "land-resolved").write_text("land-1\\nREADME.md\\n", encoding="utf-8")'''
    new = '''        (folder / "runs").mkdir(exist_ok=True)
            (folder / "runs" / "land-resolved").write_text("land-1\\nREADME.md\\n", encoding="utf-8")'''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new))
    EOF
    timeout 800 uv run --group dev pytest -q tests/test_land.py -k "clean_full_depth_landing or still_runs_when or says_when_behaviour" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -30
    /tmp/651-land-962.sh:3:p = Path("plugins/factory/scripts/landing.py")
    /tmp/651-land-962.sh:17:p = Path("plugins/factory/scripts/factory.py")
    /tmp/651-land-962.sh:60:p = Path("scripts/run_records.py")
    /tmp/651-land-962.sh:76:uv run --group dev ruff format plugins/factory/scripts scripts tests >/dev/null; timeout 800 uv run --group dev pytest -q tests/test_land.py -k "clean_full_depth_landing or still_runs_when or says_when_behaviour" 2>&
    /tmp/651-land-1416.sh:4:    p = Path(path); t = p.read_text()
    /tmp/651-land-1416.sh:55:uv run --group dev ruff format plugins scripts tests -q; timeout 600 uv run --group dev pytest -q tests/test_land.py::test_the_shown_text_names_the_ui_reviewers_left_out tests/test_board.py::test_the_review_step_nam

### Call 169

Command:
    cat /tmp/651-land-978.sh; echo =====; cat /tmp/651-land-1394.sh | head -30; echo ====; cat /tmp/651-land-1416.sh
Exit: 0
Output:
            "trim": trim,''', '''        "skipped": skipped_reviewers(folder),
            "left_out": left_out_reviewers(folder),
            "trim": trim,'''),
    ('''        if skipped := c.get("skipped"):
                said = ", ".join(f"{s['role']} ({s['why']})" for s in skipped)
                lines.append(f"  Review: the builder skipped {said}")''', '''        said = []
            if skipped := c.get("skipped"):
                said.append("the builder skipped " + ", ".join(f"{s['role']} ({s['why']})" for s in skipped))
            if left := c.get("left_out"):
                said.append("left out " + ", ".join(f"{s['role']} ({s['why']})" for s in left))
            if said:
                lines.append(f"  Review: {'; '.join(said)}")'''),
    ('''    one `Review:` line (569 R12), when its landing behaviour review runs''', '''    one `Review:` line (569 R12), with the UI reviewers its last round left out (651 R14), when
        its landing behaviour review runs'''),
    ('''    its builder's panel skipped, each with its reason (`skipped_reviewers()`, 569 R12), and the''',
    '''    its builder's panel skipped, each with its reason (`skipped_reviewers()`, 569 R12), the UI
        reviewers its last round left out (`left_out_reviewers()`, 651 R14), and the'''),
    ])
    EOF
    uv run --group dev ruff format plugins scripts tests -q; timeout 600 uv run --group dev pytest -q tests/test_land.py::test_the_shown_text_names_the_ui_reviewers_left_out tests/test_board.py::test_the_review_step_names_the_ui_reviewers_left_

### Call 170

Command:
    git show HEAD:tests/test_land.py > tests/test_land.py && python3 - <<'EOF'
    import subprocess
    def body(f):
        c=open(f).read()
        return c.split("<<'EOF'\n",1)[1].split("\nEOF\n",1)[0]
    # 914: append
    b=body('/tmp/651-land-914.sh')
    with open('tests/test_land.py','a',encoding='utf-8') as f: f.write(b+'\n')
    for f in ('/tmp/651-land-930.sh','/tmp/651-land-978.sh'):
        subprocess.run(['python3','-c',body(f)],check=True)
    b=body('/tmp/651-land-1394.sh')
    b=b.split('p = Path("tests/test_board.py")')[0]
    subprocess.run(['python3','-c',b],check=True)
    EOF
    git diff --stat tests/test_land.py; tail -c 300 /tmp/651-land-914.sh
Exit: 0
Output:
     tests/test_land.py | 150 +++++++++++++++++++++++++++++++++++++++++++++++++++++
     1 file changed, 150 insertions(+)
    s(), blocks[0]
        assert "Review: behaviour at landing" not in blocks[1], blocks[1]
        by = {c["change"]: c for c in out["batch"]}
        assert by[trimmed.name]["signals"] == by[kept.name]["signals"], out["batch"]
        assert by[trimmed.name]["trim"] == 1 and by[kept.name]["trim"] is None
    EOF
    echo ok

### Call 171

Command:
    uv run --group dev ruff format --check tests/test_land.py tests/test_train.py; uv run --group dev ruff check tests/test_land.py tests/test_train.py | tail -5; tail -c 300 /tmp/651-train.log
Exit: 0
Output:
    2 files already formatted
    8897 |
    8898 | CLEAN_CHECK = '[commands]\ncheck = "test ! -f broken.txt"\n'
         |

    Found 1 error.
    ...................F............F.

### Call 172

Command:
    uv run --group dev ruff check tests/test_land.py | head -20
Exit: 0
Stages: 1 0
Output:
    E501 Line too long (102 > 100)
        --> tests/test_land.py:8896:101
         |
    8896 | # ---------------------------------------------------------------- 651: the landing's behaviour review
         |                                                                                                     ^^
    8897 |
    8898 | CLEAN_CHECK = '[commands]\ncheck = "test ! -f broken.txt"\n'
         |

    Found 1 error.

### Call 173

Command:
    git diff --stat; git status --short
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/scripts/train.py
     M plugins/factory/scripts/tuning.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/board.py
     M scripts/run_records.py
     M tests/test_board.py
     M tests/test_factory_depth.py
     M tests/test_factory_loop.py
     M tests/test_factory_ui.py
     M tests/test_land.py
     M tests/test_patch_round.py
     M tests/test_preflight.py
     M tests/test_skills.py
     M tests/test_train.py
     M tests/train_driver.py
    ?? .sdlc/work/651-reviews-run-where-they-catch/

### Call 174

Command:
    grep -n "^- \*\*R\|^[0-9]*\. \|^\*\*R\|^R[0-9]" .sdlc/work/651-reviews-run-where-they-catch/spec.md | head -40
Exit: 0
Stages: 0 0
Output:
    26:R1. A landing round that resolved no conflict wants no reviewer when all of these hold: the run
    36:R2. If any one condition of R1 fails, the behaviour review still runs, and after a resolved conflict
    43:R3. `land-verdicts` names each reviewer it leaves out and why, as `left_out: [{"role", "why"}]`.
    50:R4. The landing question's block for a change that already meets R1's depth, round and patch
    59:R5. In a round the person opened, `patch_review_due()` still decides whether the round is reviewed,
    71:R6. A round a landing train opened is reviewed by the roles of the kept lines it builds, plus the
    77:R7. No reviewer runs on a round whose diff outside the change folders is empty (either kind), nor on
    84:R8. The patch round's question and preview (`patch_question()`, `patch_preview()`) and the landing
    93:R9. With `[light] reviewers` unset, `light_reviewers()` gives `code`, plus `behaviour` when the full
    99:R10. A host that set `[light] reviewers` keeps its list whole, `test` included when it lists it.
    103:R11. A test reply in a light run's round never counts as beyond `[light]` in `depth()`. A Tier 2
    110:R12. Where the base branch's `[ui]` is complete and the change's intent or spec names a path under
    121:R13. When `agent --task review` runs for `ui` or `ux` in a build round, after it takes the round's
    130:R14. A build round doesn't expect a role R13 left out: `verdicts`' `missing` omits it, the round
    138:R15. Ship's UI review never reads the base set as a change's screenshots: `_current_shots()`
    142:R16. The build question's UI clause says the condition: the ui and ux reviewers, "each left out of
    148:R17. The factory README says the new panels in four places. *Depth follows risk* names no test
    186:R4 line from the same helper, with the gate left as the condition still to meet.
    281:- **Removing the patch round's review entirely** (0 kept in 41). A kept line's own role re-reading

### Call 175

Command:
    sed -n 20,160p .sdlc/work/651-reviews-run-where-they-catch/spec.md
Exit: 0
Output:
    R16. The build question's UI clause says the condition: the ui and ux reviewers, "each left out of
      a round whose screenshots match the base's". Checked by a test on `run_clauses()`
      (`tests/test_factory_ui.py`).

    **The docs**

    R17. The factory README says the new panels in four places. *Depth follows risk* names no test
      reviewer at the light depth. The patch round paragraph names who reviews a round. The landing text
      says the behaviour review runs after every rebase only where R1 doesn't hold. The `[ui]` section
      names R13's rule. The `[light]` comment in the config sample and `tuning.py`'s `[light] reviewers`
      words no longer say a Tier 2 adds the test reviewer. Checked by the `checks.md` section *The docs
      name the trimmed panels*. It greps that "a Tier 2's add the test reviewer too", "and \"test\" for a
      Tier 2" and "the run's full-depth reviewers read its diff" are gone from `plugins/factory/README.md`
      and `plugins/factory/scripts/tuning.py`, and that the README holds "screenshots match the base's".

    ## Design

    **Assumptions, checked in the code.** 648's fix of the misread skip is in this branch's base
    (`run_records._says_none()`, marked 648), so the dependency the intent names is met. Light-depth

### Call 176

Command:
    tail -c 400 /tmp/651-train.log
Exit: 0
Output:
    ...................F............F.FF..

### Call 177

Command:
    for i in $(seq 280); do grep -qE "passed|failed" <(tail -c 200 /tmp/651-train.log) && break; sleep 3; done; tail -c 300 /tmp/651-train.log
Exit: 0
Output:
    in - S...
    FAILED tests/test_train.py::test_a_repeated_patcher_and_broken_pair_calls_the_marshal
    FAILED tests/test_train.py::test_autopilots_train_meets_the_marshals_checks
    FAILED tests/test_train.py::test_a_stop_takes_no_addition - StopIteration
    36 failed, 459 passed, 1 skipped in 903.92s (0:15:03)

### Call 178

Command:
    grep -E "^E  " /tmp/651-train.log | sort | uniq -c | sort -rn | head -15; grep -n "test_land\|from test_" tests/test_train.py tests/train_driver.py | head
Exit: 0
Stages: 0 0
Output:
      19 E
      17 E         Use -v to get more diff
      13 E       AssertionError: {'under_way': True, 'next': 'done', 'change': None, 'worktree': None, ...}
      12 E       assert [] == ['002-bb']
      12 E         Right contains one more item: '002-bb'
       4 E       StopIteration
       3 E       KeyError: 'cause'
       2 E       AssertionError: {'landed': ['001-aa', '002-bb'], 'live': [], 'moves': 0, 'register_moves': 0, ...}
       2 E       assert 0 == 1
       1 E       ValueError: min() iterable argument is empty
       1 E       ValueError: ('patch', None) is not in list
       1 E       AssertionError: the reviewer never started
       1 E       AssertionError: B reviewed once
       1 E       AssertionError: B reviewed again
       1 E       AssertionError: assert [] == [('002-bb', 'review')]
    tests/test_train.py:922:def test_land_commits_and_leaves_the_rebase_to_the_train(tmp_path, capsys) -> None:
    tests/test_train.py:4616:def test_land_checks_refuses_outside_a_changed_train_change(tmp_path, capsys, monkeypatch):
    tests/test_train.py:6441:def test_landing_starts_git_only_through_its_runner() -> None:
    tests/train_driver.py:5:under a name of its own. `tests/test_train.py` and `tests/test_land.py` both drive trains with it

### Call 179

Command:
    grep -E "^FAILED" /tmp/651-train.log | cut -c1-140; grep -n "assert \[\] == \['002-bb'\]" -B30 /tmp/651-train.log | grep -E "^[0-9]+-tests/test_train.py:[0-9]+" | head -5
Exit: 0
Stages: 0 0 0
Output:
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[moved-base]
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[changed-batch]
    FAILED tests/test_train.py::test_no_reuse_without_a_valid_build_when[when-unset]
    FAILED tests/test_train.py::test_no_reuse_without_a_valid_build_when[bad-regex]
    FAILED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[unvouched]
    FAILED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[failed]
    FAILED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[other-command]
    FAILED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[itself-reused]
    FAILED tests/test_train.py::test_the_step_memos_change_no_step - AssertionErr...
    FAILED tests/test_train.py::test_kept_lines_alone_patch_and_other_stops_eject
    FAILED tests/test_train.py::test_autopilot_s_train_never_opens_a_round - KeyE...
    FAILED tests/test_train.py::test_each_loop_stops_the_train - AssertionError: ...
    FAILED tests/test_train.py::test_a_continue_ruling_takes_the_rules_step - Val...
    FAILED tests/test_train.py::test_a_put_back_lands_the_rest_without_it - StopI...
    FAILED tests/test_train.py::test_a_stop_ruling_stops_for_the_person - StopIte...
    FAILED tests/test_train.py::test_an_order_ruling_restacks_and_gates_again - S...
    FAILED tests/test_train.py::test_a_repeated_patcher_and_broken_pair_calls_the_marshal
    FAILED tests/test_train.py::test_autopilots_train_meets_the_marshals_checks
    FAILED tests/test_train.py::test_a_stop_takes_no_addition - StopIteration
    122-tests/test_train.py:1472: AssertionError

### Call 180

Command:
    python3 - <<'EOF'
    import json
    p='<home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-651-reviews-run-where-they-catch/d9c82dcb-5283-4c4c-85d4-f4ea48348c86.jsonl'
    for ln,line in enumerate(open(p)):
        try: d=json.loads(line)
        except: continue
        c=(d.get('message') or {}).get('content')
        if not isinstance(c,list): continue
        for b in c:
            if b.get('type')=='tool_use':
                s=json.dumps(b['input'])
                if 'test_train' in s or 'train_driver' in s or 'test_land' in s: print(ln, b['name'], s[:200])
    EOF
    head -c 600 <home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-651-reviews-run-where-they-catch/d9c82dcb-5283-4c4c-85d4-f4ea48348c86.jsonl
Exit: 0
Output:
    {"type":"custom-title","customTitle":"mbp-m5:sdlc:d9c82","sessionId":"d9c82dcb-5283-4c4c-85d4-f4ea48348c86"}
    {"type":"agent-name","agentName":"mbp-m5:sdlc:d9c82","sessionId":"d9c82dcb-5283-4c4c-85d4-f4ea48348c86"}
    {"type":"agent-setting","agentSetting":"sdlc-factory:spec-writer","sessionId":"d9c82dcb-5283-4c4c-85d4-f4ea48348c86"}
    {"type":"session-owner","accountUuid":"5b75a140-2898-473a-ac30-07d5916468e9","organizationUuid":"ae0bd51b-a1aa-4cde-a761-e43c0f6fdfcd","via":"login","sessionId":"d9c82dcb-5283-4c4c-85d4-f4ea48348c86"}
    {"type":"derived-from","v":1,"sessionId":"d9c82dcb-5283-4c4c-85d4-f

### Call 181

Command:
    sed -n 1440,1475p tests/test_train.py; timeout 600 uv run --group dev pytest -q tests/test_train.py::test_the_question_says_the_batch_is_stacked_and_gated_once 2>&1 | grep -E "^E  |passed|failed|test_train.py:[0-9]+" | head -20
Exit: 0
Stages: 1 0 0
Output:
        _begin(root, capsys)

        review, arbitrate = _keeping(trees[1].name)

        readings = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)
        last = readings[-1]
        assert last["next"] == "done", last
        assert last["landed"] == [trees[0].name, trees[2].name]
        assert [e["change"] for e in last["ejected"]] == [trees[1].name]
        assert "kept 1 change" in last["ejected"][0]["reason"], last["ejected"]
        assert trees[1].exists() and _git(trees[1], "rev-parse", "HEAD^") == base, "its old base"
                "base reusing its round gate where that passed on the tree that lands, running only "
    E       AssertionError: assert 'Land 2 chang...one out / no)' == 'Land 2 chang...one out / no)'
    E
    E         Skipping 522 identical leading characters in diff, use -v to show
    E         - viewed by what it changes; the train stopping for you on a fourth round, a loop, or a patch that changes these terms; a conflict resolved by one landing agent and reviewed again), a marshal agent able to change this order (each
    E
    E         ...Full output truncated (4 lines hidden), use '-vv' to show
    tests/test_train.py:956: AssertionError
    1 failed in 0.28s

### Call 182

Command:
    grep -n "^def _ready" -A45 tests/test_train.py | head -60
Exit: 0
Stages: 0 0
Output:
    873-            "# plan\n\n## Files to change\n\n- README.md\n", "utf-8", newline="\n"
    874-        )
    875-    (folder / "decision.md").write_text(
    876-        "DECISION: READY\n\nIt does what it says.\n\n- IMPACT: minor — a test change\n",
    877-        encoding="utf-8",
    878-        newline="\n",
    879-    )
    880-    for path, content in edit.items():
    881-        (tree / path).parent.mkdir(parents=True, exist_ok=True)
    882-        (tree / path).write_text(content, encoding="utf-8", newline="\n")
    883-    for path in gone:
    884-        (tree / path).unlink()
    885-    if not reported:
    886-        return tree
    887-    (folder / "build").mkdir()
    888-    (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8", newline="\n")
    889-    hashes = factory._tree_hashes(tree, "main")
    890-    factory.snapshot_path(folder, 1).write_text(
    891-        "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8", newline="\n"
    892-    )

### Call 183

Command:
    sed -n 892,925p tests/test_train.py; grep -n "def trim_round" -A40 plugins/factory/scripts/landing.py | head -60
Exit: 0
Stages: 0 0
Output:
    4332-
    4333-
    4334-def red_at_landing(root: Path, folder: Path) -> bool:
    4335-    """Whether any gate attempt on change `folder` at landing read other than `PASS` (651 R1), a
    4336-    bisect's left out: in any landing round's `build/land-<n>.gate.md`, or among the live train's
    4337-    gate entries for the change."""
    4338-    for path in (folder / "build").glob("land-*.gate.md"):
    4339-        if not path.name[5:-8].isdigit():
    4340-            continue
    4341-        record = factory.read_gate_file(path) or {"attempts": []}
    4342-        if any(a["scope"] != "bisect" and a["verdict"] != "PASS" for a in record["attempts"]):
    4343-            return True
    4344-    named = factory.train.train_names(root, folder)
    4345-    gates = named[0]["gates"] if named else []
    4346-    return any(
    4347-        g["change"] == folder.name and g.get("scope") != "bisect" and g["verdict"] != "PASS"
    4348-        for g in gates
    4349-    )
    4350-
    4351-

### Call 184

Command:
    grep -n "^REVIEWED\b\|^REVIEWED =" -A3 tests/test_train.py; grep -n "round-1\" / \"behaviour.md\|round-1/behaviour" tests/test_train.py | head
Exit: 0
Stages: 0 0
Output:
    51:REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]
    52-
    53-
    54-@pytest.fixture(autouse=True)
    7429:    (_folder(trees[1]) / "reviews" / "round-1" / "behaviour.md").unlink()

### Call 185

Command:
    grep -E "^FAILED" /tmp/651-train.log | sed -E 's/^FAILED ([^ ]+).*/\1/' > /tmp/651-failed.txt; timeout 1700 uv run --group dev pytest -q $(cat /tmp/651-failed.txt) -p no:cacheprovider > /tmp/651-train2.log 2>&1; tail -3 /tmp/651-train2.log; grep -E "^FAILED" /tmp/651-train2.log | cut -c1-150
Exit: 0
Output:
    FAILED tests/test_train.py::test_a_move_mid_train_re_stacks_the_rest_and_counts_once
    FAILED tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate
    FAILED tests/test_train.py::test_train_run_records_each_step - AssertionError...
    FAILED tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes
    FAILED tests/test_train.py::test_a_gate_or_review_fault_is_never_retried[review]
    FAILED tests/test_train.py::test_train_run_cancels_between_steps - AssertionE...
    FAILED tests/test_train.py::test_a_killed_train_run_resumes - AssertionError:...
    FAILED tests/test_train.py::test_a_docs_only_fix_reuses_the_green_build - Ass...
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[build-when]
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[sensitive]
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[moved-base]
    FAILED tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[changed-batch]
    FAILED tests/test_train.py::test_no_reuse_without_a_valid_build_when[when-unset]
    FAILED tests/test_train.py::test_no_reuse_without_a_valid_build_when[bad-regex]
    FAILED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[unvouched]
    FAILED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[failed]
    FAILED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[other-command]
    FAILED tests/test_train.py::test_an_earlier_build_the_reuse_cant_take_runs_it_in_full[itself-reused]
    FAILED tests/test_train.py::test_the_step_memos_change_no_step - AssertionErr...
    FAILED tests/test_train.py::test_kept_lines_alone_patch_and_other_stops_eject

### Call 186

Command:
    grep -E "^E  " /tmp/651-train2.log | sort | uniq -c | sort -rn | head; timeout 600 uv run --group dev pytest -q tests/test_train.py::test_a_kept_landing_change_ejects_only_its_change 2>&1 | grep -E "^E  |test_train.py:[0-9]+|^[a-z_.]+py:[0-9]+" | head -20
Exit: 0
Stages: 1 0 0
Output:
      11 E       AssertionError: built once
      11 E       assert ('build', '002-bb') in [('eject', '002-bb'), ('done', None)]
      11 E
       6 E         Use -v to get more diff
       4 E       AssertionError: {'under_way': True, 'next': 'done', 'change': None, 'worktree': None, ...}
       3 E       AssertionError: {'landed': [], 'proposed': [], 'live': ['001-aa', '002-bb'], 'moves': 0, ...}
       1 E       AssertionError: the steps printed too little to compare: [{'next': None, 'change': None, 'state': 'begun', 'verdict': None, 'refusals': None}, {'next': 'marshal', 'change': '001-aa', 'state': None, 'verdict': None, 'refusals':
       1 E       AssertionError: the reviewer never started
       1 E       AssertionError: assert [] == ['001-aa']
       1 E       AssertionError: assert [] == ['001-aa', '003-cc']
    E       AssertionError: assert [] == ['001-aa', '003-cc']
    E
    E         Right contains 2 more items, first extra item: '001-aa'
    E         Use -v to get more diff
    tests/test_train.py:1473: AssertionError

### Call 187

Command:
    timeout 600 uv run --group dev pytest -q tests/test_train.py::test_a_kept_landing_change_ejects_only_its_change 2>&1 | grep -iE "reason|eject" | head -10 | cut -c1-400
Exit: 0
Stages: 1 0 0 0
Output:
    ______________ test_a_kept_landing_change_ejects_only_its_change _______________
        @pytest.mark.usefixtures("ejecting")
        def test_a_kept_landing_change_ejects_only_its_change(tmp_path, capsys) -> None:
            """R8: a landing review that keeps a change in change 2 ejects change 2 alone; 1 and 3 land."""
    FAILED tests/test_train.py::test_a_kept_landing_change_ejects_only_its_change

### Call 188

Command:
    timeout 600 uv run --group dev pytest -q tests/test_train.py::test_a_kept_landing_change_ejects_only_its_change 2>&1 | sed -n '/^E /,$p' | head -30 | cut -c1-600
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: assert [] == ['001-aa', '003-cc']
    E
    E         Right contains 2 more items, first extra item: '001-aa'
    E         Use -v to get more diff

    tests/test_train.py:1473: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_kept_landing_change_ejects_only_its_change
    1 failed in 1.43s

### Call 189

Command:
    timeout 600 uv run --group dev pytest -q tests/test_dbg651.py 2>&1 | grep -E "^STEP|^LAST|^E " | head -30 | cut -c1-600
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError
    STEP marshal 001-aa None
    STEP eject 001-aa the gate is the person's: no snapshot of its last review
    STEP eject 002-bb the gate is the person's: no snapshot of its last review
    STEP eject 003-cc the gate is the person's: no snapshot of its last review
    STEP done None None
    LAST [{'change': '001-aa', 'reason': "the gate is the person's: no snapshot of its last review", 'cause': 'refusal'}, {'change': '002-bb', 'reason': "the gate is the person's: no snapshot of its last review", 'cause': 'refusal'}, {'change':

### Call 190

Command:
    grep -n "unrun" plugins/factory/scripts/factory.py | head -30
Exit: 0
Stages: 0 0
Output:
    3014:def unrun_told(problems: list[str], where: str) -> bool:
    3015:    """Whether `problems` name the reply at `where` (its path from the folder) unrun (419 R11)."""
    3019:def unrun_replies(root: Path, folder: Path) -> tuple[dict[str, str], str | None]:
    3035:        return run_records.read_unrun(text), None
    3036:    return run_records.read_unrun(
    3041:def _note_unrun(root: Path, folder: Path, target: Path, why: str | None) -> None:
    3043:    session was unrun, `unrun_reply()`), its line added (419 R7), as `evidence._note_unrecorded()`
    3098:    """A reviewer's mend or reask words for the stop's `problems`: the `unrun` part when they name
    3099:    its reply unrun (419 R11), chosen first, since an unrun reply may be unread too; else
    3102:    if unrun_told(problems, where):
    3103:        return prompt_part("mend", "unrun")
    3300:    once its docs reviewer replied and never beyond `[light]`; and the replies `runs/unrun` lists
    3301:    (`unrun`, 419), each left out of its round, an unvouched note a problem (`UNRUN_FORGED`,
    3305:    unrun, forged = unrun_replies(root, folder)
    3306:    rounds, problems = read_rounds(folder, cfg["reviewers"], unrun=unrun)
    3346:    run["unrun"] = unrun
    5743:    "runs/unrun",
    9520:                 "no-verdict": "", "no-change": "", "unrun": "", "decision": "",
    9780:# A reviewer's fresh review after a reply unrun by memory held outside the factory (468 R13),
    9786:def outside_unrun(why: str | None) -> bool:

### Call 191

Command:
    grep -n "^def depth" -A45 plugins/factory/scripts/factory.py | head -70
Exit: 0
Stages: 0 0
Output:
    1850-    listed = _sensitive(root, base) if base else []
    1851-    changed = _changed_paths(root, base) if base else []
    1852-    hit = risk_paths(changed, listed)
    1853-    light = {"reviewers": light_reviewers(cfg, tier), "rounds": cfg["light"]["rounds"]}
    1854-    beyond = any(
    1855-        place(r["round"]) > light["rounds"]
    1856-        or set(r["reviews"]) - set(light["reviewers"]) - set(JOINING) - {"test"}
    1857-        for r in rounds
    1858-        if r["round"] != excused
    1859-    )
    1860-    if not listed:
    1861-        level, why = "full", "the base branch lists no [review] sensitive paths"
    1862-    elif hit:
    1863-        shown = ", ".join(hit[:5]) + (f" and {len(hit) - 5} more" if len(hit) > 5 else "")
    1864-        level, why = "full", f"the diff touches sensitive path(s) {shown}"
    1865-    elif beyond:
    1866-        level, why = "full", "an earlier round ran at the full depth, and a run never lightens"
    1867-    elif strayed:
    1868-        level, why = "full", f"round {strayed}, the docs round, changed more than the docs"
    1869-    else:

### Call 192

Command:
    grep -rn "no snapshot of its last review" plugins/factory/scripts/*.py | head; 
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:1248:UNREVIEWED_UNKNOWN = "no snapshot of its last review"

### Call 193

Command:
    grep -n "UNREVIEWED_UNKNOWN" plugins/factory/scripts/*.py; grep -n "def last_reviewed\|def _last_reviewed\|def reviewed_round" -A30 plugins/factory/scripts/landing.py | head -50
Exit: 0
Stages: 1 0
Output:
    plugins/factory/scripts/landing.py:1248:UNREVIEWED_UNKNOWN = "no snapshot of its last review"
    plugins/factory/scripts/landing.py:1770:        add("unreviewed", UNREVIEWED_UNKNOWN)

### Call 194

Command:
    sed -n 1745,1775p plugins/factory/scripts/landing.py; grep -n "def unreviewed_paths" -A30 plugins/factory/scripts/*.py | head -45
Exit: 0
Stages: 1 0
Output:
        if [d for d in ledger if d["open"] and d["kind"] != "finding"]:
            add("open", "decisions still open or assumed in decisions.md")
        # A finding is no decision (378 R7), but one no person has read still makes the landing ask.
        if unread := [d["id"] for d in ledger if d["open"] and d["kind"] == "finding"]:
            add("finding", *(f"a finding no person has read: {i}" for i in unread))
        assumed = [d["id"] for d in ledger if d["open"] and d["kind"] == "default"]
        if assumed:
            add("assumed", f"assumed decisions to confirm: {', '.join(assumed)}")
        if settled := [d["id"] for d in ledger if d["settled"]]:
            add("settled", f"defaults settled by the approver: {', '.join(settled)}")
        add("resolved", *resolution_signals(worktree, folder, cfg))
        # What the build doesn't follow yet, which a patch round builds before the landing (456 R7).
        add("unbuilt", *unbuilt_signals(worktree, folder))
        if unreviewed is None:
            add("unreviewed", UNREVIEWED_UNKNOWN)
        elif unreviewed:
            add("unreviewed", f"changed since its last review: {', '.join(unreviewed)}")
        if not cfg["land"]["auto"]:
            add("auto_off", "land.auto is off on the base branch")
        if n := len((pre.get("undone") or {}).get("items") or []):

### Call 195

Command:
    rm tests/test_dbg651.py && python3 - <<'EOF'
    import json
    p='<home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-651-reviews-run-where-they-catch/7a3da204-1c4a-4948-8d06-49e98999227e.jsonl'
    for ln,line in enumerate(open(p)):
        try: d=json.loads(line)
        except: continue
        c=(d.get('message') or {}).get('content')
        if not isinstance(c,list): continue
        for b in c:
            if b.get('type')=='tool_use':
                s=json.dumps(b['input'])
                if ('reviewed by the reviewers that raised' in s or 'trim_round' in s or 'landing_reviewers' in s) and ('cd /Users' in s or b['name']!='Bash'):
                    print(ln, b['name'], s[:120])
            if b.get('type')=='tool_result' and ln in range(1600,1620):
                pass
    EOF
Exit: 0
Output:
    946 Bash {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && python3 -
    962 Bash {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && python3 -
    978 Bash {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && git diff -
    1539 Bash {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && python3 -
    2087 Bash {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && python3 -
    2142 Edit {"replace_all": false, "file_path": "<path-to-clone>/.claude/worktrees/651-reviews-run-where-the
    2145 Edit {"file_path": "<path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch/tests/test_lan
    2304 Bash {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && sed -n 892
    2434 Bash {"command": "rm tests/test_dbg651.py && python3 - <<'EOF'\nimport json\np='<home>/.claude/projects/-Users-jafa

### Call 196

Command:
    python3 - <<'EOF'
    import json
    p='<home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-651-reviews-run-where-they-catch/7a3da204-1c4a-4948-8d06-49e98999227e.jsonl'
    lines=open(p).readlines()
    for ln in range(1530,1610):
        d=json.loads(lines[ln])
        c=(d.get('message') or {}).get('content')
        if not isinstance(c,list): continue
        for b in c:
            if b.get('type')=='tool_use': print(ln,'USE',json.dumps(b['input'])[:300])
            if b.get('type')=='tool_result':
                cc=b.get('content'); s=json.dumps(cc)
                print(ln,'RES',s[:300])
    EOF
Exit: 0
Output:
    1538 RES "    \"patch.review_lines\", \"land.auto\", \"land.behind\", \"land.probe\", \"ui.serve\", \"ui.paths\",\n    \"ui.shoot\", \"ui.pages\", \"ui.widths\", \"autopilot.enabled\", \"autopilot.guards\",\n    \"autopilot.debt\", \"autopi
    1539 USE {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && python3 - <<'EOF'\nfrom pathlib import Path\ndef edit(path, pairs):\n    p = Path(path); t = p.read_text()\n    for old,
    1550 USE {"command": "python3 - <<'EOF'\nfrom pathlib import Path\np = Path(\"plugins/factory/scripts/tuning.py\"); t = p.read_text()\nold = '''    \"unset, so the light depth adds the behaviour reviewer, and the test reviewer at Tier 2, \"
    1552 RES "plugins/factory/scripts/tuning.py:88:LIGHT_UNSET_NOTE = (\nplugins/factory/scripts/tuning.py:222:        notes.setdefault(\"light.reviewers\", []).append(LIGHT_UNSET_NOTE)\ntests/test_factory_tune.py:532:    assert tuning.LIGHT_UN
    1553 USE {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && python3 - <<'EOF'\nfrom pathlib import Path\np = Path(\"plugins/factory/scripts/tuning.py\"); t = p.read_text()\nold = ''
    1561 USE {"file_path": "<path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch/.sdlc/work/651-reviews-run-where-they-catch/checks.md", "content": "# Checks\n\n> The change's acceptance checks: each `## `
    1562 RES "File created successfully at: <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch/.sdlc/work/651-reviews-run-where-they-catch/checks.md (file state is current in your context \u2014 no need t
    1563 USE {"file_path": "<path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch/.sdlc/work/651-reviews-run-where-they-catch/checks.md", "content": "# Checks\n\n> The change's acceptance checks: each `## `
    1575 USE {"command": "python3 - <<'EOF'\nfrom pathlib import Path\np = Path(\".sdlc/work/651-reviews-run-where-they-catch/checks.md\")\nt = p.read_text()\nstart = t.index(\"```sh\\n\") + len(\"```sh\\n\")\nend = t.index(\"```\", start)\nblo
    1577 RES "PASS"
    1579 USE {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && python3 - <<'EOF'\nfrom pathlib import Path\np = Path(\".sdlc/work/651-reviews-run-where-they-catch/checks.md\")\nt = p.r
    1586 USE {"command": "for i in $(seq 60); do grep -qE \"passed|failed\" /tmp/651-train.log && break; sleep 10; done; grep -E \"^FAILED|passed|failed\" /tmp/651-train.log", "description": "Wait for train suite to finish", "timeout": 620000}
    1597 RES "FAILED tests/test_train.py::test_a_killed_round_resumes_from_its_records - As...\nFAILED tests/test_train.py::test_independent_faults_are_patched_together_and_gated_once\nFAILED tests/test_train.py::test_a_pair_ends_on_every_way_o
    1600 USE {"command": "for i in $(seq 60); do grep -qE \"passed|failed\" /tmp/651-train.log && break; sleep 10; done; grep -E \"^FAILED|passed|failed\" /tmp/651-train.log", "description": "Wait for train suite to finish", "timeout": 620000}
    1604 USE {"command": "grep -E \"^E  \" /tmp/651-train.log | head -30; grep -n \"def test_a_killed_round_resumes_from_its_records\\|def test_independent_faults_are_patched_together\\|def test_a_pair_ends_on_every_way_out\" tests/test_train.p
    1605 RES "E           AssertionError: train: marshal 001-aa\nE             train: marshal call 1 (plan) on 001-aa: no ruling, fell back: its reply holds no RULING: line that reads\nE             train: commit 001-aa\nE             train: co
    1606 USE {"command": "cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && grep -E \"^E  \" /tmp/651-train.log | head -30; grep -n \"def test_a_killed_round_resumes_from_its_records\\|def test_ind

### Call 197

Command:
    python3 - <<'EOF'
    import json
    p='<home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-651-reviews-run-where-they-catch/7a3da204-1c4a-4948-8d06-49e98999227e.jsonl'
    for ln,line in enumerate(open(p)):
        if 'cacheprovider > /tmp/651-train.log' in line or 'trim_round' in line[:100000] and '"tool_use"' in line and 'cd /Users' in line:
            d=json.loads(line)
            print(ln, d.get('timestamp'))
    EOF
Exit: 0
Output:
    655 2026-12-28T04:15:48.463Z
    657 2026-12-28T04:15:48.831Z
    667 None
    936 2026-12-28T04:19:53.302Z
    946 None
    958 2026-12-28T04:24:25.096Z
    962 None
    974 2026-12-28T04:25:32.116Z
    978 None
    1891 2026-12-28T04:41:26.309Z
    2051 2026-12-28T04:43:36.721Z
    2053 2026-12-28T04:43:35.094Z
    2055 2026-12-28T04:43:35.361Z
    2066 None
    2302 2026-12-28T04:59:10.082Z
    2304 None
    2434 2026-12-28T05:02:24.077Z
    2445 None
    2466 2026-12-28T05:02:34.561Z
    2467 2026-12-28T05:02:34.941Z

### Call 198

Command:
    grep -n '"reviewers": \[' plugins/factory/scripts/factory.py | head -3; grep -n "^JOINING" plugins/factory/scripts/factory.py; grep -n "^def _repo" -A30 tests/test_train.py | head -40
Exit: 0
Stages: 0 0
Output:
    840-        )
    841-    _git(root, "init", "-q", "-b", "main")
    842-    _git(root, "add", "-A")
    843-    _git(root, "commit", "-q", "-m", "init")
    844-    return root
    845-
    846-
    847-def _ready(
    848-    root: Path,
    849-    slug: str,
    850-    edit: dict[str, str],
    851-    tier: int = 1,
    852-    gone: tuple[str, ...] = (),
    853-    reported: bool = True,
    854-) -> Path:
    855-    """A change made by `sdlc.py new`, in process (`uv`'s path is `test_adoption.py`'s and the
    856-    `train --run` tests'), built (each path in `edit` written, each in `gone` deleted), at `stage:
    857-    test` with the approver's READY and a minor impact, one build round every reviewer passed, as a
    858-    factory run leaves one. Returns its worktree. With `reported` false the round is built but
    859-    holds no report, snapshot or review yet, as when the builder's `check` runs (587)."""

### Call 199

Command:
    grep -E "^FAILED" /tmp/651-train2.log | sed -E 's/^FAILED tests\/test_train.py::([a-z_]+).*/\1/' | sort -u | while read t; do ln=$(grep -n "^def $t(" tests/test_train.py | cut -d: -f1); echo "== $t $ln"; sed -n "$ln,$((ln+60))p" tests/test_train.py | grep -m3 -E "_begin\(|_loop\(|cmd_train.*run|autopilot" ; done; grep -n "^def _begin" -A12 tests/test_train.py
Exit: 0
Output:
    == test_train_run_records_each_step 3092
        _begin(root, capsys)
        code, out, err = _loop(root, capsys)
    == test_train_run_stops_at_a_kept_change_and_resumes 3370
        _begin(root, capsys)
        code, out, _ = _loop(root, capsys)
        code, out, _ = _loop(root, capsys)
    991:def _begin(root: Path, capsys, by: str = "auto", *idents: str) -> dict:
    992-    """Begin a train over `idents`, or over every ready change."""
    993-    names = list(idents) or [r["change"] for r in factory.parking.ready(root)]
    994-    code, out = _run(capsys, factory.train.cmd_train, root, begin=names, by=by)
    995-    assert code == 0 and out["state"] == "begun", out
    996-    return out
    997-
    998-
    999-def _keeping(name: str):
    1000-    """Stand-ins for a landing round in which change `name`'s behaviour check asks for a change
    1001-    and the arbiter keeps it; every other reply passes."""
    1002-
    1003-    def review(folder: Path, n: int, role: str) -> None:

### Call 200

Command:
    grep -n "security\|sensitive\|config.toml" tests/test_train.py | wc -l; grep -n "security" tests/test_train.py | head; grep -n '"sensitive\|sensitive =' tests/test_train.py | head
Exit: 0
Stages: 0 0
Output:
          62
    4350:        "- [ ] D4 (security round 2, finding): the token reaches the log\n",
    4660:        lines.append(f"\n[review]\nsensitive = {json.dumps(sensitive)}\n")
    4789:    ids=["no-build", "when-unset", "when-matches", "when-misses", "sensitive", "bad-regex"],
    5088:    ids=["build-when", "sensitive", "moved-base", "changed-batch"],
    7079:        config.read_text(encoding="utf-8") + '\n[review]\nsensitive = ["bad.txt"]\n',
    8240:        '[commands]\ncheck = "true"\n\n[review]\nsensitive = ["bb.txt"]\n', encoding="utf-8"
    9041:    root, trees, names = _of_two(tmp_path, capsys, config='\n[review]\nsensitive = ["cc.txt"]\n')
    9185:    root, trees, names = _of_two(tmp_path, capsys, config='\n[review]\nsensitive = ["dd.txt"]\n')
    9232:    assert f"sensitive paths: none: {factory.train.NO_ADDITION_BEFORE}." in prompt, prompt

### Call 201

Command:
    grep -n "^def _three" -A25 tests/test_train.py; grep -n "^def _sensitive" -A15 plugins/factory/scripts/factory.py
Exit: 0
Output:
    1045-    """R1: change 1 goes onto the base branch's tip and change k onto stacked commit k−1, each
    1046-    rebased in its own worktree; `<trunk>..<k>` holds exactly changes 1..k's commits.
    1047-
    1048-    310 R1: at the train's first `close`, one more reading asks git each question the memo keeps
    1698:def _sensitive(root: Path, base: str) -> list[str]:
    1699-    return _review_list(root, base, "sensitive")
    1700-
    1701-
    1702-def _irreversible(root: Path, base: str) -> list[str]:
    1703-    return _review_list(root, base, "irreversible")
    1704-
    1705-
    1706-def _base_command(root: Path, base: str, key: str) -> str | None:
    1707-    """`[commands] <key>` as the base branch holds it (`check`, `build`, `build_when`), never this
    1708-    checkout's: a change can't edit the gate it is judged by. None when the base branch names
    1709-    none, or only blanks."""
    1710-    try:
    1711-        data = tomllib.loads(_git(root, "show", f"{base}:{SDLC_CONFIG.as_posix()}") or "")
    1712-    except tomllib.TOMLDecodeError:
    1713-        return None

### Call 202

Command:
    grep -n "^def _base\b\|^def _base(" -A14 plugins/factory/scripts/factory.py; grep -n "^def _review_list" -A14 plugins/factory/scripts/factory.py
Exit: 0
Output:
    1589-    try:
    1590-        data = tomllib.loads((main_checkout(root) / SDLC_CONFIG).read_text(encoding="utf-8"))
    1591-    except (OSError, tomllib.TOMLDecodeError):
    1592-        data = {}
    1593-    git = data.get("git")
    1601:def _review_list(root: Path, base: str, key: str) -> list[str]:
    1602-    """`[review] <key>` as the base branch holds it, never this checkout's: a change can't lighten
    1603-    its own review by editing the list."""
    1604-    try:
    1605-        data = tomllib.loads(_git(root, "show", f"{base}:{SDLC_CONFIG.as_posix()}") or "")
    1606-    except tomllib.TOMLDecodeError:
    1607-        return []
    1608-    review = data.get("review")
    1609-    listed = review.get(key) if isinstance(review, dict) else None
    1610-    return [p for p in listed if isinstance(p, str)] if isinstance(listed, list) else []
    1611-
    1612-
    1613-# `[docs] context`'s default, a copy of `sdlc.py`'s `CONFIG_KEYS`, pinned by a test: what a host
    1614-# that sets no `[docs]` has its docs reviewer read.
    1615-CONTEXT_DEFAULT = ("CLAUDE.md", ".claude/CLAUDE.md", "AGENTS.md")

### Call 203

Command:
    timeout 600 uv run --group dev pytest -q tests/test_train.py::test_a_kept_landing_change_ejects_only_its_change 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed in 10.55s

### Call 204

Command:
    grep -E "^FAILED" /tmp/651-train.log | sed -E 's/^FAILED tests\/test_train.py::([a-z_]+).*/\1/' | sort -u | while read t; do ln=$(grep -n "^def $t(" tests/test_train.py | cut -d: -f1); echo "== $t $ln"; sed -n "$ln,$((ln+40))p" tests/test_train.py | grep -m3 -nE "_three\(|_repo\(|_of_two\(|_two_faults\(|_red_middle\(|root, trees = |= _[a-z_]+\(tmp_path" ; done
Exit: 0
Output:
    26:    root, trees = _three(other, check="true")
    == test_each_loop_stops_the_train 7351
    18:    root, trees = _three(b, check="true", n=2)
    28:    root, trees = _three(b2, check="true", n=2)
    == test_kept_lines_alone_patch_and_other_stops_eject 7020
    6:    root, trees = _three(tmp_path, check="true")
    23:    root, trees = _three(other, check="true", n=2)
    == test_no_reuse_without_a_valid_build_when 5126
    4:    bb, readings = _kept_then_fixed(tmp_path, capsys, "docs/bb.md", when=when)
    41:    bb, readings = _kept_then_fixed(tmp_path, capsys, "docs/bb.md", before=before)
    == test_the_question_says_the_batch_is_stacked_and_gated_once 959
    == test_the_step_memos_change_no_step 6670
    14:        root, _ = _three(tmp_path / name, check="test ! -f bb.txt", n=2)
    == test_train_run_cancels_between_steps 3831
    6:    root, trees = _three(tmp_path, check="true", n=2)
    36:    root = _repo(tmp_path, "true")
    == test_train_run_records_each_step 3103
    5:    root = _repo(tmp_path, check="true")
    == test_train_run_stops_at_a_kept_change_and_resumes 3381
    6:    root, trees = _three(tmp_path, check="true", n=2)

### Call 205

Command:
    cp tests/test_train.py /tmp/651-test_train.backup.py && for f in _round_called _kept_then_fixed _build_repo _conflicting _of_two _red_saying _red_middle; do ln=$(grep -n "^def $f(" tests/test_train.py | cut -d: -f1); echo "== $f $ln"; sed -n "$ln,$((ln+25))p" tests/test_train.py | grep -nE "_three\(|_repo\(|check=|config" | head -5; done
Exit: 0
Output:
    == _round_called 8338
    4:    root, trees = _three(tmp_path, check="true", n=n)
    == _kept_then_fixed 4919
    17:    root = _build_repo(tmp_path, build="true", when=when, sensitive=sensitive)
    == _build_repo 4655
    1:def _build_repo(
    10:    root = _repo(tmp_path, check=check)
    18:    (root / ".sdlc" / "config.toml").write_text("".join(lines), encoding="utf-8")
    == _conflicting 1751
    6:    root = _repo(tmp_path, check)
    == _of_two 8931
    1:def _of_two(tmp_path: Path, capsys, by: str = "person", config: str | None = None) -> tuple:
    2:    """A train of two begun `by`, with the base branch's `config` appended to its own first,
    4:    root, trees = _three(tmp_path, check="true", n=2)
    5:    if config:
    6:        path = root / ".sdlc" / "config.toml"
    == _red_saying 8659
    4:    root = _repo(where, SAYS_FAIL)
    == _red_middle 6965
    4:    root = _repo(tmp_path, "test ! -f bad.txt")

### Call 206

Command:
    sed -n 4655,4680p tests/test_train.py; sed -n 4919,4945p tests/test_train.py
Exit: 0
Output:
        before=None,
    ) -> tuple[Path, list[dict]]:
        """Change bb (002), editing `src/`, which `build_when` (`^src/` unless given) calls the build
        for, lands alone on a base that moved, so its landing round is reviewed: the build passes at
        the tip, the review keeps a change and the train puts it back. The person's patch round builds
        the kept line by editing `fixed` (456). `how`: `same` reruns bb alone on the same base,
        `moved` after the base moves, `batch` with aa (001) stacked under it. `before(tree)` runs on
        bb's worktree before the rerun begins. Returns bb's worktree and the second train's
        readings."""
        root = _build_repo(tmp_path, build="true", when=when, sensitive=sensitive)
        aa = _ready(root, "aa", {"aa.txt": "aa\n"})
        bb = _ready(root, "bb", {"src/bb.py": "bb = 1\n"})
        _move(root, 1)
        _begin(root, capsys, "auto", "2")
        review, arbitrate = _keeping(bb.name)
        first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)
        assert ("build", bb.name) in [(r["next"], r.get("change")) for r in first], "built once"
        assert [e["change"] for e in first[-1]["ejected"]] == [bb.name], first[-1]
        _patched(bb, capsys, fixed)
        if how == "moved":

### Call 207

Command:
    sed -n 5098,5125p tests/test_train.py
Exit: 0
Output:
        base moved, or the batch changed; nothing is reused."""
        bb, readings = _kept_then_fixed(tmp_path, capsys, fixed, sensitive, how)
        assert readings[-1]["next"] == "done", readings[-1]
        steps = [(r["next"], r.get("change")) for r in readings]
        assert ("build", bb.name) in steps, steps
        assert not [r for r in readings if r.get("reused")], "nothing reused"
        record, text = _newest_build_record(bb)
        assert record != "build/land-1.build.md" and "Reused:" not in text, text


    def _ran_in_full(bb: Path, readings: list[dict]) -> None:
        """The second train named `build` for bb and reused nothing."""
        steps = [(r["next"], r.get("change")) for r in readings]
        assert ("build", bb.name) in steps, steps
        assert not [r for r in readings if r.get("reused")], "nothing reused"


    @needs_uv
    @pytest.mark.parametrize("when", [None, "("], ids=["when-unset", "bad-regex"])
    @pytest.mark.usefixtures("ejecting")

### Call 208

Command:
    sed -n 5085,5099p tests/test_train.py
Exit: 0
Output:
        assert factory.vouched_text(root, _folder(bb), record, text + "\n"), "vouched like any record"
        assert text.startswith("BUILD: PASS\n") and "Reused: land-1 attempt 1, build " in text, text
        assert "build: reused from land-1" in text and "Seconds:" not in text, text


    @needs_uv
    @pytest.mark.parametrize(
        "fixed, sensitive, how",
        [
            ("src/more.py", None, "same"),
            ("docs/bb.md", ["docs/"], "same"),
            ("docs/bb.md", None, "moved"),
            ("docs/bb.md", None, "batch"),
        ],
        ids=["build-when", "sensitive", "moved-base", "changed-batch"],

### Call 209

Command:
    cp tests/test_train.py /tmp/651-test_train.backup2.py && grep -E "^FAILED" /tmp/651-train.log | sed -E 's/^FAILED tests\/test_train.py::([a-z_]+).*/\1/' | sort -u > /tmp/651-names.txt && python3 - <<'EOF'
    import re
    from pathlib import Path
    p = Path("tests/test_train.py")
    t = p.read_text(encoding="utf-8")
    names = [n for n in open("/tmp/651-names.txt").read().split() if n != "test_the_question_says_the_batch_is_stacked_and_gated_once"]
    lines = t.split("\n")
    starts = {i for i, l in enumerate(lines) if l.startswith("def ") or l.startswith("@")}
    changed = []
    def span(name):
        i = next(i for i, l in enumerate(lines) if l.startswith(f"def {name}("))
        j = i + 1
        while j < len(lines) and not (lines[j].startswith("def ") or lines[j].startswith("@")):
            j += 1
        return i, j
    for name in names + ["_round_called"]:
        i, j = span(name)
        for k in range(i, j):
            l = lines[k]
            new = re.sub(r'(_three\([^()]*check="true"[^()]*)\)', r'\1, light=True)', l)
            new = re.sub(r'_repo\(tmp_path, check="true"\)', '_repo(tmp_path, check="true", light=True)', new)
            new = new.replace('light=True, light=True', 'light=True')
            if new != l:
                lines[k] = new; changed.append((name, new.strip()))
    t2 = "\n".join(lines)
    old = '    root = _build_repo(tmp_path, build="true", when=when, sensitive=sensitive)\n    aa = _ready('
    assert t2.count(old) == 1
    t2 = t2.replace(old, '    root = _build_repo(\n        tmp_path, build="true", when=when, sensitive=[*(sensitive or []), LIGHT_PATH]\n    )\n    aa = _ready(')
    changed.append(("_kept_then_fixed", "sensitive"))
    assert len(t2) > 100000
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(t2)
    for c in changed: print(c)
    EOF
    wc -l tests/test_train.py
Exit: 0
Output:
    ('test_a_gate_or_review_fault_is_never_retried', 'root, trees = _three(tmp_path, check="true", light=True)')
    ('test_a_green_train_of_three_gates_once', 'root, trees = _three(tmp_path, check="true", light=True)')
    ('test_a_killed_train_run_resumes', 'root, trees = _three(tmp_path, check="true", light=True)')
    ('test_a_landing_reask_with_no_mend_writes_a_vouched_reply', 'root, trees = _three(tmp_path, check="true", n=2, light=True)')
    ('test_a_move_mid_train_re_stacks_the_rest_and_counts_once', 'root = _repo(tmp_path, check="true", light=True)')
    ('test_a_register_only_move_lands_with_no_new_gate', 'root = _repo(tmp_path, check="true", light=True)')
    ('test_a_repeated_patcher_and_broken_pair_calls_the_marshal', 'root, trees = _three(where, check="true", n=2, light=True)')
    ('test_a_reply_still_unreadable_after_its_mend_ejects_only_that_change', 'root, trees = _three(tmp_path, check="true", n=2, light=True)')
    ('test_autopilot_s_train_never_opens_a_round', 'root, trees = _three(other, check="true", light=True)')
    ('test_autopilots_train_meets_the_marshals_checks', 'root, trees = _three(other, check="true", light=True)')
    ('test_each_loop_stops_the_train', 'root, trees = _three(b, check="true", n=2, light=True)')
    ('test_each_loop_stops_the_train', 'root, trees = _three(b2, check="true", n=2, light=True)')
    ('test_kept_lines_alone_patch_and_other_stops_eject', 'root, trees = _three(tmp_path, check="true", light=True)')
    ('test_kept_lines_alone_patch_and_other_stops_eject', 'root, trees = _three(other, check="true", n=2, light=True)')
    ('test_train_run_cancels_between_steps', 'root, trees = _three(tmp_path, check="true", n=2, light=True)')
    ('test_train_run_records_each_step', 'root = _repo(tmp_path, check="true", light=True)')
    ('test_train_run_stops_at_a_kept_change_and_resumes', 'root, trees = _three(tmp_path, check="true", n=2, light=True)')
    ('_round_called', 'root, trees = _three(tmp_path, check="true", n=n, light=True)')
    ('_kept_then_fixed', 'sensitive')
       10221 tests/test_train.py

### Call 210

Command:
    grep -n "reviewed by what it changes" tests/*.py
Exit: 0
Output:
    tests/test_patch_round.py:1224:    assert "full depth" not in said and "reviewed by what it changes" not in said, said

### Call 211

Command:
    sed -n 959,1000p tests/test_train.py | grep -n "viewed by\|by what" 
Exit: 0
Stages: 0 0
Output:
    15:        "too; up to 3 patch rounds a change, each gated and, beside its gate, reviewed by what "

### Call 212

Command:
    grep -n "^def test_a_put_back_change_takes_its_patch_into_its_landing_commit" -A12 tests/test_train.py | grep -n "_build_repo"; grep -n "^def test_the_step_memos_change_no_step" -A20 tests/test_train.py | grep "_three"
Exit: 0
Stages: 0 0
Output:
    9:4969-    root = _build_repo(tmp_path, build=None)
    6687-        root, _ = _three(tmp_path / name, check="test ! -f bb.txt", n=2)

### Call 213

Command:
    grep -E "^FAILED" /tmp/651-train.log | sed -E 's/^FAILED ([^ ]+).*/\1/' > /tmp/651-failed.txt; timeout 1700 uv run --group dev pytest -q $(cat /tmp/651-failed.txt) -p no:cacheprovider > /tmp/651-train3.log 2>&1; tail -2 /tmp/651-train3.log; grep -E "^FAILED" /tmp/651-train3.log | cut -c1-150
Exit: 0
Output:
    FAILED tests/test_train.py::test_the_step_memos_change_no_step - AssertionErr...
    3 failed, 33 passed in 322.09s (0:05:22)
    FAILED tests/test_train.py::test_a_green_train_of_three_gates_once - Assertio...
    FAILED tests/test_train.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit
    FAILED tests/test_train.py::test_the_step_memos_change_no_step - AssertionErr...

### Call 214

Command:
    grep -E "^E  |^tests/test_train.py:[0-9]+" /tmp/651-train3.log | cut -c1-400 | head -30
Exit: 0
Stages: 0 0 0
Output:
    E       AssertionError: 256 git calls in 13 readings
    E       assert 256 <= 255
    tests/test_train.py:1382: AssertionError
    E       AssertionError: {'under_way': True, 'next': 'done', 'change': None, 'worktree': None, ...}
    E       assert [] == ['001-bb']
    E
    E         Right contains one more item: '001-bb'
    E         Use -v to get more diff
    tests/test_train.py:4979: AssertionError
    E       AssertionError: 559 git processes
    E       assert 559 <= 547
    E        +  where 559 = len([('-C', '<tmp>/pytest-of-<user>/pytest-3312/test_the_step_memos_...the_step_memos_change_no_0/on/host/.claude/worktrees/001-aa', 'ls-files', '-z', '--others',
    tests/test_train.py:6706: AssertionError

### Call 215

Command:
    sed -n 1350,1385p tests/test_train.py; sed -n 6680,6712p tests/test_train.py
Exit: 0
Output:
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


    # The git calls the steps a driven train of three takes (`land`, `gate --land`, `land --close`)

### Call 216

Command:
    awk '/_ test_a_green_train_of_three_gates_once _/,/^tests\/test_train.py:[0-9]+: /' /tmp/651-train.log | grep -E "^E |^>|test_train.py:[0-9]+" | head; awk '/_ test_the_step_memos_change_no_step _/,/^tests\/test_train.py:[0-9]+: /' /tmp/651-train.log | grep -E "^E " | head -3 | cut -c1-300; grep -n "^READING_GIT_BOUND\|^TRAIN_GIT_BOUND\|^STEP_GIT_BOUND" -B4 tests/test_train.py
Exit: 0
Output:
    E       AssertionError: 559 git processes
    E       assert 559 <= 547
    E        +  where 559 = len([('-C', '<tmp>/pytest-of-<user>/pytest-3184/test_the_step_memos_...the_step_memos_change_no_0/on/host/.claude/worktrees/001-aa', 'ls-files', '-z', '--others',
    6213-# The git calls the plain readings of a driven train of three start, at most: under half the 743
    6214-# the same readings started before the memo (310 R2, notes.md's `## Gate time`). 329 on the base
    6215-# branch before 407, 242 with its cuts (407's notes.md, `## Reading profile (after)`), the bound
    6216-# that plus 5%.
    6217:READING_GIT_BOUND = 255
    --
    6665-# reading is kept a commit a process (`_base_file()`) and shown with the argv the base's other
    6666-# readers give, the bound that exactly. 546 with the marshal's plan and its call on the red tip
    6667-# (596), each reply read and its checked record vouched, the bound that exactly. 547 with the
    6668-# put-back's one `git status` for the edits left outside the ejected change's folder (634).
    6669:TRAIN_GIT_BOUND = 547
    --
    6715-# and the base's `factory.toml` read once a commit (388 R9, its notes.md), and 142 still with 407's
    6716-# cuts to the readings. Measured again at 156 on 2026-12-20 (487), on the base after 484 landed,
    6717-# whose calls had grown to meet the old bound exactly: the bound is that plus 10%, so the next
    6718-# change that adds a git call to a landing step has room.
    6719:STEP_GIT_BOUND = 171

### Call 217

Command:
    grep -n "^def git_calls" -A30 tests/*.py | head -40
Exit: 0
Stages: 0 0
Output:
    tests/factory_helpers.py-95-        mine = children or not in_process.inside()
    tests/factory_helpers.py-96-        if mine and isinstance(argv, (list, tuple)) and argv and argv[0] == "git":
    tests/factory_helpers.py-97-            calls.append(tuple(str(a) for a in argv[1:]))
    tests/factory_helpers.py-98-        return real(argv, *args, **kwargs)
    tests/factory_helpers.py-99-
    tests/factory_helpers.py-100-    monkeypatch.setattr(subprocess, "run", run)
    tests/factory_helpers.py-101-    return calls
    tests/factory_helpers.py-102-
    tests/factory_helpers.py-103-
    tests/factory_helpers.py-104-def session_through_run(monkeypatch) -> None:
    tests/factory_helpers.py-105-    """Run `_claude()`'s session through `subprocess.run` (629), with the arguments it was given
    tests/factory_helpers.py-106-    before the stop's poll, so a test standing in `subprocess.run` for `claude` still meets it;
    tests/factory_helpers.py-107-    a `TimeoutExpired` it raises reads as the session's timeout."""
    tests/factory_helpers.py-108-
    tests/factory_helpers.py-109-    def session(argv, cwd, share, told):
    tests/factory_helpers.py-110-        env = {**factory.child_env(share), **told}
    tests/factory_helpers.py-111-        try:
    tests/factory_helpers.py-112-            done = factory.subprocess.run(
    tests/factory_helpers.py-113-                argv, cwd=cwd, capture_output=True, encoding="utf-8", errors="replace",
    tests/factory_helpers.py-114-                stdin=subprocess.DEVNULL, timeout=factory.run_records.AGENT_TIMEOUT, env=env,

### Call 218

Command:
    timeout 600 uv run --group dev pytest -q tests/test_dbg651.py 2>&1 | grep -E "^CALLS" | head -20
Exit: 0
Stages: 1 0 0
Output:
    CALLS 401 -
    CALLS 28 _train_verdicts
    CALLS 24 _rounds_at_depth
    CALLS 24 land_parts > _rounds_at_depth

### Call 219

Command:
    grep -n "^def land_parts" -A60 plugins/factory/scripts/landing.py | grep -n "rounds_at_depth\|trim\|def \|_judge\|depth" ; grep -n "_rounds_at_depth" plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py | head -20
Exit: 0
Stages: 0 0
Output:
    1:658:def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:
    19:676-    round whose full-depth behaviour review lets the landing leave its own out after a clean
    20:677-    rebase and a green gate (`trim`, `trim_round()`, 651 R4, else None): shown, never a risk
    plugins/factory/scripts/landing.py:327:        rounds, _, _ = factory._rounds_at_depth(root, folder, cfg)
    plugins/factory/scripts/landing.py:612:    return factory.agent_findings(factory._rounds_at_depth(root, folder, cfg)[0])
    plugins/factory/scripts/landing.py:730:    rounds, _, run = factory._rounds_at_depth(where, folder, cfg or factory.load_config(where)[0])
    plugins/factory/scripts/landing.py:1218:    rounds, _, _ = factory._rounds_at_depth(root, folder, cfg)
    plugins/factory/scripts/landing.py:3639:        factory.write_findings(folder, factory._rounds_at_depth(root, folder, cfg)[0] + landing)
    plugins/factory/scripts/landing.py:4314:    the run (from its restart or upgrade, `_rounds_at_depth()`'s `run`) holds a behaviour reply
    plugins/factory/scripts/landing.py:4392:    rounds, _, run = factory._rounds_at_depth(root, folder, cfg)
    plugins/factory/scripts/factory.py:3293:def _rounds_at_depth(root: Path, folder: Path, cfg: dict) -> tuple[list[dict], list[str], dict]:
    plugins/factory/scripts/factory.py:3422:    and the upgrade's, as `_rounds_at_depth()` reads them) to the newest; an earlier run's were
    plugins/factory/scripts/factory.py:5337:    rounds, _, _ = _rounds_at_depth(root, folder, cfg)

### Call 220

Command:
    sed -n 600,615p plugins/factory/scripts/landing.py; sed -n 685,760p plugins/factory/scripts/landing.py
Exit: 0
Output:
                         "default": d["options"][0]["option"] if d["options"] else None,
                         "reason": confirms.get(d["id"])} for d in ledger
                        if d["open"] and d["kind"] == "default"],
            "settled": [{"id": d["id"], "text": d["text"], "reason": d["settled"]} for d in ledger
                        if d["settled"]],
            "recover": [recover_item(subject, way) for subject, way in recover],
            "nits": nits,
            # The reviewers the build rounds left out on the builder's word (569 R12), as the run's
            # last reading recorded them: shown alone, never a signal.
            "skipped": skipped_reviewers(folder),
            "left_out": left_out_reviewers(folder),
            "trim": trim,
            "escalations": escalation_lines(root or folder.parents[2], folder, ledger),
            # The approver's notes to see at the landing (465 R1, R3), and each look the person asked
            # to file (R7).
            "shown": decision_shown(folder),
            "filed": look_filings(root or folder.parents[2], ledger),
            # What its agents told the person, unread (479 R5): the yes reads them.
            "findings": open_findings(ledger),
        }  # fmt: skip

### Call 221

Command:
    grep -n "land_parts(" plugins/factory/scripts/*.py scripts/*.py | grep -v "def land_parts"
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:897:    its own (`TRIMMED_SAID`, 651 R4), then each part `land_parts()` gives it, only those it
    plugins/factory/scripts/landing.py:1144:    approver: <reason>)`, each of the last two only when `land_parts()` has it."""
    plugins/factory/scripts/landing.py:1666:    checks only when they haven't passed on the build as it stands (`land_parts()`, 308 D3) or
    plugins/factory/scripts/landing.py:1721:    parts = land_parts(folder, pre, worktree, cfg)
    plugins/factory/scripts/landing.py:2147:        "intent": intent_parts(folder), **land_parts(folder, pre or {}, worktree, cfg),
    plugins/factory/scripts/landing.py:2171:    with its signals, what it is (`intent_parts()`), what the yes approves for it (`land_parts()`),
    plugins/factory/scripts/landing.py:2809:    (`land_parts()`'s `nits`) as a `[nit]` with its
    plugins/factory/scripts/landing.py:2811:    `file as …` (`land_parts()`'s `filed`, 465 R7) as an `[idea]` or a `[bug]`, opening with
    plugins/factory/scripts/landing.py:2819:    parts = land_parts(folder, pre, root, cfg)

### Call 222

Command:
    grep -n "nit_findings" plugins/factory/scripts/*.py tests/*.py | head; sed -n 658,690p plugins/factory/scripts/landing.py | grep -n "rounds\|run\b\|where"; uv run --group dev ruff check plugins/factory/scripts/landing.py | tail -2; timeout 600 uv run --group dev pytest -q tests/test_dbg651.py 2>&1 | grep -E "^CALLS" | head
Exit: 0
Stages: 1 0 0
Output:
    plugins/factory/scripts/landing.py:609:def nit_findings(root: Path, folder: Path, cfg: dict) -> list[dict]:
    plugins/factory/scripts/landing.py:673:    entries (`nit_findings()`'s `file`, with the line the question shows of each); the reviewers
    plugins/factory/scripts/landing.py:1816:        past = sum(i["reason"] == factory.CAP_REASON for i in nit_findings(worktree, folder, cfg))
    tests/test_autopilot.py:282:    monkeypatch.setattr(L, "nit_findings", lambda root, folder, cfg: [])
    All checks passed!
    CALLS 401 -
    CALLS 28 _train_verdicts
    CALLS 24 _rounds_at_depth
    CALLS 12 land_parts > _rounds_at_depth

### Call 223

Command:
    sed -n 265,300p tests/test_autopilot.py
Exit: 0
Output:
        monkeypatch.setattr(L, "resolution_signals", lambda root, folder, cfg: ["one", "two"])
        monkeypatch.setattr(L, "nit_findings", lambda root, folder, cfg: [])
        monkeypatch.setattr(L, "read_impact", lambda folder: "breaking")
        monkeypatch.setattr(L, "run_probe", lambda tree, command: ("refused", '"table empty"'))
        monkeypatch.setattr(L, "base_deploy", lambda tree: "make deploy {id}")  # 448 R12
        sets = [{"key": "git.push", "base": "unset", "lands": '["close"]'}]
        monkeypatch.setattr(L, "close_keys_set", lambda tree: (sets, None))  # 452 R4
        _ledger(
            folder,
            DEFAULT_LINE,
            "- [x] D2 (code round 1, default): Log it? → settled by the approver: the spec says",
            "- [ ] D3 (code round 1, finding): The spec's R2 assumes one draft per user.",
        )
        # 456 R7: landing round 2 kept a change no patch round has built.
        kept = folder / "reviews" / "land-2"
        kept.mkdir(parents=True)
        (kept / "behaviour.md").write_text("VERDICT: CHANGES\n- CHANGE: a.py:1: say more\n", "utf-8")
        (kept / "verified.md").write_text("- KEPT: behaviour: a.py:1: say more\n", encoding="utf-8")
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "autopilot.md").write_text(

### Call 224

Command:
    rm tests/test_dbg651.py; timeout 900 uv run --group dev pytest -q tests/test_train.py::test_a_green_train_of_three_gates_once tests/test_train.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | grep -E "^E  |passed|failed|test_train.py:[0-9]+:" | cut -c1-300 | head
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'done', 'change': None, 'worktree': None, ...}
    E       assert [] == ['001-bb']
    E
    E         Right contains one more item: '001-bb'
    E         Use -v to get more diff
    tests/test_train.py:4979: AssertionError
    1 failed, 2 passed in 25.02s

### Call 225

Command:
    sed -n 4958,4990p tests/test_train.py
Exit: 0
Output:
        folder = _folder(bb)
        _move(root, 1)
        # Autopilot's train ejects on kept lines; a person's or an auto one patches in place (581 R2).
        monkeypatch.setattr(factory, "by_refusal", lambda *a: None)
        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        _begin(root, capsys, "autopilot")
        review, arbitrate = _keeping(bb.name)
        first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)
        assert [e["change"] for e in first[-1]["ejected"]] == [bb.name], first[-1]
        monkeypatch.undo()
        (bb / "stray.txt").write_text("there before\n", encoding="utf-8")
        _patched(bb, capsys, "bb.txt")
        _begin(root, capsys, "person", "001")
        reading = _run(capsys, factory.train.cmd_train, root)[1]
        assert (reading["next"], reading["change"]) == ("commit", bb.name), reading
        assert reading["changes"][bb.name]["pre"] is None, "named before pre is set"

        code, out = _run(capsys, factory.landing.cmd_land, bb, "001", "person")
        assert code == 1 and "stray.txt" in out["refusals"][0], out
        (bb / "stray.txt").unlink()

### Call 226

Command:
    timeout 900 uv run --group dev pytest -q tests/test_train.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit 2>&1 | grep -E "^E  |passed|failed|test_train.py:[0-9]+:" | cut -c1-300 | head
Exit: 0
Stages: 0 0 0 0
Output:
    1 passed in 9.12s

### Call 227

Command:
    timeout 2400 uv run --group dev pytest -q tests/test_land.py -p no:cacheprovider > /tmp/651-land.log 2>&1; tail -2 /tmp/651-land.log; grep -E "^FAILED" /tmp/651-land.log | cut -c1-150
Exit: 0
Stages: 0 0
Output:
    FAILED tests/test_land.py::test_only_a_kept_change_goes_back_to_the_factory
    6 failed, 356 passed in 230.06s (0:03:50)
    FAILED tests/test_land.py::test_a_rebased_change_is_gated_by_the_script_before_its_review
    FAILED tests/test_land.py::test_the_landing_question_names_only_what_the_batch_holds
    FAILED tests/test_land.py::test_a_rebased_change_runs_its_checks_again_before_its_review
    FAILED tests/test_land.py::test_the_landing_step_record_reads_back_what_it_writes
    FAILED tests/test_land.py::test_a_kept_landing_names_the_patch_round_and_only_a_resolution_gets_a_full_review
    FAILED tests/test_land.py::test_only_a_kept_change_goes_back_to_the_factory

### Call 228

Command:
    grep -E "^E  |^tests/test_land.py:[0-9]+: " /tmp/651-land.log | cut -c1-300 | head -40
Exit: 0
Stages: 0 0 0
Output:
    E       AssertionError: {'change': '001-checked', 'round': 1, 'reviews': {}, 'missing': [], ...}
    E       assert ('accept' == 'accept'
    E
    E           accept and [] == ['behaviour']
    E
    E         Right contains one more item: 'behaviour'
    E         Use -v to get more diff)
    tests/test_land.py:4759: AssertionError
    E       AssertionError: assert {'step': 'rev...imit': 3, ...} == {'step': 'rev...imit': 3, ...}
    E
    E         Omitting 9 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'left_out': []}
    E         Use -v to get more diff
    tests/test_land.py:6561: AssertionError
    tests/test_land.py:7178:
    E       KeyError: 'depth'
    tests/test_land.py:7408:
    tests/test_land.py:7400: in stop
    E       KeyError: 'depth'

### Call 229

Command:
    sed -n 7160,7180p tests/test_land.py; sed -n 7390,7410p tests/test_land.py
Exit: 0
Output:
        rebased, acceptance checks failing as stacked, a record the ledger doesn't vouch for, a reply
        unread after its mend and reask, a second conflict, and land-check's exclusions. None names
        `yes, with a change`."""
        import inspect

        L = factory.landing
        _verdict_alone(monkeypatch)

        def stop(folder: Path) -> str:
            out = L.land_verdict(tmp_path, folder, {}, 1)
            assert out["next"] == "stop", out
            return "; ".join(out["problems"])

        said = {}
        red = tmp_path / "001-red"
        _land_round(red, 1)
        monkeypatch.setattr(L, "_land_gate_state", lambda *a, **k: {"current": "FAIL", "exit": 2})
        said["gate"] = stop(red)
        monkeypatch.setattr(L, "_land_gate_state", lambda *a, **k: None)
        checks = tmp_path / "002-checks"

### Call 230

Command:
    grep -n "def _verdict_alone" -A16 tests/test_land.py
Exit: 0
Output:
    7153:def _verdict_alone(monkeypatch) -> None:
    7154-    """`land_verdict()` read on a bare folder: every reviewer at depth is behaviour and code, no
    7155-    gate, no agent's edit, and every reply's evidence holds."""
    7156-    run = {"reviewers": ["behaviour", "code"]}
    7157-    monkeypatch.setattr(factory, "_rounds_at_depth", lambda root, folder, cfg: ([], [], run))
    7158-    monkeypatch.setattr(factory, "edit_problems", lambda root, folder: [])
    7159-    monkeypatch.setattr(factory.evidence, "evidence_problems", lambda *a: [])
    7160-    monkeypatch.setattr(factory.landing, "_land_gate_state", lambda *a, **k: None)
    7161-
    7162-
    7163-@pytest.mark.portable
    7164-def test_a_kept_landing_names_the_patch_round_and_only_a_resolution_gets_a_full_review(
    7165-    tmp_path, monkeypatch
    7166-) -> None:
    7167-    """456 R19: a kept landing round names the patch round, `/sdlc-factory:build <NNN>`, then the
    7168-    landing, every time, never `yes, with a change` or a ship by hand; a landing round's full set
    7169-    of reviewers is wanted only with `runs/land-resolved`, never for an old fix's ask file."""

### Call 231

Command:
    sed -n 560,600p tests/test_land.py; grep -n "^def _gated" -A25 tests/test_land.py | head -35
Exit: 0
Stages: 0 0
Output:
    2860-    _git(root, "commit", "-q", "-m", "a gate")
    2861-    return root
    2862-
    2863-
    2864-def _verdict(role: str, verdict: str = "PASS", changes: tuple[str, ...] = ()) -> str:
    2865-    lines = [f"VERDICT: {verdict}", *(f"- CHANGE: {c}" for c in changes)]
    2866-    evidence = (
    2867-        "\n## Evidence\n$ true\nexit: 0\n" if role in factory.evidence.RUNS_THE_CHANGE else ""
    2868-    )
    2869-    return "\n".join(lines) + "\n" + evidence
    2870-
    2871-
    2872-@needs_uv
    2873-def test_a_landing_resolution_counts_until_its_review_passes(tmp_path, capsys) -> None:
    2874-    """R11: a resolution made while landing is a signal until `land-verdicts` for its round says
    2875-    `pass`: missing a reviewer, or with a change the arbiter kept, it still asks. Once passed it
    2876-    stays passed when the landing's own record moves `HEAD`. A marker with no round, written
    2877-    before the round was recorded, always asks."""
    2878-    root = _gated(tmp_path)
    2879-    tree = _ready(root, "resolved", "resolved's one")

### Call 232

Command:
    sed -n 4725,4760p tests/test_land.py
Exit: 0
Output:
        rebased, after a green gate and before any review; a red check is a stop."""
        root = _repo(tmp_path)
        _config(root, '[commands]\ncheck = "true"\n')
        tree = _ready(root, "checked", "checked's one")
        folder = _folder(tree)
        (folder / "checks.md").write_text(
            CHECKS.replace("```sh\ntrue", "```sh\ntest ! -f broken.txt"), encoding="utf-8"
        )
        assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
        (root / "elsewhere.txt").write_text("moved on\n", encoding="utf-8")
        _git(root, "add", "elsewhere.txt")
        _git(root, "commit", "-q", "-m", "main moves on")

        assert _stack(root, tree, capsys, "person")["state"] == "stacked"
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "gate", out
        assert _run(capsys, factory.cmd_gate, tree, "001", True)[0] == 0
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "accept" and out["missing"] == ["behaviour"], out
        assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0

### Call 233

Command:
    sed -n 1525,1545p tests/test_land.py; sed -n 6535,6570p tests/test_land.py
Exit: 0
Output:
            and (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8") == before
        ), "a reading alone writes nothing"
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001", True)
        stop = _land_step(folder)
        assert (stop["step"], stop["after"], stop["round"]) == ("stop", "gate", 1), stop
        assert stop["problems"] == out["problems"] and "ship it by hand" in stop["problems"][0]


    @pytest.mark.portable
    def test_the_landing_step_record_reads_back_what_it_writes() -> None:
        out = {"step": "review", "round": 2, "moves": 1, "limit": 3}
        text = factory.land_step_text(out, "2026-11-18T10:00:00Z")
        assert factory.run_records.read_land_step(text) == {
            "step": "review", "round": 2, "moves": 1, "limit": 3,
            "since": "2026-11-18T10:00:00Z", "after": None, "problems": [], "train": None,
            "waits": None,
        }  # fmt: skip
        stop = {"step": "stop", "round": None, "moves": 0, "limit": 3}
        text = factory.land_step_text(stop, "2026-11-18T10:00:00Z", "ship", ["it broke\nbadly"])
        read = factory.run_records.read_land_step(text)

### Call 234

Command:
    grep -n "beside its gate, reviewed by what\|reviewed by what it changes\|reviewed by what" tests/test_land.py
Exit: 0
Output:
    1548:        "too; up to 3 patch rounds a change, each gated and, beside its gate, reviewed by what "
    1585:        "too; up to 3 patch rounds a change, each gated and, beside its gate, reviewed by what "

### Call 235

Command:
    grep -E "^FAILED" /tmp/651-land.log | sed -E 's/^FAILED ([^ ]+).*/\1/' > /tmp/651-lfailed.txt; timeout 900 uv run --group dev pytest -q $(cat /tmp/651-lfailed.txt) 2>&1 | grep -E "^E  |passed|failed|test_land.py:[0-9]+:" | cut -c1-300 | head -20
Exit: 0
Output:
    tests/test_land.py:590:
    E       AssertionError: {'change': '001-gated', 'state': 'refused', 'refusals': ["the gate is the person's: no snapshot of its last review"], 'filed_nits': []}
    E       assert (1, 'refused') == (0, 'committed')
    E
    E         At index 0 diff: 1 != 0
    E         Use -v to get more diff
    tests/test_land.py:4795: AssertionError
    1 failed, 5 passed in 2.88s

### Call 236

Command:
    sed -n 586,594p tests/test_land.py; grep -n "^def _stack" -A8 tests/test_land.py
Exit: 0
Output:
        (root / "elsewhere.txt").write_text("moved on\n", encoding="utf-8")
        _git(root, "add", "elsewhere.txt")
        _git(root, "commit", "-q", "-m", "main moves on")

        out = _stack(root, tree, capsys)
        assert (out["state"], out["round"]) == ("stacked", 1), out
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "gate" and out["gate"]["command"] == "test ! -f broken.txt", out
        code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
    4789:def _stack(root: Path, tree: Path, capsys, by: str = "auto") -> dict:
    4790-    """The change landed and stacked on the base through a train of one, as the skill does it:
    4791-    `land --by` (committed), then the stack the reading names. Returns the stack's output, state
    4792-    `stacked` with its round when the base moved, else the reading, `next: close`."""
    4793-    num = tree.name.split("-")[0]
    4794-    code, out = _run(capsys, factory.landing.cmd_land, tree, num, by)
    4795-    assert (code, out["state"]) == (0, "committed"), out
    4796-    _train(root, capsys, [tree], by)
    4797-    code, reading = _run(capsys, factory.train.cmd_train, root)

### Call 237

Command:
    timeout 900 uv run --group dev pytest -q tests/test_land.py::test_a_rebased_change_is_gated_by_the_script_before_its_review 2>&1 | grep -E "^E  |passed|failed|test_land.py:[0-9]+:" | cut -c1-300 | head
Exit: 0
Stages: 0 0 0 0
Output:
    1 passed in 1.73s

### Call 238

Command:
    ls tests/ | grep -E "^test_(board|autopilot|land_|factory|patch|preflight|short|skills|feature|modules|windows|holding|parking|run_records|evidence|seed)" | tr '\n' ' '
Exit: 0
Stages: 0 0 0
Output:
    test_autopilot.py test_board_browser.py test_board.py test_evidence_record.py test_evidence.py test_factory_agent.py test_factory_decisions.py test_factory_depth.py test_factory_docs.py test_factory_edits.py test_factory_eval.py test_factor

### Call 239

Command:
    timeout 3500 uv run --group dev pytest -q -p no:cacheprovider tests/test_autopilot.py tests/test_board.py tests/test_evidence_record.py tests/test_evidence.py tests/test_factory_agent.py tests/test_factory_decisions.py tests/test_factory_depth.py tests/test_factory_docs.py tests/test_factory_edits.py tests/test_factory_gate.py tests/test_factory_loop.py tests/test_factory_park.py tests/test_factory_seed.py tests/test_factory_stop.py tests/test_factory_sweep.py tests/test_factory_tune.py tests/test_factory_ui.py tests/test_feature_map.py tests/test_holding.py tests/test_land_pr.py tests/test_modules.py tests/test_patch_lifecycle.py tests/test_patch_round.py tests/test_preflight.py tests/test_run_records.py tests/test_short_questions.py tests/test_skills.py tests/test_windows.py > /tmp/651-rest.log 2>&1; tail -2 /tmp/651-rest.log; grep -E "^FAILED" /tmp/651-rest.log | cut -c1-160
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bttqnqp3c. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-651-reviews-run-where-they-catch/7a3da204-1c4a-4948-8d06-49e98999227e/tasks/bttq

### Call 240

Command:
    git grep -n -i "reviewed by what it changes\|reviewed at full depth\|full-depth reviewers read its diff\|adds the test reviewer\|test reviewer at Tier 2\|and \"test\" for a Tier 2\|add the test reviewer too" -- README.md docs plugins scripts skills guide defaults templates | head
Exit: 0
Stages: 0 0
Output:
    docs/RETRO-SCORECARD.md:201:- **What:** the share of changes reviewed at full depth, security findings, changes landed with
    plugins/factory/scripts/landing.py:12:branch, so a change touching it is reviewed at full depth with the security reviewer, while a
    scripts/closing.py:24:`[review] sensitive`, read from the base branch, so a change touching it is reviewed at full depth

### Call 241

Command:
    git grep -n -i "behaviour review\|behaviour reviewer\|behaviour check" -- docs/*.md README.md plugins/factory/README.md | grep -i "land\|rebase" | cut -c1-220 | head -20
Exit: 0
Stages: 0 0 0 0
Output:
    plugins/factory/README.md:1402:                                likewise for the behaviour check's and the landing's replies,
    plugins/factory/README.md:1983:- **The behaviour reviewer joins the light depth**, since 125's miss was its own: the landing runs
    plugins/factory/README.md:1985:- **The landing's behaviour review runs only where it can catch something** (651): after every
    plugins/factory/README.md:1986:  rebase, but where a full-depth behaviour review passed the run's last round, no patch round is
    plugins/factory/README.md:2003:  behaviour review moves a catch to the landing rather than losing it. The retrospective's escape rate by

### Call 242

Command:
    sed -n 1980,2006p plugins/factory/README.md; git grep -n -i "after every rebase\|on every rebase\|each rebase" -- plugins/factory/README.md docs/REFERENCE.md plugins/factory/skills | cut -c1-220
Exit: 0
Stages: 1 0
Output:
      rebase, but where a full-depth behaviour review passed the run's last round, no patch round is
      done and the gate is green on its first run, no red at landing before it. Its one catch in 81
      landing rounds (556–644) came on a light change, which keeps it; `land-verdicts` names the
      review left out, and why, and the landing question and the board say so.
    - **The light depth runs no test reviewer** (651): it caught nothing there in the window, and its
      one catch came at the full depth.
    - **Every scaled reviewer runs on sonnet**, haiku nowhere unless `[models]` names it: 124's ui and
      ux reviewers were already in its rounds, so only the model could see more.
    - **The test reviewer stays out of a Tier 1's light rounds**: 129's miss came with the landing's
      rebase, which no build round sees, and a Tier 1 has no numbered requirements to read tests
      against.
    - **`[light] rounds` stays 2 and `rounds` 3**: each miss came from rounds that passed, not rounds
      that ran out.
    - **The builder may skip the added light reviewers, never `code`** (569): reviewers were the
      window's largest cost after the builder (2026-12-24: behaviour 103 runs, test 63 at Tier 2),
      and a diff that only edits prose or a test needs fewer of them. The builder has read the diff it
      wrote, and the landing still runs behaviour on every light change, so a skipped build-round
      behaviour review moves a catch to the landing rather than losing it. The retrospective's escape rate by
      panel (`chosen` against `light` and `full`) is the measure: a rise is the case for setting
      `[light] reviewers`, which makes nothing skippable.

### Call 243

Command:
    for i in $(seq 280); do grep -qE "[0-9]+ (passed|failed)" <(tail -c 300 /tmp/651-rest.log) && break; sleep 3; done; tail -c 1500 /tmp/651-rest.log | grep -E "^FAILED|passed|failed" | cut -c1-160
Exit: 0
Output:
    FAILED tests/test_factory_depth.py::test_readme_names_the_light_reviewers_and_models
    FAILED tests/test_factory_depth.py::test_the_build_question_names_ui_review_only_when_it_can_run[None]
    FAILED tests/test_factory_depth.py::test_a_full_run_never_reads_the_panel - A...
    FAILED tests/test_modules.py::test_patch_round_defines_no_constant - Assertio...
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    5 failed, 3939 passed, 87 skipped in 926.98s (0:15:26)

### Call 244

Command:
    grep -E "^E  |^tests/test_[a-z_]+.py:[0-9]+: " /tmp/651-rest.log | cut -c1-350 | head -50
Exit: 0
Stages: 0 0 0
Output:
    tests/test_factory_depth.py:219: AssertionError
    E       AssertionError: assert ('review it in up to 3 rounds, and, on a diff touching web/, *.css, the ui and ux reviewers, which start npm run dev, an arbiter' in 'Run the factory on 008-reopen-drafts: the builder plans and builds it, with
    E        +  where 'Run the factory on 008-reopen-drafts: the builder plans and builds it, with no gate configured, code, security, test ...en every command is on the read-only list, at most 35 agent runs, agents in auto, all left uncommitte
    tests/test_factory_depth.py:441: AssertionError
    E       AssertionError: assert {'skipped': [...left_out': []} == {'skipped': [..., 'why': None}
    E
    E         Omitting 3 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'left_out': []}
    E         Use -v to get more diff
    tests/test_factory_depth.py:1099: AssertionError
    E       AssertionError: ['factory = None', "RAISED_SOURCE_RE = re.compile('^([a-z]+) round \\\\d+$')", "NO_CODE_WHY = 'it changes nothing outs...e is no code to read'", "RED_ONLY_WHY = 'it answers a red gate and builds no kept line, which t
    E       assert ['factory = N...self judges'"] == ['factory = None']
    E
    E         Left contains 3 more items, first extra item: "RAISED_SOURCE_RE = re.compile('^([a-z]+) round \\\\d+$')"
    E         Use -v to get more diff
    tests/test_modules.py:910: AssertionError
    E           AssertionError: sdlc-factory:build's SKILL.md is 31725 bytes, past its 31700
    E           assert 31725 <= 31700
    tests/test_skills.py:1903: AssertionError

### Call 245

Command:
    sed -n 200,225p tests/test_factory_depth.py; grep -n "light rounds run\|light depth runs\|Tier 1's light\|Tier 2's light" plugins/factory/README.md | cut -c1-250
Exit: 0
Stages: 0 0
Output:
        want = ["code", "behaviour", "docs"]
        assert (out["depth"], out["missing"], out["limit"]) == ("light", want, 2)


    def test_readme_names_the_light_reviewers_and_models() -> None:
        """136 R6: the README's rule for a Tier 1 light run says the reviewers `light_reviewers()`
        gives and the model `model_for()` gives each scaled reviewer, and gives its reasons."""
        text = " ".join((ROOT / "plugins" / "factory" / "README.md").read_text("utf-8").split())
        cfg = factory.load_config(Path("/nonexistent"))[0]
        light = factory._listed(factory.light_reviewers(cfg, 1))
        assert f"a Tier 1's light rounds run the {light} reviewers" in text, light
        models = {
            factory.model_for(r, cfg, tier, level)
            for r in factory.SCALED
            for tier in (1, 2)
            for level in ("light", "full")
        }
    973:  a light round runs the code and behaviour reviewers, and the light depth runs no test reviewer
    1990:- **The light depth runs no test reviewer** (651): it caught nothing there in the window, and its
    1994:- **The test reviewer stays out of a Tier 1's light rounds**: 129's miss came with the landing's

### Call 246

Command:
    sed -n 966,980p plugins/factory/README.md; git diff plugins/factory/README.md | sed -n 1,40p
Exit: 0
Stages: 0 0
Output:
    -  reads the tests against the spec's numbered requirements, each only when the full depth runs it:
    -  a Tier 1's light rounds run the code and behaviour reviewers. The tier picks the reviewers,
    -  never the depth. **The builder lays out the panel.** With `[light] reviewers` unset, the run's
    +  either tier, the check a light change's landing runs again, only when the full depth runs it:
    +  a light round runs the code and behaviour reviewers, and the light depth runs no test reviewer
    +  at either tier, since it caught nothing there (651). The tier never picks the depth. **The builder lays out the panel.** With `[light] reviewers` unset, the run's
       first builder report (a restart's or an upgrade's first round, for its run) may leave out the
       reviewers added to `code`, one `- SKIP REVIEW: <reviewer>: <why>` line each, and the run's
       light rounds then run without them. The script writes the lines into a vouched
    @@ -1048,8 +1049,11 @@ preview name each answer with your words for it, each kept line, a carried fix a
     and review. After your yes, `patch` records what the round is sent and the tree it opens on,
     `build/patch-<k>.ask.md`,
     then the builder, resumed, builds it and says `- BUILT:` for each answer it built. The base
    -branch's `round_check` gates the round's own paths, the run's full-depth reviewers read its diff
    -only when it touches a `[review] sensitive` path or passes `[patch] review_lines`, and
    +branch's `round_check` gates the round's own paths, and its diff is reviewed only when it touches
    +a `[review] sensitive` path or passes `[patch] review_lines`, by the reviewers that raised what it
    +builds (each kept line's role, and the role whose line each answer answers), or the run's full
    +panel when none did (your words alone, a carried fix, a builder's or an approver's question); a
    +round that changes nothing outside the change folders is never reviewed (651). Then

### Call 247

Command:
    sed -n 420,445p tests/test_factory_depth.py; sed -n 1080,1102p tests/test_factory_depth.py
Exit: 0
Output:
        assert (out["depth"], out["missing"]) == ("light", today), case
        assert out["panel"]["skipped"] == [], case
        said = {
            "no record": "no build/round-1.panel.md",
            "unvouched": "isn't vouched",
            "unread": "didn't read",
            "nothing skippable": "nothing in this run's light panel",
        }
        assert said[case] in out["panel"]["why"], out["panel"]["why"]


    def test_a_full_run_never_reads_the_panel(tmp_path, capsys) -> None:
        """569 R6: a diff touching a `[review] sensitive` path runs every full reviewer, whatever
        round 1's report skips, and its panel is empty."""
        root = _change(tmp_path, 1, "build", config=LISTED)
        _touch(root, "src/secret/key.py")
        _panel_round(root, 1, SKIP_BEHAVIOUR)
        out = _verdicts(root, capsys)
        assert (out["depth"], out["missing"]) == ("full", [*FULL, "docs"])
        assert out["panel"] == {"skipped": [], "refused": [], "why": None}

### Call 248

Command:
    grep -n "screenshots match the base's" plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
    16052:SHOTS_MATCH = "its screenshots match the base's on every page and width"

### Call 249

Command:
    grep -n "which start {" -B2 -A3 plugins/factory/scripts/factory.py | head -20
Exit: 0
Stages: 0 0
Output:
    2353-        review += (
    2354-            f", and, on a diff touching {', '.join(ui['paths'])}, the ui and ux reviewers, "
    2355:            f"which start {ui['serve']}, each left out of a round whose screenshots match the "
    2356-            "base's"
    2357-        )
    2358-    # 454 R9: each role on Fable at the full depth, and what Fable spends.

### Call 250

Command:
    sed -n 890,912p tests/test_modules.py; sed -n 1885,1905p tests/test_skills.py
Exit: 0
Output:
        pointers to `assumed.md` and `--confirmed` sit in the steps that read every branch: by 5."""
        lines = len(BY_ID["sdlc:ship"].read_text(encoding="utf-8").splitlines())
        assert lines <= 488, f"ship's SKILL.md is {lines} lines"


    # 508 R8: each ceiling in bytes, the size the split left rounded up to the next 500.
    # 552 R3: build's came down from 51,000 when its prose was cut to 31,466 bytes.
    # 629: build's rose by 200 for the `rerun` rule and the pointers that name a stopped step.
    FACTORY_BUDGETS = {"sdlc-factory:build": 31_700, "sdlc-factory:land": 33_000}


    def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
        """508 R8: every run of the factory's build and land skills reads `SKILL.md` whole, and the
        supervisor runs them many times a session, so what only some runs need goes in a side file
        and `SKILL.md` can't regrow unseen. At the fork point build's was 90,474 bytes and land's
        38,696; the split left 50,565 and 32,892."""
        for name, ceiling in FACTORY_BUDGETS.items():
            size = BY_ID[name].stat().st_size
            assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"

### Call 251

Command:
    grep -n "RAISED_SOURCE_RE\|NO_CODE_WHY\|RED_ONLY_WHY" plugins/factory/scripts/*.py tests/*.py; grep -n "^RAISED_SOURCE_RE" -B6 -A8 plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    plugins/factory/scripts/patch_round.py:145:        if m := RAISED_SOURCE_RE.match(sources.get(ident, "")):
    plugins/factory/scripts/patch_round.py:152:    change folders is empty (`NO_CODE_WHY`), or a train opened it for a red gate and it builds no
    plugins/factory/scripts/patch_round.py:153:    kept line (`RED_ONLY_WHY`)."""
    plugins/factory/scripts/patch_round.py:155:        return NO_CODE_WHY
    plugins/factory/scripts/patch_round.py:157:        return RED_ONLY_WHY
    125-            f"it changes {lines} lines, past the base branch's [patch] review_lines {limit}",
    126-        )
    127-    return False, f"it changes {lines} lines and no sensitive path"
    128-
    129-
    130-# A ledger line's source as a reviewer's round writes it (`_reply_sources()`): `code round 2`.
    131:RAISED_SOURCE_RE = re.compile(r"^([a-z]+) round \d+$")
    132-# Why a patch round with no code to read, or a train round on a red alone, runs no review (651 R7).
    133-NO_CODE_WHY = "it changes nothing outside the change folders, so there is no code to read"
    134-RED_ONLY_WHY = "it answers a red gate and builds no kept line, which the gate itself judges"
    135-
    136-
    137-def raised_roles(ask: dict, ledger: list[dict]) -> list[str]:
    138-    """The reviewer roles that raised what a patch round builds (651 R5), in `REVIEWERS` order:
    139-    the role of each `KEPT:` line, and the raising role of each `ANSWER:` line, read from its

### Call 252

Command:
    grep -n "^import re\|re\.\(compile\|match\|search\|sub\)" plugins/factory/scripts/patch_round.py | head; grep -n "^PATCH_[A-Z_]* = \|^TRAIN_PATCHES" plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
    40:import re
    131:RAISED_SOURCE_RE = re.compile(r"^([a-z]+) round \d+$")
    743:        elif not head and path and line[:1] in "+-" and re.search(r"[A-Za-z0-9]", line[1:]):
    4452:PATCH_REVIEWED_RE = re.compile(r"^REVIEWED: (yes|no)\s*$")
    4455:PATCH_DONE_TREE_RE = re.compile(r"^DONE-TREE: ([0-9a-f]{40,64})\s*$")
    9245:PATCH_TASKS = ("patch", "patch-fix", "patch-review", "patch-mend", "patch-arbitrate")
    9248:PATCH_STEPS = ("build", "gate", "check", "fix", "review", "arbitrate", "mend", "done", "stop")
    9251:PATCH_TASK_STEP = {"patch": "build", "patch-fix": "fix", "patch-review": "review",
    9255:TRAIN_PATCHES = 3
    9257:PATCH_WORDS_RE = re.compile(r"^- \[x\] (R\d+) \(person, patch\): (.+?)\s*$")
    9259:PATCH_FIXES = 2

### Call 253

Command:
    sed -n 4448,4458p plugins/factory/scripts/factory.py
Exit: 0
Output:
        return f"reviews/round-{m.group(2)}/{m.group(1)}.md"


    # The end records' lines (R14); the ask record's (R10) are `run_records.py`'s (516 R12).
    PATCH_REVIEWED_RE = re.compile(r"^REVIEWED: (yes|no)\s*$")
    # A train round's done record (581 R12 (c)): the worktree's tree as it ended, for the next round's
    # undone-lines check; its `KEPT:` lines are `run_records.PATCH_KEPT_RE`'s.
    PATCH_DONE_TREE_RE = re.compile(r"^DONE-TREE: ([0-9a-f]{40,64})\s*$")
    # A builder's line naming a failure its round fixed (581 R12 (a)).
    FIXED_RE = re.compile(r"^\s*-\s*FIXED:\s*(.+?)\s*$")
    # The terms the landing showed, by kind, as `land_signals()` words each (581 R13).

### Call 254

Command:
    cp plugins/factory/scripts/patch_round.py /tmp/651-patch_round.bak && python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/patch_round.py")
    t = p.read_text(encoding="utf-8")
    pairs = [
        ("        if m := RAISED_SOURCE_RE.match(", "        if m := factory.RAISED_SOURCE_RE.match("),
        ("        return NO_CODE_WHY\n", "        return factory.NO_CODE_WHY\n"),
        ("        return RED_ONLY_WHY\n", "        return factory.RED_ONLY_WHY\n"),
    ]
    for old, new in pairs:
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    assert len(t) > 10000
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(t)
    EOF
    wc -l plugins/factory/scripts/patch_round.py; uv run --group dev ruff check plugins/factory/scripts/ | tail -3
Exit: 0
Stages: 1 0
Output:
        1055 plugins/factory/scripts/patch_round.py

    Found 3 errors.
    [*] 1 fixable with `--fix`.

### Call 255

Command:
    uv run --group dev ruff check plugins/factory/scripts/ 2>&1 | grep -E "^[A-Z][0-9]+|-->" | head
Exit: 0
Stages: 1 0 0
Output:
    E501 Line too long (161 > 100)
        --> plugins/factory/scripts/factory.py:4992:101
    E501 Line too long (101 > 100)
        --> plugins/factory/scripts/factory.py:5166:101
         --> plugins/factory/scripts/factory.py:12195:13

### Call 256

Command:
    sed -n '4992p;5166p' plugins/factory/scripts/factory.py | cut -c1-200; sed -n 12190,12198p plugins/factory/scripts/factory.py; uv run --group dev ruff check plugins/factory/scripts/ 2>&1 | sed -n '/12195/,+6p' | head; git stash list | head -2 >/dev/null; git show HEAD:plugins/factory/scripts/factory.py | uv run --group dev ruff check --stdin-filename f.py - 2>&1 | tail -2
Exit: 0
Stages: 0 0 0
Output:
            return emit({**out, "problem": _agent_wait_problem(e)}, 1)
        with hold:
            if task == "build" and base_shots_due(root, folder, cfg):
                # The base set, shot once before the change's first build (651 R12), under the shots'
                # own hold as a UI reviewer's are; a wait past its bound skips it, never the builder.
                with suppress(SlotWaitExpired):
                    with (
                        machine_pool.machine_slots(
                            root,
         --> plugins/factory/scripts/factory.py:12195:13
          |
    12193 |               # The base set, shot once before the change's first build (651 R12), under the shots'
    12194 |               # own hold as a UI reviewer's are; a wait past its bound skips it, never the builder.
    12195 | /             with suppress(SlotWaitExpired):
    12196 | |                 with (
    12197 | |                     machine_pool.machine_slots(
    12195 +             with (
    12196 +                 suppress(SlotWaitExpired), machine_pool.machine_slots(
    12197 +                     root,
    All checks passed!

### Call 257

Command:
    uv run --group dev ruff check . 2>&1 | tail -3; uv run --group dev ruff format --check . 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
         |                                                                                                     ^^

    Found 2 errors.
          |

    1 file would be reformatted, 540 files already formatted

### Call 258

Command:
    uv run --group dev ruff check . 2>&1 | grep -E "^[A-Z][0-9]+|-->" ; uv run --group dev ruff format --check . 2>&1 | grep -i "would reformat"
Exit: 0
Output:
    E501 Line too long (140 > 100)
        --> plugins/factory/scripts/factory.py:5170:101
    E501 Line too long (102 > 100)
        --> tests/test_factory_depth.py:1261:101

### Call 259

Command:
    sed -n 1255,1265p tests/test_factory_depth.py
Exit: 0
Output:
        _on_base(root, '[light]\nreviewers = ["code", "behaviour"]\n')
        assert "SKIP REVIEW" not in _first_prompt(root, capsys, monkeypatch)
        root = _change(tmp_path / "unlisted", 1, "plan")
        assert "SKIP REVIEW" not in _first_prompt(root, capsys, monkeypatch)


    # ---------------------------------------------------------------- the light depth's test review (651)


    def test_the_light_depth_runs_no_test_review(tmp_path, capsys) -> None:
        """651 R9: unset, the light depth gives `code` and `behaviour` at either tier, so the builder

### Call 260

Command:
    uv run --group dev ruff check . 2>&1 | grep -E "^[A-Z][0-9]+|-->|passed" ; uv run --group dev ruff format --check . 2>&1 | grep -iE "would reformat|already"
Exit: 0
Stages: 1 0
Output:
    E501 Line too long (135 > 100)
        --> plugins/factory/scripts/factory.py:5173:101
    1 file would be reformatted, 540 files already formatted

### Call 261

Command:
    uv run --group dev ruff check . 2>&1 | grep -E "^[A-Z][0-9]+|-->|passed" ; uv run --group dev ruff format --diff . 2>&1 | head -30
Exit: 0
Stages: 1 0
Output:
    All checks passed!
    --- plugins/factory/scripts/factory.py
    +++ plugins/factory/scripts/factory.py
    @@ -12195,7 +12195,12 @@
                 # own hold as a UI reviewer's are; a wait past its bound skips it, never the builder.
                 slots = (
                     machine_pool.machine_slots(
    -                    root, cfg["machine"], folder.name, "ui-agent", level, step="shots",
    +                    root,
    +                    cfg["machine"],
    +                    folder.name,
    +                    "ui-agent",
    +                    level,
    +                    step="shots",
                         record=folder,
                     )  # fmt: skip
                     if AGENT_HOLD.get("commands") is not None

    1 file would be reformatted, 540 files already formatted

### Call 262

Command:
    uv run --group dev ruff check . 2>&1 | tail -1 ; uv run --group dev ruff format --diff . 2>&1 | head -20
Exit: 0
Stages: 1 0
Output:
    Found 1 error.
    --- plugins/factory/scripts/factory.py
    +++ plugins/factory/scripts/factory.py
    @@ -12195,7 +12195,13 @@
                 # own hold as a UI reviewer's are; a wait past its bound skips it, never the builder.
                 slots = (
                     machine_pool.machine_slots(
    -                    root, cfg["machine"], folder.name, "ui-agent", level, step="shots", record=folder
    +                    root,
    +                    cfg["machine"],
    +                    folder.name,
    +                    "ui-agent",
    +                    level,
    +                    step="shots",
    +                    record=folder,
                     )
                     if AGENT_HOLD.get("commands") is not None
                     else nullcontext()

    1 file would be reformatted, 540 files already formatted

### Call 263

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py && uv run --group dev ruff check . 2>&1 | tail -1; uv run --group dev ruff format --check . | tail -1; git diff --stat | tail -1
Exit: 0
Stages: 0 0
Output:
    1 file reformatted
    All checks passed!
    541 files already formatted
     21 files changed, 1181 insertions(+), 293 deletions(-)
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 264

Command:
    grep -E "^FAILED" /tmp/651-rest.log | sed -E 's/^FAILED ([^ ]+).*/\1/' | sed -E 's/\[.*//' | sort -u > /tmp/651-rfailed.txt; timeout 900 uv run --group dev pytest -q $(cat /tmp/651-rfailed.txt) tests/test_patch_round.py tests/test_factory_ui.py 2>&1 | grep -E "^E  |passed|failed|\.py:[0-9]+:" | cut -c1-250 | head
Exit: 0
Output:
    85 passed in 65.18s (0:01:05)

### Call 265

Command:
    grep -n "^def landing_reviewers" -A40 plugins/factory/scripts/landing.py
Exit: 0
Output:
    4374-    except OSError:
    4375-        text = ""
    4376-    old = factory.run_records.read_land_step(text)
    4377-    if old and (old["left_out"] == left_out or old["step"] in ("stop", "eject")):
    4378-        return
    4379-    factory._record_land(root, folder, "review", left_out=left_out)
    4380-
    4381-
    4382-def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:
    4383-    """Landing round `n`'s verdicts and the step it takes next, as `land-verdicts` emits them for
    4384-    the round under way: the one reading of whether a landing review passed, which
    4385-    `resolution_signals()` asks too, `settled` (see `_land_gate_state()`). Its `timed_out` names
    4386-    the acceptance checks that ran out of time when nothing else failed among them, else None: a
    4387-    problem still, worded apart from a failure, since running them again may be all it needs
    4388-    (529 R11)."""
    4389-    path = folder / "reviews" / f"land-{n}"
    4390-    # Every reviewer at the run's depth only for a resolved conflict (456 R19): an old fix's ask
    4391-    # file is read as none, since the landing never edits code.
    4392-    resolved = (folder / "runs" / "land-resolved").is_file()
    4393-    rounds, _, run = factory._rounds_at_depth(root, folder, cfg)

### Call 266

Command:
    timeout 600 uv run --group dev pytest -q tests/test_land.py::test_a_clean_full_depth_landing_runs_no_behaviour_review 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
            """651 R1, R3: a full-depth run whose last round's behaviour review passed, landed with a clean
    E       AssertionError: {'change': '001-mended', 'round': 1, 'reviews': {}, 'missing': ['behaviour'], ...}
    E       assert ('review', ['behaviour']) == ('pass', [])
    E

### Call 267

Command:
    timeout 600 uv run --group dev pytest -q "tests/test_land.py::test_the_landing_behaviour_review_still_runs_when" 2>&1 | grep -E "^FAILED|passed|failed|^E  .*assert" | cut -c1-200 | head
Exit: 0
Stages: 1 0 0 0
Output:
    E       assert ('pass' == 'review'
    E       assert ('pass' == 'review'
    FAILED tests/test_land.py::test_the_landing_behaviour_review_still_runs_when[red-earlier-round]
    FAILED tests/test_land.py::test_the_landing_behaviour_review_still_runs_when[red-train-entry]
    2 failed, 8 passed in 15.81s

### Call 268

Command:
    timeout 600 uv run --group dev pytest -q "tests/test_land.py::test_the_landing_behaviour_review_still_runs_when" 2>&1 | grep -E "^FAILED|passed|failed|^E  .*assert" | cut -c1-200 | head
Exit: 0
Stages: 1 0 0 0
Output:
    E       assert ('pass' == 'review'
    FAILED tests/test_land.py::test_the_landing_behaviour_review_still_runs_when[no-gate]
    1 failed, 9 passed in 8.27s

### Call 269

Command:
    timeout 600 uv run --group dev pytest -q "tests/test_land.py::test_the_landing_behaviour_review_still_runs_when" 2>&1 | grep -E "^FAILED|passed|failed|^E  .*assert" | cut -c1-200 | head
Exit: 0
Stages: 1 0 0 0
Output:
    E       assert ('pass' == 'review'
    FAILED tests/test_land.py::test_the_landing_behaviour_review_still_runs_when[resolved]
    1 failed, 9 passed in 8.79s

### Call 270

Command:
    timeout 600 uv run --group dev pytest -q "tests/test_land.py::test_the_landing_behaviour_review_still_runs_when" 2>&1 | grep -E "^FAILED|passed|failed" | cut -c1-200 | head -12
Exit: 0
Stages: 1 0 0 0
Output:
    FAILED tests/test_land.py::test_the_landing_behaviour_review_still_runs_when[light]
    FAILED tests/test_land.py::test_the_landing_behaviour_review_still_runs_when[changes]
    FAILED tests/test_land.py::test_the_landing_behaviour_review_still_runs_when[no-reply]
    FAILED tests/test_land.py::test_the_landing_behaviour_review_still_runs_when[unrun]
    FAILED tests/test_land.py::test_the_landing_behaviour_review_still_runs_when[patched-by-person]
    FAILED tests/test_land.py::test_the_landing_behaviour_review_still_runs_when[patched-by-train]
    6 failed, 4 passed in 9.08s

### Call 271

Command:
    grep -n "TRIMMED_SAID.format\|left_out_reviewers(folder)\|\"left out \" + \|record_left_out(" plugins/factory/scripts/landing.py | head; grep -n "left_out" scripts/board.py | head
Exit: 0
Stages: 0 0
Output:
    751:        "left_out": left_out_reviewers(folder),
    928:            said.append("left out " + ", ".join(f"{s['role']} ({s['why']})" for s in left))
    932:            lines.append(f"  {TRIMMED_SAID.format(n=c['trim'])}")
    4285:        record_left_out(root, folder, out["left_out"])
    4369:def record_left_out(root: Path, folder: Path, left_out: list[dict]) -> None:
    1085:            if left := rec.get("left_out"):
    1233:        if name == "review" and (out := rec.get("left_out")):

### Call 272

Command:
    timeout 600 uv run --group dev pytest -q tests/test_land.py::test_a_clean_full_depth_landing_runs_no_behaviour_review 2>&1 | grep -E "^E  |passed|failed" | cut -c1-250 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
            """651 R1, R3: a full-depth run whose last round's behaviour review passed, landed with a clean
    E       AssertionError: {'change': '001-mended', 'round': 1, 'reviews': {}, 'missing': [], ...}
    E       assert [] == [{'role': 'be...s first run'}]
    E

### Call 273

Command:
    sed -n 1228,1240p scripts/board.py; sed -n 925,934p plugins/factory/scripts/landing.py
Exit: 0
Output:
            # The reviewers the landing round left out by the script's reading (651 R3), named as a
            # builder's skip is, their reasons the step's title.
            if name == "review" and (out := rec.get("left_out")):
                row["label"] = f"{label}, left out {', '.join(s['role'] for s in out)}"
                row["title"] = "; ".join(f"{s['role']}: {s['why']}" for s in out)
            steps.append(row)
        start = _since(rec["since"])
        elapsed = max(0, round(now - start)) if not stopped and start is not None else None
        timed = step not in LAND_OPEN and not stopped
        # The run's review depth, from its build's step record (455 R24).
                    "the builder skipped " + ", ".join(f"{s['role']} ({s['why']})" for s in skipped)
                )
            if left := c.get("left_out"):
                said.append("left out " + ", ".join(f"{s['role']} ({s['why']})" for s in left))
            if said:
                lines.append(f"  Review: {'; '.join(said)}")
            if c.get("trim"):
                lines.append(f"  {TRIMMED_SAID.format(n=c['trim'])}")
            lines += listed("Acceptance checks", [
                f"{k['name']}: {k['command']}{limit_said(k)}"

### Call 274

Command:
    timeout 600 uv run --group dev pytest -q tests/test_board.py::test_a_landing_card_names_the_review_it_left_out 2>&1 | grep -E "^E  |passed|failed" | cut -c1-250 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
            why = "a full-depth behaviour review passed round 1, the rebase was clean and the gate green"
    E       KeyError: 'title'
    1 failed in 0.70s

### Call 275

Command:
    grep -n "def test_a_landing_card_names_the_review_it_left_out" -A22 tests/test_board.py
Exit: 0
Output:
    3336-    the step reads as before."""
    3337-    folder = _landing_at(repo, "close")
    3338-    step = next(s for s in _cards(repo)["030-draft-land"]["progress"]["steps"]
    3339-                if s["name"] == "review")  # fmt: skip
    3340-    assert step["label"] == "review" and "title" not in step
    3341-    why = "a full-depth behaviour review passed round 1, the rebase was clean and the gate green"
    3342-    out = {"step": "close", "round": 1, "moves": 1, "limit": 3,
    3343-           "left_out": [{"role": "behaviour", "why": why}]}  # fmt: skip
    3344-    _write(folder / factory.run_records.LAND_STEP,
    3345-           factory.land_step_text(out, "2000-01-01T00:00:00Z"))  # fmt: skip
    3346-    step = next(s for s in _cards(repo)["030-draft-land"]["progress"]["steps"]
    3347-                if s["name"] == "review")  # fmt: skip
    3348-    assert (step["label"], step["title"]) == ("review, left out behaviour", f"behaviour: {why}")
    3349-
    3350-
    3351-@pytest.mark.portable
    3352-def test_a_landing_before_its_commit_is_tracked_in_landing(repo) -> None:
    3353-    """133, 145 R15: a landing at its first step, before its commit, shows in Landing."""
    3354-    _landing_at(repo, "ship", stage="test", rnd=None, moves=0)
    3355-    card = _cards(repo)["030-draft-land"]

### Call 276

Command:
    timeout 600 uv run --group dev pytest -q tests/test_board.py::test_a_landing_card_names_the_review_it_left_out 2>&1 | grep -E "^E  |passed|failed" | cut -c1-250 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
            why = "a full-depth behaviour review passed round 1, the rebase was clean and the gate green"
    E       AssertionError: assert ('review', None) == ('review, lef...e gate green')
    E
    E         At index 0 diff: 'review' != 'review, left out behaviour'

### Call 277

Command:
    timeout 600 uv run --group dev pytest -q tests/test_land.py::test_the_landing_question_says_when_behaviour_reviews_at_landing 2>&1 | grep -E "^E  |passed|failed" | cut -c1-250 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
                "behaviour review passed round 1)"
    E       AssertionError: 001-trimmed — trimmed
    E           Impact: minor (its approver's)
    E       assert '  Review: behaviour at landing only after a resolved conflict or a red gate (a full-depth behaviour review passed round 1)' in ['001-trimmed — trimmed', "  Impact: minor (its approver's)"]

### Call 278

Command:
    grep -n "roles = (raised_roles\|roles = factory.patch_round\|def train_round_reviewers" -A6 plugins/factory/scripts/patch_round.py | head -30
Exit: 0
Stages: 0 0
Output:
    642:def train_round_reviewers(raised: list[str], docs_joins: bool) -> list[str]:
    643-    """The reviewers of a round a landing train opened (581 R7, 651 R6), in `REVIEWERS` order:
    644-    the roles that raised the kept lines it builds (`raised_roles()`), and `docs` where the docs
    645-    reviewer joins on its paths (`docs_joins`, `docs_review()` with no rounds behind). Never the
    646-    full panel because a review is due, nor a role for its paths or its red alone. Pure."""
    647-    roles = {*raised, *(["docs"] if docs_joins else [])}
    648-    return [r for r in factory.run_records.REVIEWERS if r in roles]

### Call 279

Command:
    grep -n "raised_roles(ask, factory.read_ledger(folder))" plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    478:        (raised_roles(ask, factory.read_ledger(folder)) or list(cfg["reviewers"])) if due else []
    536:        roles = train_round_reviewers(raised_roles(ask, factory.read_ledger(folder)), joins)

### Call 280

Command:
    timeout 600 uv run --group dev pytest -q tests/test_patch_round.py::test_a_patch_round_is_reviewed_by_the_roles_it_answers 2>&1 | grep -E "^E  |passed|failed" | cut -c1-250 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'next': 'review', 'why': None, ...}
    E       assert ('review', ['... 'behaviour']) == ('review', ['...'code', 'ui'])
    E
    E         At index 1 diff: ['code', 'security', 'test', 'behaviour'] != ['code', 'ui']

### Call 281

Command:
    timeout 600 uv run --group dev pytest -q tests/test_patch_round.py::test_a_train_round_is_reviewed_by_its_kept_roles 2>&1 | grep -E "^E  |passed|failed" | cut -c1-250 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: assert ['code', 'behaviour'] == ['behaviour']
    E
    E         At index 0 diff: 'code' != 'behaviour'
    E         Left contains one more item: 'behaviour'

### Call 282

Command:
    timeout 600 uv run --group dev pytest -q tests/test_patch_round.py::test_an_empty_or_gate_fault_patch_round_is_not_reviewed 2>&1 | grep -E "^E  |passed|failed" | cut -c1-250 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'next': 'review', 'why': None, ...}
    E       assert ('review', ['code']) == ('done', [])
    E
    E         At index 0 diff: 'review' != 'done'

### Call 283

Command:
    grep -n "^def reviewed_by" -A10 plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    292:def reviewed_by(patch: dict) -> str:
    293-    """Who reviews a patch round `patch_offer()` offers (651 R8): the roles that raised what it
    294-    builds, or the run's full panel when none did."""
    295-    roles = patch["review"].get("roles") or []
    296-    if roles:
    297-        return f"by {factory._listed(roles)}, which raised what it builds"
    298-    return "by the run's full panel, since no reviewer raised what it builds"
    299-
    300-
    301-def patch_question(name: str, patch: dict, check: str | None) -> str:
    302-    """The build skill's question for a patch round (R9), worded by the script."""

### Call 284

Command:
    timeout 600 uv run --group dev pytest -q tests/test_patch_round.py::test_the_patch_question_and_preview_say_who_reviews 2>&1 | grep -E "^E  |passed|failed" | cut -c1-250 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: Patch 008-reopen-drafts in patch round 1: the builder, resumed, builds the answers D1, the base branch's round check (true) gates it (up to 2 fixes), reviewed by the run's full panel, since no reviewer raised what it
    E       assert 'reviewed by code, which raised what it builds' in "Patch 008-reopen-drafts in patch round 1: the builder, resumed, builds the answers D1, the base branch's round check ...o reviewer raised what it builds (none if it changes
    1 failed in 0.36s

### Call 285

Command:
    git diff plugins/factory/scripts/landing.py | grep -n "^-.*PATCHED\|^-    \"gated and, beside its gate\|^-    \"rounds a change, each" | head; git show HEAD:plugins/factory/scripts/landing.py | grep -n "beside its gate, reviewed by what" 
Exit: 0
Stages: 0 0
Output:
    102:-    "gated and, beside its gate, reviewed by what it changes; the train stopping for you on a "
    110:-    "rounds a change, each reviewed by what it changes; the train stopping for you on a fourth "
    1968:    "gated and, beside its gate, reviewed by what it changes; the train stopping for you on a "

### Call 286

Command:
    awk 'NR<1495 && /^def test_/{name=$0} NR==1492{print name}' tests/test_land.py; grep -n "== ONE_ASKED" tests/test_land.py
Exit: 0
Output:
    def test_the_landing_question_names_the_marshal_for_two_or_more() -> None:
    1493:    assert landing.land_question(one, "main") == ONE_ASKED
    1514:    assert landing.land_question(one, "main", joins=True) == ONE_ASKED, "one: no marshal"

### Call 287

Command:
    timeout 600 uv run --group dev pytest -q tests/test_land.py::test_the_landing_question_names_the_marshal_for_two_or_more 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: assert 'Land 1 chang...one out / no)' == 'Land 1 chang...one out / no)'
    E
    E         Skipping 514 identical leading characters in diff, use -v to show
    E         - viewed by the reviewers that raised what it builds (none for one that answers a red alone or changes no code); the train stopping for you on a fourth round, a loop, or a patch that changes

### Call 288

Command:
    grep -n "def test_a_host_s_light_list_keeps_its_test_reviewer" -A14 tests/test_factory_depth.py; grep -n "^def light_reviewers" -A14 plugins/factory/scripts/factory.py
Exit: 0
Output:
    1287-    """651 R11: a Tier 2 light run under way, whose round 1 holds a test reply as the old default
    1288-    asked, stays light into its next round, and the new panel expects no test reviewer."""
    1289-    root = _light_round(tmp_path, 2)
    1290-    for role in ("code", "test", "behaviour"):
    1291-        _review(root, 1, role, "VERDICT: CHANGES", f"src/a.py:1: {role} fix")
    1497:def light_reviewers(cfg: dict, tier: int | None) -> list[str]:
    1498-    """The reviewers the light depth expects of a change at `tier`: `[light] reviewers` as a host
    1499-    set them, at either tier; unset, the default with the behaviour reviewer added at either tier,
    1500-    only when the full depth runs it too, in `REVIEWERS` order. No test reviewer at either tier
    1501-    (651 R9): it caught nothing at the light depth."""
    1502-    light = cfg["light"]
    1503-    if light.get("chosen"):
    1504-        return list(light["reviewers"])
    1505-    wanted = {*light["reviewers"], *({"behaviour"} & set(cfg["reviewers"]))}
    1506-    return [r for r in run_records.REVIEWERS if r in wanted]
    1507-
    1508-
    1509-def skippable_reviewers(cfg: dict, tier: int | None) -> list[str]:
    1510-    """The light panel's reviewers a run's builder may leave out (569): `light_reviewers()` less
    1511-    its floor, `[light] reviewers` as `cfg` resolves it, so none once a host set the list, and

### Call 289

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_depth.py::test_a_host_s_light_list_keeps_its_test_reviewer 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: assert ['code'] == ['code', 'test']
    E
    E         Right contains one more item: 'test'
    E         Use -v to get more diff

### Call 290

Command:
    grep -n "^def base_shots_due" -A30 plugins/factory/scripts/factory.py | head -40
Exit: 0
Stages: 0 0
Output:
    16044-    if not base or _changed_paths(root, base) or _git(root, "merge-base", base, "HEAD") is None:
    16045-        return False
    16046-    return names_ui_path(root, folder, ui)
    16047-
    16048-
    16049-def take_base_shots(root: Path, folder: Path, cfg: dict) -> dict | None:
    16050-    """Shoot the change's base set once (651 R12), every page at every width of the worktree as it
    16051-    stands, while `base_shots_due()`: the set's record, its `problem` saying why a shot failed, or
    16052-    None when none was due. Never refuses: a failure is only the record's."""
    16053-    if not base_shots_due(root, folder, cfg):
    16054-        return None
    16055-    return shots(root, folder, "base", cfg["ui"], "base", where=base_shots_dir(root, folder))[1]
    16056-
    16057-
    16058-# Why a build round's UI reviewer is left out (651 R13).
    16059-SHOTS_MATCH = "its screenshots match the base's on every page and width"
    16060-
    16061-
    16062-def shots_left_out(root: Path, folder: Path, task: str, role: str, paths: list[Path]) -> str | None:
    16063-    """Why a build round's `role` UI review starts no session (651 R13), or None: its task is a

### Call 291

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py::test_a_ui_change_shoots_its_base_once 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       assert {'serve': '"<path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch/.venv/bin/pytho...008-reopen-drafts/base/index-1280x800.png"', 'exit': 0, 'tail':
    E        +  where {'serve': '"<path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch/.venv/bin/pytho...008-reopen-drafts/base/index-1280x800.png"', 'exit': 0, 'tail
    E        +    where <function take_base_shots at 0x10782d940> = factory.take_base_shots
    1 failed in 0.95s

### Call 292

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py::test_a_ui_change_shoots_its_base_once 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 0 0 0 0
Output:
    1 passed in 1.93s

### Call 293

Command:
    grep -n "def test_a_ui_change_shoots_its_base_once" -A50 tests/test_factory_ui.py
Exit: 0
Output:
    635-    failing, folder = _ui_base(tmp_path / "failing")
    636-    monkeypatch.setenv("FAKE_SHOOT_EXIT", "3")
    637-    seen.clear()
    638-    code, out = _run(capsys, factory.cmd_agent, failing, "008", "build", None, None)
    639-    assert code == 0 and seen == [True], out
    640-    record = json.loads((factory.base_shots_dir(failing, folder) / "shots.json").read_text())
    641-    assert "exited 3" in record["problem"], record
    642-
    643-
    644-def _shot_base_then_built(tmp_path: Path, capsys) -> tuple[Path, Path]:
    645-    """A UI change's base set shot, then its round 1 built: a page under `web/` changed, which
    646-    the fake shooter's PNGs never show."""
    647-    root, folder = _ui_base(tmp_path)
    648-    record = factory.take_base_shots(root, folder, factory.load_config(root)[0])
    649-    assert record is not None and record["problem"] is None, record
    650-    (root / "web" / "page.html").write_text("a comment the page never shows\n", encoding="utf-8")
    651-    _build_report(root, 1)
    652-    return root, folder
    653-
    654-

### Call 294

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py::test_a_ui_change_shoots_its_base_once 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 0 0 0 0
Output:
    1 passed in 2.34s

### Call 295

Command:
    grep -n "^def _ui_base" -A30 tests/test_factory_ui.py | head -40
Exit: 0
Stages: 0 0
Output:
    583-    _git(root, "commit", "-q", "-m", "a page")
    584-    _git(root, "checkout", "-q", NAME)
    585-    _git(root, "merge", "-q", "--ff-only", "main")
    586-    folder = root / ".sdlc" / "work" / NAME
    587-    if named:
    588-        with (folder / "intent.md").open("a", encoding="utf-8") as f:
    589-            f.write(NAMES_PAGE)
    590-    return root, folder
    591-
    592-
    593-def _builder(monkeypatch, seen: list) -> None:
    594-    """A stand-in builder session, noting whether the base set was there as it started."""
    595-    from factory_helpers import EVIDENCE, said_calls
    596-
    597-    def session(argv, cwd):
    598-        seen.append(factory.base_shots_dir(cwd, cwd / ".sdlc" / "work" / NAME).is_dir())
    599-        return 0, ["Built it.\n" + EVIDENCE], None, None, said_calls("Built it.\n" + EVIDENCE)
    600-
    601-    monkeypatch.setattr(factory, "_claude", session)
    602-

### Call 296

Command:
    timeout 600 uv run --group dev pytest -q tests/test_dbg651.py 2>&1 | grep -E "^(FIRST|CHANGED|ROUND|NAMES|SECOND)" | cut -c1-300
Exit: 0
Stages: 1 0 0
Output:
    FIRST True
    CHANGED ['.sdlc/reports/shots/008-reopen-drafts/base/index-1280x800.png', '.sdlc/reports/shots/008-reopen-drafts/base/index-390x844.png', '.sdlc/reports/shots/008-reopen-drafts/base/serve.log', '.sdlc/reports/shots/008-reopen-drafts/base/sh
    ROUND 0
    NAMES True
    SECOND None

### Call 297

Command:
    rm tests/test_dbg651.py; git grep -n "sdlc/reports" -- .gitignore defaults scripts/sdlc.py | head -5
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:4990:# left under `.sdlc/reports/shots/<change>/<label>/<role>/`.
    scripts/sdlc.py:6387:# `.sdlc/reports/` and is never pre-approved, like `accept`: each run is a paid model call.
    scripts/sdlc.py:6389:REPORTS = ".sdlc/reports"
    scripts/sdlc.py:7069:    """`.sdlc/reports/` in `home`, made when missing with its `*` `.gitignore`, so nothing written
    scripts/sdlc.py:7080:    """A fresh `cases-<date>-<n>` under `.sdlc/reports/`, which ignores itself, as `factory.py`'s

### Call 298

Command:
    grep -n "^def _reports" -A14 plugins/factory/scripts/factory.py; grep -n "^def base_shots_dir" -A6 plugins/factory/scripts/factory.py
Exit: 0
Output:
    13743-    reports = root / run_records.REPORTS
    13744-    reports.mkdir(parents=True, exist_ok=True)
    13745-    ignore = reports / ".gitignore"
    13746-    if not ignore.is_file():
    13747-        ignore.write_text("*\n", encoding="utf-8", newline="\n")
    13748-    return reports
    13749-
    13750-
    13751-# ---------------------------------------------------------------- a seed built in one answer (261)
    13752-#
    13753-# `/sdlc-factory:build <seed id> …` opens and builds one register seed, or a group of them as one
    13754-# change (285), behind one question. Before the yes, everything is a private draft in the folder
    13755-# of the group's first id, its lead, under `.sdlc/reports/`, which ignores itself: `seed` writes
    16014:def base_shots_dir(root: Path, folder: Path) -> Path:
    16015-    """The change's base screenshot set (651 R12): `.sdlc/reports/shots/<change>/base/`, its PNGs
    16016-    and `shots.json` in the folder itself, a layout no `<label>/<role>/shots.json` glob matches, so
    16017-    neither a UI reviewer nor ship's `_current_shots()` reads it as the change's."""
    16018-    return root / run_records.REPORTS / "shots" / folder.name / "base"
    16019-
    16020-

### Call 299

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py::test_a_ui_change_shoots_its_base_once 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: never again, the set recorded
    E       assert {'serve': '"<path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch/.venv/bin/pytho...008-reopen-drafts/base/index-1280x800.png"', 'exit': 0, 'tail':
    E        +  where {'serve': '"<path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch/.venv/bin/pytho...008-reopen-drafts/base/index-1280x800.png"', 'exit': 0, 'tail
    E        +    where <function take_base_shots at 0x10943da80> = factory.take_base_shots

### Call 300

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py::test_a_ui_change_shoots_its_base_once 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: the set is ignored, out of the diff
    E       assert ['.sdlc/repor...e/shots.json'] == []
    E
    E         Left contains 4 more items, first extra item: '.sdlc/reports/shots/008-reopen-drafts/base/index-1280x800.png'

### Call 301

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py 2>&1 | tail -1; grep -n "^def shots_left_out" -A22 plugins/factory/scripts/factory.py
Exit: 0
Output:
    16066-    (`problem` null), and each of the round's `paths` is byte for byte the base set's file of the
    16067-    same name. A missing base file, an unreadable one, or any differing byte runs the review."""
    16068-    if task != "review" or role not in UI_REVIEWERS or not paths:
    16069-        return None
    16070-    where = base_shots_dir(root, folder)
    16071-    try:
    16072-        record = json.loads((where / "shots.json").read_text(encoding="utf-8"))
    16073-        same = all(p.read_bytes() == (where / p.name).read_bytes() for p in paths)
    16074-    except (OSError, ValueError):
    16075-        return None
    16076-    if not isinstance(record, dict) or record.get("problem", "no record") is not None:
    16077-        return None
    16078-    return SHOTS_MATCH if same else None
    16079-
    16080-
    16081-def left_out_path(folder: Path, n: int) -> Path:
    16082-    """Round `n`'s left-out record (651 R13), beside its panel record, never under
    16083-    `reviews/round-<N>/`, whose every `.md` is read as a reply."""
    16084-    return folder / "build" / f"round-{n}.left-out.md"
    16085-

### Call 302

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py::test_a_ui_review_whose_shots_match_the_base_is_left_out 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'task': 'review', 'role': 'ui', 'round': 1, ...}
    E       assert (0 == 0 and 'left_out' not in {'change': '008-reopen-drafts', 'task': 'review', 'role': 'ui', 'round': 1, ...})
    1 failed in 2.85s

### Call 303

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py::test_a_landing_round_s_ui_review_is_never_left_out 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E           AssertionError: land-review
    E           assert "its screenshots match the base's on every page and width" is None
    E            +  where "its screenshots match the base's on every page and width" = <function shots_left_out at 0x108f5dbc0>(PosixPath('<tmp>/pytest-o
    E            +    where <function shots_left_out at 0x108f5dbc0> = factory.shots_left_out

### Call 304

Command:
    grep -n "gone = {s\[\"role\"\] for s in left_out_of" -A2 plugins/factory/scripts/factory.py; grep -n "^def left_out_of" -A16 plugins/factory/scripts/factory.py
Exit: 0
Output:
    3379:        gone = {s["role"] for s in left_out_of(root, folder, n)}
    3380-        for r in rounds:
    3381-            if r["round"] == n:
    16103:def left_out_of(root: Path, folder: Path, n: int | None) -> list[dict]:
    16104-    """The UI reviewers round `n` left out (651 R14), each `{"role", "why"}`, from its left-out
    16105-    record the records ledger vouches for; none for a record it doesn't, so the role is expected."""
    16106-    path = left_out_path(folder, n) if n else None
    16107-    if path is None or not vouched(root, folder, path):
    16108-        return []
    16109-    lines = path.read_text(encoding="utf-8").splitlines()
    16110-    return [{"role": m.group(1), "why": m.group(2)}
    16111-            for m in map(run_records.LEFT_OUT_RE.match, lines) if m]  # fmt: skip
    16112-
    16113-
    16114-@memo_call
    16115-def cmd_shots(root: Path, ident: str, n: int, role: str) -> int:
    16116-    """Round `n`'s screenshots of the change's pages, for its `role` UI reviewer (`shots()`)."""
    16117-    folder, refusal = find_change(root, ident)
    16118-    if refusal:
    16119-        return emit({"refusals": [refusal]}, 1)

### Call 305

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py::test_a_forged_left_out_record_reads_as_none 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [], 'decision': None, 'head': 'cf548f7', ...}
    E       assert ('ui' in ['code', 'security', 'test', 'behaviour', 'ux', 'docs'])
    1 failed in 1.00s

### Call 306

Command:
    grep -n "left_out_of" plugins/factory/scripts/run_state.py
Exit: 0
Output:
    473:        gone = {s["role"] for s in factory.left_out_of(root, folder, built)}
    480:        gone = {s["role"] for s in factory.left_out_of(root, folder, last["round"])}
    499:    out["panel"]["left_out"] = factory.left_out_of(root, folder, out["round"])

### Call 307

Command:
    sed -n 470,484p plugins/factory/scripts/run_state.py
Exit: 0
Output:
        elif unreviewed:
            # A round only answers wrote is reviewed by the list its delta calls for (257).
            expected = (_docs_at(docs, built) or run["answered"].get(built) or run)["reviewers"]
            gone = {s["role"] for s in factory.left_out_of(root, folder, built)}
            out["next"], out["round"] = "review", built
            out["missing"] = [r for r in expected if r not in gone]
        elif not last["complete"]:
            out["next"], out["round"] = "review", last["round"]
            reading = _docs_at(docs, last["round"]) or run["answered"].get(last["round"])
            expected = (reading or run)["reviewers"]
            gone = {s["role"] for s in factory.left_out_of(root, folder, last["round"])}
            out["missing"] = [r for r in expected if r not in last["reviews"] and r not in gone]
        elif changes and last["verified"] is None:
            out["next"], out["round"] = "arbitrate", last["round"]
        elif (

### Call 308

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py::test_a_ui_review_whose_shots_match_the_base_is_left_out 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 0 0 0 0
Output:
    1 passed in 3.25s

### Call 309

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py::test_a_ui_review_whose_shots_match_the_base_is_left_out 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [{'round': 1, 'kind': 'round', 'reviews': {'code': {'verdict': 'PASS', 'chan...changes': [], 'preexisting': [], 'nits': []}, ...}, 'co
    E       assert (False)
    1 failed in 1.64s

### Call 310

Command:
    grep -n "def test_a_ui_review_whose_shots_match_the_base_is_left_out" -A50 tests/test_factory_ui.py
Exit: 0
Output:
    692-    assert code == 0 and "left_out" not in out and len(claude()) == 1, out
    693-    monkeypatch.delenv("FAKE_SHOOT_SALT")
    694-
    695-    root, folder = _ui_base(tmp_path / "no-base")
    696-    (root / "web" / "page.html").write_text("a comment the page never shows\n", encoding="utf-8")
    697-    _build_report(root, 1)
    698-    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "ui", None)
    699-    assert code == 0 and "left_out" not in out and len(claude()) == 2, out
    700-
    701-
    702-def test_a_landing_round_s_ui_review_is_never_left_out(tmp_path, capsys, claude) -> None:
    703-    """651 R13: a landing round's UI review always runs, its shots matching the base's or not."""
    704-    root, folder = _shot_base_then_built(tmp_path, capsys)
    705-    assert factory.shots_left_out(root, folder, "land-review", "ui", []) is None
    706-    paths, record = factory.shots(root, folder, "round-1", factory.load_config(root)[0]["ui"], "ui")
    707-    assert record["problem"] is None, record
    708-    assert factory.shots_left_out(root, folder, "review", "ui", paths) == MATCHED
    709-    for task in ("land-review", factory.REASK, "land-reask", "mend"):
    710-        assert factory.shots_left_out(root, folder, task, "ui", paths) is None, task
    711-

### Call 311

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py::test_a_ui_review_whose_shots_match_the_base_is_left_out 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: a round under way expects neither
    E       assert not ({'ui', 'ux'} & {'behaviour', 'docs', 'security', 'test', 'ui', 'ux'})
    E        +  where {'behaviour', 'docs', 'security', 'test', 'ui', 'ux'} = set(['security', 'test', 'behaviour', 'ui', 'ux', 'docs'])
    1 failed in 1.69s

### Call 312

Command:
    grep -n "def _current_shots" -A25 scripts/sdlc.py | head -32; grep -n "def test_a_base_set_is_never_read_as_the_change_s_shots" -A20 tests/test_preflight.py
Exit: 0
Output:
    657-    """651 R15: the factory's base set, `shots/<change>/base/`, newer than a round's set, never
    658-    stands in for it: the round's set is listed; with the base set alone, none is."""
    659-    import os
    660-
    661-    root, _ = change
    662-    _on_main(root, {".sdlc/factory.toml": UI})
    663-    os.utime(_web(root), (1_000_000_000, 1_000_000_000))
    664-    base = root / ".sdlc" / "reports" / "shots" / "001-reopen-drafts" / "base"
    665-    base.mkdir(parents=True)
    666-    for name in ("index-1280x800.png", "drafts-1280x800.png"):
    667-        (base / name).write_bytes(b"\x89PNG\r\n\x1a\n")
    668-    (base / "shots.json").write_text(json.dumps({"problem": None, "shots": []}), "utf-8")
    669-    os.utime(base / "shots.json", (1_900_000_000, 1_900_000_000))
    670-    out = _passes_of(capsys, root)["passes"]["ui"]
    671-    assert out["shots"] == [], out
    672-    _shoot(root, "round-1", when=1_500_000_000)
    673-    out = _passes_of(capsys, root)["passes"]["ui"]
    674-    shots = ".sdlc/reports/shots/001-reopen-drafts/round-1/ui"
    675-    assert out["shots"] == [f"{shots}/index-1280x800.png", f"{shots}/drafts-1280x800.png"], out
    676-

### Call 313

Command:
    timeout 600 uv run --group dev pytest -q tests/test_preflight.py::test_a_base_set_is_never_read_as_the_change_s_shots 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'applies': True, 'why': None, 'shots': ['.sdlc/reports/shots/001-reopen-drafts/base/index-1280x800.png', '.sdlc/reports/shots/001-reopen-drafts/base/drafts-1280x800.png']}
    E       assert ['.sdlc/repor...1280x800.png'] == []
    E
    E         Left contains 2 more items, first extra item: '.sdlc/reports/shots/001-reopen-drafts/base/index-1280x800.png'

### Call 314

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py::test_the_build_question_says_when_the_ui_reviewers_are_left_out 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: Run the factory on 008-reopen-drafts: the builder plans and builds it, with no gate configured, code, security, test and behaviour review it in up to 3 rounds, and, on a diff t
    E       assert "the ui and ux reviewers, which start serve {port}, each left out of a round whose screenshots match the base's" in 'Run the factory on 008-reopen-drafts: the builder plans and builds i
    1 failed in 0.56s

### Call 315

Command:
    timeout 600 uv run --group dev pytest -q tests/test_land.py::test_the_shown_text_names_the_ui_reviewers_left_out tests/test_board.py::test_the_review_step_names_the_ui_reviewers_left_out 2>&1 | grep -E "^E  |passed|failed|^FAILED" | cut -c1-200 | head -8
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: 007-a
    E           Impact: none proposed
    E           Review: the builder skipped behaviour (only README prose changed)
    E
    E         008-b
    E           Impact: none proposed
    E       assert '  Review: th...rose changed)' == '  Review: th...ge and width)'
    E

### Call 316

Command:
    timeout 600 uv run --group dev pytest -q tests/test_board.py::test_the_review_step_names_the_ui_reviewers_left_out 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -5
Exit: 0
Stages: 1 0 0 0
Output:
    E       TypeError: 'NoneType' object is not subscriptable
    1 failed in 0.35s

### Call 317

Command:
    timeout 600 uv run --group dev pytest -q tests/test_board.py::test_the_review_step_names_the_ui_reviewers_left_out 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -5
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'name': 'review', 'state': 'current', 'label': 'reviews 0/1, builder skipped behaviour', 'title': "behaviour: only RE...ts screenshots match the base's on every page and width
    E       assert 'reviews 0/1,...ped behaviour' == 'reviews 0/1,...ft out ui, ux'
    E
    E         - reviews 0/1, builder skipped behaviour, left out ui, ux
    E         ?                                       -----------------

### Call 318

Command:
    sed -n 1070,1092p scripts/board.py
Exit: 0
Output:
            if name == "gate" and step == "parked":
                state = "parked"
                label = sdlc.park_line(entry["parked"]) if entry.get("parked") else "parked"
            title = None
            if name == "review" and rnd and rec["reviewers"]:
                label = f"reviews {sdlc.run_records.reviewed(folder, rnd)}/{len(rec['reviewers'])}"
                # The reviewers the builder's panel left out (569 R11), named, their reasons the
                # step's title.
                if skipped := rec.get("skipped"):
                    label += f", builder skipped {', '.join(s['role'] for s in skipped)}"
                # The UI reviewers the round left out, their shots the base's (651 R14), named the same
                # way, after the builder's skips.
                if left := rec.get("left_out"):
                    label += f", left out {', '.join(s['role'] for s in left)}"
                if skipped or left:
                    title = "; ".join(f"{s['role']}: {s['why']}" for s in [*(skipped or []), *left])
            if name == "approve" and kinds:
                label = f"approve ({', '.join(kinds)})"
            step_row = {"name": name, "state": state, "label": label}
            steps.append({**step_row, "title": title} if title else step_row)

### Call 319

Command:
    awk 'NR>=980 && NR<=1100 && /def |[^_a-z]left[^_a-z]/ {print NR": "$0}' scripts/board.py | cut -c1-160
Exit: 0
Stages: 0 0
Output:
    986: def _files(folder: Path) -> list[str]:
    993: def _stopped(folder: Path) -> dict | None:
    994:     """The stop `factory.py verdicts --record` left in `runs/stopped.md`, as `status` reads it:
    1000: def _since(text: str | None) -> float | None:
    1006: def _progress(
    1079:             # The reviewers the builder's panel left out (569 R11), named, their reasons the
    1083:             # The UI reviewers the round left out, their shots the base's (651 R14), named the same
    1085:             if left := rec.get("left_out"):
    1086:                 label += f", left out {', '.join(s['role'] for s in left)}"
    1087:             if skipped or left:
    1088:                 title = "; ".join(f"{s['role']}: {s['why']}" for s in [*(skipped or []), *left])

### Call 320

Command:
    SDLC_BASE=$(git merge-base HEAD main) sh -c "$(awk '/^```sh$/{f=1;next} /^```$/{f=0} f' .sdlc/work/651-reviews-run-where-they-catch/checks.md)" && echo CHECK PASS; timeout 900 uv run --group dev pytest -q tests/test_board.py tests/test_land.py -k "left_out or left_out or trimmed or behaviour_reviews_at_landing or still_runs_when or clean_full_depth or names_the_review" 2>&1 | tail -1
Exit: 0
Output:
    CHECK PASS
    23 passed, 1094 deselected in 24.27s

### Call 321

Command:
    uv run --group dev ruff check . | tail -1; uv run --group dev ruff format --check . | tail -1; git diff --stat | cat; grep -rn "if False\|or True\b" plugins/factory/scripts/*.py scripts/*.py | grep -v "^.*#" | head
Exit: 0
Stages: 0 0 0
Output:
     plugins/factory/scripts/landing.py     | 154 +++++++++++++++++++++---
     plugins/factory/scripts/patch_round.py | 110 +++++++++++------
     plugins/factory/scripts/run_state.py   |   9 +-
     plugins/factory/scripts/train.py       |   3 +
     plugins/factory/scripts/tuning.py      |   5 +-
     plugins/factory/skills/build/SKILL.md  |   3 +-
     scripts/board.py                       |  16 ++-
     scripts/run_records.py                 |   8 ++
     tests/test_board.py                    |  38 ++++++
     tests/test_factory_depth.py            | 116 +++++++++++-------
     tests/test_factory_loop.py             |   3 +-
     tests/test_factory_ui.py               | 182 +++++++++++++++++++++++++++-
     tests/test_land.py                     | 176 +++++++++++++++++++++++++--
     tests/test_patch_round.py              | 202 +++++++++++++++++++++++--------
     tests/test_preflight.py                |  22 ++++
     tests/test_skills.py                   |   6 +-
     tests/test_train.py                    | 157 ++++++++++++++-----------
     tests/train_driver.py                  |   9 +-
     21 files changed, 1198 insertions(+), 294 deletions(-)
    scripts/closing.py:5499:    return False if False in values else True if all(v is True for v in values) else None

### Call 322

Command:
    ls .sdlc/work/651-reviews-run-where-they-catch/; cat .sdlc/work/651-reviews-run-where-they-catch/notes.md 2>/dev/null | head -20
Exit: 0
Stages: 1 0
Output:
    checks.md
    intent.md
    plan.md
    runs
    spec.md

### Call 323

Command:
    head -30 .sdlc/work/651-reviews-run-where-they-catch/plan.md; grep -c "^<" .sdlc/work/651-reviews-run-where-they-catch/plan.md
Exit: 0
Output:
    > this — the value is that Claude read the codebase first. Copy the approved plan
    > from ~/.claude/plans/ and trim it to the sections below.

    ## Files to change

    <Path + one line on what happens to it. New files marked `(new)`. List tests and docs as their own
    lines — they are separate edits from the code, and the ones that get forgotten.>

    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    4

### Call 324

Command:
    echo "SDLC_CPUS=$SDLC_CPUS"; sysctl -n hw.ncpu
Exit: 0
Output:
    SDLC_CPUS=1
    18

### Call 325

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 651 > /tmp/651-check.log 2>&1; echo "exit: $?" >> /tmp/651-check.log; tail -40 /tmp/651-check.log
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bz0ude6r6. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-651-reviews-run-where-they-catch/7a3da204-1c4a-4948-8d06-49e98999227e/tasks/bz0u

### Call 326

Command:
    for i in $(seq 290); do grep -q "^exit: " /tmp/651-check.log 2>/dev/null && break; sleep 3; done; tail -c 600 /tmp/651-check.log
Exit: 0
Output:
    don/pytest-3478/popen-gw12/test_a_killed_round_resumes_fr0/blocked.started').exists

    tests/test_train.py:7470: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[build-skip]
    FAILED tests/test_static_gate.py::test_the_set_passes_within_its_budget - Ass...
    FAILED tests/test_train_lifecycle.py::test_no_reader_of_either_state_is_left_out
    FAILED tests/test_train.py::test_a_killed_round_resumes_from_its_records - As...
    4 failed, 11050 passed, 94 skipped in 693.51s (0:11:33)
    exit: 1

### Call 327

Command:
    grep -nE "^(_{5,}|E  )" /tmp/651-check.log | grep -vE "^\S+:E\s+$" | cut -c1-260 | head -60
Exit: 0
Stages: 0 0 0 0
Output:
    322:E               "undos": [],
    323:E               "released": [],
    324:E               "deploys": [],
    325:E               "gates_reused": [],
    326:E               "marshal": [
    327:E                 {
    328:E                   "call": 1,
    329:E                   "why": "plan",
    330:E                   "change": "001-aa",
    331:E                   "failure": null,
    332:E                   "ruling": null,
    333:E                   "outcome": "fell back: its reply holds no RULING: line that reads",
    334:E                   "adds": []
    335:E                 }
    336:E               ],
    337:E               "done": true
    338:E             }
    340:E           assert False
    341:E            +  where False = exists()
    342:E            +    where exists = PosixPath('<tmp>/pytest-of-<user>/pytest-3478/popen-gw12/test_a_killed_round_resumes_fr0/blocked.started').exists

### Call 328

Command:
    cd <path-to-clone>/.claude/worktrees/651-reviewers-run-where-they-catch 2>/dev/null; cd <path-to-clone>/.claude/worktrees/651-reviews-run-where-they-catch && grep -n "def test_no_reader_of_either_state_is_left_out" -A25 tests/test_train_lifecycle.py | head -40
Exit: 0
Stages: 0 0
Output:
    922:def test_no_reader_of_either_state_is_left_out() -> None:
    923-    """R9: every function in the scripts that reads the train's state or a change's in it is
    924-    listed, and none that no longer does. The finder is shown to catch a sample."""
    925-    sample = (
    926-        "def asked(root):\n    return factory.read_train(root)\n"
    927-        "def carded(card):\n    return card.get('loop_idle')\n"
    928-        "def taken(state):\n    return state['ejected']\n"
    929-        "def other(state):\n    return state['order']\n"
    930-    )
    931-    assert lifecycles.found_in("train", sample, _reads) == {
    932-        "train.asked", "train.carded", "train.taken"
    933-    }  # fmt: skip
    934-    assert "landing.taken" not in lifecycles.found_in("landing", sample, _reads)
    935-    left = lifecycles.unlisted(
    936-        lifecycles.found_in_scripts(_reads), TRAIN_READERS, MEMBER_READERS, PASSES_ON, SCHEDULES
    937-    )
    938-    assert not left, left

### Call 329

Command:
    grep -n "^TRAIN_READERS\|^MEMBER_READERS\|^PASSES_ON\|^SCHEDULES" tests/test_train_lifecycle.py; grep -n "\"landing\.[a-z_]*\"" tests/test_train_lifecycle.py | head -20
Exit: 0
Stages: 0 0
Output:
    569:MEMBER_READERS = {
    716:TRAIN_READERS = {
    800:PASSES_ON = {
    820:SCHEDULES = {
    600:    "landing._train_cleared": (
    622:    "landing.persons_impact": (
    625:    "landing._see_findings": (
    628:    "landing._relanded_by_person": (
    633:    "landing.gate_kind": (
    635:    "landing._land_gate_state": (
    638:    "landing._land_close_step": (
    659:    "landing.cmd_land_patched": (
    808:    "landing._close_guards": "the checks `_land_close_step()` makes before a close, its cells",
    809:    "landing._close_here": "records a live change landed by its local close, for "
    811:    "landing._pr_first": "refuses a proposal unless the change is live and next, for "
    815:    "landing._land_commit": "reads whether the marshal added the change, for its commit's "
    855:    "landing._train_moved": "unstacks every live change once the base moved",
    856:    "landing.finished": "records a merged change landed, unstacking the live ones if the base "
    934:    assert "landing.taken" not in lifecycles.found_in("landing", sample, _reads)

### Call 330

Command:
    sed -n 560,640p tests/test_train_lifecycle.py
Exit: 0
Output:
            _by_live("current", "outside a train")),
        "landing.persons_impact": (
            lambda root, run: factory.landing.persons_impact(root, _folder(root)),
            _by_live("breaking", None)),
        "landing._see_findings": (
            lambda root, run: factory.landing._see_findings(root, _folder(root)),
            _by_live(["D1"], [])),
        "landing._relanded_by_person": (
            lambda root, run: _after(
                factory.landing._relanded_by_person(root, _folder(root)),
                lambda: _git(root, "log", "-1", "--format=%B").split("by=")[1]),
            _by_live("person", "auto")),
        "landing.gate_kind": (
            lambda root, run: factory.landing.gate_kind(root, _folder(root)), _by_live("train", None)),
        "landing._land_gate_state": (
            lambda root, run: factory.landing._land_gate_state(root, _folder(root), 1)["current"],
            _by_live("PASS", None)),
        "landing._land_close_step": (
            _closed, _by_live("moved", f"main moved since {NAME} was gated", f"{NAME} isn't shipped")),
        "factory.accept_base": (

### Call 331

Command:
    sed -n 795,830p tests/test_train_lifecycle.py; grep -n "PASSES_ON" tests/test_train_lifecycle.py
Exit: 0
Output:
        "patch_round._patch_task": "finds the checkout holding a red the marshal laid on another "
        "change (596), deciding nothing by the train's state",
        "landing._land_commit": "reads whether the marshal added the change, for its commit's "
        "`joined=` (604), deciding nothing by its state",
    }
    # The train's own steps, each on a train it was handed: they choose or take its next step, record
    # it, or read the gates under it. A schedule from many inputs, not a lifecycle's state.
    SCHEDULES = {
        "train._train_reading": "names the next step, over the live changes in order",
        "train._train_gate": "whether the tip's gate is reused, or named",
        "train._named_gate": "the prefix of live changes to gate, and the one at fault",
        "train._tip_red": "the live tip's newest red that isn't a bisect, which a bisect is told",
        "train.bisect_for": "what a live prefix below a red tip runs in `check`'s place",
        "train._gating": "the live changes the gate reads, a change added above a red waiting (604)",
        "train._join_refusal": "whether a change the marshal adds is in the train already, in any "
        "state (604)",
        "train.addition_refusal": "whether an addition's dependencies are in the train and not "
        "ejected, and the batch limit, over its changes (604)",
    800:PASSES_ON = {
    936:        lifecycles.found_in_scripts(_reads), TRAIN_READERS, MEMBER_READERS, PASSES_ON, SCHEDULES

### Call 332

Command:
    grep -rn "any of test and behaviour" tests/ plugins/factory/ --include=*.md --include=*.txt --include=*.py -l | head; grep -n "def test_every_prompt_matches_its_recorded_copy" -B5 -A25 tests/test_prompts.py | head -50
Exit: 0
Output:
    773-
    774-def test_a_recorded_copy_fails_the_run_that_wrote_it(tmp_path) -> None:
    775-    """502 R14: record mode writes the copy and then fails, saying so; unrecorded, a copy that
    776-    matches passes and one that differs fails."""
    777-    path = tmp_path / "prompts" / "case.txt"
    778-    with pytest.raises(pytest.fail.Exception, match="recorded case.txt: review it in the diff"):
    779-        _check_recorded("the prompt\n", path, True)
    780-    assert path.read_text(encoding="utf-8") == "the prompt\n"
    781-    _check_recorded("the prompt\n", path, False)
    782-    with pytest.raises(AssertionError):
    783-        _check_recorded("another prompt\n", path, False)
    784-
    785-
    786-def test_every_recorded_copy_is_a_case() -> None:
    787-    """A recorded copy no case renders is a branch the golden test no longer covers."""
    788-    assert sorted(p.stem for p in RECORDED.glob("*.txt")) == sorted(CASES)
    789-
    790-
    791-# ---------------------------------------------------------------- the files themselves
    792-

### Call 333

Command:
    SDLC_RECORD_PROMPTS=1 timeout 300 uv run --group dev pytest -q "tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[build-skip]" 2>&1 | tail -1; git diff tests/prompts/build-skip.txt
Exit: 0
Output:
    1 failed in 74.29s (0:01:14)
    diff --git a/tests/prompts/build-skip.txt b/tests/prompts/build-skip.txt
    index 4cbd8d3c..f9210506 100644
    --- a/tests/prompts/build-skip.txt
    +++ b/tests/prompts/build-skip.txt
    @@ -1,5 +1,5 @@
     Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Build it, test first.

    -This is the run's first report, so it may lay out the light review: while the diff touches no sensitive path, any of test and behaviour whose review it doesn't need can be left out, one line each, `- SKIP REVIEW: <reviewer>: <why>`, the wh
    +This is the run's first report, so it may lay out the light review: while the diff touches no sensitive path, any of behaviour whose review it doesn't need can be left out, one line each, `- SKIP REVIEW: <reviewer>: <why>`, the why saying

     A full run of the suite, when you want one, is `uv run --quiet --script <factory-script> check 008`: it waits for a gate slot.
    \ No newline at end of file

### Call 334

Command:
    grep -rn "whose review it doesn't need" plugins/factory/ | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/prompts/build.md:18:This is the run's first report, so it may lay out the light review: while the diff touches no sensitive path, any of ${skippable} whose review it doesn't need can be left out, one line each, `- SKIP REVIE

### Call 335

Command:
    grep -n '"skippable"\|skippable=' plugins/factory/scripts/*.py | head; grep -rn "any of \${skippable}\|any of {skippable}\|any of test and behaviour" tests/*.py | head
Exit: 0
Stages: 1 0
Output:
    plugins/factory/scripts/factory.py:1522:            "skippable": skippable_reviewers(cfg, tier)}  # fmt: skip
    plugins/factory/scripts/factory.py:2316:    skippable = light.get("skippable") or []
    plugins/factory/scripts/factory.py:2389:    skippable = (light.get("skippable") or []) if sensitive else []
    plugins/factory/scripts/factory.py:9509:                  "skip": "skippable", "report-again": "round"},
    plugins/factory/scripts/factory.py:9641:    return "\n\n" + prompt_part("build", "skip", skippable=_listed(skippable))

### Call 336

Command:
    grep -rn "whose review it doesn't need\|can be left out" tests/*.py plugins/factory/README.md docs/*.md | cut -c1-200 | head; sed -n 9632,9642p plugins/factory/scripts/factory.py
Exit: 0
Output:
        may leave out of the light panel and the line's shape, from the base branch's config, only
        where the base branch lists sensitive paths, without which every run is full, and anything
        is skippable; else nothing."""
        base = _base(root)
        if not (base and _sensitive(root, base)):
            return ""
        skippable = skippable_reviewers(base_config(root), change_tier(folder))
        if not skippable:
            return ""
        return "\n\n" + prompt_part("build", "skip", skippable=_listed(skippable))

### Call 337

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py -q; SDLC_RECORD_PROMPTS=1 timeout 300 uv run --group dev pytest -q "tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[build-skip]" 2>&1 | tail -1; git diff tests/prompts/build-skip.txt | grep "^[-+]This"
Exit: 0
Stages: 0 0
Output:
    1 failed in 0.18s
    -This is the run's first report, so it may lay out the light review: while the diff touches no sensitive path, any of test and behaviour whose review it doesn't need can be left out, one line each, `- SKIP REVIEW: <reviewer>: <why>`, the wh
    +This is the run's first report, so it may lay out the light review: while the diff touches no sensitive path, the behaviour reviewer can be left out where the diff doesn't need its review, one line each, `- SKIP REVIEW: <reviewer>: <why>`,
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 338

Command:
    grep -n "def test_a_killed_round_resumes_from_its_records" -A10 tests/test_train.py | grep -n "_repo("
Exit: 0
Stages: 0 0
Output:
    7:7441-    root = _repo(tmp_path, "true")

### Call 339

Command:
    timeout 900 uv run --group dev pytest -q tests/test_train.py::test_a_killed_round_resumes_from_its_records tests/test_train_lifecycle.py tests/test_prompts.py tests/test_factory_depth.py tests/test_static_gate.py 2>&1 | grep -E "^FAILED|passed|failed|^E  " | cut -c1-200 | head
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: assert ('any of behaviour whose review' in 'Change folder: .sdlc/work/008-reopen-drafts. Worktree: <tmp>/pytes...de/worktrees
    FAILED tests/test_factory_depth.py::test_the_first_build_prompt_names_what_may_be_skipped
    1 failed, 260 passed in 58.06s

### Call 340

Command:
    grep -n "any of behaviour whose review\|whose review" tests/test_factory_depth.py
Exit: 0
Output:
    1252:        "any of behaviour whose review" in prompt and "`- SKIP REVIEW: <reviewer>: <why>`" in prompt

### Call 341

Command:
    grep -rn "any of \|whose review it" tests/*.py plugins/factory/README.md docs/REFERENCE.md | grep -i "skip\|review it doesn't\|left out" | cut -c1-200 | head; timeout 600 uv run --group dev pytest -q tests/test_factory_depth.py::test_the_first_build_prompt_names_what_may_be_skipped 2>&1 | tail -1; uv run --group dev ruff check . | tail -1; uv run --group dev ruff format --check . | tail -1
Exit: 0
Stages: 0 0
Output:
    tests/test_factory_depth.py:418:        "to 2 rounds, less any of behaviour its builder's first report skips with a reason, plus "
    tests/test_factory_depth.py:478:        "to 2 rounds, less any of behaviour its builder's first report skips with a "
    tests/test_factory_depth.py:523:        "(code and behaviour, less any of behaviour its builder skips), plus one docs-only "
    tests/test_skills.py:2421:        "<light rounds>, less any of <skippable> its builder's first report skips with a reason, "
    1 passed in 0.51s
    All checks passed!
    543 files already formatted

### Call 342

Command:
    grep -n "^def [a-z_]*(root: Path, folder: Path) -> str:" plugins/factory/scripts/factory.py | awk -F: '$1>9600 && $1<9650'; sed -n 9622,9628p plugins/factory/scripts/factory.py
Exit: 0
Output:
    9630:def skip_part(root: Path, folder: Path) -> str:
        script fills (`_prompt_file()`), even in a part this run wouldn't send; None when all do."""
        for name in (*TASK_PROMPTS.get(task, ()), "common"):
            parts = _prompt_file(name)
            if isinstance(parts, str):
                return parts
        return None

### Call 343

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 651 > /tmp/651-check2.log 2>&1; echo "exit: $?" >> /tmp/651-check2.log; tail -12 /tmp/651-check2.log
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bx37k0hao. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-651-reviews-run-where-they-catch/7a3da204-1c4a-4948-8d06-49e98999227e/tasks/bx37

### Call 344

Command:
    for i in $(seq 290); do grep -q "^exit: " /tmp/651-check2.log 2>/dev/null && break; sleep 3; done; tail -c 900 /tmp/651-check2.log
Exit: 0
Output:
    d to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    exit: 0

### Call 345

Command:
    grep -E "passed|failed" /tmp/651-check2.log | tail -3; grep -c "" /tmp/651-check2.log
Exit: 0
Output:
    11054 passed, 94 skipped in 551.41s (0:09:11)
    ✔ Validation passed
    ✔ Validation passed
    265

## Run 2

Session: 7a3da204-1c4a-4948-8d06-49e98999227e
Task: fix

### Call 1

Command:
    grep -rn "outside single quotes" plugins/factory/scripts/*.py scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:2322:    or why it can't be: a character `READ_ONLY_REFUSED` names outside single quotes, a lone `&`,
    plugins/factory/scripts/landing.py:2337:            return [], f"`{ch}` outside single quotes"

### Call 2

Command:
    sed -n 2300,2400p plugins/factory/scripts/landing.py; grep -n "^READ_ONLY_REFUSED\|^READ_ONLY_COMMANDS\|^READ_ONLY_[A-Z]* =" plugins/factory/scripts/*.py
Exit: 0
Output:
        path that resolves outside `checkout`. That last rule sees only the paths the words name: a
        symlink out met by a program walking the tree itself is refused only by the grep flags above,
        grep being the one program on the list that can follow a link as it recurses. `text` must pass
        read both ways, its comments left out as the shell does and then kept as text, so a comment
        hides no command and none makes a check pass that its words had refused (562). It never runs
        anything, and never judges intent: `cat .env` passes, which is why the approver reads it
        too."""
        parts, why = _simple_commands(text)
        if why:
            return why
        as_text, text_why = _simple_commands(text, comments=False)
        for part in parts + as_text:
            try:
                words = shlex.split(part, posix=True)
            except ValueError as e:
                return f"`{part.strip()}` can't be read: {e}"
            if not words:
    plugins/factory/scripts/landing.py:2287:READ_ONLY_PROGRAMS = frozenset({"grep", "ugrep", "cat", "head", "tail", "wc", "test", "[", "true",
    plugins/factory/scripts/landing.py:2289:READ_ONLY_GIT = frozenset({"log", "show", "diff"})
    plugins/factory/scripts/landing.py:2316:READ_ONLY_REFUSED = frozenset(">`$\\(){}<")

### Call 3

Command:
    sed -n 2285,2290p plugins/factory/scripts/landing.py; cat .sdlc/work/651-reviews-run-where-they-catch/checks.md
Exit: 0
Output:
    ## The docs name the trimmed panels

    R17: the factory README and the tuning notes stop saying a Tier 2's light rounds add the test
    reviewer and that a patch round is read by the run's full-depth reviewers, and the README names
    the UI reviewers' rule; only a revert of the prose could bring the old words back.

    ```sh
    for file in plugins/factory/README.md plugins/factory/scripts/tuning.py; do
      text=$(tr -s '[:space:]' ' ' < "$file")
      for gone in "a Tier 2's add the test reviewer too" 'and "test" for a Tier 2' \
        "the run's full-depth reviewers read its diff" "the test reviewer at Tier 2"; do
        if printf '%s' "$text" | grep -qF "$gone"; then
          echo "$file still says: $gone" >&2
          exit 1
        fi
      done
    done
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF "screenshots match the base's"
    ```

### Call 4

Command:
    cat > /tmp/651-ro.py <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    sys.path.insert(0, "tests")
    from factory_helpers import factory
    t = Path(".sdlc/work/651-reviews-run-where-they-catch/checks.md").read_text()
    block = t.split("```sh\n", 1)[1].split("\n```", 1)[0]
    print("REFUSAL:", factory.landing.read_only_command(block, Path(".").resolve()))
    EOF
    uv run --group dev python /tmp/651-ro.py; awk '/^```sh$/{f=1;next} /^```$/{f=0} f' .sdlc/work/651-reviews-run-where-they-catch/checks.md > /tmp/651-check-block.sh; sh -e /tmp/651-check-block.sh && echo CHECK PASS; git status --short | grep -v "^ M\|^??" ; uv run --quiet --script scripts/sdlc.py accept --help >/dev/null 2>&1; echo
Exit: 0
Output:
    REFUSAL: None
    CHECK PASS

### Call 5

Command:
    sh -e /tmp/651-check-block.sh; echo "exit: $?"
Exit: 1
Output:
    exit: 1

### Call 6

Command:
    sh -e /tmp/651-check-block.sh; echo "exit: $?"; git diff --stat plugins/factory/README.md | tail -1; uv run --quiet --script scripts/sdlc.py accept 651 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    exit: 0
     1 file changed, 41 insertions(+), 21 deletions(-)
      "timed_out": false,
      "base": "5b9a93ae23a70b4e49f5326e864eb0c403c057af",
      "problems": [],
      "warnings": []
    }

