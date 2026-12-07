# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 47daeb37-dc38-416f-9d77-9a06e9c25be1
Task: build

### Call 1

Command:
    ls .sdlc/work/298-landing-hardening && cat .sdlc/work/298-landing-hardening/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `uv run --group dev pytest -q -n auto tests/test_land.py tests/test_train.py tests/test_evidence_record.py tests/test_factory_edits.py tests/test_modules.py tests/test_records_ledger.py`: all pass, including the new tests named in R1–R13.
    - `uv run --group dev pytest -q -m portable tests/test_land.py tests/test_train.py`: R9's and R13's tests run and pass (CI's Windows job runs these).
    - The person's, after landing (no paid run is needed for any requirement): on the next train whose approver wraps a `- RECOVER:` line, `land-check` lists the change instead of excluding it, and its `How to recover:` lines show no wrapping b

    Questions resolved:
    - Does `factory_records.py` need its own wrapped RECOVER reading, as the bug entry asks? No. No file under `scripts/` reads `- RECOVER:`. Only `landing.py`'s `read_recover()` does, and `factory_records.unwrapped()` stays the pinned copy it
    - What should "read as none" mean for each record? For `build/land-<k>.untracked`, no list, which is fail-closed: every untracked file is a stray (`cmd_land_fix()`'s existing rule). For `runs/unrecorded`, no note would be fail-open, so an u
    - Does vouching `runs/unrecorded` close the deleted-line gap on its own? No. Deleting the newest line usually puts back a version the ledger vouched. R6 adds the note to `WATCHED`, the existing in-session edit guard.
    - Does `_ship_args()` → `_untracked_outside()` change any result? Only in how the folder's prefix is taken. `_ship_args()` resolves both paths and `_untracked_outside()` doesn't, so `_untracked_outside()` takes the resolved form (R7).
    - Where does the cmd_resolve refusal need `factory.py`? Only in a train. Outside a train the words stay. `tests/test_train.py:1660` pins today's train wording and is rewritten by R8.
    - Is one `git status` read safe in `--continue`? Yes. Nothing is staged between `staged_gone`, `_stray()` and `_sed_backups()`.

    Left for the person:
    - R6 goes a step past the intent's Outcome by adding `runs/unrecorded` to `WATCHED`. Yes closes the gap the Problem names, and the README row and AGENTS.md sentence on `runs/edited.md` grow by one file. No leaves vouching alone: an edited n
    - The brace cap is 256 paths (R9). A lower cap refuses sooner, and a subject naming more than 256 paths would need splitting into several `- RECOVER:` lines. A higher one costs only memory.
    - A change already in flight with an unvouched `runs/unrecorded` or `build/land-<k>.untracked` from before this lands gets refused at `land`, or stops. The way on is removing the file and rerunning, the same as for `runs/edited.md`. Either
    ?? .sdlc/work/298-landing-hardening/
    6b28d3ba Close 301-missing-verdict-mends
    c029e2f6 A reply with no verdict or decision line first is mended, not left to a rerun
    15c749d6 File 2026-12-07-32

### Call 2

Command:
    ls .sdlc/work/298-landing-hardening/runs; F=plugins/factory/scripts; grep -n "def read_recover\|RECOVER_START\|def recover_subjects\|def recover_unread\|def _ship_args\|def _untracked_outside\|def cmd_land_fix\|def _conflict_stages\|def _replay\b\|def _replay(\|def _write_resolution\|def _status_entries\|staged_gone\|def _stray\|def _sed_backups\|makes ugrep\|sdlc.py resolve\|rm -- " $F/landing.py; grep -n "RECOVER_RE\|def unwrapped\|WRAPPED_RE =\|RECORD_GLOBS\|^WATCHED\|def _vouch\|def vouched\|RECORDS_LEDGER =" $F/factory.py; grep -n "def \|unrecorded" $F/evidence.py | head -80
Exit: 0
Output:
    291:def _command_key(command: str) -> str:
    303:def _cloned(key: str, name: str | None) -> list[str]:
    316:def _still_open(command: str) -> bool:
    349:def cited_commands(text: str) -> list[str] | None:
    376:def command_parts(command: str) -> list[tuple[str, str]]:
    387:    def cut(end: int, nxt: str, width: int) -> None:
    432:def _pipefail(parts: list[tuple[str, str]], before: int) -> bool:
    449:def _piped(parts: list[tuple[str, str]], i: int) -> bool:
    459:def _part_exit(
    486:def _part_run(
    516:def _expected_run(
    550:def _flipped(exit: int, flip: bool) -> str | None:
    575:def _reads_a_file(command: str) -> bool:
    590:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    603:    trust, or with its latest run's write failed (`unrecorded()`), the reply is one problem naming
    609:    if (why := unrecorded(folder, reply)) is not None:
    668:def write_evidence_record(
    703:def _result_text(content: object) -> str:
    716:def session_calls(stdout: str) -> list[dict] | None:
    760:def _read_result(call: dict, block: dict) -> None:

### Call 3

Command:
    F=plugins/factory/scripts; sed -n 325,440p $F/landing.py; echo ----; sed -n 1175,1195p $F/landing.py; echo ----; sed -n 1640,1830p $F/landing.py
Exit: 0
Output:
    def _neither_side(root: Path, path: str) -> bool:
        """Whether `path`'s text in `root` is neither `HEAD`'s nor `REBASE_HEAD`'s: a resolution
        changed it, whether it is staged or not. True when git can't hash it."""
        mine = factory._git(root, "hash-object", "--", path)
        sides = [factory._git(root, "rev-parse", "-q", "--verify", f"{rev}:{path}")
                 for rev in ("HEAD", "REBASE_HEAD")]  # fmt: skip
        return mine is None or mine not in sides


    def _amend_record(root: Path, folder: Path, also: list[str] = ()) -> str | None:
        """The landing's own record (its gate, its review, a resolved conflict's marker, the run's
        costs), written after the change's commit, amended into that commit, so the change lands as
        one commit, and `sdlc.py base` and `close` find the worktree clean. Why not, or None: anything
        dirty outside the change's folder is not the landing's, and is refused, but the paths `also`
        names: a fix the builder made at landing (`cmd_land_fix()`), staged with the record."""
        dirty = _dirty(root)
        if dirty is None:
            return "git status couldn't be read"

### Call 4

Command:
    F=plugins/factory/scripts; sed -n 2018,2120p $F/landing.py; echo ----; sed -n 3395,3470p $F/landing.py; echo -----; sed -n 3560,3700p $F/landing.py
Exit: 0
Output:
            )
            return _land_refused(root, folder, {}, why, plain)
        # What the landing deleted from the register stays deleted, whatever the agent kept: the
        # change's own seeds and the bugs it fixes, by id, and the nits it retired (`named_nits()`).
        dropped: list[str] = []
        if factory.INBOX.as_posix() in files:
            text = (folder / "intent.md").read_text(encoding="utf-8")
            ids = [*factory.frontmatter_ids(text, "idea"), *factory.frontmatter_ids(text, "fixes")]
            dropped = drop_entries(root, [*ids, *factory.named_nits(root, folder)])
        kept = named[1].get("conflict") if named is not None else None
        if kept:
            _write_resolution(root, folder, n, kept)
        for f in [*files, *carried]:
            factory._git(root, "add", "--", f)
        # The resolution's marker, written before the rebase goes on, so it goes into the rebased
        # commit with the resolver's reply and the worktree is left clean (R14); an abort below
        # takes the staged marker with it. It names the files a deleted one's content was carried
        # into too, for the review.
        marker.parent.mkdir(parents=True, exist_ok=True)
        resolved = list(dict.fromkeys([*files, *(d["path"] for d in sides)]))

### Call 5

Command:
    F=plugins/factory/scripts; sed -n 40,110p $F/evidence.py; echo ----; sed -n 170,235p $F/evidence.py; echo ----; sed -n 588,615p $F/evidence.py; echo ----; sed -n 2675,2695p $F/factory.py; sed -n 3975,4140p $F/factory.py
Exit: 0
Output:
            if was is not None and rel != EDITED.as_posix():
                # A session id is read from `runs/<agent>.sessions`, which the agent can edit.
                tag = re.sub(r"[^A-Za-z0-9-]", "_", session)
                copy = Path("runs") / f"{Path(rel).name}.{tag}.before"
                (folder / copy).parent.mkdir(parents=True, exist_ok=True)
                (folder / copy).write_bytes(was)
                text += f"COPY: {copy.as_posix()}\n"
        names = ", ".join(changed)
        stop = f"the {role} changed {names} in its own session ({task}), which no agent may"
        try:
            _vouch(root, folder, path, text)
        except OSError as e:
            return f"{stop}; and its record couldn't be written: {e}"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        return f"{stop}: see {EDITED.as_posix()}"


    def edit_problems(root: Path, folder: Path) -> list[str]:
        """The stop an `EDITED` record in change `folder` is, one problem a file it names, for

### Call 6

Command:
    F=plugins/factory/scripts; grep -n "watched_texts\|session_edits(\|_record_evidence(\|_note_unrecorded\|evidence.unrecorded\|unrecorded(" $F/*.py | grep -v "def "
Exit: 0
Output:
    plugins/factory/scripts/evidence.py:99:# (`_note_unrecorded()`). Its run's calls are in no record, so the reply is a stop (280).
    plugins/factory/scripts/evidence.py:178:    why there is none, never raising. Either way `UNRECORDED` is told (`_note_unrecorded()`)."""
    plugins/factory/scripts/evidence.py:186:            _note_unrecorded(root, folder, target, None)
    plugins/factory/scripts/evidence.py:188:    _note_unrecorded(root, folder, target, problem)
    plugins/factory/scripts/evidence.py:603:    trust, or with its latest run's write failed (`unrecorded()`), the reply is one problem naming
    plugins/factory/scripts/evidence.py:609:    if (why := unrecorded(folder, reply)) is not None:
    plugins/factory/scripts/factory.py:4108:    now = watched_texts(folder)
    plugins/factory/scripts/factory.py:6779:    (`session_edits()`)."""
    plugins/factory/scripts/factory.py:6919:    watched = watched_texts(folder) if role in EDITS_ROLES else None
    plugins/factory/scripts/factory.py:6923:    edited = session_edits(root, folder, role, task, session, watched) if watched else None
    plugins/factory/scripts/factory.py:6963:        out["evidence"] = evidence._record_evidence(root, folder, target, session, task, calls)

### Call 7

Command:
    sed -n 6905,6975p plugins/factory/scripts/factory.py
Exit: 0
Output:
        sent = state.get("directing") or []
        m = re.fullmatch(r"round-(\d+)\.md", target.name) if sent and _builds(task, role) else None
        if m and record_directed(root, folder, int(m.group(1)), sent):
            out["directed"] = sent
        # What the session ran, from its own stream, beside the reply that owes evidence for it: a
        # record that can't be written is noted in `runs/unrecorded`, and the reply stops (280).
        if role in evidence.EVIDENCE_ROLES and evidence.evidence_record(folder, target) is not None:
            out["evidence"] = evidence._record_evidence(root, folder, target, session, task, calls)
        if mending:
            landed = task in LAND_TASKS
            rnd = f"land-{land_round(folder)}" if landed else mend_round(state, role)
            kind = f" {REASK}" if task in (REASK, "land-reask") else ""
            with (folder / MEND_CAUSES).open("a", encoding="utf-8", newline="\n") as f:
                f.write(f"{role} {rnd}{kind} {','.join(causes)}\n")
            with (folder / MENDED).open("a", encoding="utf-8", newline="\n") as f:
                f.write(f"{role} {rnd}{kind}\n")
        # The reply is filed for the person to read, and the run stops on the edit (276).
        if edited:
            return emit({**out, "problem": edited}, 1)
        # The approver's decision ends the build: a line the repo's scan would refuse, anywhere in

### Call 8

Command:
    grep -n "def test.*recover\|def test.*untracked\|def test.*land_fix\|def test.*fix_\|^def _\|^import\|^from\|^[a-z_]* = " tests/test_land.py | head -80
Exit: 0
Output:
    3299:def _behind_entry(root: Path, capsys) -> dict:
    3381:def _pass_behaviour(folder: Path, n: int) -> None:
    3388:def _agents_sections(text: str) -> list[str]:
    3502:def _registered(root: Path) -> Path:
    3512:def _file_idea(root: Path, register: Path, n: int) -> None:
    3667:def _asked(folder: Path, words: str = FIX_WORDS, ident: str = "R1", kind: str = "fix") -> str:
    3678:def _builder_edits(tree: Path, captured: dict):
    3721:def test_a_fix_asked_at_landing_is_built_gated_and_reviewed_at_depth(
    3776:def test_a_fix_amends_the_builders_new_files_and_refuses_a_stray(
    3827:def test_a_fix_commit_needs_an_ask(tmp_path, capsys) -> None:
    3880:def _already_made(root: Path, capsys, slug: str, by: str = "person") -> tuple[Path, Path, dict]:
    3900:def test_a_fix_already_made_goes_on_without_a_commit(tmp_path, capsys) -> None:
    3917:def test_a_fix_already_made_is_still_a_signal(tmp_path, capsys) -> None:
    3933:def test_a_fix_asked_with_its_land_round_folder_gone_is_not_a_traceback(
    3952:def test_a_fix_is_asked_by_its_line_in_decisions_md_never_on_a_command_line(
    3987:def test_a_fix_at_landing_is_never_landed_by_auto_later(tmp_path, capsys) -> None:
    4030:def _land_step(folder: Path) -> dict | None:
    4035:def _committed_step(tree: Path, folder: Path, rev: str = "HEAD") -> dict | None:
    4225:def _landed_holding(tmp_path: Path, capsys) -> tuple[Path, Path]:
    4465:def _ci(state: str) -> dict:

### Call 9

Command:
    sed -n 2350,2500p tests/test_land.py; echo ------; sed -n 3660,3830p tests/test_land.py
Exit: 0
Output:
        code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", None, True)
        assert code == 1, out
        said = " ".join(out["refusals"])
        assert "stray.txt" in said and "new.txt" in said, out
        assert _git(tree, "rev-parse", "HEAD") == head, "nothing amended"

        listed.write_text("stray.txt\n", encoding="utf-8", newline="\n")
        (tree / "stray.txt").unlink()
        code, out = _run(capsys, factory.landing.cmd_land_fix, tree, "001", None, True)
        assert (code, sorted(out["fixed"])) == (0, ["README.md", "new.txt"]), out
        assert _git(tree, "show", "HEAD:new.txt") == "the builder's own"
        assert _git(tree, "status", "--porcelain") == ""
        assert _git(tree, "rev-list", "--count", "main..HEAD") == "1", "one commit"


    @needs_uv
    def test_a_fix_commit_needs_an_ask(tmp_path, capsys) -> None:
        """R8, R10: a fix is asked only of a shipped change whose landing round passed, no reviewer
        has answered yet (154), or none is open; `--commit` amends nothing in a round with no ask, or
        with nothing the builder edited. The builder's task refuses with no ask."""

### Call 10

Command:
    grep -n "sdlc.py resolve\|rm -- \|def test_read_only_command\|makes ugrep\|_conflict_stages\|_replay\b\|replayed\|^def _\|^def test.*sed\|^def test.*replay" tests/test_train.py | head -60
Exit: 0
Output:
    1335:def _refused_resolution(tmp_path: Path, capsys) -> tuple[Path, Path, Path]:
    1352:def _train_entry(root: Path, name: str) -> dict:
    1392:def _refusing_commits(root: Path, refuse: bool) -> None:
    1427:def _moving(tmp_path: Path, deletes_second: bool) -> tuple[Path, list[Path]]:
    1449:def _carrying(tree: Path, files: list[str]) -> None:
    1561:def test_a_deleted_both_modified_file_is_refused(tmp_path, capsys, staged) -> None:
    1582:def test_a_modify_delete_resolution_outside_the_moved_files_is_refused(tmp_path, capsys) -> None:
    1598:def test_a_staged_path_the_replayed_commit_doesnt_own_is_refused(tmp_path, capsys, how) -> None:
    1599:    """198 R1-R5 (bug 2026-11-20-27): a resolution that stages a path outside the replayed
    1603:    goes through, the file the replayed commit staged cleanly passing as its own."""
    1625:        # named when only its new path is the replayed commit's own.
    1651:def test_resolve_continue_with_no_rebase_under_way_is_refused(tmp_path, capsys) -> None:
    1677:    rm` of a modify/delete's file, and one the replayed commit made cleanly) reads `REBASE_HEAD`'s
    1751:    assert "sdlc.py resolve 002 --continue" in plain, "a plain line first"
    1755:def _file_an_idea(root: Path, capsys, n: int) -> None:
    1819:def _title(root: Path, name: str) -> str:
    1828:def _commit(root: Path, paths: dict[str, str], subject: str) -> str:
    1933:def _ran(capsys, fn, *args) -> str:
    1942:def _waits(tree: Path) -> tuple[str, str | None]:
    2057:def _loop(root: Path, capsys) -> tuple[int, dict, str]:

### Call 11

Command:
    sed -n 905,1110p tests/test_train.py; echo -----; sed -n 1295,1340p tests/test_train.py; echo ----; sed -n 1720,1755p tests/test_train.py
Exit: 0
Output:
            "stray.txt" in plain and f"/sdlc-factory:land {num}" in plain and raw == done["refusals"][0]
        )
        (tree / "stray.txt").unlink()
        code, done = _run(capsys, factory.landing.cmd_resolve, tree, num, False, onto="0" * 40)
        assert code == 1 and done["refusals"][0].startswith("git rebase --onto"), done
        plain, raw = stop(tree)
        assert plain.startswith("stacking it onto") and f"/sdlc-factory:land {num}" in plain
        assert raw == done["refusals"][0]

        root, (_, second) = _conflicting(tmp_path / "two")
        _begin(root, capsys)
        drive_train(factory, root, capsys, until=lambda r: r.get("next") == "resolve")
        code, done = _run(capsys, factory.landing.cmd_resolve, second, "002", True)
        assert code == 1 and "conflict markers left" in done["refusals"][0], "not resolved yet"
        plain, raw = stop(second)
        assert "sdlc.py resolve 002 --continue" in plain, "a plain line first"
        assert raw.startswith("conflict markers left in: README.md"), "the raw text"


    def _file_an_idea(root: Path, capsys, n: int) -> None:

### Call 12

Command:
    grep -n "^def cmd_resolve" plugins/factory/scripts/landing.py; sed -n "$(grep -n '^def cmd_resolve' plugins/factory/scripts/landing.py | cut -d: -f1),+45p" plugins/factory/scripts/landing.py
Exit: 0
Output:
        it, whatever the agent kept: the change's `idea:` and `fixes:` entries and the nits it retired,
        each by id (`dropped`). The marker reads `land-<n>`, the round under way, then the files. It is
        a resolved conflict no reviewer has seen until round `n`'s review passes
        (`resolution_signals()`)."""
        if cont == (onto is not None):
            return factory.emit(
                {"refusals": ["resolve takes exactly one of --onto <commit> and --continue"]}, 1
            )
        folder, refusal = factory.find_change(root, ident)
        if refusal:
            return factory.emit({"refusals": [refusal]}, 1)
        base = factory._base(root)
        if base is None:
            why = "no base branch: set [git] base in .sdlc/config.toml"
            return _land_refused(root, folder, {}, why)
        env = {**os.environ, "GIT_EDITOR": "true"}
        named = train_names(root, folder)
        if onto is not None and named is None:
            tip = factory._git(root, "rev-parse", f"refs/heads/{base}") or ""
            if not tip or (

### Call 13

Command:
    sed -n 1,60p tests/test_evidence_record.py; grep -n "^def \|unrecorded" tests/test_evidence_record.py | head -60
Exit: 0
Output:
    624:def test_without_a_record_the_reply_is_a_stop(tmp_path) -> None:
    658:def test_the_evidence_prompts_ask_for_citations() -> None:
    684:def test_a_call_splits_into_its_parts() -> None:
    704:def _parted(tmp_path, cited: str, calls: list[dict], role: str = "builder") -> list[str]:
    709:def test_a_cited_part_of_a_call_counts_as_run(tmp_path) -> None:
    735:def test_a_cited_part_has_no_better_exit_than_the_call_s(tmp_path) -> None:
    771:def test_248_s_round_2_behaviour_check_has_no_evidence_problem(tmp_path) -> None:
    788:def test_a_negated_citation_expects_a_non_zero_exit(tmp_path) -> None:
    820:def test_a_negated_citation_of_a_part(tmp_path) -> None:
    839:def test_an_answer_record_is_a_vouched_record(tmp_path) -> None:
    859:def test_a_multi_line_citation_reads_as_it_ran(tmp_path) -> None:
    894:def test_the_latest_run_wins_whole_or_part(tmp_path) -> None:
    915:def test_a_piped_part_says_how_to_cite_it(tmp_path) -> None:
    944:def test_a_placeholder_citation_matches_its_checkouts_run(tmp_path) -> None:
    976:def test_a_worktree_citation_borrows_no_other_checkouts_run(tmp_path) -> None:
    1004:def test_a_negated_pipefail_red_tells_only_the_last_stage(tmp_path) -> None:
    1029:def test_a_cited_file_read_never_run_says_so(tmp_path) -> None:
    1050:def test_the_behaviour_brief_cites_only_what_ran_in_a_shell() -> None:
    1068:def test_the_behaviour_brief_names_the_placeholder_form() -> None:
    1080:def test_the_mend_markers_are_the_evidence_wordings() -> None:

### Call 14

Command:
    sed -n 148,200p tests/test_evidence_record.py; sed -n 354,425p tests/test_evidence_record.py; sed -n 624,660p tests/test_evidence_record.py; grep -n "unrecorded\|UNRECORDED" tests/*.py | grep -v test_evidence_record
Exit: 0
Output:
        with no `exit:` line and no copied output, told the script reads both from the session and
    tests/test_indicators.py:296:    """R6, R8: under 3 changes a tier gives no median; an unrecorded change is in the comment
    tests/test_modules.py:161:    "EVIDENCE", "EXIT_RE", "RUNS_THE_CHANGE", "EVIDENCE_ROLES", "UNRECORDED",
    tests/test_modules.py:164:    "_redacted", "redacted_calls", "_record_evidence", "_note_unrecorded", "unrecorded",
    tests/test_modules.py:400:    rules = ("## Evidence", "$ <command>", "<redacted>", "pipefail", "`! `", "runs/unrecorded",
    tests/test_metrics.py:498:    Skill tool, each run counted; read back as `skills`. A commit without one is unrecorded."""
    tests/test_metrics.py:512:    assert "skills" not in metrics.parse_trailers("Sdlc-Mode: manual"), "unrecorded, never zero"
    tests/test_metrics.py:1491:def test_a_close_from_before_tool_lines_is_unrecorded() -> None:
    tests/test_metrics.py:1492:    """R3, R8: no `tools=` is unrecorded, never no calls; history alone writes none either."""
    tests/test_surface.py:280:def test_an_unrecorded_item_is_never_unused(tmp_path: Path, monkeypatch) -> None:
    tests/test_retro.py:2224:    questions and plan approvals: it is unrecorded for prompts, never zero, and never summed in."""
    tests/test_retro.py:2252:    kinds: it is unrecorded here, never none. A newer one's `Sdlc-Extra` lines add up by kind."""
    tests/test_retro.py:2465:def test_spend_lists_each_change_and_says_what_is_unrecorded(tmp_path: Path, capsys) -> None:
    tests/test_retro.py:2482:    assert (spend["recorded"], spend["unrecorded"]) == (1, 2)
    tests/test_retro.py:2654:    assert agents["unrecorded"] == 0
    tests/test_retro.py:2683:    """146 R14: a role line without `edits=` is unrecorded, never zero; a recorded one without a
    tests/test_retro.py:2697:    assert agents["unrecorded"] == 1
    tests/test_retro.py:3804:        "recorded": 1, "unrecorded": 1,
    tests/test_retro.py:3808:        "recorded": 1, "unrecorded": 1,
    tests/test_retro.py:3819:    assert got["previous"] == old(before) and got["previous"]["unrecorded"] == 2

### Call 15

Command:
    grep -rn "WATCHED\|RECORD_GLOBS" --include=*.py --include=*.md . | grep -v "^./.sdlc/work" | grep -v "^./.claude"; grep -n "^def \|^from\|^import" tests/test_factory_edits.py | head -40
Exit: 0
Output:
    (eval):1: no matches found: --include=*.py
    8:from __future__ import annotations
    10:from pathlib import Path
    12:import pytest
    13:from factory_helpers import NAME, _change, _round, _run, _verdicts, factory
    18:def _session(monkeypatch, edit=None, reply: str = "Built it.\n\n## Evidence\n") -> list:
    32:def _folder(root: Path) -> Path:
    37:def test_a_builder_session_that_edits_the_ledger_stops_the_run(tmp_path, capsys, monkeypatch):
    61:def test_a_builder_session_that_writes_the_spec_stops_the_run(tmp_path, capsys, monkeypatch):
    77:def test_a_reviewer_is_not_watched(tmp_path, capsys, monkeypatch):
    93:def test_the_script_s_own_writes_never_trip_the_next_session(tmp_path, capsys, monkeypatch):
    112:def test_a_session_cannot_clear_the_stop(tmp_path, capsys, monkeypatch):
    141:def test_a_landing_stops_on_an_agent_s_edit(tmp_path, capsys):
    159:def test_a_copy_the_agent_placed_is_never_the_restore_source(tmp_path):

### Call 16

Command:
    grep -rn "WATCHED\|RECORD_GLOBS" . --include='*.py' --include='*.md' 2>/dev/null | grep -v "^\./\.sdlc/work\|^\./\.claude/"; sed -n 1,140p tests/test_factory_edits.py
Exit: 0
Output:
        record = folder / factory.EDITED
        before = factory.watched_texts(folder)
        record.unlink()
        problem = factory.session_edits(root, folder, "builder", "fix", "s-2", before)
        assert problem and factory.EDITED.as_posix() in problem, problem
        assert factory.vouched(root, folder, record)
        text = record.read_text(encoding="utf-8")
        assert "EDITED: decisions.md" in text and f"EDITED: {factory.EDITED.as_posix()}" in text
        copy = folder / "runs" / "decisions.md.s-2.before"
        assert not copy.exists(), "decisions.md was left alone in s-2"
        assert factory.landing.forged_records(root, folder) == []
        record.write_text("EDITED: nothing\n", encoding="utf-8")
        assert factory.EDITED.as_posix() in factory.RECORD_GLOBS
        assert factory.landing.forged_records(root, folder) == [factory.EDITED.as_posix()]
        out = _verdicts(root, capsys)
        assert out["next"] == "stop"
        assert any("isn't a record the script wrote" in p for p in out["problems"]), out


    @pytest.mark.portable

### Call 17

Command:
    grep -n "runs/edited.md\|runs/unrecorded\|\.untracked\|land-resolution" plugins/factory/README.md docs/*.md AGENTS.md | head -30
Exit: 0
Output:
    plugins/factory/README.md:134:  (`runs/land-resolution`), and its next stack replays it with no resolver when the conflict's
    plugins/factory/README.md:548:  runs/edited.md                EDITED: decisions.md or spec.md, then BY: the role, task and
    AGENTS.md:372:`runs/parked.md`, the vouched `runs/edited.md`, which `agent` writes when a builder or resolver

### Call 18

Command:
    sed -n 505,575p plugins/factory/README.md; sed -n 368,378p AGENTS.md
Exit: 0
Output:
                                    once, By: its role, as fixed, recorded, wrong (the arbiter's
                                    drop) or a nit, a nit to file with its Theme:, Cost: and Value::
                                    the same record ship writes, counted apart from ship's own
      runs/spec-draft.md            the spec-writer's draft, whole, which write-spec copies into
                                    spec.md after your yes
      runs/spec-questions.md        the open questions it resolved and left, after the draft's ---
      runs/<agent>.sessions         each agent session's id, one a line, which close's measuring reads
      runs/costs.jsonl              each agent run's reported cost, duration and tokens, with its role
                                    and model, its task, its round (or landing round, land), and its
    line only when `--seeds` names it, opened with its `closes:`. Its budgets, its limits
    and `enabled` are the base branch's `[autopilot]`, fixed at `--begin`; it runs `sdlc.py`'s own
    `new`, `status --json` and `config` beside `fresh`, `upgrade` and the landing.
    `verdicts` decides from the rounds alone and reads no state file but `runs/mended`, the vouched
    `runs/parked.md`, the vouched `runs/edited.md`, which `agent` writes when a builder or resolver
    session changed `decisions.md` or `spec.md`, a stop (`session_edits()`), and the vouched answered
    and directed round records (`build/round-<N>.answered.md`, `build/round-<N>.directed.md`), and the
    clock only for a park (`now`, which its caller may give): a host's check exiting the base branch's
    `[park] exit` parks the change on the resource it names until a retry,
    with a deadline from the base branch alone, past which it stops, by the rules
    `plugins/factory/scripts/parking.py`'s docstring states, loaded and bound as `landing.py` is, with

### Call 19

Command:
    grep -n '"conflict"\]\|get("conflict")\|\["conflict"\]' plugins/factory/scripts/*.py scripts/*.py tests/*.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:3438:    record is vouched, names exactly the paths `mine["conflict"]` holds with the same stage-2 and
    plugins/factory/scripts/landing.py:3441:    kept, pre = mine.get("conflict") or {}, mine.get("pre")
    plugins/factory/scripts/landing.py:3573:            mine["conflict"] = _conflict_stages(root)
    plugins/factory/scripts/landing.py:3690:    kept = named[1].get("conflict") if named is not None else None
    tests/test_train.py:985:    kept = factory.read_train(root)["changes"][second.name]["conflict"]
    tests/test_train.py:998:    assert not factory.read_train(root)["changes"][second.name].get("conflict"), "cleared"
    tests/test_setup_lifecycle.py:194:    assert _classes(repo)["conflict"] == [BULLET_A]
    tests/test_setup_lifecycle.py:197:    (conflict,) = [r for r in found["report"] if r["class"] == "conflict"]
    tests/test_setup_lifecycle.py:205:    assert _classes(repo)["conflict"] == [BULLET_A]

### Call 20

Command:
    grep -n '"recover"' plugins/factory/scripts/landing.py | head; sed -n 176,240p tests/test_land.py
Exit: 0
Output:
    @needs_uv
    def test_a_batch_lands_in_order_and_a_conflict_is_resolved_reviewed_and_closed(
        tmp_path, capsys
    ) -> None:
        """Two ready changes edit one line: the train commits both, stacks the second on the first,
        which conflicts; the rebase is left for the landing agent, its resolution is reviewed again at
        the run's depth, and both close in order. Each commit says who passed the gate, and nothing is
        left behind."""
        root = _repo(tmp_path)
        first, second = _ready(root, "first", "first's one"), _ready(root, "second", "second's one")
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert code == 0 and [c["change"] for c in batch["batch"]] == [first.name, second.name]
        assert batch["clear"] is True, batch
        assert [c["impact"] for c in batch["batch"]] == ["minor", "minor"]

        _train(root, capsys, [first, second])
        for tree in (first, second):
            code, out = _run(capsys, factory.landing.cmd_train, root)
            assert (out["next"], out["change"]) == ("commit", tree.name), out

### Call 21

Command:
    sed -n 440,460p plugins/factory/scripts/landing.py
Exit: 0
Output:
                    out.append(p)
                else:
                    todo += [p[: m.start()] + alt + p[m.end() :] for alt in m.group(1).split(",")]
        return out


    def _covers(paths: list[str], named: list[str]) -> list[str]:
        return [p for p in paths if p in named or factory.risk_paths([p], named)]


    def unrecovered(paths: list[str], recover: list[tuple[str, str]]) -> list[str]:
        """The irreversible `paths` no `- RECOVER:` item covers: one names it, or a pattern of it (a
        directory ending in `/`, or a glob), alone, in a comma-separated list, in a `{a,b}` brace list
        or followed by a `(…)` note (`recover_subjects()`)."""
        named = [n for subject, _ in recover for n in recover_subjects(subject) or []]
        covered = set(_covers(paths, named))
        return [p for p in paths if p not in covered]


    def covering_none(paths: list[str], recover: list[tuple[str, str]]) -> list[str]:

### Call 22

Command:
    uv run --group dev pytest -q tests/test_land.py -k "recover_line_in_backticks or wrapped_recover_line or too_many_brace" 2>&1 | tail -15
Exit: 0
Output:
        @pytest.mark.portable
        def test_a_recover_subject_with_too_many_brace_paths_is_none() -> None:
            """298 R9 (2026-12-04-7): a subject's brace lists are expanded only up to
            `RECOVER_PATHS_MAX` paths; past it the subject is None, never a million-path list."""
            L = factory.landing
    >       assert L.RECOVER_PATHS_MAX == 256
                   ^^^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'factory_landing' has no attribute 'RECOVER_PATHS_MAX'

    tests/test_land.py:2541: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_recover_line_in_backticks_counts_as_written
    FAILED tests/test_land.py::test_a_wrapped_recover_line_ends_the_item_above_and_is_quoted_as_written
    FAILED tests/test_land.py::test_a_recover_subject_with_too_many_brace_paths_is_none
    3 failed, 138 deselected in 2.70s

### Call 23

Command:
    uv run --group dev pytest -q tests/test_land.py -k "recover_line_in_backticks or wrapped_recover_line" 2>&1 | grep -E "^E " | head -10
Exit: 0
Output:
    E           AssertionError: `- RECOVER: deploy/: fix forward: run the old script`
    E           assert ([], []) == ([('deploy/',...script')], [])
    E
    E             At index 0 diff: [] != [('deploy/', 'fix forward: run the old script')]
    E             Use -v to get more diff
    E       AssertionError: [('deploy/', 'as the admin:
    E           1. Open the console.
    E           `- RECOVER: db/: fix forward: drop it`')]
    E       assert [('deploy/', ...d: drop it`')] == [('deploy/', ...rd: drop it')]
    E

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    old = """    read. Read by the landing's `recover`, its preview and the commit's `How to recover:`.\"\"\"
        path = folder / "decision.md"
        lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        items, unread, i = [], [], 0
        while i < len(lines):
            line, i = lines[i], i + 1
            if not RECOVER_START.match(line):
                continue
            indent, under, j = len(line) - len(line.lstrip()), [], i
            while j < len(lines):
                nxt = lines[j]
                if not nxt.strip():
                    j += 1
                    continue
                if len(nxt) - len(nxt.lstrip()) <= indent or RECOVER_START.match(nxt):
                    break
                if factory.UNDONE_RE.match(nxt):
                    break
                under.append(nxt.rstrip())
                i = j = j + 1
            m = factory.RECOVER_RE.match(line)
            first = (m.group(2) or "") if m else ""
            if not m or not (first or under):
                unread.append(line.strip())
    """
    new = """    read. A line in one pair of backticks reads as the bare one, as an `- ESCALATED:` line does
        (`factory.unwrapped()`), and is quoted as written when it doesn't read (298 R1, R2). Read by
        the landing's `recover`, its preview and the commit's `How to recover:`.\"\"\"
        path = folder / "decision.md"
        lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        items, unread, i = [], [], 0
        while i < len(lines):
            line, i = lines[i], i + 1
            bare = factory.unwrapped(line)
            if not RECOVER_START.match(bare):
                continue
            indent, under, j = len(line) - len(line.lstrip()), [], i
            while j < len(lines):
                nxt = lines[j]
                if not nxt.strip():
                    j += 1
                    continue
                if len(nxt) - len(nxt.lstrip()) <= indent or RECOVER_START.match(
                    factory.unwrapped(nxt)
                ):
                    break
                if factory.UNDONE_RE.match(nxt):
                    break
                under.append(nxt.rstrip())
                i = j = j + 1
            m = factory.RECOVER_RE.match(bare)
            first = (m.group(2) or "") if m else ""
            if not m or not (first or under):
                unread.append(line.strip())
    """
    assert s.count(old) == 1
    s = s.replace(old, new)
    old2 = """        todo = [piece]
            while todo:
                p = todo.pop(0)
                m = re.search(r"\\{([^{}]*)\\}", p)
                if m is None:
                    out.append(p)
                else:
                    todo += [p[: m.start()] + alt + p[m.end() :] for alt in m.group(1).split(",")]
        return out
    """
    new2 = """        todo = [piece]
            while todo:
                p = todo.pop(0)
                m = re.search(r"\\{([^{}]*)\\}", p)
                if m is None:
                    out.append(p)
                else:
                    todo += [p[: m.start()] + alt + p[m.end() :] for alt in m.group(1).split(",")]
                if len(out) + len(todo) > RECOVER_PATHS_MAX:
                    return None
        return out
    """
    assert s.count(old2) == 1
    s = s.replace(old2, new2)
    old3 = "def recover_subjects(subject: str) -> list[str] | None:\n"
    new3 = """# The most paths one `- RECOVER:` subject's brace lists may name (298 R9, nit 2026-12-04-7):
    # past it the subject covers nothing, before a long chain of `{a,b}` is expanded.
    RECOVER_PATHS_MAX = 256


    def recover_subjects(subject: str) -> list[str] | None:
    """
    s = s.replace(old3, new3)
    s = s.replace("""    `{a,b}` brace list expanded to each path it names. None when a bracket doesn't balance, so
        the subject covers nothing and the refusal quotes it (`covering_none()`).""", """    `{a,b}` brace list expanded to each path it names. None when a bracket doesn't balance, or
        the brace lists would name more than `RECOVER_PATHS_MAX` paths, so the subject covers nothing
        and the refusal quotes it (`covering_none()`).""")
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "recover" 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........                                                                 [100%]
    8 passed, 133 deselected in 12.97s

### Call 25

Command:
    uv run --group dev pytest -q tests/test_land.py -k "untracked_list" 2>&1 | grep -E "^E |passed|failed" | head -12
Exit: 0
Output:
    E       AssertionError: vouched before it is written
    E       assert False
    E        +  where False = <function vouched at 0x10bb76c00>(PosixPath('<tmp>/pytest-of-<user>/pytest-2834/test_a_fix_reads_an_untracked_0/host/.claude/worktrees/001-listed'), PosixPath('
    E        +    where <function vouched at 0x10bb76c00> = factory.vouched
    E       AssertionError: def _ship_args(root: Path, folder: Path) -> tuple[list[str], str | None, str | None]:
    E             """What the landing passes `sdlc.py ship` for the untracked files in worktree `root` outside
    E             change `folder` and `STATE_FILES` (246 R7, R8): `--add` for each the newest build round's
    E             snapshot names, which the reviewers and the gate saw. Any other, a stray, is why the landing
    E             refuses, naming each, as a ship by hand does: left in the worktree it would stop the train at
    E             its next step and at close anyway, and a file a person added by hand is staged first, when it
    E             counts as a tracked edit the landing's yes was shown (`land_unreviewed()`). With such files and
    E             no snapshot, why too. Each why comes with its plain line for the board. Read from `git

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    reps = [
    ("""    own = (f"{folder.resolve().relative_to(root.resolve()).as_posix()}/",)
        state = {f".sdlc/{name}" for name in STATE_FILES}
        found = [p for xy, p in entries if xy == "??" and not p.startswith(own) and p not in state]
        if not found:
            return [], None, None
        snap""", """    found = _untracked_outside(entries, folder, root)
        if not found:
            return [], None, None
        snap"""),
    ("""    ones from strays (252).\"\"\"
        own = folder.relative_to(root).as_posix() + "/"
    """, """    ones from strays (252), and what `_ship_args()` weighs at the landing (298 R7). The folder is
        named by its resolved path, so a worktree reached through a symlink still leaves it out.\"\"\"
        own = folder.resolve().relative_to(root.resolve()).as_posix() + "/"
    """),
    ("""        before = _fix_untracked_path(folder, n)
            listed = set(before.read_text(encoding="utf-8").splitlines()) if before.is_file() else None
    """, """        before = _fix_untracked_path(folder, n)
            # A list the ledger doesn't vouch for is none: every untracked file is a stray (298 R3).
            listed = (
                set(before.read_text(encoding="utf-8").splitlines())
                if before.is_file() and factory.vouched(root, folder, before)
                else None
            )
    """),
    ("""    # What was untracked before the builder ran, so `--commit` tells its new files from strays;
        # never rewritten, so a rerun after the builder ran doesn't count its files as strays.
        if not (listed := _fix_untracked_path(folder, k)).is_file():
            found = "".join(f"{p}\\n" for p in _untracked_outside(entries, folder, root))
            listed.write_text(found, encoding="utf-8", newline="\\n")
    """, """    # What was untracked before the builder ran, so `--commit` tells its new files from strays;
        # never rewritten, so a rerun after the builder ran doesn't count its files as strays. Its
        # ledger line goes first: a list the ledger can't vouch for is never written (298 R3).
        if not (listed := _fix_untracked_path(folder, k)).is_file():
            found = "".join(f"{p}\\n" for p in _untracked_outside(entries, folder, root))
            with contextlib.suppress(OSError):
                factory._vouch(root, folder, listed, found)
                listed.write_text(found, encoding="utf-8", newline="\\n")
    """),
    ("""    `--ask` didn't list in `build/land-<round>.untracked` (`_untracked_outside()`, written once).
        An untracked path it listed, or any with no list, is a stray, not the builder's: refused,""",
    """    `--ask` didn't list in `build/land-<round>.untracked` (`_untracked_outside()`, written once,
        vouched first, read only while the records ledger vouches for it, 298 R3).
        An untracked path it listed, or any with no vouched list, is a stray, not the builder's: refused,"""),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a[:80]
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    grep -n "^import contextlib\|^import" plugins/factory/scripts/landing.py | head
Exit: 0
Output:
    39:import hashlib
    40:import json
    41:import os
    42:import re
    43:import shlex
    44:import subprocess
    45:import sys
    46:import tempfile
    47:import time

### Call 27

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    a = '''    "runs/parked.md",
        "runs/edited.md",
    )'''
    b = '''    "runs/parked.md",
        "runs/edited.md",
        "build/land-*.untracked",
        "runs/unrecorded",
    )'''
    assert s.count(a) == 1
    s = s.replace(a, b)
    a = '''# The records ledger: one JSON line for each version of a gate, build or accept record the script
    # wrote (`_vouch()`),'''
    b = '''# The records ledger: one JSON line for each version of a gate, build or accept record the script
    # wrote, and of the lists a landing reads as one, `build/land-<k>.untracked` and `runs/unrecorded`
    # (`_vouch()`, 298 R3, R4),'''
    assert s.count(a) == 1
    s = s.replace(a, b)
    p.write_text(s)
    EOF
    sed -n 3985,3995p plugins/factory/scripts/factory.py; uv run --group dev pytest -q tests/test_land.py -k "untracked_list or fix_amends or fix_asked or fix_commit or already_made" 2>&1 | tail -3
Exit: 0
Output:
    # the hand gate's line through core's copies (`factory_records.ledger_line()`), pinned to these by
    # `tests/test_records_ledger.py`. It guards against a write in a worktree, never one into the git
    # common dir itself.
    RECORDS_LEDGER = "sdlc-factory-records.jsonl"
    RECORDS_LOCK = "sdlc-factory-records.lock"
    RECORDS_LOCK_WAIT = 30.0
    # Every record the ledger vouches for, as globs from the change's folder.
    RECORD_GLOBS = (
        "build/round-*.gate.md",
        "build/land-*.gate.md",
        "build/land-*.build.md",
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........                                                                 [100%]
    8 passed, 135 deselected in 16.82s

### Call 28

Command:
    grep -n "EVIDENCE_NO_RECORD\|wasn't written" plugins/factory/scripts/*.py | head
Exit: 0
Output:
    plugins/factory/scripts/factory.py:6481:    (evidence.EVIDENCE_CITES_NOTHING, "no-evidence"), (evidence.EVIDENCE_NO_RECORD, "no-record"),
    plugins/factory/scripts/evidence.py:562:EVIDENCE_NO_RECORD = "evidence record"
    plugins/factory/scripts/evidence.py:610:        return [f"{where}: its session's {EVIDENCE_NO_RECORD} wasn't written ({why}): {unchecked}"]
    plugins/factory/scripts/evidence.py:613:        return [f"{where}: it has no {EVIDENCE_NO_RECORD}{named}: {unchecked}"]
    plugins/factory/scripts/evidence.py:616:            f"{where}: its {EVIDENCE_NO_RECORD}{named}, isn't one the script wrote: {unchecked}"

### Call 29

Command:
    sed -n 140,165p tests/test_factory_edits.py
Exit: 0
Output:
        (folder / "decision.md").write_text("DECISION: READY\n\nFine.\n", encoding="utf-8")
        land = folder / "reviews" / "land-1"
        land.mkdir(parents=True)
        _, out = _run(capsys, factory.landing.cmd_land_verdicts, root, "008")
        assert out["next"] != "stop", out
        before = factory.watched_texts(folder)
        (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
        assert factory.session_edits(root, folder, "builder", "land-fix", "s-1", before)
        _, out = _run(capsys, factory.landing.cmd_land_verdicts, root, "008")
        assert out["next"] == "stop" and any("decisions.md" in p for p in out["problems"]), out


    @pytest.mark.portable
    def test_a_copy_the_agent_placed_is_never_the_restore_source(tmp_path):
        """A copy is the person's to restore from only when it holds what the record's `WAS:` names:
        one an agent placed under the session's own name, or one left from an earlier stop, is never
        cited, and the stop says the digest to restore to instead."""
        root = _change(tmp_path)
        folder = _folder(root)
        ledger = folder / "decisions.md"

### Call 30

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_edits.py -k "unrecorded or rewrote" 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 0
Output:
            read as "no failed write", so the reply is never judged on run 1's record."""
    E       AssertionError: the script's note is vouched
    E       assert False
    E        +  where False = <function vouched at 0x109506a20>(PosixPath('<tmp>/pytest-of-<user>/pytest-2841/test_an_unrecorded_note_with_a0/repo'), PosixPath('/private/var/folders/77/7hp7d
    E        +    where <function vouched at 0x109506a20> = factory.vouched
    E       AssertionError: assert ('' == '' and False)
    E        +  where '' = read_text(encoding='utf-8')
    E        +    where read_text = PosixPath('<tmp>/pytest-of-<user>/pytest-2841/test_a_note_the_script_rewrote0/repo/.sdlc/work/008-reopen-drafts/runs/unrecorded').read_text
    E        +  and   False = <function vouched at 0x109506a20>(PosixPath('<tmp>/pytest-of-<user>/pytest-2841/test_a_note_the_script_rewrote0/repo'), PosixPath('/private/var/folders/77/7hp7d
    E        +    where <function vouched at 0x109506a20> = factory.vouched
    E       AssertionError: {'change': '008-reopen-drafts', 'task': 'build', 'role': 'builder', 'model': 'opus', ...}
    E       assert (0 == 1)

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py")
    s = p.read_text()
    reps = [
    ("""def _note_unrecorded(root: Path, folder: Path, target: Path, why: str | None) -> None:
        \"\"\"`UNRECORDED` with the reply at `target`'s line dropped, and, when `why` is given, its line
        for this run added, through `_own_folder()` and `_placeholders()`: an OSError's why names a
        path. A note that can't be written is left: a reply with no record is a stop without it.\"\"\"
        path = folder / UNRECORDED
        rel = target.relative_to(folder).as_posix()
        try:
            lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
            lines = [line for line in lines if not line.startswith(f"{rel}: ")]
            if why is not None:
                said = factory._own_folder(f"{rel}: {' '.join(why.split())}", folder.name)
                lines.append(factory._placeholders(said, root))
            if lines or path.is_file():
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("".join(f"{line}\\n" for line in lines), encoding="utf-8", newline="\\n")
        except (OSError, UnicodeDecodeError):
            pass


    def unrecorded(folder: Path, reply: Path) -> str | None:
        \"\"\"Why the latest run of the reply at `reply` has no record (`UNRECORDED`), or None.\"\"\"
        path, rel = folder / UNRECORDED, reply.relative_to(folder).as_posix()
        try:
            lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        except (OSError, UnicodeDecodeError):
            return None
        found = [line.removeprefix(f"{rel}: ") for line in lines if line.startswith(f"{rel}: ")]
        return found[-1] if found else None
    """,
    """def _note_unrecorded(root: Path, folder: Path, target: Path, why: str | None) -> None:
        \"\"\"`UNRECORDED` with the reply at `target`'s line dropped, and, when `why` is given, its line
        for this run added, through `_own_folder()` and `_placeholders()`: an OSError's why names a
        path. Each version is vouched in the records ledger before it is written, and written
        unvouched when the ledger can't take it, since an unvouched note is a stop and silence isn't
        (298 R4). A note that can't be written is left: a reply with no record is a stop without it.\"\"\"
        path = folder / UNRECORDED
        rel = target.relative_to(folder).as_posix()
        try:
            lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
            lines = [line for line in lines if not line.startswith(f"{rel}: ")]
            if why is not None:
                said = factory._own_folder(f"{rel}: {' '.join(why.split())}", folder.name)
                lines.append(factory._placeholders(said, root))
            if lines or path.is_file():
                text = "".join(f"{line}\\n" for line in lines)
                try:
                    factory._vouch(root, folder, path, text)
                except OSError:
                    pass
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8", newline="\\n")
        except (OSError, UnicodeDecodeError):
            pass


    # Why a reply stops when `UNRECORDED` is there and the records ledger doesn't vouch for it.
    UNRECORDED_FORGED = (
        f"{UNRECORDED.as_posix()} isn't a record the script wrote: remove it, then rerun"
    )


    def unrecorded(root: Path, folder: Path, reply: Path) -> str | None:
        \"\"\"Why the latest run of the reply at `reply` has no record (`UNRECORDED`), or None. A note
        the records ledger doesn't vouch for is a stop for every reply: the reply's own line when it
        has one, else `UNRECORDED_FORGED`, so a line deleted by hand never reads as no failed write
        (298 R4). A vouched note reads as it is.\"\"\"
        path, rel = folder / UNRECORDED, reply.relative_to(folder).as_posix()
        if not path.exists():
            return None
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError):
            lines = []
        found = [line.removeprefix(f"{rel}: ") for line in lines if line.startswith(f"{rel}: ")]
        if found:
            return found[-1]
        return None if factory.vouched(root, folder, path) else UNRECORDED_FORGED
    """),
    ("    if (why := unrecorded(folder, reply)) is not None:", "    if (why := unrecorded(root, folder, reply)) is not None:"),
    ("""# (`_note_unrecorded()`). Its run's calls are in no record, so the reply is a stop (280).
    UNRECORDED""", """# (`_note_unrecorded()`). Its run's calls are in no record, so the reply is a stop (280). Each
    # version is vouched in the records ledger, and a note it doesn't vouch for is a stop of its own
    # (`unrecorded()`); `factory.py` watches it through each builder and resolver session (298 R4, R6).
    UNRECORDED"""),
    ("""`runs/unrecorded`, `UNRECORDED`) is never judged on its own lines: its evidence is one problem
    naming the record.""", """`runs/unrecorded`, `UNRECORDED`, vouched in the records ledger, and a note it doesn't vouch for a
    stop for every reply, 298) is never judged on its own lines: its evidence is one problem naming
    the record."""),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a[:80]
        s = s.replace(a, b)
    p.write_text(s)

    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    a = '''# The files no agent may change in its own session: the person's answers, the approved spec, and
    # the record of an edit to either, so a later session can't clear a stop by removing it.
    WATCHED = ("decisions.md", "spec.md", EDITED.as_posix())'''
    b = '''# The files no agent may change in its own session: the person's answers, the approved spec, the
    # record of an edit to either, so a later session can't clear a stop by removing it, and the note
    # of a reply whose evidence record couldn't be written, so a session can't put back a version the
    # ledger vouched before its latest line (`evidence.UNRECORDED`, 298 R6).
    WATCHED = ("decisions.md", "spec.md", EDITED.as_posix(), "runs/unrecorded")'''
    assert s.count(a) == 1
    s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_edits.py 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 0
Output:
    49 passed in 11.35s

### Call 32

Command:
    sed -n 3725,3800p plugins/factory/scripts/landing.py; grep -n "def _land_refused" plugins/factory/scripts/landing.py
Exit: 0
Output:
        if refusal:
            return factory.emit({"refusals": [refusal]}, 1)
        n = factory.land_round(folder)
        if not n:
            return factory.emit({"change": folder.name, "round": None, "next": "pass", "missing": []})
        out = land_verdict(root, folder, cfg, n)
        if record and out["next"] == "stop":
            factory._record_land(root, folder, "stop", out["problems"])
        return factory.emit(out)


    def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:
        """Landing round `n`'s verdicts and the step it takes next, as `land-verdicts` emits them for
        the round under way: the one reading of whether a landing review passed, which
        `resolution_signals()` asks too, `settled` (see `_land_gate_state()`)."""
        path = folder / "reviews" / f"land-{n}"
        resolved = (folder / "runs" / "land-resolved").is_file()
        fixed = factory.land_ask(folder, n) is not None
        rounds, _, run = factory._rounds_at_depth(root, folder, cfg)
    130:def _land_refused(root: Path, folder: Path, out: dict, why: str, plain: str | None = None) -> int:

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text()
    a = '''    plain, raw = stop(second)
        assert "sdlc.py resolve 002 --continue" in plain, "a plain line first"
    '''
    b = '''    plain, raw = stop(second)
        assert "factory.py resolve 002 --continue" in plain, "a plain line first"
        assert "eject 002" in plain and "sdlc.py resolve" not in plain, plain  # 298 R8
    '''
    assert s.count(a) == 1
    s = s.replace(a, b)
    a = '''def _refused_resolution(tmp_path: Path, capsys) -> tuple[Path, Path, Path]:'''
    b = '''@needs_uv
    def test_a_sed_backup_refusal_quotes_each_path(tmp_path, capsys, monkeypatch) -> None:
        """298 R10 (2026-12-05-3): the `rm -- …` a sed backup's refusal suggests quotes each path
        (`shlex.join()`), so a backup named with a space is one word."""
        monkeypatch.setattr(factory.landing, "SED_BACKUPS", (*factory.landing.SED_BACKUPS, " old.bak"))
        root, trees = _conflicting(tmp_path)
        _begin(root, capsys)
        drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
        tree, folder = trees[1], _folder(trees[1])
        _resolving(tree, ["README.md"])
        (tree / "README.md old.bak").write_text("second's one\\ntwo\\nthree\\n", encoding="utf-8")
        code, out = _run(capsys, factory.landing.cmd_resolve, tree, "002", True)
        assert code == 1 and "sed backup" in out["refusals"][0], out
        step = factory.read_land_step((folder / factory.LAND_STEP).read_text(encoding="utf-8"))
        assert any("rm -- 'README.md old.bak')" in p for p in step["problems"]), step


    @needs_uv
    def test_resolve_continue_reads_status_once(tmp_path, capsys, monkeypatch) -> None:
        """298 R12 (2026-11-20-44): `resolve --continue` reads `git status` once, before anything is
        staged, on a refusal that reaches the sed backup check and on a resolution that goes on."""
        calls: list[Path] = []
        real = factory.landing._status_entries

        def counted(root: Path):
            calls.append(root)
            return real(root)

        monkeypatch.setattr(factory.landing, "_status_entries", counted)
        root, trees = _conflicting(tmp_path)
        _begin(root, capsys)
        drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
        tree = trees[1]
        _resolving(tree, ["README.md"])
        backup = tree / "README.md.bak"
        backup.write_text("second's one\\ntwo\\nthree\\n", encoding="utf-8")
        calls.clear()
        code, out = _run(capsys, factory.landing.cmd_resolve, tree, "002", True)
        assert code == 1 and "sed backup" in out["refusals"][0], out
        assert len(calls) == 1, calls
        backup.unlink()
        calls.clear()
        code, out = _run(capsys, factory.landing.cmd_resolve, tree, "002", True)
        assert (code, out["state"]) == (0, "resolved"), out
        assert len(calls) == 1, calls


    def _refused_resolution(tmp_path: Path, capsys) -> tuple[Path, Path, Path]:'''
    assert s.count(a) == 1
    s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "sed_backup_refusal_quotes or reads_status_once or no_rebase_under_way" 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 0
Output:
    E       AssertionError: {'step': 'stop', 'round': 1, 'moves': 0, 'limit': 3, ...}
    E       assert False
    E        +  where False = any(<generator object test_a_sed_backup_refusal_quotes_each_path.<locals>.<genexpr> at 0x10ca27e00>)
    E       AssertionError: [PosixPath('<tmp>/pytest-of-<user>/pytest-2848/test_resolve_cont...278136t8cr0000gn/T/pytest-of-<user>/pytest-2848/test_resolve_continue_reads_st0/host/.claude
    E       assert 3 == 1
    E        +  where 3 = len([PosixPath('<tmp>/pytest-of-<user>/pytest-2848/test_resolve_cont...278136t8cr0000gn/T/pytest-of-<user>/pytest-2848/test_resolve_continue_reads_st0/host/.clau
    2 failed, 1 passed, 216 deselected in 16.39s

### Call 34

Command:
    awk 'NR<=1800 && /^def test_/{name=$0; line=NR} /factory.py resolve 002 --continue" in plain/{print line": "name}' tests/test_train.py
Exit: 0
Output:
    1762: def test_a_train_stop_has_a_plain_line_over_its_raw_text(tmp_path, capsys) -> None:

### Call 35

Command:
    uv run --group dev pytest -q tests/test_train.py -k "plain_line_over_its_raw" 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: a plain line first
    E       assert 'factory.py resolve 002 --continue' in 'the resolution left conflict markers in README.md: remove them in its worktree, then sdlc.py resolve 002 --continue finishes the rebase (or --abort undoes it, for /sdlc:ship 002 by hand
    1 failed, 218 deselected in 15.51s

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    reps = [
    # _stray takes entries
    ("""def _stray(root: Path, records: list[str]) -> list[str] | None:
        \"\"\"The paths a resolution changed in its worktree outside its conflicted files and the
        change's landing `records` (root-relative POSIX paths), from one `_status_entries()` listing:""",
    """def _stray(records: list[str], entries: list[tuple[str, str]]) -> list[str]:
        \"\"\"The paths a resolution changed in its worktree outside its conflicted files and the
        change's landing `records` (root-relative POSIX paths), from `entries`, the one
        `_status_entries()` listing `--continue` reads (298 R12):"""),
    ("""    `REBASE_HEAD`'s own paths (`_replayed()`, `_staged()`). None when git fails.\"\"\"
        entries = _status_entries(root)
        if entries is None:
            return None
        allowed""", """    `REBASE_HEAD`'s own paths (`_replayed()`, `_staged()`).\"\"\"
        allowed"""),
    ("""def _sed_backups(root: Path, stray: list[str], files: list[str]) -> list[str]:
        \"\"\"The `stray` paths that are an in-place sed's backup of one of `files`: untracked, named as
        the file with a `SED_BACKUPS` suffix.\"\"\"
        untracked = {p for xy, p in _status_entries(root) or [] if xy == "??"}""",
    """def _sed_backups(
        stray: list[str], files: list[str], entries: list[tuple[str, str]]
    ) -> list[str]:
        \"\"\"The `stray` paths that are an in-place sed's backup of one of `files`: untracked in
        `entries` (`_status_entries()`, read once by `--continue`), named as the file with a
        `SED_BACKUPS` suffix.\"\"\"
        untracked = {p for xy, p in entries if xy == "??"}"""),
    # one read
    ("""    replayed, staged = _replayed(root), _staged(root)
        if replayed is None or staged is None:
            why = "git couldn't read the index or REBASE_HEAD in the change's worktree"
            return _land_refused(root, folder, {}, why)
    """, """    replayed, staged = _replayed(root), _staged(root)
        if replayed is None or staged is None:
            why = "git couldn't read the index or REBASE_HEAD in the change's worktree"
            return _land_refused(root, folder, {}, why)
        # The worktree's status, read once, before anything is staged: the deletions, the strays and
        # the sed backups below all read this one listing (298 R12, nit 2026-11-20-44).
        entries = _status_entries(root)
        if entries is None:
            return _land_refused(root, folder, {}, "git status failed in the change's worktree")
    """),
    ("""        p for xy, p in _status_entries(root) or []
            if xy == "D " and replayed.get(p, "D") != "D"
    """, """        p for xy, p in entries
            if xy == "D " and replayed.get(p, "D") != "D"
    """),
    ("""    stray = _stray(root, [*records, *moved])
        if stray is None:
            return _land_refused(root, folder, {}, "git status failed in the change's worktree")
        allowed""", """    stray = _stray([*records, *moved], entries)
        allowed"""),
    ("""        backups = _sed_backups(root, stray, [*files, *moved])""",
     """        backups = _sed_backups(stray, [*files, *moved], entries)"""),
    ("""file it edits: delete it in its worktree (rm -- {' '.join(backups)})\"""",
     """file it edits: delete it in its worktree (rm -- {shlex.join(backups)})\""""),
    ("""    if marked:
            plain = (
                f"the resolution left conflict markers in {', '.join(marked)}: remove them in its "
                f"worktree, then sdlc.py resolve {num} --continue finishes the rebase (or --abort "
                f"undoes it, for /sdlc:ship {num} by hand)"
            )
    """, """    if marked:
            plain = f"the resolution left conflict markers in {', '.join(marked)}: remove them in its "
            # In a train, the way on is the factory's own, as its sibling refusals say (298 R8).
            plain += (
                f"worktree, then factory.py resolve {num} --continue, or eject {num} from the train"
                if named is not None
                else f"worktree, then sdlc.py resolve {num} --continue finishes the rebase (or "
                f"--abort undoes it, for /sdlc:ship {num} by hand)"
            )
    """),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a[:90]
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    grep -n "_stray(\|_sed_backups(" plugins/factory/scripts/*.py tests/*.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:1763:def _stray(records: list[str], entries: list[tuple[str, str]]) -> list[str]:
    plugins/factory/scripts/landing.py:1814:def _sed_backups(
    plugins/factory/scripts/landing.py:3513:    is neither side's, staged or not) and the change's landing records (`_stray()`), and that
    plugins/factory/scripts/landing.py:3685:    stray = _stray([*records, *moved], entries)
    plugins/factory/scripts/landing.py:3691:        backups = _sed_backups(stray, [*files, *moved], entries)
    tests/test_defaults.py:324:def test_a_block_the_guide_can_t_place_is_stray() -> None:
    tests/test_land.py:1466:def test_land_commits_the_builds_new_file_and_refuses_a_stray(tmp_path, capsys, monkeypatch):
    tests/test_land.py:3836:def test_a_fix_amends_the_builders_new_files_and_refuses_a_stray(
    tests/test_train.py:1241:    higher number: `_settle_counter()` staged it before `_stray()` reads the status, so the fence
    tests/test_retro.py:823:def _stray(root: Path) -> None:

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    a = """    every staged path is one of those or `REBASE_HEAD`'s own (`_replayed()`, `_staged()`, each
        read once, before anything is staged), then"""
    b = """    every staged path is one of those or `REBASE_HEAD`'s own (`_replayed()`, `_staged()` and the
        worktree's `_status_entries()`, each read once, before anything is staged), then"""
    assert s.count(a) == 1
    s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "sed_backup or reads_status_once or plain_line_over_its_raw or outside_its_files or staged_path or deleted or modify_delete" 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 0
Output:
    20 passed, 199 deselected in 133.85s (0:02:13)

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text()
    reps = [
    ('''def _stages(tree: Path) -> dict[str, list[str]]:
        """Each conflicted path's stage-2 and stage-3 blob ids, as `git ls-files -u` reads them."""
        found: dict[str, list[str]] = {}
        for row in _git(tree, "ls-files", "-u", "-z").split("\\0"):
            if row:
                meta, path = row.split("\\t", 1)
                _, sha, stage = meta.split()
                if stage in ("2", "3"):
                    found.setdefault(path, ["-", "-"])[int(stage) - 2] = sha
        return found
    ''', '''def _stages(tree: Path) -> dict[str, list[str]]:
        """Each conflicted path's stage-2 and stage-3 blob ids, then their modes, as `git ls-files -u`
        reads them (298 R11)."""
        found: dict[str, list[str]] = {}
        for row in _git(tree, "ls-files", "-u", "-z").split("\\0"):
            if row:
                meta, path = row.split("\\t", 1)
                mode, sha, stage = meta.split()
                if stage in ("2", "3"):
                    entry = found.setdefault(path, ["-", "-", "-", "-"])
                    entry[int(stage) - 2], entry[int(stage)] = sha, mode
        return found
    '''),
    ('''    ours, theirs = stages["README.md"]
    ''', '''    ours, theirs = stages["README.md"][:2]
    '''),
    ('''@pytest.mark.portable
    def test_train_run_skips_the_resolver_on_a_replay(tmp_path) -> None:''',
    '''@needs_uv
    def test_conflict_stages_keep_each_sides_mode(tmp_path, capsys) -> None:
        """298 R11 (2026-12-07-17): the train keeps each conflicted path's two stage ids and each
        side's mode, as `git ls-files -u` gives them."""
        root, trees = _conflicting(tmp_path)
        _begin(root, capsys)
        drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
        kept = factory.read_train(root)["changes"][trees[1].name]["conflict"]
        assert kept == _stages(trees[1]), kept
        assert kept["README.md"][2:] == ["100644", "100644"], kept


    @needs_uv
    @pytest.mark.parametrize("how", ["symlink", "mode", "no-modes"])
    def test_a_replay_never_writes_through_a_symlink(tmp_path, capsys, monkeypatch, how) -> None:
        """298 R11: a kept resolution is never replayed over a path that is a symlink in the
        worktree, or whose side's mode is a symlink's (`120000`), or whose kept entry has no modes
        (a train state from before 298): the file the symlink points to is never written."""
        flag = tmp_path / "red"
        flag.write_text("red\\n", encoding="utf-8")
        root, trees = _conflicting(tmp_path, check=_red_while(flag))
        _begin(root, capsys)
        drive_train(factory, root, capsys, resolve=_resolving)
        flag.unlink()
        second = trees[1]
        outside = tmp_path / "outside.txt"
        outside.write_text("not the change's\\n", encoding="utf-8")
        real = factory.landing._conflict_stages

        def stages(tree: Path) -> dict[str, list[str]]:
            kept = real(tree)
            if how == "symlink":
                (tree / "README.md").unlink()
                (tree / "README.md").symlink_to(outside)
            elif how == "mode":
                kept = {p: [*ids[:2], "120000", ids[3]] for p, ids in kept.items()}
            else:
                kept = {p: ids[:2] for p, ids in kept.items()}
            return kept

        monkeypatch.setattr(factory.landing, "_conflict_stages", stages)
        _begin(root, capsys, "person", second.name)
        readings = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "resolve")
        assert readings[-1]["replayed"] is False, readings[-1]
        assert outside.read_text(encoding="utf-8") == "not the change's\\n", "never written through"
        if how != "symlink":
            assert "<<<<<<<" in (second / "README.md").read_text(encoding="utf-8"), "nothing written"


    @pytest.mark.portable
    def test_train_run_skips_the_resolver_on_a_replay(tmp_path) -> None:'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a[:80]
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_train.py -k "conflict_stages_keep or never_writes_through or keeps_its_stages" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Output:
    E       AssertionError: {'README.md': ['872618eb71bebf618938fb752d3678346b22e931', 'c457a53e4f4ebc367750e224d3e6ade3565117c0']}
    E       assert {'README.md':...de3565117c0']} == {'README.md':...4', '100644']}
    E
    E         Differing items:
    E         {'README.md': ['872618eb71bebf618938fb752d3678346b22e931', 'c457a53e4f4ebc367750e224d3e6ade3565117c0']} != {'README.md': ['872618eb71bebf618938fb752d3678346b22e931', 'c457a53e4f4ebc367750e224d3e6ade3565117c0', '100644', '100644']}
    E         Use -v to get more diff
    E       AssertionError: {'README.md': ['872618eb71bebf618938fb752d3678346b22e931', 'c457a53e4f4ebc367750e224d3e6ade3565117c0']}
    E       assert {'README.md':...de3565117c0']} == {'README.md':...4', '100644']}
    E
    E         Differing items:
    E         {'README.md': ['872618eb71bebf618938fb752d3678346b22e931', 'c457a53e4f4ebc367750e224d3e6ade3565117c0']} != {'README.md': ['872618eb71bebf618938fb752d3678346b22e931', 'c457a53e4f4ebc367750e224d3e6ade3565117c0', '100644', '100644']}
    E         Use -v to get more diff
    E           IndexError: list index out of range
    E       AssertionError: {'under_way': True, 'next': 'resolve', 'change': '002-second', 'worktree': '/private/var/folders/77/7hp7dyv131s3j_2781...gn/T/pytest-of-<term>/pytest-2862/popen-gw2/test_a_replay_never_writes_thr0/host/.claude/wor
    E       assert True is False
    E       AssertionError: {'under_way': True, 'next': 'resolve', 'change': '002-second', 'worktree': '/private/var/folders/77/7hp7dyv131s3j_2781...gn/T/pytest-of-<term>/pytest-2862/popen-gw0/test_a_replay_never_writes_thr0/host/.claude/wor
    E       assert True is False
    5 failed in 25.30s

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    reps = [
    ('''def _conflict_stages(root: Path) -> dict[str, list[str]]:
        """Each conflicted path's stage-2 and stage-3 blob ids (`-` for a side that isn't there),
        from `git ls-files -u -z`, read once as the rebase stops."""
        found: dict[str, list[str]] = {}
        for row in (factory._git(root, "ls-files", "-u", "-z") or "").split("\\0"):
            meta, tab, path = row.partition("\\t")
            parts = meta.split()
            if tab and len(parts) == 3 and parts[2] in ("2", "3"):
                found.setdefault(path, ["-", "-"])[int(parts[2]) - 2] = parts[1]
        return found
    ''', '''# A symlink's mode in git's index: a replay never writes over a path that is one (298 R11).
    SYMLINK_MODE = "120000"


    def _conflict_stages(root: Path) -> dict[str, list[str]]:
        """Each conflicted path's `[ours, theirs, ours_mode, theirs_mode]`: its stage-2 and stage-3
        blob ids, then their modes (`-` for a side that isn't there), from `git ls-files -u -z`, read
        once as the rebase stops (298 R11)."""
        found: dict[str, list[str]] = {}
        for row in (factory._git(root, "ls-files", "-u", "-z") or "").split("\\0"):
            meta, tab, path = row.partition("\\t")
            parts = meta.split()
            if tab and len(parts) == 3 and parts[2] in ("2", "3"):
                entry = found.setdefault(path, ["-", "-", "-", "-"])
                entry[int(parts[2]) - 2], entry[int(parts[2])] = parts[1], parts[0]
        return found
    '''),
    ('''    for path, (ours, theirs) in kept.items():
            there''', '''    for path, ids in kept.items():
            ours, theirs = ids[:2]
            there'''),
    ('''    stage-3 ids, every path has both sides (no modify/delete), and every result blob is still in
        the object store. Else nothing is written: True when it was replayed (289 R6)."""''',
    '''    stage-3 ids, every path has both sides (no modify/delete), and every result blob is still in
        the object store; and no path is a symlink, on either side (`SYMLINK_MODE`) or in the
        worktree, nor kept with no modes, as a train state from before 298 is (R11). Else nothing is
        written: True when it was replayed (289 R6)."""'''),
    ('''    for line in text.splitlines()[1:]:
            parts = line.split(" ", 3)
            if len(parts) != 4 or kept.get(parts[3]) != parts[:2] or "-" in parts[:3]:
                return False
            results[parts[3]] = parts[2]
        if set(results) != set(kept):
            return False
    ''', '''    for line in text.splitlines()[1:]:
            parts = line.split(" ", 3)
            if len(parts) != 4 or (kept.get(parts[3]) or [])[:2] != parts[:2] or "-" in parts[:3]:
                return False
            results[parts[3]] = parts[2]
        if set(results) != set(kept):
            return False
        for path, ids in kept.items():
            if len(ids) != 4 or SYMLINK_MODE in ids[2:] or (root / path).is_symlink():
                return False
    '''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a[:80]
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_train.py -k "conflict_stages_keep or never_writes_through or keeps_its_stages or replayed or replay" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Output:
    E           AssertionError: nothing written
    E           assert '<<<<<<<' in "first's one, and second's\ntwo\nthree\n"
    E            +  where "first's one, and second's\ntwo\nthree\n" = read_text(encoding='utf-8')
    E            +    where read_text = (PosixPath('<tmp>/pytest-of-<user>/pytest-2867/popen-gw3/test_a_replay_never_writes_thr0/host/.claude/worktrees/002-second') / 'README.md').read_text
    E           AssertionError: nothing written
    E           assert '<<<<<<<' in "first's one, and second's\ntwo\nthree\n"
    E            +  where "first's one, and second's\ntwo\nthree\n" = read_text(encoding='utf-8')
    E            +    where read_text = (PosixPath('<tmp>/pytest-of-<user>/pytest-2867/popen-gw2/test_a_replay_never_writes_thr1/host/.claude/worktrees/002-second') / 'README.md').read_text
    2 failed, 10 passed in 27.31s

### Call 40

Command:
    grep -n "resolve\|until" tests/train_driver.py | head -30
Exit: 0
Output:
    23:    {"commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
    70:    resolve=None,
    79:    until=None,
    83:    `resolve(tree, files)` writes a resolution, unless the reading says it was `replayed`;
    95:    failure. Stops at `done`, at `stop` (after `--stop`), or once `until(reading)` holds. Returns
    107:        if until is not None and until(out):
    126:                capsys, factory.landing.cmd_resolve, tree, num, False, onto=out["onto"]
    130:        elif nxt == "resolve":
    133:                assert resolve is not None, out
    134:                resolve(tree, out["files"])
    135:            code, done = _run(capsys, factory.landing.cmd_resolve, tree, num, True)

### Call 41

Command:
    git config --global --get rerere.enabled; git config --get-regexp rerere; echo "exit $?"
Exit: 0
Output:
    true
    rerere.enabled true
    exit 0

### Call 42

Command:
    uv run --group dev pytest -q -n 4 tests/test_train.py -k "conflict_stages_keep or never_writes_through or keeps_its_stages or replay" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Output:
    12 passed in 52.76s

### Call 43

Command:
    grep -rn "def test_read_only_command" tests/; grep -rn "makes ugrep\|config" tests/test_train.py | grep -n "read_only\|--config" | head
Exit: 0
Output:
    tests/test_train.py:3312:def test_read_only_command_passes(tmp_path, command) -> None:
    tests/test_train.py:3321:def test_read_only_command(tmp_path, command, named) -> None:
    9:tests/test_train.py:3302:    ("grep --config keep README.md", "--config"),
    10:tests/test_train.py:3303:    ("grep --config=.ugrep keep README.md", "--config=.ugrep"),

### Call 44

Command:
    sed -n 3305,3340p tests/test_train.py
Exit: 0
Output:
    def test_read_only_command(tmp_path, command, named) -> None:
        """185 R5: each rule refuses its case, saying why, the offending text named."""
        (tmp_path / "checkout").mkdir()
        checkout = tmp_path / "checkout"
        (checkout / "README.md").write_text("one\n", encoding="utf-8")
        (checkout / "src").mkdir()
        (tmp_path / "outside").mkdir()
        (tmp_path / "outside" / "secret").write_text("s\n", encoding="utf-8")
        if command.startswith("cat out-link"):
            if not hasattr(os, "symlink"):
                pytest.skip("no symlinks here")
            try:
                (checkout / "out-link").symlink_to(tmp_path / "outside", target_is_directory=True)
            except OSError:
                pytest.skip("this account can't make a symlink")
        why = factory.landing.read_only_command(command, checkout)
        assert why is not None and named in why, (command, why)


    CHECKS_HEAD = "# Checks\n\n> Acceptance checks.\n"

### Call 45

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text()
    a = '''    why = factory.landing.read_only_command(command, checkout)
        assert why is not None and named in why, (command, why)
    '''
    b = '''    why = factory.landing.read_only_command(command, checkout)
        assert why is not None and named in why, (command, why)
        if named == "--config":  # 298 R13 (2026-11-21-26): said of grep, as ugrep, never "makes ugrep"
            assert why == (
                "`--config` makes grep (ugrep) run a program, write a file or read options from one"
            ), why
    '''
    assert s.count(a) == 1
    s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "test_read_only_command and config" 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Output:
    E           AssertionError: `--config` makes ugrep run a program, write a file or read options from one
    E           assert '`--config` m...ions from one' == '`--config` m...ions from one'
    E
    E             - `--config` makes grep (ugrep) run a program, write a file or read options from one
    E             ?                  ------     -

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    a = 'return f"`{word}` makes ugrep run a program, write a file or read options from one"'
    b = 'return f"`{word}` makes grep (ugrep) run a program, write a file or read options from one"'
    assert s.count(a) == 1
    p.write_text(s.replace(a, b))
    EOF
    uv run --group dev ruff check plugins/factory/scripts tests && uv run --group dev ruff format --check plugins/factory/scripts tests && uv run --group dev pytest -q tests/test_train.py -k "test_read_only_command" 2>&1 | tail -2
Exit: 1
Output:
    2040 |     vouched first, read only while the records ledger vouches for it, 298 R3).
    2041 |     An untracked path it listed, or any with no vouched list, is a stray, not the builder's: refused,
         |                                                                                                     ^
    2042 |     named, nothing amended (252). With nothing changed, it goes on only when the
    2043 |     builder's report answers `FIX: ALREADY MADE` with its evidence (`_not_already_made()`), and
         |

    E501 Line too long (129 > 100)
        --> plugins/factory/scripts/landing.py:3527:101
         |
    3525 |     is neither side's, staged or not) and the change's landing records (`_stray()`), and that
    3526 |     every staged path is one of those or `REBASE_HEAD`'s own (`_replayed()`, `_staged()` and the
    3527 |     worktree's `_status_entries()`, each read once, before anything is staged), then, in a train that kept the stages, writes the
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    3528 |     vouched `LAND_RESOLUTION` (`_write_resolution()`), then `runs/land-resolved`, stages the
    3529 |     files, the marker, the agent's reply and the other records (`RESOLVE_RECORDS`), and
         |

    Found 5 errors.
    1 unsafe fix available with `--fix --unsafe-fixes`.

### Call 47

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, pairs):
        p = Path(path); s = p.read_text()
        for a, b in pairs:
            assert s.count(a) == 1, (path, a[:60]); s = s.replace(a, b)
        p.write_text(s)
    rep("plugins/factory/scripts/evidence.py", [
    ("""            try:
                    factory._vouch(root, folder, path, text)
                except OSError:
                    pass
                path.parent""", """            with contextlib.suppress(OSError):
                    factory._vouch(root, folder, path, text)
                path.parent"""),
    ("import json\nimport re\n", "import contextlib\nimport json\nimport re\n"),
    ])
    rep("plugins/factory/scripts/factory.py", [
    ("""# The records ledger: one JSON line for each version of a gate, build or accept record the script
    # wrote, and of the lists a landing reads as one, `build/land-<k>.untracked` and `runs/unrecorded`
    # (`_vouch()`, 298 R3, R4), in the git common dir beside the train's state and the gate slots, outside
    # every worktree, so an agent editing the change's folder can't vouch for a record it wrote
    # itself.""", """# The records ledger: one JSON line for each version of a gate, build or accept record the script
    # wrote, and of the lists a landing reads as one, `build/land-<k>.untracked` and
    # `runs/unrecorded` (`_vouch()`, 298 R3, R4), in the git common dir beside the train's state and
    # the gate slots, outside every worktree, so an agent editing the change's folder can't vouch for
    # a record it wrote itself."""),
    ])
    rep("plugins/factory/scripts/landing.py", [
    ("""                return f"`{word}` makes grep (ugrep) run a program, write a file or read options from one\"""",
    """                return (
                        f"`{word}` makes grep (ugrep) run a program, write a file or read options "
                        f"from one"
                    )"""),
    ("""    `--ask` didn't list in `build/land-<round>.untracked` (`_untracked_outside()`, written once,
        vouched first, read only while the records ledger vouches for it, 298 R3).
        An untracked path it listed, or any with no vouched list, is a stray, not the builder's: refused,
        named, nothing amended (252).""", """    `--ask` didn't list in `build/land-<round>.untracked` (`_untracked_outside()`, written once,
        vouched first, read only while the records ledger vouches for it, 298 R3). An untracked path
        it listed, or any with no vouched list, is a stray, not the builder's: refused, named, nothing
        amended (252)."""),
    ("""    worktree's `_status_entries()`, each read once, before anything is staged), then, in a train that kept the stages, writes the
        vouched `LAND_RESOLUTION`""", """    worktree's `_status_entries()`, each read once, before anything is staged), then, in a train
        that kept the stages, writes the vouched `LAND_RESOLUTION`"""),
    ])
    EOF
    uv run --group dev ruff check plugins/factory/scripts tests && uv run --group dev ruff format --check plugins/factory/scripts tests
Exit: 1
Output:
    3981 | # `runs/unrecorded` (`_vouch()`, 298 R3, R4), in the git common dir beside the train's state and
    3982 | # the gate slots, outside every worktree, so an agent editing the change's folder can't vouch for
    3983 | # a record it wrote itself. A record is read as a verdict only while `vouched()`. Lines are never rewritten: a
         |                                                                                                     ^^^^^^^^^^
    3984 | # `train --eject`'s `reset --keep` back to an older version still reads. `sdlc.py gate` appends
    3985 | # the hand gate's line through core's copies (`factory_records.ledger_line()`), pinned to these by
         |

    E501 Line too long (125 > 100)
        --> plugins/factory/scripts/landing.py:3531:101
         |
    3529 |     every staged path is one of those or `REBASE_HEAD`'s own (`_replayed()`, `_staged()` and the
    3530 |     worktree's `_status_entries()`, each read once, before anything is staged), then, in a train
    3531 |     that kept the stages, writes the vouched `LAND_RESOLUTION` (`_write_resolution()`), then `runs/land-resolved`, stages the
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^
    3532 |     files, the marker, the agent's reply and the other records (`RESOLVE_RECORDS`), and
    3533 |     continues, so the rebased commit holds them and the worktree is clean; on a second conflict it
         |

    Found 2 errors.

### Call 48

Command:
    sed -n 3979,3990p plugins/factory/scripts/factory.py; sed -n 3526,3540p plugins/factory/scripts/landing.py
Exit: 0
Output:
    # `tests/test_records_ledger.py`. It guards against a write in a worktree, never one into the git
    # common dir itself.
    RECORDS_LEDGER = "sdlc-factory-records.jsonl"
    RECORDS_LOCK = "sdlc-factory-records.lock"
    RECORDS_LOCK_WAIT = 30.0
        deletion is already staged from the commits), that nothing in the worktree changed outside
        them, the files a modify/delete's deleting commit added or changed (`carried` when their text
        is neither side's, staged or not) and the change's landing records (`_stray()`), and that
        every staged path is one of those or `REBASE_HEAD`'s own (`_replayed()`, `_staged()` and the
        worktree's `_status_entries()`, each read once, before anything is staged), then, in a train
        that kept the stages, writes the vouched `LAND_RESOLUTION` (`_write_resolution()`), then `runs/land-resolved`, stages the
        files, the marker, the agent's reply and the other records (`RESOLVE_RECORDS`), and
        continues, so the rebased commit holds them and the worktree is clean; on a second conflict it
        aborts, which takes the staged marker with it.
        Every git step is this script's: the resolver, or the builder, only edits the files it is
        given. A conflicted register loses, before it is staged, every entry the landing deleted from
        it, whatever the agent kept: the change's `idea:` and `fixes:` entries and the nits it retired,
        each by id (`dropped`). The marker reads `land-<n>`, the round under way, then the files. It is
        a resolved conflict no reviewer has seen until round `n`'s review passes
        (`resolution_signals()`)."""

### Call 49

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, pairs):
        p = Path(path); s = p.read_text()
        for a, b in pairs:
            assert s.count(a) == 1, (path, a[:60]); s = s.replace(a, b)
        p.write_text(s)
    rep("plugins/factory/scripts/factory.py", [("""# a record it wrote itself. A record is read as a verdict only while `vouched()`. Lines are never rewritten: a
    # `train --eject`'s `reset --keep` back to an older version still reads. `sdlc.py gate` appends""",
    """# a record it wrote itself. A record is read as a verdict only while `vouched()`. Lines are never
    # rewritten: a `train --eject`'s `reset --keep` back to an older version still reads. `sdlc.py
    # gate` appends""")])
    rep("plugins/factory/scripts/landing.py", [("""    that kept the stages, writes the vouched `LAND_RESOLUTION` (`_write_resolution()`), then `runs/land-resolved`, stages the
        files, the marker, the agent's reply and the other records (`RESOLVE_RECORDS`), and
        continues,""", """    that kept the stages, writes the vouched `LAND_RESOLUTION` (`_write_resolution()`), then
        `runs/land-resolved`, stages the files, the marker, the agent's reply and the other records
        (`RESOLVE_RECORDS`), and continues,""")])
    EOF
    sed -n 3983,3988p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # a record it wrote itself. A record is read as a verdict only while `vouched()`. Lines are never
    # rewritten: a `train --eject`'s `reset --keep` back to an older version still reads. `sdlc.py
    # gate` appends
    # the hand gate's line through core's copies (`factory_records.ledger_line()`), pinned to these by
    # `tests/test_records_ledger.py`. It guards against a write in a worktree, never one into the git
    # common dir itself.

### Call 50

Command:
    uv run --group dev ruff check plugins/factory/scripts tests && uv run --group dev ruff format --check plugins/factory/scripts tests
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (123 > 100)
        --> plugins/factory/scripts/landing.py:3533:101
         |
    3531 |     that kept the stages, writes the vouched `LAND_RESOLUTION` (`_write_resolution()`), then
    3532 |     `runs/land-resolved`, stages the files, the marker, the agent's reply and the other records
    3533 |     (`RESOLVE_RECORDS`), and continues, so the rebased commit holds them and the worktree is clean; on a second conflict it
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^
    3534 |     aborts, which takes the staged marker with it.
    3535 |     Every git step is this script's: the resolver, or the builder, only edits the files it is
         |

    Found 1 error.

### Call 51

Command:
    uv run --group dev ruff check plugins/factory/scripts tests && uv run --group dev ruff format --check plugins/factory/scripts tests
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    unformatted: File would be reformatted
        --> plugins/factory/scripts/landing.py:1817:18
         |
    1816 |
         - def _sed_backups(
         -     stray: list[str], files: list[str], entries: list[tuple[str, str]]
         - ) -> list[str]:
    1817 + def _sed_backups(stray: list[str], files: list[str], entries: list[tuple[str, str]]) -> list[str]:
    1818 |     """The `stray` paths that are an in-place sed's backup of one of `files`: untracked in
         |

    1 file would be reformatted, 144 files already formatted

### Call 52

Command:
    uv run --group dev ruff format plugins/factory/scripts/landing.py && uv run --group dev ruff check plugins/factory/scripts tests && uv run --group dev ruff format --check plugins/factory/scripts tests
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file reformatted
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    145 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 53

Command:
    git diff --stat && git diff plugins/factory/scripts/landing.py | grep -c "^[-+]"
Exit: 0
Output:
     plugins/factory/scripts/evidence.py |  44 ++++++++---
     plugins/factory/scripts/factory.py  |  25 ++++---
     plugins/factory/scripts/landing.py  | 144 +++++++++++++++++++++++-------------
     tests/test_evidence_record.py       |  41 ++++++++++
     tests/test_factory_edits.py         |  23 ++++++
     tests/test_land.py                  | 104 ++++++++++++++++++++++++++
     tests/test_train.py                 | 114 ++++++++++++++++++++++++++--
     7 files changed, 419 insertions(+), 76 deletions(-)
    146

### Call 54

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, pairs):
        p = Path(path); s = p.read_text()
        for a, b in pairs:
            assert s.count(a) == 1, (path, a[:60]); s = s.replace(a, b)
        p.write_text(s)
    rep("plugins/factory/README.md", [
    ("""  runs/edited.md                EDITED: decisions.md or spec.md, then BY: the role, task and""",
     """  build/land-<n>.untracked      the untracked paths outside the folder as a fix at landing
                                    opened round land-<n>, so the fix's own new files are told from
                                    strays; read only while the records ledger vouches for it
      runs/unrecorded               <reply>: <why> for each reply whose session's evidence record
                                    couldn't be written, its stop; read only while the records
                                    ledger vouches for it, and one it doesn't is a stop for every
                                    reply
      runs/edited.md                EDITED: decisions.md, spec.md or runs/unrecorded, then BY: the
                                    role, task and"""),
    ])
    EOF
    sed -n 545,565p plugins/factory/README.md
Exit: 0
Output:
      runs/held.md                  HELD: the changes a hold waits on, then SINCE: when; written
                                    by hold, read by status and the board at plan or design
      build/land-<n>.untracked      the untracked paths outside the folder as a fix at landing
                                    opened round land-<n>, so the fix's own new files are told from
                                    strays; read only while the records ledger vouches for it
      runs/unrecorded               <reply>: <why> for each reply whose session's evidence record
                                    couldn't be written, its stop; read only while the records
                                    ledger vouches for it, and one it doesn't is a stop for every
                                    reply
      runs/edited.md                EDITED: decisions.md, spec.md or runs/unrecorded, then BY: the
                                    role, task and
                                    session, WAS: its hash before and COPY: the copy of it as it was,
                                    runs/<name>.<session>.before, offered only while it still holds
                                    WAS: a builder or resolver session changed a file that is yours
                                    or the script's alone, and the run stops until you restore it and
                                    remove the record; vouched as a gate record is. The files are
                                    compared before and after each session, which is no sandbox: a
                                    process the agent left running can write after the second look
      reviews/round-<N>/<role>.md   each opens VERDICT: PASS or VERDICT: CHANGES, then - CHANGE: lines
      reviews/round-<N>/verified.md - KEPT: and - DROPPED: lines, one per change asked for, by its id

### Call 55

Command:
    uv run --group dev pytest -q -n auto tests/test_land.py tests/test_train.py tests/test_evidence_record.py tests/test_factory_edits.py tests/test_modules.py tests/test_records_ledger.py 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 27%]
    ........................................................................ [ 41%]
    ........................................................................ [ 55%]
    ........................................................................ [ 69%]
    ........................................................................ [ 83%]
    ........................................................................ [ 97%]
    ......s.....                                                             [100%]
    515 passed, 1 skipped in 230.10s (0:03:50)

### Call 56

Command:
    uv run --group dev pytest -q -m portable tests/test_land.py tests/test_train.py 2>&1 | tail -2
Exit: 0
Output:
    .................................                                        [100%]
    104 passed, 1 skipped, 261 deselected in 13.88s

### Call 57

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 298 2>&1 | tail -25
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/298-landing-hardening/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 58

Command:
    cat check.sh | head -30
Exit: 0
Output:
    #!/usr/bin/env bash
    # Everything that says whether this plugin is correct. Fail-fast: a step that fails stops the rest,
    # so a green finish means every step ran and passed.
    set -euo pipefail
    cd "$(dirname "$0")"

    uv run --quiet --group dev ruff check .
    uv run --quiet --group dev ruff format --check .
    # No tolerance for pytest's exit 5 ("no tests collected"): discovery breaking is a red gate. The
    # tests run across the cores (pytest-xdist), which keeps pytest's exit codes: as many workers as
    # the share of the machine a gate gives in `SDLC_CPUS`, else one per core. The summary's `skipped`
    # count is expected: the pairs of board states that can't overlap, and the `browser` tests on a
    # machine without Chromium (docs/CONTRIBUTING.md, *The gate*). `pytest -rs` names each reason.
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}"
    # The sdlc plugin and the marketplace live in one folder here, so one validate covers both. The
    # optional factory is a plugin of its own.
    claude plugin validate --strict .
    claude plugin validate --strict plugins/factory

### Call 59

Command:
    grep -n "RECOVER_PATHS_MAX" plugins/factory/scripts/landing.py && git status --short
Exit: 0
Output:
    419:RECOVER_PATHS_MAX = 256
    426:    the brace lists would name more than `RECOVER_PATHS_MAX` paths, so the subject covers nothing
    455:            if len(out) + len(todo) > RECOVER_PATHS_MAX:
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M tests/test_evidence_record.py
     M tests/test_factory_edits.py
     M tests/test_land.py
     M tests/test_train.py
    ?? .sdlc/work/298-landing-hardening/

### Call 60

Command:
    uv run --group dev pytest -q -m portable tests/test_land.py tests/test_train.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......................s................................................. [ 68%]
    .................................                                        [100%]
    104 passed, 1 skipped, 261 deselected in 59.00s

### Call 61

Command:
    uv run --group dev pytest -q -n auto tests/test_land.py tests/test_train.py tests/test_evidence_record.py tests/test_factory_edits.py tests/test_modules.py tests/test_records_ledger.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 13%]
    ........................................................................ [ 27%]
    ........................................................................ [ 41%]
    ........................................................................ [ 55%]
    ........................................................................ [ 69%]
    ........................................................................ [ 83%]
    ........................................................................ [ 97%]
    ........s...                                                             [100%]
    515 passed, 1 skipped in 396.05s (0:06:36)

### Call 62

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    379 files already formatted

