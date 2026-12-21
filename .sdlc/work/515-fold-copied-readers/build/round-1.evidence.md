# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2259f523-9d21-4cbd-a8bf-e8e20a621c5d
Task: build

### Call 1

Command:
    ls .sdlc/work/515-fold-copied-readers/ && cat .sdlc/work/515-fold-copied-readers/*.md && git log --oneline -3 && git status --short
Exit: 75
Output:
    515-fold-copied-readers: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/515-fold-copied-readers/
Exit: 0
Output:
    intent.md
    plan.md
    runs
    spec.md

### Call 3

Command:
    ls .sdlc/work/515-fold-copied-readers/runs; git log --oneline -2; git status --short; grep -rn "_unseen_paths\|_all_untracked_outside\|_untracked_outside\|untracked_outside" --include=*.py --include=*.md . | grep -v "^./.sdlc/work/515-fold-copied-readers"
Exit: 0
Output:
    .sdlc/work/515-fold-copied-readers/spec.md:152:  `grep -rnE '\b(_unseen_paths|_all_untracked_outside|_untracked_outside)\b|parking\.capped_park|landing\.(shown_items|resolved_files)\(|factory\.py.s `?_terms' AGENTS.md README.md docs plugins
    .sdlc/work/515-fold-copied-readers/runs/spec-questions.md:6:- **The intent's list of differences.** It says `COUNTER` differs from `STATE_FILES`, and that one reader keeps ignored files the other leaves out. Neither is true: both name `.sdl
    .sdlc/work/515-fold-copied-readers/intent.md:27:  `factory._unseen_paths()` in `plugins/factory/scripts/factory.py` lists a checkout's untracked
    .sdlc/work/515-fold-copied-readers/intent.md:30:  _all_untracked_outside()` in `plugins/factory/scripts/landing.py` lists a worktree's untracked
    .sdlc/work/515-fold-copied-readers/intent.md:97:  as `untracked_outside()`, under `[review] sensitive` (R1, R4).
    .sdlc/work/515-fold-copied-readers/runs/spec-draft.md:21:- `factory._unseen_paths()` leaves out every change folder (`.sdlc/work/`).
    .sdlc/work/515-fold-copied-readers/runs/spec-draft.md:22:- `landing._all_untracked_outside()` leaves out only the one change's folder.
    .sdlc/work/515-fold-copied-readers/runs/spec-draft.md:26:- Both readers leave out what the checkout's own ignore rules ignore: `ls-files --exclude-standard` and `git status` read the same rules. The landing's "those the base ignores include
    .sdlc/work/515-fold-copied-readers/runs/spec-draft.md:28:Of the landing's four callers, three are code (`_ship_args()`, `_amend_record()`, `_amend_patch()`). The fourth, `_untracked_outside()`, is called only by `tests/test_land.py`.
    .sdlc/work/515-fold-copied-readers/runs/spec-draft.md:30:R1. **One reader.** `landing.untracked_outside(entries, root, own)` returns every `??` path in `_status_entries()`'s `entries` for checkout `root` that is outside folder `own` and isn
    .sdlc/work/515-fold-copied-readers/runs/spec-draft.md:39:R2. **The build gate counts through it.** The `Untracked:` count on a round attempt is the length of `landing.untracked_outside(landing._status_entries(root) or [], root, root / work_
    .sdlc/work/515-fold-copied-readers/runs/spec-draft.md:41:R3. **The landing's callers keep their results.** `_ship_args()`, `_amend_record()` and `_amend_patch()` each get their list from `untracked_outside(entries, root, folder)`, with only
    .sdlc/work/515-fold-copied-readers/runs/spec-draft.md:45:`test_ship_args_and_the_fix_share_one_untracked_list` is rewritten without `_untracked_outside()`. It asserts that `_ship_args()`'s `--add` paths are the reader's list minus `_base_ig
    .sdlc/work/515-fold-copied-readers/runs/spec-draft.md:47:R4. **The copies are gone, and the reader stays in landing.py.** `factory._unseen_paths()`, `landing._all_untracked_outside()` and `landing._untracked_outside()` are deleted. `untrack
    .sdlc/work/515-fold-copied-readers/runs/spec-draft.md:75:**The untracked-path reader.** `untracked_outside()` goes in `landing.py`, right where `_all_untracked_outside()` is now, with that function's body. It takes the exempt folder as `own
    .sdlc/work/515-fold-copied-readers/runs/spec-draft.md:124:- **Modules loaded by path, bound to `factory.py`'s names.** `landing.py` already reaches `factory.<name>`. `factory.py` reaches `landing.untracked_outside` and `landing._status_entr
    .sdlc/work/515-fold-copied-readers/runs/spec-draft.md:127:- **The scripts run on Windows** (`tests/test_windows.py`). No new subprocess. Paths are compared as POSIX, as `_all_untracked_outside()` already does (`as_posix()` against `git stat
    .sdlc/work/515-fold-copied-readers/runs/spec-draft.md:141:- **The subtraction: deleting `_untracked_outside()` and nothing else.** That is in this change (R4). But on its own it leaves the gate's copy, which is the one that drifts.
    .sdlc/work/515-fold-copied-readers/runs/spec-draft.md:149:  `grep -rnE '\b(_unseen_paths|_all_untracked_outside|_untracked_outside)\b|^def (capped_park|shown_items|resolved_files|_terms)\(' plugins/factory/scripts`
    .sdlc/work/515-fold-copied-readers/runs/spec-draft.md:152:  `grep -rnE '\b(_unseen_paths|_all_untracked_outside|_untracked_outside)\b|parking\.capped_park|landing\.(shown_items|resolved_files)\(|factory\.py.s `?_terms' AGENTS.md README.md d

### Call 4

Command:
    sed -n 1620,1665p plugins/factory/scripts/factory.py; echo ----; sed -n 6715,6760p plugins/factory/scripts/factory.py; echo ----; sed -n 3195,3245p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def _base_ignored(root: Path, paths: list[str]) -> set[str]:
        """Which of `paths` (root-relative, POSIX) the base branch's committed ignore rules ignore
        (405): every `.gitignore` in the base's tree, nested ones included, as git applies them,
        each written as the base holds it into a temporary directory that `git check-ignore
        --no-index` takes as its working tree. Never the worktree's own files, so a change can't
        widen its exemption; a file the branch's older rules list as untracked, yet the base ignores,
        can never land, and is left where it is, neither counted nor staged. Empty with no paths, no
        base, or any git step failing: the checks then refuse as before."""
        base = factory._base(root) if paths else None
        if base is None:
            return set()
        ref = f"refs/heads/{base}"
        listed = factory._git_z(root, "ls-tree", "-r", "-z", "--name-only", ref)
        rules = [p for p in listed or [] if p.rsplit("/", 1)[-1] == ".gitignore"]
        if not rules:
            return set()
        gitdir = factory._git(root, "rev-parse", "--absolute-git-dir")
        if not gitdir:
            return set()
        try:

### Call 5

Command:
    grep -n "def _status_entries" -A25 plugins/factory/scripts/landing.py; echo ----; sed -n 2635,2665p plugins/factory/scripts/landing.py; echo ----; sed -n 2765,2785p plugins/factory/scripts/landing.py; echo -----; sed -n 2870,2890p plugins/factory/scripts/landing.py
Exit: 0
Output:
        rel = folder.relative_to(root).as_posix()
        for k in factory.patch_round.patch_unamended(root, folder):
            item, why = _patch_item(root, folder, k, asks.get(k))
            if why:
                return why
            ask, paths = item["ask"], item["paths"]
            entries = _status_entries(root)
            if entries is None:
                return f"git couldn't read patch round {k}'s diff or the worktree's status"
            there = set(_all_untracked_outside(entries, folder, root))
            if strays := sorted(set(ask["untracked"]) & there):
                return ("untracked outside the change's folder, there before patch round "
                        f"{k} opened: {', '.join(strays)}")  # fmt: skip
            message = factory._git(root, "log", "-1", "--format=%B") or ""
            if f"\n{factory.run_records.LANDED}: " not in "\n" + message:
                return "HEAD isn't the landing's commit, so the patch has nothing to be amended into"
            if f"Patched (patch-{k}): " not in message:
                parts = message.strip("\n").split("\n\n")
                parts.insert(max(len(parts) - 1, 1), item["line"])
                message = "\n\n".join(parts) + "\n"

### Call 6

Command:
    grep -n "landing\._unlanded\|^landing\b\|^landing =\|COUNTER\b" plugins/factory/scripts/factory.py | head -20; grep -n "def test_a_round_attempt_records_its_tree_and_changed_paths" -A60 tests/test_factory_gate.py
Exit: 0
Output:
    323-
    324-def test_a_round_attempt_without_a_tree_still_records_its_verdict(
    325-    tmp_path, capsys, monkeypatch
    326-) -> None:
    327-    """484 R1: when git can't write the tree, the `Worktree:` line is left out and the verdict
    328-    stands."""
    329-    root = _change(tmp_path)
    330-    _gate_config(root, "true")
    331-    _build_report(root, 1)
    332-    monkeypatch.setattr(factory, "worktree_tree", lambda root: None)
    333-    code, out = _gate(root, capsys)
    334-    assert code == 0 and out["verdict"] == "PASS", out
    335-    assert "Worktree:" not in "\n".join(_attempt_lines(root / ".sdlc" / "work" / NAME))
    336-
    337-
    338-def test_every_gate_attempt_records_its_slot_wait(tmp_path, capsys) -> None:
    339-    """175 R3: each attempt carries `Waited:` right after `Seconds:`, the wait `gate_slot()`
    340-    yielded (0.0 for none), read back by `run_records.py`; a landing gate's record too."""
    341-    root = _change(tmp_path)
    342-    _gate_config(root, "echo ok")

### Call 7

Command:
    grep -n "def capped_park\|def shown_items\|def resolved_files\|def _terms\|def conflicts_resolved\|def decision_shown\|def _main_terms\|capped_park\|shown_items\|resolved_files\|_terms(" scripts/run_records.py scripts/sdlc.py plugins/factory/scripts/*.py scripts/board.py scripts/closing.py
Exit: 0
Output:
    scripts/sdlc.py:2063:def conflicts_resolved(path: Path) -> list[str]:
    scripts/sdlc.py:2067:    return run_records.resolved_files(
    plugins/factory/scripts/factory.py:5948:def _terms(root: Path | None) -> list[str]:
    plugins/factory/scripts/factory.py:5972:    and, given `root`, each of its terms (`_terms()`) as `TERM_MARK`, so a record the factory
    plugins/factory/scripts/factory.py:5977:    for term in _terms(root):
    plugins/factory/scripts/factory.py:5996:    `root`, one of its terms (`_terms()`), or, in a reply that has an evidence record
    plugins/factory/scripts/factory.py:6000:    shapes = [shape for shape, _ in run_records.DEFUSE] + _terms(root)
    plugins/factory/scripts/landing.py:271:def resolved_files(folder: Path) -> list[str]:
    plugins/factory/scripts/landing.py:310:    files = resolved_files(folder)
    plugins/factory/scripts/landing.py:600:def shown_items(folder: Path) -> list[str]:
    plugins/factory/scripts/landing.py:724:        "shown": shown_items(folder),
    plugins/factory/scripts/landing.py:2230:    shown = [f"- {s}" for s in shown_items(folder)]
    plugins/factory/scripts/parking.py:20:`SINCE` plus the base branch's `[park] deadline`, whatever the file says (`capped_park()`), so a
    plugins/factory/scripts/parking.py:195:def capped_park(park: dict, cfg: dict) -> dict:
    plugins/factory/scripts/parking.py:206:    to the base branch's (`capped_park()`), whether it is `expired` at `now`, and whether the
    plugins/factory/scripts/parking.py:215:    park = capped_park(park, cfg)
    plugins/factory/scripts/run_state.py:564:    (`factory.parking.capped_park()`) and `expired` once `now` reaches it, when it is a problem
    plugins/factory/scripts/run_state.py:582:    park = factory.parking.capped_park(park, cfg)
    plugins/factory/scripts/run_state.py:589:    (`factory.parking.capped_park()`), or None: none, a gate's, or one `_park_state()` already
    plugins/factory/scripts/run_state.py:598:    return factory.parking.capped_park(park, cfg)

### Call 8

Command:
    sed -n 15,35p scripts/run_records.py; echo ----; sed -n 125,135p scripts/run_records.py; echo ---; sed -n 420,455p scripts/run_records.py; echo ---; sed -n 960,990p scripts/run_records.py; echo ---; sed -n 2150,2170p scripts/run_records.py; echo ---; sed -n 2725,2800p scripts/run_records.py; echo; sed -n 2060,2070p scripts/sdlc.py
Exit: 0
Output:
        except (OSError, UnicodeDecodeError):
            return []
        terms = []
        for line in (line.strip() for line in lines):
            try:
                if line and not line.startswith("#") and re.compile(line):
                    terms.append(line)
            except re.error:
                continue

        return _note_says(text, FRESH_RE)


    def conflicts_resolved(path: Path) -> list[str]:
        """Every file the change's `conflicts.md` says a resolution merged, each once, in order: what
        `sdlc.py resolve` wrote as each one finished, and ship's question names."""
        record = path / CONFLICTS
        return run_records.resolved_files(
            record.read_text(encoding="utf-8") if record.is_file() else ""
        )

### Call 9

Command:
    sed -n 5940,6005p plugins/factory/scripts/factory.py; echo ----; sed -n 265,315p plugins/factory/scripts/landing.py; echo ---; sed -n 590,625p plugins/factory/scripts/landing.py; echo ---; sed -n 190,220p plugins/factory/scripts/parking.py; echo ---; sed -n 555,600p plugins/factory/scripts/run_state.py
Exit: 0
Output:
            return None, None, False
        if park["round"] != built or not waiting:
            return None, None, True
        park = factory.parking.capped_park(park, cfg)
        park["expired"] = now >= factory._stamp_time(park["deadline"])
        return park, park_problem(park) if park["expired"] else None, False


    def _agent_park(root: Path, folder: Path, cfg: dict) -> dict | None:
        """The vouched `agent` park in the folder (468 R8), its deadline cut to the base branch's
        (`factory.parking.capped_park()`), or None: none, a gate's, or one `_park_state()` already
        gives as a problem."""
        path = folder / factory.run_records.PARKED
        try:
            park = factory.run_records.read_park(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError):
            return None
        if park is None or park["step"] != "agent" or not factory.vouched(root, folder, path):
            return None
        return factory.parking.capped_park(park, cfg)

### Call 10

Command:
    grep -n "def _stamp_time\|def _stamp_of" -A6 plugins/factory/scripts/factory.py; grep -n "STAMP_FORMAT\s*=" plugins/factory/scripts/factory.py; grep -rn "KEPT_APART\|LANDING_NAMES" tests/*.py | head; grep -rn "capped_park\|shown_items\|resolved_files\|_terms\b\|_terms(" tests/*.py
Exit: 0
Output:
    tests/test_feature_map.py:86:    assert sorted(_fixed_terms() - set(entries)) == []
    tests/test_modules.py:303:    "_park", "busy_of", "busy_line", "park_fields", "park_text", "capped_park",
    tests/test_modules.py:1786:    "_terms", "placeholders", "timed_rows", "land_sinces", "autonomy_counts", "spend_rows",
    tests/test_modules.py:1787:    "read_gate_attempts", "resolved_files", "pipeline_counts", "specifying",
    tests/test_modules.py:1799:    "capped_park",
    tests/test_modules.py:1812:    "RECONSIDER_KEEP", "look_risk", "question_lines", "shown_items", "approver_line",
    tests/test_modules.py:1855:    "factory_reading", "_gate_attempts", "_hand_placeholders", "_hand_login", "_hand_terms",
    tests/test_modules.py:2039:    ("factory.py", "_terms"): "the factory's takes any checkout's root, or none, and finds the "
    tests/test_modules.py:2049:    ("landing.py", "resolved_files"): "landing's reads a change folder; the module's a "
    tests/test_modules.py:2051:    ("landing.py", "shown_items"): "landing's reads a folder's `decision.md`; the module's "
    tests/test_modules.py:2055:    ("parking.py", "capped_park"): "parking's takes the config, the module's the minutes",
    tests/test_modules.py:2504:    """229: core's `capped_park()` cuts a park's deadline and retry as `parking.py`'s does, given
    tests/test_modules.py:2514:            ours = records.capped_park(given, minutes)
    tests/test_modules.py:2515:            theirs = factory.parking.capped_park(given, {"park": {"deadline": minutes}})
    tests/test_modules.py:2586:    `shown_items()` read every shape as `factory.py`'s do; `approver_line()` is the factory's
    tests/test_modules.py:2593:    assert records.shown_items(lines) == factory.landing.shown_items(tmp_path)
    tests/test_modules.py:2884:    kept_apart = {"open_ledger", "_terms"}
    tests/test_land.py:2601:    """R14: `resolved_files()` reads `conflicts.md` with a copy of `sdlc.py`'s
    tests/test_land.py:2611:        factory.landing.resolved_files(tmp_path)
    tests/test_land.py:2615:    assert factory.landing.resolved_files(tmp_path / "none") == sdlc.conflicts_resolved(

### Call 11

Command:
    sed -n 130,175p tests/test_modules.py; echo ----; sed -n 2030,2135p tests/test_modules.py; echo ---; sed -n 2500,2525p tests/test_modules.py; echo ---; sed -n 2580,2600p tests/test_modules.py
Exit: 0
Output:
    @pytest.mark.parametrize("text", LOOK_DECISIONS)
    def test_look_readers_are_the_factorys(tmp_path, text) -> None:
        """465 R14: core's `reasons()` (with each look's risk and the reconsider kind) and
        `shown_items()` read every shape as `factory.py`'s do; `approver_line()` is the factory's
        `is_reconsider()` for a blocking line; `look_mark()` reads the factory's look answers."""
        records = _load("run_records_looks", RECORDS_PY)
        factory = _load("factory_looks_theirs", FACTORY_PY)
        (tmp_path / "decision.md").write_text(text, encoding="utf-8")
        lines = text.splitlines()
        assert records.reasons(lines) == factory.escalation_reasons(tmp_path)
        assert records.shown_items(lines) == factory.landing.shown_items(tmp_path)
        for source in ("approver round 2", "builder round 2", "code round 1"):
            for said in ("reconsider the approach — Split.", "Log it?"):
                assert records.approver_line(source, "blocking", said) == factory.is_reconsider(
                    source, "blocking", said
                )
        assert records.look_mark("x", records.LOOK_ACCEPTED) == "accepted"
        assert records.look_mark("x", "file as bug: high: a.py: t") == "filed"

### Call 12

Command:
    sed -n 2870,2900p tests/test_modules.py; grep -n "_terms\|_hand_terms" tests/test_hand_gate.py | head; echo ---; sed -n 2595,2620p tests/test_land.py; echo ---; sed -n 2380,2410p tests/test_factory_decisions.py; echo ---; sed -n 5650,5700p tests/test_land.py
Exit: 0
Output:
        assert "--leave=debug.log" in args, args
        real = tmp_path / "real"
        (real / ".sdlc" / "work" / "001-x").mkdir(parents=True)
        link = tmp_path / "link"
        link.symlink_to(real, target_is_directory=True)
        entries = [("??", ".sdlc/work/001-x/notes.md"), ("??", "new.txt"), (" M", "README.md")]
        found = factory.landing._untracked_outside(entries, link / ".sdlc" / "work" / "001-x", real)
        assert found == ["new.txt"], found


    def test_a_conflict_marker_is_matched_only_as_a_whole_line() -> None:
        """108: both resolves refuse a file only for a marker git writes, a whole line. Each script's
        own source and a register quoting the run mid-line (bug 51's wording, and the check the
        scripts held) pass; a real marker of each kind is refused, and the factory's copy of the
        pattern is `sdlc.py`'s."""
        assert factory.CONFLICT_MARKER_RE.pattern == sdlc.CONFLICT_MARKER_RE.pattern
        run = "<" * 7
        quoted = f'## [2026-11-17-51] [bug] A resolve refuses "{run}"\n\nif "{run}" in text:\n'
        sources = [Path(sdlc.__file__), Path(factory.__file__)]
        sources += [Path(sdlc.__file__), Path(factory.__file__)]

### Call 13

Command:
    grep -rn "\._terms\b\|_main_terms\|TERMS_FILE" tests/ | head; grep -n "^CONFLICTS\|^TERMS_FILE" scripts/run_records.py; grep -n "def test_a_reply_quoting_a_local_term_is_filed_as_a_placeholder" -A30 tests/test_factory_gate.py
Exit: 0
Output:
    558-    reply = "Built it for Stale Widgets.\n\n## Evidence\n\n$ grep x\nstale widgets\nexit: 0\n"
    559-    monkeypatch.setenv("FAKE_CLAUDE_REPLY", reply)
    560-    code, out = _run(capsys, factory.cmd_agent, tree, "008", "build", None, None)
    561-    assert code == 0, out
    562-    filed = (tree / out["to"]).read_text(encoding="utf-8")
    563-    assert "Built it for <term>.\n" in filed and "\n<term>\nexit: 0\n" in filed, filed
    564-    assert "widgets" not in filed.lower()
    565-    (folder / "notes.md").write_text("Seen in stale widgets first.\n", encoding="utf-8")
    566-    assert factory.forbidden_lines(folder, tree) == ["notes.md:1"]
    567-    code, out = _run(capsys, factory.cmd_defuse, tree, "008")
    568-    assert code == 0 and out["changed"] == ["notes.md"] and out["left"] == [], out
    569-    assert (folder / "notes.md").read_text(encoding="utf-8") == "Seen in <term> first.\n"
    570-    assert "widgets" not in json.dumps(out)
    571-
    572-
    573-def test_an_approver_s_decision_stops_on_a_folder_the_scan_would_refuse(
    574-    tmp_path, capsys, claude, monkeypatch
    575-) -> None:
    576-    """The approver ends a build: a line the scan refuses anywhere in the folder, written by
    577-    hand or filed before the rule, stops the change then, naming the file and line and the

### Call 14

Command:
    grep -rnE '\b(_unseen_paths|_all_untracked_outside|_untracked_outside)\b|parking\.capped_park|landing\.(shown_items|resolved_files)\(|factory\.py.s `?_terms' AGENTS.md README.md docs plugins scripts; echo ---; grep -rnE "capped_park|shown_items|resolved_files|_terms\(\)" docs README.md AGENTS.md plugins/factory/README.md plugins/factory/scripts/*.py scripts/run_records.py | grep -v "^scripts/run_records.py:\(4[2-5][0-9]\|9[6-9][0-9]\|2[0-9]\{3\}\):" 
Exit: 0
Output:
    plugins/factory/scripts/landing.py:271:def resolved_files(folder: Path) -> list[str]:
    plugins/factory/scripts/landing.py:310:    files = resolved_files(folder)
    plugins/factory/scripts/landing.py:600:def shown_items(folder: Path) -> list[str]:
    plugins/factory/scripts/landing.py:724:        "shown": shown_items(folder),
    plugins/factory/scripts/landing.py:2230:    shown = [f"- {s}" for s in shown_items(folder)]
    plugins/factory/scripts/run_state.py:564:    (`factory.parking.capped_park()`) and `expired` once `now` reaches it, when it is a problem
    plugins/factory/scripts/run_state.py:582:    park = factory.parking.capped_park(park, cfg)
    plugins/factory/scripts/run_state.py:589:    (`factory.parking.capped_park()`), or None: none, a gate's, or one `_park_state()` already
    plugins/factory/scripts/run_state.py:598:    return factory.parking.capped_park(park, cfg)
    plugins/factory/scripts/parking.py:20:`SINCE` plus the base branch's `[park] deadline`, whatever the file says (`capped_park()`), so a
    plugins/factory/scripts/parking.py:195:def capped_park(park: dict, cfg: dict) -> dict:
    plugins/factory/scripts/parking.py:206:    to the base branch's (`capped_park()`), whether it is `expired` at `now`, and whether the
    plugins/factory/scripts/parking.py:215:    park = capped_park(park, cfg)
    plugins/factory/scripts/factory.py:5972:    and, given `root`, each of its terms (`_terms()`) as `TERM_MARK`, so a record the factory
    plugins/factory/scripts/factory.py:5996:    `root`, one of its terms (`_terms()`), or, in a reply that has an evidence record
    scripts/run_records.py:23:both here and in a factory script for different things, or with other parameters (`_terms()`,
    scripts/run_records.py:24:`capped_park()`, `shown_items()` and the rest): `tests/test_modules.py` lists each pair in
    scripts/run_records.py:130:# — <why>`, read from the current `decision.md` alone (`landing.shown_items()`), never a reason,
    scripts/run_records.py:338:# Core's own record of the files `sdlc.py resolve` merged, read by `resolved_files()`.
    scripts/run_records.py:1077:    found["shown"] = shown_items(lines)

### Call 15

Command:
    sed -n 205,218p docs/CONTRIBUTING.md; sed -n 1,40p plugins/factory/scripts/parking.py; grep -n "Untracked\|unseen" plugins/factory/scripts/factory.py | head -30
Exit: 0
Output:
    from when it began, whichever comes first, or until the record is gone, then prints the reading
    `verdicts` gives. A gate that waited past `SLOT_WAIT` for a slot parks on `SLOT_BUSY`, and one
    that waited out the machine's memory on `MEMORY_BUSY`, with or without `[park] exit`. A landing's
    busy gate writes nothing and gives a `problem` naming what is held, which stops the train rather
    than ejecting or parking.

    An agent step parks too (468): `agent`, for a task `TASK_STEP` names, reads memory once before
    its hold, and when `outside_pressure()` reads that as memory held outside the factory (more
    wanted than the machine has even with every factory step's memory freed, and one process outside
    holding more than the whole factory) it starts no session and writes `PARKED: agent` for the
    round `verdicts` named, on `OUTSIDE_BUSY` (`_agent_busy()`), by the same fields, deadline and
    vouching as a gate's park, written atomically, and exits 0 with `parked`. The process's name is
    never in the record, which reaches history with the change: only the machine's reading, `status`
    504:UNTRACKED_RE = re.compile(r"^Untracked: (\d+)\s*$")
    1636:def _unseen_paths(root: Path) -> list[str]:
    6659:    scope, fallback, extra, rest, ran_on, unseen, leaks = "full", None, None, None, None, 0, []
    6737:                unseen = 0 if land else len(_unseen_paths(root))
    6766:    # busy is a failed attempt, or the next attempt's snapshot would take the edit in unseen.
    6792:    if ran_on and unseen:
    6793:        said += f"Untracked: {unseen}\n"

### Call 16

Command:
    grep -n "^def _change\|^def _round_config\|^def _gate\b\|^def _gate(\|^def _build_report\|^NAME\|^def _gate_config" -A14 tests/test_factory_gate.py | head -90; grep -n "^STATE_FILES" plugins/factory/scripts/*.py scripts/sdlc.py
Exit: 0
Output:
    103:def _round_config(root: Path, check: str, fast: str | None, build: str | None = None) -> None:
    104-    """The base branch's `check`, and its `round_check` and `build` when given."""
    105-    extra = "" if fast is None else f"round_check = {json.dumps(fast)}\n"
    106-    extra += "" if build is None else f"build = {json.dumps(build)}\n"
    107-    _gate_config(root, check, extra=extra)
    108-
    109-
    110-def _attempt_lines(folder: Path, name: str = "round-1.gate.md") -> list[str]:
    111-    return (folder / "build" / name).read_text(encoding="utf-8").splitlines()
    112-
    113-
    114-def test_a_round_gate_runs_the_base_branchs_round_check(tmp_path, capsys) -> None:
    115-    """321 R2: with `check` and `round_check` on the base branch, a round gate runs the base
    116-    branch's `round_check`, never the checkout's own value."""
    117-    root = _change(tmp_path)
    plugins/factory/scripts/landing.py:79:STATE_FILES = ("last-id",)
    scripts/sdlc.py:6673:STATE_FILES = (LAST_ID,)

### Call 17

Command:
    sed -n 1,102p tests/test_factory_gate.py | grep -n "import\|^def \|_change\|_gate\b\|_build_report\|NAME" | head -40
Exit: 0
Output:
    13:import re
    14:import subprocess
    15:import sys
    16:import tempfile
    17:import time
    18:from pathlib import Path
    20:import orphans
    21:import pytest
    22:from factory_helpers import (
    27:    NAME,
    30:    _build_report,
    31:    _change,
    37:    _gate,
    55:def test_the_gate_runs_the_base_branchs_check_and_records_each_attempt(
    61:    root = _change(tmp_path)
    64:    folder = root / ".sdlc" / "work" / NAME
    65:    _build_report(root, 1)
    70:    code, out = _gate(root, capsys)
    88:    code, out = _gate(root, capsys)
    92:    assert [a["verdict"] for a in factory.run_state.read_gate(folder, 1)["attempts"]] == [

### Call 18

Command:
    sed -n 1,60p tests/test_land.py | grep -n "import\|^from\|^def \|^ROOT\|factory =" ; grep -n "^def _git\b\|^def _git(" tests/test_land.py tests/factory_helpers.py
Exit: 0
Output:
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
    30:ROOT = Path(__file__).resolve().parents[1]
    33:def _load(name: str, path: Path):
    34:    spec = importlib.util.spec_from_file_location(name, path)
    35:    mod = importlib.util.module_from_spec(spec)
    40:factory = _load("factory_landing", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    48:def _in_process(request, monkeypatch) -> None:
    57:def _git(root: Path, *args: str) -> str:
    tests/test_land.py:57:def _git(root: Path, *args: str) -> str:
    tests/factory_helpers.py:61:def _git(root: Path, *args: str) -> str:

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    lines = p.read_text(encoding="utf-8").split("\n")
    start = lines.index("def _old_shared_list(tmp_path) -> None:")
    end = lines.index("def test_a_conflict_marker_is_matched_only_as_a_whole_line() -> None:")
    assert lines[end-1] == "" and lines[end-2] == ""
    del lines[start:end]
    p.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    EOF
    sed -n 5705,5720p tests/test_land.py
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 8, in <module>
    TypeError: write_text() got an unexpected keyword argument 'newline'
        every = factory.landing.untracked_outside(factory.landing._status_entries(tree), tree, folder)
        ignored = factory.landing._base_ignored(tree, every)
        assert sorted(every) == ["debug.log", "new.txt"] and ignored == {"debug.log"}, every
        args, why, _ = factory.landing._ship_args(tree, folder)
        assert why is None, why
        adds = [a for a in args if a.startswith("--add=")]
        assert adds == [f"--add={p}" for p in every if p not in ignored], args
        assert [a for a in args if a.startswith("--leave=")] == [f"--leave={p}" for p in ignored], args


    def _old_shared_list(tmp_path) -> None:
        tree = tmp_path / "tree"
        tree.mkdir()
        (tree / ".gitignore").write_text("*.log\n", encoding="utf-8")
        _git(tree, "init", "-q", "-b", "main")
        _git(tree, "add", "-A")

### Call 20

Command:
    uv run --quiet python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    lines = p.read_text(encoding="utf-8").split("\n")
    start = lines.index("def _old_shared_list(tmp_path) -> None:")
    end = lines.index("def test_a_conflict_marker_is_matched_only_as_a_whole_line() -> None:")
    assert lines[end-1] == "" and lines[end-2] == ""
    del lines[start:end]
    p.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    EOF
    grep -n "_old_shared_list\|_untracked_outside" tests/test_land.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 21

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py::test_one_reader_lists_the_untracked_paths_outside_a_change tests/test_land.py::test_ship_args_and_the_fix_share_one_untracked_list 2>&1 | tail -8
Exit: 0
Output:
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'factory_landing' has no attribute 'untracked_outside'

    tests/test_land.py:5705: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_one_reader_lists_the_untracked_paths_outside_a_change
    FAILED tests/test_land.py::test_ship_args_and_the_fix_share_one_untracked_list
    2 failed in 1.63s

### Call 22

Command:
    grep -n "_all_untracked_outside(entries, folder, root)" plugins/factory/scripts/landing.py
Exit: 0
Output:
    2649:    every = _all_untracked_outside(entries, folder, root)
    2776:    ignored = _base_ignored(root, _all_untracked_outside(entries, folder, root))
    2880:        there = set(_all_untracked_outside(entries, folder, root))

### Call 23

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py::test_one_reader_lists_the_untracked_paths_outside_a_change tests/test_land.py::test_ship_args_and_the_fix_share_one_untracked_list 2>&1 | tail -8
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.39s

### Call 24

Command:
    grep -n "^    _git,\|    _git$\|_git," tests/test_factory_gate.py | head -3; uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py::test_the_gate_counts_untracked_paths_as_the_landing_reads_them 2>&1 | tail -6
Exit: 0
Output:
    39:    _git,
    .                                                                        [100%]
    1 passed in 0.91s

### Call 25

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py::test_the_gate_counts_untracked_paths_as_the_landing_reads_them tests/test_factory_gate.py::test_a_round_attempt_records_its_tree_and_changed_paths 2>&1 | tail -6
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 1.00s

### Call 26

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_gate.py::test_the_gate_counts_untracked_paths_as_the_landing_reads_them 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: {'verdict': 'PASS', 'build': 'ca35f8849ec564d7', 'exit': '0', 'command': 'true', ...}
    E       assert 2 == 1
    1 failed in 0.46s

### Call 27

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py::test_one_reader_lists_the_untracked_paths_outside_a_change 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: ['.sdlc/last-id', '.sdlc/work/002-other/notes.md', 'debug.log', 'new.txt']
    E       assert ['.sdlc/last-...g', 'new.txt'] == ['.sdlc/work/...g', 'new.txt']
    E
    E         At index 0 diff: '.sdlc/last-id' != '.sdlc/work/002-other/notes.md'

### Call 28

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py::test_ship_args_and_the_fix_share_one_untracked_list tests/test_land.py::test_land_without_a_snapshot_refuses_an_untracked_path 2>&1 | grep -E "^E |passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: untracked outside the change's folder, not in the build's snapshot: .sdlc/work/008-reopen-drafts/build/round-1.files, .sdlc/work/008-reopen-drafts/build/round-1.md
    E       assert "untracked outside the change's folder, not in the build's snapshot: .sdlc/work/008-reopen-drafts/build/round-1.files, .sdlc/work/008-reopen-drafts/build/round-1.md" is None
    1 failed, 1 passed in 0.82s

### Call 29

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py::test_one_reader_lists_the_untracked_paths_outside_a_change tests/test_land.py::test_ship_args_and_the_fix_share_one_untracked_list tests/test_land.py::test_land_commits_the_builds_new_file_and_refuses_a_stray tests/test_land.py::test_land_without_a_snapshot_refuses_an_untracked_path tests/test_land.py::test_a_landing_leaves_out_what_the_base_ignores tests/test_train.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit tests/test_train.py::test_a_relanded_close_never_commits_a_staged_stray tests/test_factory_gate.py::test_the_gate_counts_untracked_paths_as_the_landing_reads_them tests/test_factory_gate.py::test_a_round_attempt_records_its_tree_and_changed_paths "tests/test_modules.py::test_the_landing_lives_in_landing"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 7.19s

### Call 30

Command:
    echo "cpus=$SDLC_CPUS"; grep -n "timedelta\|^from datetime\|^import" plugins/factory/scripts/parking.py | head
Exit: 0
Output:
    cpus=1
    73:import re
    74:import sys
    75:import time
    76:from datetime import datetime, timedelta
    147:        return now + timedelta(minutes=int(text))
    161:    cap = since + timedelta(minutes=park["deadline"])
    170:    retry = until or now + timedelta(minutes=park["retry"])
    171:    retry = min(max(retry, now + timedelta(minutes=1)), deadline)
    198:    cap = factory._stamp_time(park["since"]) + timedelta(minutes=cfg["park"]["deadline"])
    360:    bound = factory._clock() + timedelta(minutes=cfg["park"]["deadline"])

### Call 31

Command:
    sed -n 195,205p plugins/factory/scripts/parking.py; sed -n 15,25p plugins/factory/scripts/parking.py
Exit: 0
Output:
        """The change's park as it stands, for `start` and `park`: its fields with the deadline cut
        to the base branch's (`run_records.capped_park()`), whether it is `expired` at `now`, and whether the
        records ledger `vouched` for it; None without a record or for one that won't read."""
        path = folder / factory.run_records.PARKED
        try:
            park = factory.run_records.read_park(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError):
            return None
        if park is None:
    what is held, by whom, since when, the retry, the deadline and the attempts, then a `- NOTE:` line
    each (`park_text()`, `read_park()`). The retry is the host's `UNTIL`, else `[park] retry` minutes
    on, never under a minute from now nor past the deadline. The deadline is `[park] deadline` minutes
    after the first busy answer of that step and round; a re-park of the same step and round keeps it
    and its start, cut to the base branch's (`park_fields()`), and every reading cuts it again to
    `SINCE` plus the base branch's `[park] deadline`, whatever the file says (`run_records`'s
    `capped_park()`, the one cut `status` and the board read by too), so a
    change can't give its own park a longer one. A record the ledger never vouched for is no park.

    A gate's park ends at the next attempt that isn't busy, which `gate` removes it on, leaving an
    agent's (`drop_gate_park()`); a park ends by `verdicts --record` once it is stale, and by `park

### Call 32

Command:
    grep -n "timedelta" plugins/factory/scripts/parking.py | head -3
Exit: 0
Output:
    77:from datetime import datetime, timedelta
    148:        return now + timedelta(minutes=int(text))
    162:    cap = since + timedelta(minutes=park["deadline"])

### Call 33

Command:
    uv run --quiet python - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/run_state.py")
    t = p.read_text(encoding="utf-8")
    n = t.count("factory.parking.capped_park(park, cfg)")
    assert n == 2, n
    t = t.replace("factory.parking.capped_park(park, cfg)",
                  'factory.run_records.capped_park(park, cfg["park"]["deadline"])')
    m = t.count("(`factory.parking.capped_park()`)")
    assert m == 2, m
    t = t.replace("(`factory.parking.capped_park()`)", "(`run_records.capped_park()`)")
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    sed -n 558,600p plugins/factory/scripts/run_state.py
Exit: 0
Output:
            return None, None, False
        if park["round"] != built or not waiting:
            return None, None, True
        park = factory.run_records.capped_park(park, cfg["park"]["deadline"])
        park["expired"] = now >= factory._stamp_time(park["deadline"])
        return park, park_problem(park) if park["expired"] else None, False


    def _agent_park(root: Path, folder: Path, cfg: dict) -> dict | None:
        """The vouched `agent` park in the folder (468 R8), its deadline cut to the base branch's
        (`run_records.capped_park()`), or None: none, a gate's, or one `_park_state()` already
        gives as a problem."""
        path = folder / factory.run_records.PARKED
        try:
            park = factory.run_records.read_park(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError):
            return None
        if park is None or park["step"] != "agent" or not factory.vouched(root, folder, path):
            return None
        return factory.run_records.capped_park(park, cfg["park"]["deadline"])

### Call 34

Command:
    sed -n 295,312p tests/test_modules.py; sed -n 1790,1802p tests/test_modules.py; grep -n "PARK_RECORDS" tests/test_modules.py | head
Exit: 0
Output:
        "_agent_busy", "drop_agent_park",
        # 475: a gate's park, removed at an attempt that isn't busy, never an agent's.
        "drop_gate_park",
        "cmd_ready", "ready",
        "read_gate_attempts", "resolved_files", "pipeline_counts", "specifying",
        # 344: rework spend shared by what sent the build back.
        "rework_causes", "REWORK_CAUSES", "ROUND_PURPOSE", "REWORK_MISSING",
        # 180: the overrides retro reads, and core's reader of a fix asked at landing.
        "ejections", "land_asks", "LAND_ASK_RE",
        # 222: a change parked on a host resource.
        "PARKED", "PARKED_RE", "RESOURCE_RE", "HOLDER_RE", "RETRY_RE", "DEADLINE_RE", "ATTEMPTS_RE",
        "NOTE_RE", "read_park", "park", "CONTROL_RE",
        # 435: what the supervisor owes a change, and whether anything runs on it.
        "OWED", "OWED_RE", "OWED_BY_RE", "OWED_AT_RE", "BUSY_NAME", "BUSY_GLOB", "STALL_MINUTES",
        "read_owed", "owed",
        # 229: the park's deadline cut as `verdicts` cuts it.
        "capped_park",
    2469:PARK_RECORDS = [
    2490:    park = records.read_park(PARK_RECORDS[-1])
    2511:    for text in PARK_RECORDS:

### Call 35

Command:
    grep -n "PARKING_NAMES" tests/test_modules.py; sed -n 2485,2500p tests/test_modules.py
Exit: 0
Output:
    305:PARKING_NAMES = {
    385:    "parking": PARKING_NAMES,
    504:        pytest.param(FACTORY_PY, PARKING_PY, PARKING_NAMES, id="parking"),
    900:    test_the_named_code_lives_in_its_module(FACTORY_PY, PARKING_PY, PARKING_NAMES)
    def test_a_park_s_control_characters_reach_no_reader() -> None:
        """299: what a hand-edited `runs/parked.md` holds reaches `status` and the board on a
        terminal, so the reader keeps no C0 or C1 control character in its resource or holder, nor
        in its notes (318, 2026-12-07-34)."""
        records = _load("run_records_park_control", RECORDS_PY)
        park = records.read_park(PARK_RECORDS[-1])
        assert (park["resource"], park["holder"]) == ("db[2J", "31mh")
        assert park["notes"] == ["busy[2J until noon"]


    def test_park_records_read_back_what_the_factory_writes() -> None:
        """222 R16: what `park_text()` writes, core's reader reads back field for field."""
        records = _load("run_records_park_back", RECORDS_PY)
        factory = _load("factory_park_back", FACTORY_PY)
        fields = {"step": "gate", "round": 3, "resource": "db", "holder": "h",
                  "since": "2026-11-21T15:00:00Z", "retry": "2026-11-21T15:05:00Z",

### Call 36

Command:
    grep -n "def test.*cap\|deadline.*cut\|capped" tests/test_factory_park.py | head
Exit: 0
Output:
    79:def test_a_busy_code_without_park_exit_is_a_red_gate(tmp_path, capsys) -> None:
    88:def test_a_busy_code_in_the_checkouts_own_factory_toml_is_not_read(tmp_path, capsys) -> None:
    162:def test_a_busy_gate_parks_and_records_no_attempt(tmp_path, capsys, monkeypatch) -> None:
    180:def test_a_busy_answer_that_changed_the_tree_is_a_failed_attempt(tmp_path, capsys, monkeypatch):
    194:def test_a_repark_keeps_its_deadline(tmp_path, capsys, monkeypatch) -> None:
    196:    the deadline is cut to it; an UNTIL in the past is never less than a minute away."""
    215:def test_an_until_that_wont_parse_is_noted(tmp_path, capsys, monkeypatch) -> None:
    231:def test_a_run_that_isnt_busy_ends_the_park(tmp_path, capsys, monkeypatch) -> None:
    247:def test_verdicts_parks_then_retries_then_stops(tmp_path, capsys, monkeypatch) -> None:
    263:def test_verdicts_reads_only_files_and_its_clock(tmp_path, capsys, monkeypatch) -> None:

### Call 37

Command:
    uv run --group dev pytest -q tests/test_factory_park.py "tests/test_modules.py::test_the_named_code_lives_in_its_module" 2>&1 | tail -3
Exit: 0
Output:
    .........................................................                [100%]
    57 passed in 18.85s

### Call 38

Command:
    grep -n "def test_a_forged_park_never_waits" -A22 tests/test_factory_park.py
Exit: 0
Output:
    277-    root = _busy_change(tmp_path)
    278-    _at(monkeypatch, T0)
    279-    _gate(root, capsys)
    280-    path = _parked(root)
    281-    text = path.read_text(encoding="utf-8")
    282-    far = _stamp(T0 + timedelta(days=30))
    283-    path.write_text(re.sub(r"DEADLINE: .*", f"DEADLINE: {far}", text), encoding="utf-8")
    284-    out = _verdicts(root, capsys, T0 + timedelta(minutes=1))
    285-    assert (out["next"], out["way"]) == ("stop", "rerun"), out
    286-    path.write_text("PARKED: gate\nnonsense\n", encoding="utf-8")
    287-    assert _verdicts(root, capsys, T0 + timedelta(minutes=1))["way"] == "rerun"
    288-    # A vouched record whose deadline runs past the cap is read at the cap.
    289-    path.unlink()
    290-    _on_main(root, PARK + "deadline = 10\n")
    291-    _at(monkeypatch, T0)
    292-    _gate(root, capsys)
    293-    _on_main(root, PARK + "deadline = 3\n")
    294-    out = _verdicts(root, capsys, T0 + timedelta(minutes=4))
    295-    assert (out["next"], out["way"]) == ("stop", "parked"), out
    296-

### Call 39

Command:
    uv run --group dev pytest -q tests/test_factory_park.py::test_a_forged_park_never_waits 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       KeyError: 'way'
    1 failed in 0.86s

### Call 40

Command:
    uv run --group dev pytest -q tests/test_factory_park.py::test_a_forged_park_never_waits 2>&1 | tail -1; git diff --stat
Exit: 0
Output:
    1 passed in 0.63s
     plugins/factory/scripts/factory.py   | 15 +++------
     plugins/factory/scripts/landing.py   | 34 +++++++++-----------
     plugins/factory/scripts/parking.py   | 21 ++++--------
     plugins/factory/scripts/run_state.py |  8 ++---
     tests/test_factory_gate.py           | 19 +++++++++++
     tests/test_land.py                   | 62 +++++++++++++++++++++++++-----------
     tests/test_modules.py                | 22 +++----------
     7 files changed, 97 insertions(+), 84 deletions(-)

### Call 41

Command:
    uv run --quiet python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_decisions.py")
    t = p.read_text(encoding="utf-8")
    assert t.count("factory.landing.shown_items(folder)") == 2
    t = t.replace("factory.landing.shown_items(folder)", "factory.landing.decision_shown(folder)")
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q "tests/test_factory_decisions.py::test_shown_lines_read_in_every_shape" 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    E       AttributeError: module 'factory_landing' has no attribute 'decision_shown'
    E       AttributeError: module 'factory_landing' has no attribute 'decision_shown'
    2 failed in 0.51s

### Call 42

Command:
    uv run --quiet python - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    t = p.read_text(encoding="utf-8")
    assert t.count("shown_items(folder)") == 2, t.count("shown_items(folder)")
    t = t.replace("shown_items(folder)", "decision_shown(folder)")
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    grep -n "shown_items\|decision_shown" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:600:def decision_shown(folder: Path) -> list[str]:
    plugins/factory/scripts/landing.py:602:    decision's: its `- SHOWN:` notes as `run_records.shown_items()` reads them (515 R6), the file
    plugins/factory/scripts/landing.py:607:    return factory.run_records.shown_items(path.read_text(encoding="utf-8").splitlines())
    plugins/factory/scripts/landing.py:706:        "shown": decision_shown(folder),
    plugins/factory/scripts/landing.py:2212:    shown = [f"- {s}" for s in decision_shown(folder)]

### Call 43

Command:
    sed -n 128,133p scripts/run_records.py; uv run --group dev pytest -q tests/test_factory_decisions.py::test_shown_lines_read_in_every_shape tests/test_land.py::test_shown_notes_are_asked_shown_and_committed tests/test_modules.py::test_look_readers_are_the_factorys 2>&1 | tail -2
Exit: 0
Output:
    RISK_WORDS = ("critical", "high", "medium", "low")
    # What the approver shows the person at the landing, on either decision (465 R1): `- SHOWN: <what>
    # — <why>`, read from the current `decision.md` alone (`landing.decision_shown()`), never a reason,
    # never a ledger line; the landing's yes records it as seen.
    SHOWN_RE = re.compile(r"^\s*- SHOWN:\s*(.+?)\s*$")
    # A look's answers, as `/sdlc-factory:decide` writes them (465 R6): accepted as built, filed in the
    .......                                                                  [100%]
    7 passed in 1.48s

### Call 44

Command:
    uv run --group dev pytest -q tests/test_factory_decisions.py::test_shown_lines_read_in_every_shape 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert [] == ['the copy on...nge may take']
    E
    E         Right contains 4 more items, first extra item: 'the copy on the drafts page — it reads flat'

### Call 45

Command:
    uv run --quiet python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    t = p.read_text(encoding="utf-8")
    assert t.count("factory.landing.resolved_files(") == 2
    t = t.replace("factory.landing.resolved_files(", "factory.landing.conflicts_resolved(")
    old = '''    """R14: `resolved_files()` reads `conflicts.md` with a copy of `sdlc.py`'s
        `conflicts_resolved()`: each `- ` line's path, once, in order."""'''
    assert old in t
    t = t.replace(old, '''    """R14, 515 R7: the landing's `conflicts_resolved()` reads `conflicts.md` as `sdlc.py`'s
        `conflicts_resolved()` does, through `run_records.resolved_files()`: each `- ` line's path,
        once, in order."""''')
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_land.py::test_the_landings_resolutions_are_the_ones_sdlc_reads 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AttributeError: module 'factory_landing' has no attribute 'conflicts_resolved'
    1 failed in 0.81s

### Call 46

Command:
    uv run --group dev pytest -q tests/test_land.py::test_the_landings_resolutions_are_the_ones_sdlc_reads 2>&1 | tail -1; grep -rn "resolved_files\|resolution_signals" tests/*.py | grep -v "^tests/test_modules.py:17" | head
Exit: 0
Output:
    1 passed in 0.14s
    tests/test_autopilot.py:272:    monkeypatch.setattr(L, "resolution_signals", lambda root, folder, cfg: ["one", "two"])
    tests/test_land.py:2602:    `conflicts_resolved()` does, through `run_records.resolved_files()`: each `- ` line's path,
    tests/test_land.py:6490:    monkeypatch.setattr(L, "resolution_signals", lambda root, folder, cfg: [])
    tests/test_modules.py:2052:    ("landing.py", "resolved_files"): "landing's reads a change folder; the module's a "
    tests/test_train.py:1781:    assert factory.landing.LANDING_RESOLVED in factory.landing.resolution_signals(

### Call 47

Command:
    uv run --group dev pytest -q tests/test_land.py::test_the_landings_resolutions_are_the_ones_sdlc_reads 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert [] == ['README.md',..., 'docs/x.md']
    E
    E         Right contains 3 more items, first extra item: 'README.md'

### Call 48

Command:
    uv run --quiet python - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text(encoding="utf-8")
    for old, new, n in [
        ("    for term in _terms(root):\n", "    for term in _main_terms(root):\n", 1),
        ("run_records.DEFUSE] + _terms(root)", "run_records.DEFUSE] + _main_terms(root)", 1),
        ("each of its terms (`_terms()`) as", "each of its terms (`_main_terms()`) as", 1),
        ("one of its terms (`_terms()`), or", "one of its terms (`_main_terms()`), or", 1),
    ]:
        assert t.count(old) == n, old
        t = t.replace(old, new)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    grep -n "_terms" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:5939:def _main_terms(root: Path | None) -> list[str]:
    plugins/factory/scripts/factory.py:5940:    """The regexes in the main checkout's `TERMS_FILE` (`run_records._terms()`, 515 R8), that
    plugins/factory/scripts/factory.py:5946:    return run_records._terms(checkouts[0] if checkouts else root)
    plugins/factory/scripts/factory.py:5951:    and, given `root`, each of its terms (`_main_terms()`) as `TERM_MARK`, so a record the factory
    plugins/factory/scripts/factory.py:5956:    for term in _main_terms(root):
    plugins/factory/scripts/factory.py:5975:    `root`, one of its terms (`_main_terms()`), or, in a reply that has an evidence record
    plugins/factory/scripts/factory.py:5979:    shapes = [shape for shape, _ in run_records.DEFUSE] + _main_terms(root)

### Call 49

Command:
    sed -n 2789,2810p scripts/run_records.py; grep -n "line-length" pyproject.toml
Exit: 0
Output:
        to it by `tests/test_hand_gate.py`."""
        path = home / TERMS_FILE
        try:
            lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        except (OSError, UnicodeDecodeError):
            return []
        terms = []
        for line in (line.strip() for line in lines):
            try:
                if line and not line.startswith("#") and re.compile(line):
                    terms.append(line)
            except re.error:
                continue
        return terms


    # The shapes `tests/test_nothing_local.py` refuses anywhere in the repo (its `PATTERNS`, pinned
    # to them by a test), each with the form a filed record writes instead: a change cited by a bare
    # number as that number in `<` and `>`, and another machine's home as its placeholder. A record
    28:line-length = 100

### Call 50

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_a_reply_quoting_a_local_term_is_filed_as_a_placeholder 2>&1 | tail -1
Exit: 0
Output:
    1 passed in 0.81s

### Call 51

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_a_reply_quoting_a_local_term_is_filed_as_a_placeholder 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: Built it for Stale Widgets.
    E
    E         ## Evidence

### Call 52

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_no_record_reader_is_defined_twice 2>&1 | tail -1
Exit: 0
Output:
    1 passed in 0.52s

### Call 53

Command:
    tail -5 plugins/factory/scripts/parking.py; echo ----; tail -5 plugins/factory/scripts/factory.py
Exit: 0
Output:
            free = [r for r in left if not _waits(r, names)]
            pick = free[0] if free else left[0]  # a cycle: by id, and the overlaps say why
            order.append(pick)
            left.remove(pick)
        return order
    ----
                    _record_owed(root, ident, " ".join(w for w in by if w))


    if __name__ == "__main__":
        sys.exit(main())

### Call 54

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_no_record_reader_is_defined_twice tests/test_modules.py::test_the_landing_lives_in_landing 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: defined in run_records.py and again in a factory script: [('parking.py', 'capped_park')]
    E       assert not [('parking.py', 'capped_park')]
    E       AssertionError: factory.py still defines ['untracked_outside']
    E       assert not {'untracked_outside'}
    2 failed in 0.43s

### Call 55

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_no_record_reader_is_defined_twice tests/test_modules.py::test_the_landing_lives_in_landing 2>&1 | tail -1; git diff --stat -- plugins/factory/scripts/parking.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    2 passed in 0.50s
     plugins/factory/scripts/factory.py | 45 ++++++++++++--------------------------
     plugins/factory/scripts/parking.py | 21 ++++++------------
     2 files changed, 21 insertions(+), 45 deletions(-)

### Call 56

Command:
    git grep -nE "_unseen_paths|untracked_outside|capped_park|shown_items|resolved_files|\b_terms\b|KEPT_APART" -- AGENTS.md README.md docs plugins scripts tests ':!tests/test_modules.py' ; echo ---; git grep -nE "Untracked:" -- docs plugins/factory/README.md README.md AGENTS.md | head
Exit: 0
Output:
    scripts/run_records.py:339:# Core's own record of the files `sdlc.py resolve` merged, read by `resolved_files()`.
    scripts/run_records.py:428:def capped_park(park: dict, minutes: int) -> dict:
    scripts/run_records.py:445:    branch's `[park] deadline`, `minutes` (`capped_park()`), as `verdicts` reads it, for `status`
    scripts/run_records.py:453:    return capped_park(found, minutes) if found else None
    scripts/run_records.py:966:def shown_items(lines: list[str]) -> list[str]:
    scripts/run_records.py:1082:    found["shown"] = shown_items(lines)
    scripts/run_records.py:2159:def resolved_files(text: str) -> list[str]:
    scripts/run_records.py:2222:        "conflicts": len(resolved_files(show(CONFLICTS) or "")),
    scripts/sdlc.py:2067:    return run_records.resolved_files(
    tests/test_factory_decisions.py:2401:        sdlc.run_records.shown_items(
    tests/test_factory_gate.py:326:    (`landing.untracked_outside()`) given every change folder: an untracked file outside them is
    tests/test_land.py:2602:    `conflicts_resolved()` does, through `run_records.resolved_files()`: each `- ` line's path,
    tests/test_land.py:5671:    """515 R1: `untracked_outside()` lists every untracked path outside the folder it is given and
    tests/test_land.py:5682:    own = factory.landing.untracked_outside(entries, tree, folder)
    tests/test_land.py:5684:    every = factory.landing.untracked_outside(entries, tree, tree / ".sdlc" / "work")
    tests/test_land.py:5691:    found = factory.landing.untracked_outside(entries, real, link / ".sdlc" / "work" / "001-x")
    tests/test_land.py:5697:    `untracked_outside()` lists but those the base branch ignores (`_base_ignored()`), and leaves
    tests/test_land.py:5706:    every = factory.landing.untracked_outside(factory.landing._status_entries(tree), tree, folder)
    ---
    plugins/factory/README.md:344:  `Untracked:`, which a check reading `git ls-files` couldn't see): its gate is reused, a PASS with `Exit: reused` and a `Reused:` line

### Call 57

Command:
    git show HEAD:scripts/run_records.py | grep -nE 'factory\.py.s `?_terms'; echo "spec form: $?"; git show HEAD:scripts/run_records.py | grep -nE 'factory\.py`?.s `?_terms\('; echo "tightened: $?"
Exit: 0
Output:
    spec form: 1
    2787:    skipped, and a line that isn't a regex left out. A copy of `factory.py`'s `_terms()`, pinned
    tightened: 0

### Call 58

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -20
Exit: 0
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

### Call 59

Command:
    uv run --quiet --script scripts/sdlc.py accept 515
Exit: 0
Output:
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        },
        {
          "name": "No doc names a removed reader",
          "command": "test -d docs && ! grep -rnE '\\b(_unseen_paths|_all_untracked_outside|_untracked_outside)\\b|parking\\.capped_park|landing\\.(shown_items|resolved_files)\\(|factory\\.py`?.s `?_terms\\(' AGENTS.md README.md docs plugins sc
          "exit": 0,
          "passed": true,
          "seconds": 0.4,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "base": "aab61523a9867ee139726d9a36cf616879f76683",
      "problems": [],
      "warnings": []
    }

### Call 60

Command:
    uv run --group dev ruff check plugins/factory/scripts scripts/run_records.py tests/test_land.py tests/test_factory_gate.py tests/test_modules.py tests/test_factory_decisions.py && uv run --group dev ruff format --check plugins/factory/scripts scripts/run_records.py tests/test_land.py tests/test_factory_gate.py tests/test_modules.py tests/test_factory_decisions.py
Exit: 0
Output:
    All checks passed!
    15 files already formatted

### Call 61

Command:
    uv run --group dev pytest -q tests/test_modules.py tests/test_factory_park.py tests/test_factory_decisions.py tests/test_factory_gate.py
Exit: 1
Output:
    siblings = [PosixPath('<path-to-clone>/.claude/worktrees/515-fold-copied-readers/plugins/factory/scripts/...aeldon/projects-personal/sdlc/.claude/worktrees/515-fold-copied-readers/plugins/factory/scripts/machine_pool

        @pytest.mark.parametrize("script, module, modvar, binding, names, siblings", PAIRS)
        def test_the_line_between_script_and_module_holds(
            script: Path, module: Path, modvar: str, binding: str, names: set[str], siblings: list[Path]
        ) -> None:
            """R3: a function moves when it is a named entry or only moved code calls it. One the script
            reaches in the module that isn't named should have stayed; one in the script that only the
            module calls should have moved."""
            script_tree, module_tree = _tree(script), _tree(module)
            module_functions = set(_functions(module_tree))
            stayed = sorted((_reached(script_tree, modvar) & module_functions) - names)
    >       assert not stayed, f"{script.name} calls these in {module.name}; they should stay: {stayed}"
    E       AssertionError: factory.py calls these in landing.py; they should stay: ['_status_entries']
    E       assert not ['_status_entries']

    tests/test_modules.py:1125: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]
    1 failed, 543 passed in 103.70s (0:01:43)

### Call 62

Command:
    uv run --group dev pytest -q "tests/test_modules.py::test_the_line_between_script_and_module_holds" tests/test_modules.py::test_the_landing_lives_in_landing "tests/test_modules.py::test_the_named_code_lives_in_its_module"
Exit: 0
Output:
    ...........................                                              [100%]
    27 passed in 8.07s

### Call 63

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 515
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/515-fold-copied-readers/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 64

Command:
    ! git grep -nE "nine (pairs|names)|KEPT_APART.{0,40}(nine|9)" -- AGENTS.md README.md docs plugins/factory/README.md scripts plugins/factory/scripts
Exit: 0
Output:
    (Bash completed with no output)

### Call 65

Command:
    uv run --group dev pytest -q tests/test_land.py::test_one_reader_lists_the_untracked_paths_outside_a_change tests/test_land.py::test_ship_args_and_the_fix_share_one_untracked_list tests/test_land.py::test_land_commits_the_builds_new_file_and_refuses_a_stray tests/test_land.py::test_land_without_a_snapshot_refuses_an_untracked_path tests/test_land.py::test_a_landing_leaves_out_what_the_base_ignores tests/test_train.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit tests/test_train.py::test_a_relanded_close_never_commits_a_staged_stray tests/test_factory_gate.py::test_the_gate_counts_untracked_paths_as_the_landing_reads_them tests/test_factory_gate.py::test_a_round_attempt_records_its_tree_and_changed_paths tests/test_factory_gate.py::test_a_reply_quoting_a_local_term_is_filed_as_a_placeholder tests/test_factory_park.py tests/test_factory_decisions.py::test_shown_lines_read_in_every_shape tests/test_land.py::test_shown_notes_are_asked_shown_and_committed tests/test_land.py::test_the_landings_resolutions_are_the_ones_sdlc_reads tests/test_modules.py::test_no_record_reader_is_defined_twice tests/test_modules.py::test_the_landing_lives_in_landing tests/test_modules.py::test_look_readers_are_the_factorys tests/test_modules.py::test_the_line_between_script_and_module_holds
Exit: 0
Output:
    ........................................................................ [ 93%]
    .....                                                                    [100%]
    77 passed in 63.30s (0:01:03)

### Call 66

Command:
    git status --short
Exit: 0
Output:
     M docs/CONTRIBUTING.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/parking.py
     M plugins/factory/scripts/run_state.py
     M scripts/run_records.py
     M tests/test_factory_decisions.py
     M tests/test_factory_gate.py
     M tests/test_land.py
     M tests/test_modules.py
    ?? .sdlc/work/515-fold-copied-readers/

