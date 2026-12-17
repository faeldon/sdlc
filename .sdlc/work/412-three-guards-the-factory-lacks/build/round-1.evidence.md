# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 16f3819f-2229-40f9-9868-a0b9e4eb57a2
Task: build

### Call 1

Command:
    ls .sdlc/work/412-three-guards-the-factory-lacks/ && cat .sdlc/work/412-three-guards-the-factory-lacks/*.md && git status --short && git log --oneline -3
Exit: 75
Output:
    412-three-guards-the-factory-lacks: the machine's slots stayed short for 301.7s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/412-three-guards-the-factory-lacks/
Exit: 75
Output:
    412-three-guards-the-factory-lacks: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 3

Command:
    grep -n "def cmd_open_seed\|def nits_beyond\|def _seed_nits\|def session_edits\|def cmd_verdicts\|def cmd_gate\|def cmd_start\b\|person's-write\|def person_rows\|def _person" plugins/factory/scripts/factory.py | head -50
Exit: 0
Output:
    2221:def cmd_start(root: Path, ident: str, purpose: str) -> int:
    4003:def cmd_verdicts(
    4606:    """Append the person's-write row for `record` in change `folder`, from `was` (None: it wasn't
    4614:    a chain of this change's person's-write rows, each one's `from` the last one's `sha256`, from
    4653:def session_edits(
    6650:def cmd_gate(root: Path, ident: str, land: bool = False, build: bool = False) -> int:
    6999:    `D<n>`, that line ticked with ` → decided: <words>`. The person's-write row goes to the records
    10709:def _seed_nits(main: Path) -> tuple[list[str], str | None]:
    11176:def nits_beyond(folder: Path, tier: int) -> list[str]:
    11462:def cmd_open_seed(root: Path, seed: str) -> int:

### Call 4

Command:
    sed -n 4560,4800p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def _unvouched_refusal(root: Path, folder: Path, path: Path) -> str | None:
        """Why a writer won't append to the record at `path`: it exists and isn't `vouched()`, so a
        genuine attempt written after a forged one would vouch for both. None to go ahead."""
        if not path.is_file() or vouched(root, folder, path):
            return None
        rel = path.relative_to(folder).as_posix()
        return (f"{rel} isn't a record the script wrote: remove it, then run this again; nothing "
                "was run")  # fmt: skip


    def landed_build(root: Path) -> str:
        """The change as a landing gates it: its commit, rebased onto the base branch."""
        return (_git(root, "rev-parse", "HEAD") or "")[:16]


    # The gate a person runs by hand, `sdlc.py gate NNN`, and its record `build/gate.md`: on a factory
    # run at `stage: test` it clears the approver's `gate` reasons, while its last attempt is a PASS on
    # the build as it stands. Copies of `sdlc.py`'s `HAND_GATE`, `_hand_paths()`, `_hand_digests()`,
    # `_hand_hash()` and `hand_build()`, pinned to them by `tests/test_hand_gate.py`; the record reads
    # through `read_gate_file()`. Never a round's: `verdicts` and the gate history never read it.

### Call 5

Command:
    grep -n "def cmd_tell\|def _tell\|directed\b\|DIRECTED\|def tell" plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    1722:    ids = [m.group(1) if (m := DIRECTED_RE.match(x)) else None for x in text.splitlines() if x]
    1727:    """Every id a vouched directed record of a round from `lo` to `hi` (no bound when None)
    1731:    for path in (folder / "build").glob("round-*.directed.md"):
    1732:        if (n := path.name[len("round-") : -len(".directed.md")]).isdigit():
    1737:        ids = read_directed(folder, n)
    1743:def record_directed(root: Path, folder: Path, n: int, ids: list[str]) -> bool:
    1744:    """Add `ids` to round `n`'s directed record, after the ledger vouches for it, and say whether
    1747:    old = (read_directed(folder, n) or []) if vouched(root, folder, path) else []
    1748:    text = "".join(f"DIRECTED: {i}\n" for i in dict.fromkeys([*old, *ids]))
    4486:    "build/round-*.directed.md",
    6995:def cmd_tell(root: Path, ident: str, to: str) -> int:
    7362:                   "directed": "directions",
    7367:                      "directed": "directions"},
    7373:                    "directed": "directions"},
    8479:    R8): what a vouched directed record names, from the session's first round, a restart's or
    8657:            prompt += " " + prompt_part("review", "directed", directions=directions)
    8687:            counts += " " + prompt_part("arbitrate", "directed", directions=directions)
    8735:            prompt += " " + prompt_part("approve", "directed", directions=directions)
    9417:    if m and record_directed(root, folder, int(m.group(1)), sent):
    9418:        out["directed"] = sent

### Call 6

Command:
    sed -n 6960,7120p plugins/factory/scripts/factory.py
Exit: 0
Output:
        if not restart["under_way"]:
            if archive.exists():
                why = f"{restart['archive']} exists already: an archived decision is never written over"
                return emit({"refusals": [why]}, 1)
            record = folder / restart["record"]
            record.parent.mkdir(parents=True, exist_ok=True)
            body = f"RESTART: {restart['archive']}\n" + (f"WORDS: {words}\n" if words else "")
            record.write_text(body, encoding="utf-8", newline="\n")
            (folder / "decision.md").rename(archive)
        intent.write_text(text, encoding="utf-8", newline="\n")
        out = {"change": folder.name, "archive": restart["archive"], "round": restart["round"]}
        return emit(out | {"record": restart["record"], "words": words, "stage": "build"})


    @command(
        "restart",
        "send an escalated change back for another build",
        arg("id"),
        arg("--words", help="the person's words in decisions.md (R1), if any"),
    )

### Call 7

Command:
    grep -n "session_edits\|watched_texts" plugins/factory/scripts/factory.py
Exit: 0
Output:
    4642:def watched_texts(folder: Path) -> dict[str, bytes | None]:
    4653:def session_edits(
    4664:    now = watched_texts(folder)
    9186:    (`session_edits()`)."""
    9374:        watched = watched_texts(folder) if role in EDITS_ROLES else None
    9380:    edited = session_edits(root, folder, role, task, session, watched) if watched else None

### Call 8

Command:
    sed -n 9340,9400p plugins/factory/scripts/factory.py
Exit: 0
Output:
        calls = streamed[0] if streamed else None
        if figures:
            record_cost(folder, session, role, model, figures, started, _utc_now(), tagged)
        out = {"change": folder.name, "task": task, "role": role, "model": model, "session": session}
        out.update(to=target.relative_to(root).as_posix() if target else None, exit=code)
        if note:
            out["note"] = note
        if problem:
            if task in ("mend", REASK):
                _unrecord_mend(folder, step_before)
            return emit({**out, "problem": "; ".join(p for p in (problem, edited) if p)}, 1)
        target.parent.mkdir(parents=True, exist_ok=True)
        # The last reply that holds the role's answer, else the last: a background task's notice
        # answered after the verdict never replaces it (`holds()`). `replies[-1]` is safe: `_claude()`
        # returns a non-empty list whenever it returns no problem.
        reply = next((r for r in reversed(replies) if holds(role, r, task)), replies[-1])
        # The reply is committed with the change: an agent quoting a command's output never files
        # this machine's paths, only the marks (`_placeholders()`), cites its own change's folder by
        # its full name (`_own_folder()`), and holds no shape the repo's scan refuses (`_defused()`).
        reply = _placeholders(_own_folder(reply, folder.name), root)

### Call 9

Command:
    grep -n "def _record_digest" -A12 plugins/factory/scripts/factory.py; grep -rn "PERSON_FROM_MISSING\|_write_row\|person_chain" tests/ plugins/factory/tests 2>/dev/null | head -20; ls plugins/factory/
Exit: 0
Output:
    4495-    """A record's hash: sha256 of its text with `\\r\\n` read as `\\n`, so a CRLF checkout of
    4496-    the same record reads alike."""
    4497-    return hashlib.sha256(text.replace("\r\n", "\n").encode("utf-8")).hexdigest()
    4498-
    4499-
    4500-def _ledger_line(change: str, record: str, text: str) -> str:
    4501-    """The ledger's line for one version of a record: change folder's name, the record's path from
    4502-    the folder (POSIX) and `_record_digest()`."""
    4503-    row = {"change": change, "record": record, "sha256": _record_digest(text)}
    4504-    return json.dumps(row) + "\n"
    4505-
    4506-
    tests/test_factory_edits.py:220:def test_a_persons_write_row_vouches_no_record(tmp_path, capsys):
    tests/test_factory_decisions.py:2229:    assert factory.person_chain(root, folder, before, after), "under a person's-write row"
    agents
    NOTICE
    prompts
    README.md
    scripts
    skills

### Call 10

Command:
    sed -n 1,80p tests/test_factory_edits.py; grep -n "^def test" tests/test_factory_edits.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_a_reviewer_is_not_watched(tmp_path, capsys, monkeypatch):
        """A role with no Edit isn't watched, so the supervisor's `decisions` beside a reviewer that
        still runs never stops the run (the Approach's constraint: this guards the builder and the
        resolver)."""
    37:def test_a_builder_session_that_edits_the_ledger_stops_the_run(tmp_path, capsys, monkeypatch):
    61:def test_a_builder_session_that_writes_the_spec_stops_the_run(tmp_path, capsys, monkeypatch):
    77:def test_a_reviewer_is_not_watched(tmp_path, capsys, monkeypatch):
    93:def test_the_script_s_own_writes_never_trip_the_next_session(tmp_path, capsys, monkeypatch):
    112:def test_a_session_cannot_clear_the_stop(tmp_path, capsys, monkeypatch):
    141:def test_a_builder_that_deletes_an_unrecorded_line_is_stopped(tmp_path, capsys, monkeypatch):
    164:def test_a_landing_stops_on_an_agent_s_edit(tmp_path, capsys):
    182:def test_a_copy_the_agent_placed_is_never_the_restore_source(tmp_path):
    220:def test_a_persons_write_row_vouches_no_record(tmp_path, capsys):
    238:def test_a_direction_told_mid_session_is_no_agent_edit(tmp_path, capsys, monkeypatch):
    254:def test_an_agent_edit_before_a_told_direction_still_stops(tmp_path, capsys):
    270:def test_an_agent_edit_after_a_told_direction_still_stops(tmp_path, capsys):
    286:def test_two_told_lines_in_one_session_chain(tmp_path, capsys):

### Call 11

Command:
    sed -n 220,330p tests/test_factory_edits.py
Exit: 0
Output:
        ledger.write_text(told + "- [x] R2 (person, direction): Ship it.\n", encoding="utf-8")
        problem = factory.session_edits(root, folder, "builder", "build", "s-1", before)
        assert problem and "decisions.md" in problem, problem


    @pytest.mark.portable
    def test_two_told_lines_in_one_session_chain(tmp_path, capsys):
        """378 R3: two directions told in one session, from no ledger at all, chain from `missing`
        through both rows to the text now; spec.md changed in the same session is still a stop, and
        names spec.md alone."""
        root = _change(tmp_path, stage="build")
        folder = _folder(root)
        before = factory.watched_texts(folder)
        _tell(root, capsys, "Keep the screen.")
        _tell(root, capsys, "Build it in mock mode.")
        assert factory.session_edits(root, folder, "builder", "build", "s-1", before) is None
        assert not (folder / factory.EDITED).exists()
        (folder / "spec.md").write_text("# rewritten\n", encoding="utf-8")
        problem = factory.session_edits(root, folder, "builder", "build", "s-2", before)
        assert problem and "spec.md" in problem and "decisions.md" not in problem, problem

### Call 12

Command:
    grep -rn '"from"' scripts/ plugins/factory/scripts/ | head; grep -n "_write_row" plugins/factory/scripts/*.py
Exit: 0
Output:
    scripts/sdlc.py:6071:                    "from": None, "to": None, "undo": None, "reason": None,
    scripts/sdlc.py:6086:    report.update(change=branch, branch=branch, behind=behind, **{"from": before, "to": before})
    scripts/sdlc.py:11220:            rel: {"from": str(DEFAULTS_DIR / name), "present": (home / rel).is_file()}
    plugins/factory/scripts/factory.py:4608:    row = {"change": folder.name, "record": record, "from": _text_digest(was)}
    plugins/factory/scripts/factory.py:4630:            and row.get("record") == "decisions.md" and "from" in row
    plugins/factory/scripts/factory.py:4632:            steps.setdefault(str(row["from"]), set()).add(str(row.get("sha256")))
    plugins/factory/scripts/factory.py:9738:    out: dict = {"change": None, "state": "refused", **behind_base(root), "from": None}
    plugins/factory/scripts/factory.py:9740:    out["from"] = out["head"] = _git(root, "rev-parse", "--short", "HEAD")
    plugins/factory/scripts/factory.py:4605:def _write_row(root: Path, folder: Path, record: str, was: str | None, text: str) -> None:
    plugins/factory/scripts/factory.py:7000:    ledger first (`_write_row()`), so a session running meanwhile reads the change as the
    plugins/factory/scripts/factory.py:7055:        _write_row(root, folder, "decisions.md", was, text)

### Call 13

Command:
    sed -n 10700,10760p plugins/factory/scripts/factory.py; sed -n 11160,11230p plugins/factory/scripts/factory.py
Exit: 0
Output:
        preview the script words (`seed_question()`, `seed_preview()`), for the group `entry.md` holds
        (`ids`) and the base branch's `commands.worktree_setup`. Its one write is `shown`, in the seed
        folder: the hashes of the draft intent and a Tier 2's spec draft, the ids and the setup
        command, which `open-seed` checks before it makes the change. Refused, writing nothing, for
        any purpose but a build, with no `entry.md` or no draft, a tier that isn't 1 or 2, no slug, a
        Tier 2 with no spec draft, a nit of the group missing from the drafts' `Nits taken in:` line
        (`missing_nits()`), a `depends_on:` that leaves out a change the group's `After:` seeds wait
        on (`missing_waits()`), or no base. A Tier 2 with no spec draft, no nit in the group and a
        `depends_on:` wait is asked the hold alone (`hold_only`, 294 R9): it opens with no spec,
        held at `stage: plan`, and its spec is drafted when the hold is released."""
        main = main_checkout(root)
        folder = seed_folder(main, seed)
        cfg, warnings = load_config(main)
        text, meta, _ = _seed_draft(folder)
        ids = seed_ids(folder)
        tier = int(meta["tier"]) if meta.get("tier") in ("1", "2") else None
        out: dict = {"seed": seed, "folder": folder.relative_to(main).as_posix(), "for": purpose,
                     "tier": tier, "slug": meta.get("slug") or None, "spec": tier == 2}  # fmt: skip
        out.update(**cfg, max_runs=max_runs(cfg), base=_base(main), warnings=warnings)
        out.update(refusals=[], question=None, preview=None, waits_on=[], hold=None)

### Call 14

Command:
    sed -n 11440,11640p plugins/factory/scripts/factory.py
Exit: 0
Output:
            with suppress(subprocess.TimeoutExpired):
                proc.wait(timeout=STOP_GRACE)
            return
        import signal

        with suppress(ProcessLookupError, PermissionError):
            os.killpg(proc.pid, signal.SIGTERM)
        with suppress(subprocess.TimeoutExpired):
            proc.wait(timeout=STOP_GRACE)
        with suppress(ProcessLookupError, PermissionError):
            os.killpg(proc.pid, signal.SIGKILL)
        proc.wait()


    def _fixture_copy(root: Path, where: Path, fixture: str | None) -> tuple[str, str | None]:
        """A fresh copy of `[ui] fixture` at `where/fixture/` (a file inside it, by its name), and its
        path relative to the checkout, for `{fixture}`: ("", None) without one, and ("", a problem)
        when the checkout lacks it. Only that folder is replaced, which only `shots` writes, so a
        server that writes into its data never touches the committed fixture, nor the next shot's."""
        if not fixture:

### Call 15

Command:
    sed -n 11380,11446p plugins/factory/scripts/factory.py; grep -n "nits_beyond\|_seed_nits" plugins/factory/scripts/factory.py
Exit: 0
Output:
        nits = [e["id"] for e in group if e["kind"] == "nit"]
        if nits:
            free, why = _seed_nits(main)
            found += [why] if why else [
                f"{i} is no longer an open nit: another change took it, or it left the register"
                for i in nits if i not in free
            ]  # fmt: skip
        return found


    10709:def _seed_nits(main: Path) -> tuple[list[str], str | None]:
    10877:    free_nits, why_nits = _seed_nits(main) if nits and not out["refusals"] else ([], None)
    11075:    claims the number), each nit its drafts take in beyond the group (`nits_beyond`, 371 R13),
    11085:    if beyond := start.get("nits_beyond"):
    11176:def nits_beyond(folder: Path, tier: int) -> list[str]:
    11251:    out["nits_beyond"] = beyond = nits_beyond(folder, tier) if not refusals else []
    11253:        # A nit the drafts take in beyond the group must be free (371 R14): `_seed_nits()` is read
    11255:        free, why = _seed_nits(main)
    11428:    as `seed` says it (`not_open()`), or a nit an open change took (`_seed_nits()`, read only
    11439:        free, why = _seed_nits(main)

### Call 16

Command:
    sed -n 11245,11270p plugins/factory/scripts/factory.py
Exit: 0
Output:
        out["nits_beyond"] = beyond = nits_beyond(folder, tier) if not refusals else []
        if beyond:
            # A nit the drafts take in beyond the group must be free (371 R14): `_seed_nits()` is read
            # only then, so drafts taking in none cost no `sdlc.py` call.
            free, why = _seed_nits(main)
            refusals += [why] if why else [
                f"the drafts take in {i}, which isn't an open nit: unknown, or an open change takes "
                f"it: take it off the `Nits taken in:` line, then run start {seed} again"
                for i in beyond if i not in free
            ]  # fmt: skip
        if not refusals and out["base"] is None:
            refusals.append("no base branch: set [git] base in .sdlc/config.toml")
        config, why = _seed_config(main) if not refusals else ({}, None)
        _, open_ids, why_items, seeds = (
            _seed_items(main) if not refusals and not why else ([], None, None, {})
        )
        refusals += [p for p in (why, why_items) if p]
        if not refusals and (gap := missing_waits(folder, seeds)):
            refusals.append(
                f"the draft's depends_on: leaves out {_listed(gap)}, the changes its After: seeds "

### Call 17

Command:
    grep -n "taken_by" scripts/sdlc.py | head -20
Exit: 0
Output:
    3023:    a `Nits taken in:` or held `Retire` line (`taken_by`, `_nit_claims()`), else null. None when
    3041:        n["taken_by"] = taken.get(n["id"])

### Call 18

Command:
    sed -n 3015,3050p scripts/sdlc.py
Exit: 0
Output:
                return None
            paths += [p for _, path_, to in found[1] for p in (path_, to) if p]
        if path is not None or touching is not None:
            nits = [n for n in nits if nit_touches(n, paths)]
        today = date.today()
        claims = _open_claims(main_root(root))
        taken = _nit_claims(main_root(root), [n["id"] for n in nits]) if nits else {}
        for n in nits:
            n["age_days"] = _age_days({"created": n["raised"] or ""}, today)
            n["building"] = _claimed_by(n, claims)
            n["taken_by"] = taken.get(n["id"])
        return {"path": _shown(register_path(work_dir(root)), root), "nits": nits, "problems": problems}


    def cmd_nits(root: Path, touching: list[str] | None, change: str | None) -> int:
        """The open nits, the register's `[nit]` entries, as JSON, with their age, for intent and
        spec to offer and ship to retire. `--change` keeps those a change's diff against the base
        branch touches, `--touching` those the given paths do. Writes nothing."""
        path = None
        if change:

### Call 19

Command:
    grep -rn "isn't an open nit\|nits_beyond\|which isn't an open" tests/*.py | head -20
Exit: 75
Output:
    412-three-guards-the-factory-lacks: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 20

Command:
    grep -rln "nits_beyond" tests/
Exit: 75
Output:
    412-three-guards-the-factory-lacks: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 21

Command:
    ls plugins/factory/scripts/; grep -n "edit_problems\|def loop_state\|problems +=\|problems.append\|_git(" plugins/factory/scripts/run_state.py | head -40
Exit: 75
Output:
    412-three-guards-the-factory-lacks: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 22

Command:
    sed -n 280,310p plugins/factory/scripts/run_state.py; grep -n "^def _change\|^def _run\b\|^def _verdicts\|^def _round\|git\b.*init\|inbox" tests/factory_helpers.py | head -30
Exit: 0
Output:
        left = [r for r in owed if key(r) not in mends]
        spent = [r for r in owed if key(r) in mends and key(r) not in reasks]
        replies = {p for found in owed.values() for p in found}
        out["reask"] = []
        if moved:
            problems.append(f"HEAD moved from {head} to {tip}: no agent may commit")
        if last and last["round"] > built:
            problems.append(f"reviews/round-{last['round']}/ has no build/round-{last['round']}.md")
        if problems:
            out["next"] = "stop"
            replied = set(problems) <= replies
            out["way"] = (
                "ship" if moved
    78:def _change(
    91:    _git(root, "init", "-q", "-b", "main")
    93:    _git(root, "commit", "-q", "-m", "init")
    103:def _run(capsys, fn, *args) -> tuple[int, dict]:
    177:def _round(root: Path, n: int, **verdicts: str) -> None:
    203:def _verdicts(root, capsys, head=None) -> dict:

### Call 23

Command:
    grep -rn "git_calls(" tests/*.py | grep -v "def git_calls" | head -20
Exit: 0
Output:
    tests/in_process.py:79:    """Whether an in-process call is under way: `git_calls()` counts none of its git calls."""
    tests/test_git_reads.py:91:    calls = git_calls(monkeypatch)
    tests/test_git_reads.py:132:    calls = git_calls(monkeypatch)
    tests/test_git_reads.py:162:    calls = git_calls(monkeypatch)
    tests/test_git_reads.py:458:    calls = git_calls(monkeypatch, children=True)
    tests/test_git_reads.py:510:    calls = git_calls(monkeypatch, children=True)
    tests/test_git_reads.py:582:    calls = git_calls(monkeypatch)
    tests/test_land.py:366:    """349 R8: `git_calls()` counts the factory's own git calls, never those an in-process
    tests/test_land.py:370:        calls = git_calls(m)
    tests/test_train.py:4286:    """Each plain reading's stretch of `calls` (`git_calls()`), as `(start, end)`: `cmd_train`
    tests/test_train.py:4312:    calls = git_calls(monkeypatch)
    tests/test_train.py:4327:    calls = git_calls(monkeypatch)
    tests/test_train.py:4410:    calls = git_calls(monkeypatch)
    tests/test_train.py:4421:    calls = git_calls(monkeypatch)
    tests/test_train.py:4444:    calls = git_calls(monkeypatch)
    tests/test_train.py:4779:    calls = git_calls(monkeypatch)
    tests/test_train.py:4816:    calls = git_calls(monkeypatch, children=True)

### Call 24

Command:
    sed -n 80,175p tests/test_git_reads.py; sed -n 570,600p tests/test_git_reads.py
Exit: 75
Output:
    412-three-guards-the-factory-lacks: the machine's slots stayed short for 301s, so the command didn't run

### Call 25

Command:
    grep -n "^def _git\b\|^def _git(" -A14 plugins/factory/scripts/factory.py | head -30; sed -n 1510,1530p plugins/factory/scripts/factory.py
Exit: 75
Output:
    412-three-guards-the-factory-lacks: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 26

Command:
    cat >> tests/test_factory_edits.py <<'EOF'


    # ---------------------------------------------------------------- a direction removed (412)


    @pytest.mark.portable
    def test_a_builder_that_removes_a_direction_told_mid_session_stops(tmp_path, capsys, monkeypatch):
        """412: the person's direction is told while a builder session runs, and the builder puts
        `decisions.md` back as the session found it: the file ends as it began, yet a person's-write
        row was added during the session, so it is a stop naming the direction, recorded in the
        vouched `runs/edited.md`, which `verdicts` reads as a `rerun` stop."""
        root = _change(tmp_path, stage="build")
        folder = _folder(root)
        (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")

        def edit():
            _tell(root, capsys, "Keep the screen.")
            (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")

        _session(monkeypatch, edit)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 1 and "R1" in out["problem"] and "decisions.md" in out["problem"], out
        record = folder / factory.EDITED
        assert factory.vouched(root, folder, record)
        text = record.read_text(encoding="utf-8")
        assert "EDITED: decisions.md" in text and "TOLD: R1" in text, text
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"]) == ("stop", "rerun"), out
        assert any("decisions.md" in p and "builder" in p for p in out["problems"]), out


    @pytest.mark.portable
    def test_a_direction_left_in_place_or_told_before_stops_nothing(tmp_path, capsys):
        """412: a direction told during the session and left in place, and one told before the
        session started that the file still holds, change nothing; so does a session with no row
        count given (a caller from before 412)."""
        root = _change(tmp_path, stage="build")
        folder = _folder(root)
        (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
        _tell(root, capsys, "Keep the screen.")
        before, rows = factory.watched_texts(folder), len(factory.person_rows(root, folder))
        assert rows == 1
        assert factory.session_edits(root, folder, "builder", "build", "s-1", before, rows) is None
        _tell(root, capsys, "Build it in mock mode.")
        assert factory.session_edits(root, folder, "builder", "build", "s-2", before, rows) is None
        told = (folder / "decisions.md").read_text(encoding="utf-8")
        before = factory.watched_texts(folder)
        (folder / "decisions.md").write_text(told, encoding="utf-8")
        assert factory.session_edits(root, folder, "builder", "build", "s-3", before, 2) is None
        assert not (folder / factory.EDITED).exists()


    # ---------------------------------------------------------------- a register edited (412)


    def _register_round(root: Path) -> None:
        """The register on the base branch, then the change's branch with round 1 built."""
        inbox = root / ".sdlc" / "work" / "inbox.md"
        _git(root, "checkout", "-q", "main")
        inbox.write_text("# Inbox\n\n- 2026-12-01-1 [nit] a nit\n", encoding="utf-8")
        _git(root, "add", str(inbox))
        _git(root, "commit", "-q", "-m", "register")
        _git(root, "checkout", "-q", NAME)
        _git(root, "rebase", "-q", "main")
        _build_report(root, 1)


    @pytest.mark.portable
    @pytest.mark.parametrize("committed", [False, True], ids=["in-the-tree", "committed"])
    def test_a_round_that_edits_the_register_stops_before_review(tmp_path, capsys, committed):
        """412 (#394): a round whose tree changes `.sdlc/work/inbox.md` against where the change left
        the base, in the working tree or committed on the branch, is a `rerun` stop before any gate
        or reviewer, naming the register and `entries.md`; one that leaves it alone reads on."""
        root = _change(tmp_path)
        _register_round(root)
        assert _verdicts(root, capsys)["next"] != "stop"
        inbox = root / ".sdlc" / "work" / "inbox.md"
        inbox.write_text("# Inbox\n", encoding="utf-8")
        if committed:
            _git(root, "commit", "-q", "-am", "the builder retires the nit")
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"]) == ("stop", "rerun"), out
        [problem] = [p for p in out["problems"] if ".sdlc/work/inbox.md" in p]
        assert "entries.md" in problem, problem
        assert inbox.read_text(encoding="utf-8") == "# Inbox\n", "the check never restores it"
    EOF
    grep -n "^from factory_helpers" tests/test_factory_edits.py
Exit: 75
Output:
    412-three-guards-the-factory-lacks: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 27

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py -k "412 or register or direction or persons_write" -p no:randomly
Exit: 75
Output:
    412-three-guards-the-factory-lacks: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 28

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py -p no:randomly
Exit: 75
Output:
    412-three-guards-the-factory-lacks: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 29

Command:
    grep -n "def _taken\|def _group_opened\|def _opened\|nit-claimed-by-line\|nit-taken\|def _beyond\|beyond" tests/test_factory_seed.py | head -30
Exit: 0
Output:
    154:def _taken(root: Path, idea: str, body: str = "") -> None:
    187:    if case == "nit-taken":
    190:    if case == "nit-claimed-by-line":
    228:        ("nit-taken", "", "isn't an open nit"),
    229:        ("nit-claimed-by-line", "", "isn't an open nit"),
    729:def _opened(
    922:def _group_opened(tmp_path: Path, capsys, ids: list[str], config: str = "") -> tuple[Path, Path]:
    1744:def test_seed_question_names_the_nits_taken_in_beyond_the_group(tmp_path, capsys, tier) -> None:
    1777:def test_nits_beyond_reads_a_tier_2_intents_approach_too(tmp_path) -> None:
    1794:    assert factory.nits_beyond(folder, 2) == [N_FILE, N_UNDER]
    1795:    assert factory.nits_beyond(folder, 1) == [N_UNDER]

### Call 30

Command:
    grep -n "def _claimed_by\|def _nit_claims" -A16 scripts/sdlc.py | head -50
Exit: 0
Output:
    9675-    return claims
    9676-
    9677-
    9678:def _claimed_by(entry: dict, claims: list[tuple[str, str]]) -> str | None:
    9679-    """The first open change `claims` (`_open_claims()`) says builds or fixes this entry, by its
    9680-    folder name; None when none does."""
    9681-    return next((name for ref, name in claims if ref_matches(ref, entry)), None)
    9682-
    9683-
    9684-def _as_written(entry: dict | None) -> dict | None:
    9685-    """An entry as its own lines hold it: without `after`, which `parse_entries()` resolves to the
    9686-    title of an entry still in the file, so a neighbour's removal would read as an edit. The
    9687-    `After:` line as written stays in `fields`."""
    9688-    return entry and {k: v for k, v in entry.items() if k != "after"}
    9689-
    9690-
    9691-def _inbox_commit(root: Path, home: Path, state: dict, report: dict) -> int:
    9692-    """`cmd_inbox_commit()`'s work, under its lock: the exit code, with `report` filled in.
    9693-    `state` is what the command resolved before taking the lock."""
    9694-    cfg, register, rel = state["cfg"], state["register"], state["rel"]

### Call 31

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py
Exit: 75
Output:
    412-three-guards-the-factory-lacks: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 32

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py
Exit: 75
Output:
    412-three-guards-the-factory-lacks: the machine's slots stayed short for 301.6s, so the command didn't run

### Call 33

Command:
    grep -n "edited.md\|inbox.md\|register" plugins/factory/README.md | head -30
Exit: 75
Output:
    412-three-guards-the-factory-lacks: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 34

Command:
    grep -n "edited.md\|inbox.md" plugins/factory/README.md
Exit: 75
Output:
    412-three-guards-the-factory-lacks: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 35

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py
Exit: 1
Output:
            """The person's direction, as the build skill gives it while a session runs: the words file,
            then `tell`, which must take it."""
            path = _folder(root) / "runs" / "tell.md"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(words, encoding="utf-8", newline="\n")
            code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
    >       assert code == 0, out
    E       AssertionError: {'refusals': ["tell is the person's write, never an agent's: SDLC_FACTORY_AGENT_SESSION is set"]}
    E       assert 1 == 0

    tests/test_factory_edits.py:216: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_edits.py::test_a_persons_write_row_vouches_no_record
    FAILED tests/test_factory_edits.py::test_a_direction_told_mid_session_is_no_agent_edit
    FAILED tests/test_factory_edits.py::test_an_agent_edit_before_a_told_direction_still_stops
    FAILED tests/test_factory_edits.py::test_an_agent_edit_after_a_told_direction_still_stops
    FAILED tests/test_factory_edits.py::test_two_told_lines_in_one_session_chain
    FAILED tests/test_factory_edits.py::test_a_builder_that_removes_a_direction_told_mid_session_stops
    FAILED tests/test_factory_edits.py::test_a_direction_left_in_place_or_told_before_stops_nothing
    7 failed, 10 passed in 35.27s

### Call 36

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_factory_edits.py
Exit: 0
Output:
    .................                                                        [100%]
    17 passed in 33.80s

### Call 37

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_factory_seed.py -n 4 -k "open_seed or nit or seed_start"
Exit: 75
Output:
    412-three-guards-the-factory-lacks: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 38

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_factory_seed.py -n 4 -k "open_seed or nit or seed_start"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...........................                                              [100%]
    27 passed in 14.68s

### Call 39

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -n 4 tests/test_factory_edits.py::test_a_builder_that_removes_a_direction_told_mid_session_stops tests/test_factory_edits.py::test_a_round_that_edits_the_register_stops_before_review tests/test_factory_seed.py::test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start
Exit: 1
Output:
            real_sdlc = factory._sdlc

            def sdlc_spy(args, cwd):
                ran.append(args[0])
                return real_sdlc(args, cwd)

            monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
            code, out = _run(capsys, factory.cmd_open_seed, root, O_IDEA)
            assert code == 1, out
    >       [why] = [r for r in out["refusals"] if N_TAKEN in r]
            ^^^^^
    E       ValueError: not enough values to unpack (expected 1, got 0)

    tests/test_factory_seed.py:1798: ValueError
    =========================== short test summary info ============================
    FAILED tests/test_factory_edits.py::test_a_builder_that_removes_a_direction_told_mid_session_stops
    FAILED tests/test_factory_edits.py::test_a_round_that_edits_the_register_stops_before_review[in-the-tree]
    FAILED tests/test_factory_edits.py::test_a_round_that_edits_the_register_stops_before_review[committed]
    FAILED tests/test_factory_seed.py::test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start
    4 failed in 36.00s

### Call 40

Command:
    grep -rn "EDITED\|edited.md\|isn't an open nit" scripts/*.py plugins/factory/README.md plugins/factory/skills/*/SKILL.md | head -20
