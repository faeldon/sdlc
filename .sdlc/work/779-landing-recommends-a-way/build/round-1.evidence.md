# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 533791d8-42ce-4edf-b233-0276e979fe54
Task: build

### Call 1

Command:
    ls .sdlc/work/779-landing-recommends-a-way/ && cat .sdlc/work/779-landing-recommends-a-way/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **The host's measured timings in the sentence.** The plugin knows nothing about how long a host's checks take, and reading them from gate records would add a reader and a guess. The reason the count gives holds on any host: one at a time,
    - **A config key for the threshold or the default way.** The intent adds no key, and two is where landing one at a time starts to cost.
    - **Recommending the direct way on a base with no `[commands] check`, and saying it gates nothing.** The intent's Outcome now puts the plain `yes` first there for any count. A direct landing would check nothing before the changes land, whil
    - **A `yes, with a change` that lands directly.** Out of scope: it keeps proposing, as today, which is how the intent's open question was resolved.

    ## Verification

    - `uv run --group dev pytest tests/test_land_direct_train.py -q`: everything passes, including the rewritten R1 test and the new tests for R2, R3–R5, R8 and R9.
    - `uv run --quiet --script plugins/factory/scripts/factory.py accept <NNN>`: the R10 `checks.md` section exits 0.
    - `./check.sh`: green, `claude plugin validate --strict` included.
    - The person's, at the next landing of two or more factory changes in this repo (`[git] land = "pr"`, `direct = "admin"`, `[commands] check` set):
      - The dialog lists `yes, land directly` first.
      - The opening's sentence names `linux, windows` as running only once the changes are on `main`.
      - Using `leave one out` until one change is left brings `yes` back first, with the pull request recommended.
      - After a direct landing, the Windows job runs on `main` afterwards. The person watches it, as before.

    ?? .sdlc/work/
    c35f4507 Close 764-a-landing-runs-only-the-checks-you-were-shown
    a1ee00e5 A landing runs only the acceptance checks you were shown or the approver cleared, and says what it couldn't read
    8fd1869c Close 769-trial-code-review-beside-ours

### Call 2

Command:
    grep -n "DIRECT_\|def land_question\|def land_short\|PATCHED_SHORT\|_recommend" plugins/factory/scripts/landing.py | head -60; grep -n "land_question\|land_short\|_base_check\|pr_gate\|gated" plugins/factory/scripts/factory.py | head -40
