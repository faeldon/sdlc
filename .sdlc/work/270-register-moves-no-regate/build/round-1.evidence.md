# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2d1b7043-c79f-49b9-bb50-8b7d250f5414
Task: build

### Call 1

Command:
    ls .sdlc/work/270-register-moves-no-regate && cat .sdlc/work/270-register-moves-no-regate/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    uv run --group dev pytest tests/test_train.py tests/test_land.py -q -n auto
    # healthy: all pass, including test_a_register_only_move_is_told_from_any_other,
    # test_a_register_only_move_lands_with_no_new_gate, test_a_register_only_move_racing_close_closes_next,
    # test_a_change_carrying_the_register_re_stacks_on_a_register_move,
    # test_the_land_question_names_register_moves, test_a_register_only_move_outside_a_train_still_stops,
    # and the rewritten test_a_move_mid_train_re_stacks_the_rest_and_counts_once.

    rg -F "never gated or reviewed again" plugins/factory/skills/land/SKILL.md plugins/factory/scripts/landing.py
    # healthy: one hit in each.

    ./check.sh
    # healthy: ruff, format, the full suite and `claude plugin validate --strict` all green.
    ```

    The person's check: on this repo's next real train of two or more, file an idea with `/sdlc:idea` from another session while the train is between its first and second close. Healthy output: `train --run`'s steps print no second `gate` or `s

    ?? .sdlc/work/270-register-moves-no-regate/
    dca251e Close 276-stop-on-agent-ledger-edit
    78227d5 A factory run stops when an agent edits decisions.md or spec.md
    191b1c4 Close 274-decision-records-version

### Call 2

Command:
    ls .sdlc/work/270-register-moves-no-regate/runs; F=plugins/factory/scripts/landing.py; wc -l $F; grep -n "def \|INBOX\|register_moves\|\"moves\"\|_z_listing\|_is_ancestor" $F | head -200