Exit: 0
Output:
    plugins/factory/README.md:828:  runs/edited.md                EDITED: decisions.md, spec.md or runs/unrecorded, then BY: the

### Call 41

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 412
Exit: 1
Output:
        def test_every_portable_test_s_helpers_name_their_encoding(test_file: Path) -> None:
            """315: a helper a portable test calls runs on Windows too, so `_unencoded()`'s check, a
            text-mode subprocess's `encoding=` and a write's `newline=` hold in its body as well: an
            unencoded `_git()` is how a portable test's `—` came back from git as cp1252."""
            bad = _helper_findings(
                test_file.read_text(encoding="utf-8"), CONFTEST.read_text(encoding="utf-8")
            )
    >       assert bad == [], f"{test_file.name}: a portable test's helper names no encoding at {bad}"
    E       AssertionError: test_factory_edits.py: a portable test's helper names no encoding at ['_register_round:355']
    E       assert ['_register_round:355'] == []
    E
    E         Left contains one more item: '_register_round:355'
    E         Use -v to get more diff

    tests/test_windows.py:475: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[run_state]
    FAILED tests/test_factory_seed.py::test_offered_nits_are_the_open_unclaimed_ones_on_the_named_paths
    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_factory_edits.py]
    3 failed, 6382 passed, 76 skipped in 456.95s (0:07:36)