Exit: 0
Stages: 0 0
Output:
    6904:def _check_stale(root: Path, folder: Path, n: int, base: str, row: dict, gated: bool) -> str | None:
    6919:    if gated:
    6958:    row, gated = newest_check(root, folder)
    6962:        why = _check_stale(root, folder, n, base, row, gated)
    8232:    row, gated = newest_check(root, folder)
    8233:    if row is None or gated or row.get("check") != "PASS" or build is None:
    8269:    command = _base_check(root, base)
    8596:    gated = (
    8600:        and landing.pr_gated(root, (train.train_names(root, folder) or (None,))[0])
    8602:    if command is None and not gated:
    8628:        # In a train, a change that never moved opened no round, and is gated all the same: at
    8642:        if gated:
    11520:    exit: zsh's `-n` gives a negated pipe (`! a | b`) the exit of a `!` on the pipe it didn't run
    13601:# stacked on the one before it, gated once at the tip, and closed, by `sdlc.py`'s own `ship` and
    13781:    gated and reviewed on the base they had; or `refused`, with why, the worktree as `fresh` found
    13810:            "were gated and reviewed on the base they had, so it carries on there, and landing "
    13816:            f"{folder.name} stopped part way at stage: build: its rounds were gated and reviewed "
    13824:            f"{folder.name} takes a patch round at stage: {stage}: its rounds were gated and "
    15788:    check = _base_check(main, base)
    16384:    command = _base_check(main, base) if base else None

### Call 3

Command:
    sed -n 2085,2400p plugins/factory/scripts/landing.py; grep -n "def cmd_land_check" plugins/factory/scripts/*.py
Exit: 0
Output:
        "result shown and the rest landed"
    )
    CASES_AFTER_SHORT = (
        "A paid run: the skills' cases run after your yes, at most ${ceiling}{unknown}; a change whose "
        "cases fail, hit the environment, are inconclusive or are skipped is left out of the train "
        "with the result shown, the rest landing."
    )
    CASES_TO_RUN = ", to run after your yes"


    def _cases_ceiling(batch: list[dict]) -> tuple[float, str, bool]:
        """The batch's skills' cases' total ceiling, as the question says it: the sum of the caps of
        the cases still to run (due, not `noted`), or of every change's when all are noted (632 R8),
        each change's own cap (313 R16); `, not counting an unread scope's unknown cap` where one is
        unknown (313 F6); and whether any is still to run."""
        cased = [c for c in batch if c["cases"]]
        later = [c for c in cased if not c["cases"].get("noted")]
        caps = [c["cases"].get("cap_usd") for c in later or cased]
        unknown = ", not counting an unread scope's unknown cap" if None in caps else ""
    plugins/factory/scripts/landing.py:2481:def cmd_land_check(root: Path, idents: list[str], asking: bool = False) -> int:

### Call 4

Command:
    sed -n 2481,2700p plugins/factory/scripts/landing.py
Exit: 0
Output:
            i += 1
        if quote:
            return [], "a quote left open"
        return parts, None


    def _path_refusal(word: str, checkout: Path) -> str | None:
        """Why `word`, a command's argument, reaches outside `checkout`: absolute, `~`, a `..`
        component, or an existing path that resolves outside it (a symlink out). None when it
        doesn't."""
        if word.startswith(("/", "~")) or re.match(r"^[A-Za-z]:[/\\]", word):
            return f"`{word}` names a path outside the checkout"
        if ".." in re.split(r"[/\\]", word):
            return f"`{word}` has a `..` component"
        path = checkout / word
        if os.path.lexists(path):
            try:
                path.resolve().relative_to(checkout.resolve())
            except (ValueError, OSError):
                return f"`{word}` resolves outside the checkout"

### Call 5

Command:
    wc -l tests/test_land_direct_train.py && grep -n "^def \|^@pytest\|^[A-Z_]* = " tests/test_land_direct_train.py
Exit: 0
Output:
    357:@pytest.mark.parametrize("by", ["person", "auto"])
    358:def test_no_train_begins_by_a_person_or_a_batch_in_an_agent_s_session(
    378:def test_only_a_direct_train_records_its_way(tmp_path, fake, remote, capsys) -> None:
    397:def _direct_train(tmp_path, capsys, config: str = lp.PR + DIRECT_ROLE):
    405:def _closes(calls: list[list[str]]) -> list[list[str]]:
    410:def _body(repo, sha: str) -> str:
    414:def test_a_direct_train_lands_each_change_with_no_pull_request(
    456:def _at_close(root, capsys) -> dict:
    462:@pytest.mark.parametrize("case", ["role lowered", "deploy", "fold"])
    463:def test_a_direct_train_stops_rather_than_proposing(
    503:def test_a_change_the_marshal_adds_to_a_direct_train_is_proposed(
    533:def _stopped_after_the_push(root, capsys, monkeypatch) -> None:
    544:def remote_of(root):
    548:def test_a_direct_close_stopped_after_its_push_is_finished_on_rerun(
    572:def test_a_lost_race_stops_the_direct_train_cleanly(
    609:def test_stop_and_eject_leave_a_change_handed_to_close(
    629:def test_a_direct_close_the_train_never_heard_finish_is_recorded_landed(
    649:def _marked(reading, capsys, monkeypatch) -> None:
    665:def test_a_mark_close_has_no_record_of_is_cleared_and_closed_afresh(
    684:def test_a_mark_whose_check_won_t_read_is_kept(tmp_path, fake, remote, capsys, monkeypatch) -> None:

### Call 6

Command:
    sed -n 1,60p tests/test_land_direct_train.py && sed -n 100,330p tests/test_land_direct_train.py
Exit: 0
Output:
    # ---------------------------------------------------------------- R6, R7: begun directly


    def _asked(tmp_path, capsys, config: str = lp.PR + DIRECT_ROLE):
        """`_host()`, its question asked as the land skill's Step 2 asks it: `land-check --asking`."""
        root = _host(tmp_path, config)
        _land_check(root, capsys, asking=True)
        return root


    def _begin(root, capsys, by: str = "person", way: str | None = "direct", names=("001", "002")):
        return lp._run(capsys, factory.train.cmd_train, root, begin=list(names), by=by, way=way)


    @pytest.mark.parametrize("case", ["auto", "autopilot", "local", "unasked", "unoffered", "later"])
    def test_way_direct_refuses_at_begin(tmp_path, fake, remote, capsys, monkeypatch, case) -> None:
        """R6: `--way direct` is refused for `--by auto` or `autopilot`, a base landing here, and a
        question that didn't offer it for every change named, each before the base is pulled or the

### Call 7

Command:
    grep -n "^PR\b\|^PR =\|^GITHUB\|^def _repo\|^def _ready\|^def _entry\|^def _run" -A14 tests/test_land_pr.py | head -120; grep -n "pr_checks\|def gate_checks" -A6 plugins/factory/scripts/landing.py | head -40
Exit: 0
Stages: 0 0
Output:
    1504-
    1505-
    1506-# What a prerequisite `sdlc.py pr-check` doesn't find `met` refuses (555 R2, R8), with its way on.
    --
    4363:    """Close's `pr_checks` as a stop names them, each with its state (708)."""
    4364:    checks = shown.get("pr_checks") or {}
    4365-    return ", ".join(f"{n} {s}" for n, s in checks.items()) or "unread"
    4366-
    4367-
    4368-def _pr_red(root: Path, main: Path, folder: Path, state: dict, shown: dict) -> int:
    4369-    """A named check red on an open pull request (708 R8): the change put back in line, three
    4370-    writes in this order, so a rerun after a kill finds a state it resumes from. It is recorded
    --
    4380:    checks = shown.get("pr_checks") or {}
    4381-    mine["reproposes"] = {**pr, "checks": checks}
    4382-    mine.pop("proposed", None)
    4383-    factory.train.write_train(main, state)
    4384-    out = {"change": name, "state": "red", "pr": pr, "checks": checks}
    4385-    links = shown.get("pr_check_links")
    4386-    links = links if isinstance(links, dict) else {}

### Call 8

Command:
    grep -n "def dialog_answers\|def ask_fields" -A30 plugins/factory/scripts/factory.py | head -80
Exit: 0
Stages: 0 0
Output:
    2577-    dialog, typed = dialog_answers(pool, own)
    2578-    return {"details": details, "question": short_question(opening, eye, dialog, typed),
    2579-            "typed": typed}  # fmt: skip
    2580-
    2581-
    2582-NO_GATE_EYE = "No gate configured: nothing checks a build before its reviewers read it."
    2583-
    2584-
    2585-def run_eye(start: dict, check: str | None) -> list[str]:
    2586-    """The `⚠ ` lines a build's or a seed's run gives (499 R4): no gate configured, then each
    2587-    role on Fable with what Fable spends."""
    2588-    eye = [] if check else [NO_GATE_EYE]
    2589-    if on := on_fable(start):
    2590-        eye.append(f"{_listed([role_name(r) for r in on])} on Fable ({FABLE_SPEND}).")
    2591-    return eye + trial.eye_lines(start)
    2592-
    2593-
    2594-def build_short(start: dict, check: str | None) -> tuple[str, list[str]]:
    2595-    """The build gate's short form (499 R2, R4), from the `start` output `build_question()` reads:
    2596-    the opening line in the form the run takes (a step the person stopped, 629, a reask, a

### Call 9

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land_direct_train.py")
    t = p.read_text()
    old_host = '''def _host(tmp_path, config: str = lp.PR + DIRECT_ROLE, auto: bool = False):
        """A host landing as `config` says, its `[land] auto` committed off unless `auto`, so a batch
        asks, with two ready changes, 001-aa and 002-bb."""
        root = lp._repo(tmp_path, config)
        if not auto:
            (root / ".sdlc" / "factory.toml").write_text(AUTO_OFF, encoding="utf-8", newline="\\n")
    '''
    new_host = '''def _host(
        tmp_path, config: str = lp.PR + DIRECT_ROLE, auto: bool = False, check: str | None = "true",
        land: str = "",
    ):
        """A host landing as `config` says, with `check` its `[commands] check` (none for None), its
        `[land] auto` committed off unless `auto`, so a batch asks, and `land` more `[land]` lines,
        with two ready changes, 001-aa and 002-bb."""
        root = lp._repo(tmp_path, config, check)
        if not auto:
            toml = AUTO_OFF + land
            (root / ".sdlc" / "factory.toml").write_text(toml, encoding="utf-8", newline="\\n")
    '''
    assert old_host in t
    t = t.replace(old_host, new_host)
    old_lc = '''def _land_check(root, capsys, asking: bool = False) -> dict:
        code, out = lp._run(capsys, landing.cmd_land_check, root, [], asking)'''
    new_lc = '''def _land_check(root, capsys, asking: bool = False, names: tuple = ()) -> dict:
        code, out = lp._run(capsys, landing.cmd_land_check, root, list(names), asking)'''
    assert old_lc in t
    t = t.replace(old_lc, new_lc)

    old_r1 = '''def test_a_qualifying_account_is_offered_the_direct_answer(tmp_path, fake, remote, capsys) -> None:
        """R3: offered, the dialog holds four answers, the direct one among them, and `leave one out`
        moves to `typed` and the `Also, typed:` line; `direct` is pr-check's."""
        out = _land_check(_host(tmp_path), capsys)
        asked = out["question"].splitlines()[-1]
        dialog = asked.rpartition(" (")[2].removesuffix(")").split(" / ")
        assert dialog == ["yes", "yes, with a change", landing.DIRECT_LAND_ANSWER,
                          "show the details"], asked  # fmt: skip
    '''
    new_r1 = '''def _dialog(out: dict) -> list[str]:
        asked = out["question"].splitlines()[-1]
        return asked.rpartition(" (")[2].removesuffix(")").split(" / ")


    TODAY_DIALOG = ["yes", "yes, with a change", landing.DIRECT_LAND_ANSWER, "show the details"]


    def test_a_qualifying_account_is_offered_the_direct_answer(tmp_path, fake, remote, capsys) -> None:
        """R3: offered, the dialog holds four answers, the direct one among them, and `leave one out`
        moves to `typed` and the `Also, typed:` line; `direct` is pr-check's. 779 R1: for two changes
        on a base naming a `[commands] check`, `yes, land directly` comes first."""
        out = _land_check(_host(tmp_path), capsys)
        dialog = _dialog(out)
        assert dialog == [landing.DIRECT_LAND_ANSWER, "yes", "yes, with a change",
                          "show the details"], dialog  # fmt: skip
    '''
    assert old_r1 in t
    t = t.replace(old_r1, new_r1)

    old_r6 = '''    assert out["details"].endswith(f"main is never pushed? Or, on yes, land directly: {said}?")
    '''
    new_r6 = old_r6 + '''    assert "Recommended:" not in out["details"], out["details"]  # 779 R6
    '''
    assert old_r6 in t
    t = t.replace(old_r6, new_r6)

    old_r9 = '''    path = factory._slot_dir(root) / landing.LAND_SHOWN
        path.write_text(json.dumps({k: v for k, v in record.items() if k != "direct"}), "utf-8")
        record, said = landing.read_shown(root)
        assert said is None and record is not None and not record.get("direct"), (record, said)
    '''
    new_r9 = old_r9 + '''

    @pytest.mark.parametrize("check", ["true", None])
    def test_a_one_change_question_records_the_offer_too(
        tmp_path, fake, remote, capsys, check
    ) -> None:
        """779 R9: a question that offers the direct answer records `direct: true` whatever its count,
        and whether or not the base names a `[commands] check`, though it recommends the pull
        request."""
        root = _host(tmp_path, check=check)
        _land_check(root, capsys, asking=True, names=("001",))
        record, said = landing.read_shown(root)
        assert said is None and record["direct"] is True, record
        assert record["changes"] == ["001-aa"], record
    '''
    assert old_r9 in t
    t = t.replace(old_r9, new_r9)
    p.write_text(t)
    EOF
    grep -n "def write_shown" -A25 plugins/factory/scripts/landing.py | grep -n "changes\|names" | head
Exit: 0
Stages: 0 0 0
Output:
    3:1141-    names: list[str],
    12:1150-    change of `names` with its block's lines, the time and the `checks_sha()` it showed (`shas`,
    16:1154-    text file's path as the preview names it (`shown_path()`), or None and a warning when a write
    24:1162-        for name, entry in ((record or {}).get("changes") or {}).items()
    25:1163-        if name not in names

### Call 10

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land_direct_train.py")
    t = p.read_text()
    t = t.replace('''    assert record["changes"] == ["001-aa"], record
    ''', '''    assert list(record["changes"]) == ["001-aa"], record
    ''')
    anchor = '''def test_the_direct_terms_name_the_push_and_no_pull_request('''
    new = '''@pytest.mark.parametrize(
        "case, check, names",
        [("one change", "true", ("001",)), ("unchecked", None, ()), ("unchecked one", None, ("001",))],
    )
    def test_the_pull_request_stays_first_for_one_change_or_an_unchecked_base(
        tmp_path, fake, remote, capsys, case, check, names
    ) -> None:
        """779 R2: offered the direct answer, a question naming one change, or any on a base naming no
        `[commands] check`, keeps today's order: `yes` first, the direct answer after the other
        yeses, the details untouched by any recommendation (R6)."""
        out = _land_check(_host(tmp_path, check=check), capsys, names=names)
        assert out["direct"]["offered"] is True, out["direct"]
        assert _dialog(out) == TODAY_DIALOG, case
        assert out["typed"] == ["leave one out", "no"], out["typed"]
        assert "Recommended:" not in out["details"], out["details"]
        said = landing.DIRECT_SAID.format(base="main")
        assert out["details"].endswith(f"main is never pushed? Or, on yes, land directly: {said}?")


    # The recommendation the short form's opening carries right after `DIRECT_SHORT` (779 R3, R4): by
    # its case, and whether the pull requests' named checks (`linux, windows`) are the gate.
    RECOMMENDED = {
        ("direct", False): (
            "Recommended: yes, land directly, since pull requests land one at a time, each waiting "
            "for its own checks and its merge before the next is proposed, while landing directly "
            "gates the batch once at the tip and closes each change with no wait."
        ),
        ("direct", True): (
            "Recommended: yes, land directly, since pull requests land one at a time, each waiting "
            "for its own checks and its merge before the next is proposed, while landing directly "
            "gates the batch once at the tip and closes each change with no wait; the checks its "
            "pull requests would wait for (linux, windows) run only once the changes are on main, "
            "where its CI runs them."
        ),
        ("pr", False): (
            "Recommended: yes, since one change lands in about the same time either way, and main's "
            "rules run on its pull request before it reaches main, not after."
        ),
        ("pr", True): (
            "Recommended: yes, since one change lands in about the same time either way, and its "
            "pull request's named checks (linux, windows) pass before it reaches main, not after."
        ),
        ("unchecked", False): (
            "Recommended: yes, since main names no [commands] check, so landing directly would check "
            "nothing before the changes land, while main's rules run on its pull request before each "
            "reaches main."
        ),
        ("unchecked", True): (
            "Recommended: yes, since main names no [commands] check, so landing directly would check "
            "nothing before the changes land, while each pull request's named checks (linux, "
            "windows) pass before each reaches main."
        ),
    }
    OFFER = {"floor": "write", "role": "admin", "offered": True, "why": None}


    @pytest.mark.parametrize("named", [False, True])
    @pytest.mark.parametrize("n, checked", [(1, True), (2, True), (1, False), (2, False)])
    def test_the_opening_recommends_one_answer_and_says_why(n, checked, named) -> None:
        """779 R3: offered the direct answer, the opening names exactly one recommended answer, right
        after `DIRECT_SHORT`, by the count and whether the base names a check. R4: `{checks}` says the
        pull requests' named checks where `pr_checks` names them, else the base's rules. R5: it still
        opens saying a plain yes proposes, and still carries `DIRECT_SHORT`."""
        batch = [lp._entry(f"00{i}-{c}") for i, c in zip(range(1, n + 1), "ab")]
        pr_gate = {"rest": landing.PR_REST_NONE, "checks": ["linux", "windows"]} if named else None
        opening, _ = landing.land_short(batch, "main", True, True, False, OFFER, pr_gate,
                                        checked=checked)  # fmt: skip
        case = "unchecked" if not checked else "direct" if n >= 2 else "pr"
        assert opening.startswith(f"Yes proposes {n} change{'s' if n != 1 else ''} in this order, ")
        assert f"{landing.DIRECT_SHORT.format(base='main')} {RECOMMENDED[case, named]} " in opening
        assert opening.count("Recommended:") == 1, opening
        for (other, with_names), sentence in RECOMMENDED.items():
            if (other, with_names) != (case, named):
                assert sentence not in opening, (other, with_names)
        long = landing.land_question(batch, "main", 3, True, pr=True, direct=OFFER, pr_gate=pr_gate,
                                     checked=checked)  # fmt: skip
        assert "Recommended:" not in long, long  # R6


    def test_the_count_is_the_batch_the_question_names(tmp_path, fake, remote, capsys) -> None:
        """779 R8: the recommendation counts the changes the question names, never those ready: cut
        to one by `[land] batch`, one change and the pull request; both named, the direct way; one
        named, as after `leave one out`, the pull request."""
        pr_first = RECOMMENDED["pr", False]
        out = _land_check(_host(tmp_path / "one", land="batch = 1\\n"), capsys)
        assert [c["change"] for c in out["batch"]] == ["001-aa"], out["batch"]
        assert pr_first in out["question"] and _dialog(out) == TODAY_DIALOG, out["question"]
        root = _host(tmp_path / "two")
        out = _land_check(root, capsys, names=("001", "002"))
        assert RECOMMENDED["direct", False] in out["question"], out["question"]
        assert _dialog(out)[0] == landing.DIRECT_LAND_ANSWER, out["question"]
        out = _land_check(root, capsys, names=("001",))
        assert pr_first in out["question"] and _dialog(out) == TODAY_DIALOG, out["question"]


    '''
    assert anchor in t
    t = t.replace(anchor, new + anchor, 1)
    p.write_text(t)
    EOF
    (tmp_path=1; true); uv run --group dev pytest tests/test_land_direct_train.py -q -x -p no:randomly 2>&1 | tail -15
Exit: 0
Output:
            out = _land_check(_host(tmp_path), capsys)
            dialog = _dialog(out)
    >       assert dialog == [landing.DIRECT_LAND_ANSWER, "yes", "yes, with a change",
                              "show the details"], dialog  # fmt: skip
    E       AssertionError: ['yes', 'yes, with a change', 'yes, land directly', 'show the details']
    E       assert ['yes', 'yes,... the details'] == ['yes, land d... the details']
    E
    E         At index 0 diff: 'yes' != 'yes, land directly'
    E         Use -v to get more diff

    tests/test_land_direct_train.py:281: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land_direct_train.py::test_a_qualifying_account_is_offered_the_direct_answer
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed, 11 passed in 13.25s

### Call 11

Command:
    grep -n "def remote" -A15 tests/test_pull_request.py | head -25
Exit: 0
Stages: 0 0
Output:
    690:def remote(tmp_path, monkeypatch) -> Path:
    691-    """The bare repo the fake `gh` reads an open pull request's head from."""
    692-    monkeypatch.setenv("FAKE_GH_REMOTE", str(_bare(tmp_path)))
    693-    return _bare(tmp_path)
    694-
    695-
    696-def _shipped(
    697-    root: Path, slug: str = "thing", held: str = "", closes: str = "", fixes: str = ""
    698-) -> tuple[Path, str]:
    699-    """A change opened in its worktree, shipped and committed there, as /sdlc:ship leaves it, with
    700-    `held` in its entries.md, and `closes` and `fixes` on its intent."""
    701-    assert sdlc.cmd_new(root, slug, 1, None, worktree=True) == 0
    702-    branch = next(b for _, b in sdlc.worktrees(root) if b.endswith(f"-{slug}"))
    703-    tree = root / ".claude" / "worktrees" / branch
    704-    folder = tree / ".sdlc" / "work" / branch
    705-    text = intents.written((folder / "intent.md").read_text(encoding="utf-8"))

### Call 12

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land_direct_train.py")
    t = p.read_text()
    old = '''def test_the_count_is_the_batch_the_question_names(tmp_path, fake, remote, capsys) -> None:
        """779 R8: the recommendation counts the changes the question names, never those ready: cut
        to one by `[land] batch`, one change and the pull request; both named, the direct way; one
        named, as after `leave one out`, the pull request."""
        pr_first = RECOMMENDED["pr", False]
        out = _land_check(_host(tmp_path / "one", land="batch = 1\\n"), capsys)
        assert [c["change"] for c in out["batch"]] == ["001-aa"], out["batch"]
        assert pr_first in out["question"] and _dialog(out) == TODAY_DIALOG, out["question"]
        root = _host(tmp_path / "two")
    '''
    new = '''def test_the_count_is_the_batch_the_question_names(tmp_path, fake, remote, capsys) -> None:
        """779 R8: the recommendation counts the changes the question names, never those ready: both
        named, the direct way; one named, as after `leave one out`, the pull request."""
        pr_first = RECOMMENDED["pr", False]
        root = _host(tmp_path)
    '''
    assert old in t
    t = t.replace(old, new)
    anchor = '''def test_the_direct_terms_name_the_push_and_no_pull_request('''
    add = '''def test_the_count_is_after_the_batch_limit(tmp_path, fake, remote, capsys) -> None:
        """779 R8: two changes ready, cut to one by `[land] batch = 1`: the question names one, and
        recommends the pull request."""
        out = _land_check(_host(tmp_path, land="batch = 1\\n"), capsys)
        assert [c["change"] for c in out["batch"]] == ["001-aa"], out["batch"]
        assert out["over_limit"] == ["002-bb"], out
        assert RECOMMENDED["pr", False] in out["question"], out["question"]
        assert _dialog(out) == TODAY_DIALOG, out["question"]


    '''
    t = t.replace(anchor, add + anchor, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest tests/test_land_direct_train.py -q -p no:randomly 2>&1 | grep -E "FAILED|ERROR|passed|failed|Error:" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       TypeError: land_short() got an unexpected keyword argument 'checked'
    E       TypeError: land_short() got an unexpected keyword argument 'checked'
    E       TypeError: land_short() got an unexpected keyword argument 'checked'
    E       TypeError: land_short() got an unexpected keyword argument 'checked'
    E       TypeError: land_short() got an unexpected keyword argument 'checked'
    E       TypeError: land_short() got an unexpected keyword argument 'checked'
    E       AssertionError: Yes proposes 2 changes in this order, 001-aa, 002-bb: each committed, stacked on main, gated once at the tip, and proposed one pull request at a time, each finished once GitHub merges it. Yes, land directly closes ea
    E       AssertionError: Yes proposes 1 change in this order, 001-aa: each committed, stacked on main, gated once at the tip, and proposed one pull request at a time, each finished once GitHub merges it. Yes, land directly closes each instea
    FAILED tests/test_land_direct_train.py::test_a_qualifying_account_is_offered_the_direct_answer
    FAILED tests/test_land_direct_train.py::test_the_opening_recommends_one_answer_and_says_why[1-True-False]
    FAILED tests/test_land_direct_train.py::test_the_opening_recommends_one_answer_and_says_why[1-True-True]
    FAILED tests/test_land_direct_train.py::test_the_opening_recommends_one_answer_and_says_why[2-True-False]
    FAILED tests/test_land_direct_train.py::test_the_opening_recommends_one_answer_and_says_why[2-True-True]
    FAILED tests/test_land_direct_train.py::test_the_opening_recommends_one_answer_and_says_why[1-False-False]
    FAILED tests/test_land_direct_train.py::test_the_opening_recommends_one_answer_and_says_why[1-False-True]
    FAILED tests/test_land_direct_train.py::test_the_opening_recommends_one_answer_and_says_why[2-False-False]
    FAILED tests/test_land_direct_train.py::test_the_opening_recommends_one_answer_and_says_why[2-False-True]
    FAILED tests/test_land_direct_train.py::test_the_count_is_the_batch_the_question_names
    FAILED tests/test_land_direct_train.py::test_the_count_is_after_the_batch_limit
    11 failed, 40 passed in 78.31s (0:01:18)

### Call 13

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (old, t.count(old))
        t = t.replace(old, new)

    rep('''    direct: dict | None = None,
        pr_gate: dict | None = None,
    ) -> str:
        """The batch's question,''', '''    direct: dict | None = None,
        pr_gate: dict | None = None,
        checked: bool = True,
    ) -> str:
        """The batch's question,''')
    rep('''    `yes, land directly` joins the answers after the other yeses. With `pr_gate`,''',
        '''    `yes, land directly` joins the answers after the other yeses, or before them where
        `_recommends()` gives `direct` for the batch and `checked` (the base names a `[commands]
        check`, 779 R1, R2). With `pr_gate`,''')
    rep('''    checked = [c for c in batch if c["checks"]]
        if checked and all(k.get("passed") for c in checked for k in c["checks"]):''',
        '''    with_checks = [c for c in batch if c["checks"]]
        if with_checks and all(k.get("passed") for c in with_checks for k in c["checks"]):''')
    rep('''    elif checked:
            # Again as stacked''', '''    elif with_checks:
            # Again as stacked''')
    rep('''        answers = f"yes / yes, with a change / {DIRECT_LAND_ANSWER} / leave one out / no"
            runs =''', '''        answers = f"yes / yes, with a change / {DIRECT_LAND_ANSWER} / leave one out / no"
            if _recommends(n, checked) == "direct":
                answers = f"{DIRECT_LAND_ANSWER} / yes / yes, with a change / leave one out / no"
            runs =''')
    rep('''DIRECT_SHORT = (
        "Yes, land directly closes each instead with no pull request, its Close pushed to the "
        "remote's {base} first."
    )
    ''', '''DIRECT_SHORT = (
        "Yes, land directly closes each instead with no pull request, its Close pushed to the "
        "remote's {base} first."
    )


    # The answer the short form recommends where the direct one is offered (779 R3), by
    # `_recommends()`'s case, each right after `DIRECT_SHORT`, and what each says of the checks
    # (`{checks}`, R4): the pull requests' named checks (`{names}`) where `[git] pr_checks` names them,
    # else the base's rules. Never in the details, which a recommendation is no term of (R6).
    DIRECT_RECOMMENDED = (
        "Recommended: yes, land directly, since pull requests land one at a time, each waiting for "
        "its own checks and its merge before the next is proposed, while landing directly gates the "
        "batch once at the tip and closes each change with no wait{checks}."
    )
    PR_RECOMMENDED = (
        "Recommended: yes, since one change lands in about the same time either way, and {checks} "
        "before it reaches {base}, not after."
    )
    UNCHECKED_RECOMMENDED = (
        "Recommended: yes, since {base} names no [commands] check, so landing directly would check "
        "nothing before the changes land, while {checks} before each reaches {base}."
    )
    DIRECT_CHECKS_AFTER = (
        "; the checks its pull requests would wait for ({names}) run only once the changes are on "
        "{base}, where its CI runs them"
    )
    PR_CHECKS_NAMED = "its pull request's named checks ({names}) pass"
    EACH_CHECKS_NAMED = "each pull request's named checks ({names}) pass"
    PR_RULES = "{base}'s rules run on its pull request"


    def _recommends(n: int, checked: bool) -> str:
        """The answer a question offering the direct one recommends (779 R1–R3): `direct` for two or
        more changes on a base naming a `[commands] check`, `pr` for one, and `unchecked` on a base
        naming none, whatever the count."""
        if not checked:
            return "unchecked"
        return "direct" if n >= 2 else "pr"


    def _recommended(n: int, base: str, checked: bool, pr_gate: dict | None) -> str:
        """The short form's `Recommended:` sentence for `_recommends()`'s case (779 R3, R4)."""
        case = _recommends(n, checked)
        names = ", ".join(pr_gate["checks"]) if pr_gate else None
        if case == "direct":
            after = DIRECT_CHECKS_AFTER.format(names=names, base=base) if names else ""
            return DIRECT_RECOMMENDED.format(checks=after)
        named = PR_CHECKS_NAMED if case == "pr" else EACH_CHECKS_NAMED
        checks = named.format(names=names) if names else PR_RULES.format(base=base)
        said = PR_RECOMMENDED if case == "pr" else UNCHECKED_RECOMMENDED
        return said.format(checks=checks, base=base)
    ''')
    rep('''    direct: dict | None = None,
        pr_gate: dict | None = None,
    ) -> tuple[str, list[str]]:''', '''    direct: dict | None = None,
        pr_gate: dict | None = None,
        checked: bool = True,
    ) -> tuple[str, list[str]]:''')
    rep('''    offered, the opening says what `yes, land directly` does instead (`DIRECT_SHORT`, 686 R4).
        With `pr_gate`,''', '''    offered, the opening says what `yes, land directly` does instead (`DIRECT_SHORT`, 686 R4),
        then which answer it recommends and why (`_recommended()`, by the count and `checked`, 779
        R3). With `pr_gate`,''')
    rep('''            opening += " " + DIRECT_SHORT.format(base=base)
    ''', '''            opening += " " + DIRECT_SHORT.format(base=base)
                opening += " " + _recommended(n, base, checked, pr_gate)
    ''')
    rep('''    gated = bool(trunk) and factory._base_check(root, trunk) is not None
        # 708 R13: where the pull requests' named checks are the gate, the question says so.
        checks = gate_checks(root)
        rest = factory._base_command(root, trunk, "pr_rest") if checks and trunk else None
        pr_gate = {"rest": rest or PR_REST_NONE, "checks": checks} if checks else None
        gated = gated or bool(pr_gate)''', '''    local = bool(trunk) and factory._base_check(root, trunk) is not None
        # 708 R13: where the pull requests' named checks are the gate, the question says so.
        checks = gate_checks(root)
        rest = factory._base_command(root, trunk, "pr_rest") if checks and trunk else None
        pr_gate = {"rest": rest or PR_REST_NONE, "checks": checks} if checks else None
        gated = local or bool(pr_gate)''')
    rep('''        long = land_question(
                batch, base, cfg["land"]["moves"], gated, deploy, cleanup, pr, joins, offer, pr_gate
            )
            short = land_short(batch, base, gated, pr, joins, offer, pr_gate)''', '''        long = land_question(
                batch, base, cfg["land"]["moves"], gated, deploy, cleanup, pr, joins, offer, pr_gate,
                checked=local,
            )
            short = land_short(batch, base, gated, pr, joins, offer, pr_gate, checked=local)''')
    p.write_text(t)
    EOF
    uv run --group dev pytest tests/test_land_direct_train.py -q -p no:randomly -n 4 2>&1 | grep -E "FAILED|ERROR|passed|failed|Error:" | head -30
Exit: 0
Stages: 0 0 0
Output:
    51 passed in 42.15s

### Call 14

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q -p no:randomly -n 4 -k "qualifying_account or count_is" 2>&1 | grep -E "^E   .*Assert|FAILED|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['yes', 'yes, with a change', 'yes, land directly', 'show the details']
    E       AssertionError: Yes proposes 2 changes in this order, 001-aa, 002-bb: each committed, stacked on main, gated once at the tip, and proposed one pull request at a time, each finished once GitHub merges it. Yes, land directly closes ea
    FAILED tests/test_land_direct_train.py::test_a_qualifying_account_is_offered_the_direct_answer
    FAILED tests/test_land_direct_train.py::test_the_count_is_the_batch_the_question_names
    2 failed, 1 passed in 3.19s

### Call 15

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q -p no:randomly -n 4 -k "qualifying_account or pull_request_stays_first or opening_recommends" 2>&1 | grep -E "^E   .*Assert|FAILED|passed|failed" | cut -c1-200 | head -20
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: unchecked
    FAILED tests/test_land_direct_train.py::test_the_opening_recommends_one_answer_and_says_why[1-False-False]
    FAILED tests/test_land_direct_train.py::test_the_opening_recommends_one_answer_and_says_why[1-False-True]
    FAILED tests/test_land_direct_train.py::test_the_opening_recommends_one_answer_and_says_why[2-False-False]
    FAILED tests/test_land_direct_train.py::test_the_opening_recommends_one_answer_and_says_why[2-False-True]
    FAILED tests/test_land_direct_train.py::test_the_pull_request_stays_first_for_one_change_or_an_unchecked_base[unchecked-None-names1]
    5 failed, 7 passed in 3.75s

### Call 16

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q -p no:randomly -n 4 -k "pull_request_stays_first or opening_recommends or count_is" 2>&1 | grep -E "^E   .*Assert|FAILED|passed|failed" | cut -c1-200 | head -20
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: Yes proposes 1 change in this order, 001-aa: each committed, stacked on main, gated once at the tip, and proposed one pull request at a time, each finished once GitHub merges i
    E       AssertionError: one change
    E       AssertionError: Yes proposes 1 change in this order, 001-aa: each committed, stacked on main, gated once at the tip, and proposed one pull request at a time, each finished once GitHub merges i
    FAILED tests/test_land_direct_train.py::test_the_opening_recommends_one_answer_and_says_why[1-True-False]
    FAILED tests/test_land_direct_train.py::test_the_opening_recommends_one_answer_and_says_why[1-True-True]
    FAILED tests/test_land_direct_train.py::test_the_count_is_the_batch_the_question_names
    FAILED tests/test_land_direct_train.py::test_the_pull_request_stays_first_for_one_change_or_an_unchecked_base[one change-true-names0]
    FAILED tests/test_land_direct_train.py::test_the_count_is_after_the_batch_limit
    5 failed, 9 passed in 6.09s

### Call 17

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q -p no:randomly -n 4 -k "opening_recommends" 2>&1 | grep -E "^E   .*Assert|FAILED|passed|failed" | cut -c1-200 | head -20
Exit: 0
Stages: 1 0 0 0
Output:
    FAILED tests/test_land_direct_train.py::test_the_opening_recommends_one_answer_and_says_why[1-True-True]
    FAILED tests/test_land_direct_train.py::test_the_opening_recommends_one_answer_and_says_why[1-False-True]
    FAILED tests/test_land_direct_train.py::test_the_opening_recommends_one_answer_and_says_why[2-True-True]
    FAILED tests/test_land_direct_train.py::test_the_opening_recommends_one_answer_and_says_why[2-False-True]
    4 failed, 4 passed in 0.62s

### Call 18

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q -p no:randomly -k "opening_recommends" --tb=line 2>&1 | grep -E "^/|Error" | cut -c1-160 | head -5
Exit: 0
Stages: 1 0 0 0
Output:
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:357: assert "Yes, land directly closes ea
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:357: assert "Yes, land directly closes ea
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:357: assert "Yes, land directly closes ea
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:357: assert "Yes, land directly closes ea

### Call 19

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q -p no:randomly -k "opening_recommends" --tb=line 2>&1 | grep -E "^/|passed|failed" | cut -c1-200 | head -5
Exit: 0
Stages: 1 0 0 0
Output:
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:357: assert "Yes, land directly closes each instead with no pull request, its Clo
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:357: assert "Yes, land directly closes each instead with no pull request, its Clo
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:357: assert "Yes, land directly closes each instead with no pull request, its Clo
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:357: assert "Yes, land directly closes each instead with no pull request, its Clo
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:357: assert "Yes, land directly closes each instead with no pull request, its Clo

### Call 20

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q -p no:randomly -n 4 -k "question_is_today_s" --tb=line 2>&1 | grep -E "^/|passed|failed" | cut -c1-200 | head -8
Exit: 0
Stages: 1 0 0 0
Output:
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:263: AssertionError: unread
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:263: AssertionError: unset
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:263: AssertionError: below the floor
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:263: AssertionError: clear
    4 failed, 1 passed in 2.41s

### Call 21

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q -p no:randomly -n 4 -k "direct_terms_name or pull_request_stays_first or opening_recommends" --tb=line 2>&1 | grep -E "^/|passed|failed" | cut -c1-200 | head -14
Exit: 0
Stages: 1 0 0 0
Output:
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:364: AssertionError: Propose 1 change in this order, 001-a, each shipped with its
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:364: AssertionError: Propose 2 changes in this order, 001-a, 002-b, each shipped
    E   AssertionError: Propose 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as shown, or the one you give, committed, stacked in this order on main, gated once at the ti
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:364: AssertionError: Propose 2 changes in this order, 001-a, 002-b, each shipped
    E   AssertionError: Propose 1 change in this order, 001-a, each shipped with its approver's impact as shown, or the one you give, committed, stacked in this order on main, gated once at the tip (a cha
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:364: AssertionError: Propose 1 change in this order, 001-a, each shipped with its
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:364: AssertionError: Propose 1 change in this order, 001-a, each shipped with its
    E   AssertionError: Propose 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as shown, or the one you give, committed, stacked in this order on main, gated once at the ti
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:364: AssertionError: Propose 2 changes in this order, 001-a, 002-b, each shipped
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:364: AssertionError: Propose 2 changes in this order, 001-a, 002-b, each shipped
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:302: AssertionError: Propose 1 change in this order, 001-aa, each shipped with it
    E   AssertionError: Propose 1 change in this order, 001-aa, each shipped with its approver's impact as shown, or the one you give, committed, stacked in this order on main, gated once at the tip (a ch
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:302: AssertionError: Propose 1 change in this order, 001-aa, each shipped with it
    E   AssertionError: Propose 1 change in this order, 001-a, each shipped with its approver's impact as shown, or the one you give, committed, stacked in this order on main, gated once at the tip (a cha

### Call 22

Command:
    grep -n "offer is not None, shas" plugins/factory/scripts/landing.py; grep -n "checked=local" plugins/factory/scripts/landing.py
Exit: 0
Output:
    2611:        path, wrote = write_shown(root, names, blocks, text, record, offer is not None, shas)
    2596:            checked=local,
    2598:        short = land_short(batch, base, gated, pr, joins, offer, pr_gate, checked=local)

### Call 23

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q -p no:randomly -n 4 -k "records_the_offer_too" --tb=line 2>&1 | grep -E "^/|passed|failed" | cut -c1-200 | head -5
Exit: 0
Stages: 1 0 0 0
Output:
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:438: KeyError: 'direct'
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:438: KeyError: 'direct'
    2 failed in 1.11s

### Call 24

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q -p no:randomly -n 4 -k "records_the_offer_too" --tb=line 2>&1 | grep -E "^/|passed|failed" | cut -c1-200 | head -5
Exit: 0
Stages: 1 0 0 0
Output:
    E   AssertionError: {'asked': '2026-12-31T01:34:54Z', 'batch': ['001-aa'], 'changes': {'001-aa': {'asked': '2026-12-31T01:34:54Z', 'lines'...ng only after a resolved conflict or a red gate (a full-dep
         +    where <built-in method get of dict object at 0x10c5b1ac0> = {'asked': '2026-12-31T01:34:54Z', 'batch': ['001-aa'], 'changes': {'001-aa': {'asked': '2026-12-31T01:34:54Z', 'lines'...ng only a
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:438: AssertionError: {'asked': '2026-12-31T01:34:54Z', 'batch': ['001-aa'], 'chan
    E   AssertionError: {'asked': '2026-12-31T01:34:54Z', 'batch': ['001-aa'], 'changes': {'001-aa': {'asked': '2026-12-31T01:34:54Z', 'lines'...ng only after a resolved conflict or a red gate (a full-dep
         +    where <built-in method get of dict object at 0x108733a40> = {'asked': '2026-12-31T01:34:54Z', 'batch': ['001-aa'], 'changes': {'001-aa': {'asked': '2026-12-31T01:34:54Z', 'lines'...ng only a

### Call 25

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q -p no:randomly -n 4 -k "pull_request_stays_first" --tb=line 2>&1 | grep -E "^/|passed|failed" | cut -c1-200 | head -5
Exit: 0
Stages: 0 0 0 0
Output:
    3 passed in 1.38s

### Call 26

Command:
    uv run --group dev pytest tests/test_land_direct_train.py -q -p no:randomly -n 4 -k "pull_request_stays_first" --tb=line 2>&1 | grep -E "^/|passed|failed" | cut -c1-200 | head -5
Exit: 0
Stages: 1 0 0 0
Output:
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:303: AssertionError: Yes proposes 1 change in this order, 001-aa: each committed,
    <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/tests/test_land_direct_train.py:303: AssertionError: Yes proposes 2 changes in this order, 001-aa, 002-bb: each c
    2 failed, 1 passed in 1.31s

### Call 27

Command:
    uv run --group dev pytest tests/test_land_direct_train.py tests/test_land_pr.py -q -n 4 2>&1 | tail -2; git diff --stat
Exit: 0
Output:
    ...................................................                      [100%]
    123 passed in 55.37s
     plugins/factory/scripts/landing.py |  77 +++++++++++++++---
     tests/test_land_direct_train.py    | 155 ++++++++++++++++++++++++++++++++++---
     2 files changed, 210 insertions(+), 22 deletions(-)

### Call 28

Command:
    grep -n "land directly" plugins/factory/skills/land/pr.md plugins/factory/skills/land/SKILL.md docs/REFERENCE.md plugins/factory/README.md docs/*.md README.md | cut -c1-220
Exit: 0
Stages: 0 0
Output:
    plugins/factory/skills/land/pr.md:32:**`yes, land directly`** is offered only where the base branch's `[git] direct` names a role the
    plugins/factory/skills/land/pr.md:34:batch. The dialog then holds `yes`, `yes, with a change`, `yes, land directly` and `show the
    plugins/factory/skills/land/pr.md:35:details`, with `leave one out` typed. Its terms end `details`: `Or, on yes, land directly: …`. On
    plugins/factory/skills/land/SKILL.md:243:On `yes, land directly`, add `--way direct` (`pr.md`). A clear batch, which approves itself, never
    docs/REFERENCE.md:626:question also offers `yes, land directly`, never on a clear batch, nor to autopilot. On it the train
    plugins/factory/README.md:295:  offers `yes, land directly` (686): the train then closes each change, but one the marshal adds,
    docs/REFERENCE.md:626:question also offers `yes, land directly`, never on a clear batch, nor to autopilot. On it the train

### Call 29

Command:
    sed -n 28,42p plugins/factory/skills/land/pr.md; echo ----; sed -n 618,636p docs/REFERENCE.md; echo ----; sed -n 290,300p plugins/factory/README.md
Exit: 0
Output:
    before anything here moves, with no pull request and no `wait` between changes, and `Sdlc-LandedVia:
    way=direct` on each. `train --begin --way direct` refuses `--by auto` or `autopilot`, a base
    landing here, a question that didn't offer it for every change named, and an offer pr-check no
    longer makes; in an agent's session `train --begin --by person` or `--by auto` is refused whatever
    its way (688). It never falls back to proposing: an offer gone, another deploy or cleanup, or a fold stops
    the train for `/sdlc:close NNN`. A push refused, or a race lost for the base, stops it with nothing
    landed and `git pull --ff-only` as the way on; the next run counts the move and gates again. A
    close stopped past its push is finished by the next run, and `train --stop` and `--eject` leave it
    ----
      request, while autopilot's, or a halted round, stops, never putting back a change whose pull
      request is open; and it lands `gate=pr`. The holds a change releases are reported once it is
      finished, never once it is proposed. The plugin
      never merges, approves or reviews a pull request, and on the plain `yes` the base branch is never
      pushed. Where the base branch's `[git] direct` names a role your account holds, the question also
      offers `yes, land directly` (686): the train then closes each change, but one the marshal adds,
      through `sdlc.py close --way direct`, which pushes its `Close` to the remote's base itself, with no
      pull request and no `wait`; a push refused or a race lost stops it with nothing landed, and the
      factory still pushes nothing of its own. When the
      base branch moves under the
      train, every change not landed re-stacks onto it and the tip is gated again, up to `[land] moves`

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, old, new):
        p = Path(path); t = p.read_text()
        assert t.count(old) == 1, (path, old)
        p.write_text(t.replace(old, new))
    rep("plugins/factory/skills/land/pr.md",
    '''batch. The dialog then holds `yes`, `yes, with a change`, `yes, land directly` and `show the
    details`, with `leave one out` typed. Its terms end `details`: `Or, on yes, land directly: …`. On''',
    '''batch. For two or more changes on a base branch that names a `[commands] check`, the dialog then
    holds `yes, land directly`, `yes`, `yes, with a change` and `show the details`; for one change, or
    on a base that names no `[commands] check`, it holds `yes`, `yes, with a change`, `yes, land
    directly` and `show the details`. Either way `leave one out` is typed, and the opening carries the
    script's `Recommended:` sentence, naming the recommended answer and why, which you quote as given:
    it approves nothing. Its terms end `details`: `Or, on yes, land directly: …`. On''')
    rep("docs/REFERENCE.md",
    '''question also offers `yes, land directly`, never on a clear batch, nor to autopilot. On it the train''',
    '''question also offers `yes, land directly`, never on a clear batch, nor to autopilot. Its short form
    says which answer is recommended (779): `yes, land directly`, first, for two or more changes, since
    pull requests land one at a time, and the plain `yes`, first, for one change, or on a base naming
    no `[commands] check`, where a direct landing would check nothing before the changes land; for a
    batch it also says the pull requests' named checks then run only once the changes are on the
    base. The recommendation approves nothing, and is never in the details. On it the train''')
    rep("plugins/factory/README.md",
    '''  offers `yes, land directly` (686): the train then closes each change, but one the marshal adds,''',
    '''  offers `yes, land directly` (686), recommended and first for two or more changes, while the
      plain `yes` is recommended and first for one change, or on a base naming no `[commands] check`
      (779). On `yes, land directly` the train closes each change, but one the marshal adds,''')
    EOF
    sed -n 620,640p docs/REFERENCE.md
Exit: 0
Output:
    required checks passed on a head whose tree matches the pushed commit's tree (match by tree, since
    a rebase merge rewrites the commits). Keep the run for every other push: a direct landing, a
    release and a publish. The plugin writes neither the ruleset nor the workflow.

    **A direct train** (686). Where `[git] direct` names a role your account holds, the landing's
    question also offers `yes, land directly`, never on a clear batch, nor to autopilot. Its short form
    says which answer is recommended (779): `yes, land directly`, first, for two or more changes, since
    pull requests land one at a time, and the plain `yes`, first, for one change, or on a base naming
    no `[commands] check`, where a direct landing would check nothing before the changes land; for a
    batch it also says the pull requests' named checks then run only once the changes are on the
    base. The recommendation approves nothing, and is never in the details. On it the train
    records `way: direct` and closes each change, but one the marshal adds, through `sdlc.py close NNN
    --way direct` with the key close's `--check` printed: each `Close` pushed to the remote's base
    before anything here moves, with no pull request and no `wait` between changes, and `Sdlc-LandedVia:
    way=direct` on each. `train --begin --way direct` refuses `--by auto` or `autopilot`, a base
    landing here, a question that didn't offer it for every change named, and an offer pr-check no
    longer makes; in an agent's session `train --begin --by person` or `--by auto` is refused whatever
    its way (688). It never falls back to proposing: an offer gone, another deploy or cleanup, or a fold stops
    the train for `/sdlc:close NNN`. A push refused, or a race lost for the base, stops it with nothing
    landed and `git pull --ff-only` as the way on; the next run counts the move and gates again. A

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md"); t = p.read_text()
    old = '''no `[commands] check`, where a direct landing would check nothing before the changes land; for a
    batch it also says the pull requests' named checks then run only once the changes are on the
    base. The recommendation approves nothing, and is never in the details. On it the train
    records'''
    new = '''no `[commands] check`, where a direct landing would check nothing before the changes land; for a
    batch whose pull requests have named checks (`[git] pr_checks`), it also says those then run only
    once the changes are on the base. The recommendation approves nothing, and is never in the
    details. On `yes, land directly` the train records'''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new))
    EOF
    git grep -n "yes, with a change\`, \`yes, land directly\`\|the dialog.*land directly\|Recommended:" -- docs README.md plugins/factory/README.md plugins/factory/skills | cut -c1-200
Exit: 0
Stages: 0 0
Output:
    plugins/factory/skills/build/SKILL.md:251:`fable.offered`,** the question offers `yes, on Fable` as well: first, after `Recommended:` and its
    plugins/factory/skills/land/pr.md:38:script's `Recommended:` sentence, naming the recommended answer and why, which you quote as given:

### Call 32

Command:
    git grep -n "after the other yes\|land directly\` third\|land directly.*after" -- . ':!.sdlc/work' | cut -c1-200; git grep -n "land directly" -- docs/FEATURES.md docs/PROCESS.md docs/CONTRIBUTING.md | cut -c1-200
Exit: 0
Stages: 1 0
Output:
    plugins/factory/scripts/landing.py:2137:    `yes, land directly` joins the answers after the other yeses, or before them where

### Call 33

Command:
    grep -cE '1[58] (to 20 )?minutes|18 minutes|15 to 20' plugins/factory/skills/land/pr.md docs/REFERENCE.md plugins/factory/README.md
Exit: 0
Output:
    plugins/factory/skills/land/pr.md:0
    docs/REFERENCE.md:0
    plugins/factory/README.md:0

### Call 34

Command:
    grep -nE '[0-9]+ (to [0-9]+ )?minutes' plugins/factory/skills/land/pr.md docs/REFERENCE.md plugins/factory/README.md | head; uv run --quiet --script plugins/factory/scripts/factory.py accept 779 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    docs/REFERENCE.md:2202:for memory (the machine reports memory pressure), up to 30 minutes` once, on the same 30-minute
    docs/REFERENCE.md:2204:of memory for 30 minutes: nothing was judged, run it again`, exits 1, and leaves the record as it
    plugins/factory/README.md:643:  after 5 minutes (below). A gate run by hand (`sdlc.py gate`) takes a gate's weight from the same
    plugins/factory/README.md:644:  pool, waiting at most 30 minutes; its ticket says why it waits (`slots` or `memory`), and while
    plugins/factory/README.md:747:  is held as any other. A command whose slot doesn't come free in 5 minutes never runs: it
          "left": [],
          "output": ""
        }
      ],
      "passed": false,
      "timed_out": false,
      "base": "c35f45073e02bda68616fdb5207ec6b668f1f811",
      "problems": [],
      "warnings": [
        "checks.md: ## R10: the docs say which landing answer is recommended: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b
      ],
      "verdict": "FAIL",
      "attempt": 1,
      "to": ".sdlc/work/779-landing-recommends-a-way/build/land-accept.md"
    }

### Call 35

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py accept 779 2>&1 | grep -E '"verdict"|warnings' -A2 | head; git status --short
Exit: 0
Output:
      "warnings": [],
      "verdict": "PASS",
      "attempt": 2,
      "to": ".sdlc/work/779-landing-recommends-a-way/build/land-accept.md"
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/pr.md
     M tests/test_land_direct_train.py
    ?? .sdlc/work/

### Call 36

Command:
    uv run --group dev ruff format plugins/factory/scripts/landing.py tests/test_land_direct_train.py && uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land_direct_train.py && git diff --stat
Exit: 0
Output:
        |
    354 |     pull requests' named checks where `pr_checks` names them, else the base's rules. R5: it still
    355 |     opens saying a plain yes proposes, and still carries `DIRECT_SHORT`."""
    356 |     batch = [lp._entry(f"00{i}-{c}") for i, c in zip(range(1, n + 1), "ab")]
        |                                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^
    357 |     pr_gate = {"rest": landing.PR_REST_NONE, "checks": ["linux", "windows"]} if named else None
    358 |     opening, _ = landing.land_short(batch, "main", True, True, False, OFFER, pr_gate,
        |
    help: Add explicit value for parameter `strict=`
        |
    355 |     opens saying a plain yes proposes, and still carries `DIRECT_SHORT`."""
        -     batch = [lp._entry(f"00{i}-{c}") for i, c in zip(range(1, n + 1), "ab")]
    356 +     batch = [lp._entry(f"00{i}-{c}") for i, c in zip(range(1, n + 1), "ab", strict=False)]
    357 |     pr_gate = {"rest": landing.PR_REST_NONE, "checks": ["linux", "windows"]} if named else None
        |
    note: This is an unsafe fix and may change runtime behavior

    Found 1 error.
    1 unsafe fix available with `--fix --unsafe-fixes`.
    [This command modified 2 files you've previously read: plugins/factory/scripts/landing.py, tests/test_land_direct_train.py. Call Read before editing.]

### Call 37

Command:
    grep -n 'zip(range' tests/test_land_direct_train.py
Exit: 0
Output:
    356:    batch = [lp._entry(f"00{i}-{c}") for i, c in zip(range(1, n + 1), "ab")]

### Call 38

Command:
    uv run --group dev ruff format plugins/factory/scripts/landing.py tests/test_land_direct_train.py && uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land_direct_train.py && git diff plugins/factory/scripts/landing.py | head -150
Exit: 0
Stages: 0 0
Output:
    @@ -2521,12 +2577,12 @@ def cmd_land_check(root: Path, idents: list[str], asking: bool = False) -> int:
         clear = bool(batch) and not any(c["signals"] for c in batch)
         trunk = factory._base(root)
         base = trunk or "the base branch"
    -    gated = bool(trunk) and factory._base_check(root, trunk) is not None
    +    local = bool(trunk) and factory._base_check(root, trunk) is not None
         # 708 R13: where the pull requests' named checks are the gate, the question says so.
         checks = gate_checks(root)
         rest = factory._base_command(root, trunk, "pr_rest") if checks and trunk else None
         pr_gate = {"rest": rest or PR_REST_NONE, "checks": checks} if checks else None
    -    gated = gated or bool(pr_gate)
    +    gated = local or bool(pr_gate)
         deploy, cleanup = base_deploy(root), base_cleanup(root)
         # The question in its two texts (499 R1): the short form and the details, from one batch.
         asked = {"question": None, "details": None, "typed": None}
    @@ -2536,9 +2592,19 @@ def cmd_land_check(root: Path, idents: list[str], asking: bool = False) -> int:
             pr = through_pr(root)
             joins = bool(cfg["land"]["auto"])  # the marshal may add a clear change (604 R16)
             long = land_question(
    -            batch, base, cfg["land"]["moves"], gated, deploy, cleanup, pr, joins, offer, pr_gate

### Call 39

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 779 2>&1 | tail -25
Exit: 0
Stages: 0 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/779-landing-recommends-a-way/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 40

Command:
    ls .sdlc/work/779-landing-recommends-a-way/ .sdlc/work/779-landing-recommends-a-way/build 2>/dev/null; git status --short
Exit: 0
Output:
    .sdlc/work/779-landing-recommends-a-way/:
    build
    checks.md
    decisions.md
    intent.md
    plan.md
    runs
    spec.md

    .sdlc/work/779-landing-recommends-a-way/build:
    land-accept.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/pr.md
     M tests/test_land_direct_train.py
    ?? .sdlc/work/

### Call 41

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 779 2>&1 | tail -5; echo "exit $?"
Exit: 0
Output:
    779-landing-recommends-a-way: this code already passed an earlier check (2026-12-31T01:43:40Z), which the round's snapshot takes as its gate; nothing ran
    exit 0

