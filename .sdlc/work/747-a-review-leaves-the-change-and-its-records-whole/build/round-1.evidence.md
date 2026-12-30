# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 633c9703-a2d8-472d-a69d-0bde0b995a77
Task: build

### Call 1

Command:
    ls .sdlc/work/747-*/ && cat .sdlc/work/747-*/*.md && git log --oneline -3 && git status --short
Exit: 0
Output:
    ## Problem

    While a factory run is under way, three things can go missing or change without anyone being told.

    **A reviewer's git command can change the change it is reviewing.** Reviewers are told to change
    nothing, and nothing checks that they didn't. On one change a behaviour reviewer ran `git stash` in
    the worktree, though its instructions forbid it. On another, one copied the worktree and ran `git
    checkout <old commit> -- <file>` in the copy. A worktree's `.git` is a file naming the original's git
    folder, so the old file was staged in the real worktree. The landing then refused with `uncommitted
    outside the change's folder`, naming a file nobody had edited, and the train stopped. Had it been
    staged unseen, an old version of the file could have landed. Both reviewers wanted the same thing, to
    run the code from before the change, and nothing tells them how to do that safely.

    `session_edits()` already stops a run when an agent changes a file that is the person's or the
    script's, but only for the builder and the resolver, and only for the files in `WATCHED`.

    **A direction given mid-run can vanish.** `factory.py tell`, which writes the person's direction, and
    `factory.py decisions`, which files the agents' decisions, each read `decisions.md` and write it back
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/747-*/intent.md; ls -R .sdlc/work/747-*/build .sdlc/work/747-*/runs; git log --oneline -3; git status --short
Exit: 0
Output:
    - ~~How does a reviewer get the code from before the change: a command it runs, such as `git archive`
      into its own scratch folder, or a folder the script makes for it?~~ Resolved: a `git archive`
      command it runs, given in its prompt (spec R8, R9).
    - ~~Is a round that had finished before a restart or an upgrade marked the same way as one before a
      rework?~~ Resolved: yes, the same mark (spec R14).
    .sdlc/work/747-a-review-leaves-the-change-and-its-records-whole/build:
    base-shots.md

    .sdlc/work/747-a-review-leaves-the-change-and-its-records-whole/runs:
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    75dc1e74 Close 726-change-pr-and-direct-landing-in-their-own-module
    2fed9a82 A change's pull request and direct landing have a module of their own
    4f682e4c Close 693-defaults-confirmed-not-asked
    ?? .sdlc/work/

### Call 3

Command:
    cat .sdlc/work/747-*/spec.md; echo ======; cat .sdlc/work/747-*/plan.md; echo =====; cat .sdlc/work/747-*/build/base-shots.md; ls .sdlc/work/
Exit: 0
Output:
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
    =====
    SHOT: index-1280x800.png 7a0f2daadaa6f42eb099f367019fb036f35f9a1a19677ebf2c5f7616754bd01e
    SHOT: index-390x844.png e6fb78651f45278f65de7c94f2dbbb1d84b4e261be5956ce407806f0076fae7d
    747-a-review-leaves-the-change-and-its-records-whole

### Call 4