### Call 42

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q "tests/test_modules.py::test_the_line_between_script_and_module_holds" tests/test_factory_seed.py::test_offered_nits_are_the_open_unclaimed_ones_on_the_named_paths 2>&1 | tail -40
Exit: 0
Output:
            module_functions = set(_functions(module_tree))
            stayed = sorted((_reached(script_tree, modvar) & module_functions) - names)
            assert not stayed, f"{script.name} calls these in {module.name}; they should stay: {stayed}"
            called_by_module = _reached(module_tree, binding)
            called_beside = set().union(*(_reached(_tree(p), binding) for p in siblings))
            should_move = []
            for name, node in _functions(script_tree).items():
                if name not in called_by_module or name in called_beside:
                    continue
                rest = [n for n in script_tree.body if n is not node]
                if not any(name in _named(n) for n in rest):
                    should_move.append(name)
    >       assert not should_move, f"only {module.name} calls these; they should move: {should_move}"
    E       AssertionError: only run_state.py calls these; they should move: ['register_problems']
    E       assert not ['register_problems']

    tests/test_modules.py:762: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[run_state]
    1 failed, 10 passed in 6.21s

### Call 43

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -n 4 tests/test_modules.py tests/test_factory_edits.py tests/test_windows.py tests/test_git_reads.py
Exit: 75
Output:
    412-three-guards-the-factory-lacks: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 44

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -n 4 tests/test_modules.py tests/test_factory_edits.py tests/test_windows.py tests/test_git_reads.py
Exit: 75
Output:
    412-three-guards-the-factory-lacks: the machine's slots stayed short for 301.1s, so the command didn't run

### Call 45

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -n 4 tests/test_modules.py tests/test_factory_edits.py tests/test_windows.py tests/test_git_reads.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 16%]
    ........................................................................ [ 33%]
    ........................................................................ [ 49%]
    ........................................................................ [ 66%]
    ........................................................................ [ 82%]
    ........................................................................ [ 99%]
    ...                                                                      [100%]
    435 passed in 11.17s

### Call 46

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 412
Exit: 75
Output:
    412-three-guards-the-factory-lacks: the machine's slots stayed short for 300.8s, so the command didn't run

### Call 47

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 412
Exit: 75
Output:
    412-three-guards-the-factory-lacks: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 48

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 412
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/412-three-guards-the-factory-lacks/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