Exit: 0
Output:
    2827:def _train_cancel(main: Path) -> int:
    2837:def _train_run(main: Path) -> int:
    2846:def _run_env(main: Path) -> dict[str, str]:
    2854:def _run_one(main: Path, argv: list[str], cwd: Path) -> tuple[int, dict | None, str]:
    2867:def _run_group(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    2896:def _run_plan(main: Path, reading: dict) -> tuple[list | None, dict | None]:
    2902:    def stop(reason: str, way_on: str) -> tuple[None, dict]:
    2953:def _clearance_now(main: Path, reading: dict) -> dict:
    2963:def _run_end(main: Path, reading: dict, undos: list[dict], stopped: dict | None = None) -> int:
    2973:            "live": train_live(state), "moves": state["moves"], "gates": len(state["gates"]),
    2979:        keys = ("landed", "live", "moves", "gates", "ungated", "ejected")
    2994:def _met_lock(result: dict) -> bool:
    3004:def _run_retried(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    3025:def _run_loop(main: Path) -> int:
    3104:def _settle_counter(root: Path) -> None:
    3118:def _rebase_settling(
    3139:def cmd_resolve(root: Path, ident: str, cont: bool, onto: str | None = None) -> int:
    3331:    if factory.INBOX.as_posix() in files:
    3372:def cmd_land_verdicts(root: Path, ident: str, record: bool = False) -> int:
    3401:def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:

### Call 3

Command:
    F=plugins/factory/scripts/landing.py; sed -n 815,882p $F; echo ----; sed -n 1676,1900p $F; echo -----; sed -n 2040,2135p $F
Exit: 0
Output:
        )


    def _tree_changed(root: Path, a: str, b: str) -> bool:
        """Whether commits `a` and `b` differ outside `.sdlc/work/`: a fix amended into a stacked
        change, which what is above it must re-stack on; never the records, nor the `Close` commits'
        removals, which a rebase past them brings."""
        done = subprocess.run(
            ["git", "-C", str(root), "diff", "--quiet", a, b, "--", ".",
             f":(exclude){factory.work_rel(root)}"],
            capture_output=True, encoding="utf-8",
        )  # fmt: skip
        return done.returncode == 1


    def _train_took_part(root: Path, state: dict, name: str) -> list[dict]:
        """The train's gates change `name` took part in: those whose gated commit has its stacked
        commit as an ancestor, itself included."""
        stacked = state["changes"][name].get("stacked")
        return [g for g in state["gates"] if stacked and _is_ancestor(root, stacked, g["commit"])]

### Call 4

Command:
    F=plugins/factory/scripts/landing.py; sed -n 2334,2450p $F; echo ----; sed -n 2963,2995p $F
Exit: 0
Output:
                             "cause": e.get("cause") or "refusal"} for e in state["ejections"]],
            }  # fmt: skip
        else:
            keys = ("landed", "live", "moves", "gates", "ungated", "ejected")
            summary = {k: reading.get(k) for k in keys}
        out = {**summary, "undos": undos}
        if stopped is None:
            return factory.emit({**out, "done": True})
        record = stopped.pop("record", False)
        tree = Path(reading["worktree"]) if reading.get("worktree") else None
        if record and stopped.get("change") and tree is not None:
            folder = tree / factory.work_rel(tree) / stopped["change"]
            if folder.is_dir():
                factory._record_land(tree, folder, "stop", [stopped["reason"], stopped["way_on"]])
        print(f"train: stopped at {stopped['next']}: {stopped['reason']}", file=sys.stderr, flush=True)
        return factory.emit({**out, "stopped": stopped}, 1)


    def _met_lock(result: dict) -> bool:
        """Whether a step's command failed on git's lock (`GIT_LOCK_RE`), in its refusals, its

### Call 5

Command:
    grep -n "^def \|^from\|^import\|moves\b" tests/test_train.py | head -150
Exit: 0
Output:
    2241:def test_a_killed_train_run_resumes_on_windows(tmp_path, capsys) -> None:
    2262:def test_an_ejection_is_recorded_and_amended_in(tmp_path, capsys) -> None:
    2309:def test_the_cores_train_gate_copy_reads_every_gate_line() -> None:
    2334:def test_a_stopped_trains_rows_name_it(tmp_path, capsys) -> None:
    2353:def test_an_ejection_that_cant_be_recorded_still_ejects(tmp_path, capsys) -> None:
    2369:def test_a_stop_that_cant_be_recorded_still_stops(tmp_path, capsys) -> None:
    2388:def test_a_stop_before_any_change_moved_leaves_no_row(tmp_path, capsys) -> None:
    2489:def test_read_only_command_passes(tmp_path, command) -> None:
    2498:def test_read_only_command(tmp_path, command, named) -> None:
    2520:def _checks(tree: Path, *checks: tuple[str, str]) -> Path:
    2528:def _sha(path: Path) -> str:
    2534:def _to_the_stack(root: Path, capsys, trees: list[Path], by: str = "person") -> None:
    2541:def test_begin_records_each_changes_approved_checks(tmp_path, capsys) -> None:
    2560:def test_unchanged_checks_run_as_stacked_without_a_stop(tmp_path, capsys, monkeypatch) -> None:
    2594:def test_checks_failing_as_stacked_pause_as_a_review_ejection(tmp_path, capsys, monkeypatch):
    2615:def test_a_changed_check_off_the_list_stops_before_the_approver(tmp_path, capsys, monkeypatch):
    2638:def _judging(tmp_path: Path, monkeypatch, current: list[dict]) -> tuple[Path, Path, dict]:
    2651:def _judged(folder: Path, reply: str, sha: str | None = None) -> None:
    2672:def test_the_approvers_answer_decides_a_changed_check(
    2692:def test_harmless_never_clears_a_command_off_the_list(tmp_path, monkeypatch) -> None:

### Call 6

Command:
    sed -n 30,100p tests/test_train.py; sed -n 312,540p tests/test_train.py; sed -n 590,665p tests/test_train.py; sed -n 1310,1415p tests/test_train.py
Exit: 0
Output:
        assert "STACKED ON: " + names[0] in text and "TIP GATE: PASS" in text

        _file_an_idea(root, capsys, 2)
        rest = drive_train(factory, root, capsys)
        assert rest[-2]["next"] == "stop" and "moved 2 times" in rest[-2]["reason"], rest[-2]
        assert rest[-1]["state"] == "stopped"
        assert len([s for s in _first_parent(root) if s.startswith("Close ")]) == 2
        tree = trees[2]
        assert tree.exists() and _git(tree, "rev-parse", "HEAD^") == base
        assert _git(tree, "status", "--porcelain") == ""
        assert subprocess.run(
            ["git", "-C", str(tree), "diff", "--quiet", pre[tree.name], "HEAD", "--", ".",
             ":(exclude).sdlc/work"], capture_output=True,
        ).returncode == 0  # fmt: skip
        assert not _state_file(root).exists()


    def _title(root: Path, name: str) -> str:
        """A landed change's commit subject: its intent's title, as `land_message()` writes it."""
        own = _closes(root)

### Call 7

Command:
    grep -n "def drive_train" -A60 tests/train_driver.py | head -90; grep -n "racing_close\|moved since\|def test_.*moved\|land_question" tests/test_land.py
Exit: 0
Output:
    688:    plain = factory.landing.land_question([_entry("001-a"), _entry("002-b")], "main")
    697:    moving = factory.landing.land_question([_entry("001-a")], "main", 5)
    701:    full = factory.landing.land_question(
    724:    only = factory.landing.land_question([_entry("001-a", checks=[check])], "main")
    727:    built = factory.landing.land_question([_entry("001-a", build=True), _entry("002-b")], "main")
    731:    cases_only = factory.landing.land_question([_entry("001-a", cases=cases)], "main")
    736:        accepted = factory.landing.land_question([_entry("001-a", cases={**cases, **seen})], "main")
    739:    notes = factory.landing.land_question(
    742:    decided = factory.landing.land_question(
    748:    ungated = factory.landing.land_question([_entry("001-a")], "main", gated=False)
    756:    assert factory.landing.land_question([_entry("001-a")], "main", gated=True) == (
    757:        factory.landing.land_question([_entry("001-a")], "main")
    810:    asked = factory.landing.land_question(
    817:    alone = factory.landing.land_question([_entry("001-a", person=[STEP])], "main")
    822:        assert "person's steps" not in factory.landing.land_question(none, "main")
    2285:def test_land_question_names_the_nits() -> None:
    2287:    plain = factory.landing.land_question([_entry("001-a"), _entry("002-b")], "main")
    2289:    one = factory.landing.land_question(
    2296:    notes = factory.landing.land_question(
    2987:def test_a_move_racing_close_reads_as_moved(tmp_path, capsys, monkeypatch) -> None:

### Call 8

Command:
    sed -n 680,760p tests/test_land.py; sed -n 2940,3060p tests/test_land.py; grep -n "moved since" tests/*.py
Exit: 0
Output:
        tree = _ready(root, "edited", "edited's one")
        folder = tree / ".sdlc" / "work" / tree.name
        cfg = factory.load_config(tree)[0]
        assert factory.landing.land_unreviewed(tree, folder, cfg) == [], "as its reviewers read it"
        (folder / "decision.md").write_text(
            (folder / "decision.md").read_text(encoding="utf-8") + "\nA note.\n", encoding="utf-8"
        )
        assert factory.landing.land_unreviewed(tree, folder, cfg) == [], (
            "the change's own folder never counts"
        )
        (tree / "README.md").write_text("edited's one, by hand\ntwo\nthree\n", encoding="utf-8")
        (tree / "added.txt").write_text("by hand\n", encoding="utf-8")
        # 246: a file added by hand is staged first; an untracked one the landing refuses as a stray.
        _git(tree, "add", "--", "added.txt")
        assert factory.landing.land_unreviewed(tree, folder, cfg) == ["README.md", "added.txt"]
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        said = "changed since its last review: README.md, added.txt"
        assert said in batch["batch"][0]["signals"] and batch["clear"] is False, batch
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    tests/test_sdlc.py:1496:    assert code == 1 and "moved since the resolution" in out["reason"], out

### Call 9

Command:
    grep -n "was gated\|stacks it on the base anew\|def _stack\b\|def _stack(\|def _repo\|def _ready\|def _move\|^INBOX\|inbox_commit\|^def _run\b\|needs_uv =" tests/test_land.py | head; grep -n "train\|moves\|land \`\|register" plugins/factory/README.md | sed -n 1,40p | grep -n "moves\|108\|109" 
Exit: 0
Output:
    37:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    54:def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    141:def _repo(tmp_path: Path) -> Path:
    152:def _ready(
    2416:def _stack(root: Path, tree: Path, capsys, by: str = "auto") -> dict:
    2881:def _move(root: Path, n: int) -> None:
    3733:            assert sdlc.cmd_inbox_commit(root) == 0
    2:37:filled, and the run starts. A no removes the folder (`seed <id> --discard`) and leaves the seed in
    4:44:  moves `stage:` only as far as `test`: `shipped` is `sdlc.py ship`'s alone.
    8:108:  base branch's history reads as a one-at-a-time landing. When the base branch moves under the
    9:109:  train, every change not landed re-stacks onto it and the tip is gated again, up to `[land] moves`
    16:178:The agents never commit, push or merge, and the run stops if `HEAD` moves; only the landing
    17:190:  and the undo. Only the change's own branch moves; never a stash, a merge of the base or a force. A
    21:234:  moves. `verdicts` names `parked` until the retry, `gate` from it, and a `stop` whose way is
    24:372:Every step `verdicts` can name (`STEPS` in `factory.py`), the stage the change is at, what moves it
    25:377:| Step | Stage | What moves it on | Bound |
    26:414:  (`factory.py upgrade`), and `move R<n> to Verification` (`factory.py move`, which moves the
    30:552:git, and `open-seed` moves what the change keeps into it:
    32:630:moves = 3                                  # the most times a landing follows the base branch

### Call 10

Command:
    sed -n 141,200p tests/test_land.py; sed -n 2410,2440p tests/test_land.py; sed -n 2875,2900p tests/test_land.py; grep -n "_behind\|moved since" tests/test_land.py | head; sed -n 3720,3740p tests/test_land.py
Exit: 0
Output:
            folder = _folder(tree)
            intent = folder / "intent.md"
            intent.write_text(intent.read_text("utf-8").replace("idea:", f"idea: {seed}", 1))
            (folder / "notes.md").write_text(f"# Notes\n\n- [ ] Carry {slug}'s rest\n")
            trees.append(tree)
        for n, tree in enumerate(trees, 1):
            drive_train(factory, root, capsys, [tree], "person", strict=True)
            if n == 1:
                register = root / ".sdlc" / "work" / "inbox.md"
                register.write_text(
                    register.read_text("utf-8") + "\n## [2026-11-18-9] [idea] Filed between\n\nx\n"
                )
                assert sdlc.cmd_inbox_commit(root) == 0
                capsys.readouterr()
        entries = sdlc.inbox_entries(root)
        titles = [e["title"] for e in entries]
        for title in ("Carry first's rest", "Carry second's rest", "Filed between"):
            assert titles.count(title) == 1, titles
        assert "The change's own seed" not in titles and "A bug the change fixes" not in titles
        assert len({e["id"] for e in entries}) == len(entries), "no id twice"

### Call 11

Command:
    grep -rn "was gated\|on the base anew\|moved since" tests/ | head; grep -n "land.moves\|re-stack\|rebases it onto the base past" AGENTS.md docs/REFERENCE.md plugins/factory/skills/land/SKILL.md | head -20; sed -n 105,112p plugins/factory/README.md; sed -n 805,812p docs/REFERENCE.md
Exit: 0
Output:
    plugins/factory/skills/land/SKILL.md:246:  commit; the rest re-stack and the new tip is gated again. When the first change is at fault
    plugins/factory/skills/land/SKILL.md:272:  not landed re-stacks and is gated again, up to `land.moves` times.
    plugins/factory/skills/land/SKILL.md:277:(the base branch moved past `land.moves`, the first change at fault twice in a row, a worktree
    AGENTS.md:322:by `land --close`, which rebases it onto the base past the `Close` commits before it; after the yes,
      tip is bisected by prefix and the change at fault is ejected, back to its commit as it was before
      the train with the reason and the gate file in its commit, while the rest land; nothing of it
      reaches the base branch. Then the changes close in order, each by close's fast-forward, so the
      base branch's history reads as a one-at-a-time landing. When the base branch moves under the
      train, every change not landed re-stacks onto it and the tip is gated again, up to `[land] moves`
      times. A rerun resumes a train under way, and the board shows each change's place in it. After
      your yes the skill runs each change's acceptance checks and cases behind their own prompts, then
      starts `factory.py train --run` in the background and ends its turn: the loop takes every
    has touched (so an overriding `.sdlc/templates/plan.md` keeps that heading). A change the factory
    is landing shows the landing's track instead (its acceptance checks or cases, then ship, rebase,
    resolving, stacking or waiting, gate, acceptance run again after the commit, review, arbitrate,
    close), from the
    `runs/land-step.md` each landing command writes as it starts its step: the landing round, how
    often the base branch has moved out of `[land] moves`, a change's place in a train (`2 of 3`) and
    what it waits on there (`waiting to stack on 140`), the current step timed against closed
    changes' landings (each step's time is kept in `runs/land-times.jsonl` as the next replaces it),

### Call 12

Command:
    grep -rn "outside a train\|land_close, tree\b" tests/test_land.py | head -20; grep -rn "stacks it on the base\|run /sdlc-factory:land again" tests | head
Exit: 0
Output:
    tests/test_land.py:252:        code, out = _run(capsys, factory.landing.cmd_land_close, tree, tree.name[:3])
    tests/test_land.py:1007:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    tests/test_land.py:1261:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    tests/test_land.py:1318:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    tests/test_land.py:1405:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    tests/test_land.py:1546:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    tests/test_land.py:1552:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    tests/test_land.py:2607:    """147 R13: outside a train, `--onto` takes the base branch alone, by name or by its tip, and
    tests/test_land.py:2736:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    tests/test_land.py:2748:    _git(tree, "rebase", "-q", "main")  # by hand, outside a train
    tests/test_land.py:2945:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    tests/test_land.py:2955:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    tests/test_land.py:3003:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    tests/test_land.py:3185:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    tests/test_land.py:3339:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    tests/test_land.py:3414:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    tests/test_land.py:3528:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    tests/test_land.py:3545:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    tests/test_land.py:3696:    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")