Command:
    wc -l plugins/factory/scripts/*.py plugins/factory/prompts/*.md tests/test_factory_edits.py tests/test_factory_decisions.py tests/test_factory_loop.py tests/test_factory_depth.py tests/test_prompts.py; ls plugins/factory/agents; echo $SDLC_CPUS
Exit: 0
Output:
        3626 tests/test_factory_loop.py
        1327 tests/test_factory_depth.py
        1171 tests/test_prompts.py
       46215 total
    approver.md
    arbiter.md
    autopilot-planner.md
    builder.md
    intent-writer.md
    marshal.md
    resolver.md
    reviewer-behaviour.md
    reviewer-code.md
    reviewer-docs.md
    reviewer-security.md
    reviewer-test.md
    reviewer-ui.md
    reviewer-ux.md
    spec-writer.md
    1

### Call 5

Command:
    grep -n "^def \(cmd_agent\|session_edits\|worktree_tree\|edit_problems\|_live_sessions\|cost_rows\|_vouch\|_records_locked\|_try_lock\|_unlock\|_slot_dir\|cmd_tell\|cmd_decisions\|cmd_answer\|_judge_rounds\|cmd_carry\|agent_findings\|write_findings\|earlier_nits\|panel_reading\|cmd_verdicts\|_task\|prompt_part\|_base\b\|_base(\|_git_z\|_write_row\|vouched\|read_rounds\|answer_round\|_busy\|_session_files\|base_config\|skippable_reviewers\|_claude\)" plugins/factory/scripts/factory.py; grep -n "^EDITS_ROLES\|^WATCHED\|^PROMPT_PARTS\|^REFUSED_UNFLOORED\|^SUPERVISOR_LOCK\|^RECORDS_LOCK" plugins/factory/scripts/factory.py
Exit: 0
Output:
    7200:def _unlock(fd: int) -> None:
    7296:def _busy(root: Path, ident: str) -> Iterator[None]:
    7350:def _session_files(root: Path, folder: Path, row: dict) -> tuple[Path | None, Path | None]:
    7367:def _live_sessions(where: Path, change: str) -> list[dict]:
    9007:def cmd_tell(root: Path, ident: str, to: str, clarified: bool = False) -> int:
    9582:def worktree_tree(root: Path) -> str | None:
    9960:def prompt_part(name: str, key: str, /, **values: object) -> str:
    10385:def _claude(
    10620:def _claude_version() -> tuple[int, ...] | None:
    11557:def cost_rows(folder: Path) -> list[dict]:
    11693:def _task(
    11729:def _task_prompt(
    12380:def cmd_agent(
    3237:REFUSED_UNFLOORED = "the run's light panel lacks the base branch's floor"
    5952:RECORDS_LOCK_WAIT = 30.0
    6123:EDITS_ROLES = ("builder", "resolver")
    6131:WATCHED = (
    9126:SUPERVISOR_LOCK = "sdlc-factory-supervisor.lock"
    9127:SUPERVISOR_LOCK_WAIT = 30.0
    9808:PROMPT_PARTS: dict[str, dict[str, frozenset[str]]] = {

### Call 6

Command:
    sed -n 5940,6330p plugins/factory/scripts/factory.py
Exit: 0
Output:
            return [f"{rel} isn't a record the script wrote: remove it, then rerun"]
        sections: list[dict[str, str]] = []
        for line in path.read_text(encoding="utf-8").splitlines():
            key, _, value = line.partition(": ")
            if key == "EDITED":
                sections.append({"EDITED": value.strip()})
            elif key in ("BY", "WAS", "COPY", "TOLD") and sections:
                sections[-1][key] = value.strip()
        problems = []
        for section in sections:
            name, was, copy = section["EDITED"], section.get("WAS", "missing"), section.get("COPY")
            if told := section.get("TOLD"):
                # The person's words removed in the session they were told in (412): no copy holds them.
                problems.append(
                    f"an agent removed {told} from {name}, the person's words told during its session "
                    f"({section.get('BY', 'unnamed')}): tell them again (the text whose sha256 is WAS "
                    f"{was} held them), then remove {rel} and rerun"
                )
                continue
            try:

### Call 7

Command:
    sed -n 6330,6360p plugins/factory/scripts/factory.py; echo ----; sed -n 9560,9640p plugins/factory/scripts/factory.py; echo ----; sed -n 855,880p plugins/factory/scripts/factory.py
Exit: 0
Output:
        """The `\\0`-separated fields a git listing run with `-z` prints in `root`, read as git printed
        them: never through `_git()`, whose strip takes a first path's leading space (246). None if git
        is absent or the command fails."""
        code, out = _git_call(root, args, "z")
        return [f for f in out.split("\0") if f] if code == 0 else None


    def _utf8_streams() -> None:
        """Write UTF-8 to stdout and stderr whatever the console's code page, which on Windows has no
        `■` or `→`. A stream that can't be reconfigured (a test's capture) is left as it is."""
        for stream in (sys.stdout, sys.stderr):
            with suppress(AttributeError, ValueError, OSError):
                stream.reconfigure(encoding="utf-8")


    def _sh(command: str) -> list[str]:
        """The argv that runs the host's gate, and `[ui]`'s server and screenshots, through `sh -c`
        on every platform, as `sdlc.py` runs a host's commands: `/bin/sh`, and on Windows the `sh` on
        PATH, Git for Windows', never `cmd.exe`. Raises OSError when Windows has none. Copied from
        `sdlc.py`, pinned by a test."""

### Call 8

Command:
    sed -n 12380,12900p plugins/factory/scripts/factory.py
Exit: 0
Output:
        a mend, the spec-writer for a revision or a recheck of its draft, every other agent a fresh
        session, a reask (264) a fresh one never recorded as the role's, so its next step resumes the
        one that did the work. Writes only in the change's folder: the reply, `runs/<agent>.sessions`,
        the run's figures in `runs/costs.jsonl`, and, for a reply that owes evidence
        (`EVIDENCE_ROLES`), its evidence record (`write_evidence_record()`), with the records ledger's
        line. A failed session files no reply, only its figures when it reported any, and is
        reported, never retried; a failed build's, once a round, is resumed by the next build to give
        its report again (`FAILED_BUILDS`, 643). A session the person stopped (`stop`, 629) files no
        reply either: its row is always recorded, marked `stopped`, and a build-loop step at `stage:
        build` leaves the vouched `runs/stopped-by-person.md` (`person_stop()`). A session of a role
        that edits (`EDITS_ROLES`) that changed a `WATCHED` file is a `problem` naming it, its reply
        filed, with the vouched `runs/edited.md` (`session_edits()`). A filed `fix` that was sent the
        round's off-list checks adds their told lines to the vouched `runs/checks-told`
        (`record_told()`, 652 R6), named in `told`. When no reply holds the role's answer, the report a
        builder's or resolver's session wrote to the target itself is filed in the last reply's place,
        through the same passes, and `own_report` says so (`own_report()`, 660)."""
        state, refusal = run_state.loop_state(root, ident, None)
        if refusal:
    ...
    </persisted-output>

### Call 9

Command:
    sed -n 1,200p tests/test_factory_edits.py
Exit: 0
Output:
        assert out["next"] == "stop" and any("decisions.md" in p for p in out["problems"]), out


    @pytest.mark.portable
    def test_a_copy_the_agent_placed_is_never_the_restore_source(tmp_path):
        """A copy is the person's to restore from only when it holds what the record's `WAS:` names:
        one an agent placed under the session's own name, or one left from an earlier stop, is never
        cited, and the stop says the digest to restore to instead."""
        root = _change(tmp_path)
        folder = _folder(root)
        ledger = folder / "decisions.md"
        ledger.write_text(LEDGER, encoding="utf-8")
        ticked = LEDGER.replace("- [ ] D1", "- [x] D1").rstrip("\n") + " → decided: 50\n"
        before = factory.watched_texts(folder)
        (folder / "runs").mkdir()
        for name in ("decisions.md.before", "decisions.md.s-1.before"):
            (folder / "runs" / name).write_text(ticked, encoding="utf-8")
        ledger.write_text(ticked, encoding="utf-8")
        assert factory.session_edits(root, folder, "builder", "fix", "s-1", before)
        copy = folder / "runs" / "decisions.md.s-1.before"

### Call 10

Command:
    sed -n 200,440p tests/test_factory_edits.py; grep -n "^def \|^NAME\|^import\|^from" tests/factory_helpers.py | head -80
Exit: 0
Stages: 0 0
Output:
    251:def _verdicts(root, capsys, head=None) -> dict:
    258:def _record(root, capsys, head: str) -> tuple[int, dict]:
    262:def _head(root: Path) -> str:
    272:def _touch(root: Path, path: str) -> None:
    277:def _report(root: Path, n: int, text: str) -> None:
    287:def _from_main(tmp_path: Path, stage: str = "design") -> tuple[Path, Path]:
    302:def _on_main(root: Path, factory_toml: str) -> None:
    312:def _on_base(root: Path, factory_toml: str) -> None:
    325:def _gate_config(root: Path, command: str, extra: str = "") -> None:
    337:def _gate(root, capsys) -> tuple[int, dict]:
    341:def _fixed(root: Path, n: int = 1) -> None:
    351:def _step(root: Path) -> Path:
    355:def _fields(root: Path) -> dict:
    369:def _escalated(root: Path, rounds: int = 3, decision: str = RECONSIDERED) -> Path:
    379:def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:
    389:def _commit_on_main(root: Path, name: str, text: str) -> None:
    395:def _files(folder: Path) -> dict[str, bytes]:
    418:def _tier1_run(
    433:def _upgraded(root: Path, folder: Path, n: int = 2) -> None:
    490:def _answered_round(root: Path, capsys, monkeypatch, *paths: str) -> Path:

### Call 11

Command:
    sed -n 20,300p tests/factory_helpers.py
Exit: 0
Output:
        folder.mkdir(parents=True, exist_ok=True)
        (folder / f"round-{n}.md").write_text(text, encoding="utf-8")


    # ---------------------------------------------------------------- the supervisor


    def _from_main(tmp_path: Path, stage: str = "design") -> tuple[Path, Path]:
        """A main checkout on `main`, and change 008's own worktree beside it, its folder committed on
        its branch: where the supervisor, a session in the main checkout, finds it."""
        root = _change(tmp_path, stage=stage)
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "008's folder")
        _git(root, "checkout", "-q", "main")
        tree = tmp_path / "wt-008"
        _git(root, "worktree", "add", "-q", str(tree), NAME)
        return root, tree


    # ---------------------------------------------------------------- the [ui] table and its reviewers

### Call 12

Command:
    sed -n 3225,3300p plugins/factory/scripts/factory.py; grep -n "REFUSED_UNFLOORED\|lacking" plugins/factory/scripts/*.py tests/*.py plugins/factory/README.md docs/*.md | head -30
Exit: 0
Stages: 0 0
Output:
            )
        elif not skippable:
            out["why"] = "nothing in this run's light panel is skippable, so it runs whole"
        elif out["skipped"]:
            named = ", ".join(s["role"] for s in out["skipped"])
            out["why"] = f"round {first}'s report skips {named}"
        else:
            out["why"] = f"round {first}'s report skips no reviewer"
        return out


    def _apply_panel(run: dict, reading: dict | None) -> None:
        """Set `run["panel"]` and take its skipped reviewers out of `run["reviewers"]`, in place, at
    plugins/factory/scripts/factory.py:3237:REFUSED_UNFLOORED = "the run's light panel lacks the base branch's floor"
    plugins/factory/scripts/factory.py:3248:    lacks a reviewer of the base branch's floor (`REFUSED_UNFLOORED`) keeps no skip, so a
    plugins/factory/scripts/factory.py:3270:    lacking = [r for r in base["light"]["reviewers"] if r not in before]
    plugins/factory/scripts/factory.py:3274:            REFUSED_UNFLOORED if lacking
    plugins/factory/scripts/factory.py:3284:    if lacking:
    plugins/factory/scripts/factory.py:3286:            f"this run's light panel lacks the base branch's floor ({', '.join(lacking)}), so "
    docs/REFERENCE.md:1248:plugin doesn't read), a template override lacking a heading, frontmatter key or placeholder the

### Call 13

Command:
    grep -n "test_a_change_that_drops_the_base_floor_can_skip_no_reviewer" -r tests; grep -n "def _base_panel" -A30 plugins/factory/scripts/factory.py | head -45; sed -n 1510,1545p plugins/factory/scripts/factory.py
Exit: 0
Output:
        """`start`'s `light` for a change at `tier`: `[light]` as `cfg` resolves it, its `reviewers`
        as `depth()` will expect them and the `skippable` ones (569 R13), which the run's digest
        hashes with the rest of `RUN_KEYS`."""
        return {**cfg["light"], "reviewers": light_reviewers(cfg, tier),
                "skippable": skippable_reviewers(cfg, tier)}  # fmt: skip


    def base_config(root: Path) -> dict:
        """`factory.toml` as the base branch holds it, over the defaults, so a change's own copy never
        sets what its run approves or lightens: `_run_fields()`' reading, and the light panel's floor
        (`panel_reading()`, 569). The defaults with no base branch or no file there."""
        base = _base(root)
        text = (_git(root, "show", f"{base}:{CONFIG_FILE.as_posix()}") if base else None) or ""
        return load_config(root, text=text)[0]


    def change_tier(folder: Path) -> int | None:
        """The tier `intent.md` gives, or None when there is none that reads as a number."""
        path = folder / "intent.md"
        text = path.read_text(encoding="utf-8") if path.is_file() else ""

### Call 14

Command:
    sed -n 980,1110p tests/test_factory_depth.py; sed -n 1,60p tests/test_factory_depth.py
Exit: 0
Output:
        _verdicts,
        _verified,
        factory,
        said_calls,
        sdlc,
    )

    # ---------------------------------------------------------------- depth set by risk


    def test_with_no_sensitive_list_every_run_is_full(tmp_path, capsys) -> None:
        root = _change(tmp_path)
        _touch(root, "src/a.py")
        _build_report(root, 1)
        out = _verdicts(root, capsys)
        assert (out["depth"], out["missing"], out["limit"]) == ("full", [*FULL, "docs"], 3)


    def test_a_diff_touching_no_sensitive_path_runs_light(tmp_path, capsys) -> None:
        root = _change(tmp_path, 1, config=LISTED)

### Call 15

Command:
    grep -n "def _tests_only\|def _panel_round\|^SKIP_BEHAVIOUR" -A16 tests/test_factory_depth.py | head -60; grep -n "base_config" plugins/factory/scripts/*.py
Exit: 0
Output:
    961-    root = _change(tmp_path, tier, stage, config=LISTED)
    962-    _touch(root, "tests/test_a.py")
    963-    return root
    964-
    965-
    966-def test_a_first_report_s_skips_narrow_a_light_run_s_panel(tmp_path, capsys) -> None:
    967-    """569 R3: at Tier 2 with the default config, round 1 skipping `behaviour` expects `code`
    968-    alone, and the round is complete once it replied; its skip of `test`, in no light panel since
    969-    651, is refused."""
    970-    root = _tests_only(tmp_path, 2)
    971-    _panel_round(root, 1, SKIP_BEHAVIOUR, SKIP_TEST)
    972-    out = _verdicts(root, capsys)
    973-    assert (out["depth"], out["missing"], out["reviewers"]) == ("light", ["code"], ["code"])
    974-    assert [s["role"] for s in out["panel"]["skipped"]] == ["behaviour"]
    975-    assert out["panel"]["refused"] == [{"role": "test", "why": factory.REFUSED_ABSENT}]
    plugins/factory/scripts/factory.py:1533:def base_config(root: Path) -> dict:
    plugins/factory/scripts/factory.py:2252:    cfg = base_config(root)
    plugins/factory/scripts/factory.py:3244:    `factory.toml` (`base_config()`), never the change's. `{"skipped", "refused"}` as
    plugins/factory/scripts/factory.py:3268:    base = base_config(root)
    plugins/factory/scripts/factory.py:9950:    skippable = skippable_reviewers(base_config(root), change_tier(folder))

### Call 16

Command:
    sed -n 2240,2260p plugins/factory/scripts/factory.py; sed -n 9940,9956p plugins/factory/scripts/factory.py; grep -n "_run_fields(" plugins/factory/scripts/*.py | head
Exit: 0
Stages: 0 0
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
        # One reviewer since the light depth dropped `test` (651 R9), worded for one or for several.
        which = (
            f"the {skippable[0]} reviewer" if len(skippable) == 1 else f"any of {_listed(skippable)}"
        )
    plugins/factory/scripts/factory.py:1026:    that is the file's text, read in place of this checkout's (`_run_fields()`). The base
    plugins/factory/scripts/factory.py:1535:    sets what its run approves or lightens: `_run_fields()`' reading, and the light panel's floor
    plugins/factory/scripts/factory.py:2243:def _run_fields(
    plugins/factory/scripts/factory.py:2877:                _run_fields(root, tier, folder, fable), check, _sensitive(root, base),
    plugins/factory/scripts/factory.py:15237:        run = run_digest(_run_fields(main, tier, folder, fable), check, sensitive,
    plugins/factory/scripts/holding.py:694:        factory._run_fields(root, tier, folder), factory._base_check(root, base),
    plugins/factory/scripts/holding.py:890:        factory._run_fields(root, tier, folder), factory._base_check(root, base),

### Call 17

Command:
    sed -n 2860,2885p plugins/factory/scripts/factory.py
Exit: 0
Output:
            check = _base_check(root, base)
            deps = depends_ids((folder / "intent.md").read_text(encoding="utf-8"))
            out["waits_on"], warned = holding.waits_on(
                root, base, deps, folder.name, holding.change_texts(folder)
            )
            out["warnings"] += warned
            fresh = (tier, stage) in HOLDS and not (out.get("restart") or out["upgraded"])
            long = build_question(out, check, _sensitive(root, base))
            opening, eye = build_short(out, check)
            if out["waits_on"] and fresh and not out.get(REASK):
                run = run_digest(
                    _run_fields(root, tier, folder, fable), check, _sensitive(root, base),
                    _base_command(root, base, "round_check"),
                )  # fmt: skip
                long, out["hold"] = holding.held_question(
                    long, out["waits_on"], folder.name, seed=False, run=run
                )
                eye += holding.held_lines(out["waits_on"], out["hold"])
            out.update(ask_fields(long, opening, eye, out["hold"]))
            waits = out["waits_on"] if out["hold"] else None

### Call 18

Command:
    uv run --group dev pytest -q tests/test_factory_depth.py -k "loads_no_second_config or drops_the_base_floor" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
        base = base_config(root)
               ^^^^^^^^^^^^^^^^^
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    _args = (PosixPath('<tmp>/pytest-of-<user>/pytest-6138/test_the_panel_reading_loads_n0/repo'),)
    _kwargs = {}

        def loaded(*_args, **_kwargs):
    >       raise AssertionError("panel_reading() loaded the base branch's config a second time")
    E       AssertionError: panel_reading() loaded the base branch's config a second time

    tests/test_factory_depth.py:1062: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_depth.py::test_the_panel_reading_loads_no_second_config
    1 failed, 1 passed, 94 deselected in 1.24s

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old_doc = '''# Why a skip a builder's first report names is refused (569 R4), fixed: the floor's, the joining
    # reviewers', any other reviewer the light panel doesn't hold, and every skip of a run whose own
    # light panel, read from the change's config, lacks a reviewer of the base branch's floor.
    REFUSED_FLOOR = "in [light] reviewers"
    REFUSED_JOINS = "joins by its own rule"
    REFUSED_ABSENT = "not in the light panel"
    REFUSED_UNFLOORED = "the run's light panel lacks the base branch's floor"
    '''
    new_doc = '''# Why a skip a builder's first report names is refused (569 R4), fixed: the floor's, the joining
    # reviewers', and any other reviewer the light panel doesn't hold.
    REFUSED_FLOOR = "in [light] reviewers"
    REFUSED_JOINS = "joins by its own rule"
    REFUSED_ABSENT = "not in the light panel"
    '''
    assert old_doc in s; s = s.replace(old_doc, new_doc)
    old = '''    refused with its fixed why, the floor and what is skippable read from the base branch's
        `factory.toml` (`base_config()`), never the change's. `{"skipped", "refused"}` as
        `{"role", "why"}` lists, `why` the reading's, and `before`, the light panel before any skip
        (`light_reviewers()`), which `depth()`'s `beyond` and a resolved conflict's landing read.
        No record, an unvouched one, an `UNREAD:` one, nothing skippable, or a run whose own panel
        lacks a reviewer of the base branch's floor (`REFUSED_UNFLOORED`) keeps no skip, so a
        change's own `[light] reviewers` never lets its builder empty the panel."""'''
    new = '''    refused with its fixed why, the floor and what is skippable read from `cfg`, whose
        `reviewers` and `[light]` `load_config()` set to the base branch's (`_base_panel()`), never
        the change's, so a change's own `[light] reviewers` never lets its builder empty the panel
        (747 R16). `{"skipped", "refused"}` as `{"role", "why"}` lists, `why` the reading's, and
        `before`, the light panel before any skip (`light_reviewers()`), which `depth()`'s `beyond`
        and a resolved conflict's landing read. No record, an unvouched one, an `UNREAD:` one or
        nothing skippable keeps no skip."""'''
    assert old in s; s = s.replace(old, new)
    old = '''    base = base_config(root)
        floor = set(base["light"]["reviewers"])
        lacking = [r for r in base["light"]["reviewers"] if r not in before]
        skippable = [r for r in skippable_reviewers(base, tier) if r in before]
        for role, why in record["skips"]:
            refused = (
                REFUSED_UNFLOORED if lacking
                else REFUSED_JOINS if role in JOINING
                else REFUSED_FLOOR if role in floor
                else None if role in skippable
                else REFUSED_ABSENT
            )  # fmt: skip
            if refused:
                out["refused"].append({"role": role, "why": refused})
            else:
                out["skipped"].append({"role": role, "why": why})
        if lacking:
            out["why"] = (
                f"this run's light panel lacks the base branch's floor ({', '.join(lacking)}), so "
                "it runs whole"
            )
        elif not skippable:'''
    new = '''    floor = set(cfg["light"]["reviewers"])
        skippable = skippable_reviewers(cfg, tier)
        for role, why in record["skips"]:
            refused = (
                REFUSED_JOINS if role in JOINING
                else REFUSED_FLOOR if role in floor
                else None if role in skippable
                else REFUSED_ABSENT
            )  # fmt: skip
            if refused:
                out["refused"].append({"role": role, "why": refused})
            else:
                out["skipped"].append({"role": role, "why": why})
        if not skippable:'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    sed -n 1533,1540p plugins/factory/scripts/factory.py
    uv run --group dev pytest -q tests/test_factory_depth.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    def base_config(root: Path) -> dict:
        """`factory.toml` as the base branch holds it, over the defaults, so a change's own copy never
        sets what its run approves or lightens: `_run_fields()`' reading, and the light panel's floor
        (`panel_reading()`, 569). The defaults with no base branch or no file there."""
        base = _base(root)
        text = (_git(root, "show", f"{base}:{CONFIG_FILE.as_posix()}") if base else None) or ""
        return load_config(root, text=text)[0]

    ........................................................................ [ 75%]
    ........................                                                 [100%]
    96 passed in 23.61s

### Call 20

Command:
    grep -rn "lacks the base branch's floor\|UNFLOORED" --include=*.md --include=*.py . | grep -v "^./.sdlc/work/747-a-review-leaves-the-change-and-its-records-whole" | head; sed -n 4240,4330p plugins/factory/scripts/factory.py
Exit: 0
Output:
            new_lines.append(f"- [ ] {added[-1]} ({source}, {kind}): {text}\n")
            new_lines += sub_text(options, why)
            # Its reason, last under it (442 R3): `fill()` inserts straight after the line, above it.
            new_lines += [f"  - REASON: {reason}\n"] if reason else []
            if named:
                refused = _supersede_refusal(ledger, named.group(1), added[-1])
                if refused:
                    unmarked.append({"id": added[-1], "supersedes": named.group(1), "why": refused})
                    continue
                entry = next(d for d in ledger if d["id"] == named.group(1))
                entry.update(superseded_by=added[-1], open=False)
                marks[entry["id"]] = f"{run_records.SUPERSEDED}{added[-1]}"
        # Each finding once, by its text, after the decisions (378 R6): never a re-raise, since a
        # finding the person has seen is in the ledger by that text already.
        found = {d["text"] for d in ledger if d["kind"] == "finding"}
        for source, text in raised_findings(folder):
            if text in found:
                continue
            found.add(text)
            added.append(f"D{len(ledger) + 1}")

### Call 21

Command:
    sed -n 4330,4430p plugins/factory/scripts/factory.py
Exit: 0
Output:
        return emit(
            {"change": folder.name, "decisions": ledger, "added": added}
            | {"pending": pending, "assumed": assumed, "superseded": superseded, "unmarked": unmarked}
            | {"settled": settled, "unsettled": unsettled, "bare": bare, "reraised": reraised}
        )


    @command(
        "decisions",
        "the agents' decisions into decisions.md",
        arg("id"),
    )
    def cli_decisions(root: Path, args) -> int:
        return cmd_decisions(root, args.id)


    def reply_path(source: str) -> str | None:
        """The reply a ledger line's `source` names, relative to the change folder: `builder round 3`
        is `build/round-3.md`, `code round 2` is `reviews/round-2/code.md`; None for any other."""
        m = re.fullmatch(r"([a-z-]+) round (\d+)", source)

### Call 22

Command:
    sed -n 9000,9130p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # older reader needs: `until` (null now; a row from before 485 holds `lands:<NNN>` or `said`, and
    # an old `lands:` line still closes on landing) and `points` (empty now). A `set` row gives a line
    # a new rank, check or name, the latest winning per field; a `close` row ends one when the person
    # says so. A line's state is read, never stored (`instruction_state()`), and nothing is rewritten.
    # It records and reminds, and never acts: `start`, the hold and the landing decide the same
    # whatever it holds. Its name and its readers are `run_records`' (`SUPERVISOR_LEDGER`,
    # `read_instructions()`, `instruction_state()`).
    SUPERVISOR_LOCK = "sdlc-factory-supervisor.lock"
    SUPERVISOR_LOCK_WAIT = 30.0
    # Where the instruct skill puts the person's words for `instruct`, with `Write`, in the main
    # checkout, once they said yes to the line as shown (531): an instruction may name no change yet,
    # and `.sdlc/reports/` ignores itself.
    INSTRUCTION_FILE = Path(".sdlc") / "reports" / "instruction.md"
    # And the how-to-check words that skill drafted and the person approved, beside it (485 R4).
    INSTRUCTION_CHECK_FILE = Path(".sdlc") / "reports" / "instruction-check.md"
    # And the short name it drafted and the person approved, one line, beside them (494).
    INSTRUCTION_NAME_FILE = Path(".sdlc") / "reports" / "instruction-name.md"
    # And the person's own words, when `INSTRUCTION_FILE` holds a text they approved as shown (497 R6).
    INSTRUCTION_FROM_FILE = Path(".sdlc") / "reports" / "instruction-from.md"
    INSTRUCTION_RANK_RE = re.compile(r"^[1-9][0-9]*$")

### Call 23

Command:
    grep -n "SUPERVISOR_LOCK" plugins/factory/scripts/*.py plugins/factory/README.md | head; grep -n "def _supervisor_locked" -A25 plugins/factory/scripts/factory.py; sed -n 7150,7215p plugins/factory/scripts/factory.py
Exit: 0
Output:
            import msvcrt

            os.lseek(fd, 0, os.SEEK_SET)
            msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
            return
        import fcntl

        fcntl.flock(fd, fcntl.LOCK_UN)


    def _write_atomic(path: Path, text: str) -> None:
        """Write `text` to `path` through a temp file in its directory and `os.replace()`, so a reader
        never meets it half written."""
        fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".sdlc-factory-tmp-")
        os.close(fd)
        try:
            Path(tmp).write_text(text, encoding="utf-8", newline="\n")
            os.replace(tmp, path)
        except BaseException:
            Path(tmp).unlink(missing_ok=True)

### Call 24

Command:
    grep -n "^def cmd_answer" plugins/factory/scripts/factory.py; sed -n "$(grep -n '^def cmd_answer' plugins/factory/scripts/factory.py | cut -d: -f1),+120p" plugins/factory/scripts/factory.py
Exit: 0
Output:
            lines.append(f"DEPTH: {out['depth']}")
        if out.get("role"):
            lines.append(f"ROLE: {out['role']}")
        lines += [
            f"SKIPPED: {s['role']}: {' '.join(s['why'].split())}"
            for s in (out.get("panel") or {}).get("skipped") or []
        ]
        lines += [
            f"LEFT-OUT: {s['role']}: {' '.join(s['why'].split())}"
            for s in (out.get("panel") or {}).get("left_out") or []
        ]
        lines += early_lines(out.get("stuck") or [], out.get("untestable") or [])
        return "\n".join(line.rstrip() for line in lines) + "\n"


    def _record_step(folder: Path, out: dict) -> None:
        """Write `runs/step.md` for this reading, keeping the record's `SINCE:` while its step and
        round hold, and on a pause (`PAUSES`) the step it paused at, and after a `mend` the role it
        mended (`ROLE:`), where the board places the pause (638)."""
        path = folder / run_records.STEP

### Call 25

Command:
    grep -rn "with no lock\|no lock" plugins/factory/ tests/ docs/ README.md | grep -v "^.sdlc/work" | head -20; grep -rln "as_the_person" tests/conftest.py tests/*.py | head -3; grep -n "def as_the_person" -A12 tests/conftest.py
Exit: 0
Output:
    tests/test_supervisor.py:725:    assert _common(root) == before, "the hook writes nothing and opens no lock"
    tests/test_autopilot.py:2163:    """228 R5: `cmd_answer()` and `cmd_decisions()` rewrite `decisions.md` with no lock, safe
    tests/test_deploy.py:833:    or free, read-only: no lock file is made for an entry whose lock never was; no field is
    tests/test_base_pull.py:276:    """R10: no lock is held across the network."""
    tests/conftest.py
    tests/conftest.py
    tests/test_autopilot.py
    363:def as_the_person(monkeypatch) -> None:
    364-    """A test that runs `tell` as the person, never an agent (426): a factory agent's session sets
    365-    `SDLC_FACTORY_AGENT_SESSION` (`AGENT_SESSION_ENV`), under which `tell` refuses, so a builder
    366-    running the suite would see the person's write refused. Named, never autouse: a test of that
    367-    refusal sets the variable itself and still sees it."""
    368-    monkeypatch.delenv("SDLC_FACTORY_AGENT_SESSION", raising=False)
    369-
    370-
    371-def _factory_scripts() -> list[ModuleType]:
    372-    """Every copy of `factory.py` the test modules loaded by path: those with a
    373-    `COMMAND_SLOTS_FROM`, found as `_scripts_that_read_memory()` finds them."""
    374-    return [s for s in _scripts_that_read_memory() if hasattr(s, "COMMAND_SLOTS_FROM")]
    375-

### Call 26

Command:
    sed -n 2155,2200p tests/test_autopilot.py; grep -rn "FACTORY_SCRIPT\b\|subprocess.run(\[sys.executable\|subprocess.Popen" tests/test_factory_decisions.py tests/factory_helpers.py | head; grep -rn "Popen" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
        roles_run = [a for _, a in steps.ran("agent") if "--role" in a]
        assert len(roles_run) == 6, "each change's three roles were started"
        assert steps.overlaps == [], steps.overlaps


    def test_a_reviewer_s_default_a_later_build_made_lands(tmp_path, capsys, monkeypatch) -> None:
        """218: a reviewer's open default is answered and lands once a builder report of a later
    tests/factory_helpers.py:70:    names `factory.FACTORY_SCRIPT` by its path (`check_line()`), so a test asserting one of the
    tests/factory_helpers.py:74:    monkeypatch.setattr(factory, "FACTORY_SCRIPT", script)
    tests/factory_helpers.py:81:    return prompt.replace(shlex.quote(factory.FACTORY_SCRIPT.as_posix()), "<factory.py>")
    tests/in_process.py:97:_REAL_POPEN = subprocess.Popen
    tests/in_process.py:127:    """`subprocess.Popen`, refusing a script process outside the boundary set (R7): `run`,
    tests/in_process.py:128:    `check_output` and `Popen` itself all start through it."""
    tests/in_process.py:302:    monkeypatch.setattr(subprocess, "Popen", _Guarded)
    tests/conftest.py:21:# call through as given. It replaces `Popen.__init__` on the class, so it reaches every subclass and
    tests/conftest.py:24:_INIT = subprocess.Popen.__init__
    tests/conftest.py:56:    """`Popen.__init__`, giving a bare `git` call with nothing that rules out `posix_spawn` the
    tests/conftest.py:78:    """Wrap `Popen.__init__` on macOS unless `SDLC_TESTS_FORK_GIT=1`, once however often the
    tests/conftest.py:82:    if getattr(subprocess.Popen.__init__, "__wrapped__", None) is None:
    tests/conftest.py:83:        subprocess.Popen.__init__ = _spawn_git

### Call 27

Command:
    sed -n 90,140p tests/in_process.py; sed -n 280,310p tests/in_process.py; grep -rn "in_process.script\|def script\|def child_script\|real_script\|script_process" tests/in_process.py | head
Exit: 0
Stages: 1 0
Output:
            return code, _json(out), err or out

        def _run_group(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
            results = []
            for argv, cwd in group:
                code, out, err = _step(factory, sdlc, main, argv, cwd)
                results.append({"argv": argv, "code": code, "said": err, "out": _json(out)})
            return results

        return _run_one, _run_group


    def in_process(monkeypatch, factory, sdlc) -> None:
        """Turn the in-process mode on for one test: the three stand-ins, and the guard that fails a
        script process started from this process (R7)."""
        monkeypatch.setattr(factory, "_sdlc", sdlc_stand_in(factory, sdlc))
        run_one, run_group = step_stand_ins(factory, sdlc)
        monkeypatch.setattr(factory.train, "_run_one", run_one)
        monkeypatch.setattr(factory.train, "_run_group", run_group)
        monkeypatch.setattr(subprocess, "Popen", _Guarded)

### Call 28

Command:
    grep -rn "real_processes\|REAL_PROCESS_TESTS" tests/conftest.py tests/in_process.py | head -20
Exit: 0
Stages: 0 0
Output:
    tests/in_process.py:10:(`REAL_PROCESS_TESTS`, marked `real_processes`), which keeps real child processes and proves the
    tests/in_process.py:29:# `@pytest.mark.real_processes`, and `test_the_boundary_set_is_named` holds the markers in every
    tests/in_process.py:31:REAL_PROCESS_TESTS = frozenset(
    tests/in_process.py:134:                "mark the test real_processes and add it to REAL_PROCESS_TESTS"

### Call 29

Command:
    sed -n 1,60p tests/in_process.py; grep -rn "_Guarded\|in_process(monkeypatch\|in_process.in_process" tests/conftest.py | head
Exit: 0
Stages: 0 0
Output:
            "test_train.py::test_the_parent_lets_go_when_the_child_says_so",
            "test_train.py::test_a_child_that_never_says_so_is_held_until_it_exits",
            "test_train.py::test_a_parent_that_fails_while_waiting_stops_the_child",
            "test_train.py::test_a_handed_off_close_frees_the_lock_after_its_close_commit",
            "test_train.py::test_a_read_after_a_child_is_gits",
            "test_land.py::test_a_pinned_sdlc_call_stops_the_own_script_handoff",
            "test_land.py::test_a_change_whose_ship_wants_a_new_flag_lands_through_the_factory",
            "test_land.py::test_resolve_needs_onto_or_continue",
            "test_land.py::test_in_process_sdlc_answers_as_the_script_does",
            "test_factory_seed.py::test_seed_runs_through_the_cli_for_one_id_or_several",
            "test_factory_seed.py::test_open_seed_writes_the_approved_intent",
            "test_factory_spike.py::test_spike_check_holds_the_pool_and_writes_no_record",
            "test_factory_spike.py::test_spike_runs_only_git_and_sdlc",
            "test_factory_spike.py::test_spike_runs_through_the_cli",
        }
    )

    # The module-level caches a fresh process starts empty, emptied before each call: `(module,
    # name)`, where the module is `sdlc`, `factory`, or one `sdlc` binds by that attribute (`retro`).
    tests/conftest.py:22:# every reference taken earlier (`in_process._Guarded`). `SDLC_TESTS_FORK_GIT=1` turns it off.

### Call 30

Command:
    grep -rn "sys.executable" tests/*.py | grep -i factory | head -8; head -30 tests/test_factory_decisions.py
Exit: 0
Output:
    import json
    import re
    from pathlib import Path

    import in_process
    import pytest
    from factory_helpers import (
        EVIDENCE,
        FULL,
        LISTED,
        NAME,
        RECONSIDERED,
        UPGRADE_LINE,
        UPGRADE_Q,
        _build_report,
        _change,
        _escalated,
        _fields,
        _gate,
        _gate_config,

### Call 31

Command:
    grep -n "def by_refusal" -A20 plugins/factory/scripts/factory.py; grep -n "def autopilot_running" -A25 plugins/factory/scripts/factory.py; grep -rn "cmd_answer(" tests/*.py | head -5
Exit: 0
Stages: 0 0
Output:
    7488-    try:
    7489-        if Path(said).resolve() != lock.resolve():
    7490-            return False
    7491-        fd = os.open(lock, os.O_RDWR)
    7492-    except OSError:
    7493-        return False
    7494-    try:
    7495-        took = _try_lock(fd)
    7496-        if took:
    7497-            _unlock(fd)
    7498-        return not took
    7499-    finally:
    7500-        os.close(fd)
    7501-
    7502-
    7503-def by_refusal(root: Path, by: str | None) -> str | None:
    7504-    """`BY_AUTOPILOT_REFUSED` for `--by autopilot` outside a live run's children, else None."""
    7505-    return BY_AUTOPILOT_REFUSED if by == "autopilot" and not autopilot_running(root) else None
    tests/test_autopilot.py:97:        ("answer", lambda: factory.cmd_answer(root, "008", "D1", "autopilot")),
    tests/test_autopilot.py:2163:    """228 R5: `cmd_answer()` and `cmd_decisions()` rewrite `decisions.md` with no lock, safe

### Call 32

Command:
    grep -n "def loop_marker" -A12 plugins/factory/scripts/factory.py; grep -n "AUTOPILOT_RUN_ENV =" plugins/factory/scripts/*.py; grep -rn "def running\|def _running\|def as_autopilot\|AUTOPILOT_RUN_LOCK" tests/test_autopilot.py | head -8
Exit: 0
Stages: 0 0
Output:
    7469:def loop_marker(name: str) -> str | None:
    7470-    """A loop's marker as this process was started with it (or, in process, as it is set now)."""
    7471-    return LOOP_MARKERS.get(name) or os.environ.get(name)
    7472-
    7473-
    7474-def loop_env() -> dict[str, str]:
    7475-    """The environment for a loop's own `factory.py` child: this one with the markers this process
    7476-    was started with put back, to which the loop adds its own."""
    7477-    return {**os.environ, **LOOP_MARKERS}
    7478-
    7479-
    7480-def autopilot_running(root: Path) -> bool:
    7481-    """Whether this process is one of a live `autopilot --run`'s children in this repo: the env
    plugins/factory/scripts/factory.py:7447:AUTOPILOT_RUN_ENV = "SDLC_FACTORY_AUTOPILOT_RUN"
    tests/test_autopilot.py:60:        factory.AUTOPILOT_RUN_ENV, str(_common(root) / factory.run_records.AUTOPILOT_RUN_LOCK)
    tests/test_autopilot.py:117:            factory.AUTOPILOT_RUN_ENV, str(_common(root) / factory.run_records.AUTOPILOT_RUN_LOCK)
    tests/test_autopilot.py:126:                str(_common(other) / factory.run_records.AUTOPILOT_RUN_LOCK),
    tests/test_autopilot.py:1497:            factory.AUTOPILOT_RUN_ENV, str(_common(main) / factory.run_records.AUTOPILOT_RUN_LOCK)
    tests/test_autopilot.py:2832:            factory.AUTOPILOT_RUN_ENV, str(_common(root) / factory.run_records.AUTOPILOT_RUN_LOCK)

### Call 33

Command:
    sed -n 40,110p tests/test_autopilot.py; grep -n "def autopilot_answer" -A30 plugins/factory/scripts/factory.py | head -40
Exit: 0
Stages: 0 0
Output:
    4968-    if is_reconsider(entry["source"], entry["kind"], entry["text"]):
    4969-        return None, AUTOPILOT_RECONSIDERS
    4970-    if entry["kind"] == "finding":
    4971-        return None, AUTOPILOT_FINDINGS
    4972-    if entry["text"].startswith(run_records.BEFORE_BUILD_TEXT):
    4973-        # Ticking `done` would say a step nobody ran was run (448 R17).
    4974-        return None, AUTOPILOT_PERSON
    4975-    if not entry["options"]:
    4976-        return None, f"{entry['id']} is blocking with no option recommended: it is the person's"
    4977-    answer = entry["options"][0]["option"]
    4978-    if UPGRADE_ANSWER_RE.match(answer):
    4979-        return None, AUTOPILOT_UPGRADES
    4980-    if MOVE_ANSWER_RE.match(answer):
    4981-        return None, AUTOPILOT_MOVES
    4982-    if REWRITE_OPTION_RE.match(answer):
    4983-        return None, AUTOPILOT_REWRITES
    4984-    return answer, None
    4985-
    4986-
    4987-@memo_call

### Call 34

Command:
    head -20 plugins/factory/scripts/factory.py; time (uv run --group dev python plugins/factory/scripts/factory.py --help >/dev/null)
Exit: 0
Output:
    # /// script
    # requires-python = ">=3.11"
    # dependencies = []
    # ///
    """factory — the mechanical half of the optional sdlc-factory layer.

    The factory's skills hand a change's spec, plan, build and review to agents, inside the change
    loop the `sdlc` plugin runs. This script does what must not be left to a model's reading: which
    change a session is in and whether its stage lets a step start, where `HEAD` was when a run began,
    what verdict each review file holds (`opening()`), which step the loop takes next, and the one
    frontmatter line a step moves.

    It never imports `sdlc.py`. Installed from the marketplace, each plugin is cached on its own, so
    it reads the change folder itself, the same way: frontmatter by line, edited by line, never
    round-tripped (`sdlc.py`'s `stamp_shipped` rule). For `fresh`, `upgrade`, landing and `tune` it
    runs the `sdlc.py` of its own version, beside it (`sdlc_path()`), so ship, base, resolve, upgrade,
    close and core's tune figures keep one implementation. And every run loads `run_records.py`, the
    one reader of a run's records, from beside that `sdlc.py`, through `sdlc_path()`, as it starts
    (495): core reads the records with the same module, so a record is parsed in one place. Without
    ( uv run --group dev python plugins/factory/scripts/factory.py --help > ; )  0.13s user 0.02s system 93% cpu 0.159 total

### Call 35

Command:
    grep -n "cmd_decisions" tests/test_factory_decisions.py | head -5; sed -n "$(grep -n 'cmd_decisions' tests/test_factory_decisions.py | head -1 | cut -d: -f1),+3p" tests/test_factory_decisions.py; grep -n "^def test_" tests/test_factory_decisions.py | head -5; grep -n "^def _\|^[A-Z_]* = " tests/test_factory_decisions.py | head -30
Exit: 0
Output:
    513:def _files(folder: Path):
    523:def _open_by_text(folder: Path) -> dict:
    534:LEDGER_READERS = {
    573:def _under(text: str) -> list[tuple[str, str]]:
    612:def _reasoned_run(root: Path, reasons: bool) -> None:
    649:def _decision(root: Path, *lines: str, head: str = "DECISION: ESCALATE") -> None:
    758:LOG_ID = "- DECISION: [default] Log the draft id? Assuming no.\n"
    797:def _carried(tmp_path: Path, capsys, *lines: str, head: str = "DECISION: READY",
    833:def _sensitive_and_closing(tmp_path: Path, capsys) -> tuple[Path, Path]:
    874:REDACT = "- DECISION: [default] Redact the draft id in the log? Assuming yes, add it.\n"
    877:def _reviewers_default(tmp_path: Path, capsys, *lines: str) -> tuple[Path, Path]:
    934:def _closes_rows(root: Path) -> list[dict]:
    941:def _closing(root: Path, value: str | None) -> Path:
    1109:TAKEN_LEDGER = (
    1123:def _taken(tmp_path: Path) -> Path:
    1170:def _weighed(tmp_path: Path, capsys, stage: str = "test") -> Path:
    1185:def _tree_bytes(root: Path) -> dict[str, bytes]:
    1230:def _answer(root: Path, ident: str, answer: str) -> None:
    1273:def _reviewer_default(tmp_path: Path, capsys) -> Path:
    1343:KEPT = factory.run_records.KEPT_ANSWER

### Call 36

Command:
    sed -n 30,70p tests/test_factory_decisions.py; tail -30 tests/test_factory_decisions.py
Exit: 0
Output:
        assert [u["id"] for u in factory.run_records.unbuilt(folder, ledger)] == got


    def test_an_overturned_builder_default_is_no_longer_followed(tmp_path) -> None:
        """693 R14: `echoes_followed_builder()` and core's copy never count an overturned line as
        followed, whatever its words: a reviewer's default naming it is built only on its own."""
        root, folder = _overturned_fixture(tmp_path)
        path = folder / "decisions.md"
        path.write_text(path.read_text(encoding="utf-8").replace("decided: 100", f"decided: {KEPT}"))
        ledger = {d["id"]: d for d in factory.read_ledger(folder)}
        assert ledger["D3"]["overturned"], "the fixture's D3 is overturned"
        assert not factory.echoes_followed_builder(ledger["D2"], ledger)
        text = path.read_text(encoding="utf-8")
        assert not factory.run_records._echoes_followed_builder("D2", ledger["D2"]["text"], text)
        path.write_text(text.replace("  - OVERTURNED: spec R4 shows 50\n", ""), encoding="utf-8")
        ledger = {d["id"]: d for d in factory.read_ledger(folder)}
        assert factory.echoes_followed_builder(ledger["D2"], ledger), "kept, it is followed"
        assert factory.run_records._echoes_followed_builder(
            "D2", ledger["D2"]["text"], path.read_text(encoding="utf-8")
        )

### Call 37

Command:
    grep -n "^FACTORY_SCRIPT\|FACTORY_SCRIPT =" plugins/factory/scripts/factory.py; grep -n "def needs_uv\|^needs_uv" -A5 tests/factory_helpers.py; grep -n "^import\|^from" tests/test_factory_decisions.py
Exit: 0
Output:
    13146:FACTORY_SCRIPT = Path(__file__).resolve()
    386:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    387-
    388-
    389-def _commit_on_main(root: Path, name: str, text: str) -> None:
    390-    (root / name).write_text(text, encoding="utf-8")
    391-    _git(root, "add", name)
    9:from __future__ import annotations
    11:import json
    12:import re
    13:from pathlib import Path
    15:import in_process
    16:import pytest
    17:from factory_helpers import (

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_decisions.py")
    s = p.read_text()
    s = s.replace("import json\nimport re\nfrom pathlib import Path\n", "import json\nimport os\nimport re\nimport subprocess\nimport sys\nfrom pathlib import Path\n", 1)
    s += '''

    # ---------------------------------------------------------------- the ledger's writers (747)

    DEFAULT_D1 = "- [ ] D1 (builder round 1, default): Page the list at 50? Going ahead with 50.\\n"
    RAISED = "- DECISION: [default] Log the draft id? Assuming no.\\n"
    # How long the test holds the first command between its read and its write, waiting for the
    # second to exit: a second that writes inside the window has exited well within it.
    WINDOW = 5.0


    def _child_env() -> dict[str, str]:
        """This process's environment as the person's shell has it: no agent's session, no loop."""
        env = dict(os.environ)
        for name in (factory.AGENT_SESSION_ENV, factory.AUTOPILOT_RUN_ENV):
            env.pop(name, None)
        return env


    def _words(folder: Path, words: str) -> None:
        (folder / "runs").mkdir(parents=True, exist_ok=True)
        (folder / "runs" / "tell.md").write_text(words, encoding="utf-8", newline="\\n")


    def _in_window(monkeypatch, root: Path, argv: list[str]) -> list[subprocess.Popen]:
        """Stand in for the ledger's write: the first time it is reached, start `argv` as a process of
        its own and wait up to `WINDOW` for it to exit, then write. The started process, once it is."""
        real, started = factory._write_decisions, []

        def write(path: Path, text: str) -> None:
            if not started:
                child = subprocess.Popen(
                    [sys.executable, str(factory.FACTORY_SCRIPT), *argv], cwd=root,
                    env=_child_env(), stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                    encoding="utf-8",
                )  # fmt: skip
                started.append(child)
                try:
                    child.wait(timeout=WINDOW)
                except subprocess.TimeoutExpired:
                    pass
            real(path, text)

        monkeypatch.setattr(factory, "_write_decisions", write)
        return started


    @pytest.mark.usefixtures("as_the_person")
    @pytest.mark.parametrize("pair", ["tell, decisions", "decisions, tell", "answer, decisions"])
    def test_tell_decisions_and_answer_at_once_keep_every_line(tmp_path, capsys, monkeypatch, pair):
        """747 R10: `tell`, `decisions` and `answer` each hold `DECISIONS_LOCK` from their read of
        `decisions.md` to their write. The first of each pair runs here up to the point between its
        read and its write, where the second starts as a process of its own: it waits on the lock
        rather than write inside the window, so `decisions.md` ends holding both commands' lines."""
        root = _change(tmp_path, stage="build")
        folder = root / ".sdlc" / "work" / NAME
        first, second = pair.split(", ")
        if "decisions" in pair:
            _build_report(root, 1, RAISED)
        if first == "answer":
            (folder / "decisions.md").write_text("# Decisions\\n\\n" + DEFAULT_D1, encoding="utf-8")
        if "tell" in pair:
            _words(folder, "Keep the drafts screen.")
        started = _in_window(monkeypatch, root, [second, "008", *(["--to", "direction"] if second == "tell" else [])])
        if first == "tell":
            code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
        elif first == "decisions":
            code, out = _run(capsys, factory.cmd_decisions, root, "008")
        else:
            lock = factory._slot_dir(root) / factory.run_records.AUTOPILOT_RUN_LOCK
            monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV, str(lock))
            with factory.autopilot.autopilot_lock(root):
                code, out = _run(capsys, factory.cmd_answer, root, "008", "D1", "autopilot")
        assert code == 0, out
        [child] = started
        said = child.communicate(timeout=60)
        assert child.returncode == 0, said
        ledger = (folder / "decisions.md").read_text(encoding="utf-8")
        if "tell" in pair:
            assert "- [x] R1 (person, direction): Keep the drafts screen.\\n" in ledger, ledger
            assert not (folder / "runs" / "tell.md").exists()
        if "decisions" in pair:
            assert "(builder round 1, default): Log the draft id? Assuming no." in ledger, ledger
        if first == "answer":
            assert "- [x] D1 (builder round 1, default): Page the list at 50?" in ledger, ledger


    @pytest.mark.usefixtures("as_the_person")
    @pytest.mark.portable
    def test_a_held_decisions_lock_refuses_and_keeps_the_words(tmp_path, capsys, monkeypatch):
        """747 R11: a lock not taken within `DECISIONS_LOCK_WAIT` is a refusal that writes nothing:
        each of the three commands exits 1 with it, `decisions.md` as it was and `runs/tell.md`
        kept for the person to tell again."""
        root = _change(tmp_path, stage="build")
        folder = root / ".sdlc" / "work" / NAME
        _build_report(root, 1, RAISED)
        ledger = folder / "decisions.md"
        ledger.write_text("# Decisions\\n\\n" + DEFAULT_D1, encoding="utf-8")
        _words(folder, "Keep the drafts screen.")
        monkeypatch.setattr(factory, "DECISIONS_LOCK_WAIT", 0.2)
        run_lock = factory._slot_dir(root) / factory.run_records.AUTOPILOT_RUN_LOCK
        monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV, str(run_lock))
        fd = os.open(factory._slot_dir(root) / factory.DECISIONS_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
        try:
            assert factory._try_lock(fd)
            with factory.autopilot.autopilot_lock(root):
                for name, call in (
                    ("tell", lambda: factory.cmd_tell(root, "008", "direction")),
                    ("decisions", lambda: factory.cmd_decisions(root, "008")),
                    ("answer", lambda: factory.cmd_answer(root, "008", "D1", "autopilot")),
                ):
                    code, out = _run(capsys, call)
                    assert code == 1, (name, out)
                    [why] = out["refusals"]
                    assert factory.DECISIONS_LOCK in why, (name, why)
            factory._unlock(fd)
        finally:
            os.close(fd)
        assert ledger.read_text(encoding="utf-8") == "# Decisions\\n\\n" + DEFAULT_D1
        assert (folder / "runs" / "tell.md").read_text(encoding="utf-8") == "Keep the drafts screen."
    '''
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests/test_factory_decisions.py -q; uv run --group dev pytest -q tests/test_factory_decisions.py -k "at_once_keep or held_decisions_lock" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            folder = root / ".sdlc" / "work" / NAME
            _build_report(root, 1, RAISED)
            ledger = folder / "decisions.md"
            ledger.write_text("# Decisions\n\n" + DEFAULT_D1, encoding="utf-8")
            _words(folder, "Keep the drafts screen.")
    >       monkeypatch.setattr(factory, "DECISIONS_LOCK_WAIT", 0.2)
    E       AttributeError: <module 'factory_under_test' from '<path-to-clone>/.claude/worktrees/747-a-review-leaves-the-change-and-its-records-whole/plugins/factory/scripts/factory.py'> has no attribute 'DECISIONS_LOCK_

    tests/test_factory_decisions.py:3928: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_factory_decisions.py::test_tell_decisions_and_answer_at_once_keep_every_line[tell, decisions]
    FAILED tests/test_factory_decisions.py::test_tell_decisions_and_answer_at_once_keep_every_line[decisions, tell]
    FAILED tests/test_factory_decisions.py::test_tell_decisions_and_answer_at_once_keep_every_line[answer, decisions]
    FAILED tests/test_factory_decisions.py::test_a_held_decisions_lock_refuses_and_keeps_the_words
    4 failed, 231 deselected in 0.88s
    [This command modified 1 file you've previously read: tests/test_factory_decisions.py. Call Read before editing.]

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''        path.write_text("".join(lines), encoding="utf-8", newline="\\n")
        pending = [d["id"] for d in ledger if d["kind"] == "blocking" and d["open"]'''
    new = '''        _write_decisions(path, "".join(lines))
        pending = [d["id"] for d in ledger if d["kind"] == "blocking" and d["open"]'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''            lines[i] = f"{body}{run_records.DECIDED_AUTOPILOT}{answer}\\n"
                break
        path.write_text("".join(lines), encoding="utf-8", newline="\\n")'''
    new = '''            lines[i] = f"{body}{run_records.DECIDED_AUTOPILOT}{answer}\\n"
                break
        _write_decisions(path, "".join(lines))'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''        return emit({**out, "refusals": [f"the records ledger couldn't take the write: {e}"]}, 1)
        path.write_text(text, encoding="utf-8", newline="\\n")'''
    new = '''        return emit({**out, "refusals": [f"the records ledger couldn't take the write: {e}"]}, 1)
        _write_decisions(path, text)'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''@command(
        "decisions",
        "the agents' decisions into decisions.md",'''
    new = '''def _write_decisions(path: Path, text: str) -> None:
        """Write `decisions.md`'s new `text`: `tell`'s, `decisions`' and `answer`'s one write, made
        under `_decisions_locked()`."""
        path.write_text(text, encoding="utf-8", newline="\\n")


    @command(
        "decisions",
        "the agents' decisions into decisions.md",'''
    assert s.count(old) == 1; s = s.replace(old, new)
    s = s.replace('''RECORDS_LOCK_WAIT = 30.0
    ''', '''RECORDS_LOCK_WAIT = 30.0
    # The one lock `tell`, `decisions` and `answer` hold from their read of a change's `decisions.md`
    # to their write (747 R10), in the git common dir; never taken while `RECORDS_LOCK` is held.
    DECISIONS_LOCK = "sdlc-factory-decisions.lock"
    DECISIONS_LOCK_WAIT = 30.0
    ''', 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_decisions.py -k "at_once_keep" 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: # Decisions
    E
    E             - [x] R1 (person, direction): Keep the drafts screen.
    E
    E           assert '(builder round 1, default): Log the draft id? Assuming no.' in '# Decisions\n\n- [x] R1 (person, direction): Keep the drafts screen.\n'
    E           AssertionError: # Decisions
    E
    E             - [ ] D1 (builder round 1, default): Log the draft id? Assuming no.
    E
    E           assert '- [x] R1 (person, direction): Keep the drafts screen.\n' in '# Decisions\n\n- [ ] D1 (builder round 1, default): Log the draft id? Assuming no.\n'
    E           AssertionError: # Decisions
    E

### Call 40

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()

    # the lock helper, after _records_locked
    old = '''def _ledger_append_held(where: Path, line: str) -> None:'''
    new = '''@contextmanager
    def _decisions_locked(root: Path) -> Iterator[None]:
        """Hold the exclusive lock on `DECISIONS_LOCK`, waited for up to `DECISIONS_LOCK_WAIT` seconds
        (747 R10): one for every change, since a hold lasts milliseconds. Raises OSError when it
        can't, before anything is read under it."""
        where = _slot_dir(root)
        if where is None:
            raise OSError(f"no git common dir to keep {DECISIONS_LOCK} in")
        fd = os.open(where / DECISIONS_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
        try:
            start = time.monotonic()
            while not _try_lock(fd):
                if time.monotonic() - start >= DECISIONS_LOCK_WAIT:
                    raise OSError(f"{DECISIONS_LOCK} stayed locked for {DECISIONS_LOCK_WAIT:g}s")
                time.sleep(0.05)
            try:
                yield
            finally:
                _unlock(fd)
        finally:
            os.close(fd)


    def _decisions_lock(root: Path) -> tuple[ExitStack, str | None]:
        """`_decisions_locked()` taken, held by the stack it returns, or why it couldn't be: a
        refusal that has written nothing (747 R11)."""
        held = ExitStack()
        try:
            held.enter_context(_decisions_locked(root))
        except OSError as e:
            return held, f"decisions.md is being written by another command, so nothing was: {e}"
        return held, None


    def _ledger_append_held(where: Path, line: str) -> None:'''
    assert s.count(old) == 1; s = s.replace(old, new)

    # decisions: split body
    old = '''    folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        ledger = read_ledger(folder)
        asks = ("blocking", "default")'''
    new = '''    folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        held, why = _decisions_lock(root)
        if why:
            return emit({"change": folder.name, "refusals": [why]}, 1)
        with held:
            return _file_decisions(root, folder)


    def _file_decisions(root: Path, folder: Path) -> int:
        """`cmd_decisions()`'s reading and write of change `folder`'s ledger, under its lock."""
        ledger = read_ledger(folder)
        asks = ("blocking", "default")'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "^from contextlib\|^import contextlib" plugins/factory/scripts/factory.py
Exit: 0
Output:
    148:from contextlib import ExitStack, contextmanager, nullcontext, redirect_stderr, suppress

### Call 41

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import textwrap
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    def indent_block(s, start, end, head):
        i = s.index(start); j = s.index(end, i) + len(end)
        block = s[i:j]
        new = head + textwrap.indent(block, "    ")
        return s[:i] + new + s[j:]
    # tell
    start = '''    under = [f"{CLARIFIED_FROM}{said}\\n"] if said else []
        path = folder / "decisions.md"
        was = path.read_text'''
    start_i = s.index(start) + len('''    under = [f"{CLARIFIED_FROM}{said}\\n"] if said else []
    ''')
    end = '''    _write_decisions(path, text)
    '''
    j = s.index(end, start_i) + len(end)
    block = s[start_i:j]
    head = '''    held, why = _decisions_lock(root)
        if why:
            return emit({**out, "refusals": [why]}, 1)
        with held:
    '''
    s = s[:start_i] + head + textwrap.indent(block, "    ") + s[j:]
    # answer
    start = '''    entry = next((d for d in read_ledger(folder) if d["id"] == decision), None)
        if entry is None or not entry["open"]:'''
    start_i = s.index(start)
    end = '''    _write_decisions(path, "".join(lines))
        return emit({"change": folder.name, "decision": decision, "kind": entry["kind"],
                     "answer": answer, "by": "autopilot"})  # fmt: skip
    '''
    j = s.index(end, start_i) + len(end)
    head = '''    held, why = _decisions_lock(root)
        if why:
            return emit({"change": folder.name, "refusals": [why]}, 1)
        with held:
    '''
    s = s[:start_i] + head + textwrap.indent(s[start_i:j], "    ") + s[j:]
    p.write_text(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py tests/test_factory_decisions.py; uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_decisions.py; git diff plugins/factory/scripts/factory.py | sed -n '/def cmd_tell/,$p' | head -5; uv run --group dev pytest -q tests/test_factory_decisions.py -k "at_once_keep or held_decisions_lock" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    3864 |             started.append(child)
         -             try:
    3865 +             with contextlib.suppress(subprocess.TimeoutExpired):
    3866 |                 child.wait(timeout=WINDOW)
         -             except subprocess.TimeoutExpired:
         -                 pass
    3867 |         real(path, text)
         |
    note: This is an unsafe fix and may change runtime behavior

    Found 1 error.
    1 unsafe fix available with `--fix --unsafe-fixes`.
    @@ -9046,47 +9094,55 @@ def cmd_tell(root: Path, ident: str, to: str, clarified: bool = False) -> int:
         if why:
             return emit({**out, "refusals": [why]}, 1)
         under = [f"{CLARIFIED_FROM}{said}\n"] if said else []
    -    path = folder / "decisions.md"
    ....                                                                     [100%]
    4 passed, 231 deselected in 16.68s
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_decisions.py")
    s = p.read_text()
    old = '''            try:
                    child.wait(timeout=WINDOW)
                except subprocess.TimeoutExpired:
                    pass
    '''
    new = '''            with suppress(subprocess.TimeoutExpired):
                    child.wait(timeout=WINDOW)
    '''
    assert old in s; s = s.replace(old, new)
    s = s.replace("import sys\nfrom pathlib import Path\n", "import sys\nfrom contextlib import suppress\nfrom pathlib import Path\n", 1)
    p.write_text(s)
    EOF
    uv run --group dev ruff check tests/test_factory_decisions.py plugins/factory/scripts/factory.py && uv run --group dev ruff format --check tests/test_factory_decisions.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted
    [This command modified 1 file you've previously read: tests/test_factory_decisions.py. Call Read before editing.]

### Call 43

Command:
    uv run --group dev pytest -q tests/test_factory_decisions.py -k "held_decisions_lock" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E                   AssertionError: ('tell', {'change': '008-reopen-drafts', 'to': 'direction', 'id': 'R1', 'words': 'Keep the drafts screen.', ...})
    E                   assert 0 == 1
    1 failed, 234 deselected in 11.55s

### Call 44

Command:
    grep -n "nothing. Like \`cmd_answer()\`, it rewrites\|It reads and rewrites \`decisions.md\` with no lock" -A7 plugins/factory/scripts/factory.py
Exit: 0
Output:
    4262:    nothing. Like `cmd_answer()`, it rewrites the ledger with no lock, safe only while no other
    4263-    writer of the same change's ledger runs beside it, which autopilot's loop keeps (228 R5)."""
    4264-    folder, refusal = find_change(root, ident)
    4265-    if refusal:
    4266-        return emit({"refusals": [refusal]}, 1)
    4267-    held, why = _decisions_lock(root)
    4268-    if why:
    4269-        return emit({"change": folder.name, "refusals": [why]}, 1)
    --
    5009:    It reads and rewrites `decisions.md` with no lock. That is safe only because the loop never
    5010-    runs `answer` or `decisions` for a change while another command of that change runs: it
    5011-    answers a change's lines one after another, and the only commands it starts together are a
    5012-    review's roles, which never write the ledger (228 R5, pinned by
    5013-    `test_no_ledger_writer_runs_beside_another_step_of_its_change`). Anything that starts `answer`
    5014-    beside another writer of the same change's ledger must add a lock first."""
    5015-    if why := by_refusal(root, by) or (
    5016-        None if by == "autopilot" else "answer needs --by autopilot"

### Call 45

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''    nothing. Like `cmd_answer()`, it rewrites the ledger with no lock, safe only while no other
        writer of the same change's ledger runs beside it, which autopilot's loop keeps (228 R5)."""'''
    new = '''    nothing. Like `cmd_tell()` and `cmd_answer()`, it holds `DECISIONS_LOCK` from its read of the
        ledger to its write (747 R10), so a writer beside it waits rather than lose a line, and a lock
        not taken in `DECISIONS_LOCK_WAIT` is a refusal that writes nothing (R11)."""'''
    assert old in s; s = s.replace(old, new)
    old = '''    It reads and rewrites `decisions.md` with no lock. That is safe only because the loop never
        runs `answer` or `decisions` for a change while another command of that change runs: it
        answers a change's lines one after another, and the only commands it starts together are a
        review's roles, which never write the ledger (228 R5, pinned by
        `test_no_ledger_writer_runs_beside_another_step_of_its_change`). Anything that starts `answer`
        beside another writer of the same change's ledger must add a lock first."""'''
    new = '''    It holds `DECISIONS_LOCK` from its read of `decisions.md` to its write, as `tell` and
        `decisions` do (747 R10), so the person's direction told beside it is never written over; a
        lock not taken in `DECISIONS_LOCK_WAIT` is a refusal that writes nothing (R11)."""'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "Refused, writing nothing, inside an agent's session" plugins/factory/scripts/factory.py
Exit: 0
Output:
    9064:    Refused, writing nothing, inside an agent's session (`AGENT_SESSION_ENV`, R4), at any stage

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''    (`_tell_from()`, 497 R3). The person's own write: nothing else runs it, and it commits
        nothing."""'''
    new = '''    (`_tell_from()`, 497 R3), or while another writer holds `DECISIONS_LOCK` past its wait, which
        it holds from its read of the ledger to its write (747 R10, R11). The person's own write:
        nothing else runs it, and it commits nothing."""'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    p = Path("tests/test_autopilot.py")
    s = p.read_text()
    old = '''    """228 R5: `cmd_answer()` and `cmd_decisions()` rewrite `decisions.md` with no lock, safe
        because the loop never runs either beside another command of the same change: two changes'''
    new = '''    """228 R5: the loop never runs `cmd_answer()` or `cmd_decisions()` beside another command of
        the same change, whose lock (747 R10) would then make one wait on the other: two changes'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    sed -n 2160,2166p tests/test_autopilot.py
Exit: 0
Output:
    def test_no_ledger_writer_runs_beside_another_step_of_its_change(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """228 R5: the loop never runs `cmd_answer()` or `cmd_decisions()` beside another command of
        the same change, whose lock (747 R10) would then make one wait on the other: two changes
        built at once, one with a blocking line answered and a review of three roles started
        together, and no ledger writer ever overlaps its own change's other steps."""

### Call 47

Command:
    sed -n "$(grep -n '^def _judge_rounds' plugins/factory/scripts/factory.py | cut -d: -f1),+90p" plugins/factory/scripts/factory.py
Exit: 0
Output:
        `build/round-<N>.md` alone, N from the run's first round (the newer of the newest restart's
        and the upgrade's, as `_rounds_at_depth()` reads them) to the newest; an earlier run's were
        sent back with its code, and a gate's or a landing's record is no builder report (250 R2)."""
        restarts, upgrade = read_restarts(folder)[0], read_upgrade(folder)[0]
        first = max([1] + [r["round"] for r in restarts[-1:]] + ([upgrade["round"]] if upgrade else []))
        found: list[tuple[int, str, bool]] = []
        for n in range(first, build_round(folder) + 1):
            path = folder / "build" / f"round-{n}.md"
            lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
            for step, before in filter(None, map(person_step, lines)):
                if all(step != s for _, s, _ in found):
                    found.append((n, step, before))
        return found


    def person_steps(folder: Path) -> list[str]:
        """The person's steps the current run's builder reports name (`person_lines()`), each once,
        a before-build step's marker dropped (448 R15), leaving out a before-build step whose ledger
        line the person decided `done` or `not needed` (R18): it was done, or needed by nothing, before
        the slow gate, so the landing never names it again. After them, each `- PERSON:` line of the

### Call 48

Command:
    sed -n "$(grep -n '^def cmd_verdicts' plugins/factory/scripts/factory.py | cut -d: -f1),+120p" plugins/factory/scripts/factory.py
Exit: 0
Output:
        "verdicts",
        "the review rounds, the decision, the next step",
        arg("id"),
        arg("--head", help="HEAD as `start` printed it; a move is a stop"),
        arg(
            "--record",
            action="store_true",
            help=f"write a stop to {run_records.STOPPED.as_posix()}, or remove it",
        ),
    )
    def cli_verdicts(root: Path, args) -> int:
        return cmd_verdicts(root, args.id, args.head, args.record)


    @memo_call
    def cmd_carry(root: Path, ident: str) -> int:
        """Each change the last complete round still asks for and the arbiter kept (every one, in a
        round from before there was an arbiter), every pre-existing problem a reviewer found, and each
        nit weighed `high` or `L` (`agent_findings()`'s `note`), as an unticked `- [ ]` line in
        notes.md, so `/sdlc:ship` must give each a disposition. Once only: a line already there,

### Call 49

Command:
    grep -n "def loop_state" -A10 plugins/factory/scripts/run_state.py; grep -n "_judge_rounds\|\"rounds\"\|rounds = \|complete" plugins/factory/scripts/run_state.py | head -40
Exit: 0
Stages: 0 0
Output:
    217:def loop_state(
    218-    root: Path, ident: str, head: str | None, now: datetime | None = None
    219-) -> tuple[dict, str | None]:
    220-    """What `verdicts` prints, or why not: one reading of the loop, so the step `verdicts` names
    221-    and the prompt `agent` sends for it are made from the same state. `now` is the clock a park
    222-    is read against (`factory._clock()` when not given)."""
    223-    now = now or factory._clock()
    224-    cfg, warnings = factory.load_config(root)
    225-    folder, refusal = factory.find_change(root, ident)
    226-    if refusal:
    227-        return {}, refusal
    236:    exhausted = bool(last and last["complete"] and changes and kept)
    237:    exhausted = exhausted and last["round"] - first + 1 >= run["rounds"]
    251:    out: dict = {"change": folder.name, "rounds": rounds, "decision": decision, "head": tip}
    259:    out["limit"] = first - 1 + run["rounds"] + (1 if docs else 0)
    484:    elif not last["complete"]:
    493:        kept and not stuck and not untestable and (last["round"] - first + 1 < run["rounds"] or due)
    520:    elif out["next"] == "review" and prev and prev["complete"] and rnd not in fresh:
    748:    `untestable`, its builder report's `- UNTESTABLE:` lines. Each only once the round is complete
    752:    if not last or not last["complete"] or (changes and last["verified"] is None):

### Call 50

Command:
    sed -n 224,300p plugins/factory/scripts/run_state.py; grep -n "def _rounds_at_depth" -A60 plugins/factory/scripts/factory.py | head -90
Exit: 0
Stages: 0 0
Output:
    3343-        run = depth(root, cfg, rounds, starts, tier, strayed=strayed)
    3344-        if run["depth"] == "light" and panel is None:
    3345-            panel = panel_reading(root, folder, cfg, first, tier)
    3346-        _apply_panel(run, panel)
    3347-        _judge_rounds(root, folder, cfg, run, rounds, first, listed, docs)
    3348-        reading = None
    3349-    run["docs_round"] = reading
    3350-    if reading:
    3351-        for r in rounds:
    3352-            if r["round"] == n:
    3353-                r["complete"] = set(reading["reviewers"]) <= set(r["reviews"])
    3354-    run["restart"], run["upgrade"] = restart, upgrade
    3355-    run["unrun"] = unrun
    3356-    return rounds, problems, run
    3357-
    3358-
    3359-def _judge_rounds(
    3360-    root: Path,
    3361-    folder: Path,
    3362-    cfg: dict,

### Call 51

Command:
    grep -n "_judge_rounds(" plugins/factory/scripts/*.py; sed -n "$(grep -n '^def cmd_carry' plugins/factory/scripts/factory.py | cut -d: -f1),+95p" plugins/factory/scripts/factory.py
Exit: 0
Output:
        found: dict[tuple[str, str], int] = {}
        for k in sorted(done_patches(root, folder)):
            for d in (asks.get(k) or {}).get("directions") or []:
                for n in FINDING_ID_RE.findall(patch_round.read_patch_words(folder, d) or ""):
                    lines = [ln.strip() for ln in sections.get(int(n)) or []]
                    by = next((ln[len("By: ") :] for ln in lines if ln.startswith("By: ")), None)
                    said = next((ln for ln in lines if ln), None)
                    if by in run_records.REVIEWERS and said:
                        found.setdefault((by, said), k)
        return found


    def agent_findings(rounds: list[dict], patched: dict | None = None) -> list[dict]:
        """Every distinct `(role, text)` the complete `rounds` raised, as the record's findings, in
        round order (the build's rounds, then the landing's), then `REVIEWERS` order, then each file's
        order (its changes, its pre-existing problems, its nits): a change the arbiter kept is
        `fixed`, or `recorded` while the last complete build round still carries it to notes.md, or
        the last landing round kept it and no later one followed; one it dropped is `wrong` with its
        why; a pre-existing problem `recorded`. In a round from before there was an arbiter, every
        change counts as kept. A change asked under a `PASS` verdict was never asked. The same

### Call 52

Command:
    sed -n "$(grep -n '^def agent_findings' plugins/factory/scripts/factory.py | cut -d: -f1),+250p" plugins/factory/scripts/factory.py | grep -n "complete\|^def \|finished" 
Exit: 0
Output:
    1:def agent_findings(rounds: list[dict], patched: dict | None = None) -> list[dict]:
    2:    """Every distinct `(role, text)` the complete `rounds` raised, as the record's findings, in
    5:    `fixed`, or `recorded` while the last complete build round still carries it to notes.md, or
    11:    A nit is keyed by its text without its weights, which the latest complete build round that
    15:    one a later complete build round of its role (a restart's or an upgrade's first round
    26:    done = [r for r in rounds if r["complete"]]
    80:        later = [r for r in built if r["complete"] and r["round"] > last and role in r["reviews"]]
    94:                                   if r["complete"] and role in r["reviews"]
    122:def earlier_nits(
    125:    """The nits `role` raised in its latest complete build round before `rnd` (a restart's or an
    130:              if r["round"] < rnd and r.get("complete") and r.get("kind", "round") == "round"
    142:def _nit_path(role: str, text: str) -> str | None:
    148:def finding_section(n: int, item: dict) -> str:
    170:def write_findings(folder: Path, rounds: list[dict], patched: dict | None = None) -> int:
    175:    With no complete round, an existing file is left as it is. `patched` is `agent_findings()`'s,
    180:    if not any(r["complete"] for r in rounds):
    205:def _tree_hashes(root: Path, base: str, paths: list[str] | None = None) -> dict[str, str]:
    216:def _landing_hashes(root: Path, base: str) -> dict[str, str]:
    228:def cmd_snapshot(root: Path, ident: str, n: int) -> int:

### Call 53

Command:
    sed -n 369,500p tests/factory_helpers.py
Exit: 0
Output:
    # ---------------------------------------------------------------- an answer's round (257)


    ANSWER_LEDGER = (
        "# Decisions\n\n- [x] D1 (code round 1, blocking): Soft delete or hard? → decided: soft\n"
    )


    def _answered_round(root: Path, capsys, monkeypatch, *paths: str) -> Path:
        """Round 1 built (`src/a.py`), snapshotted and passed by every reviewer the run names, then
        D1's answer through `agent --task decided`, its builder writing each of `paths`, as round 2,
        snapshotted: a round only the answer wrote."""
        folder = root / ".sdlc" / "work" / NAME
        _touch(root, "src/a.py")
        _build_report(root, 1)
        _run(capsys, factory.cmd_snapshot, root, "008", 1)
        for role in _verdicts(root, capsys)["missing"]:
            _review(root, 1, role, "VERDICT: PASS")
        (folder / "decisions.md").write_text(ANSWER_LEDGER, encoding="utf-8")

### Call 54

Command:
    sed -n "$(grep -n '^def depth' plugins/factory/scripts/factory.py | cut -d: -f1),+75p" plugins/factory/scripts/factory.py
Exit: 0
Output:
    def read_snapshot(folder: Path, n: int) -> dict[str, str] | None:
        """`build/round-<N>.files` as path → hash, or None when there is none."""
        return read_snapshot_file(snapshot_path(folder, n))


    def read_snapshot_file(path: Path) -> dict[str, str] | None:
        """A snapshot file as path → hash, or None when there is none."""
        if not path.is_file():
            return None
        found = {}
        for line in path.read_text(encoding="utf-8").splitlines():
            digest, sep, name = line.partition("  ")
            if sep and name:
                found[name] = digest
        return found


    def reworked(folder: Path, n: int) -> list[str] | None:
        """The paths round `n`'s build changed since round `n - 1`'s, by their snapshots: every
        changed path in round 1. None when a snapshot is missing, so the reviewers read it all."""

### Call 55

Command:
    grep -n "^def docs_review\|^def reviewed_docs" -A22 plugins/factory/scripts/factory.py | head -60; grep -n "def cmd_restart" -A5 plugins/factory/scripts/factory.py | head; grep -n "restart" tests/test_factory_loop.py | head -10
Exit: 0
Stages: 0 0
Output:
    1675-    return any(not c.startswith("tests/") for c in changed)
    1676-
    1677-
    1678-def docs_stale(root: Path, base: str, docs: list[str]) -> list[str]:
    9554:def cmd_restart(root: Path, ident: str, words: str | None) -> int:
    9555-    """Send an escalated change back to the factory, once the person said yes: the checks `start`
    9556-    made (`restart_state()`), then `build/round-<R>.restart.md`, then `decision.md` renamed to
    9557-    `decision-<n>.md`, byte for byte, then `stage: build`. With `words`, the id of the person's
    9558-    `(person, restart)` line in `decisions.md`, named in the record. Writes only the change's
    9559-    folder, commits nothing, never writes over an archive; a rerun finishes a restart cut short."""
    43:    _restart,
    1258:    never filed, whatever its weights and whether or not a rework was handed it, a restart's first
    1281:    # 235 R27: the restart made by `cmd_restart`, as the loop makes one, never set by hand.
    1282:    root = _change(tmp_path / "restarted", 2, "test")
    1285:    assert _restart(root, capsys)[0] == 0
    1289:    assert _nit_rows(rounds) == unfiled, "a restart's first round is a later round"
    1416:    role's, never one the handed part already names, and across a restart too."""
    1440:    root = _change(tmp_path / "restarted", 2, "test")
    1444:    assert _restart(root, capsys)[0] == 0
    1454:    restart's first round starts fresh, handed nothing."""

### Call 56

Command:
    sed -n 1225,1300p tests/test_factory_loop.py; grep -n "def _nit_rows\|^NIT\|def _nits\|weighed\|cost=high\|value=high" tests/test_factory_loop.py | head -20
Exit: 0
Stages: 0 0
Output:
        assert _rows(folder) == [
            ("important", "fixed", "reviews/round-1/code.md", None),
    1042:    unweighed = {"theme": None, "cost": None, "value": None}
    1043:    assert r1["reviews"]["code"]["nits"] == [{"text": "src/a.py:9: a long line", **unweighed}]
    1046:        "nits": [{"text": "[cost] src/b.py:1: a helper with one caller", **unweighed}],
    1141:    assert entries[4]["reason"] == "raised by an agent; not weighed or filed"
    1152:def _nits(root: Path, n: int, role: str, *nits: str) -> None:
    1237:def _nit_rows(rounds: list[dict]) -> list[tuple]:
    1260:    weighed = (
    1266:    unfiled = [(x.split(" {")[0], "fixed", False) for x in weighed]
    1268:    _reworked(root, *weighed)
    1273:    _nits(root, 1, "code", *weighed)
    1284:    _nits(root, 3, "code", *weighed)
    1313:    """230 R5: a weighed nit of `low` value is minor, below the factory's filing bar, so it never
    1329:    assert factory.LOW_REASON == "weighed low value: below the factory's filing bar"
    1337:    """129 and 230 R6, at its landing: only the build's rounds are weighed, since the landing
    1396:        "- code: code fix 1\nAlso make these nits, each weighed cheap and worth it:\n"
    1421:          "src/n.py:3: unweighed")  # fmt: skip
    1429:        " Nits you raised in round 1: src/b.py:2: later {style M low}; src/n.py:3: unweighed;"
    3591:    reviewer didn't write, or a finding that isn't a nit; a nit weighed `high` value or `L` cost

### Call 57

Command:
    grep -n "high" tests/test_factory_loop.py | head -20; grep -n "def cmd_carry\|carry" tests/test_factory_loop.py | head -10
Exit: 0
Stages: 0 0
Output:
    1176:    an `S` or `M` of `med` value is recorded to file, of `low` value minor, `high` value an
    1186:        "src/c.py:3: users hit it {robustness S high}",
    1483:    and every other section as written, numbers its own after the highest it kept, and changes no
    2811:    ids=["bold", "colon", "parenthesised", "every-shape", "highest-not-last"],
    2814:    """Bug 2026-12-19-19: the added requirement's number is one past the highest `R<n>` id in
    3167:    """539: the added item is `<k>.`, one past the highest wherever that stands, and never an
    3591:    reviewer didn't write, or a finding that isn't a nit; a nit weighed `high` value or `L` cost
    3599:          "src/c.py:3: users hit it {robustness S high}",
    2:stop and step records, verified rework and `carry`, and rounds that converge.
    474:    """406 R6, #369: a READY carrying the builder's open default D2 with `- CONFIRM:`, D2 then
    794:def test_carry_writes_the_unresolved_changes_to_notes_once(tmp_path, capsys) -> None:
    797:    code, out = _run(capsys, factory.cmd_carry, root, "008")
    801:    assert _run(capsys, factory.cmd_carry, root, "008")[1]["added"] == [], "never twice"
    939:    _, carried = _run(capsys, factory.cmd_carry, root, "008")
    994:def test_carry_takes_the_kept_changes_and_the_pre_existing_problems(tmp_path, capsys) -> None:
    1000:    _, out = _run(capsys, factory.cmd_carry, root, "008")
    1114:def test_carry_writes_each_agent_finding_once_by_its_role(tmp_path, capsys) -> None:
    1121:    code, out = _run(capsys, factory.cmd_carry, root, "008")

### Call 58

Command:
    sed -n 1150,1225p tests/test_factory_loop.py; sed -n 1,60p tests/test_factory_loop.py | grep -n "import\|^    _\|^)"
Exit: 0
Stages: 0 0
Output:
    35:    _git,
    36:    _head,
    37:    _main_moves,
    38:    _on_base,
    39:    _on_main,
    40:    _record,
    41:    _recorded,
    42:    _report,
    43:    _restart,
    44:    _review,
    45:    _round,
    46:    _run,
    47:    _step,
    48:    _tier1_run,
    49:    _touch,
    50:    _upgraded,
    51:    _verdicts,
    52:    _verified,
    56:)
    57:from test_evidence_record import HOST_PATTERN, base_redacts

### Call 59

Command:
    sed -n "$(grep -n '^def agent_findings' plugins/factory/scripts/factory.py | cut -d: -f1),+205p" plugins/factory/scripts/factory.py
Exit: 0
Output:
                fenced = not fenced
            if not fenced and line.startswith("## "):
                sections.append([line])
            elif sections:
                sections[-1].append(line)
            else:
                head.append(line)
        agents = {f"By: {r}" for r in run_records.REVIEWERS}
        kept = [sec for sec in sections if not agents & {ln.strip() for ln in sec}]
        top = max((int(m.group(1)) for sec in kept if (m := FINDING_HEAD_RE.match(sec[0]))), default=0)
        items = agent_findings(rounds, patched)
        parts = ["\n".join(head).rstrip("\n") + "\n"]
        parts += ["\n".join(sec).rstrip("\n") + "\n" for sec in kept]
        parts += [finding_section(top + i, item) for i, item in enumerate(items, 1)]
        path.write_text("\n".join(parts), encoding="utf-8", newline="\n")
        return len(items)


    def _tree_hashes(root: Path, base: str, paths: list[str] | None = None) -> dict[str, str]:
        """Every path the change touches (`paths`, else `_changed_paths()`), as path → its content's

### Call 60

Command:
    grep -rn "isn't a settled round" plugins/factory/scripts/ tests/ | head; sed -n "$(grep -n '^def answer_round' plugins/factory/scripts/factory.py | cut -d: -f1),+75p" plugins/factory/scripts/factory.py
Exit: 0
Output:
                calls.update(UI_REVIEWERS)
            narrowed = [r for r in full if r in calls]
            if not narrowed:
                why = "no reviewer of this run is one an answer's delta calls for"
            else:
                shown = ", ".join(ids)
                why = f"round {n}'s only new work is the answer to {shown}, on {len(delta)} path(s)"
                out.update(narrowed=True, reviewers=narrowed)
        return out | {"why": why}


    def docs_round(
        folder: Path, cfg: dict, rounds: list[dict], n: int, first: int, docs: list[str]
    ) -> dict | None:
        """Round `n`'s reading as a light run's docs round (271), or None when the run has none: one
        more rework after the last light round, reviewed by the docs reviewer alone. Due only when
        `[light] rounds` is below `rounds`, `n` is the round after the run's last light round
        (`first + [light] rounds`), and round `n - 1` is complete, arbitrated, keeps at least one
        change, every one on a reviewed doc (`docs`, by `_change_path()`), and is neither stuck nor
        untestable (`run_state.early_stop()`). `built` once round `n`'s report exists; `light` while

### Call 61

Command:
    sed -n 2240,2345p tests/test_factory_loop.py; sed -n 500,560p tests/factory_helpers.py
Exit: 0
Output:
        assert out["missing"] == out["reviewers"] and "security" in out["missing"]
        assert out["answered"]["why"] == "the delta touches sensitive path(s) src/secret/key.py"
        assert out["answered"]["narrowed"] is False

        (folder / "decisions.md").write_text(ANSWER_LEDGER, encoding="utf-8")
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")

        def session(argv, cwd):
            for p in paths:
                (root / p).parent.mkdir(parents=True, exist_ok=True)
                (root / p).write_text("answered\n", encoding="utf-8")
            reply = "Answered it.\n" + EVIDENCE
            return 0, [reply], None, None, said_calls(reply)

        monkeypatch.setattr(factory, "_claude", session)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
        assert code == 0 and out["answered"], out
        _run(capsys, factory.cmd_snapshot, root, "008", 2)
        return folder

### Call 62

Command:
    grep -rn "RECORD_GLOBS" plugins/ tests/ scripts/ | head; grep -n "def forged_records" -A20 plugins/factory/scripts/landing.py
Exit: 0
Output:
    174-    """The records in change `folder` (`factory.RECORD_GLOBS`) the script didn't write
    175-    (`factory.vouched()`), as paths from the folder, sorted: what `land` refuses (199)."""
    176-    found = {p for pattern in factory.RECORD_GLOBS for p in folder.glob(pattern) if p.is_file()}
    177-    return sorted(
    178-        p.relative_to(folder).as_posix() for p in found if not factory.vouched(root, folder, p)
    179-    )
    180-
    181-
    182-def _land_gate_state(root: Path, folder: Path, n: int, settled: bool = False) -> dict | None:
    183-    """The gate on landing round `n`'s rebased change, as `_gate_state` reads a build's: None when
    184-    the base branch names no check. `settled` reads a round already reviewed: its last attempt's
    185-    verdict stands whatever `HEAD` is now, which the landing's own record and later rebases move.
    186-    In a train, the tip's PASS covers every change stacked under it (`train_names()`). A bisect's
    187-    attempt is never read as either (`train.covers()`, 564 R9): it only settles the bisect. Where
    188-    the pull requests' named checks are the gate (`pr_gated()`, 708 R4), its command is the base
    189-    branch's `[commands] pr_rest`, or the leak scan alone, whatever `check` says."""
    190-    base = factory._base(root)
    191-    named = factory.train.train_names(root, folder)
    192-    gated = pr_gated(root, named[0] if named else None)
    193-    command = factory._base_check(root, base) if base else None

### Call 63

Command:
    grep -n "^LISTED\|LISTED,\|RECONSIDERED\|FULL,\|    sdlc,\|    factory,\|    NAME,\|    EVIDENCE,\|_snapshot\b" tests/test_factory_loop.py | head; sed -n 20,27p tests/test_factory_loop.py; grep -n "^RECONSIDERED" -A8 tests/factory_helpers.py
Exit: 0
Output:
    624:        NAME, out["way"], out["problems"]
    1549:    (folder / "decision.md").write_text(RECONSIDERED)
    1564:    (folder / "decision-1.md").write_text(RECONSIDERED)
    from factory_helpers import (
        ANSWER_LEDGER,
        EVIDENCE,
        FULL,
        NAME,
        RECONSIDERED,
        ROOT,
        _answered_round,
    362:RECONSIDERED = (
    363-    "DECISION: ESCALATE\n\nThe export kept failing review.\n\n"
    364-    "## Reconsider the approach\n\nSplit the writer from the format.\nThen build the CSV first.\n\n"
    365-    "## Notes\n\nNothing else.\n"
    366-)
    367-
    368-
    369-def _escalated(root: Path, rounds: int = 3, decision: str = RECONSIDERED) -> Path:
    370-    """A run whose rounds ran out with a change kept every round, escalated by the approver."""

### Call 64

Command:
    cat >> tests/test_factory_loop.py <<'EOF'


    # ---------------------------------------------------------------- a finished round's findings (747)

    SENSITIVE = '[review]\nsensitive = ["src/secret/"]\n'
    HIGH_NIT = "src/c.py:3: users hit it {robustness S high}"


    def _finished_round_1(tmp_path: Path, capsys, stage: str = "build") -> Path:
        """A light run on a test alone: round 1 reviewed by its panel, `code` asking for a change the
        arbiter kept and raising a nit weighed `high`, then read by `verdicts --record`, as the loop
        reads every step. Its folder."""
        root = _change(tmp_path, 2, stage, config=SENSITIVE)
        _touch(root, "tests/test_a.py")
        _build_report(root, 1)
        out = _verdicts(root, capsys)
        assert (out["depth"], out["missing"]) == ("light", ["code", "behaviour"]), out
        _review(root, 1, "code", "VERDICT: CHANGES", "tests/test_a.py:1: name the case")
        _review(root, 1, "behaviour", "VERDICT: PASS")
        _nits(root, 1, "code", HIGH_NIT)
        _verified(root, 1, kept=["code: tests/test_a.py:1: name the case"])
        code, out = _record(root, capsys, _head(root))
        assert code == 0 and out["next"] == "rework", out
        return root / ".sdlc" / "work" / NAME


    def _joins(root: Path, capsys, case: str) -> None:
        """Round 2, reviewed whole by the reviewers `verdicts` asks for once `case` has added one."""
        folder = root / ".sdlc" / "work" / NAME
        if case == "restart":
            (folder / "decision.md").write_text(RECONSIDERED, encoding="utf-8")
            assert _restart(root, capsys)[0] == 0
        _touch(root, "src/a.py" if case == "docs joins" else "src/secret/key.py")
        _build_report(root, 2)
        out = _verdicts(root, capsys)
        joined = {"docs joins": "docs", "full depth": "security", "restart": "security"}[case]
        assert joined in out["missing"], out["missing"]
        for role in out["missing"]:
            _review(root, 2, role, "VERDICT: PASS")


    @pytest.mark.parametrize("case", ["docs joins", "full depth", "restart"])
    def test_a_round_that_finished_keeps_its_findings_when_a_reviewer_joins(
        tmp_path, capsys, case
    ) -> None:
        """747 R12, R14: round 1, complete when `verdicts --record` read it, is marked finished, so a
        reviewer that joins later (the docs reviewer by a rework's diff, security once the diff
        reaches a sensitive path, or after a restart) leaves it incomplete and still finished: `carry`
        puts its findings in findings.md and its high-value nit in notes.md."""
        folder = _finished_round_1(tmp_path, capsys, "test" if case == "restart" else "build")
        root = folder.parents[2]
        mark = folder / "build" / "round-1.finished"
        assert mark.read_text(encoding="utf-8") == "FINISHED: code, behaviour\n"
        assert factory.vouched(root, folder, mark)
        _joins(root, capsys, case)
        rounds = _carried_rounds(root)
        assert [(r["round"], r["complete"], r["finished"]) for r in rounds] == [
            (1, False, True),
            (2, True, True),
        ], rounds
        code, out = _run(capsys, factory.cmd_carry, root, "008")
        assert code == 0, out
        findings = (folder / "findings.md").read_text(encoding="utf-8")
        assert "tests/test_a.py:1: name the case" in findings, findings
        assert "Class: code review, round 1" in findings, findings
        notes = (folder / "notes.md").read_text(encoding="utf-8")
        assert "- [ ] code: src/c.py:3: users hit it\n" in notes, notes


    @pytest.mark.parametrize("spoil", ["by hand", "hollow"])
    def test_an_unvouched_or_hollow_mark_finishes_nothing(tmp_path, capsys, spoil) -> None:
        """747 R15: a `round-1.finished` written by hand, or one naming a reviewer whose reply is gone,
        finishes nothing: round 1's findings are left out, as before there was a mark."""
        folder = _finished_round_1(tmp_path, capsys)
        root = folder.parents[2]
        mark = folder / "build" / "round-1.finished"
        if spoil == "by hand":
            mark.write_text("FINISHED: code\n", encoding="utf-8")
        else:
            (folder / "reviews" / "round-1" / "behaviour.md").unlink()
        _joins(root, capsys, "full depth")
        rounds = _carried_rounds(root)
        assert [(r["round"], r["finished"]) for r in rounds] == [(1, False), (2, True)], rounds
        _run(capsys, factory.cmd_carry, root, "008")
        findings = (folder / "findings.md").read_text(encoding="utf-8")
        assert "tests/test_a.py:1: name the case" not in findings, findings
        notes = folder / "notes.md"
        assert "users hit it" not in (notes.read_text(encoding="utf-8") if notes.is_file() else "")


    def test_a_finished_mark_never_narrows_a_review(tmp_path, capsys, monkeypatch) -> None:
        """747 R13: `complete` keeps its meaning for an answer's round: one written only for the
        person's answer, after a round finished but no longer complete, whose delta touches a
        sensitive path, still reads round 1 as unsettled and asks for the run's whole list, the
        security reviewer included."""
        root = _change(tmp_path, config=SENSITIVE)
        folder = root / ".sdlc" / "work" / NAME
        _touch(root, "src/a.py")
        _build_report(root, 1)
        _run(capsys, factory.cmd_snapshot, root, "008", 1)
        for role in _verdicts(root, capsys)["missing"]:
            _review(root, 1, role, "VERDICT: PASS")
        assert _record(root, capsys, _head(root))[0] == 0
        assert (folder / "build" / "round-1.finished").is_file()
        (folder / "decisions.md").write_text(ANSWER_LEDGER, encoding="utf-8")
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")

        def session(argv, cwd):
            _touch(root, "src/secret/key.py")
            reply = "Answered it.\n" + EVIDENCE
            return 0, [reply], None, None, said_calls(reply)

        monkeypatch.setattr(factory, "_claude", session)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
        assert code == 0 and out["answered"], out
        _run(capsys, factory.cmd_snapshot, root, "008", 2)
        out = _verdicts(root, capsys)
        [r1] = [r for r in out["rounds"] if r["round"] == 1]
        assert (r1["complete"], r1["finished"]) == (False, True), r1
        assert out["answered"]["why"] == "round 1 isn't a settled round of this run", out["answered"]
        assert out["missing"] == out["reviewers"] and "security" in out["missing"], out
    EOF
    grep -n "said_calls\|ANSWER_LEDGER\|_snapshot" tests/test_factory_loop.py | head -4; uv run --group dev ruff check tests/test_factory_loop.py; uv run --group dev ruff format tests/test_factory_loop.py; uv run --group dev pytest -q tests/test_factory_loop.py -k "finished_keeps or hollow_mark or never_narrows" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    21:    ANSWER_LEDGER,
    54:    said_calls,
    1688:def test_a_snapshot_says_what_the_rework_changed(tmp_path, capsys) -> None:
    1694:    code, out = _run(capsys, factory.cmd_snapshot, root, "008", 1)
    All checks passed!
    1 file left unchanged
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-6167/test_a_round_that_finished_kee0/repo/.sdlc/work/008-reopen-drafts/build/round-1.finish
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-6167/test_a_round_that_finished_kee1/repo/.sdlc/work/008-reopen-drafts/build/round-1.finish
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-6167/test_a_round_that_finished_kee2/repo/.sdlc/work/008-reopen-drafts/build/round-1.finish
    E       KeyError: 'finished'
    E       KeyError: 'finished'
    E       AssertionError: assert False
    E        +  where False = is_file()
    E        +    where is_file = ((PosixPath('<tmp>/pytest-of-<user>/pytest-6167/test_a_finished_mark_never_nar0/repo/.sdlc/work/008-reopen-drafts') / 'build') / 'round-1.finished').is_file
    6 failed, 255 deselected in 12.00s
    [This command modified 1 file you've previously read: tests/test_factory_loop.py. Call Read before editing.]

### Call 65

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()

    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (s.count(old), old[:80])
        s = s.replace(old, new)

    # _judge_rounds: keep expected
    rep('''    (`left_out_of()`, 651 R14), in place."""''', '''    (`left_out_of()`, 651 R14), in place, each round's `expected` the reviewers it was judged
        against."""''')
    rep('''        for r in rounds:
                if r["round"] == n:
                    r["complete"] = set(expected) - gone <= set(r["reviews"])
    ''', '''        for r in rounds:
                if r["round"] == n:
                    r["expected"] = [x for x in expected if x not in gone]
                    r["complete"] = set(r["expected"]) <= set(r["reviews"])
    ''')
    rep('''    if reading:
            for r in rounds:
                if r["round"] == n:
                    r["complete"] = set(reading["reviewers"]) <= set(r["reviews"])
        run["restart"], run["upgrade"] = restart, upgrade
        run["unrun"] = unrun
        return rounds, problems, run
    ''', '''    if reading:
            for r in rounds:
                if r["round"] == n:
                    r["expected"] = list(reading["reviewers"])
                    r["complete"] = set(reading["reviewers"]) <= set(r["reviews"])
        for r in rounds:
            r["finished"] = r["complete"] or finished_marked(root, folder, r)
        run["restart"], run["upgrade"] = restart, upgrade
        run["unrun"] = unrun
        return rounds, problems, run


    def finished_path(folder: Path, n: int) -> Path:
        """Build round `n`'s finished mark (747 R12): no `.md`, so no `round-*.md` reader meets it."""
        return folder / "build" / f"round-{n}.finished"


    def finished_marked(root: Path, folder: Path, r: dict) -> bool:
        """Whether round `r` has a vouched finished mark whose every reviewer still has a reply there
        that counts (`r["reviews"]`, which leaves the unrun out, 747 R12, R15): a mark the ledger
        doesn't vouch for, or one naming none, marks nothing."""
        path = finished_path(folder, r["round"])
        if not path.is_file() or not vouched(root, folder, path):
            return False
        text = path.read_text(encoding="utf-8")
        named = [x.strip() for x in text.partition(FINISHED)[2].split(",") if x.strip()]
        return bool(named) and set(named) <= set(r["reviews"])


    def record_finished(root: Path, folder: Path, rounds: list[dict]) -> None:
        """Mark each build round a `verdicts --record` reading finds complete and has no mark yet,
        `FINISHED: <the reviewers it was complete against>`, vouched first and never written when the
        ledger refuses (747 R12): a reviewer that joins the run later leaves the round finished, so
        its findings are still carried (`finished()`)."""
        for r in rounds:
            path = finished_path(folder, r["round"])
            if r.get("kind", "round") != "round" or not r["complete"] or path.exists():
                continue
            text = f"{FINISHED}{', '.join(r.get('expected') or sorted(r['reviews']))}\\n"
            try:
                _vouch(root, folder, path, text)
            except OSError:
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\\n")


    def finished(r: dict) -> bool:
        """Whether round `r`'s findings are read (747 R13): finished, by its mark or by being complete,
        and a landing round, which carries no mark, while it is complete."""
        return r.get("finished", r["complete"])
    ''')
    rep('''RECORDS_LOCK_WAIT = 30.0
    ''', '''RECORDS_LOCK_WAIT = 30.0
    # A finished mark's one line (747 R12): the reviewers the round was complete against.
    FINISHED = "FINISHED: "
    ''')
    rep('''    "runs/marshal-*.md",
    )''', '''    "runs/marshal-*.md",
        "build/round-*.finished",
        "runs/moved.*.md",
    )''')
    # verdicts --record
    rep('''        else:
                path.unlink(missing_ok=True)
            _record_step(folder, out)
        return emit(out)''', '''        else:
                path.unlink(missing_ok=True)
            _record_step(folder, out)
            record_finished(root, folder, out["rounds"])
        return emit(out)''')
    # readers
    rep('''    rounds, _, _ = _rounds_at_depth(root, folder, cfg)
        patched = patch_fixed_nits(root, folder)
        done = [r for r in rounds if r["complete"]]''', '''    rounds, _, _ = _rounds_at_depth(root, folder, cfg)
        patched = patch_fixed_nits(root, folder)
        done = [r for r in rounds if finished(r)]''')
    rep('''    patched = patched or {}
        done = [r for r in rounds if r["complete"]]''', '''    patched = patched or {}
        done = [r for r in rounds if finished(r)]''')
    rep('''        later = [r for r in built if r["complete"] and r["round"] > last and role in r["reviews"]]''',
        '''        later = [r for r in built if finished(r) and r["round"] > last and role in r["reviews"]]''')
    rep('''                nit_paths[role] = [(r["round"], _nit_path(role, n["text"])) for r in built
                                       if r["complete"] and role in r["reviews"]''', '''                nit_paths[role] = [(r["round"], _nit_path(role, n["text"])) for r in built
                                       if finished(r) and role in r["reviews"]''')
    rep('''              if r["round"] < rnd and r.get("complete") and r.get("kind", "round") == "round"''',
        '''              if r["round"] < rnd and r.get("finished", r.get("complete"))
                  and r.get("kind", "round") == "round"''')
    rep('''    if not any(r["complete"] for r in rounds):
            if not path.is_file():''', '''    if not any(finished(r) for r in rounds):
            if not path.is_file():''')
    p.write_text(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py; uv run --group dev ruff check plugins/factory/scripts/factory.py; uv run --group dev pytest -q tests/test_factory_loop.py -k "finished_keeps or hollow_mark or never_narrows" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    1 file left unchanged
    All checks passed!
    6 passed, 255 deselected in 2.22s
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 66

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''        text = f"{FINISHED}{', '.join(r.get('expected') or sorted(r['reviews']))}\\n"'''
    new = '''        text = f"{FINISHED}{', '.join(r['expected'])}\\n"'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    p = Path("tests/test_factory_loop.py")
    s = p.read_text()
    old = '''    mark = folder / "build" / "round-1.finished"
        assert mark.read_text(encoding="utf-8") == "FINISHED: code, behaviour\\n"'''
    new = '''    mark = folder / "build" / "round-1.finished"
        assert mark.is_file(), "verdicts --record marks the round it read complete"
        assert mark.read_text(encoding="utf-8") == "FINISHED: code, behaviour\\n"'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "^def finished(r" -A4 plugins/factory/scripts/factory.py
Exit: 0
Output:
    3397:def finished(r: dict) -> bool:
    3398-    """Whether round `r`'s findings are read (747 R13): finished, by its mark or by being complete,
    3399-    and a landing round, which carries no mark, while it is complete."""
    3400-    return r.get("finished", r["complete"])
    3401-

### Call 67

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "finished_keeps" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: # Findings
    E       assert 'tests/test_a.py:1: name the case' in "# Findings\n\n> What a change's review found, one `## ` section a finding, committed with the change.\n> `/sdlc:ship`...k that ran ends the file with an\n> `## Evidence` section: each co
    E       AssertionError: # Findings
    E       assert 'tests/test_a.py:1: name the case' in "# Findings\n\n> What a change's review found, one `## ` section a finding, committed with the change.\n> `/sdlc:ship`...k that ran ends the file with an\n> `## Evidence` section: each co
    E       AssertionError: # Findings
    E       assert 'tests/test_a.py:1: name the case' in "# Findings\n\n> What a change's review found, one `## ` section a finding, committed with the change.\n> `/sdlc:ship`...k that ran ends the file with an\n> `## Evidence` section: each co
    3 failed, 258 deselected in 1.52s

### Call 68

Command:
    grep -n "        record_finished(root, folder, out\[\"rounds\"\])" plugins/factory/scripts/factory.py
Exit: 0
Output:
    5463:        record_finished(root, folder, out["rounds"])

### Call 69

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "finished_keeps" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: verdicts --record marks the round it read complete
    E       assert False
    E       AssertionError: verdicts --record marks the round it read complete
    E       assert False

### Call 70

Command:
    grep -n "    if not path.is_file() or not vouched(root, folder, path):" plugins/factory/scripts/factory.py; grep -n 'elif prev is None or n - 1 < first or not prev\["complete"\] or unarbitrated:' plugins/factory/scripts/factory.py
Exit: 0
Output:
    3372:    if not path.is_file() or not vouched(root, folder, path):
    2083:    elif prev is None or n - 1 < first or not prev["complete"] or unarbitrated:

### Call 71

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "hollow_mark" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed|FAILED" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [{'round': 1, 'kind': 'round', 'reviews': {'code': {'verdict': 'CHANGES', 'changes': ['tests/test_a.py:1: name the cas...ts': []}, 'behaviour': {'verdict': 'PASS', 'changes': [], 'preexisting': [], 'nits': []}, ...},
    E       assert [(1, True), (2, True)] == [(1, False), (2, True)]
    FAILED tests/test_factory_loop.py::test_an_unvouched_or_hollow_mark_finishes_nothing[by hand]
    1 failed, 1 passed, 259 deselected in 1.33s

### Call 72

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "hollow_mark" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed|FAILED" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [{'round': 1, 'kind': 'round', 'reviews': {'code': {'verdict': 'CHANGES', 'changes': ['tests/test_a.py:1: name the cas...ts': []}, 'behaviour': {'verdict': 'PASS', 'changes': [], 'preexisting': [], 'nits': []}, ...},
    E       assert [(1, True), (2, True)] == [(1, False), (2, True)]
    FAILED tests/test_factory_loop.py::test_an_unvouched_or_hollow_mark_finishes_nothing[hollow]
    1 failed, 1 passed, 259 deselected in 1.39s

### Call 73

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "never_narrows" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed|FAILED" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'round': 2, 'narrowed': False, 'decisions': ['D1'], 'delta': ['src/secret/key.py'], ...}
    E       assert 'the delta to...secret/key.py' == "round 1 isn'...d of this run"
    FAILED tests/test_factory_loop.py::test_a_finished_mark_never_narrows_a_review
    1 failed, 260 deselected in 1.06s

### Call 74

Command:
    git diff --stat; uv run --group dev pytest -q tests/test_factory_loop.py -k "finished_keeps or hollow_mark or never_narrows" 2>&1 | tail -1; python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:60]
        s = s.replace(old, new)
    rep('''    ticked or not, isn't added again. Then the record: every agent finding of every complete
        round, in `findings.md` beside notes.md (`write_findings()`), each nit left unfiled with its
        `Reason:` (`agent_findings()`)."""''', '''    ticked or not, isn't added again. Then the record: every agent finding of every finished
        round (`finished()`, 747 R13), in `findings.md` beside notes.md (`write_findings()`), each nit
        left unfiled with its `Reason:` (`agent_findings()`). "Complete" here and in the readers it
        calls means finished: complete, or marked finished before a reviewer joined (R12)."""''')
    rep('''    With no complete round, an existing file is left as it is.''', '''    With no finished round (`finished()`), an existing file is left as it is.''')
    rep('''    """Every distinct `(role, text)` the complete `rounds` raised, as the record's findings, in''',
        '''    """Every distinct `(role, text)` the finished `rounds` raised (`finished()`, 747 R13: each
        "complete" below means finished), as the record's findings, in''')
    rep('''    """The nits `role` raised in its latest complete build round before `rnd` (a restart's or an''',
        '''    """The nits `role` raised in its latest finished build round before `rnd` (a restart's or an''')
    p.write_text(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py -q
Exit: 0
Output:
     plugins/factory/scripts/factory.py | 309 +++++++++++++++++++++++++------------
     tests/test_autopilot.py            |   4 +-
     tests/test_factory_decisions.py    | 124 +++++++++++++++
     tests/test_factory_depth.py        |  30 ++--
     tests/test_factory_loop.py         | 123 +++++++++++++++
     5 files changed, 475 insertions(+), 115 deletions(-)
    6 passed, 255 deselected in 2.65s
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 75

Command:
    grep -n "^tools:" plugins/factory/agents/*.md; grep -n "agent_name\b" plugins/factory/scripts/factory.py | head -3; grep -n "^def agent_name" -A10 plugins/factory/scripts/factory.py; cat plugins/factory/prompts/common.md
Exit: 0
Output:
    ## weigh

    Weigh each open default in decisions.md, ${ids}, with exactly one line each: `- SETTLED: D<n>: <the reason, naming where the spec, the code or a round answers it>`; `- CONFIRM: D<n>: <what the build assumed, and why the person's yes at the

    ## weigh-unfollowed

    Some defaults are unfollowed: the build doesn't follow them yet, since no builder report after the one that raised each says `- BUILT:` for it. Never settle or carry one, but give each `- ESCALATED: D<n>: <why only the person can decide>`,

    ## weigh-bare

    These have no options yet: ${ids}. Under the ESCALATED line of each you escalate, give two to four indented `  - OPTION: <option> — <pros and cons>` lines, the default first, then one `  - WHY: <why the default was chosen>`.

    ## versions

    The person approved these versions in decisions.md: ${versions}. Build from each, and name each in your report on its own line, `- VERSION: D<n>: <the version you built from>`.

    ## direction

    The person directed this change in decisions.md (${ids}), each the person's word, given by them or worded by the supervisor and approved by them as shown:${words}A direction with a `- CLARIFIED FROM:` line under it in decisions.md is the ap

### Call 76

Command:
    sed -n "$(grep -n '^PROMPT_PARTS' plugins/factory/scripts/factory.py | cut -d: -f1),+40p" plugins/factory/scripts/factory.py; sed -n "$(grep -n '^def _task(' plugins/factory/scripts/factory.py | cut -d: -f1),+40p" plugins/factory/scripts/factory.py
Exit: 0
Output:
        refusal = prompt_refusal(task) or (state.get("again") and prompt_refusal("decided"))
        if refusal:
            return refusal
        planned = _task_prompt(root, folder, state, task, role, decided, revise, recheck)
        if isinstance(planned, str) or not _builds(task, role):
            return planned
        prompt, target, append = planned
        # Every builder task of the run is told the versions the person approved (274 R5).
        if TASK_ROLE.get(task) == "builder" and (versions := approved_versions(folder)):
            prompt += "\n\n" + prompt_part("common", "versions", versions=versions)
        if told := direction_text(state):
            prompt = f"{prompt}\n\n{told}" if prompt else told
        return f"{prompt}\n\n{check_line(folder)}", target, append


    def _task_prompt(
        root: Path,
        folder: Path,
        state: dict,
        task: str,

### Call 77

Command:
    grep -n '"land-diff"' plugins/factory/scripts/*.py; grep -n "^def land_diff\|def _land_fork\|def land_fork" -A20 plugins/factory/scripts/*.py | head -40
Exit: 0
Stages: 1 0
Output:
    plugins/factory/scripts/factory.py:9920:        "common": {"head": "rel root", "check": "script ident", "land-diff": "fork base",
    plugins/factory/scripts/factory.py:12451:    return prompt_part("common", "land-diff", fork=fork, base=base)

### Call 78

Command:
    sed -n 12425,12455p plugins/factory/scripts/factory.py; grep -n "land_diff_line\|_land_diff(" plugins/factory/scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
        the branch's tip, where a commit that landed since reads as one the change deleted: None when
        there is no merge base, for the caller to refuse (`_NO_FORK`)."""
        fork = _git(root, "merge-base", base, "HEAD")
        named = read_train(root)
        stacked_on = ((named or {}).get("changes") or {}).get(current_branch(root), {}).get("on")
        if named and stacked_on and current_branch(root) in train.train_live(named):
            # In a train the round stacked the change on the one before it, whose own changes are
            # never this change's to review: the diff starts where its own commits do.
            fork = stacked_on
        if not fork:
            return None
        return prompt_part("common", "land-diff", fork=fork, base=base)


    def _file_draft(root: Path, folder: Path, reply: str) -> dict:
        """Write a spec-writer's reply as `runs/spec-draft.md` and `runs/spec-questions.md`, each over
    plugins/factory/scripts/factory.py:12246:    reading the change's diff from the commit the round rebased it onto (`_land_diff()`); the
    plugins/factory/scripts/factory.py:12402:        if (diff := _land_diff(root, base)) is None:
    plugins/factory/scripts/factory.py:12424:    if (diff := _land_diff(root, base)) is None:
    plugins/factory/scripts/factory.py:12436:def _land_diff(root: Path, base: str) -> str | None:

### Call 79

Command:
    sed -n 12380,12425p plugins/factory/scripts/factory.py; grep -n "diff_line(" plugins/factory/scripts/*.py | head
Exit: 0
Stages: 1 0
Output:
                where / f"{role}.md",
                False,
            )
        reviews = {}
        for file in where.glob("*.md"):
            lines = file.read_text(encoding="utf-8").splitlines()
            found = (
                run_records.opening(lines, run_records.VERDICT_RE)
                if file.name != run_records.VERIFIED
                else None
            )
            if found:
                at, m = found
                changes = [c.group(1) for c in map(run_records.CHANGE_RE.match, lines[at + 1 :]) if c]
                reviews[file.stem] = {"verdict": m.group(1), "changes": changes}
        asked = [f"- {i}: {name}: {c}" for i, name, c in asked_changes(reviews)]
        if not asked:
            return f"landing round {n} asks for no change: there is nothing to verify"
        if (diff := _land_diff(root, base)) is None:
            return _NO_FORK.format(base=base)

### Call 80

Command:
    sed -n 1,60p tests/test_prompts.py; grep -n "^def test_\|_task(" tests/test_prompts.py | head -60
Exit: 0
Stages: 0 0
Output:
    798:def test_a_recorded_copy_fails_the_run_that_wrote_it(tmp_path) -> None:
    810:def test_every_recorded_copy_is_a_case() -> None:
    858:def test_no_prompt_prose_in_the_script() -> None:
    868:def test_every_prompt_part_is_rendered(tmp_path, monkeypatch) -> None:
    941:def test_a_prompt_file_that_doesnt_match_is_refused(
    963:def test_land_mend_is_refused_on_either_of_its_files(tmp_path, monkeypatch, name) -> None:
    974:def test_a_missing_prompt_file_is_a_refusal(tmp_path, monkeypatch) -> None:
    978:    refused = factory._task(case.root, case.folder, _state(), "build", "builder", None)
    987:def test_a_rework_prompt_names_each_unfollowed_default(tmp_path, monkeypatch, case) -> None:
    1001:def test_filled_text_is_never_read_as_a_placeholder(tmp_path, monkeypatch) -> None:
    1016:def test_a_crlf_prompt_file_gives_the_same_prompt(tmp_path, monkeypatch) -> None:
    1030:def test_prompts_are_read_from_the_plugin_alone(tmp_path, monkeypatch) -> None:
    1043:def test_prompt_files_hold_no_path() -> None:
    1054:def test_the_factory_readme_names_the_prompts_folder() -> None:
    1064:def test_a_decided_version_reaches_the_builders_prompt(tmp_path, monkeypatch) -> None:
    1088:def test_every_builder_prompt_names_the_approved_versions(tmp_path, monkeypatch) -> None:
    1105:def test_a_ledger_with_no_version_sends_todays_prompt(tmp_path, monkeypatch) -> None:
    1120:def test_a_version_mismatch_reaches_one_reviewer_as_a_change(tmp_path, monkeypatch) -> None:
    1140:def test_an_answered_round_tells_the_mismatch_to_its_own_reviewers(tmp_path, monkeypatch) -> None:
    1157:def test_the_approver_is_told_of_merge_base_checks_only_when_warned(tmp_path, monkeypatch) -> None:

### Call 81

Command:
    sed -n 60,200p tests/test_prompts.py
Exit: 0
Output:
            "untestable": [], "mend": [],
        }  # fmt: skip
        return {**state, **over}


    def _reviewed(rnd: int, **over) -> dict:
        """A state at round `rnd`, every round before it reviewed by every reviewer in `REVIEWS`."""
        rounds = [{"round": r, "reviews": REVIEWS, "verified": KEPT} for r in range(1, rnd + 1)]
        return _state(round=rnd, rounds=rounds, **over)


    def _spec_revise(c: Case) -> str:
        c.write(
            "decisions.md", "# Decisions\n\n- [x] R1 (person, revise): drop R3, it's out of scope\n"
        )
        return c.task(_state(next="spec"), "spec", "spec-writer", revise="R1")


    def _restart(c: Case, reconsider: bool, words: bool) -> str:
        tail = (

### Call 82

Command:
    grep -n "_land_task(\|_patch_task(\|patch_round.patch_task\|def _land_task" plugins/factory/scripts/*.py | head; grep -n "^LAND_TASKS\|^TASKS\b\|^TASKS =\|^TASK_ROLE" -A8 plugins/factory/scripts/factory.py | head -40
Exit: 0
Stages: 0 0
Output:
    9871-# The role each task runs as; `review`, `mend` and `land-review` are told theirs.
    9872:TASK_ROLE = {
    9873-    "spec": "spec-writer", "build": "builder", "fix": "builder", "arbitrate": "arbiter",
    9874-    "rework": "builder", "decided": "builder", "direct": "builder", "approve": "approver",
    9875-    "resolve": "builder",
    9876-    "train-resolve": "resolver", "land-arbitrate": "arbiter",
    9877-    "land-checks": "approver", "patch": "builder", "patch-fix": "builder",
    9878-    "patch-arbitrate": "arbiter", "marshal": "marshal",
    9879-}  # fmt: skip
    9880-# Each task's purpose, but those `purpose_of()` reads from the round (`ROUND_PURPOSE`).
    --
    9894:LAND_TASKS = (
    9895-    "resolve", "train-resolve", "land-review", "land-arbitrate", "land-mend",
    9896-    "land-checks", "land-reask", "marshal",
    9897-)  # fmt: skip
    9898-# The step `verdicts` must name for a task to run, so no step is taken out of turn.
    9899-TASK_STEP = {"build": "build", "fix": "fix", "review": "review", "arbitrate": "arbitrate",
    9900-             "rework": "rework", "approve": "approve", "direct": "direct"}  # fmt: skip
    9901-# What the builder resumes on when a task carries on its own session. Never `train-resolve`: the
    9902-# resolver is a session of its own, with every change in the train, not one change's builder.

### Call 83

Command:
    sed -n 640,800p tests/test_prompts.py; ls tests/prompts | head -80 | tr '\n' ' '
Exit: 0
Stages: 0 0 0
Output:
        reviewed in the diff, then the suite run again without it (502 R14)."""
        if record:
            path.parent.mkdir(exist_ok=True)
            path.write_text(told, encoding="utf-8", newline="\n")
            pytest.fail(f"recorded {path.name}: review it in the diff, then run again unrecorded")
        assert told == path.read_text(encoding="utf-8")


    @pytest.mark.parametrize("name", sorted(CASES))
    def test_every_prompt_matches_its_recorded_copy(name, tmp_path, monkeypatch) -> None:
        """164 R2, R3: each task's prompt, and each branch of it, byte for byte the recorded copy."""
        told = _render(name, tmp_path, monkeypatch)
        record = bool(os.environ.get("SDLC_RECORD_PROMPTS"))
        _check_recorded(told, RECORDED / f"{name}.txt", record)


    def test_a_recorded_copy_fails_the_run_that_wrote_it(tmp_path) -> None:
        """502 R14: record mode writes the copy and then fails, saying so; unrecorded, a copy that
        matches passes and one that differs fails."""
    approve-autopilot.txt approve-checks-base.txt approve-defaults-bare.txt approve-defaults-unfollowed.txt approve-defaults.txt approve-directed.txt approve-exhausted.txt approve-irreversible.txt approve-person.txt approve-stuck.txt approve-un

### Call 84

Command:
    sed -n 11838,11862p plugins/factory/scripts/factory.py; grep -n "^def _builds" -A8 plugins/factory/scripts/factory.py
Exit: 0
Output:
            return f"verdicts says {state['next']!r}, not {step!r}"
        rnd = state["round"]
        reviews_dir = folder / "reviews" / f"round-{rnd}"
        if task in LAND_TASKS:
            return _land_task(root, folder, task, role)
        if task in PATCH_TASKS:
            return patch_round._patch_task(root, folder, task, role)
        if task == REASK:
            return _reask_prompt(root, folder, state, role, head, rel)
        # The design notes in the change's checkout (486 R4): a draft and a revision end with them,
        # never a recheck.
    11774:def _builds(task: str, role: str | None) -> bool:
    11775-    """Whether `task` run as `role` is a builder step of the build's loop, never the landing's or a
    11776-    patch round's, which names its own direction (456): the steps that carry the person's
    11777-    directions (273 R2)."""
    11778-    builder = TASK_ROLE.get(task) == "builder" or (task in ("mend", REASK) and role == "builder")
    11779-    return builder and task not in LAND_TASKS and task not in PATCH_TASKS
    11780-
    11781-
    11782-def decided_after_decision(folder: Path, decided: str) -> str:

### Call 85

Command:
    grep -n "edit_problems(" plugins/factory/scripts/*.py; sed -n "$(grep -n '^def _session_files' plugins/factory/scripts/factory.py | cut -d: -f1),+45p" plugins/factory/scripts/factory.py; grep -n "^def _git_call" -A25 plugins/factory/scripts/factory.py | head -35; grep -n "^def work_rel" -A6 plugins/factory/scripts/*.py
Exit: 0
Output:
    837-    if cls == "keep" and memo is not None and key in memo:
    838-        return memo[key]
    839-    if cls == "write":
    840-        _git_forget()
    841-    try:
    842-        done = subprocess.run(
    843-            ["git", "-C", str(root), *args], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
    844-            encoding="utf-8", env=git_env(),
    845-        )  # fmt: skip
    846-        answer = (done.returncode, done.stdout)
    847-    except FileNotFoundError:
    848-        answer = (-1, "")
    849-    if cls == "keep" and memo is not None:
    plugins/factory/scripts/factory.py:1568:def work_rel(root: Path) -> str:
    plugins/factory/scripts/factory.py-1569-    """The change folder, relative to the checkout: `.sdlc/work`, as `sdlc.py`'s `work_rel()` says,
    plugins/factory/scripts/factory.py-1570-    kept here because this script never imports that one."""
    plugins/factory/scripts/factory.py-1571-    return ".sdlc/work"
    plugins/factory/scripts/factory.py-1572-
    plugins/factory/scripts/factory.py-1573-
    plugins/factory/scripts/factory.py-1574-def max_runs(cfg: dict) -> int:

### Call 86

Command:
    sed -n "$(grep -n '^def _busy' plugins/factory/scripts/factory.py | cut -d: -f1),+50p" plugins/factory/scripts/factory.py; grep -n "SESSION_NAME =\|STOP_NAME =\|BUSY_NAME =\|SESSION_GLOB =" plugins/factory/scripts/*.py; grep -rn "_live_sessions\|SESSION_NAME" tests/test_factory_stop.py | head -8
Exit: 0
Output:
                with suppress(OSError):
                    os.write(fd, str(os.getpid()).encode("ascii"))
                BUSY_HELD.clear()
                BUSY_HELD.update(change=folder.name, token=<redacted>
            yield
        finally:
            if held:
                BUSY_HELD.clear()
                BUSY_HELD.update(before)
            with suppress(OSError):
                if held:
                    _unlock(fd)
            os.close(fd)
            with suppress(OSError):
    plugins/factory/scripts/factory.py:7385:SESSION_NAME = "sdlc-factory-session-{}.{}.json"
    plugins/factory/scripts/factory.py:7386:STOP_NAME = "sdlc-factory-stop-{}.{}.json"
    tests/test_factory_stop.py:374:        self.record = common / factory.SESSION_NAME.format(change, token)
    tests/test_factory_stop.py:431:    dead = _common(root) / factory.SESSION_NAME.format(NAME, "dead00000000")
    tests/test_factory_stop.py:481:        common / factory.SESSION_NAME.format(NAME, "222222222222"),
    tests/test_factory_stop.py:521:    assert {"cmd_stop", "_live_sessions", "_ticket_alive", "_write_atomic"} <= seen, seen

### Call 87

Command:
    sed -n 355,400p tests/test_factory_stop.py; grep -n "def cost_rows" -A15 plugins/factory/scripts/factory.py; grep -n "^def record_cost" -A30 plugins/factory/scripts/factory.py | grep -n "started\|ended\|row\[" | head
Exit: 0
Stages: 0 0 0
Output:
            h.close()
    11666:def cost_rows(folder: Path) -> list[dict]:
    11667-    """The rows of the change's `runs/costs.jsonl` so far, each a dict; a line that isn't one is
    11668-    skipped, as `run_cost()` skips it."""
    11669-    path = folder / run_records.COSTS
    11670-    rows = []
    11671-    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
    11672-        try:
    11673-            row = json.loads(line)
    11674-        except ValueError:
    11675-            continue
    11676-        if isinstance(row, dict):
    11677-            rows.append(row)
    11678-    return rows
    11679-
    11680-
    11681-def record_cost(
    3:11683-    started: str | None = None, ended: str | None = None, tagged: dict | None = None,
    8:11688-    the model was, `person` or `config` (454 R6), when it `started` and `ended` (`_utc_now()`'s
    14:11694-    times = {k: v for k, v in (("started", started), ("ended", ended)) if v}

### Call 88

Command:
    sed -n 455,500p plugins/factory/scripts/patch_round.py; grep -rn "edit_problems\|EDITED" tests/test_patch*.py | head -5; ls tests | grep -i patch
Exit: 0
Stages: 0 0
Output:
            return stop(edits[0], edits)
        report = factory.patch_path(folder, k, "report")
        if not report.is_file():
            return {**out, "next": "build"}
        mended_ = patch_mended(folder, k)
        if problems := factory.evidence.evidence_problems(root, folder, report, "builder"):
            if "builder" in mended_:
                return stop(f"the builder's report still fails its evidence after its mend: "
                            f"{problems[0]}", problems)  # fmt: skip
            return {**out, "next": "mend", "mend": ["builder"], "problems": problems}
        if unbuilt := unbuilt_in_report(folder, k, ask):
            ids = ", ".join(unbuilt)
            where = report.relative_to(folder).as_posix()
            problem = f"{where}: {factory.NO_BUILT} {ids}, answers patch round {k} was given"
            if "builder" in mended_:
                return stop(f"the builder's report still names no - BUILT: line for {ids} after its "
                            "mend", [problem])  # fmt: skip
    tests/test_patch_round.py:459:    monkeypatch.setattr(factory, "edit_problems", lambda r, f: ["runs/edited.md: decisions.md"])
    test_patch_lifecycle.py
    test_patch_round.py

### Call 89

Command:
    sed -n 430,475p tests/test_patch_round.py; grep -n "^def patch_verdicts\|^def cmd_patch_verdicts\|^def _patch_verdicts" plugins/factory/scripts/patch_round.py; grep -n "^def _patched\|^def _open_patch\|^def _opened" -A20 tests/test_patch_round.py | head -40
Exit: 0
Stages: 1 0
Output:
        _report(edited, 1, "D1")
        monkeypatch.setattr(factory, "edit_problems", lambda r, f: ["runs/edited.md: decisions.md"])
        assert _verdicts(edited, capsys)["why"] == "runs/edited.md: decisions.md"
        monkeypatch.undo()
        monkeypatch.setattr(factory.evidence, "evidence_problems", lambda *a, **k: [])
        factory.patch_path(_folder(edited), 1, "gate").write_text("GATE: PASS\n", encoding="utf-8")
        assert "isn't a record the script wrote" in _verdicts(edited, capsys)["why"]


    def test_a_stopped_reviews_changes_are_offered_as_the_next_rounds_kept(
        tmp_path, capsys, no_evidence_check
    ) -> None:
        """R9, R14: a patch round stopped on a review's changes offers them to the next as kept lines,
        `patch-<k>: <role>: <change>`, until a round's ask names them."""
        root = _ready(tmp_path)
        _on_main(root, "[patch]\nreview_lines = 0\n")
        assert _patch(root, capsys)[0] == 0
        _src(root)
    449:def patch_verdicts(root: Path, folder: Path, cfg: dict) -> dict:
    973:def cmd_patch_verdicts(root: Path, ident: str, record: bool) -> int:

### Call 90

Command:
    grep -n "^from factory_helpers\|^import" tests/test_factory_edits.py; grep -n "_from_main" tests/factory_helpers.py | head -2; grep -n "def _common" tests/test_factory_stop.py
Exit: 0
Output:
    10:import hashlib
    13:import pytest
    14:from factory_helpers import NAME, _build_report, _change, _git, _round, _run, _verdicts, factory
    287:def _from_main(tmp_path: Path, stage: str = "design") -> tuple[Path, Path]:
    198:def _common(root: Path) -> Path:

### Call 91

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_edits.py")
    s = p.read_text()
    s = s.replace('''import hashlib
    from pathlib import Path

    import pytest
    from factory_helpers import NAME, _build_report, _change, _git, _round, _run, _verdicts, factory
    ''', '''import hashlib
    import json
    import os
    import re
    import shutil
    import subprocess
    from pathlib import Path

    import pytest
    from factory_helpers import (
        NAME,
        _build_report,
        _change,
        _from_main,
        _git,
        _round,
        _run,
        _verdicts,
        factory,
    )
    ''', 1)
    s += r'''


    # ---------------------------------------------------------------- a session that may not edit (747)


    def _reviewing(tmp_path: Path, stage: str = "design") -> Path:
        """Change 008's own worktree, whose `.git` is a file naming the main checkout's git folder as
        a real run's is: a commit on its branch past the base, round 1 reviewed but for `code`, and
        `README.md` changed and unstaged, the change's own work. The worktree."""
        _, tree = _from_main(tmp_path, stage)
        (tree / "README.md").write_text("a repo, v2\n", encoding="utf-8")
        _git(tree, "commit", "-q", "-am", "v2")
        (tree / "README.md").write_text("a repo, v3\n", encoding="utf-8")
        _round(tree, 1, code="PASS")
        (_folder(tree) / "reviews" / "round-1" / "code.md").unlink()
        return tree


    def _stash(tree: Path) -> None:
        _git(tree, "stash", "-q")


    def _stage_from_a_copy(tree: Path) -> None:
        """What a reviewer did to run the old code: copy the worktree, then check an old file out in
        the copy, whose `.git` file names this worktree's git folder."""
        copy = tree.parent / "copy"
        shutil.copytree(tree, copy)
        _git(copy, "checkout", "HEAD~1", "--", "README.md")


    def _review_session(monkeypatch, edit, calls: list[dict] | None = None) -> dict:
        """Stand in for a reviewer's `_claude()`: run `edit`, then reply PASS with `calls` as its
        stream's. What the worktree held as the session ended, as `left`."""
        seen: dict = {}

        def session(argv, cwd):
            edit()
            seen["left"] = factory.worktree_reading(Path(cwd))
            return 0, ["VERDICT: PASS\n"], None, None, list(calls or [])

        monkeypatch.setattr(factory, "_claude", session)
        return seen


    def _moved(tree: Path) -> Path:
        [record] = (_folder(tree) / "runs").glob("moved.*.md")
        return record


    def _review_code(tree: Path, capsys) -> tuple[int, dict]:
        return _run(capsys, factory.cmd_agent, tree, "008", "review", "code", None)


    def test_a_reviewer_that_stashes_stops_the_run(tmp_path, capsys, monkeypatch) -> None:
        """747 R1: a reviewer's session that runs `git stash` on the change's work outside its folder
        has its reply filed, leaves the vouched `runs/moved.<session>.md` naming the path as moved in
        the files, and `agent` exits 1 naming it."""
        tree = _reviewing(tmp_path)
        _review_session(monkeypatch, lambda: _stash(tree))
        code, out = _review_code(tree, capsys)
        assert code == 1 and "README.md" in out["problem"], out
        assert (_folder(tree) / "reviews" / "round-1" / "code.md").is_file(), "the reply is filed"
        record = _moved(tree)
        assert record.name == f"moved.{out['session']}.md"
        assert factory.vouched(tree, _folder(tree), record)
        assert "MOVED: README.md (files)\n" in record.read_text(encoding="utf-8")


    def test_a_reviewer_that_stages_from_a_copy_stops_the_run(tmp_path, capsys, monkeypatch) -> None:
        """747 R1: a reviewer that copies the worktree and checks an old file out in the copy stages
        it in this worktree's index, the file itself left alone: that is a move in the index."""
        tree = _reviewing(tmp_path)
        _review_session(monkeypatch, lambda: _stage_from_a_copy(tree))
        code, out = _review_code(tree, capsys)
        assert (tree / "README.md").read_text(encoding="utf-8") == "a repo, v3\n"
        assert code == 1 and "README.md" in out["problem"], out
        assert "MOVED: README.md (index)\n" in _moved(tree).read_text(encoding="utf-8")


    class _Sibling:
        """A sibling reviewer's `agent` as it runs: its busy lock held and its session record."""

        def __init__(self, tree: Path, row: dict) -> None:
            common = factory._slot_dir(tree)
            lock = common / factory.run_records.BUSY_NAME.format(NAME, "aaaaaaaaaaaa")
            self.fd = os.open(lock, os.O_RDWR | os.O_CREAT, 0o644)
            assert factory._try_lock(self.fd)
            record = common / factory.SESSION_NAME.format(NAME, "aaaaaaaaaaaa")
            record.write_text(json.dumps(row) + "\n", encoding="utf-8")

        def close(self) -> None:
            factory._unlock(self.fd)
            os.close(self.fd)


    def test_the_moved_record_names_who_ran_and_its_undo_puts_it_back(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """747 R2: the record names what moved, the session it moved during, every other session that
        ran meanwhile as running and never as the mover, the git commands its own stream ran, and the
        undo, each line of which, run, puts both readings back as they were."""
        tree = _reviewing(tmp_path)
        folder = _folder(tree)
        first = factory.worktree_reading(tree)
        costs = folder / factory.run_records.COSTS
        rows = [
            {"session": "s-test", "role": "test", "started": "2000-01-01T00:00:00Z",
             "ended": "2999-01-01T00:00:00Z"},
            {"session": "s-old", "role": "docs", "started": "2000-01-01T00:00:00Z",
             "ended": "2000-01-01T00:00:01Z"},
        ]  # fmt: skip
        costs.parent.mkdir(parents=True, exist_ok=True)
        costs.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
        sibling = _Sibling(tree, {"role": "behaviour", "task": "review", "round": 1,
                                  "session": "s-behaviour", "started": "x"})  # fmt: skip
        ran = [{"command": "git stash", "exit": 0, "why": None, "output": ""},
               {"command": "ls src", "exit": 0, "why": None, "output": ""}]  # fmt: skip
        try:
            _review_session(monkeypatch, lambda: _stash(tree), ran)
            code, out = _review_code(tree, capsys)
        finally:
            sibling.close()
        assert code == 1, out
        assert "behaviour" not in out["problem"] and "test" not in out["problem"], out
        text = _moved(tree).read_text(encoding="utf-8")
        lines = text.splitlines()
        assert f"DURING: code, task review, session {out['session']}" in text, text
        running = [x for x in lines if x.startswith("RUNNING: ")]
        assert any("behaviour" in x and "s-behaviour" in x for x in running), running
        assert any("s-test" in x for x in running) and not any("s-old" in x for x in running)
        assert [x for x in lines if x.startswith("RAN: ")] == ["RAN: git stash"], lines
        assert any(x.startswith("STASH: ") for x in lines), "the stash's new top, as a fact"
        undo = [x[len("UNDO: ") :] for x in lines if x.startswith("UNDO: ")]
        assert undo, text
        for command in undo:
            subprocess.run(["sh", "-c", command], cwd=tree, check=True)
        now = factory.worktree_reading(tree)
        assert factory.moved_paths(tree, first, now) == {"files": [], "index": []}
        assert (tree / "README.md").read_text(encoding="utf-8") == "a repo, v3\n"


    def test_a_moved_record_is_a_stop_until_the_person_clears_it(tmp_path, capsys, monkeypatch) -> None:
        """747 R3: `verdicts`, `land-verdicts` and a patch round's verdicts each read a moved record as
        a stop, never mended, naming the paths; once the person runs its undo and removes it, the
        step from before comes back; and one written by hand is a stop too."""
        tree = _reviewing(tmp_path)
        folder = _folder(tree)
        _review_session(monkeypatch, lambda: _stash(tree))
        assert _review_code(tree, capsys)[0] == 1
        record = _moved(tree)
        out = _verdicts(tree, capsys)
        assert out["next"] == "stop" and out["way"] != "mend", out
        assert any("README.md" in p and record.name in p for p in out["problems"]), out["problems"]
        (folder / "decision.md").write_text("DECISION: READY\n\nFine.\n", encoding="utf-8")
        (folder / "reviews" / "land-1").mkdir(parents=True)
        _, landing = _run(capsys, factory.landing.cmd_land_verdicts, tree, "008")
        assert landing["next"] == "stop" and any("README.md" in p for p in landing["problems"])
        monkeypatch.setattr(factory, "patch_state", lambda root, f: {"round": 1, "state": "running"})
        monkeypatch.setattr(factory, "patch_asks", lambda root, f: {1: {}})
        cfg = factory.load_config(tree)[0]
        patch = factory.patch_round.patch_verdicts(tree, folder, cfg)
        assert patch["next"] == "stop" and "README.md" in patch["why"], patch
        for line in record.read_text(encoding="utf-8").splitlines():
            if line.startswith("UNDO: "):
                subprocess.run(["sh", "-c", line[len("UNDO: ") :]], cwd=tree, check=True)
        record.unlink()
        assert factory.edit_problems(tree, folder) == []
        assert factory.patch_round.patch_verdicts(tree, folder, cfg)["next"] == "build"
        _, landing = _run(capsys, factory.landing.cmd_land_verdicts, tree, "008")
        assert not any("moved" in p for p in landing["problems"]), landing
        (folder / "decision.md").unlink()
        out = _verdicts(tree, capsys)
        assert out["next"] != "stop", out
        record.write_text("MOVED: README.md (files)\n", encoding="utf-8")
        [problem] = factory.edit_problems(tree, folder)
        assert "isn't a record the script wrote" in problem, problem
        assert _verdicts(tree, capsys)["next"] == "stop"


    @pytest.mark.usefixtures("as_the_person")
    @pytest.mark.portable
    def test_what_the_script_and_a_reading_git_do_never_trip_the_check(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """747 R4: git commands that only read (a `git status` refreshing the index's stat cache
        among them), a sibling's reply and costs row written in the folder, and the person's
        direction told meanwhile are no move: the session exits 0 and leaves no record."""
        tree = _reviewing(tmp_path, stage="build")
        folder = _folder(tree)

        def meanwhile() -> None:
            (tree / "README.md").touch()
            for args in (("status",), ("diff",), ("log", "--oneline")):
                _git(tree, *args)
            (folder / "reviews" / "round-1" / "test.md").write_text("VERDICT: PASS\n", "utf-8")
            with (folder / factory.run_records.COSTS).open("a", encoding="utf-8") as f:
                f.write(json.dumps({"session": "s-t", "role": "test"}) + "\n")
            (folder / "runs" / "tell.md").write_text("Keep the screen.", encoding="utf-8")
            assert factory.cmd_tell(tree, "008", "direction") == 0

        _review_session(monkeypatch, meanwhile)
        code, out = _review_code(tree, capsys)
        assert code == 0 and "problem" not in out, out
        assert not list((folder / "runs").glob("moved.*")), "nothing moved"


    def test_the_check_puts_nothing_back_itself(tmp_path, capsys, monkeypatch) -> None:
        """747 R5: once `agent` returns on R1's stash case, the worktree is as the session left it,
        and the stash list as it was then: the check names the undo and runs none of it."""
        tree = _reviewing(tmp_path)
        seen = _review_session(monkeypatch, lambda: _stash(tree))
        assert _review_code(tree, capsys)[0] == 1
        assert factory.moved_paths(tree, seen["left"], factory.worktree_reading(tree)) == {
            "files": [],
            "index": [],
        }
        assert len(_git(tree, "stash", "list").splitlines()) == 1


    def test_a_run_in_flight_needs_no_new_record(tmp_path, capsys) -> None:
        """747 R6: a change folder built before this change, with no moved record and no finished
        mark, reads the same next step and reviewers before any record is written and after
        `verdicts --record` writes its marks."""
        tree = _reviewing(tmp_path)
        folder = _folder(tree)
        _round(tree, 1, code="CHANGES")
        (folder / "reviews" / "round-1" / "verified.md").write_text(
            "- KEPT: code: code fix 1\n", encoding="utf-8"
        )
        _build_report(tree, 2)
        assert not list(folder.rglob("moved.*")) and not list(folder.rglob("*.finished"))
        before = _verdicts(tree, capsys)
        assert _run(capsys, factory.cmd_verdicts, tree, "008", before["head"], True)[0] == 0
        assert (folder / "build" / "round-1.finished").is_file()
        after = _verdicts(tree, capsys)
        keys = ("next", "round", "reviewers", "missing", "depth", "problems")
        assert {k: after[k] for k in keys} == {k: before[k] for k in keys}, (before, after)
        assert before["next"] == "review" and before["round"] == 2, before


    # ---------------------------------------------------------------- the old code, safely (747)


    def _tools(agent: Path) -> list[str]:
        line = next(x for x in agent.read_text(encoding="utf-8").splitlines() if x.startswith("tools:"))
        return [t.strip() for t in line[len("tools:") :].split(",")]


    def test_shell_roles_are_every_agent_with_a_shell_that_may_not_edit() -> None:
        """747 R7: `SHELL_ROLES` is every role outside `EDITS_ROLES` whose agent's `tools:` line names
        `Bash` or `PowerShell`, read from the agents' own files."""
        agents = factory.FACTORY_SCRIPT.parents[1] / "agents"
        want = {
            a.stem.removeprefix("reviewer-")
            for a in agents.glob("*.md")
            if {"Bash", "PowerShell"} & set(_tools(a))
        } - set(factory.EDITS_ROLES)
        assert sorted(factory.SHELL_ROLES) == sorted(want), want
        assert set(factory.SHELL_ROLES) == {"arbiter", "code", "behaviour", "docs", "security", "test"}


    def test_a_git_command_in_the_old_code_s_folder_leaves_the_worktree_alone(tmp_path) -> None:
        """747 R9: the POSIX command the `before` part gives extracts the base's code into a folder
        with no `.git`, where `git checkout`, `git stash` and `git add -A` each fail as outside a
        repository, and the worktree's files and index are as they were."""
        tree = _reviewing(tmp_path)
        fork = _git(tree, "merge-base", "HEAD", "main")
        part = factory.prompt_part("common", "before", fork=fork)
        [command] = re.findall(r"`(d=\$\(mktemp -d\)[^`]*)`", part)
        first = factory.worktree_reading(tree)
        made = subprocess.run(
            ["sh", "-c", command + ' && printf %s "$d"'], cwd=tree, capture_output=True, text=True,
            check=True,
        )  # fmt: skip
        old = Path(made.stdout)
        assert (old / "README.md").read_text(encoding="utf-8") == "a repo\n", "the base's code"
        assert not (old / ".git").exists()
        for args in (("checkout", "HEAD", "--", "README.md"), ("stash",), ("add", "-A")):
            done = subprocess.run(["git", *args], cwd=old, capture_output=True, text=True)
            assert done.returncode != 0 and "not a git repository" in done.stderr, (args, done)
        now = factory.worktree_reading(tree)
        assert factory.moved_paths(tree, first, now) == {"files": [], "index": []}
    '''
    p.write_text(s)
    EOF
    uv run --group dev ruff check tests/test_factory_edits.py; uv run --group dev ruff format tests/test_factory_edits.py -q; uv run --group dev pytest -q tests/test_factory_edits.py -k "747 or stashes or stages_from or moved_record or reading_git or puts_nothing or in_flight or shell_roles or old_code" 2>&1 | grep -E "^E  .*(Error|assert)|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    All checks passed!
    E       AttributeError: module 'factory_under_test' has no attribute 'worktree_reading'
    E       AttributeError: module 'factory_under_test' has no attribute 'worktree_reading'
    E       AttributeError: module 'factory_under_test' has no attribute 'worktree_reading'
    E       AttributeError: module 'factory_under_test' has no attribute 'worktree_reading'
    E       AttributeError: module 'factory_under_test' has no attribute 'worktree_reading'
    E       AttributeError: module 'factory_under_test' has no attribute 'worktree_reading'
    E       AssertionError: assert False
    E       AttributeError: module 'factory_under_test' has no attribute 'SHELL_ROLES'
    E       KeyError: 'before'
    9 failed, 19 deselected in 3.43s
    [This command modified 1 file you've previously read: tests/test_factory_edits.py. Call Read before editing.]

### Call 92

Command:
    grep -n "^import shlex\|^import re$\|^import shlex" plugins/factory/scripts/factory.py; grep -n "def _git_class" -A25 plugins/factory/scripts/factory.py | grep -n "ls-files\|diff-tree\|rev-parse\|KEEP\|keep" | head; sed -n 390,410p plugins/factory/scripts/run_state.py
Exit: 0
Output:
            problems += reasonless
            mendable.setdefault("approver", []).extend(reasonless)
        # Each role is mended once a round, then asked afresh once (264, `runs/mended`'s two kinds of
        # line): `owed` is every reply problem, `left` the roles with a mend left, `spent` those whose
        # mend is used and whose reask isn't. A role with both used is the person's to ship by hand.
        rnd = last["round"] if last else 0
        # An agent's edit of the person's ledger or the spec: the person's to restore, never mended.
        problems += factory.edit_problems(root, folder)
        # A session the person stopped (629): theirs to run again, behind the rerun's yes.
        problems += person_stop_problems(root, folder)
        # A register edited on the branch, which the landing would refuse: stopped before a gate or a
        # reviewer reads the round (412), the person's or the resumed builder's to put back.
        problems += register_problems(root, folder)
        owed = {role: found for role, found in mendable.items() if found}
        mends, reasks = factory.mended(folder), factory.reasked(folder)

        def key(role: str) -> tuple[str, int]:
            return role, built if role == "builder" else rnd

        left = [r for r in owed if key(r) not in mends]

### Call 93

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)

    # edit_problems: split, add the moved records
    rep('''def edit_problems(root: Path, folder: Path) -> list[str]:
        """The stop an `EDITED` record in change `folder` is, one problem a file it names, for
        `verdicts` and `land-verdicts`: never mended, since only the person restores the file. A
        record the ledger doesn't vouch for is a stop too. A section's `COPY:` is offered to restore
        from only while its hash is the section's `WAS:`: a copy the agent replaced, or wrote ahead of
        the script, is never one."""
        path = folder / EDITED''', '''def edit_problems(root: Path, folder: Path) -> list[str]:
        """The stop an `EDITED` record in change `folder` is, one problem a file it names, and the
        stop each moved record is (`moved_problems()`, 747 R3), for `verdicts`, `land-verdicts` and a
        patch round's verdicts: never mended, since only the person restores what moved. A record the
        ledger doesn't vouch for is a stop too. A section's `COPY:` is offered to restore from only
        while its hash is the section's `WAS:`: a copy the agent replaced, or wrote ahead of the
        script, is never one."""
        return _edited_problems(root, folder) + moved_problems(root, folder)


    def _edited_problems(root: Path, folder: Path) -> list[str]:
        """`edit_problems()`' reading of the `EDITED` record alone."""
        path = folder / EDITED''')

    # the helpers, before person_stop
    rep('''def person_stop(
        root: Path, folder: Path, role: str, task: str, rnd: int | None, session: str
    ) -> str | None:''', '''def worktree_reading(root: Path) -> dict | None:
        """The worktree as a session finds or leaves it (747 R1): `tree`, its files as
        `worktree_tree()` writes them; `index`, each path's entries as `git ls-files --stage` lists
        them, `(mode, object, stage)`, which hold no stat data, so the cache refresh a `git status`
        writes leaves them as they were (R4); and `stash`, `refs/stash`'s commit or None. Read past
        the git memo; None when the files or the index can't be read."""
        _git_forget()
        tree = worktree_tree(root)
        listed = _git_z(root, "ls-files", "--stage", "-z")
        if tree is None or listed is None:
            return None
        index: dict[str, tuple[tuple[str, str, str], ...]] = {}
        for entry in listed:
            meta, _, path = entry.partition("\\t")
            mode, obj, stage = meta.split()
            index[path] = (*index.get(path, ()), (mode, obj, stage))
        stash = _git(root, "rev-parse", "-q", "--verify", "refs/stash")
        return {"tree": tree, "index": index, "stash": stash}


    def _tree_moves(root: Path, before: str, after: str) -> list[tuple[str, str]] | None:
        """Each path whose file differs between trees `before` and `after`, as `(status, path)` from
        `git diff-tree --name-status` (`A` added, `D` deleted, `M` or `T` changed), with no rename
        read; None when git can't compare them."""
        if before == after:
            return []
        fields = _git_z(root, "diff-tree", "-r", "--name-status", "-z", "--no-renames", before, after)
        if fields is None:
            return None
        return list(zip(fields[0::2], fields[1::2], strict=False))


    def moved_paths(root: Path, before: dict, after: dict) -> dict[str, list[str]] | None:
        """What moved between two `worktree_reading()`s (747 R1): `files`, the paths whose file
        differs, and `index`, those whose entries differ, each leaving out every path under
        `work_rel()`, where the script and the person write while a session runs (R4). None when the
        trees can't be compared."""
        own = work_rel(root) + "/"
        moves = _tree_moves(root, before["tree"], after["tree"])
        if moves is None:
            return None
        files = [path for _, path in moves if not path.startswith(own)]
        index = sorted(
            path for path in set(before["index"]) | set(after["index"])
            if before["index"].get(path) != after["index"].get(path) and not path.startswith(own)
        )  # fmt: skip
        return {"files": files, "index": index}


    def _undo_lines(root: Path, before: dict, after: dict, moved: dict) -> list[str]:
        """The record's `UNDO:` lines, one command for each moved path, the index's first, then
        `HAND:` for an unmerged entry, which only the person restores (747 R2)."""
        lines = []
        for path in moved["index"]:
            was, now = before["index"].get(path, ()), after["index"].get(path, ())
            if any(stage != "0" for _, _, stage in (*was, *now)):
                lines.append(f"HAND: {path}: unmerged, so restore its index entries by hand")
            elif was:
                mode, obj, _ = was[0]
                lines.append(f"UNDO: git update-index --add --cacheinfo {shlex.quote(f'{mode},{obj},{path}')}")
            else:
                lines.append(f"UNDO: git rm --cached -q -f -- {shlex.quote(path)}")
        own = work_rel(root) + "/"
        for status, path in _tree_moves(root, before["tree"], after["tree"]) or []:
            if path.startswith(own):
                continue
            if status == "A":
                lines.append(f"UNDO: rm -f -- {shlex.quote(path)}")
            else:
                source = f"--source={before['tree']}"
                lines.append(f"UNDO: git restore {source} --worktree -- {shlex.quote(path)}")
        return lines


    def session_moves(
        root: Path,
        folder: Path,
        role: str,
        task: str,
        session: str,
        before: dict | None,
        started: str,
        calls: list[dict] | None,
    ) -> tuple[str | None, str | None]:
        """The stop a session of a role that may not edit is when the worktree's files or index moved
        while it ran (747 R1), from `before`, its reading as the session started, to one read now:
        `(problem, None)` with the vouched `runs/moved.<session>.md` written, `(None, None)` when
        nothing moved, or `(None, "unwatched: <why>")` when a reading couldn't be taken, which stops
        nothing. The record names each moved path and where it moved, the session it moved during,
        every other session of the change that ran meanwhile as running, never as the mover (live,
        `_live_sessions()`, or ended within the span, `cost_rows()`), each command with `git` in it
        this session's own stream ran (`calls`), the stash's new top as a fact, and the undo (R2).
        The check moves nothing itself: its writes are the record, its ledger line and the
        unreferenced objects `worktree_tree()` writes (R5)."""
        if before is None:
            return None, "unwatched: the worktree couldn't be read as the session started"
        after = worktree_reading(root)
        ended = _utc_now()
        moved = moved_paths(root, before, after) if after is not None else None
        if moved is None:
            return None, "unwatched: the worktree couldn't be read as the session ended"
        if not moved["files"] and not moved["index"]:
            return None, None
        paths = list(dict.fromkeys([*moved["files"], *moved["index"]]))
        where = {p: " and ".join(k for k in ("files", "index") if p in moved[k]) for p in paths}
        lines = [f"MOVED: {p} ({where[p]})" for p in paths]
        lines.append(f"DURING: {role}, task {task}, session {session}, {started} to {ended}")
        running: dict[str, str] = {}
        common = _slot_dir(root)
        for row in _live_sessions(common, folder.name) if common else []:
            running.setdefault(str(row.get("session")), f"{row.get('role')}, task {row.get('task')}")
        for row in cost_rows(folder):
            if str(row.get("started") or "") <= ended and str(row.get("ended") or "") >= started:
                running.setdefault(str(row.get("session")), f"{row.get('role')}, task {row.get('task')}")
        running.pop(session, None)
        lines += [f"RUNNING: {who}, session {sid}" for sid, who in running.items()] or ["RUNNING: none"]
        for call in calls or []:
            command = " ".join(str(call.get("command") or "").splitlines())
            if "git" in command:
                lines.append(f"RAN: {command}")
        if after["stash"] != before["stash"]:
            lines.append(f"STASH: {after['stash'] or 'none'}")
        lines += _undo_lines(root, before, after, moved)
        lines.append(
            f"KEPT: the UNDO lines read tree {before['tree']}, which nothing references, so they hold "
            "until `git gc` prunes it (gc.pruneExpire, two weeks by default)"
        )
        text = "\\n".join(lines) + "\\n"
        tag = re.sub(r"[^A-Za-z0-9-]", "_", session)
        path = folder / "runs" / MOVED.format(tag)
        rel = path.relative_to(folder).as_posix()
        stop = (
            f"{', '.join(paths)} moved in the worktree while the {role} ran ({task}), an agent that "
            "may not edit"
        )
        try:
            _vouch(root, folder, path, text)
        except OSError as e:
            return f"{stop}; and its record couldn't be written: {e}", None
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\\n")
        return f"{stop}: see {rel}, whose UNDO lines put it back", None


    def moved_problems(root: Path, folder: Path) -> list[str]:
        """The stop each `runs/moved.*.md` in change `folder` is (747 R3): its paths, each named
        once across the records, since parallel reviewers that saw one move each write one, and how
        to clear it; a record the ledger doesn't vouch for is a stop too."""
        problems, shown = [], set()
        for path in sorted(folder.glob(f"runs/{MOVED.format('*')}")):
            rel = path.relative_to(folder).as_posix()
            if not vouched(root, folder, path):
                problems.append(f"{rel} isn't a record the script wrote: remove it, then rerun")
                continue
            lines = path.read_text(encoding="utf-8").splitlines()
            moved = [x[len("MOVED: ") :].rsplit(" (", 1)[0] for x in lines if x.startswith("MOVED: ")]
            during = next((x[len("DURING: ") :] for x in lines if x.startswith("DURING: ")), "unnamed")
            new = [p for p in moved if p not in shown]
            shown.update(moved)
            named = ", ".join(new) if new else "the paths named above"
            problems.append(
                f"{named} moved in the worktree during a session of an agent that may not edit "
                f"({during}): restore them with {rel}'s UNDO lines, then remove {rel} and rerun"
            )
        return problems


    def person_stop(
        root: Path, folder: Path, role: str, task: str, rnd: int | None, session: str
    ) -> str | None:''')

    rep('''# The record of an agent's edit to a file that is the person's or the script's alone (276).
    EDITED = Path("runs") / "edited.md"''', '''# The roles whose agents may not edit but have a shell (747 R7), every other agent with `Bash` or
    # `PowerShell` in its `tools:` line (pinned by a test to `agents/*.md`): each session is watched for
    # a move in the worktree (`session_moves()`) and told how to run the code from before the change
    # (`prompts/common.md`'s `before`).
    SHELL_ROLES = ("arbiter", "code", "behaviour", "docs", "security", "test")
    # The record of a move in the worktree during one such session, under `runs/` (747 R2).
    MOVED = "moved.{}.md"
    # The record of an agent's edit to a file that is the person's or the script's alone (276).
    EDITED = Path("runs") / "edited.md"''')
    p.write_text(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py -q; uv run --group dev ruff check plugins/factory/scripts/factory.py
Exit: 1
Output:
    E501 Line too long (112 > 100)
        --> plugins/factory/scripts/factory.py:5748:101
         |
    5746 |     `_note_line()` set in it included, and every other section, ship's own, kept as written, and
    5747 |     the agents' numbered after the highest id kept. Started from `FINDINGS_HEAD` when missing.
    5748 |     With no finished round (`finished()`), an existing file is left as it is. `patched` is `agent_findings()`'s,
         |                                                                                                     ^^^^^^^^^^^^
    5749 |     which moves a disposition and never a finding's place, so every `F<n>` keeps its number. How
    5750 |     many agent findings it holds."""
         |

    Found 1 error.

### Call 94

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''    With no finished round (`finished()`), an existing file is left as it is. `patched` is `agent_findings()`'s,
        which moves a disposition and never a finding's place, so every `F<n>` keeps its number. How
        many agent findings it holds."""'''
    new = '''    With no finished round (`finished()`), an existing file is left as it is. `patched` is
        `agent_findings()`'s, which moves a disposition and never a finding's place, so every `F<n>`
        keeps its number. How many agent findings it holds."""'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/factory.py && grep -n 'lines.append(f"UNDO: git update-index' plugins/factory/scripts/factory.py
Exit: 0
Output:
    All checks passed!

### Call 95

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    rep('''        SESSION_STOP["request"] = request
            try:
                # A stand-in for `_claude()` may give four values: no stream, so no record (R6).
                code, replies, problem, figures, *streamed = _claude(argv, root)''', '''        SESSION_STOP["request"] = request
            # The worktree's files and index as a session that may not edit finds them, read again
            # the moment it ends (747 R1).
            shell = role in SHELL_ROLES
            found = worktree_reading(root) if shell else None
            try:
                # A stand-in for `_claude()` may give four values: no stream, so no record (R6).
                code, replies, problem, figures, *streamed = _claude(argv, root)''')
    rep('''    edited = (
            session_edits(root, folder, role, task, session, watched, rows_before) if watched else None
        )
        calls = streamed[0] if streamed else None''', '''    edited = (
            session_edits(root, folder, role, task, session, watched, rows_before) if watched else None
        )
        calls = streamed[0] if streamed else None
        moved, unwatched = (
            session_moves(root, folder, role, task, session, found, started, calls)
            if shell
            else (None, None)
        )''')
    rep('''    if note:
            out["note"] = note
        if problem:''', '''    if note:
            out["note"] = note
        if unwatched:
            out["unwatched"] = unwatched
        if problem:''')
    rep('''        return emit({**out, "problem": "; ".join(p for p in (problem, edited) if p)}, 1)''',
        '''        return emit({**out, "problem": "; ".join(p for p in (problem, edited, moved) if p)}, 1)''')
    rep('''    if reading and (why := patch_round.record_review_build(root, folder, target, reading)):
            return emit({**out, "problem": why}, 1)''', '''    if reading and (why := patch_round.record_review_build(root, folder, target, reading)):
            return emit({**out, "problem": "; ".join(p for p in (why, moved) if p)}, 1)''')
    rep('''    # The reply is filed for the person to read, and the run stops on the edit (276).
        if edited:
            return emit({**out, "problem": edited}, 1)''', '''    # The reply is filed for the person to read, and the run stops on the edit (276) or the move.
        if edited or moved:
            return emit({**out, "problem": "; ".join(p for p in (edited, moved) if p)}, 1)''')
    # docstring
    rep('''    filed, with the vouched `runs/edited.md` (`session_edits()`). A filed `fix` that was sent the''',
        '''    filed, with the vouched `runs/edited.md` (`session_edits()`); and a session of a role that may
        not edit but has a shell (`SHELL_ROLES`) while which the worktree's files or index moved is a
        `problem` naming the paths, its reply filed, with the vouched `runs/moved.<session>.md`
        (`session_moves()`, 747), or `unwatched` when a reading couldn't be taken. A filed `fix` that
        was sent the''')
    p.write_text(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py -q; uv run --group dev ruff check plugins/factory/scripts/factory.py; sed -n "$(grep -n 'session_edits()`); and a session of a role' plugins/factory/scripts/factory.py | cut -d: -f1),+8p" plugins/factory/scripts/factory.py
Exit: 1
Output:
    Traceback (most recent call last):
      File "<stdin>", line 31, in <module>
      File "<stdin>", line 6, in rep
    AssertionError:     if note:
            out["note"] = note
        if problem:
    All checks passed!
    sed: 1: ",+8p
    ": invalid command code ,

### Call 96

Command:
    grep -n '    if note:' -A4 plugins/factory/scripts/factory.py | head -12
Exit: 0
Stages: 0 0
Output:
    13042:    if note:
    13043-        out["note"] = note
    13044-    if problem:
    13045-        if task in ("mend", REASK):
    13046-            _unrecord_mend(folder, step_before)
    --
    13277:    if note:
    13278-        out["note"] = note
    13279-    if problem:
    13280-        return emit({**out, "problem": problem}, 1)
    13281-    reply = next((r for r in reversed(replies) if holds(role, r, task)), replies[-1])
    --

### Call 97

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    rep('''        SESSION_STOP["request"] = request
            try:
                # A stand-in for `_claude()` may give four values: no stream, so no record (R6).
                code, replies, problem, figures, *streamed = _claude(argv, root)''', '''        SESSION_STOP["request"] = request
            # The worktree's files and index as a session that may not edit finds them, read again
            # the moment it ends (747 R1).
            shell = role in SHELL_ROLES
            found = worktree_reading(root) if shell else None
            try:
                # A stand-in for `_claude()` may give four values: no stream, so no record (R6).
                code, replies, problem, figures, *streamed = _claude(argv, root)''')
    rep('''    edited = (
            session_edits(root, folder, role, task, session, watched, rows_before) if watched else None
        )
        calls = streamed[0] if streamed else None''', '''    edited = (
            session_edits(root, folder, role, task, session, watched, rows_before) if watched else None
        )
        calls = streamed[0] if streamed else None
        moved, unwatched = (
            session_moves(root, folder, role, task, session, found, started, calls)
            if shell
            else (None, None)
        )''')
    rep('''    if note:
            out["note"] = note
        if problem:
            if task in ("mend", REASK):''', '''    if note:
            out["note"] = note
        if unwatched:
            out["unwatched"] = unwatched
        if problem:
            if task in ("mend", REASK):''')
    rep('''        return emit({**out, "problem": "; ".join(p for p in (problem, edited) if p)}, 1)''',
        '''        return emit({**out, "problem": "; ".join(p for p in (problem, edited, moved) if p)}, 1)''')
    rep('''    if reading and (why := patch_round.record_review_build(root, folder, target, reading)):
            return emit({**out, "problem": why}, 1)''', '''    if reading and (why := patch_round.record_review_build(root, folder, target, reading)):
            return emit({**out, "problem": "; ".join(p for p in (why, moved) if p)}, 1)''')
    rep('''    # The reply is filed for the person to read, and the run stops on the edit (276).
        if edited:
            return emit({**out, "problem": edited}, 1)''', '''    # The reply is filed for the person to read, and the run stops on the edit (276) or the move.
        if edited or moved:
            return emit({**out, "problem": "; ".join(p for p in (edited, moved) if p)}, 1)''')
    rep('''    filed, with the vouched `runs/edited.md` (`session_edits()`). A filed `fix` that was sent the''',
        '''    filed, with the vouched `runs/edited.md` (`session_edits()`); and a session of a role that may
        not edit but has a shell (`SHELL_ROLES`) while which the worktree's files or index moved is a
        `problem` naming the paths, its reply filed, with the vouched `runs/moved.<session>.md`
        (`session_moves()`, 747), or `unwatched` when a reading couldn't be taken. A filed `fix` that
        was sent the''')
    p.write_text(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py -q; uv run --group dev ruff check plugins/factory/scripts/factory.py
Exit: 0
Output:
    All checks passed!
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 98

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/prompts/common.md")
    s = p.read_text()
    old = '''## weigh
    '''
    new = '''## before

    To run the code from before the change, extract it into a folder of its own and run it there: `d=$$(mktemp -d) && git archive ${fork} | tar -x -C "$$d"`, or in PowerShell `$$d = New-Item -ItemType Directory (Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid())); git archive --format=zip -o "$$d.zip" ${fork}; Expand-Archive "$$d.zip" -DestinationPath $$d`. The extracted folder has no `.git`, so no git command run in it reaches this worktree. Never copy the worktree to run the old code: the copy's `.git` file names this worktree's git folder, so a git command run in the copy writes this worktree's index.

    ## weigh
    '''
    assert s.count(old) == 1; s = s.replace(old, new); p.write_text(s)

    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:70]
        s = s.replace(old, new)
    rep('''        "common": {"head": "rel root", "check": "script ident", "land-diff": "fork base",''',
        '''        "common": {"head": "rel root", "check": "script ident", "land-diff": "fork base",
                       "before": "fork",''')
    rep('''    (`approved_versions()`), before that line."""
        refusal = prompt_refusal(task) or (state.get("again") and prompt_refusal("decided"))
        if refusal:
            return refusal
        planned = _task_prompt(root, folder, state, task, role, decided, revise, recheck)
        if isinstance(planned, str) or not _builds(task, role):
            return planned''', '''    (`approved_versions()`), before that line. A role that may not edit but has a shell
        (`SHELL_ROLES`) is told, last, how to run the code from before the change where the base branch
        is known (`common`'s `before`, 747 R8)."""
        refusal = prompt_refusal(task) or (state.get("again") and prompt_refusal("decided"))
        if refusal:
            return refusal
        planned = _task_prompt(root, folder, state, task, role, decided, revise, recheck)
        if isinstance(planned, str):
            return planned
        if role in SHELL_ROLES and (fork := _fork(root, task)):
            prompt, target, append = planned
            planned = f"{prompt}\\n\\n{prompt_part('common', 'before', fork=fork)}", target, append
        if not _builds(task, role):
            return planned''')
    rep('''def _land_diff(root: Path, base: str) -> str | None:
        """The diff a landing round's reviewers and arbiter read: from the commit the round rebased
        the change onto, `HEAD`'s merge base with the base branch, which a later move of the branch
        leaves where it is (the amend that adds the landing's record keeps `HEAD`'s parent). Never
        the branch's tip, where a commit that landed since reads as one the change deleted: None when
        there is no merge base, for the caller to refuse (`_NO_FORK`)."""
        fork = _git(root, "merge-base", base, "HEAD")''', '''def _fork(root: Path, task: str) -> str | None:
        """The commit the code from before the change is read at (747 R8): at the landing the one the
        round rebased it onto (`_land_fork()`), else where the change branched from the base branch;
        None when the base branch isn't known or there is no merge base."""
        base = _base(root)
        if not base:
            return None
        return _land_fork(root, base) if task in LAND_TASKS else _git(root, "merge-base", "HEAD", base)


    def _land_diff(root: Path, base: str) -> str | None:
        """The diff a landing round's reviewers and arbiter read, from `_land_fork()`: None when there
        is no merge base, for the caller to refuse (`_NO_FORK`)."""
        fork = _land_fork(root, base)
        return prompt_part("common", "land-diff", fork=fork, base=base) if fork else None


    def _land_fork(root: Path, base: str) -> str | None:
        """The commit a landing round rebased the change onto, `HEAD`'s merge base with the base
        branch, which a later move of the branch leaves where it is (the amend that adds the
        landing's record keeps `HEAD`'s parent). Never the branch's tip, where a commit that landed
        since reads as one the change deleted; None with no merge base."""
        fork = _git(root, "merge-base", base, "HEAD")''')
    rep('''        # never this change's to review: the diff starts where its own commits do.
            fork = stacked_on
        if not fork:
            return None
        return prompt_part("common", "land-diff", fork=fork, base=base)''', '''        # never this change's to review: the diff starts where its own commits do.
            fork = stacked_on
        return fork or None''')
    p.write_text(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py -q; uv run --group dev ruff check plugins/factory/scripts/factory.py; uv run --group dev pytest -q tests/test_factory_edits.py 2>&1 | grep -E "^E  .*(Error|assert)|passed|failed|^FAILED" | head -20
Exit: none (Claude Code never ran it: Permission for this command was denied by a built-in Claude Code safety check, not by the user. The check stops removals that can delete far more than intended: a system, home or workspace directory, or a target it)
Output:
    Permission for this command was denied by a built-in Claude Code safety check, not by the user. The check stops removals that can delete far more than intended: a system, home or workspace directory, or a target it cannot resolve, such as a

### Call 99

Command:
    git diff --stat -- plugins/factory/prompts/common.md; grep -n '"before": "fork"\|^def _fork\|^def _land_fork' plugins/factory/scripts/factory.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 100

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py -q; uv run --group dev ruff check plugins/factory/scripts/factory.py; uv run --group dev pytest -q tests/test_factory_edits.py 2>&1 | grep -E "^E  .*(Error|assert)|passed|failed|^FAILED" | head -20
Exit: 0
Stages: 1 0 0
Output:
    All checks passed!
    E       AssertionError: {'change': '008-reopen-drafts', 'task': 'review', 'role': 'code', 'model': 'sonnet', ...}
    E       assert 0 == 1
    E       assert 0 == 1
    E           json.decoder.JSONDecodeError: Extra data: line 9 column 1 (char 146)
    E       AssertionError: assert False
    FAILED tests/test_factory_edits.py::test_the_moved_record_names_who_ran_and_its_undo_puts_it_back
    FAILED tests/test_factory_edits.py::test_a_moved_record_is_a_stop_until_the_person_clears_it
    FAILED tests/test_factory_edits.py::test_what_the_script_and_a_reading_git_do_never_trip_the_check
    FAILED tests/test_factory_edits.py::test_a_run_in_flight_needs_no_new_record
    4 failed, 24 passed in 7.75s

### Call 101

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py -k "is_a_stop_until" 2>&1 | grep -E "^E |problem|unwatched" | head -20
Exit: 0
Stages: 0 1 0
Output:
    (Bash completed with no output)

### Call 102

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py -k "is_a_stop_until" 2>&1 | tail -40
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed, 27 deselected in 0.61s

### Call 103

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py -k "names_who_ran" 2>&1 | grep -E "^E |Error" | head; uv run --group dev pytest -q tests/test_factory_edits.py -k "stashes or stages_from" 2>&1 | tail -2; uv run --group dev pytest -q tests/test_factory_edits.py -k "stages_from or is_a_stop_until" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ..                                                                       [100%]
    2 passed, 26 deselected in 0.70s
    ..                                                                       [100%]
    2 passed, 26 deselected in 0.93s

### Call 104

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py -k "stashes or stages_from or names_who_ran" 2>&1 | tail -2; uv run --group dev pytest -q tests/test_factory_edits.py -k "not (stashes or stages_from or names_who_ran or is_a_stop or reading_git or puts_nothing or in_flight or shell_roles or old_code) or names_who_ran" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ...                                                                      [100%]
    3 passed, 25 deselected in 1.91s
    ....................                                                     [100%]
    20 passed, 8 deselected in 2.59s

### Call 105

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_edits.py")
    s = p.read_text()
    def rep(old, new, n=1):
        global s
        assert s.count(old) == n, (s.count(old), old[:60])
        s = s.replace(old, new)
    rep('''    (tree / "README.md").write_text("a repo, v3\\n", encoding="utf-8")
        _round(tree, 1, code="PASS")''', '''    # Another size than v2's: an edit in the same second at the same size can read as none.
        (tree / "README.md").write_text("a repo, the third version\\n", encoding="utf-8")
        _round(tree, 1, code="PASS")''')
    rep('''"a repo, v3\\n"''', '''"a repo, the third version\\n"''', 2)
    rep('''        (folder / "runs" / "tell.md").write_text("Keep the screen.", encoding="utf-8")
            assert factory.cmd_tell(tree, "008", "direction") == 0''', '''        (folder / "runs" / "tell.md").write_text("Keep the screen.", encoding="utf-8")
            assert _run(capsys, factory.cmd_tell, tree, "008", "direction")[0] == 0''')
    rep('''    _round(tree, 1, code="CHANGES")
        (folder / "reviews" / "round-1" / "verified.md").write_text(''', '''    _round(tree, 1, code="CHANGES")
        _review(tree, 1, "docs", "VERDICT: PASS")
        (folder / "reviews" / "round-1" / "verified.md").write_text(''')
    rep('''    _from_main,
        _git,
        _round,''', '''    _from_main,
        _git,
        _review,
        _round,''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_edits.py 2>&1 | grep -E "^E  .*(Error|assert)|passed|failed|^FAILED" | head -20
Exit: 0
Stages: 0 0 0
Output:
    28 passed in 5.29s

### Call 106

Command:
    for i in 1 2 3; do uv run --group dev pytest -q tests/test_factory_edits.py 2>&1 | tail -1; done
Exit: 0
Output:
    28 passed in 6.02s
    28 passed in 5.59s
    28 passed in 5.36s

### Call 107

Command:
    sed -n 868,945p tests/test_prompts.py; grep -n "def _land_review\|def _land_mend\|def _land_arbitrate\|def _patch(\|def _land_reask" -A12 tests/test_prompts.py | head -80
Exit: 0
Stages: 0 0
Output:
    504-
    505-PATCH_ASK = {
    506-    "answers": ["D1"], "kept": [{"round": "land-1", "role": "code", "change": "src/a.py:1: x"}],
    507-    "directions": ["R1"], "base": "b" * 40, "untracked": [],
    508-    "opened": None, "cause": None, "gate": None, "terms": {},
    509-    "paired_above": None, "paired_below": None,
    --
    525:def _patch(
    526-    c: Case, task: str, role: str, problems: tuple = (), ask: dict = PATCH_ASK, **said
    527-) -> str:
    528-    """456 R11: a patch round's prompts, each at the step `patch-verdicts` names, round 1 sent an
    529-    answer, a kept line and the person's words; `ask` and `said`, a train's round (581)."""
    530-    step = factory.PATCH_TASK_STEP[task]
    531-    reading = {"change": NAME, "round": 1, "next": step, "why": None, "problems": list(problems),
    532-               "missing": ["code"], "mend": [role], "review": None,
    533-               "recorded": False, "train": False, **said}  # fmt: skip
    534-    c.mp.setattr(factory.patch_round, "patch_verdicts", lambda root, folder, cfg: reading)
    535-    c.mp.setattr(factory, "patch_asks", lambda root, folder: {1: ask})
    536-    c.mp.setattr(
    537-        factory.patch_round, "_patch_diff", lambda root, base: ("c" * 40, ["src/a.py", "src/b.py"])

### Call 108

Command:
    sed -n 537,560p tests/test_prompts.py; tail -20 tests/test_prompts.py
Exit: 0
Output:
                           reviewers=["code", "test"], answered=answered)  # fmt: skip
            told[role] = c.task(state, "review", role)
        assert [r for r, t in told.items() if said in t] == ["test"], told


    def test_the_approver_is_told_of_merge_base_checks_only_when_warned(tmp_path, monkeypatch) -> None:
        """511 R8: the approve prompt names each warned check and `"$SDLC_BASE"`; a change with no
        `checks.md`, no warning, or a `checks` call that fails gets no part, and is never refused."""

        def told(name: str, render, **over) -> str:
            case = Case(tmp_path / name, monkeypatch)
            return _marked(render(case, **over), case.root)

        warned = told("warned", _approve_checks_base)
        assert MERGE_BASE_WARNING in warned and '"$SDLC_BASE"' in warned, warned
        plain = told("plain", _approve)
        assert "SDLC_BASE" not in plain, plain
        for name, over in (("none", {"written": False}), ("unwarned", {"warnings": ()}),
                           ("failed", {"code": 1})):  # fmt: skip
            assert told(name, _approve_checks_base, **over) == plain, name

### Call 109

Command:
    cat >> tests/test_prompts.py <<'EOF'


    def test_every_shell_role_s_prompt_says_how_to_run_the_old_code(tmp_path, monkeypatch) -> None:
        """747 R8: every session of a role that may not edit but has a shell (`SHELL_ROLES`) is told,
        last, how to run the code from before the change, the fork filled in (`git merge-base`'s,
        here `f0f0f0f`, in a build or patch round, the rebase's at the landing): each golden case and
        each such role's review at the three places it runs, the landing's built as `agent` builds
        it, through `_task()`; and no other role's prompt holds the part."""
        roles: list[str] = []
        real = factory._task

        def task(root, folder, state, name, role, *args, **kw):
            roles.append(role)
            return real(root, folder, state, name, role, *args, **kw)

        def land(self: Case, name: str, role: str) -> str:
            self.write("reviews/land-1/.keep", "")
            return self.task(_state(), name, role)

        monkeypatch.setattr(factory, "_task", task)
        monkeypatch.setattr(Case, "land", land)
        part = factory.prompt_part("common", "before", fork="f0f0f0f")
        builds = dict(CASES)
        for role in factory.SHELL_ROLES:
            if role == "arbiter":
                continue
            builds[f"747-review-{role}"] = lambda c, r=role: c.task(
                _state(next="review", missing=[r]), "review", r
            )
            builds[f"747-land-review-{role}"] = lambda c, r=role: c.land("land-review", r)
            builds[f"747-patch-review-{role}"] = lambda c, r=role: _patch(c, "patch-review", r)
        told_to = set()
        for name, build in sorted(builds.items()):
            roles.clear()
            told = build(Case(tmp_path / name, monkeypatch))
            if not isinstance(told, str):
                continue
            if set(roles) & set(factory.SHELL_ROLES):
                assert told.endswith("\n\n" + part), name
                told_to |= set(roles)
            else:
                assert "git archive" not in told, name
        assert set(factory.SHELL_ROLES) <= told_to, told_to
    EOF
    uv run --group dev ruff format tests/test_prompts.py -q; uv run --group dev ruff check tests/test_prompts.py; uv run --group dev pytest -q tests/test_prompts.py 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    All checks passed!
    FAILED tests/test_prompts.py::test_a_version_mismatch_reaches_one_reviewer_as_a_change
    FAILED tests/test_prompts.py::test_every_shell_role_s_prompt_says_how_to_run_the_old_code
    25 failed, 95 passed in 1.42s
    [This command modified 1 file you've previously read: tests/test_prompts.py. Call Read before editing.]

### Call 110

Command:
    uv run --group dev pytest -q tests/test_prompts.py 2>&1 | grep -E "^FAILED|^E  " | head -40
Exit: 0
Stages: 1 0 0
Output:
    E       assert "The script c...tree's index." == 'The script c...ge> — <why>`.'
    E
    E         Skipping 254 identical leading characters in diff, use -v to show
    E         - > — <why>`.
    E         + > — <why>`.
    E         ?            +
    E         +
    E         + To run the code from before the change, extract it into a folder of its own and run it there: `d=$(mktemp -d) && git archive f0f0f0f | tar -x -C "$d"`, or in PowerShell `$d = New-Item -ItemType Directory (Join-Path ([IO.Path]::G
    E
    E         ...Full output truncated (1 line hidden), use '-vv' to show
    E       assert "Change folde...tree's index." == 'Change folde...at it showed.'
    E
    E         Skipping 511 identical leading characters in diff, use -v to show
    E         -  it showed.
    E         +  it showed.
    E         ?            +
    E         +
    E         + To run the code from before the change, extract it into a folder of its own and run it there: `d=$(mktemp -d) && git archive f0f0f0f | tar -x -C "$d"`, or in PowerShell `$d = New-Item -ItemType Directory (Join-Path ([IO.Path]::G
    E
    E         ...Full output truncated (1 line hidden), use '-vv' to show

### Call 111

Command:
    uv run --group dev pytest -q tests/test_prompts.py -k "version_mismatch_reaches_one or shell_role_s_prompt" 2>&1 | grep -E "^E  |Error" | head -20; sed -n "$(grep -n 'def test_a_version_mismatch_reaches_one_reviewer' tests/test_prompts.py | cut -d: -f1),+20p" tests/test_prompts.py
Exit: 0
Output:
        """274 R7: with a mismatch, `code` is told when it reviews the round, else the first expected
        reviewer in `REVIEWERS` order; no other reviewer is, and a round with none is unchanged."""
        said = "D1: approved @ fig-v12, round 1's report names fig-v10"
        full = ("code", "security", "test", "behaviour")
        told = {r: _review_versions(Case(tmp_path / r, monkeypatch), r, full) for r in full}
        assert [r for r, t in told.items() if said in t] == ["code"], told
        assert "- CHANGE:" in told["code"]
        light = ("test", "security")
        told = {r: _review_versions(Case(tmp_path / f"l-{r}", monkeypatch), r, light) for r in light}
        assert [r for r, t in told.items() if said in t] == ["security"], told
        c = Case(tmp_path / "none", monkeypatch)
        c.ledger = VERSIONED[:1]
        c.write("build/round-1.md", "Built.\n- VERSION: D1: fig-v12\n")
        state = _state(next="review", missing=["code"], reviewers=["code"])
        told = _marked(c.task(state, "review", "code"), c.root)
        assert told == (RECORDED / "review.txt").read_text(encoding="utf-8")


    @needs_files
    def test_an_answered_round_tells_the_mismatch_to_its_own_reviewers(tmp_path, monkeypatch) -> None:

### Call 112

Command:
    uv run --group dev ruff format tests/test_prompts.py -q; uv run --group dev pytest -q tests/test_prompts.py -k "shell_role_s_prompt" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 119 deselected in 0.14s

### Call 113

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k every_prompt_matches 2>&1 | tail -1; git diff --stat tests/prompts/ | tail -3; git diff tests/prompts/ | grep '^[-+]' | grep -v '^+++\|^---' | sort | uniq -c | sort -rn | head -8; uv run --group dev pytest -q tests/test_prompts.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    93 failed, 27 deselected in 5.83s
     tests/prompts/review-versions.txt      | 4 +++-
     tests/prompts/review.txt               | 4 +++-
     22 files changed, 66 insertions(+), 22 deletions(-)
      22 +To run the code from before the change, extract it into a folder of its own and run it there: `d=$(mktemp -d) && git archive f0f0f0f | tar -x -C "$d"`, or in PowerShell `$d = New-Item -ItemType Directory (Join-Path ([IO.Path]::GetTemp
      22 +
       2 +Your reply holds no VERDICT: line, so the script can't read your verdict: it reads only a line that starts with VERDICT: PASS or VERDICT: CHANGES, never one inside a sentence. Finish your review, then reply again, the whole reply, wit
       2 -Your reply holds no VERDICT: line, so the script can't read your verdict: it reads only a line that starts with VERDICT: PASS or VERDICT: CHANGES, never one inside a sentence. Finish your review, then reply again, the whole reply, wit
       1 +Your reply says VERDICT: CHANGES but lists no - CHANGE: line, so there is nothing for the arbiter to check or the builder to rework. Reply again, the whole reply, with one VERDICT: line as the first line and nothing before it: VERDICT
       1 +Your reply holds VERDICT: lines that disagree, so the script can't read your verdict. Reply again, the whole reply, with one VERDICT: line as the first line and nothing before it.
       1 +Your commands were refused for the machine's room (each exited 75 without running), so the script doesn't read your verdict: it rests on nothing you ran. This session now holds its room for as long as it runs, so no command of yours w
       1 +Untouched: src/z.py. Repeats: code: x. Settled: none.
    120 passed in 0.98s

### Call 114

Command:
    grep -n '    if not moved\["files"\] and not moved\["index"\]:' plugins/factory/scripts/factory.py
Exit: 0
Output:
    6563:    if not moved["files"] and not moved["index"]:

### Call 115

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py -k "stashes or stages_from" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'task': 'review', 'role': 'code', 'model': 'sonnet', ...}
    E       assert (0 == 1)
    1 failed, 1 passed, 26 deselected in 0.78s

### Call 116

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py -k "stashes or stages_from" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed|^FAILED" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'task': 'review', 'role': 'code', 'model': 'sonnet', ...}
    E       assert (0 == 1)
    FAILED tests/test_factory_edits.py::test_a_reviewer_that_stages_from_a_copy_stops_the_run
    1 failed, 1 passed, 26 deselected in 0.76s

### Call 117

Command:
    sed -n 6563,6566p plugins/factory/scripts/factory.py | cat -A | cut -c1-80 | head -4; grep -n 'for row in _live_sessions(common, folder.name) if common else \[\]:' plugins/factory/scripts/factory.py
Exit: 0
Output:
    ····if·not·moved["files"]·and·not·moved["index"]:␊
    ········return·None,·None␊
    ····paths·=list(dict.fromkeys([*moved["files"],·*moved["index"]]))␊
    ····where·=·{p:·"·and·".join(k·for·k·in·("files",·"index")·if·p·in·moved[k])·for
    6571:    for row in _live_sessions(common, folder.name) if common else []:

### Call 118

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py -q && sed -n 6565p plugins/factory/scripts/factory.py && sed -n 6569,6574p plugins/factory/scripts/factory.py
Exit: 0
Output:
        paths = list(dict.fromkeys([*moved["files"], *moved["index"]]))
        running: dict[str, str] = {}
        common = _slot_dir(root)
        for row in _live_sessions(common, folder.name) if common else []:
            running.setdefault(str(row.get("session")), f"{row.get('role')}, task {row.get('task')}")
        for row in cost_rows(folder):
            if str(row.get("started") or "") <= ended and str(row.get("ended") or "") >= started:
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 119

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py -k "names_who_ran" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['RUNNING: test, task None, session s-test']
    E       assert False
    1 failed, 27 deselected in 0.63s

### Call 120

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py -q; uv run --group dev ruff check plugins/factory/scripts/factory.py && uv run --group dev pytest -q tests/test_factory_edits.py -k "names_who_ran" 2>&1 | tail -1; grep -n 'lines += _undo_lines(root, before, after, moved)' plugins/factory/scripts/factory.py
Exit: 0
Output:
         |
    6568 |     lines.append(f"DURING: {role}, task {task}, session {session}, {started} to {ended}")
    6569 |     running: dict[str, str] = {}
    6570 |     common = _slot_dir(root)
         |     ^^^^^^
    6571 |     for row in []:
    6572 |         running.setdefault(str(row.get("session")), f"{row.get('role')}, task {row.get('task')}")
         |
    help: Remove assignment to unused variable `common`
         |
    6569 |     running: dict[str, str] = {}
         -     common = _slot_dir(root)
    6570 +     _slot_dir(root)
    6571 |     for row in []:
         |
    note: This is an unsafe fix and may change runtime behavior

    Found 1 error.
    1 unsafe fix available with `--fix --unsafe-fixes`.
    6586:    lines += _undo_lines(root, before, after, moved)

### Call 121

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py -q; uv run --group dev ruff check plugins/factory/scripts/factory.py && uv run --group dev pytest -q tests/test_factory_edits.py -k "names_who_ran" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    1 passed, 27 deselected in 0.53s

### Call 122

Command:
    grep -n 'lines.append(f"UNDO: git restore {source} --worktree -- {shlex.quote(path)}")' plugins/factory/scripts/factory.py
Exit: 0
Output:
    6532:            lines.append(f"UNDO: git restore {source} --worktree -- {shlex.quote(path)}")

### Call 123

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py -k "names_who_ran" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'files': ['R..., 'index': []} == {'files': [], 'index': []}
    1 failed, 27 deselected in 0.55s

### Call 124

Command:
    grep -n '    return _edited_problems(root, folder) + moved_problems(root, folder)' plugins/factory/scripts/factory.py
Exit: 0
Output:
    6414:    return _edited_problems(root, folder) + moved_problems(root, folder)

### Call 125

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py -k "is_a_stop_until" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [{'round': 1, 'kind': 'round', 'reviews': {'code': {'verdict': 'PASS', 'chan...S', 'changes': [], 'preexisting': [], 'nits': []}}, 'complete': False, ...}], 'decision': None,
    E       assert ('review' == 'stop'
    1 failed, 27 deselected in 0.77s

### Call 126

Command:
    grep -n '    own = work_rel(root) + "/"' plugins/factory/scripts/factory.py; grep -n '    files = \[path for _, path in moves if not path.startswith(own)\]' plugins/factory/scripts/factory.py
Exit: 0
Output:
    6497:    own = work_rel(root) + "/"
    6524:    own = work_rel(root) + "/"
    6501:    files = [path for _, path in moves if not path.startswith(own)]

### Call 127

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py -k "reading_git" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'task': 'review', 'role': 'code', 'model': 'sonnet', ...}
    E       assert (1 == 0)
    1 failed, 27 deselected in 0.50s

### Call 128

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py -k "reading_git" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -3
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 27 deselected in 0.50s

### Call 129

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py -k "reading_git" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'task': 'review', 'role': 'code', 'model': 'sonnet', ...}
    E       assert (1 == 0)
    1 failed, 27 deselected in 0.45s

### Call 130

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py -k "reading_git" 2>&1 | tail -1; grep -n '    path.write_text(text, encoding="utf-8", newline="\\n")
        return f"{stop}: see {rel}, whose UNDO lines put it back", None' plugins/factory/scripts/factory.py; grep -n 'return f"{stop}: see {rel}, whose UNDO lines put it back", None' plugins/factory/scripts/factory.py
Exit: 0
Output:
    3394:        path.write_text(text, encoding="utf-8", newline="\n")
    4477:    path.write_text(text, encoding="utf-8", newline="\n")
    5276:        path.write_text(text, encoding="utf-8", newline="\n")
    5459:            path.write_text(text, encoding="utf-8", newline="\n")
    5755:            path.write_text(text, encoding="utf-8", newline="\n")
    5894:    path.write_text(text, encoding="utf-8", newline="\n")
    5909:    path.write_text(text, encoding="utf-8", newline="\n")
    6161:    path.write_text(text, encoding="utf-8", newline="\n")
    6403:    path.write_text(text, encoding="utf-8", newline="\n")
    6605:    path.write_text(text, encoding="utf-8", newline="\n")
    6606:    return f"{stop}: see {rel}, whose UNDO lines put it back", None
    6649:        path.write_text(text, encoding="utf-8", newline="\n")
    6917:    path.write_text(text, encoding="utf-8", newline="\n")
    7114:    path.write_text(text, encoding="utf-8", newline="\n")
    7159:    path.write_text(text, encoding="utf-8", newline="\n")
    10467:    path.write_text(text, encoding="utf-8", newline="\n")
    14063:    path.write_text(text, encoding="utf-8", newline="\n")
    16851:    path.write_text(text, encoding="utf-8", newline="\n")
    16913:    path.write_text(text, encoding="utf-8", newline="\n")
    6606:    return f"{stop}: see {rel}, whose UNDO lines put it back", None

### Call 131

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py -k "puts_nothing" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'files': ['R..., 'index': []} == {'files': [], 'index': []}
    1 failed, 27 deselected in 0.96s

### Call 132

Command:
    grep -n '        r\["finished"\] = r\["complete"\] or finished_marked(root, folder, r)' plugins/factory/scripts/factory.py
Exit: 0
Output:
    3356:        r["finished"] = r["complete"] or finished_marked(root, folder, r)

### Call 133

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py -k "in_flight" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert False
    1 failed, 27 deselected in 0.80s

### Call 134

Command:
    grep -n '^SHELL_ROLES = ' plugins/factory/scripts/factory.py
Exit: 0
Output:
    6228:SHELL_ROLES = ("arbiter", "code", "behaviour", "docs", "security", "test")

### Call 135

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py -k "shell_roles" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'arbiter', 'behaviour', 'code', 'docs', 'security', 'test'}
    E       assert ['arbiter', '...rity', 'test'] == ['arbiter', '...rity', 'test']
    1 failed, 27 deselected in 11.09s

### Call 136

Command:
    uv run --group dev pytest -q tests/test_prompts.py -k "shell_role_s_prompt" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E               AssertionError: 747-land-review-behaviour
    E               assert False
    1 failed, 119 deselected in 0.20s

### Call 137

Command:
    uv run --group dev pytest -q tests/test_factory_edits.py -k "old_code" 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert not True
    1 failed, 27 deselected in 0.42s

### Call 138

Command:
    git diff --quiet -- tests/prompts/ ; git status --short plugins tests | head; uv run --group dev pytest -q tests/test_factory_edits.py tests/test_prompts.py tests/test_factory_loop.py -k "747 or stashes or stages_from or moved_record or reading_git or puts_nothing or in_flight or shell_roles or old_code or shell_role_s or finished or hollow_mark or never_narrows or every_prompt_matches" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
     M plugins/factory/prompts/common.md
     M plugins/factory/scripts/factory.py
     M tests/prompts/arbitrate-directed.txt
     M tests/prompts/arbitrate.txt
     M tests/prompts/mend-arbiter.txt
     M tests/prompts/mend-behaviour.txt
     M tests/prompts/mend-no-change.txt
     M tests/prompts/mend-no-verdict.txt
     M tests/prompts/mend-unrun.txt
     M tests/prompts/mend-verdict.txt
    109 passed, 300 deselected in 4.53s

### Call 139

Command:
    grep -n "runs/edited.md\|sdlc-factory-supervisor.lock\|round-<N>.panel.md\|records-ledger\|sdlc-factory-records" plugins/factory/README.md | head -20
Exit: 0
Stages: 0 0
Output:
    588:  hash to `sdlc-factory-records.jsonl` in the git common dir, beside the train's state. A record
    1029:  `build/round-<N>.panel.md` and reads that record alone, once a run, at the light depth alone:
    1483:  build/round-<N>.panel.md      SKIP: <reviewer>: <why> lines, SKIP: none or UNREAD: <why>: the
    1556:                                is restored from the copy runs/edited.md names, or else shipped
    1558:  runs/edited.md                EDITED: decisions.md, spec.md, runs/unrecorded or runs/unrun,

### Call 140

Command:
    sed -n 1440,1600p plugins/factory/README.md
Exit: 0
Output:
                                    drop) or a nit, a nit to file with its Theme:, Cost: and Value::
                                    the same record ship writes, counted apart from ship's own
      runs/spec-draft.md            the spec-writer's draft, whole, which write-spec copies into
                                    spec.md after your yes
      runs/spec-questions.md        the open questions it resolved and left, after the draft's ---
      runs/<agent>.sessions         each agent session's id, one a line, which close's measuring reads
      runs/session-start.jsonl      each new session's id, role, model, effort and model_from, a row
                                    before it runs, vouched by the records ledger: what a resume of
                                    it passes, whatever the config says now; an edited file is read
                                    as none, and no new row is added to it until you remove it
      runs/failed-builds            <session> <round> for a build session that failed with no report,
                                    and <session> <round> resumed once the next build resumed it,
                                    vouched: a resume once a round, never from an edited file
      runs/fable.md                 FABLE: <round>, the first round of a run you put on Fable, written
                                    by factory.py fable alone, vouched; its new builder sessions run
                                    on Fable
      runs/stopped-by-person.md     ROLE:, TASK:, ROUND:, SESSION: and AT: of a session you stopped
                                    with factory.py stop, written by its agent alone, vouched: a stop
                                    until RERUN: <stamp>, which factory.py rerun adds after the
                                    rerun's yes, then kept as history

### Call 141

Command:
    grep -n "sdlc-factory-supervisor.lock\|sdlc-factory-records.lock\|sdlc-factory-records.jsonl\|git common dir" plugins/factory/README.md | head -20; grep -n "RECORDS_LOCK = " plugins/factory/scripts/run_records.py
Exit: 2
Output:
    354:  in flight, and one loop runs at a time, under a run lock in the git common dir. **The train
    562:  characters dropped and cut to `WARNING_CUT` (300), in `REMOTE_WARNING` in the git common dir,
    588:  hash to `sdlc-factory-records.jsonl` in the git common dir, beside the train's state. A record
    601:  command that can reach the git common dir, which could append to the ledger itself.
    648:  `sdlc-factory-machine-history.jsonl` in the git common dir, by step and level (a round's gate
    680:  session with `CLAUDE_CODE_SHELL_PREFIX` naming a wrapper of its own in the git common dir
    720:  `sdlc-factory-claude-seen.json` in the git common dir, from the version it already read, and
    760:  that ran outside the wrapper (a slot-free read goes through it, and is counted). That audit writes `sdlc-factory-command-slots-off.json` in the git common dir, naming the
    767:  ticket beside the slot locks in the git common dir, naming its kind and the slots it waits for,
    799:  `sdlc-factory-machine-reading.json`, both in the git common dir, with, from a step admitted by
    853:  mark is kept in the git common dir, never in a tree. It is the
    878:  pressure holds; the name stays in the git common dir's reading, never in a committed file.
    1679:Beside them, in the git common dir and never in a tree, each `agent` about a change, `gate`,
    2174:lock in the git common dir, `sdlc-factory-session-<change>.<token>.json` (its role, task, round,
    2255:while the records ledger in the git common dir vouches for it (`vouched()`, `RECORDS_LEDGER`),
    2295:  line in the factory's records ledger in the git common dir (`_vouch()`, its line
    2324:  train log in the git common dir (`TRAIN_LOG`), for close's split
    2326:- **The supervisor ledger in the git common dir** (`SUPERVISOR_LEDGER`), for `status`'s and the
    2328:- **Autopilot's state and run lock in the git common dir** (`AUTOPILOT_STATE`,
    ugrep: warning: plugins/factory/scripts/run_records.py: No such file or directory

### Call 142

Command:
    sed -n 1676,1700p plugins/factory/README.md; sed -n 583,602p plugins/factory/README.md
Exit: 0
Output:
      list it in `[review] sensitive` to have an edit to it reviewed at the full depth and named at
      ship.
    - **Records the script vouches for.** Before it writes a gate, build or accept record
      (`build/round-<N>.gate.md`, `build/land-<n>.gate.md`, `build/land-<n>.build.md`,
      `build/land-accept.md`, and `sdlc.py gate`'s `build/gate.md`), the script appends the record's
      hash to `sdlc-factory-records.jsonl` in the git common dir, beside the train's state. A record
      no line vouches for is never read as a verdict: `land` refuses the change, a landing round stops
      on it, the train stops before copying from it, reuses no round gate or build from it, a hand
      gate clears nothing, and `gate` and `accept` refuse to add to it (remove it and run them
      again). A reused gate's PASS is vouched before it is written, as a gate that ran. It also records the intent's `closes:` when
      a run starts, before any agent runs, and the change's own issue when someone filed it for its
      seed, which `closes:` never names (585): as `open-seed` and autopilot open the change, and for
      one opened by hand at `start` or its first agent run, where `sdlc.py closes` reads it as
      `filed`, or as `filed_unread` because its filer closed it already, so its filer closing it, then
      or later, lifts nothing; what a change closes
      is those records and the intent's `closes:` together: a build can add an issue to it, never drop one, so it can't lift the bar on
      carrying a default or the landing's `issue` signal. The ledger protects against an agent's Edit
      and Write tools, which work in the change's worktree; it does not protect against a shell
      command that can reach the git common dir, which could append to the ledger itself.
    - **One machine budget.** New to how parallel changes share the machine? [MACHINE.md](MACHINE.md)

### Call 143

Command:
    grep -n "stash\|session_edits\|watched\|WATCHED" plugins/factory/README.md docs/*.md README.md AGENTS.md | head -20
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:491:  change's own branch moves; never a stash, a merge of the base or a force. A
    plugins/factory/README.md:1575:                                git command its own stream shows, STASH: the stash's new top, a
    docs/CONTRIBUTING.md:299:The mirror's Actions budget is watched too (602), so a spent one never comes as a surprise. Before
    docs/CONTRIBUTING.md:522:index, the stash or a local branch. A repo that can't be fetched prints `unfetched (no-remote)`,
    docs/REFERENCE.md:345:remote already holds, by `merge --ff-only`, never forced, rebased or stashed. Every other case
    AGENTS.md:150:while the notes its question approves wait for the yes (`cmd_spike()`). Never a stash (the stack

### Call 144

Command:
    uv run --quiet --script scripts/sdlc.py accept 747 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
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
      "base": "75dc1e74a32ac43f5eb2de160f8d9bd706de29bb",
      "problems": [],
      "warnings": []
    }

### Call 145

Command:
    grep -rn 'round-\*"\|round-\*\x27\|glob("round-\*)\|"runs/\*"\|glob("\*")' plugins/factory/scripts/ scripts/ | grep -v "round-\*\.md\|round-\*\.gate\|round-\*\.answered\|round-\*\.directed\|round-\*\.finished" | head
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/scripts/autopilot.py:808:            for path in sorted((root / d).rglob("*")):
    plugins/factory/scripts/factory.py:4064:    for path in rounds(folder / "reviews", "round-*"):
    plugins/factory/scripts/factory.py:7337:    for path in sorted(p for p in folder.rglob("*") if p.is_file()):
    plugins/factory/scripts/factory.py:16564:        for path in copy.rglob("*"):
    scripts/board.py:1016:        p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file() and not
    scripts/sdlc.py:1638:    files = (p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file())
    scripts/sdlc.py:17474:            for p in (home / HOST_DIR).rglob("*")
    scripts/sdlc.py:17552:    for folder in sorted((home / HOST_DIR).rglob("*"), reverse=True):
    scripts/run_records.py:1002:        int(p.name[6:]) for p in (folder / "reviews").glob("round-*")
    scripts/run_records.py:2246:    dirs = [p for p in base.glob("round-*") if p.is_dir() and p.name[6:].isdigit()]

### Call 146

Command:
    git grep -n "RECORDS_LOCK\|SUPERVISOR_LOCK\|records.lock\|supervisor.lock" -- '*.md' | head; git grep -n "runs/edited.md" -- '*.md' ':!.sdlc/work' | head; git grep -n "EDITS_ROLES\|common.md" -- '*.md' ':!.sdlc/work' | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:1556:                                is restored from the copy runs/edited.md names, or else shipped
    plugins/factory/README.md:1558:  runs/edited.md                EDITED: decisions.md, spec.md, runs/unrecorded or runs/unrun,
    plugins/factory/README.md:1397:(`build.md`, `review.md`, `land-review.md` …) and `common.md` for what several share. Each file's

### Call 147

Command:
    git grep -n "git common dir" -- docs/REFERENCE.md docs/CONTRIBUTING.md | head -20; git grep -n "no agent but\|agents that judge\|Agents that judge" -- '*.md' ':!.sdlc/work' | head
Exit: 0
Stages: 0 0
Output:
    docs/CONTRIBUTING.md:302:`remote-gate-billing.json` in the git common dir, a failed read cached as one), and logs each
    docs/CONTRIBUTING.md:578:| `scripts/pull_review.py` | a teammate's pull request read into the git common dir, its drafted review rendered, and posted once, for `/sdlc:review-pr`; loaded by `sdlc.py` like `closing.py`; its docstring is the c
    docs/CONTRIBUTING.md:580:| `scripts/register_github.py` | the register kept as GitHub issues (558), the second backend of `register_of()`, chosen where the base branch sets `[register] backend = "issues"` with the GitHub tracker: each entry
    docs/CONTRIBUTING.md:623:  caches the reading in `sdlc-ci.json` in the git common dir (`CI_CACHE`). A tracker without it
    docs/REFERENCE.md:184:`sdlc-deploy.json` in the git common dir (state like the caches, in no checkout), holds facts in
    docs/REFERENCE.md:191:  `sdlc-deploy.<NNN-slug>.lock` in the git common dir. `status` and the board try it read-only,
    docs/REFERENCE.md:450:`sdlc-pull-requests.json` in the git common dir, in no checkout. The board writes nothing: it uses
    docs/REFERENCE.md:471:`sdlc-proposals.json` in the git common dir and the ref `refs/sdlc/proposed/<NNN-slug>`, both gone
    docs/REFERENCE.md:656:ref. A register move (`/sdlc:setup register`) goes the same way, on `sdlc-register-<hex>`. How far each got is in `sdlc-records.json` in the git common dir, and `/sdlc:status` says what
    docs/REFERENCE.md:739:  head, into `sdlc-review/<n>/` in the git common dir. Nothing is checked out, no branch, index or
    docs/REFERENCE.md:758:marker in its body. `sdlc-reviews.json` in the git common dir records each, so a second run on the
    docs/REFERENCE.md:840:`sdlc-factory-machine-history.jsonl` in the git common dir (so does a shorter `accept` or
    docs/REFERENCE.md:1162:the repo's git common dir, shared by its worktrees and in no checkout. The hook never updates,
    docs/REFERENCE.md:1450:`GROOM_RECORD`, `sdlc-groomed.json` in the git common dir, once every write is done; only that
    docs/REFERENCE.md:1542:Every write is recorded first, in `sdlc-register-sends.json` in the git common dir, as `sending`
    docs/REFERENCE.md:1830:`gate`, `check` or `precheck` holds its busy lock in the git common dir, and more than ten minutes
    docs/REFERENCE.md:1835:step is never stalled: what can't be told (no git common dir, or no last touch) is left under
    docs/REFERENCE.md:1966:git common dir, never in a checkout; `ship` removes it, and one an interrupted ship left stops
    AGENTS.md:348:records alone are read in `scripts/run_records.py`, which both load. Agents that judge have no
    AGENTS.md:349:Write; only the builder and the resolver edit, no agent commits, and no agent but the builder runs

### Call 148

Command:
    grep -n '"verdicts"' plugins/factory/scripts/autopilot.py | head -5; grep -rn "verdicts.*--record" plugins/factory/skills/*/SKILL.md plugins/factory/skills/*/*.md | head -5
Exit: 0
Stages: 0 0
Output:
    100:    "read": (("decisions", "{num}"), ("verdicts", "{num}", "--head", "{head}", "--record")),
    plugins/factory/skills/build/SKILL.md:348:   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py verdicts <NNN> --head <head> --record
    plugins/factory/skills/build/patch-round.md:48:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch-verdicts <NNN> --record
    plugins/factory/skills/build/SKILL.md:348:   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py verdicts <NNN> --head <head> --record

### Call 149

Command:
    grep -n "(another round's, or one whose gate has run since) is removed. Nothing in the loop reads" plugins/factory/scripts/factory.py; grep -n "are added, so every reader of the run's reviewers sees one panel.\"\"\"" plugins/factory/scripts/factory.py
Exit: 0
Output:
    5429:    (another round's, or one whose gate has run since) is removed. Nothing in the loop reads
    3313:    are added, so every reader of the run's reviewers sees one panel."""

### Call 150

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py tests/ -q; uv run --group dev ruff check plugins/factory/scripts/factory.py tests/; git status --short | grep -v "tests/prompts/" 
Exit: 0
Stages: 0 0
Output:
    All checks passed!
     M plugins/factory/README.md
     M plugins/factory/prompts/common.md
     M plugins/factory/scripts/factory.py
     M tests/test_autopilot.py
     M tests/test_factory_decisions.py
     M tests/test_factory_depth.py
     M tests/test_factory_edits.py
     M tests/test_factory_loop.py
     M tests/test_prompts.py
    ?? .sdlc/work/

### Call 151

Command:
    cat check.sh | head -40
Exit: 0
Stages: 0 0
Output:
    # (a failure outside pytest, an error, fewer ids than pytest's count, a remote gate's failures
    # block cut short, no record), every step runs,
    # as a plain run. Its pass settles only the bisect: the train's tip is always gated by `check`
    # (or `land_remote`). Run plainly, as CI and ship run it, and as every landing runs it when its
    # remote can't run, nothing is left out.
    # `--remote` runs a gate on GitHub Actions on the private gate mirror (565, 572), the lint, the
    # format check and pytest there; its 0 leaves only the validates to run here, and any other exit
    # is this one's, run nothing after it: 75 (the remote couldn't run) hands the gate back, which
    # the factory then runs here as the local command on a gate's share, and a person by hand. The
    # factory's gate record names the remote that decided an attempt on its `Remote:` line.
    # `--round --remote` is this repo's `[commands] round_remote` (567), `tests/remote_gate.py run`,
    # `pytest --round` there, handed back to `round_check`, `./check.sh --round`. `--remote` alone is
    # its `land_remote` (572), `run --full`, the whole of pytest across the runners' shards, handed
    # back to `check`, `./check.sh`. `--failed --remote` is its `bisect_remote` (572): it asks
    # `tests/failed_gate.py` first, as `--failed` does; with ids it runs `run --failed`, those ids
    # alone on the runners, and returns its exit with no other step; with none, every step a plain
    # `--remote` runs; 75 is handed back to `bisect_check`, `./check.sh --failed`. With the round
    # gates and the landing's remote, nothing runs the whole suite on macOS before a change lands
    # unless a remote can't run. Every form but `--rest` and `--failed` with ids runs the static tests
    # `tests/static_gate.py` names first (646), after ruff here and before any pytest run or remote;

### Call 152

Command:
    grep -n "static" check.sh | sed -n 1,20p | tail -8
Exit: 0
Stages: 0 0 0
Output:
    39:# unless a remote can't run. Every form but `--rest` and `--failed` with ids runs the static tests
    40:# `tests/static_gate.py` names first (646), after ruff here and before any pytest run or remote;
    91:# The static tests `tests/static_gate.py` names (646), in about 2 s, before any pytest run or
    95:# factory runs the local command, whose own static step then decides the attempt.
    97:  if ! uv run --quiet --group dev pytest -q -p no:cacheprovider --static; then
    101:    echo "The remote gate couldn't run: the static tests are red here, so the remote wasn't" \
    106:  uv run --quiet --group dev pytest -q -p no:cacheprovider --static

### Call 153

Command:
    uv run --quiet --group dev pytest -q -p no:cacheprovider --static 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    ........                                                                 [100%]
    8 passed, 781 deselected in 1.99s

### Call 154

Command:
    time uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_edits.py tests/test_factory_decisions.py tests/test_factory_loop.py tests/test_factory_depth.py tests/test_prompts.py 2>&1 | tail -8
Exit: 0
Stages: 0
Output:
    FAILED tests/test_factory_loop.py::test_an_untestable_line_for_a_moved_requirement_stops_nothing
    FAILED tests/test_factory_loop.py::test_a_rewrite_the_spec_cannot_place_stops[moved]
    FAILED tests/test_factory_loop.py::test_a_wrapped_line_opening_with_an_id_is_its_items_own[R1) does.]
    FAILED tests/test_factory_loop.py::test_a_wrapped_line_opening_with_an_id_is_its_items_own[R1 (saving) does.]
    FAILED tests/test_factory_loop.py::test_a_wrapped_line_opening_with_an_id_is_its_items_own[R1: it does.]
    FAILED tests/test_factory_loop.py::test_a_wrapped_line_opening_with_an_id_is_its_items_own[R1. Then.]
    FAILED tests/test_factory_loop.py::test_move_keeps_a_plain_number - Assertion...
    9 failed, 731 passed in 104.72s (0:01:44)
    uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_edits.py   43.94s user 37.58s system 77% cpu 1:44.86 total
    tail -8  0.00s user 0.00s system 0% cpu 1:44.86 total

### Call 155

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_loop.py -k "test_move_keeps_a_plain_number" 2>&1 | grep -E "^E |Error|line [0-9]" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert '---\nid: 008...ed\n\nNone.\n' == '---\nid: 008...ed\n\nNone.\n'
    E
    E         Skipping 148 identical leading characters in diff, use -v to show
    E           cond.
    E
    E         - 2. Moved to Verification by D1: the person checks it, not the factory.
    E         ?    ^    ^^^^^^^^^^^^^^^^^^^^^
    E         + 2. moved.{}.md1: the person checks it, not the factory....
    E
    E         ...Full output truncated (18 lines hidden), use '-vv' to show
    tests/test_factory_loop.py:3162: AssertionError

### Call 156

Command:
    grep -n "^MOVED\b\|^MOVED =\|MOVED\.format\|\bMOVED\b" plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
    523:MOVED = "Moved to Verification by D"
    3766:                      "text": body, "moved": body.startswith(MOVED),
    3781:    moved = f"{item['prefix']} {MOVED}{decision[1:]}: the person checks it, not the factory.\n"
    6234:MOVED = "moved.{}.md"
    6571:    lines = [f"MOVED: {p} ({where[p]})" for p in paths]
    6598:    path = folder / "runs" / MOVED.format(tag)
    6618:    for path in sorted(folder.glob(f"runs/{MOVED.format('*')}")):
    6624:        moved = [x[len("MOVED: ") :].rsplit(" (", 1)[0] for x in lines if x.startswith("MOVED: ")]

### Call 157

Command:
    sed -i '' -e '6234s/^MOVED = /MOVED_RECORD = /' -e '6598s/MOVED\.format/MOVED_RECORD.format/' -e '6618s/MOVED\.format/MOVED_RECORD.format/' plugins/factory/scripts/factory.py && grep -n "MOVED_RECORD\|^MOVED =" plugins/factory/scripts/factory.py; ls plugins/factory/scripts/ | grep -- "-e$" || echo "no stray backup"
Exit: 0
Output:
    523:MOVED = "Moved to Verification by D"
    6234:MOVED_RECORD = "moved.{}.md"
    6598:    path = folder / "runs" / MOVED_RECORD.format(tag)
    6618:    for path in sorted(folder.glob(f"runs/{MOVED_RECORD.format('*')}")):
    no stray backup
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 158

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_edits.py tests/test_factory_decisions.py tests/test_factory_loop.py tests/test_factory_depth.py tests/test_prompts.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 97%]
    ....................                                                     [100%]
    740 passed in 99.62s (0:01:39)

### Call 159

Command:
    uv run --group dev pytest -q -p no:cacheprovider -m portable tests/test_factory_edits.py tests/test_factory_decisions.py tests/test_factory_loop.py tests/test_factory_depth.py tests/test_prompts.py 2>&1 | tail -1; ls tests/ | grep -E "test_(autopilot|patch_round|factory_agent|records_ledger|unrun|evidence_record|factory_stop|land|train|board|status|supervisor|factory_gate)\.py"
Exit: 0
Stages: 0 0
Output:
    167 passed, 573 deselected in 14.92s
    test_autopilot.py
    test_board.py
    test_evidence_record.py
    test_factory_agent.py
    test_factory_gate.py
    test_factory_stop.py
    test_land.py
    test_patch_round.py
    test_records_ledger.py
    test_status.py
    test_supervisor.py
    test_train.py
    test_unrun.py

### Call 160

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_autopilot.py tests/test_patch_round.py tests/test_factory_agent.py tests/test_records_ledger.py tests/test_unrun.py tests/test_evidence_record.py tests/test_factory_stop.py tests/test_supervisor.py 2>&1 | tail -4
Exit: 0
Stages: 1 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_factory_agent.py::test_a_bare_changes_is_mended_then_reasked_then_handed
    FAILED tests/test_unrun.py::test_an_unrun_line_without_a_refusal_is_no_verdict
    2 failed, 634 passed in 128.66s (0:02:08)

### Call 161

Command:
    uv run --group dev pytest -q -p no:cacheprovider "tests/test_factory_agent.py::test_a_bare_changes_is_mended_then_reasked_then_handed" "tests/test_unrun.py::test_an_unrun_line_without_a_refusal_is_no_verdict" 2>&1 | grep -E "^E |Error|\.py:[0-9]+:" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       assert "Your reply s...tree's index." == 'Your reply s...eds changing.'
    E
    E         Skipping 353 identical leading characters in diff, use -v to show
    E         - s changing.
    E         + s changing.
    E         ?            +
    E         +
    E         + To run the code from before the change, extract it into a folder of its own and run it there: `d=$(mktemp -d) && git archive f13cd3b2eef53fe74e733b0c57d842ab267ad497 | tar -x -C "$d"`, or in PowerShell `$d = New-Item -ItemType D
    E
    E         ...Full output truncated (1 line hidden), use '-vv' to show
    tests/test_factory_agent.py:1046: AssertionError
    E       assert "Your reply h...tree's index." == 'Your reply h...ng before it.'
    E
    E         Skipping 283 identical leading characters in diff, use -v to show
    E         -  before it.
    E         +  before it.
    E         ?            +
    E         +
    E         + To run the code from before the change, extract it into a folder of its own and run it there: `d=$(mktemp -d) && git archive f13cd3b2eef53fe74e733b0c57d842ab267ad497 | tar -x -C "$d"`, or in PowerShell `$d = New-Item -ItemType D
    E

### Call 162

Command:
    sed -n 1025,1050p tests/test_factory_agent.py; grep -n "def test_an_unrun_line_without_a_refusal_is_no_verdict" -A30 tests/test_unrun.py | grep -n "==\|prompt" | head
Exit: 0
Stages: 0 0 0
Output:
        reply.write_text(bare, encoding="utf-8")
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["code"]), out
        (folder / "runs").mkdir()
        (folder / "runs" / "reviewer-code.sessions").write_text("s-1\n", encoding="utf-8")
        monkeypatch.setenv("FAKE_CLAUDE_REPLY", bare)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "code", None)
        assert code == 0, out
        argv = claude()[-1]["argv"]
        assert argv[-2:] == ["--resume", "s-1"], "the reviewer's own session"
        assert argv[argv.index("-p") + 1] == factory.prompt_part("mend", "no-change")
        assert (folder / factory.run_records.MEND_CAUSES).read_text(
            encoding="utf-8"
        ) == "code 1 change-lines\n"
        out = _verdicts(root, capsys)
    11:265-    assert code == 0, out
    15:269-    assert (out["way"], out["mend"]) == ("mend", ["code"]), out
    16:270-    assert out["problems"] == [factory._no_verdict(1, "code")], out
    19:273-    assert code == 0, out
    20:274-    assert seen[0][seen[0].index("-p") + 1] == factory.prompt_part("mend", "no-verdict")

### Call 163

Command:
    sed -n 255,280p tests/test_unrun.py; grep -n "^from factory_helpers import\|^    _git,\|^    _change," tests/test_unrun.py tests/test_factory_agent.py | head
Exit: 0
Stages: 0 0
Output:
        reply = folder / "reviews" / "round-1" / "code.md"
        assert reply.read_text(encoding="utf-8").startswith("UNRUN:")
        out = _verdicts(root, capsys)
        assert (out["way"], out["mend"]) == ("mend", ["code"]), out
        assert out["problems"] == [factory._no_verdict(1, "code")], out
        seen = _session(monkeypatch, PASS, RAN)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "code", None)
        assert code == 0, out
        assert seen[0][seen[0].index("-p") + 1] == factory.prompt_part("mend", "no-verdict")


    # ---------------------------------------------------------------- 421: guarded and shown


    def _noted(root):
    tests/test_unrun.py:14:from factory_helpers import (
    tests/test_unrun.py:18:    _change,
    tests/test_factory_agent.py:19:from factory_helpers import (
    tests/test_factory_agent.py:26:    _change,
    tests/test_factory_agent.py:33:    _git,

### Call 164

Command:
    uv run --group dev ruff format tests/test_unrun.py tests/test_factory_agent.py -q; uv run --group dev ruff check tests/test_unrun.py tests/test_factory_agent.py && uv run --group dev pytest -q -p no:cacheprovider "tests/test_factory_agent.py::test_a_bare_changes_is_mended_then_reasked_then_handed" "tests/test_unrun.py::test_an_unrun_line_without_a_refusal_is_no_verdict" 2>&1 | tail -1
Exit: 0
Stages: 1 0
Output:
    All checks passed!
    1 failed, 1 passed in 2.83s

### Call 165

Command:
    uv run --group dev pytest -q -p no:cacheprovider "tests/test_factory_agent.py::test_a_bare_changes_is_mended_then_reasked_then_handed" "tests/test_unrun.py::test_an_unrun_line_without_a_refusal_is_no_verdict" 2>&1 | grep -E "^E |^FAILED|\.py:[0-9]+:" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       assert False
    E        +  where False = <built-in method endswith of str object at 0x7cfb81c000>('Your reply says VERDICT: CHANGES but lists no - CHANGE: line, so there is nothing for the arbiter to check or the bui...th at least one `- CHANGE: <path>:<l
    E        +    where <built-in method endswith of str object at 0x7cfb81c000> = "Change folder: .sdlc/work/008-reopen-drafts. Worktree: <tmp>/pytes...he copy's `.git` file names this worktre
    E        +    and   'Your reply says VERDICT: CHANGES but lists no - CHANGE: line, so there is nothing for the arbiter to check or the bui...th at least one `- CHANGE: <path>:<line>: <what to change>` line after it, or VERDICT: PASS if noth
    E        +      where <function prompt_part at 0x10ad745e0> = factory.prompt_part
    tests/test_factory_agent.py:1058: AssertionError
    FAILED tests/test_factory_agent.py::test_a_bare_changes_is_mended_then_reasked_then_handed

### Call 166

Command:
    sed -n 1052,1070p tests/test_factory_agent.py
Exit: 0
Output:
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"], out["reask"]) == ("stop", "reask", ["code"]), out
        code, out = _run(capsys, factory.cmd_agent, root, "008", "reask", "code", None)
        assert code == 0, out
        argv = claude()[-1]["argv"]
        assert "--session-id" in argv and "--resume" not in argv
        assert argv[argv.index("-p") + 1].endswith(factory.prompt_part("mend", "no-change"))
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"], out["mend"], out["reask"]) == ("stop", "hand", [], []), out


    def test_an_approver_s_late_decision_is_mended_then_reasked_then_handed(
        tmp_path, capsys, claude, monkeypatch
    ) -> None:
        """301: an approver reply whose DECISION: runs on after a sentence of prose, so no line opens
        with it, is a `mend` for the approver, never a `rerun` that reads the same file again."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _round(root, 1)

### Call 167

Command:
    uv run --group dev pytest -q -p no:cacheprovider "tests/test_factory_agent.py::test_a_bare_changes_is_mended_then_reasked_then_handed" "tests/test_unrun.py::test_an_unrun_line_without_a_refusal_is_no_verdict" 2>&1 | tail -1; grep -rln "prompt_part(\"mend\"\|prompt_part('mend'\|prompt_part(\"review\"\|prompt_part(\"arbitrate\"" tests/*.py
Exit: 0
Output:
    2 passed in 2.78s
    tests/test_factory_agent.py
    tests/test_factory_decisions.py
    tests/test_machine.py
    tests/test_land.py
    tests/test_unrun.py

### Call 168

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py tests/test_machine.py tests/test_board.py 2>&1 | tail -4
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_land.py::test_a_landing_bare_changes_is_mended_never_arbitrated
    FAILED tests/test_land.py::test_a_landing_unrun_pass_is_mended_not_counted - ...
    FAILED tests/test_machine.py::test_an_unrun_mend_holds_its_session_whole - as...
    4 failed, 1694 passed, 87 skipped in 422.75s (0:07:02)

### Call 169

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py tests/test_machine.py -k "bare_changes_is_mended_never or unrun_pass_is_mended_not or unrun_mend_holds_its_session or land" --co -q 2>/dev/null | tail -1; uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py tests/test_machine.py -k "bare_changes_is_mended_never or unrun_pass_is_mended_not or unrun_mend_holds_its_session" 2>&1 | grep -E "^FAILED|\.py:[0-9]+: " ; uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py tests/test_machine.py tests/test_board.py 2>&1 | grep "^FAILED"
Exit: 0
Stages: 1 0
Output:
    tests/test_land.py:5436: AssertionError
    tests/test_land.py:5476: AssertionError
    tests/test_machine.py:4941: AssertionError
    FAILED tests/test_land.py::test_a_landing_bare_changes_is_mended_never_arbitrated
    FAILED tests/test_land.py::test_a_landing_unrun_pass_is_mended_not_counted - ...
    FAILED tests/test_machine.py::test_an_unrun_mend_holds_its_session_whole - as...
    FAILED tests/test_land.py::test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped
    FAILED tests/test_land.py::test_a_landing_bare_changes_is_mended_never_arbitrated
    FAILED tests/test_land.py::test_a_landing_unrun_pass_is_mended_not_counted - ...
    FAILED tests/test_machine.py::test_an_unrun_mend_holds_its_session_whole - as...

### Call 170

Command:
    sed -n 5430,5437p tests/test_land.py; sed -n 5470,5477p tests/test_land.py; sed -n 4935,4942p tests/test_machine.py; grep -n "def test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped" tests/test_land.py
Exit: 0
Output:
        assert calls[0][-2:] == ["--resume", "s-b"]
        assert calls[0][calls[0].index("-p") + 1] == factory.prompt_part("mend", "no-change")
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        monkeypatch.setattr(factory, "_claude", mend)
        monkeypatch.setattr(factory, "command_slots", lambda *a: {"version": "x", "where": tmp_path})
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
        assert code == 0 and "unrun" not in out, out
        [(argv, commands, weight)] = seen
        assert argv[-2:] == ["--resume", session], "the reviewer keeps what it read"
        assert argv[argv.index("-p") + 1] == factory.prompt_part("mend", "unrun")
        assert commands is None and weight > 0, "held whole, with no per-command wrapper"
        assert code == 0 and "problem" not in out, out
        [call] = calls
        assert factory.SHELL_PREFIX_ENV not in call["env"], "no wrapper: no command refused for room"
        assert call["env"][factory.MACHINE_HELD] == str(call["during"]["weight"])
        assert call["during"]["weight"] > 0 and call["during"]["holds"], "the weight held, whole"
        argv = call["argv"]
        assert argv[argv.index("-p") + 1] == factory.prompt_part("mend", "unrun")
        assert argv[argv.index("--resume") + 1] == "s-code"
    5383:def test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped(

### Call 171

Command:
    grep -n "^from factory_helpers import\|^import factory_helpers\|^factory = \|_load(" tests/test_land.py tests/test_machine.py | head; sed -n 5395,5420p tests/test_land.py | grep -n "prompt_part" 
Exit: 0
Stages: 0 0
Output:
    tests/test_land.py:26:from factory_helpers import _recorded, git_calls, said_calls
    tests/test_land.py:37:def _load(name: str, path: Path):
    tests/test_land.py:44:factory = _load("factory_landing", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    tests/test_land.py:45:sdlc = _load("sdlc_for_landing", ROOT / "scripts" / "sdlc.py")
    tests/test_land.py:2870:    sdlc = _load("sdlc_for_landing", ROOT / "scripts" / "sdlc.py")
    tests/test_land.py:3073:    sdlc = _load("sdlc_for_resolutions", ROOT / "scripts" / "sdlc.py")
    tests/test_land.py:6479:    metrics = _load("metrics_for_landing", ROOT / "scripts" / "metrics.py")
    tests/test_land.py:6549:    metrics = _load("metrics_for_landing", ROOT / "scripts" / "metrics.py")
    tests/test_land.py:7109:    scan = _load("nothing_local_for_land", ROOT / "tests" / "test_nothing_local.py")
    tests/test_machine.py:23:from factory_helpers import (
    4:    told = factory.prompt_part("mend", "no-verdict")

### Call 172

Command:
    sed -n 5383,5400p tests/test_land.py; grep -n "told" tests/test_land.py | sed -n 1,12p
Exit: 0
Stages: 0 0
Output:
        reply.write_text(unread, encoding="utf-8")
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "reviewer-behaviour.sessions").write_text("s-b\n", encoding="utf-8")
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), out
        told = factory.prompt_part("mend", "no-verdict")
        calls = _replies(monkeypatch, unread)
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
    2606:    lock, its record says to rerun the landing, and the train is never told to eject it; with the
    2611:    told: list[str] = []
    2612:    monkeypatch.setattr(factory.train, "_train_fail", lambda r, f, why: told.append(why))
    2618:    assert told == [], "a lock is no fault of the change's: the train never ejects it for one"
    4301:    """103 R10: the approver is told the irreversible paths the diff touches, from the base
    5303:    in the diff its reviewers and arbiter are told to read, so it never reads as the change's."""
    5386:    """301: a landing reviewer whose reply holds no VERDICT: line is resumed by `land-mend`, told
    5387:    the script found none, then asked afresh by `land-reask`, told the same, then the round stops
    5398:    told = factory.prompt_part("mend", "no-verdict")
    5403:    assert calls[0][calls[0].index("-p") + 1] == told
    5411:    assert "Review landing round 1" in prompt and prompt.endswith(told), prompt
    5420:    give again: `mend`, told the `no-change` part, then `reask`, then the ship-by-hand stop; never

### Call 173

Command:
    sed -n 5400,5480p tests/test_land.py; sed -n 4920,4945p tests/test_machine.py
Exit: 0
Output:
        root = _pool(tmp_path, monkeypatch)
        folder = _unrun_round(root)
        assert factory.command_slots(root, NAME, "normal", folder) is not None, "per command is on"

        def during(env):
            return {"weight": factory.AGENT_HOLD["weight"], "holds": _holds(root)}

        calls = _real_session(monkeypatch, _mended_stream(), during)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "code", None)
        assert code == 0 and "problem" not in out, out
        [call] = calls
        assert factory.SHELL_PREFIX_ENV not in call["env"], "no wrapper: no command refused for room"
        assert call["env"][factory.MACHINE_HELD] == str(call["during"]["weight"])
        assert call["during"]["weight"] > 0 and call["during"]["holds"], "the weight held, whole"
        argv = call["argv"]
        assert argv[argv.index("-p") + 1] == factory.prompt_part("mend", "unrun")
        assert argv[argv.index("--resume") + 1] == "s-code"
        assert (folder / factory.run_records.MEND_CAUSES).read_text(
            encoding="utf-8"
        ) == "code 1 unrun\n"

### Call 174

Command:
    grep -n '"before"' tests/test_unrun.py tests/test_factory_agent.py tests/factory_helpers.py
Exit: 0
Output:
    tests/test_unrun.py:275:    before = factory.prompt_part("common", "before", fork=fork)  # 747 R8: a shell role's, last
    tests/test_factory_agent.py:1046:    before = factory.prompt_part("common", "before", fork=_git(root, "merge-base", "HEAD", "main"))

### Call 175

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_a_landing_bare_changes_is_mended_never_arbitrated tests/test_land.py::test_a_landing_unrun_pass_is_mended_not_counted tests/test_land.py::test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped tests/test_machine.py::test_an_unrun_mend_holds_its_session_whole 2>&1 | tail -5; uv run --group dev ruff check tests plugins && uv run --group dev ruff format --check tests plugins | tail -2
Exit: 0
Stages: 0 0
Output:
    ....                                                                     [100%]
    4 passed in 35.65s
    All checks passed!
    296 files already formatted

### Call 176

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 747 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 15.751 tests/test_proposal_lifecycle.py
    remote-gate-time 2.780 tests/test_register_edits.py
    remote-gate-time 4.440 tests/test_register_lands.py
    remote-gate-time 11.143 tests/test_retro_hosts.py
    remote-gate-time 0.292 tests/test_risk.py
    remote-gate-time 0.105 tests/test_run_records.py
    remote-gate-time 0.225 tests/test_spawn_git.py
    remote-gate-time 12.014 tests/test_stage_lifecycle.py
    remote-gate-time 3.090 tests/test_stalled.py
    remote-gate-time 4.770 tests/test_static_gate.py
    remote-gate-time 1.049 tests/test_suite_cost.py
    remote-gate-time 4.545 tests/test_suite_shape.py
    remote-gate-time 12.638 tests/test_windows.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_registry.py::test_each_command_sits_beside_its_handler[factory] - AssertionError: factory.py: adapters not beside their handler: [('decisions', 'cmd_decisions', '_file_decisions')]
    FAILED tests/test_train_lifecycle.py::test_no_reader_of_either_state_is_left_out - AssertionError: ['factory._land_fork reads the state: list it', 'factory._land_diff is listed and reads it no more']
    FAILED tests/test_git_reads.py::test_a_lock_or_a_wait_empties_the_memo - AssertionError: a sleep with no forget right after it: ['factory.py:6101']
    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_factory_edits.py] - AssertionError: test_factory_edits.py: a portable test's helper names no encoding at ['_reviewing:467', '_reviewing:470']
    Remote gate red (red at gate (2): pytest, gate (3): pytest, gate (4): pytest, gate (1): pytest): run 52804185438

### Call 177

Command:
    grep -n "def test_each_command_sits_beside_its_handler" -A40 tests/test_registry.py | head -60; grep -n "_land_diff\|_land_fork" tests/test_train_lifecycle.py plugins/factory/scripts/*.py | head; sed -n 6085,6110p plugins/factory/scripts/factory.py
Exit: 0
Output:
        can't, before anything is read under it."""
        where = _slot_dir(root)
        if where is None:
            raise OSError(f"no git common dir to keep {DECISIONS_LOCK} in")
        fd = os.open(where / DECISIONS_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
        try:
            start = time.monotonic()
            while not _try_lock(fd):
                if time.monotonic() - start >= DECISIONS_LOCK_WAIT:
                    raise OSError(f"{DECISIONS_LOCK} stayed locked for {DECISIONS_LOCK_WAIT:g}s")
                time.sleep(0.05)
            try:
                yield
            finally:
                _unlock(fd)
        finally:
            os.close(fd)


    def _decisions_lock(root: Path) -> tuple[ExitStack, str | None]:

### Call 178

Command:
    sed -n 640,700p tests/test_train_lifecycle.py; grep -n "def test_a_lock_or_a_wait_empties_the_memo" -A30 tests/test_git_reads.py; sed -n 460,472p tests/test_factory_edits.py; grep -n "^def cmd_decisions\|^def _file_decisions\|^def cli_decisions\|^def _cli_decisions" plugins/factory/scripts/factory.py
Exit: 0
Output:
    356-        self.root, self.pid, self.returncode, self.moved = root, 1, None, []
    357-
    358-    def _run(self) -> None:
    359-        if self.returncode is None:


    def _reviewing(tmp_path: Path, stage: str = "design") -> Path:
        """Change 008's own worktree, whose `.git` is a file naming the main checkout's git folder as
        a real run's is: a commit on its branch past the base, round 1 reviewed but for `code`, and
        `README.md` changed and unstaged, the change's own work. The worktree."""
        _, tree = _from_main(tmp_path, stage)
        (tree / "README.md").write_text("a repo, v2\n", encoding="utf-8")
        _git(tree, "commit", "-q", "-am", "v2")
        # Another size than v2's: an edit in the same second at the same size can read as none.
        (tree / "README.md").write_text("a repo, the third version\n", encoding="utf-8")
        _round(tree, 1, code="PASS")
        (_folder(tree) / "reviews" / "round-1" / "code.md").unlink()
    4286:def cmd_decisions(root: Path, ident: str) -> int:
    4323:def _file_decisions(root: Path, folder: Path) -> int:
    4487:def cli_decisions(root: Path, args) -> int:

### Call 179

Command:
    grep -n "def test_every_portable_test_s_helpers_name_their_encoding" -B5 -A40 tests/test_windows.py | grep -n "newline\|encoding\|write_text" | head; grep -n "^def _unfollowed" -A30 tests/test_git_reads.py | head -40
Exit: 0
Stages: 0 0
Output:
    268-                    continue
    269-                for i, stmt in enumerate(block):
    270-                    after = block[i + 1] if i + 1 < len(block) else None
    271-                    if (
    272-                        isinstance(stmt, ast.Expr)
    273-                        and _is_call(stmt.value, names)
    274-                        and isinstance(after, ast.Expr)
    275-                        and _is_call(after.value, FORGETS)
    276-                    ):
    277-                        followed.add(id(stmt.value))
    278-        wrong += [
    279-            f"{path.name}:{n.lineno}"
    280-            for n in ast.walk(tree)
    281-            if _is_call(n, names) and id(n) not in followed
    282-        ]
    283-    return wrong
    284-
    285-
    286-def _forget_after_popen() -> list[str]:
    287-    """Each function in the factory's scripts with a `subprocess.Popen` call and no

### Call 180

Command:
    sed -n 4280,4330p plugins/factory/scripts/factory.py
Exit: 0
Output:
        ledger to its write (747 R10), so a writer beside it waits rather than lose a line, and a lock
        not taken in `DECISIONS_LOCK_WAIT` is a refusal that writes nothing (R11)."""
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        held, why = _decisions_lock(root)
        if why:
            return emit({"change": folder.name, "refusals": [why]}, 1)
        with held:
            return _file_decisions(root, folder)


    def _file_decisions(root: Path, folder: Path) -> int:
        """`cmd_decisions()`'s reading and write of change `folder`'s ledger, under its lock."""
        ledger = read_ledger(folder)
        asks = ("blocking", "default")
        by_text = {d["text"]: d for d in ledger if d["kind"] in asks}
        added, new_lines, marks, unmarked, fills, reraised = [], [], {}, [], {}, []

        def fill(entry: dict, options: list[dict], why: str | None) -> None:

### Call 181

Command:
    awk 'NR>4323 && /^(def |@|class |[A-Z_]+ =)/ {print NR": "$0; n++; if(n>1) exit}' plugins/factory/scripts/factory.py; sed -n 4282,4286p plugins/factory/scripts/factory.py
Exit: 0
Output:
    4476: def _write_decisions(path: Path, text: str) -> None:
    4482: @command(
        return None


    @memo_call
    def cmd_decisions(root: Path, ident: str) -> int:

### Call 182

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    lines = p.read_text(encoding="utf-8").split("\n")
    # 1-based: cmd_decisions block 4285..4322 (decorator to blank lines before _file_decisions), _file_decisions 4323..4475
    cmd = lines[4284:4322]
    fil = lines[4322:4475]
    assert cmd[0] == "@memo_call" and fil[0].startswith("def _file_decisions"), (cmd[0], fil[0])
    while fil and fil[-1] == "":
        fil.pop()
    while cmd and cmd[-1] == "":
        cmd.pop()
    new = lines[:4284] + fil + ["", ""] + cmd + ["", ""] + lines[4475:]
    p.write_text("\n".join(new), encoding="utf-8", newline="\n")
    EOF
    grep -n "^def _file_decisions\|^def cmd_decisions\|^def _write_decisions\|^def cli_decisions" plugins/factory/scripts/factory.py
Exit: 0
Output:
    4285:def _file_decisions(root: Path, folder: Path) -> int:
    4439:def cmd_decisions(root: Path, ident: str) -> int:
    4476:def _write_decisions(path: Path, text: str) -> None:
    4487:def cli_decisions(root: Path, args) -> int:

### Call 183

Command:
    sed -n 4472,4488p plugins/factory/scripts/factory.py
Exit: 0
Output:
        with held:
            return _file_decisions(root, folder)


    def _write_decisions(path: Path, text: str) -> None:
        """Write `decisions.md`'s new `text`: `tell`'s, `decisions`' and `answer`'s one write, made
        under `_decisions_locked()`."""
        path.write_text(text, encoding="utf-8", newline="\n")


    @command(
        "decisions",
        "the agents' decisions into decisions.md",
        arg("id"),
    )
    def cli_decisions(root: Path, args) -> int:
        return cmd_decisions(root, args.id)

### Call 184

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text(encoding="utf-8")
    block = '''def _write_decisions(path: Path, text: str) -> None:
        """Write `decisions.md`'s new `text`: `tell`'s, `decisions`' and `answer`'s one write, made
        under `_decisions_locked()`."""
        path.write_text(text, encoding="utf-8", newline="\\n")


    '''
    assert t.count(block) == 1
    t = t.replace(block, "")
    anchor = "def _file_decisions(root: Path, folder: Path) -> int:\n"
    assert t.count(anchor) == 1
    t = t.replace(anchor, block + anchor)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    grep -n "^def _file_decisions\|^def cmd_decisions\|^def _write_decisions\|^def cli_decisions" plugins/factory/scripts/factory.py; git diff --stat -- plugins/factory/scripts/factory.py
Exit: 0
Output:
    4285:def _write_decisions(path: Path, text: str) -> None:
    4291:def _file_decisions(root: Path, folder: Path) -> int:
    4445:def cmd_decisions(root: Path, ident: str) -> int:
    4487:def cli_decisions(root: Path, args) -> int:
     plugins/factory/scripts/factory.py | 654 ++++++++++++++++++++++++++++---------
     1 file changed, 495 insertions(+), 159 deletions(-)

### Call 185

Command:
    sed -n 4440,4446p plugins/factory/scripts/factory.py && python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train_lifecycle.py")
    t = p.read_text(encoding="utf-8")
    old = '''    "factory._land_diff": (
            lambda root, run: _git(root, "rev-parse", "HEAD~1") in factory._land_diff(root, "main"),
            _by_live(True, False)),'''
    new = '''    "factory._land_fork": (
            lambda root, run: factory._land_fork(root, "main") == _git(root, "rev-parse", "HEAD~1"),
            _by_live(True, False)),'''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
    EOF
    grep -n "_land_diff" tests/test_train_lifecycle.py
Exit: 0
Output:
            | {"settled": settled, "unsettled": unsettled, "bare": bare, "reraised": reraised}
        )


    @memo_call
    def cmd_decisions(root: Path, ident: str) -> int:
        """Bring every decision the agents raised into `decisions.md`, once each, with a stable id,

### Call 186

Command:
    uv run --group dev pytest -q -p no:cacheprovider "tests/test_registry.py::test_each_command_sits_beside_its_handler" tests/test_train_lifecycle.py::test_no_reader_of_either_state_is_left_out tests/test_git_reads.py::test_a_lock_or_a_wait_empties_the_memo "tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding" tests/test_factory_decisions.py 2>&1 | tail -4; uv run --group dev ruff check tests plugins && uv run --group dev ruff format --check tests plugins | tail -2
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 75%]
    ........................................................................ [ 93%]
    .......................                                                  [100%]
    383 passed in 43.56s
    All checks passed!
    296 files already formatted

### Call 187

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 747 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 188

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 747 2>&1 | tail -3; SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 747 2>&1 | tail -4; git status --short | head -40
Exit: 0
Output:
     M tests/prompts/review-directed.txt
     M tests/prompts/review-earlier.txt
     M tests/prompts/review-handed.txt
     M tests/prompts/review-reworked-kept.txt
     M tests/prompts/review-reworked.txt
     M tests/prompts/review-upgraded.txt
     M tests/prompts/review-versions.txt
     M tests/prompts/review.txt
     M tests/test_autopilot.py
     M tests/test_factory_agent.py
     M tests/test_factory_decisions.py
     M tests/test_factory_depth.py
     M tests/test_factory_edits.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_machine.py
     M tests/test_prompts.py
     M tests/test_train_lifecycle.py
     M tests/test_unrun.py
    ?? .sdlc/work/

### Call 189

Command:
    ls .sdlc/work/747-*/ .sdlc/work/747-*/build 2>/dev/null; cat .sdlc/work/747-*/notes.md 2>/dev/null | head
Exit: 0
Stages: 1 0
Output:
    .sdlc/work/747-a-review-leaves-the-change-and-its-records-whole/:
    build
    checks.md
    intent.md
    plan.md
    runs
    spec.md

    .sdlc/work/747-a-review-leaves-the-change-and-its-records-whole/build:
    base-shots.md
    (eval):1: no matches found: .sdlc/work/747-*/notes.md