### Call 13

Command:
    sed -n 2725,2760p tests/test_land.py
Exit: 0
Output:
    def test_a_landing_review_with_no_fork_point_is_refused(tmp_path, capsys, monkeypatch) -> None:
        """121: with no merge base to read the round's diff from, the landing's review and verify
        are refused, never handed a diff against the base branch's tip."""
        root = _repo(tmp_path)
        tree = _ready(root, "forkless", "forkless's one")
        assert _run(capsys, factory.landing.cmd_land, tree, "001", "auto")[1]["state"] == "committed"
        _move(root, 1)
        _git(tree, "rebase", "-q", "main")  # by hand, outside a train
        folder = _folder(tree)
        (folder / "reviews" / "land-1").mkdir(parents=True)
        (folder / "reviews" / "land-1" / "code.md").write_text(
            "VERDICT: CHANGES\n- CHANGE: README.md:1: name it\n", encoding="utf-8"
        )
        real = factory._git
        monkeypatch.setattr(
            factory, "_git", lambda r, *a: None if a[:1] == ("merge-base",) else real(r, *a)
        )
        for task, role in (("land-review", "code"), ("land-arbitrate", "arbiter")):
            refused = factory._land_task(tree, folder, task, role)
            assert isinstance(refused, str) and "no fork point between main and HEAD" in refused

### Call 14

Command:
    grep -rn "moves while" --include=* . 2>/dev/null | grep -v "^./.git/" | grep -v "/.sdlc/work/2[0-6]" | head -20; grep -n "^INBOX" plugins/factory/scripts/factory.py; sed -n 265,275p plugins/factory/skills/land/SKILL.md; sed -n 125,140p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
      `git.push` says. When the base branch moved since the train last stacked (`moved`), every change
      not landed re-stacks and is gated again, up to `land.moves` times.

    **It stops at the first of these**, exits, and changes nothing more: an ejection with any other
    `cause` (`review`: a landing review that kept a change, a reply still unreadable after its one
    change landed with paths no review read says so on its commit (`Sdlc-Landed: by=person
    unreviewed=<n>`). A conflict resolved while landing is seen once every reviewer at the run's depth
    passed its landing round; one `sdlc.py resolve` recorded in `conflicts.md`, once the newest
    complete build round's reviewers read its files as they now stand. The script decides both;
    report them as it words them.

    ## Step 2 — WAIT for explicit approval

    Only when the batch isn't clear. Ask `land-check`'s `question` literally, as printed; never word
    your own. Its fullest form, each clause there only when some change in the batch has what it
    names:

    > `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact, its acceptance checks run as shown, and again as stacked, its person's steps run or confirmed by you as shown, its skills' cases run as shown

    `<moves>` is `config`'s `land.moves`.

### Call 15

Command:
    rg -n "up to \S+ times, and closed" --glob '!.sdlc/work/**' . | grep -v "^./.sdlc/work" | head -20
Exit: 0
Output:
    ./tests/test_land.py:694:        "landing, up to 3 times, and closed in order, pushed as git.push says? "
    ./tests/test_land.py:721:        "landing, up to 3 times, and closed in order, pushed as git.push says? "
    ./tests/test_land.py:753:        "as often as main moves while landing, up to 3 times, and closed in order, pushed as "
    ./plugins/factory/skills/land/SKILL.md:137:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact, its acceptance checks run as shown, and again as stacked, its person's steps run or confirmed by yo
    ./tests/test_train.py:423:        "landing, up to 4 times, and closed in order, pushed as git.push says? "
    ./plugins/factory/scripts/landing.py:877:        f"landing, up to {moves} times, and closed in order, pushed as git.push says? "

### Call 16

Command:
    sed -n 1,10p tests/test_train.py && grep -n "^needs_uv\|^def needs_uv\|needs_uv =" tests/test_train.py && sed -n 1408,1430p tests/test_train.py
Exit: 0
Output:
    def _title(root: Path, name: str) -> str:
        """A landed change's commit subject: its intent's title, as `land_message()` writes it."""
        own = _closes(root)
        return _git(root, "log", "-1", "--format=%s", own[name])


    # ---------------------------------------------------------------- waiting its turn (145 R22)


    def _waits(tree: Path) -> tuple[str, str | None]:
        rec = factory.read_land_step((_folder(tree) / factory.LAND_STEP).read_text(encoding="utf-8"))
        return rec["step"], rec["waits"]


    @needs_uv
    def test_a_waiting_change_records_what_it_waits_on(tmp_path, capsys) -> None:
        """145 R22: as the train turns to a change, each committed change after it records `wait`
        and the live change before it: to stack on while it isn't stacked, to close after once it is;

### Call 17

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_register_only_move_is_told_from_any_other 2>&1 | tail -5
Exit: 0
Output:
    tests/test_train.py:1436: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_register_only_move_is_told_from_any_other
    1 failed in 78.20s (0:01:18)

### Call 18

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_register_only_move_is_told_from_any_other 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 2.42s

### Call 19

Command:
    python3 - <<'EOF'
    import re
    from pathlib import Path
    C = " (a move that touches only the register rebased as each change closes, never gated or reviewed again)"
    for f in ("tests/test_land.py", "tests/test_train.py"):
        p = Path(f); t = p.read_text()
        n0 = t.count('times, and closed in order, pushed as')
        t = t.replace('"landing, up to 3 times, and closed in order, pushed as git.push says? "',
                      '"landing, up to 3 times (a move that touches only the register rebased as each "\n        "change closes, never gated or reviewed again), and closed in order, pushed as git.push "\n        "says? "')
        t = t.replace('"landing, up to 4 times, and closed in order, pushed as git.push says? "',
                      '"landing, up to 4 times (a move that touches only the register rebased as each "\n        "change closes, never gated or reviewed again), and closed in order, pushed as git.push "\n        "says? "')
        t = t.replace('"as often as main moves while landing, up to 3 times, and closed in order, pushed as "',
                      '"as often as main moves while landing, up to 3 times (a move that touches only the "\n        "register rebased as each change closes, never gated or reviewed again), and closed in "\n        "order, pushed as "')
        print(f, n0, t.count("never gated or reviewed again"))
        p.write_text(t)
    EOF
    sed -n 748,760p tests/test_land.py
Exit: 0
Output:
    tests/test_land.py 3 3
    tests/test_train.py 1 1
        )
        assert "its assumed decisions confirmed as shown," in decided and "undone" not in decided
        assert "recover" not in decided
        # 217 R7: on a base with no check, the question says the tip isn't gated, and why.
        ungated = factory.landing.land_question([_entry("001-a")], "main", gated=False)
        assert ungated == (
            "Land 1 change in this order, 001-a, each shipped with its approver's impact, "
            "committed, stacked in this order on main, not gated, since main names no [commands] "
            "check (a conflict resolved by one landing agent and reviewed again), brought up to date "
            "as often as main moves while landing, up to 3 times (a move that touches only the "
            "register rebased as each change closes, never gated or reviewed again), and closed in "
            "order, pushed as "
            "git.push says? (yes / yes, with a fix / leave one out / no)"

### Call 20

Command:
    uv run --group dev pytest -q tests/test_land.py::test_the_land_question_names_register_moves tests/test_land.py::test_the_landing_question_names_only_what_the_batch_holds tests/test_train.py::test_the_question_says_the_batch_is_stacked_and_gated_once 2>&1 | tail -5
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_the_land_question_names_register_moves - Asse...
    FAILED tests/test_land.py::test_the_landing_question_names_only_what_the_batch_holds
    FAILED tests/test_train.py::test_the_question_says_the_batch_is_stacked_and_gated_once
    3 failed in 3.09s

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    old = '''        f"landing, up to {moves} times, and closed in order, pushed as git.push says? "'''
    new = '''        f"landing, up to {moves} times (a move that touches only the register rebased as each "
            "change closes, never gated or reviewed again), and closed in order, pushed as git.push "
            "says? "'''
    assert t.count(old) == 1; t = t.replace(old, new)
    old = '''    (`land.moves`, the default's when none is given); and its four answers'''
    new = '''    (`land.moves`, the default's when none is given), a move of the register alone aside (270);
        and its four answers'''
    assert t.count(old) == 1; t = t.replace(old, new)
    p.write_text(t)
    p = Path("plugins/factory/skills/land/SKILL.md"); t = p.read_text()
    old = "up to <moves> times, and closed in order"
    assert t.count(old) == 1
    t = t.replace(old, "up to <moves> times (a move that touches only the register rebased as each change closes, never gated or reviewed again), and closed in order")
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_land.py::test_the_land_question_names_register_moves tests/test_land.py::test_the_landing_question_names_only_what_the_batch_holds tests/test_train.py::test_the_question_says_the_batch_is_stacked_and_gated_once 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed in 0.19s

### Call 22

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate 2>&1 | grep -E "Error|assert|passed|failed" | head -10
Exit: 0
Output:
    >       assert last["next"] == "done" and last["landed"] == names, last
    E       KeyError: 'next'
    tests/test_train.py:1477: KeyError
    1 failed in 29.02s

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)

    rep('''def _train_moved(root: Path, folder: Path, state: dict, tip: str) -> int:
        """The base moved under the train: every change not landed re-stacks onto its new tip, is
        gated again at the new tip, and the move counts once for the train (`state: moved`)."""''',
    '''def _train_followed(root: Path, state: dict, tip: str) -> None:
        """A move of the register alone (`register_only()`), followed without a re-stack: the train
        expects the new tip, and counts the move apart from `moves` (270 R2, R3)."""
        state["expected"] = tip
        state["register_moves"] = state.get("register_moves", 0) + 1
        write_train(root, state)


    def _train_moved(root: Path, folder: Path, state: dict, tip: str) -> int:
        """The base moved under the train: every change not landed re-stacks onto its new tip, is
        gated again at the new tip, and the move counts once for the train (`state: moved`). Never a
        move of the register alone, which `_train_followed()` takes."""''')

    rep('''    commits are rebased onto the base past the `Close` commits before it (`--onto <base> <on>`),''',
    '''    commits are rebased onto the base past the `Close` commits before it (`--onto <base> <on>`),
        and past a move of the register alone (`register_only()`, counted as `register_moves`, nothing
        re-stacked or gated again; in the race after a refused close, `state: moved` with
        `register_only`, and the next reading closes the same change),''')

    rep('''        if tip != state["expected"] and not merged:
                return _train_moved(root, folder, state, tip)''',
    '''        if tip != state["expected"] and not merged:
                live = [state["changes"][n] for n in train_live(state)]
                if not register_only(root, state["expected"], tip, live):
                    return _train_moved(root, folder, state, tip)
                _train_followed(root, state, tip)''')

    rep('''            # Past the `Close` commits of the changes before it: its own commits, replayed onto
                # the base, whose tree differs from what it sat on only under the change folders.''',
    '''            # Past the `Close` commits of the changes before it, and a move of the register
                # alone: its own commits, replayed onto the base, whose tree differs from what it sat
                # on only under the change folders and the register.''')

    rep('''        elif code and not (closed or {}).get("done") and tip != state["expected"]:
                # A move racing the close, read from the base, never from close's words.
                return _train_moved(root, folder, state, tip)''',
    '''        elif code and not (closed or {}).get("done") and tip != state["expected"]:
                # A move racing the close, read from the base, never from close's words.
                live = [state["changes"][n] for n in train_live(state)]
                if not register_only(main, state["expected"], tip, live):
                    return _train_moved(root, folder, state, tip)
                _train_followed(main, state, tip)
                return factory.emit({"change": folder.name, "state": "moved", "register_only": True,
                                     "moves": state["moves"]})  # fmt: skip''')

    rep('''        "base_tip": tip, "expected": tip, "moves": 0, "gates": [], "ejections": [],''',
    '''        "base_tip": tip, "expected": tip, "moves": 0, "register_moves": 0, "gates": [],
            "ejections": [],''')

    rep('''        "moves": state["moves"], "limit": cfg["land"]["moves"], "gates": len(state["gates"]),
            "ungated": _ungated(main, base), "problems": [],''',
    '''        "moves": state["moves"], "register_moves": state.get("register_moves", 0),
            "limit": cfg["land"]["moves"], "gates": len(state["gates"]),
            "ungated": _ungated(main, base), "problems": [],''')

    rep('''            "live": train_live(state), "moves": state["moves"], "gates": len(state["gates"]),
                "ungated": _ungated(main, state["base"]),''',
    '''            "live": train_live(state), "moves": state["moves"],
                "register_moves": state.get("register_moves", 0), "gates": len(state["gates"]),
                "ungated": _ungated(main, state["base"]),''')
    rep('''        keys = ("landed", "live", "moves", "gates", "ungated", "ejected")''',
    '''        keys = ("landed", "live", "moves", "register_moves", "gates", "ungated", "ejected")''')
    rep('''    """The loop's exit JSON: the train as it now stands (`landed`, `live`, `moves`, `gates`,''',
    '''    """The loop's exit JSON: the train as it now stands (`landed`, `live`, `moves`,
        `register_moves`, `gates`,''')
    p.write_text(t)
    EOF
    sed -n 2310,2330p plugins/factory/scripts/landing.py
Exit: 0
Output:
        picked = [
            r for r in factory.ready(main) if any(factory.names_change(r["change"], i) for i in idents)
        ]
        unmatched = [i for i in idents if not any(factory.names_change(r["change"], i) for r in picked)]
        if unmatched:
            return factory.emit({"refusals": [f"not ready to land: {', '.join(unmatched)}"]}, 1)
        stored = None
        if fix:
            # The person's fix (R9), by the id of its line in the change's `decisions.md`: made once,
            # as soon as that change is stacked, before the gate, by `train`'s `fix` step. Only the
            # person's yes asks for one.
            if by != "person":
                return factory.emit({"refusals": ["train --begin --fix needs --by person: a fix is "
                                                  "asked for in the person's yes"]}, 1)  # fmt: skip
            ident, _, ask = fix.partition("=")
            at = next((r for r in picked if factory.names_change(r["change"], ident)), None)
            if at is None:
                return factory.emit({"refusals": [f"--fix names {ident}, which isn't in the batch"]}, 1)
            tree = Path(at["worktree"])
            if read_fix_words(tree / factory.work_rel(tree) / at["change"], ask) is None:

### Call 24

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate 2>&1 | grep -E "^E|Error|passed|failed" | head -10
Exit: 0
Output:
    1 passed in 19.43s

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''    """R10: an `inbox-commit` between `Close A` and B is a move: B and C re-stack onto the base,
        the new tip is gated once more, B is reviewed again, the move counts once for the train, and
        B lands with `Close B`'s parent being B. With `[land] moves = 1` on the base branch, that
        first move is followed and a second, before C closes, stops the train, C back at its
        pre-train commit."""''',
    '''    """R10, 270 R4: an `inbox-commit` and a commit touching a code path, between `Close A` and B,
        are a move: B and C re-stack onto the base, the new tip is gated once more, B is reviewed
        again, the move counts once for the train, and B lands with `Close B`'s parent being B. With
        `[land] moves = 1` on the base branch, that first move is followed and a second, before C
        closes, stops the train, C back at its pre-train commit. The register beside a code path is
        never a register-only move."""''')
    rep('''    _file_an_idea(root, capsys, 1)
        more = drive_train(factory, root, capsys, until=lambda o: o.get("landed") == names[:2])''',
    '''    _file_an_idea(root, capsys, 1)
        _move(root, 1)
        more = drive_train(factory, root, capsys, until=lambda o: o.get("landed") == names[:2])''')
    rep('''    assert subjects[:3] == [f"Close {names[1]}", _title(root, names[1]),
                                "File 2026-10-02-1"], subjects  # fmt: skip''',
    '''    assert subjects[:4] == [f"Close {names[1]}", _title(root, names[1]), "main moves on, 1",
                                "File 2026-10-02-1"], subjects  # fmt: skip''')
    rep('''    _file_an_idea(root, capsys, 2)
        rest = drive_train(factory, root, capsys)
        assert rest[-2]["next"] == "stop"''',
    '''    _file_an_idea(root, capsys, 2)
        _move(root, 2)
        rest = drive_train(factory, root, capsys)
        assert rest[-2]["next"] == "stop"''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_train.py::test_a_move_mid_train_re_stacks_the_rest_and_counts_once 2>&1 | grep -E "^E|passed|failed" | head
Exit: 0
Output:
    1 passed in 20.86s

### Call 26

Command:
    F=plugins/factory/scripts/landing.py && cp $F /tmp/landing270.bak && python3 -c "
    from pathlib import Path; p=Path('$F'); t=p.read_text(); o='if moved is None or any(p != register for p in moved):'; assert t.count(o)==1; p.write_text(t.replace(o,'if moved is None:'))" && uv run --group dev pytest -q tests/test_train.py::test_a_move_mid_train_re_stacks_the_rest_and_counts_once 2>&1 | grep -E "^E |passed|failed" | head -3; cp /tmp/landing270.bak $F && git diff --stat $F
Exit: 0
Output:
    E       AssertionError: one move, counted once for the train
    E       assert 0 == 1
    1 failed in 76.47s (0:01:16)
     plugins/factory/scripts/landing.py | 73 +++++++++++++++++++++++++++++++-------
     1 file changed, 61 insertions(+), 12 deletions(-)

### Call 27

Command:
    grep -n "INBOX" plugins/factory/scripts/landing.py; sed -n 3365,3395p plugins/factory/scripts/landing.py
Exit: 0
Output:
            return _land_refused(root, folder, {}, why, plain)
        # What the landing deleted from the register stays deleted, whatever the agent kept: the
        # change's own seeds and the bugs it fixes, by id, and the nits it retired (`named_nits()`).
        dropped: list[str] = []
        if factory.INBOX.as_posix() in files:
            text = (folder / "intent.md").read_text(encoding="utf-8")
            ids = [*factory.frontmatter_ids(text, "idea"), *factory.frontmatter_ids(text, "fixes")]
            dropped = drop_entries(root, [*ids, *factory.named_nits(root, folder)])
        for f in [*files, *carried]:
            factory._git(root, "add", "--", f)
        # The resolution's marker, written before the rebase goes on, so it goes into the rebased
        # commit with the resolver's reply and the worktree is left clean (R14); an abort below
        # takes the staged marker with it. It names the files a deleted one's content was carried
        # into too, for the review.
        marker.parent.mkdir(parents=True, exist_ok=True)
        resolved = list(dict.fromkeys([*files, *(d["path"] for d in sides)]))
        marker.write_text(
            f"land-{n}\n" + ", ".join([*resolved, *carried]) + "\n", encoding="utf-8", newline="\n"
        )
        # The agent's resolve run added its cost line to this tracked file mid-rebase: the change's

### Call 28

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_change_carrying_the_register_re_stacks_on_a_register_move 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    1 passed in 33.92s

### Call 29

Command:
    F=plugins/factory/scripts/landing.py && cp $F /tmp/landing270.bak && python3 -c "
    from pathlib import Path; p=Path('$F'); t=p.read_text(); o='    for mine in live:\n        if mine.get(\"on\") and mine.get(\"stacked\"):'; assert t.count(o)==1; p.write_text(t.replace(o,'    for mine in []:\n        if mine.get(\"on\") and mine.get(\"stacked\"):'))" && uv run --group dev pytest -q tests/test_train.py::test_a_change_carrying_the_register_re_stacks_on_a_register_move 2>&1 | grep -E "^E |passed|failed" | head -3; cp /tmp/landing270.bak $F && grep -c "for mine in live:" $F
Exit: 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'done', 'change': None, 'worktree': None, ...}
    E       assert (None, 0) == ('002-bb', 1)
    E
    1

### Call 30

Command:
    sed -n 1,60p tests/test_land.py | grep -n "^import\|^from\|^sdlc\|^factory"
Exit: 0
Output:
    9:from __future__ import annotations
    11:import importlib.util
    12:import json
    13:import shutil
    14:import subprocess
    15:import sys
    16:from pathlib import Path
    18:import pytest
    19:from train_driver import drive_train
    31:factory = _load("factory_landing", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    32:sdlc = _load("sdlc_for_landing", ROOT / "scripts" / "sdlc.py")

### Call 31

Command:
    sed -i '' 's/^import importlib.util$/import contextlib\nimport importlib.util\nimport io/' tests/test_land.py && sed -n 9,16p tests/test_land.py && cp plugins/factory/scripts/landing.py /tmp/landing270.bak && git stash list | head -0; git show HEAD:plugins/factory/scripts/landing.py > /tmp/landing_head.py && cp /tmp/landing_head.py plugins/factory/scripts/landing.py && uv run --group dev pytest -q tests/test_land.py::test_a_register_only_move_racing_close_closes_next tests/test_land.py::test_a_register_only_move_outside_a_train_still_stops 2>&1 | grep -E "^E  |passed|failed" | head -6; cp /tmp/landing270.bak plugins/factory/scripts/landing.py && grep -c "def register_only" plugins/factory/scripts/landing.py
Exit: 0
Output:
    from __future__ import annotations

    import contextlib
    import importlib.util
    import io
    import json
    import shutil
    import subprocess
    head: illegal line count -- 0
    E       AssertionError: {'change': '001-raced', 'state': 'moved', 'moves': 1}
    E       assert (0, {'change'..., 'moves': 1}) == (0, {'change'..., 'moves': 0})
    E
    E         At index 1 diff: {'change': '001-raced', 'state': 'moved', 'moves': 1} != {'change': '001-raced', 'state': 'moved', 'register_only': True, 'moves': 0}
    E         Use -v to get more diff
    1 failed, 1 passed in 17.45s
    1
    [This command modified 2 files you've previously read: tests/test_land.py, plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 32

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_register_only_move_racing_close_closes_next tests/test_land.py::test_a_register_only_move_outside_a_train_still_stops tests/test_land.py::test_a_move_racing_close_reads_as_moved 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Output:
    3 passed in 26.63s

### Call 33

Command:
    sed -n 320,323p AGENTS.md && python3 - <<'EOF'
    from pathlib import Path
    def rep(f, old, new):
        p = Path(f); t = p.read_text()
        assert t.count(old) == 1, (f, old)
        p.write_text(t.replace(old, new))
    rep("plugins/factory/README.md",
    """  train, every change not landed re-stacks onto it and the tip is gated again, up to `[land] moves`
      times.""",
    """  train, every change not landed re-stacks onto it and the tip is gated again, up to `[land] moves`
      times, but past a move that touches only the register it rebases each change as it closes, with
      no new gate or review and nothing counted against `[land] moves`.""")
    rep("plugins/factory/skills/land/SKILL.md",
    """  `git.push` says. When the base branch moved since the train last stacked (`moved`), every change
      not landed re-stacks and is gated again, up to `land.moves` times.""",
    """  `git.push` says. When the base branch moved since the train last stacked (`moved`), every change
      not landed re-stacks and is gated again, up to `land.moves` times, but past a move that touches
      only the register it rebases each change as it closes, never gated or reviewed again.""")
    rep("docs/REFERENCE.md",
    """often the base branch has moved out of `[land] moves`, a change's""",
    """often the base branch has moved out of `[land] moves`, register-only moves aside, a change's""")
    EOF
Exit: 0
Output:
    rebase (`resolve --onto`), the gate run once at the tip and a red tip bisected by prefix, the change
    at fault ejected back to its pre-train commit (`--eject`, `reset --keep`), and each closed in order
    by `land --close`, which rebases it onto the base past the `Close` commits before it; after the yes,
    `train --run` takes those steps itself (`_run_loop()`, each a subprocess of the script, `RUN_STEPS`

### Call 34

Command:
    awk 'length > 100 {print FILENAME": "FNR": "length}' AGENTS.md plugins/factory/README.md docs/REFERENCE.md | head; sed -n 805,812p docs/REFERENCE.md; grep -rn "max-line\|line-length" pyproject.toml
Exit: 0
Output:
    AGENTS.md: 12: 103
    AGENTS.md: 323: 181
    plugins/factory/README.md: 65: 170
    plugins/factory/README.md: 66: 102
    plugins/factory/README.md: 67: 102
    plugins/factory/README.md: 89: 149
    plugins/factory/README.md: 99: 113
    plugins/factory/README.md: 111: 155
    plugins/factory/README.md: 122: 182
    plugins/factory/README.md: 138: 106
    has touched (so an overriding `.sdlc/templates/plan.md` keeps that heading). A change the factory
    is landing shows the landing's track instead (its acceptance checks or cases, then ship, rebase,
    resolving, stacking or waiting, gate, acceptance run again after the commit, review, arbitrate,
    close), from the
    `runs/land-step.md` each landing command writes as it starts its step: the landing round, how
    often the base branch has moved out of `[land] moves`, register-only moves aside, a change's place in a train (`2 of 3`) and
    what it waits on there (`waiting to stack on 140`), the current step timed against closed
    changes' landings (each step's time is kept in `runs/land-times.jsonl` as the next replaces it),
    pyproject.toml:27:line-length = 100

### Call 35

Command:
    sed -n 321,324p AGENTS.md | cat -A | cut -c1-200 | head; git diff -U0 AGENTS.md plugins/factory/README.md | head -30
Exit: 0
Output:
    by·`land·--close`,·which·rebases·it·onto·the·base·past·the·`Close`·commits·before·it·and·past·a␊
    move·of·the·register·alone,·never·gated·again·(`register_only()`);·after·the·yes,·`train·--run`·takes·those·steps·itself·(`_run_loop()`,·each·a·subprocess·of·the·script,·`RUN_STEPS`␊
    and·no·other·command),·ejecting·only·a·gate's·fault·and·stopping·at·every·other·ejection,·a·red␊
    diff --git a/AGENTS.md b/AGENTS.md
    index 25d900d..fd1811e 100644
    --- a/AGENTS.md
    +++ b/AGENTS.md
    @@ -322,2 +322,2 @@ at fault ejected back to its pre-train commit (`--eject`, `reset --keep`), and e
    -by `land --close`, which rebases it onto the base past the `Close` commits before it; after the yes,
    -`train --run` takes those steps itself (`_run_loop()`, each a subprocess of the script, `RUN_STEPS`
    +by `land --close`, which rebases it onto the base past the `Close` commits before it and past a
    +move of the register alone, never gated again (`register_only()`); after the yes, `train --run` takes those steps itself (`_run_loop()`, each a subprocess of the script, `RUN_STEPS`
    diff --git a/plugins/factory/README.md b/plugins/factory/README.md
    index fe8d016..fbf9969 100644
    --- a/plugins/factory/README.md
    +++ b/plugins/factory/README.md
    @@ -110 +110,2 @@ reviewing, and deciding whether to escalate.
    -  times. A rerun resumes a train under way, and the board shows each change's place in it. After
    +  times, but past a move that touches only the register it rebases each change as it closes, with
    +  no new gate or review and nothing counted against `[land] moves`. A rerun resumes a train under way, and the board shows each change's place in it. After

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(f, old, new):
        p = Path(f); t = p.read_text()
        assert t.count(old) == 1, (f, old)
        p.write_text(t.replace(old, new))
    rep("AGENTS.md",
    """move of the register alone, never gated again (`register_only()`); after the yes, `train --run` takes those steps itself (`_run_loop()`, each a subprocess of the script, `RUN_STEPS`
    """,
    """move of the register alone, never gated again (`register_only()`); after the yes, `train --run`
    takes those steps itself (`_run_loop()`, each a subprocess of the script, `RUN_STEPS`
    """)
    rep("plugins/factory/README.md",
    """  no new gate or review and nothing counted against `[land] moves`. A rerun resumes a train under way, and the board shows each change's place in it. After
    """,
    """  no new gate or review and nothing counted against `[land] moves`. A rerun resumes a train under
      way, and the board shows each change's place in it. After
    """)
    rep("docs/REFERENCE.md",
    """often the base branch has moved out of `[land] moves`, register-only moves aside, a change's place in a train (`2 of 3`) and
    """,
    """often the base branch has moved out of `[land] moves`, register-only moves aside, a change's
    place in a train (`2 of 3`) and
    """)
    EOF
    git diff -U0 AGENTS.md plugins/factory/README.md docs/REFERENCE.md plugins/factory/skills/land/SKILL.md | grep "^[+-]" 
Exit: 0
Output:
    +move of the register alone, never gated again (`register_only()`); after the yes, `train --run`
    +takes those steps itself (`_run_loop()`, each a subprocess of the script, `RUN_STEPS`
    --- a/docs/REFERENCE.md
    +++ b/docs/REFERENCE.md
    -often the base branch has moved out of `[land] moves`, a change's place in a train (`2 of 3`) and
    +often the base branch has moved out of `[land] moves`, register-only moves aside, a change's
    +place in a train (`2 of 3`) and
    --- a/plugins/factory/README.md
    +++ b/plugins/factory/README.md
    -  times. A rerun resumes a train under way, and the board shows each change's place in it. After
    +  times, but past a move that touches only the register it rebases each change as it closes, with
    +  no new gate or review and nothing counted against `[land] moves`. A rerun resumes a train under
    +  way, and the board shows each change's place in it. After
    --- a/plugins/factory/skills/land/SKILL.md
    +++ b/plugins/factory/skills/land/SKILL.md
    -> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact, its acceptance checks run as shown, and again as stacked, its person's steps run or confirmed by you as shown, its skills' cases run as shown
    +> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact, its acceptance checks run as shown, and again as stacked, its person's steps run or confirmed by you as shown, its skills' cases run as shown
    -  not landed re-stacks and is gated again, up to `land.moves` times.
    +  not landed re-stacks and is gated again, up to `land.moves` times, but past a move that touches
    +  only the register it rebases each change as it closes, never gated or reviewed again.

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/land/SKILL.md"); t = p.read_text()
    old = "  only the register it rebases each change as it closes, never gated or reviewed again."
    assert t.count(old) == 1
    p.write_text(t.replace(old, "  only the register it rebases each change as it closes, with no new gate or review."))
    EOF
    rg -c -F "never gated or reviewed again" plugins/factory/skills/land/SKILL.md plugins/factory/scripts/landing.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:1
    plugins/factory/skills/land/SKILL.md:1

### Call 38

Command:
    rg -q -F "up to <moves> times (a move that touches only the register rebased as each change closes, never gated or reviewed again), and closed in order" plugins/factory/skills/land/SKILL.md && uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py tests/test_land.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py tests/test_land.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    3 files already formatted

### Call 39

Command:
    uv run --group dev pytest tests/test_train.py tests/test_land.py tests/test_skills.py -q -n 4
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  8%]
    ........................................................................ [ 17%]
    ........................................................................ [ 26%]
    ........................................................................ [ 35%]
    ........................................................................ [ 44%]
    ........................................................................ [ 52%]
    ........................................................................ [ 61%]
    ........................................................................ [ 70%]
    ........................................................................ [ 79%]
    ........................................................................ [ 88%]
    .................................s...................................... [ 97%]
    ...............
    Command did not complete within its 600s timeout and was moved to the background (ID: b7vsluuoa). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-270-register-moves-no-regate/2d1

### Call 40

Command:
    F=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-270-register-moves-no-regate/2d1b7043-c79f-49b9-bb50-8b7d250f5414/tasks/b7vsluuoa.output; for i in $(seq 100); do grep -qE "passed|failed|error" $F && break; sleep 5; done; tail -5 $F
Exit: 0
Output:
    .................................s...................................... [ 97%]
    ........................                                                 [100%]
    815 passed, 1 skipped in 700.88s (0:11:40)

    [exited with code 0]

### Call 41

Command:
    uv run --group dev pytest -q -n 4 tests/test_train.py::test_a_register_only_move_is_told_from_any_other tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate tests/test_train.py::test_a_change_carrying_the_register_re_stacks_on_a_register_move tests/test_train.py::test_a_move_mid_train_re_stacks_the_rest_and_counts_once tests/test_train.py::test_the_question_says_the_batch_is_stacked_and_gated_once tests/test_land.py::test_a_register_only_move_racing_close_closes_next tests/test_land.py::test_a_register_only_move_outside_a_train_still_stops tests/test_land.py::test_a_move_racing_close_reads_as_moved tests/test_land.py::test_the_land_question_names_register_moves tests/test_land.py::test_the_landing_question_names_only_what_the_batch_holds
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 37.14s

## Run 2

Session: 2d1b7043-c79f-49b9-bb50-8b7d250f5414
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_register_only_move_is_told_from_any_other
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 0.35s

### Call 2

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_register_only_move_lands_with_no_new_gate
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 12.35s

### Call 3

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_move_mid_train_re_stacks_the_rest_and_counts_once
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 58.49s

### Call 4

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_change_carrying_the_register_re_stacks_on_a_register_move
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 28.81s

### Call 5

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_register_only_move_racing_close_closes_next tests/test_land.py::test_a_register_only_move_outside_a_train_still_stops tests/test_land.py::test_a_move_racing_close_reads_as_moved
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed in 29.62s

### Call 6

Command:
    uv run --group dev pytest -q tests/test_land.py::test_the_land_question_names_register_moves tests/test_land.py::test_the_landing_question_names_only_what_the_batch_holds tests/test_train.py::test_the_question_says_the_batch_is_stacked_and_gated_once
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed in 0.64s

